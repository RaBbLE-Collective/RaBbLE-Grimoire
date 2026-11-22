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

## State at write time (agents still working, their WIP is uncommitted in the trees)
- Pocket is flashed with firmware 0.1.4 at `4884625` (keep mode, token kept). `4da05c4` (Settings reorg) and the new Settings additions are NOT flashed yet. Mark approved flashing them and a parity check (S356).
- Running: NeBuLA identity pass (aa6db4cf, owns NeBuLA src except pocket.js/orbit-glass.js/deck.js), track B parity re-check (a40ebfc6, owns pocket.js/orbit-glass.js and the Pocket serial port), Aether default promotion follow-up (a0f911bc), Settings additions in firmware (ae1f2b33: Clock item on System opening the clock screen + 12/24 h, Battery row, Shake to wake, Wi-Fi power).
- Mark's rulings this session: grouping approved; Level is a setting (IMU calibration), Calibrate glyph = spirit level with bubble; additions approved: Clock (promote the Home long-press), Battery, Shake to wake, Wi-Fi power saver. Held for Mark: Reset trim (undo the saved tilt trim), Face upright (IMU gravity self-levelling on/off), destructive items (forget networks, factory reset), rename of the level screen title, "Sleep & wake" label length, the shared glyph set.

## Next, in order
1. Collect the four agent reports, check each tree is committed (own paths only), run `bash RaBbLE-Grimoire/spells/mine.sh`.
2. Flash the Pocket in keep mode (`bash RaBbLE-Grimoire/spells/flash-pocket.sh --mode keep --board rabble_waveshare_175b --port /dev/ttyACM0`, clean committed tree, check /proc/*/fd for ttyACM0 holders, ask Mark to close a Deck tab if Firefox holds it, never kill it). Verify `fw` 0.1.4, token present, `>orbit=view` pages: Sound, Sleep & wake, System, Wi-Fi power.
3. Parity pass on the new pages (track B method: wake with a bare `w` byte, `>entity.imu=dock`, `>orbit=...`, `>orbit=view`, `>shot`, `>orbit=close`, `>entity.imu=live`). Targets: under the S355 baseline 14; mid-slide mesh pin/stretch still not mirrored; Text page has no device capture (the Wi-Fi network scan never finished in about 30 s on the device: look at it).
4. Mark: pick the glyph set from `RaBbLE-NeBuLA/examples/glyph-proposal.html`, then the glyph pass (device + mock, Calibrate fixed). Decide the held Settings items. Look at the Aether default on World and the other pages (before/after in Grimoire `RaBbLE-Aether/gallery/after/`); check focus rings headed.
5. Flasher page: Settings tab is tight in the small display; battery in the strip needs a firmware report; battery to the glass is still the S355 item; an Apps store and chat are placeholders hidden until sCoRE chat exists.
6. Release gates: version stamps move at gates; manifest `firmware-manifest.json` still 0.1.3; Aether and NeBuLA need a published build only when Mark says so (nothing was published this session).

## Gotchas learned
- A sleeping Pocket fails `>shot` ("no direct-render face active"): a bare `w` byte on serial wakes it. Opening the port does not reset the board here.
- The Deck page needs `dev-serve.sh` (:8080) for `/aether` and `/nebula`; gallery pages say so. The Aether gallery needs its own `python3 -m http.server 8081` from RaBbLE-Aether.
- The Aether card padding bug in the audit was not reproducible; the real defect was card stripe variants all showing magenta.
- Agents were told to stay off each other's files; `deck.js` has a stale CLOBBER warning for session 51796d37 (no live peer).
- `portal_test.py` runs from system python3 (playwright in user site); `-I` hides it.
