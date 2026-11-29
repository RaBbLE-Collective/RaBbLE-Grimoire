# Pocket Deck plan (S354)

Date: 2026-11-20. Session S354 (Opus orchestrating, Sonnet fan-out). Branch `new-horizons` everywhere.
Folds in: `log/handoffs/HANDOFF-S353-Unified-Entity-Wave2.md` (wave 2) and `log/plans/Unified-Entity/Unified-Entity-NeBuLA-Unification-Plan.md`.
Source sketches: Mark's notebook, 2026-11-20 (two pages, "control/display surface", "virtual Pocket mirror", "game controller like buttons").

## What Mark asked for
The Pocket page (`RaBbLE-Pocket/companion-app/web`, pocket.joinrabble.world) becomes the **Pocket Deck**: a virtual handheld management device, the basis of a possible physical cyberdeck later.

1. **The Deck is a NeBuLA renderable device** (`<nebula-deck>`): a handheld body drawn by NeBuLA, with a control/display surface (screen), game-controller buttons, and a C-shaped cradle on the right that holds a round Pocket.
2. **The mock Pocket is a NeBuLA renderable device** (`<nebula-pocket>`): it sits in the cradle and **mirrors what the real Pocket draws**, rendered by the unified web backend with the `pocket_web` profile. It is display only: the old round-screen Orbit control UI moves to the Deck screen.
3. **The Deck drives both** the mock and the real Pocket with one state, so the page shows parity between NeBuLA (web) and NeBuLA lite (device).
4. The Wi-Fi and setup pages move into the Deck screen as panels. A **Debug** window (log + command line) toggles on and off.
5. A **drawer** lists the account's paired Pockets. When a Pocket connects over USB it moves from the drawer into the cradle.
6. A **Captures** panel lists, reads, marks done and deletes captures on the Pocket (`>notes` console commands, firmware `rabble_notes_console.c`).

## Rulings (Mark, S354)
- **D1 Mock IMU = fixed pose, docked.** The mock behaves as if the Pocket lies screen down in the cradle: zero roll, no IMU sway. The real Pocket gets the same docked mode while parity runs (`>entity.imu=dock`), so frames compare pixel for pixel.
- **D2 Mirror = state mirror + shot check.** The Deck sends one entity state to both renderers. A Parity action pulls a real frame with `>shot` (rgb565, `rabble_shot.c`) and shows it beside the mock with a diff. No live framebuffer streaming.
- **D3 Device gate cleared.** The Pocket core/apps reorg no longer gates W2-3/W2-12/W2-14. Device work lands on `new-horizons` in `firmware/` only (no branch switching in a tree other agents are using).
- **D4 Agents may flash and shoot (Mark, S354), never overwriting Wi-Fi or the sCoRE key.** Only one agent at a time owns `/dev/ttyACM0` (the device agent). Before the first flash, back up the `nvs` partition with `esptool read_flash` to `~/.config/rabble/pocket-nvs-backup-<date>.bin` (chmod 600, never in git: it holds the Wi-Fi password and the key). Flash only with Mark's script `bash RaBbLE-Grimoire/spells/flash-pocket.sh --mode keep --board <board>` (firmware only, no login, no console writes, token and settings kept). Never `erase-flash`, never write the `nvs` range, never change `partitions.csv`, never send `>wifi.*`, `>wifi.forget`, `>beam.token=` or `>power.reset`. After every flash, `>status` must still report Wi-Fi configured and a beam token; if not, stop and report. Debug with `ops/pocket-shot.py`.

