# MIVO — Voice-Driven Movie Discovery Prototype

MIVO is a 2019 Bachelor’s capstone web prototype for exploring voice-driven movie discovery. The published demo pairs browser recording with a Flask API and a small movie catalog.

## What to review

- [Browser demo](theme/index.html) and [Flask API](server/server.py) show the end-to-end request flow.
- [Recognition adapter](server/recognizer.py) and [application tests](server/test_app.py) show what the published web demo implements.
- This release includes a fallback recognition flow. Its example recommendations do not establish emotion-classification accuracy.

The original thesis describes a broader system, including an Arabic speech corpus and recognition model, a PHP social platform, and a Java desktop client. Those components are not part of this web release. The thesis and Java desktop files may exist in the local working folder, but are excluded from Git.

## Screenshots

### Home page

![MIVO home page featuring a movie pick](screenshots/home.jpg)

### Trending movie catalog

![MIVO trending section with movie cards](screenshots/catalog.jpg)

### Voice recommendation dialog

![MIVO voice recommendation recording dialog](screenshots/voice-demo.jpg)

## What the web demo does

- Shows a catalog of 12 movies, a random featured title, and the three highest-rated titles.
- Records a short microphone clip in the browser and uploads it as a WAV file.
- Returns a recognized phrase when PocketSphinx and its model files are available.
- Shows five movie suggestions after confirmation.

## Demo limitations

The repository does not include PocketSphinx model files. If PocketSphinx or the expected model files are unavailable, the recognizer returns one of three preset phrases at random. The endpoint does not classify emotion. Movie suggestions are also selected randomly and are not filtered by the phrase or an emotion. The speech and emotion analysis described in the thesis is therefore not active in this web demo.

## Requirements

- Python 3.11 or newer
- A modern browser with microphone access

Flask is the only required Python package. SQLite is included with Python. MySQL and PocketSphinx are optional and are not required for the default demo.

## Run locally

From the repository root, create and activate a virtual environment, install dependencies, and start the server.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server\server.py
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python server/server.py
```

Open <http://127.0.0.1:5000/> and allow microphone access when prompted. Keep the terminal running while you use the app. The first launch creates `server/memo.db` and seeds it from `movies.sql`.

## Optional speech recognition

To enable PocketSphinx decoding, install a compatible `pocketsphinx` package and place its acoustic model, language model, and dictionary at these paths:

```text
server/model/en_us/model/
server/model/en_us/en-us.lm
server/model/en_us/en-us.dict
```

The decoder currently expects an English model. The thesis discusses a custom Arabic model, which is not included in this repository. When the package or model files are missing, the demo uses its random phrase fallback.

## Optional MySQL backend

SQLite is the default. To use MySQL, install `mysqlclient`, create a database and import `movies.sql`, then set `USE_MYSQL=1`, `MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, and `MYSQL_DB` in the environment before starting the server. Keep credentials in environment variables and never commit them.

## Run tests

```bash
python -m unittest -v server.test_app
```

The tests create their own temporary WAV file and upload directory. They do not require sample recordings in the repository.

## Frontend dependency

The demo serves [jQuery 3.8.0](https://releases.jquery.com/jquery/) locally from `theme/js/jquery.js`. It is the official full minified build and does not require a CDN connection in the browser. See [the MIT license](theme/js/jquery.LICENSE.txt).

## Web release contents

The web release consists of `server/`, `theme/`, `movies.sql`, `requirements.txt`, this README, and `.gitignore`. The root `.gitignore` excludes the local Java desktop project, the thesis PDF, local databases, uploaded WAV recordings, Python caches, virtual environments, and local environment files. These exclusions keep the local files in place while omitting them from new Git commits.
