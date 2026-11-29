# RaBbLE-NeBuLA-Identity-Audit-0.1.0.md

```
transcribe ~ nebula >> every 0.1.0 component rendered and graded for RaBbLE feel vs AI tells // %AUDIT_S356%
```

> Purpose: let a model (or Mark) raise the RaBbLE identity of each NeBuLA component and cut the vibe-coded tells, with grades that say what to change, not only how bad it is.
> **S358:** both `examples/gallery.html` pages are replaced by `RaBbLE-NeBuLA/gallery/` (`stage.html?c=<id>`, see `RaBbLE-NeBuLA-Gallery.md`). Aether ids `keys` and `hard` folded into `buttons`, `cards`, `inputs`, `tabs`. The `-key`, `-plate` and `-hard` alias classes below were never released and are removed: use `.rabble-btn`, `.rabble-card`, `.rabble-input`.
> Renders: `RaBbLE-NeBuLA/gallery/0.1.0/*.png`, made with `RaBbLE-NeBuLA/examples/gallery.html?c=<id>` (headless Chromium, software GL, 1280x800, S356).
> Source rendered: NeBuLA `new-horizons` at `696e904` plus the S356 Deck/orbit work (release tag `v0.1.0` is the baseline; later commits only add `<nebula-pocket>` orbit glass and Deck button changes). Palette: `RaBbLE-Agent/RaBbLE-Palette.md`. Identity rules: `RaBbLE-NeBuLA-Identity.md`, `RaBbLE-NeBuLA-EyeStates.md`, `RaBbLE-Frontend-Guide.md` (rules: palette vars only, no raw hex).

**Honesty notes.** Stills cannot show motion, so "restless, babbling" motion is graded from code only and marked `(code)`. Software GL makes the Three.js ones slow, so their framing is graded as seen. Things not rendered are listed at the end as UNGRADED, not guessed. `entity-alive` rendered no face in the gallery (see its card); that is a finding to chase, not a grade.

---

## How to read the grades

Each component gets two scores and a letter.

- **R (RaBbLE feel), 1 to 5.** 5 = could only be RaBbLE. 1 = could be any app.
- **T (AI tells), 1 to 5.** 5 = reads vibe-coded at a glance. 1 = no tells.
- **Letter.** A: ship as the reference. B: small fixes. C: recognisable but generic in places, fix before it represents the brand. D: rework. Letter is driven by R high and T low.

### What counts as RaBbLE (raise R)
1. The entity grammar: two portals, two eyes, no pupils, no lid cuts, portals on a diagonal, cyan and magenta as opposite poles (`EyeStates.md`). The cell word and kernel idea (set, MSB, LSB) as a real visual motif.
2. Palette discipline: only Aether tokens. Void backgrounds, luminosity hierarchy, no pastels, no grey on grey, off-white never pure white.
3. Hardware and instrument honesty: things that look like parts of a device (vents, sockets, ridged wheel, seams), not cards.
4. Outrun grid and horizon, used as structure, not wallpaper.
5. Specific, odd, named things: organ names, glyphs that mean something in the Grimoire, state words from the entity (`calm`, `curious`...).
6. Behaviour that is restless and entropy-driven, not looping decoration (`code`).

