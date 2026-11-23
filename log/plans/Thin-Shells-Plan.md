# Thin shells: rendering lives in Aether and NeBuLA

```
status: in progress; first slice done S358 · owner: Mark (direction) · NeBuLA, Aether, World, Pocket, BaBbLE, Chrysalis
```

Mark (S358): all RaBbLE rendering code in Aether (CSS) and NeBuLA (drawing); every other app or page is a thin shell; prototypes and old code go to Chrysalis (finished) or Xperimental (still being tried). Builds on rulings 4, 10, 15, 21, 23 in `Unified-Entity/Unified-Entity-NeBuLA-Unification-Plan.md`. Native renderers stay native under the NeBuLA name: nebula_lite (Pocket, C) and nebula_glyph (terminal, Rust).

## Done (S358)

- Retired to `RaBbLE-Chrysalis/Chrysalis-Web/entity-renders/` with provenance: `<rabble-doors>`, `<rabble-floor>`, the Three.js graph, the Three.js entity backend, the Grimoire ring, the old minis, three NeBuLA examples, World's RC1 code (7 js, 3 css, loaded by no page) and World's Catalog.
- NeBuLA Studio retired to Chrysalis. Ball, Rave, Body rig, Fourier and Matrix moved into NeBuLA as High Entropy. `alive` renamed `nimbus`. Mark: canvas2d and the angle body are the current best.
- `<rabble-graph>` is one Canvas2D element; Crew minis and the infinity body are drawn by `rig-face.js`.

## Left, measured S358

| Where | What renders there | Next step |
|---|---|---|
| World `css/RaBbLE-unified.css`, `RaBbLE-os.css` | 783 lines, 5 keyframes, 190 lines on the legacy `rc-`/`rd2-` names | Only `os.html` loads them. Rebuild that page on Aether classes, then delete both and Aether's legacy aliases |
| World `css/RaBbLE-theme.css` | 15 hex lines | Move what is still needed to Aether |
| World `js/RaBbLE-face.js` | 3 rAF uses | Read first: page behaviour or drawing? |
| Pocket `portal.js` | 1,763 lines, 3 canvas contexts, 2 rAF | Move drawing into `<nebula-pocket>` / `<nebula-deck>`; keep flashing, pairing, API |
| ScRiBbLE `RaBbLE-render.js`, `RaBbLE-scribble.css` | ink renderer (2 contexts), 5 hex lines | Ink is the app itself, so it likely stays; move the hex to tokens |
| ScRiBbLE brand mark | `createEntityMini('e-scribble')`, pinned to CDN 0.1.0 | On the next NeBuLA release it draws RaBbLE: pick a Crew member or a mark |
| NeBuLA `high-entropy/` | 5 experiments, code unchanged | Graduate one at a time; the Ball first (ruled canonical as the `ball` profile) |
| NeBuLA nimbus | 7.6 ms JS per frame | Cheaper warped grid; tilt its globe and mesh with `elevation` |
| Grimoire `Unified-Entity/live/live.js` | reference rig | Reference, stays |
| BaBbLE prototypes and intake | U8 drifters | **Needs Mark:** Chrysalis-Web is public on push and BaBbLE has no remote, so check each file for private material first |
| Aether `--rabble-gradient-*` | no reader but one Xperimental demo | Keep for consumers or drop |
