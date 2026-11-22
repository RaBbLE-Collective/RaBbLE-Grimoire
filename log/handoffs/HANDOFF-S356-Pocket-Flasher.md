# HANDOFF-S356: Pocket Flasher screens, Orbit mirror, identity audits, Settings Orbit rework

Date: 2026-11-22. Branch `new-horizons` everywhere. Plan: `log/plans/Pocket-Flasher/Pocket-Flasher-Plan.md`. Read HANDOFF-S355-Pocket-Parity.md for the parity method.
Mark's sketch: `~/Downloads/Untitled_Artwork(2).png`.

## Done and committed
| Work | Commits |
|---|---|
| `<nebula-deck>` shell: D-pad left, ABXY right, L/R shoulders (equal inset from their outer edges), power in a socket on the face, volume thumb wheel in the right side wall, Start/Select; events `shoulder shoulder_r start select power vol_up vol_down`, keys e z x = - | NeBuLA a3896e8, 0806313, 095ea79 |
| `>orbit=view` console command (the Orbit as data) and later the colour/ring fields; docs in firmware/CONTEXT.md | Pocket 80b4a12, 4884625 |
| Firmware version 0.1.4 (Mark: NeBuLA lite changes warrant it; all else stays 0.1.0; manifest still 0.1.3 until a release) | Pocket ede52ec |
| Six flasher tabs (Home, Captures, Apps, Debugger, Settings, Manage), Orbit serial control, compact status strip, trimmed placeholders, mock draws from `@orbit_view` | Pocket 9a4adf7, 3ac056a |
| `<nebula-pocket>` Orbit renderer (`setOrbit`, `orbitState`, orbit-glass.js), host fixtures, device-parity gate | NeBuLA 696e904, 3e985c5 (+ later parity commits, see below) |
| Settings Orbit reorg: Home (Volume, Brightness, Wi-Fi, sCoRE, Sound, Sleep & wake, Power off, System), Level becomes Calibrate on System | Pocket 4da05c4; Grimoire 7c30cae, 6923790 |
| NeBuLA 0.1.0 identity audit + gallery page; Aether audit + gallery page | Grimoire ff664a9, 3daa19f; NeBuLA 9f8f959; Aether 5b16bc4 |
| Aether: hard-edge set built, then made the DEFAULT on dev (Mark reversed the opt-in call); Pocket Deck key override dropped | Aether f9fdfeb, b3b11c5, 4a27812, 39ce606; Pocket 2c2785e; Grimoire 33553fb |

## State at close (all agents finished, all code repos committed)
- Pocket runs firmware 0.1.4 at `3fc5aaa` (keep mode, token kept): Settings Orbit regrouped plus Clock (opens the clock screen, 24 h switch lives on that screen), Battery (read-only row), Shake to wake (wake only, chirp not gated), Wi-Fi power (auto/saver). Host tests green; the 24 h switch, the Clock screen change and Wi-Fi saver are NOT run on hardware yet (Mark: try them).
- Orbit parity (mock vs real `>orbit=view` + `>shot`, gate 14): Home 4.41, Sound 4.32, Sleep & wake 4.47, System 4.39, Wi-Fi 4.46, Volume 3.89, Applets 4.79, mid-slide 13.75 (NeBuLA a767d87, 1a0f4ac). Not mirrored: mesh pin/stretch while sliding, orb gathering, hold fill/pulse/touch glow, roll. Fonts (Montserrat on device) and a few hand-drawn icons differ.
- Capture gotchas: bare `w` byte wakes a sleeping Pocket; if the screen slept the device drops to live IMU and the Orbit draws rolled about 23 degrees, so re-send `>entity.imu=dock` and wait for `"roll":0.000` in `>entity.state?` before each `>shot`.
- Aether: hard-edge look is the DEFAULT on dev (matte key, plate card, hard fields, one chip grammar, glow only on active, 0 hover lifts); nothing published, no version bump; Pocket Deck override removed. Grades in the Aether audit (buttons A-, cards B+...).
- NeBuLA identity pass done: single colour source, palette fallback bug fixed (it read `--magenta`), threejs framing fixed, starfield with six organ anchors (activity not fed yet), floor/graph styled with shared helper (not merged), doors with organ names, eyes/ring styled, alive boots in the gallery. Re-grade tables in the NeBuLA audit.
- Mark's rulings: grouping approved; Level = Calibrate (IMU calibration, spirit-level glyph with bubble); additions Clock, Battery, Shake to wake, Wi-Fi power built. Held for Mark: Reset trim, Face upright (gravity self-levelling on/off), destructive items (forget networks, factory reset), level screen title rename to Calibrate, "Sleep & wake" label length, 24 h as its own Orbit item, Shake to wake gating the chirp, the shared glyph set.

## Next, in order
1. Mark: pick the glyph set (`RaBbLE-NeBuLA/examples/glyph-proposal.html`: Pixel, Contour, Cell kernel, Seal), then the glyph pass on doors, ring runes, Pocket badges and Orbit items (device + mock, Calibrate fixed).
2. Mark: try the new Settings on the device (Clock, 24 h, Shake to wake, Wi-Fi power, Battery); decide the held items above.
3. Firmware: the Networks scan never finishes ("scanning..." over 20 s on 0.1.4, even with Wi-Fi connected), so the Text page has no device capture; investigate.
4. Mock: mid-slide mesh pin/stretch, orb gathering, roll; battery to the glass and to the flasher status strip needs a firmware report.
5. Look at World, the Pocket Deck and ScRiBbLE headed with the new Aether default (hover, pressed, focus); World Catalog sample copy still says "glow/lift". Then decide when to publish Aether and NeBuLA builds (nothing published this session; Chrysalis ships its own aether.css copy).
6. Stale NeBuLA checks: `unified.playwright` (swap timing 0.4 s vs 0.6 s, backdrop) and `effects.playwright` (stars never enable; reproduces before this session's changes); manifest `firmware-manifest.json` still 0.1.3 until a release build.
7. Merge floor and graph into one element if wanted; feed starfield `activity` from real Collective data.

## Gotchas learned
- A sleeping Pocket fails `>shot` ("no direct-render face active"): a bare `w` byte on serial wakes it. Opening the port does not reset the board here.
- The Deck page needs `dev-serve.sh` (:8080) for `/aether` and `/nebula`; gallery pages say so. The Aether gallery needs its own `python3 -m http.server 8081` from RaBbLE-Aether.
- The Aether card padding bug in the audit was not reproducible; the real defect was card stripe variants all showing magenta.
- Agents were told to stay off each other's files; `deck.js` has a stale CLOBBER warning for session 51796d37 (no live peer).
- `portal_test.py` runs from system python3 (playwright in user site); `-I` hides it.
