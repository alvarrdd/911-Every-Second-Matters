# 911: Every Second Matters

A fictional emergency-call simulator where every decision can change the outcome.

## Play online

**Open the game:** https://alvarrdd.github.io/911-Every-Second-Matters/

Once GitHub Pages has finished deploying the project, you can play directly in your browser. No download, Terminal commands, Python, or server is needed.

If the link is not available yet, the repository owner needs to enable GitHub Pages:

1. Open the repository on GitHub.
2. Go to **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
4. Select branch **main** and folder **/(root)**.
5. Click **Save** and wait for GitHub Pages to finish building the site.

After the first setup, updates pushed to the `main` branch are published automatically.

## Run the browser game on your computer

The browser version is a standalone HTML game. It does not require Python, a local server, imports, or third-party packages.

1. Open the repository on GitHub.
2. Click **Code → Download ZIP**.
3. Extract the downloaded ZIP file.
4. Open the extracted project folder.
5. Double-click `index.html`.

On macOS, you can also open it using Terminal:

```bash
cd ~/Downloads/911-Every-Second-Matters-main
open index.html
```

If you extracted the folder somewhere else, replace the path with its actual location.

**Important:** Keep the `assets` folder in the same project folder as `index.html`. The game needs those files for its images and fonts.

## Run the console version

If you want to run the Python console version instead, open Terminal in the project folder and run:

```bash
python3 main.py
```

This requires Python 3. The browser game and console version are separate ways to play.

## Scenarios

1. Silent Emergency
2. Trapped on the Balcony
3. The Confession
4. The Party Call
5. The Crying House

## Project files

- `index.html` — standalone browser game, including its interface, styles, and gameplay logic.
- `assets/images/` — title and scenario images.
- `assets/fonts/` — fonts used by the browser game.
- `main.py` — console version of the game.
- `server.py` and `web/style.css` — original Python-served browser implementation.
- `scenarios.py` — supplementary scenario and image reference data.
- `functions.py` — reusable helper-function examples.
- `outputs/911_Every_Second_Matters_Project_Report.pdf` — project report.
- `voice_script_dispatcher_officer.txt` — dispatcher and officer dialogue for voice recording.

## Notes

- The standalone browser game stores progress in the browser on the device being used. Progress is not automatically shared between browsers or devices.
- The browser and console versions are separate implementations, so changes to scenarios may need to be made in both.
- The scenarios are fictional and are not a substitute for emergency-dispatcher training.

## Team

Alvard Grigoryan  
Elen Vardanyan  
Anahit Torosyan
