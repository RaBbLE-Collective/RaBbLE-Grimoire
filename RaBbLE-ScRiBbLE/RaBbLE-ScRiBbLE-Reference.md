# RaBbLE-ScRiBbLE reference

> Moved verbatim from the RaBbLE-ScRiBbLE README in S372, when READMEs were cut to overview, quickstart and doc map. Content below was **not re-audited** during the move: check a command or version against the code before relying on it.

## What is in it

| File | What it does |
|---|---|
| `index.html` | The app |
| `manifest.json`, `sw.js` | Install as an app, work offline |
| `src/js/RaBbLE-canvas-engine.js` | Pen input (pressure, tilt), pan and zoom, strokes, undo |
| `src/js/RaBbLE-render.js` | The glow renderer |
| `src/js/RaBbLE-toolbar.js` | Pen, eraser, text, colours, undo, clear |
| `src/js/RaBbLE-text-tool.js` | Tap to place a text box |
| `src/js/RaBbLE-store.js` | Saves the board to IndexedDB |

## Deploying

A push to `main` or `new-horizons` deploys the live site (`.github/workflows/deploy.yml`). `main` only receives release pull requests.
