# 911: Every Second Matters

A fictional emergency call simulator with a browser interface and a console version.

## Which version to present

The browser interface is the visual version: it uses HTML forms and CSS, with Python handling the game logic and page responses. There is no JavaScript or third-party package. The console version is also available in `main.py`. If your instructor specifically requires a console demonstration, run that version; otherwise, present the browser interface and explain that its decisions and scoring are handled by Python.

## Requirements

- Python 3 (`python3` on macOS or Linux; `py` or `python` on Windows)
- No third-party packages are needed.

The console version uses built-in Python features and has no import statements. The browser server uses Python's standard-library HTTP server and form handling. Neither version needs third-party packages.

## Run the console version

```text
python3 main.py
```

Completed-call history is written to `call_history.txt` beside the game scripts. The console version restores its history and statistics at startup. The browser version reads saved results at startup to restore passed levels and progress.

## Run the optional browser version

```text
python3 server.py
```

Then open [http://localhost:8000](http://localhost:8000) and leave the server running while you play. The browser UI uses HTML forms and CSS generated/served by Python; it has no JavaScript.

## Calls

1. Silent Emergency
2. Trapped on the Balcony
3. The Confession
4. The Party Call
5. The Crying House

## Files

- `main.py` is the standalone, rubric-focused console game. It contains the gameplay helpers and scenario branches so the console version needs no imports.
- `server.py` serves the optional browser interface and handles form submissions.
- `web/style.css` styles the browser interface.
- `scenarios.py` is supplementary scenario and image reference data. `main.py` does not import it because imports are prohibited by the console assignment.
- `functions.py` contains standalone examples of reusable helper functions. The console game has its own versions so it remains import-free.
- `assets/images/` contains the supplied title and scenario pictures.
- `assets/fonts/` contains the supplied font files.
- `outputs/911_Every_Second_Matters_Project_Report.pdf` is the project report. It is three A4 pages.
- `voice_script_dispatcher_officer.txt` contains dispatcher and officer lines for voice recording.
- `call_history.txt` is created after a call is completed.

## Known limitations

- The console version displays the story and choices as text. The browser interface displays the supplied images.
- The browser and console interfaces are separate implementations, so later scenario edits need to be kept in sync.
- Call history is plain text stored locally on the computer running the game. It is not shared between devices.
- The scenarios are fictional and are not a substitute for emergency-dispatcher training.

## Source language mix

Measured by source-file bytes, excluding images, fonts, the report, README, and voice script:

- Python: 76.2% (`main.py`, `server.py`, `scenarios.py`, `functions.py`)
- CSS: 23.8% (`web/style.css`)
- JavaScript: 0%
- Separate HTML files: 0% (the Python server generates page markup)

## Team

Alvard Grigoryan  
Elen Vardanyan  
Anahit Torosyan
