# W2-5 evidence (S354): unified 2D web backend, part 1

- `world-before.png`, `world-after.png`, `world-before-after.png`: World `index.html` through dev-serve (headless, click to wake, boot done). Before = HEAD NeBuLA, after = unified rig (17 degrees, tilted portals, white eyes with pole outline, opening_clip, colour volume, infinity). Zero page errors.
- `golden-nebula/`: all fixtures from `golden/fixtures.json` captured from `examples/unified-golden.html` (profile `pocket_web`, stepped clock, seeded random) with `capture_web.py --surface nebula --canvas '#stage canvas[data-r=cvg]'`; `sheet.png` is a contact sheet. `device-vs-nebula-metrics.json` is the device crop diff: not meaningful yet (mesh, haze, bokeh and glass are not on the pocket_web profile's effect set until W2-7; the diff masks are empty), recorded for the baseline only.
- `device-vs-nebula-swap50-idle.png`: device swap 0.50 | nebula swap 0.50 | nebula idle at the same 466 px scale (fu_to_px 0.506).
- `deck/`: `test/deck.playwright.mjs` (D-1) against this backend: ALL PASS; the pocket screen is now centred and inside the round bezel.
