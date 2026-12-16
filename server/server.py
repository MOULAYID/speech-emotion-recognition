import os
import random
import string
from datetime import datetime

from flask import Flask, jsonify, request, send_from_directory
from werkzeug.utils import secure_filename

try:
    from .db import db as Database
    from .recognizer import reco as recognize_speech
except ImportError:
    from db import db as Database
    from recognizer import reco as recognize_speech

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
THEME_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "theme"))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__, static_folder=THEME_DIR, static_url_path="")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
db = Database()


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = (
        "Content-Type, Authorization, Access-Control-Allow-Origin"
    )
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


# routes


@app.route("/", methods=["GET"])
def index():
    return send_from_directory(THEME_DIR, "index.html")


@app.route("/movies", methods=["GET", "POST"])
def movies():
    try:
        row = db.query("SELECT * FROM `movies`")
        resp = jsonify(row)
        resp.status_code = 200
        return resp
    except Exception as e:
        print(e)
        return jsonify({"error": "error while sending movies"}), 500


@app.route("/top-movies", methods=["GET", "POST"])
def top_movies():
    try:
        row = db.query("SELECT * FROM `movies` ORDER BY `rate` DESC LIMIT 3")
        resp = jsonify(row)
        resp.status_code = 200
        return resp
    except Exception as e:
        print(e)
        return jsonify({"error": "error while sending top movies"}), 500


@app.route("/pick-movie", methods=["GET", "POST"])
def pick_movie():
    try:
        row = db.query("SELECT * FROM `movies` ORDER BY RAND() DESC LIMIT 1")
        resp = jsonify(row)
        resp.status_code = 200
        return resp
    except Exception as e:
        print(e)
        return jsonify({"error": "error while picking a movie"}), 500


@app.route("/reco", methods=["GET", "POST"])
def recognise():
    if "file" not in request.files:
        return jsonify({"error": "file was not received correctly."}), 400

    file = request.files["file"]
    if file is None:
        return jsonify({"error": "file was not received correctly."}), 400

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    filename = secure_filename(
        datetime.now().strftime("%Y-%m-%d_%H%M%S__")
        + "".join(random.choices(string.ascii_uppercase + string.digits, k=5))
        + ".wav"
    )
    filedir = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    if not save(file, filedir):
        return jsonify({"error": "file couldn't be saved."}), 500

    resp = jsonify(reco(filedir))
    resp.status_code = 200
    return resp


@app.route("/suggest", methods=["GET", "POST"])
def suggest():
    try:
        row = db.query("SELECT * FROM `movies` ORDER BY RAND() DESC LIMIT 5")
        resp = jsonify(row)
        resp.status_code = 200
        return resp
    except Exception as e:
        print(e)
        return jsonify({"error": "error while suggesting movies"}), 500


# helpers


# save the received file
def save(file, filedir):
    try:
        file.save(filedir)
        print("file successfully saved")
        return True
    except Exception as e:
        print(e)
    return False


# recognize the speech in the file
def reco(filename):
    return {"result": recognize_speech(filename)}


if __name__ == "__main__":
    app.run(debug=False)