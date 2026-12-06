# 911: Every Second Matters

A fictional emergency-call simulator with a standalone browser interface and a console version.

## Run the browser game

The browser version runs directly from the HTML file. You do not need to start the Python server or install any packages.

On macOS:

1. Download the repository ZIP from GitHub and extract it.
2. Open Terminal.
3. Move into the extracted project folder. For example:

   ```bash
   cd ~/Downloads/911-Every-Second-Matters-main
   ```

   If your folder is somewhere else, use its actual path instead.

4. Open the game:

   ```bash
   open index.html
   ```

Your default browser will open the game. Keep the `assets` folder in the same project folder as `index.html`; the game uses it for its images and fonts.

## Run the console version

On macOS or Linux, open Terminal in the project folder and run:

```bash
python3 main.py
```

The console version uses built-in Python features and does not require third-party packages.

## Requirements

- Browser version: a modern web browser. No Python server, imports, or third-party packages are required.
- Console version: Python 3 (`python3` on macOS or Linux; `py` or `python` on Windows).

## Calls

1. Silent Emergency
2. Trapped on the Balcony
3. The Confession
4. The Party Call
5. The Crying House

## Files

- `index.html` is the standalone browser game. It contains the interface, styles, and browser gameplay logic.
- `assets/images/` contains the title and scenario pictures used by the browser game.
- `assets/fonts/` contains the font files used by the browser game.
- `main.py` is the console version of the game.
- `server.py` and `web/style.css` are the original Python-served browser implementation.
- `scenarios.py` is supplementary scenario and image reference data.
- `functions.py` contains standalone examples of reusable helper functions.
- `outputs/911_Every_Second_Matters_Project_Report.pdf` is the project report.
- `voice_script_dispatcher_officer.txt` contains dispatcher and officer lines for voice recording.

## Notes

- The standalone browser game saves its progress in the browser on the computer being used. Progress is not shared between browsers or devices.
- The console and browser versions are separate implementations, so scenario edits may need to be kept in sync.
- The scenarios are fictional and are not a substitute for emergency-dispatcher training.

## Team

Alvard Grigoryan  
Elen Vardanyan  
Anahit Torosyan
