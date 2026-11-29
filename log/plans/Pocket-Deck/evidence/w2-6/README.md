# W2-6 evidence (S354): effect host, registry values, pocket_web, Pocket page on NeBuLA only

- `docked-rest-after-fix.png`: pocket_web docked at rest after the fix. Cause of the tilted right eye in W2-5's deck-1440.png: the boot shock sets `setExpr("joy", 2.4)` and `autoTick` returned early when `autonomous` is false, so the timed expression never expired and the docked Pocket stayed in joy (eyes mirrored at +-6 degrees, squashed to ry 97 from 130, portals +-8 degrees). Not a deliberate pose. Fix: a timed expression returns to calm even without the autonomous mind (`alive-backend.js autoTick`). Test: `unified.playwright.mjs` "docked rest".
- `stars-full.png`, `stars-shed.png`: backdrop.stars on the effect host at full, and after the yield ladder shed it (`effects.playwright.mjs`).
- `swap-depth-fade.png`, `swap-depth-fade-sheet.png`: the swap depth fade (proposed parameter); frame 2 of the sheet shows the faded band past the portal plane.
- `world-index.png`: World `index.html` through the :8080 dev server, boot done, no page errors (one 404 for a resource that existed before this work).
- `pocket-page-1440.png`: the Pocket page at http://localhost:8799/?nebula=local with local NeBuLA (the sign-in gate was lifted in the DOM only to show the real `<nebula-deck>` and that `<nebula-pocket>` mounts the `unified` backend; there is no test account here).