### What counts as an AI tell (raise T). Fix these on sight.
| Tell | What it looks like here | Fix |
|---|---|---|
| T1 Generic space wallpaper | Uniform tiny star specks on dark, bokeh blobs | Make the field structural: tie density, drift and colour to an entropy value or a Grimoire fact; or use the outrun grid |
| T2 Same-size dots in a ring | Equal nodes, equal halos, random scatter | Size and position carry data (kind, age, owner); fixed layout rules, not `Math.random` |
| T3 Stock symbol icons | `◈ ⬡ ▣ ✦ ◖` as door glyphs, rune strips of unicode symbols | Draw a RaBbLE glyph set on the 8x8 kernel grid (see EyeStates), one glyph per organ |
| T4 Placeholder copy | `threshold 1`, `watching`, lorem-flavoured labels | Use organ names and real states; if there is no real label, show nothing |
| T5 Off-palette colour | Blues and purples near the palette but not in it (`#3377ee`, `#7744cc`, `#1a4aaa`...) | Resolve every colour from Aether tokens or the palette module; delete the constant |
| T6 Glow as the only idea | Soft bloom on everything | Glow only on the thing that is active; give the rest a hard edge |
| T7 Gradient border on a rounded rectangle | Gradient outline pill/card | Use a seam, a bevel, a socket or a bracket shape from the hardware vocabulary |
| T8 Spinner geometry | Concentric thin rings with a centre dot | Replace with an entity cell or a portal pair that actually reflects state |
| T9 Unstyled leftovers | Default-font text dumped at 0,0, unstyled labels | Every label uses Aether type tokens and a position rule |
| T10 Em dashes and chatty comments | `—` in comments and copy, "This is where..." prose | Colons, periods, middle dots; comments say why, one line |
| T11 Cyan only, or violet only | One accent carries everything | Two poles: cyan and magenta opposed; violet is tertiary, pink is horizon |
| T12 Everything centred and symmetric | Single object centred in a void | Place with the diagonal and the opposed poles; let things sit off-axis |

### Measured evidence (grep over `src/`, S356)
- 210 raw `#rrggbb` literals in `src/`. 66 of them (34 distinct values) are not in the canonical palette. Rule broken: "never raw hex".
- Raw hex by file: `ui/entity-mini.js` 47, `elements/floor.js` 26, `elements/graph.js` 26, `backends/alive-backend.js` 31, `effects/ambient-field.js` 22, `ui/grimoire-eye.js` 7, `backends/threejs-backend.js` 7, `effects/_palette.js` 5 (the sanctioned fallback), `ui/grimoire-ring.js` 3.
- Token users (good): `elements/deck.js` 55 `var(--rabble-*)`, `elements/pocket.js` 16, `backends/alive-backend.js` 20.
- Em dashes in source: `threejs-backend.js` 32, `ambient-field.js` 16, `doors.js` 11, `element.js` 9, `entity-mini.js` 8.
- Off-palette blues that signal "AI blue-purple gradient": `3377ee 4499ff 2255cc 112299 0d2277 0a1a55 1a4aaa 5533aa 7744cc 9944dd aabbee ccddff ddeeff` (entity-mini, floor, graph, backends).

---

## Grade table

| Component | R | T | Grade | One-line verdict |
|---|---|---|---|---|
| `<nebula-pocket>` | 5 | 1.5 | A- | The reference. Entity, ring and mesh are unmistakably RaBbLE |
| `<nebula-deck>` | 4 | 2 | B+ | Real hardware vocabulary; button caps and glow outline are the remaining tells |
| `<rabble-entity>` canvas2d | 4 | 2.5 | B | Strong portals and eyes; bokeh haze is stock |
| `<rabble-entity backend="alive">` | n/a | n/a | INCOMPLETE | Rendered haze and dust, no face, in the gallery |
| `<rabble-entity backend="threejs">` | 2.5 | 4 | C- | Oversized bubbles, white and pastel particles, wrong framing |
| `<rabble-floor>` | 3 | 3.5 | C | Equal dots, unstyled labels, raw hex |
| `<rabble-graph>` | 3 | 3.5 | C | Same as floor (near duplicate code) |
| `<rabble-doors>` | 3 | 3.5 | C | Placeholder `threshold N`, stock unicode glyphs, cyan only, no core in view |
| `ui.createEntityMini` | 3.5 | 3 | B- | Right idea (one being per organ), colours off-palette, too small to read |
| `ui.createGrimoireEye` | 2.5 | 3.5 | C | Near invisible at rest; "RaBbLE watching" placeholder |
| `ui.createAmbientEye` | 2 | 4 | C- | A loading spinner |
| `ui.createGrimoireRing` | 3 | 4 | C | Rune strip is unicode symbols, not runes |
| `effects.starfield` | 2 | 4.5 | D+ | The most generic thing in the package |
| `effects.haze/streaks/constellation` | 3 | 3 | C+ | Sparse; one streak seen; barely there |
| `effects.ambientField` | 4 | 2 | B+ | Outrun horizon grid is identity; hex in code, particles dim |

