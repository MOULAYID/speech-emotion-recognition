import importlib.util
import io
import os
import sys
import tempfile
import unittest
import wave

SERVER_DIR = os.path.dirname(os.path.abspath(__file__))
if SERVER_DIR not in sys.path:
    sys.path.insert(0, SERVER_DIR)


def _load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(SERVER_DIR, filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


recognizer = _load_module("app_recognizer", "recognizer.py")
server = _load_module("app_server", "server.py")


def _wav_bytes():
    audio = io.BytesIO()
    with wave.open(audio, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(16000)
        wav_file.writeframes(b"\x00\x00" * 160)
    audio.seek(0)
    return audio


class SpeechEmotionAppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp_dir = tempfile.TemporaryDirectory()
        cls.orig_upload_folder = server.app.config["UPLOAD_FOLDER"]
        server.app.config["UPLOAD_FOLDER"] = cls.tmp_dir.name
        server.app.config["TESTING"] = True
        cls.client = server.app.test_client()

    @classmethod
    def tearDownClass(cls):
        server.app.config["UPLOAD_FOLDER"] = cls.orig_upload_folder
        cls.tmp_dir.cleanup()

    def test_index_and_static_assets(self):
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        self.assertIn(b"MIVO", resp.data)

        self.assertIn(b'<script src="js/jquery.js"></script>', resp.data)

        with self.client.get("/js/jquery.js") as jquery_resp:
            self.assertEqual(jquery_resp.status_code, 200)
            self.assertTrue(jquery_resp.data.startswith(b"/*! jQuery v3.8.0 |"))
            self.assertNotIn(b"sourceMappingURL=", jquery_resp.data)

        js_resp = self.client.get("/js/main.js")
        self.assertEqual(js_resp.status_code, 200)
        css_resp = self.client.get("/css/style.css")
        self.assertEqual(css_resp.status_code, 200)

    def test_movies_endpoints_and_cors(self):
        resp = self.client.get("/movies")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.headers.get("Access-Control-Allow-Origin"), "*")
        data = resp.get_json()
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 12)

        top = self.client.get("/top-movies")
        self.assertEqual(top.status_code, 200)
        top_data = top.get_json()
        self.assertEqual(len(top_data), 3)
        self.assertGreaterEqual(top_data[0]["rate"], top_data[1]["rate"])

        pick = self.client.get("/pick-movie")
        self.assertEqual(pick.status_code, 200)
        self.assertEqual(len(pick.get_json()), 1)

        suggest = self.client.post("/suggest")
        self.assertEqual(suggest.status_code, 200)
        self.assertEqual(len(suggest.get_json()), 5)

    def test_cors_preflight(self):
        resp = self.client.options(
            "/movies",
            headers={
                "Origin": "null",
                "Access-Control-Request-Method": "GET",
                "Access-Control-Request-Headers": "Access-Control-Allow-Origin",
            },
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.headers.get("Access-Control-Allow-Origin"), "*")
        self.assertIn("Access-Control-Allow-Origin", resp.headers.get("Access-Control-Allow-Headers", ""))

    def test_reco_endpoint_with_wav_and_missing_file(self):
        missing = self.client.post("/reco")
        self.assertEqual(missing.status_code, 400)
        self.assertIn("error", missing.get_json())

        resp = self.client.post(
            "/reco",
            data={"file": (_wav_bytes(), "blob.wav")},
            content_type="multipart/form-data",
        )
        self.assertEqual(resp.status_code, 200)
        body = resp.get_json()
        self.assertIn("result", body)
        self.assertIn(body["result"], recognizer.FALLBACK_PHRASES)
        saved_files = os.listdir(self.tmp_dir.name)
        self.assertEqual(len(saved_files), 1)
        self.assertTrue(saved_files[0].endswith(".wav"))

    def test_recognizer_falls_back_without_decoder(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            wav_path = os.path.join(temp_dir, "sample.wav")
            with open(wav_path, "wb") as wav_file:
                wav_file.write(_wav_bytes().read())

            original_decoder = recognizer.Decoder
            try:
                recognizer.Decoder = None
                result = recognizer.reco(wav_path)
            finally:
                recognizer.Decoder = original_decoder

        self.assertIn(result, recognizer.FALLBACK_PHRASES)


if __name__ == "__main__":
    unittest.main()
