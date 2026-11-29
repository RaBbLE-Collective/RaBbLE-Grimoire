# Thin shells: rendering lives in Aether and NeBuLA

```
status: in progress; first slice done S358 · owner: Mark (direction) · NeBuLA, Aether, World, Pocket, BaBbLE, Chrysalis
```

Mark (S358): all RaBbLE rendering code in Aether (CSS) and NeBuLA (drawing); every other app or page is a thin shell; prototypes and old code go to Chrysalis (finished) or Xperimental (still being tried). Builds on rulings 4, 10, 15, 21, 23 in `Unified-Entity/Unified-Entity-NeBuLA-Unification-Plan.md`. Native renderers stay native under the NeBuLA name: nebula_lite (Pocket, C) and nebula_glyph (terminal, Rust).

## Done (S358)

- Retired to `RaBbLE-Chrysalis/Chrysalis-Web/entity-renders/` with provenance: `<rabble-doors>`, `<rabble-floor>`, the Three.js graph, the Three.js entity backend, the Grimoire ring, the old minis, three NeBuLA examples, World's RC1 code (7 js, 3 css, loaded by no page) and World's Catalog.
- NeBuLA Studio retired to Chrysalis. Ball, Rave, Body rig, Fourier and Matrix moved into NeBuLA as High Entropy. `alive` renamed `nimbus`. Mark: canvas2d and the angle body are the current best.
- `<rabble-graph>` is one Canvas2D element; Crew minis and the infinity body are drawn by `rig-face.js`.

- World: OS page rebuilt on Aether, `unified.css`, `theme.css` and the legacy aliases removed. `spells/design-lint.py`: 0 errors on six members.

## Left, measured S358

| Where | What renders there | Next step |
|---|---|---|
| World `js/RaBbLE-face.js` | 3 rAF uses | Read first: page behaviour or drawing? |
| Pocket `portal.js` | 1,763 lines, 3 canvas contexts, 2 rAF | Move drawing into `<nebula-pocket>` / `<nebula-deck>`; keep flashing, pairing, API |
| ScRiBbLE `RaBbLE-render.js` | ink renderer (draws its own canvas today) | **Mark (S364, recorded S367):** the ink is rendered by NeBuLA; what it draws is the user's artifact, not a NeBuLA file. So move the stroke and glow renderer into NeBuLA (an ink part with a gallery specimen); ScRiBbLE keeps strokes, storage and export |
| OS displays web UI | own buttons and panels on tokens | use the Aether classes |
| World front page | nimbus, 44 fps at 6x throttle | Mark is building a proper portal: build it on `createEntityBody` or the GPU stage, not nimbus |
| ScRiBbLE brand mark | `createEntityMini('e-scribble')`; on v0.1.1-rc.1 (live since S367) it draws RaBbLE | **Needs Mark:** keep RaBbLE, or pick a Crew member or a mark |
| NeBuLA `high-entropy/` | 5 experiments, code unchanged | Graduate one at a time; the Ball first (ruled canonical as the `ball` profile) |
| NeBuLA nimbus | 7.6 ms JS per frame | Cheaper warped grid; tilt its globe and mesh with `elevation` |
| Grimoire `Unified-Entity/live/live.js` | reference rig | Reference, stays |
| BaBbLE prototypes and intake | U8 drifters | **Needs Mark:** Chrysalis-Web is public on push and BaBbLE has no remote, so check each file for private material first |
| Aether `--rabble-gradient-*` | no reader but one Xperimental demo | Keep for consumers or drop |