---

## Component cards

Each card: image, what is RaBbLE, tells found, and **model instructions** (do exactly these).

### 1. `<nebula-pocket>`  A-  (R 5, T 1.5)
![pocket](gallery/0.1.0/pocket.png)
- RaBbLE: round glass as an instrument, cyan to magenta ring split, entity at the centre, mesh nodes bracketing each side, hardware buttons on the bezel, clock in the display face. Tokens only (16 `var(--rabble-*)`, 0 hex).
- Tells: the power and music badges are generic circle icons (T3). The wifi glyph with "sCoRE" is the only text mark and is small. Ring is a smooth gradient (T6 mild).
- Do: replace badge glyphs with kernel-grid glyphs from the same set used for doors (see Doors). Keep ring gradient but hard-stop the split at the portal diagonal so cyan and magenta are poles, not a blend. Do not add more glow. Keep this as the visual reference for every other component.

### 2. `<nebula-deck>`  B+  (R 4, T 2)
![deck](gallery/0.1.0/deck.png)
- RaBbLE: vents, sockets, shoulder tabs, side-mounted thumb wheel, power in a socket, cradle that docks the Pocket. 55 token uses, 0 hex.
- Tells: all face buttons are identical glowing rounded caps with a coloured outline (T7, T6); the screen is a black rectangle in the gallery (no content, so no identity). The magenta to cyan gradient edge is the generic "neon outline".
- Do: give A/B/X/Y caps a matte surface with only the label coloured; light a cap only while pressed (glow only on active). Give the D-pad a cross cut as a single plate, not four pills. Print small engraved labels (SELECT, START) in the mono face, no pill outline. Fill the screen slot in the gallery with a real Flasher page screenshot so the render shows the system, not a void.

### 3. `<rabble-entity>` canvas2d  B  (R 4, T 2.5)
![entity canvas2d](gallery/0.1.0/entity-canvas.png)
- RaBbLE: white eyes inside cyan and magenta portals, no pupils, diagonal placement, opposed poles. This is the identity.
- Tells: the haze is soft translucent circles in mixed pastels (bokeh), which reads as a stock nebula (T1, T5); the entity is small and centred in a void (T12).
- Do: restrict particle colours to cyan, magenta, violet, pink from tokens; remove greys and whites. Drive count, size spread and drift from entropy (state), so calm is sparse and hard-edged and curious is dense. Replace circle bokeh with hard-edged small squares or short lines for most particles; keep soft glow for at most 10 percent. Let the layout in a full-page host sit off-axis along the diagonal.

### 4. `<rabble-entity backend="alive">`  INCOMPLETE
![entity alive](gallery/0.1.0/entity-alive.png)
- Rendered a vignette and dust only, after 25 s, in headless Chromium with software GL. The same backend draws the face correctly inside `<nebula-pocket>`, so this is either a missing attribute or boot requirement when mounted bare, or a headless timing issue.
- Do: mount it as the Deck does (`profile`, snapshot hooks) in the gallery and re-render; if a bare `<rabble-entity backend="alive">` should show a face, that is a bug to file. Then grade. Note `alive-backend.js` carries 31 hex literals and 16 `rgb(` strings to move to tokens.