- **D7 Swap retune (Mark, S354, after seeing 0.4 s on the device; BUILT S355: 0.6 s, arc_fu 75 to 50, flashed keep mode; awaiting Mark): 0.6 s, and the eyes separate too much while transitioning.** Set the duration to 0.6 s and cut the outward bow of the portals (the head-on depth arc, about 38 px now; move_proof's min well gap is 65 px at 0.4 s) so the eyes stay closer, while keeping no-touch, the hidden middle and fixed draw order. Show Mark before and after.
- **D5 Swap is 0.4 s (built, then superseded by D7; Mark, S354, after seeing it on the device; "too slow"; first 0.7 s, then "like 0.4s").** Supersedes the 1.45 s portal swap duration everywhere (registry `moves.portal_swap`, web and device), keeping the depth arc, the hidden middle and the no-touch rule. The turn is unchanged.
- **D6 The Pocket runs undocked (Mark, S354).** Live IMU: roll and tilt stay on. D1 is narrowed: the Deck docks the real Pocket (`>entity.imu=dock`) only for the moment of a Parity capture and returns it to `live` straight after; connecting never docks it. When undocked, the mock follows the real Pocket's roll and elevation reported in `@entity`. Dock is a 5 s lease (renewed by the Deck during a capture) and drops to live when the console disconnects, so it can never stick (Mark's report: it stayed docked after a disconnect). `@entity` carries everything the device draws so the mock can mirror it fully.
- Mark likes the parity view (S354).

## Layout (from the sketch)
```
 ┌──────────────────────────────┐
▐│ ┌─ status strip ───────────┐ │╲
 │ │ name · Wi-Fi · RaBbLE · fw│ │ ╲___
 │ ├──────────────────────────┤ │    (   ◯  )  ← cradle: mock Pocket (or the real one's mirror)
 │ │   panel (tabbed screen)  │ │▌ ← USB-C tab
 │ └──────────────────────────┘ │ ___/
 │  ◯ ◯          ═╬═           │ /
 │  ◯ ◯           ║            │╱
 └──────────────────────────────┘
   face buttons (left)  D-pad (right)
```
Body: rounded rectangle with a double outline (depth bevel), a small shoulder tab on the left edge, a semicircular cradle cut into the right edge with a USB-C tab on its inner wall. D-pad arms are capsules (sketch, bottom of page 2). Colours and fonts from Aether tokens (Palette only).

