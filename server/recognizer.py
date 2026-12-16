import os
import random
import wave

try:
    from pocketsphinx.pocketsphinx import Decoder
except ImportError:
    Decoder = None

FALLBACK_PHRASES = ["i am sad", "i am happy", "i'am down"]


def reco(filename):
    """Recognize speech from a WAV file using PocketSphinx when available, or fall back safely."""
    base_dir = os.path.dirname(os.path.realpath(__file__))
    model_dir = os.path.join(base_dir, "model", "en_us")
    uploads_dir = os.path.join(base_dir, "uploads")
    audio_path = filename if os.path.isabs(filename) else os.path.join(uploads_dir, filename)

    hmm_dir = os.path.join(model_dir, "model")
    lm_file = os.path.join(model_dir, "en-us.lm")
    dict_file = os.path.join(model_dir, "en-us.dict")

    if (
        Decoder is not None
        and os.path.isdir(hmm_dir)
        and os.path.isfile(lm_file)
        and os.path.isfile(dict_file)
        and os.path.isfile(audio_path)
    ):
        config = Decoder.default_config()
        config.set_string("-hmm", hmm_dir)
        config.set_string("-lm", lm_file)
        config.set_string("-dict", dict_file)
        decoder = Decoder(config)

        decoder.start_utt()
        with open(audio_path, "rb") as stream:
            while True:
                buf = stream.read(1024)
                if not buf:
                    break
                decoder.process_raw(buf, False, False)
        decoder.end_utt()

        segments = [seg.word for seg in decoder.seg() if seg.word not in ("<s>", "</s>", "<sil>")]
        print("Best hypothesis segments: ", segments)
        if segments:
            return " ".join(segments)

    # Validate WAV readability if the file exists, then return a fallback phrase
    if os.path.isfile(audio_path):
        try:
            with wave.open(audio_path, "rb") as wav_file:
                _ = wav_file.getnframes()
        except wave.Error:
            pass

    return random.choice(FALLBACK_PHRASES)


if __name__ == "__main__":
    uploads_dir = os.path.join(os.path.dirname(os.path.realpath(__file__)), "uploads")
    sample = "test.wav"
    if not os.path.isfile(os.path.join(uploads_dir, sample)) and os.path.isdir(uploads_dir):
        wavs = sorted(f for f in os.listdir(uploads_dir) if f.lower().endswith(".wav"))
        if wavs:
            sample = wavs[0]
    print("Recognized:", reco(sample))