### 5. `<rabble-entity backend="threejs">`  C-  (R 2.5, T 4)
![entity threejs](gallery/0.1.0/entity-threejs.png)
- RaBbLE: the portal-and-eyes shapes survive.
- Tells: giant white eyes fill the frame, hundreds of pastel and grey translucent bubbles in the foreground (T1, T5, "no pastels"), flat polygon halos, no depth hierarchy. Looks like a screensaver.
- Do: fix camera framing so the entity is the size of the canvas2d one. Cap particles to the canvas2d density. Particle colours from tokens only; delete the grey and white bubbles. Use the same hard-edge and soft-glow split as card 3. Clean 7 hex and 32 em dashes in `threejs-backend.js`. If this backend cannot match the canvas2d look, mark it experimental in the API doc rather than ship it as an option.

### 6. `<rabble-floor>`  C  (R 3, T 3.5)
![floor](gallery/0.1.0/floor.png)
- RaBbLE: the entity at the centre, owner colours from a bilinear magenta to cyan field.
- Tells: eight identical dots with identical halos scattered at random radii (T2); labels render as an unstyled list at the top-left in a default look (T9; part of this may be the host page's CSS, so verify inside World); 26 hex values with `#1a2a44`-style navy edges (T5).
- Do: size nodes by document weight, place by owner angle with a fixed seed (no `Math.random`). Put labels beside nodes with `--rabble-font-mono`, `--rabble-muted`, brighter when focused. Resolve all colours through the palette module. Delete the duplicate code shared with graph (see below).

### 7. `<rabble-graph>`  C  (R 3, T 3.5)
![graph](gallery/0.1.0/graph.png)
- Same findings as floor. Edges are barely visible dark navy (T5). The API doc already calls these near duplicates.
- Do: merge floor and graph into one module with two layouts. Edges in `--rabble-border` brightening to owner colour on focus. Node shape varies by kind (circle, square, diamond), not only colour.

### 8. `<rabble-doors>`  C  (R 3, T 3.5)
![doors](gallery/0.1.0/doors.png)
- RaBbLE: doors orbit a core, depth by size and brightness, Aether vars (0 hex).
- Tells: every door says `threshold N` (T4); glyphs are stock Unicode shapes (T3); cyan only (T11); the central core was not visible in this render (T9, check).
- Do: default labels from organ names (Aether, NeBuLA, sCoRE, OS, Pocket, World...). Draw each door glyph as an 8x8 kernel cell in a shared glyph set (same set used in the Pocket badges). Colour doors by organ with the cyan or magenta pole from the entity table; keep violet for the active door. Render the core as a portal pair, not an empty centre.

### 9. `ui.createEntityMini`  B-  (R 3.5, T 3)
![entity mini](gallery/0.1.0/ui-mini.png)
- RaBbLE: one being per organ with distinct palettes, twin eyes in slits.
- Tells: 47 hex, including off-palette blues (`3377ee 1a4aaa 7744cc 9944dd`) (T5); very small, so only the colour reads; haze is bokeh again (T1).
- Do: define each organ's pole pair from tokens (`left`, `right` from magenta, cyan, violet, pink, green only) and generate haze from the same pair. Render at 2x with hard-edged eyes. Add a distinguishing silhouette per organ (portal tilt angle or slit width) so they differ by form, not only hue.

### 10. `ui.createGrimoireEye`  C  (R 2.5, T 3.5)
![ui eyes](gallery/0.1.0/ui-eye.png)
- Left item in the image. Almost invisible at idle, captioned "RaBbLE watching" (T4, T9). Single violet colour (T11).
- Do: draw it as one portal plus one eye, cyan or magenta by side. Caption from state, not a fixed string. Make idle visible at the same contrast as the Pocket eyes.

### 11. `ui.createAmbientEye`  C-  (R 2, T 4)
- Middle item. Two thin rings, one dashed, a violet dot: a loading spinner (T8, T12).
- Do: replace with the entity cell glyph (set bracket plus two eyes) at small size, driven by `setEntityState`. Delete the concentric rings.

### 12. `ui.createGrimoireRing`  C  (R 3, T 4)
- Right item. Ring with a strip of Unicode symbols (`◈∿❍※◇◆⌘...`) described as runes (T3).
- Do: generate real glyphs from the kernel grid, one per Grimoire doc kind, and set them on the ring. Delete the Unicode symbol strip. Ring stroke from `--rabble-violet`, tick marks from `--rabble-muted`.

### 13. `effects.starfield`  D+  (R 2, T 4.5)
![starfield](gallery/0.1.0/fx-starfield.png)
- Uniform tiny specks on dark. This is the generic AI wallpaper (T1) and the most replaceable part of the package.
- Do: either retire it behind the outrun grid, or make it carry meaning: star count and brightness from live Collective activity (commits, sessions), colour from owner poles, with a few larger anchor stars for the organs. Remove cursor-parallax-only behaviour as the only interaction.

### 14. `effects.haze / streaks / constellation`  C+  (R 3, T 3)
![deepfield](gallery/0.1.0/fx-deepfield.png)
- Very low contrast navy and maroon haze, one red streak at the top-left, tiny specks. Almost nothing reads (T1).
- Do: raise haze to palette-correct magenta and cyan at low but visible alpha, anchored to the horizon grid; make streaks the entity's signal (travel between organ nodes). Constellation lines only between meaningful nodes.

### 15. `effects.ambientField`  B+  (R 4, T 2)
![ambient field](gallery/0.1.0/fx-ambient.png)
- RaBbLE: outrun horizon grid with perspective, a few particles. The structural idea is right.
- Tells: grid lines are very dim; particles are faint blobs (T6 inverted: too timid); 22 hex and 16 em dashes in code.
- Do: brighten the horizon line and nearest grid lines to `--rabble-magenta` at about 30 percent, fade to void upward; particles hard-edged and palette-only; move colours to tokens.

---

## Cross-cutting rules for a model improving these

1. **One colour source.** `effects/_palette.js` reads Aether vars with a fallback table; every component imports it. Delete all other `#rrggbb` and `0xrrggbb` literals except that fallback table. Success check: `grep -rE "#[0-9a-fA-F]{6}" src | grep -v _palette.js` returns nothing.
2. **One glyph set.** Draw 8x8 kernel glyphs once (Grimoire EyeStates cell word) and reuse them for door glyphs, ring runes, Pocket badges, Deck labels. No Unicode symbols as icons.
3. **Hard edge by default, glow when active.** Particles and shapes are hard-edged; bloom only on the focused or speaking element.
4. **Poles, not gradients.** Cyan and magenta are opposed poles placed on the diagonal. Violet is tertiary, pink is horizon. Do not blend them into a rainbow gradient except in the Pocket ring, which is a defined signature.
5. **Copy is data.** Labels come from organ names or entity state. No placeholders. If nothing real exists, render nothing.
6. **No em dashes** in copy and comments; one-line comments that say why.
7. **Entropy drives density.** Counts, size spread and drift come from the entity state value, so calm looks different from curious without a new asset.
8. **Pocket and Deck are the reference.** Before changing a component, put its render next to `pocket.png` and ask what a person would say is the same hand.

## Re-run

```bash
bash RaBbLE-Grimoire/spells/dev-serve.sh        # serves NeBuLA examples on :8080
# open http://localhost:8080/gallery/stage.html?c=<id>
# ids: entity-canvas entity-alive entity-threejs floor graph doors pocket deck ui-mini ui-eye fx-starfield fx-deepfield fx-ambient
```
Re-score after each change: R up, T down, same rubric. A component graduates to A when it has no T5, T9, T10 findings and R is 4.5 or higher.

## UNGRADED (not rendered here)
- Studio (`studio/`): a tool UI, not a component; grade it on its own page.
- Non-visual or not mountable in a still: `AnimationFilter`, `EntropyAttractor`, `EntropyShader` (needs a Stream or GL host), `PatternGenerator`, `BootSequence`, `Stream`, `Runtime`, backends other than those mounted above, `unified-backend`, `rig-face`, `eye-behavior`. Grade them by their effect inside the components above; the `Pocket` and `entity-canvas` cards already cover most.
- Motion quality of all components (needs video or a frame capture series).
- `examples/*.html` pages other than `deck.html` and `gallery.html`.

---

## Re-grade after S356 pass

Source: NeBuLA `new-horizons` at the S356 commits (colour source, components, glyph proposal). Renders: `gallery/after/*.png` (same gallery ids, 1280x800, software GL, three.js at 25 s). Stills only: motion, hover states and the Pocket/Deck are not re-graded here. Pocket and Deck were not touched (other tracks own `pocket.js`, `orbit-glass.js`, `deck.js`), so their grades stand.

### Success checks
- `grep -rE "#[0-9a-fA-F]{6}|0x[0-9a-fA-F]{6}" src` outside `effects/_palette.js` (the only fallback table now; `puppet/palette.js` imports it), `orbit-glass.js` and the generated `registry/entity.generated.js` returns nothing. The generated file is rebuilt from the registry and Palette and was not hand-edited.
- Em dashes removed from every `src/` file except `deck.js`, `pocket.js`, `orbit-glass.js` (not mine to touch).
- Placeholder copy gone: no `threshold N`, no `watching` caption, no door glyphs, no rune strip.

### Before and after

| Component | Before R / T | After R / T | Grade | What changed | What is left |
|---|---|---|---|---|---|
| `<rabble-entity>` canvas2d | 4 / 2.5 | 4 / 2 | B+ | Particle ramp from tokens (cyan, magenta, violet, pink and two dimmer steps each); hard-edged squares, soft glow on 10 percent; entropy sets how many are live; portal fill is the void token | Still small and centred in a void (T12); that is host layout, not the element |
| `<rabble-entity backend="alive">` | INCOMPLETE | 4 / 2.5 | B | Resolved: a bare alive entity is dormant until `boot()` runs (by design); the gallery now boots and skips so it renders. Hex fallbacks in its CSS come from the palette module | Not compared against Pocket by a person; the white-alpha glow textures are tinted by material colour and left |
| `backend="threejs"` | 2.5 / 4 | 3.5 / 2.5 | B- | Root cause of the giant framing: the host draws the canvas at 2.35x overscan, so the camera now backs off by that factor (face is about 15 percent of host height, like canvas2d); 240+90 billboard squares (was 900+320 spheres); token colours only, no white or grey; count follows entropy; the frame loop no longer reads layout | Faceted ellipse halos still visible up close; still not guaranteed to match canvas2d in motion |
| `<rabble-floor>` | 3 / 3.5 | 3.5 / 2.5 | B- | Fixed seeded layout by owner sector; node size by weight (doc weight, else edge degree); shape by kind (circle, square, diamond); owner colour snaps to a palette pole instead of a bilinear blend (the blend produced an off-palette blue); labels styled with the mono token (zero-specificity, so World still wins); idle halo off; edges in the border token, owner colour on focus | Hover and select were not exercised in a still |
| `<rabble-graph>` | 3 / 3.5 | 3.5 / 2.5 | B- | Same as floor, through the shared `elements/_graph-shared.js` | Not merged into one element: the two still duplicate their eye and interaction code (about 300 lines); the shared module covers everything that decides how a node looks |
| `<rabble-doors>` | 3 / 3.5 | 3.5 / 2.5 | B- | Organ names (Aether, NeBuLA, sCoRE, OS, Pocket, World); no glyphs; door is a flat portal slit in the entity's grammar; cyan and magenta poles alternate; violet and glow only on the active door; core is the entity's portal pair (cyan portal above the left eye, magenta below the right, white eyes) | Glyphs wait for Mark's pick; default doors do not link to real organ URLs |
| `ui.createEntityMini` | 3.5 / 3 | 4 / 2.5 | B | Poles per organ from tokens (magenta, cyan, violet, pink, green only), haze and dots derived from the pair, hard square dots, no glow unless `active`, silhouette per organ (gap, eye height, portal width, tilt) | At small size the forms are subtle; `ec-*` classes still have no stylesheet in this repo |
| `ui.createGrimoireEye` | 2.5 / 3.5 | 3.5 / 2 | B | One portal plus one eye, cyan (portal above) or magenta (below) by `side`; no pupil, no lid; blink squashes the eye; caption only when `setState(word)` is given a state word; own stylesheet (nothing defined the old classes) | Not wired to a live entity state |
| `ui.createAmbientEye` | 2 / 4 | 3.5 / 2 | B- | Spinner replaced by the entity cell: set bracket, two portals, two eyes from the cell word; `setCell('001')` and a provisional `setEntityState` (calm and idle round brackets, anything else square) | The state-to-cell mapping is mine and provisional; Mark should rule on it |
| `ui.createGrimoireRing` | 3 / 4 | 3.5 / 2.5 | C+ | Unicode runes removed; 12 neutral square marks; ticks in the muted token; own stylesheet with reduced-motion off switch; stronger outer ring | Runes return when a glyph set is chosen |
| `effects.starfield` | 2 / 4.5 | 3.5 / 2.5 | B- | Now the Collective sky: seeded stars above the ambient-field horizon, cyan and magenta poles, six organ anchor stars on the diagonal with their names, `activity` (0..1) sets live star share and anchor brightness, cursor only lights the nearest anchor | `activity` is a parameter: nothing feeds it commit or session counts yet |
| `effects.haze / streaks / constellation` | 3 / 3 | 3.5 / 2.5 | B- | Haze is a visible magenta horizon glow plus cyan and violet up the diagonal; streaks travel between organ anchors; constellation links the anchors in a chain and the cursor reaches only anchors | Streak rate and haze strength were judged on one still |
| `effects.ambientField` | 4 / 2 | 4.5 / 1.5 | A- | Horizon band fading to void upward, one hard horizon line, floor lines brightening toward the viewer (about 30 percent magenta at the nearest), violet fan lines, hard-edged token particles | Needs a motion check for the half-rate path |
| `<nebula-pocket>`, `<nebula-deck>` | 5 / 1.5, 4 / 2 | unchanged | A-, B+ | Not touched | Pocket badges and Deck caps wait for the glyph set and the Deck pass |

### What was refused
- The shared 8x8 glyph set. `examples/glyph-proposal.html` shows four candidate renderings (Pixel, Contour, Cell kernel, Seal) of one shared bitmap set for the six organs, 12 ring runes and the Settings Orbit items; render at `gallery/after/glyph-proposal.png`. Calibrate is drawn as a spirit level in every set by Mark's ruling. The bitmaps themselves are first drafts and share a drawing across sets, so the choice is about rendering and grammar first. Until Mark picks, doors have no glyphs and the ring has neutral dots.

### Tests (S356, `PLAYWRIGHT` pointed at a 1.61 package, since the repo has none)
- `test/alive.playwright.mjs`: all pass. `test/deck.playwright.mjs`: all pass.
- `test/unified.playwright.mjs`: 4 fail, none from this pass. Three are the swap timing checks (the arc is 0.6 s since S355; the test still expects 0.4 s) and one is the `backdrop()` check. `test/effects.playwright.mjs` fails on the stars effect never enabling; the same failure reproduces on a build of the commit before this pass.
- `test/orbit.playwright.mjs` not run (track B owns it).

### Open
- Choose a glyph set, then draw the doors, ring runes, Pocket badges and Orbit items from it.
- Merge floor and graph into one element if it is wanted; today only the look is shared.
- Feed `starfield` `activity` from real Collective data; map ring runes to doc kinds.
- Fix the stale swap-timing and stars-effect checks in `unified` and `effects`.
- Motion, hover and perf (DPR cap, entropy-driven counts at 1000 entities) were not measured.