### Controls (Opus default, Mark can change)
| Input | Keyboard | Action |
|---|---|---|
| D-pad up/down | arrows | move between panels (Flash, Wi-Fi, Setup, Captures, Entity, About) |
| D-pad left/right | arrows | move within a panel (list rows, fields) |
| A | Enter | select / confirm |
| B | Esc | back |
| X | `` ` `` | toggle Debug window |
| Y | `p` | Parity shot (real frame vs mock) |
| left shoulder tab | `d` | open the drawer |

## Component contract (both agents build against this; changes go here first)

### `<nebula-deck>` (RaBbLE-NeBuLA `src/elements/deck.js`, exported as `NeBuLA.elements.Deck` and registered as a custom element)
- Draws the body, bevel, buttons, D-pad, cradle and USB-C tab (Canvas2D or SVG inside shadow DOM, NeBuLA owns the drawing; sizes from one layout table, no magic numbers spread around).
- Slots (light DOM, the host page owns the content): `slot="status"` (status strip), `slot="screen"` (panel area), `slot="cradle"` (holds a `<nebula-pocket>`), `slot="drawer"` (paired Pockets).
- Attributes: `docked` (a Pocket is in the cradle; drives the dock animation), `cable` (`out` | `in` | `flow`; USB activity on the tab), `drawer-open`, `pressed` (reflects the button held).
- Events (bubbling, composed): `deck-button` `{detail:{button:'up'|'down'|'left'|'right'|'a'|'b'|'x'|'y'|'shoulder', phase:'down'|'up'}}`. Keyboard mapping above is built in (`keyboard` attribute turns it on; default on).
- Added by D-1 (S354): attributes `layout` (`auto`|`wide`|`tall`; auto goes tall under 720 px, the cradle tucks lower on the body), `quality` (`high`|`low`); event `deck-dock` `{detail:{docked}}`; method `press(button, ms)`. The shoulder button only emits `deck-button`; the host toggles `drawer-open`. `NeBuLA.elements.Deck` / `.Pocket` are the class refs.
- Methods: `dock(fromRect)` (animates a Pocket from a drawer rect into the cradle, resolves a Promise), `undock()`, `flash(progress 0..1)` (progress ring around the cradle).
- Effects (glow, cable flow, button press) are NeBuLA effects with a quality setting; the Deck respects `prefers-reduced-motion`.

### `<nebula-pocket>` (RaBbLE-NeBuLA `src/elements/pocket.js`)
- A round Pocket body (bezel, side buttons as in the sketch) around a 466x466 logical screen.
- The screen mounts the unified web backend with the `pocket_web` profile (W2-5/W2-6). Until W2-6 lands it mounts the `alive` backend as is.
- Attributes: `profile` (default `pocket_web`), `imu` (`dock` default: fixed pose, D1; `live` reserved), `board` (`1.75C` | `1.75B`, bezel only).
- Added by D-1 (S354): `backendName` getter (`unified` | `alive`), event `pocket-ready`. The renderer is chosen in one function, `mountEntity()` in `pocket.js` (uses `createUnified(host,{profile})` when `src/backends` exports it, else `alive`). The GL context is created with `preserveDrawingBuffer` so `snapshot()` can read it.
- Methods: `setState(state)` with the same state object the Deck sends to the real Pocket (below); `snapshot()` returns an `ImageData` at 466x466 for the parity diff; `compare(imageData)` returns `{diff: ImageData, score}`.

### Entity state (one object, two transports)
`{pose, mode, swap, turn, look:{x,y}, audio:[levels], t}` with names from the registry vocabulary (`RaBbLE-Grimoire/registry/entity/rabble.entity.json`). The web side calls `pocket.setState(s)`; the real side sends console lines:
`>entity.pose=<name>` · `>entity.swap` · `>entity.turn` · `>entity.imu=dock|live` · `>entity.state?` → `@entity {json}`. The firmware agent adds these (gate cleared, D3).

## Fan-out
| Wave | Agent | Model | Repo / files | Depends on |
|---|---|---|---|---|
| A | **W2-5 unified web backend, part 1** (as in HANDOFF-S353) | sonnet | NeBuLA `src/backends/` | W2-2 (done, a6fe0d8) |
| A | **D-1 Deck + Pocket elements** | sonnet | NeBuLA `src/elements/deck.js`, `pocket.js`, `src/index.js` exports, `examples/deck.html` | contract above |
| A | **D-2 Deck page** (panels, drawer, Debug, Captures, Parity UI) | sonnet | Pocket `companion-app/web/public/` | contract above |
| A | **W2-3 + W2-12 + entity console** (gate cleared) | sonnet | Pocket `firmware/`, Grimoire `registry/entity/gen/c.py` | W2-1 |
| A | **W2-4b golden retune** | sonnet, lower | Grimoire `registry/entity/golden/` | W2-4 |
| B | **W2-6 pocket_web profile** → `<nebula-pocket>` mounts it; delete `build-entity.py` + `pocket-entity.js` | sonnet | NeBuLA, Pocket web | W2-5, D-1, D-2 |
| B | **W2-7a..f effects port** | sonnet each | NeBuLA | W2-5 |
| B | **W2-14 tilt in NeBuLA lite** | sonnet | Pocket firmware | W2-12 |
| C | **W2-10 retire dead code**, **W2-11 docs** | sonnet / haiku | all | B |

Merge rules: agents commit `src/` only in NeBuLA; Opus rebuilds and commits `dist/` once per merge (two agents rebuilding dist conflict). Opus reviews every result against the schema and the canon before it lands: no private names, no hex, no hand-ported constants.

## Not in scope
Deploying pocket.joinrabble.world (Mark's step); flashing; the physical cyberdeck; the encryption track.
