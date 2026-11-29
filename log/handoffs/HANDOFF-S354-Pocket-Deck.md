# HANDOFF-S354: Pocket Deck + unified entity wave 2 (parked)

Date: 2026-11-21. From: S354 (Opus orchestrating a Sonnet fan-out). Branch `new-horizons` everywhere.
Plan and rulings D1-D7: `log/plans/Pocket-Deck/Pocket-Deck-Plan.md` (read first). Wave 2 briefs still in force: `HANDOFF-S353-Unified-Entity-Wave2.md`.
Plan page (Artifact): https://claude.ai/artifact/V6MJc9pqr5uwyxuMe18Yup

## State at park
- **Mark's Pocket** (Waveshare 1.75-B, RaBbLE-Pocket-5EB8) runs Pocket `a2dbacc` (fw string still 0.1.3): flashed by Opus in keep mode, all four writes hash-verified, nothing in NVS (0x9000-0xEFFF). After the flash: Wi-Fi connected, key present, sCoRE Linked, undocked (`imu: live`), unswapped, mode `capture` (Capture flips the portal order by design). NVS backup: `~/.config/rabble/pocket-nvs-backup-2026-11-20.bin` (mode 600, never in git).
- Measured on that build: swap 0.38 s; dock lease expires at 5.0 s by itself. Earlier on 094d0f7: idle, swap and turn 60 fps; listening 30-34 fps (still over budget).
- **Dev servers left running:** `:8080` dev-cdn (`dev-serve.sh --world`, older) and the NeBuLA watcher (`dev-serve.sh --nebula`, started S354); `:8799` `wrangler dev --port 8799 --local` for the Deck page (restarted S354 to read `NEBULA_DEV_ORIGIN=http://localhost:8080` from `.dev.vars`). Open `http://localhost:8799/?nebula=local` in Chromium.

## Done (commits)
| Work | Commits |
|---|---|
| W2-5 unified 2D web backend (profiles, rig mechanics, pocket framing) | NeBuLA e8ec251 |
| D-1 `<nebula-deck>` + `<nebula-pocket>`, then button spacing | NeBuLA 4bbf891, 00f2049 |
| D-2 Deck page (panels, drawer, Captures, Entity, Parity) | Pocket 11d8357 |
| Dev route `/nebula-local/*` (dev only) | Pocket e2859cd; NeBuLA 976ef2f (watch flag) |
| W2-3 device header + W2-12 Canon swap/turn + `>entity.*` console | Pocket 3f070f1, bc8a0e8, b29226e, f4fbe64; Grimoire 33e919b, e8094b7 |
| 30 fps fix (cached rotated glass sprites) + W2-14 tilt in NeBuLA lite | Pocket 16c5cdb, 906c576, 094d0f7; Grimoire 7e7a42e, 89c597b |
| W2-4b golden retune (head-on Pocket) | Grimoire 4e92b5e |
| W2-6 effect host + yield ladder, 13 registry keys, tilted-eye fix, pocket-entity.js deleted | NeBuLA 384b563; Pocket f21945c; Grimoire 7383445 |
| Debug as a Deck panel; swap 0.4 s (D5); dock lease + full `@entity` state | Pocket 897246b, 327a69c, a2dbacc; NeBuLA 8f34479; Grimoire 61a4c0e |
| `flash-pocket.sh` read the token from the old status shape ("no token is set" was wrong) | Grimoire (this park commit) |

## Next, in order
1. **D7 swap retune** (Mark, after seeing 0.4 s): 0.6 s, and less eye separation during the swap. Registry `moves.portal_swap` duration plus the outward bow (head-on depth arc, about 38 px; the min well gap was 65 px at 0.4 s). Keep no-touch, the hidden middle and fixed draw order; regenerate web + device; `sim/move_proof.sh`, golden `./run.sh` and `--surface device` GREEN; flash in keep mode; show Mark before/after.
2. **Finish the Deck mirror (uncommitted, untested).** The working tree holds it, and a copy is saved as `log/plans/Pocket-Deck/wip/S354-pocket-page-mirror.patch` (Pocket `companion-app/web/public/portal.js`, `index.html`) and `wip/S354-nebula-pocket-setImu.patch` (NeBuLA `src/elements/pocket.js`). It polls `>entity.state?` every 500 ms (paused during shots, flashing, transfers), mirrors roll, elev, pose, audio, swapped and turn onto the mock, no dock on connect, Parity docks then always restores live. Still to do: `test/portal_test.py` (line 399 still expects dock on connect; add no-dock-on-connect, Parity restores live on failure, polling mirrors roll/elev/swapped, polling pauses during a shot; serial mock answers `entity.state?` from `d.entityState`), `test/nebula_stub.js` (`setElevation`, `setImu`), `companion-app/web/CONTEXT.md` (Debug panel, lease, mirror, Parity). Commit page and NeBuLA separately.
3. **Not mirrorable yet** (from the agent): blink and gaze run inside nebula_lite and are not reported; `dizzy`/`fresh` reported but the mock has no input; Orbit/settings screens shown as "not mirrored"; the roll sign between device and rig is unchecked; swap/turn mirror as start events (can lag one poll).
4. **Mark's ruling: swap depth fade** values are `status: "proposed"` (4 bands, 60 fu, strength 0.6): `evidence/w2-6/swap-depth-fade-sheet.png`.
5. **Checks that need Mark's hands:** idle at about 15 degrees roll (the 30 fps fix's real test), tilt through 17/40/65 degrees (portal tilt, infinity), one push-to-talk turn then idle in hand, listening fps in hand. Read the 10 s fps line from the console.
6. **Listening fps** on the device (30-34 fps, 717 prims): the next device performance task; the yield ladder exists on the web side, the device needs its own shedding.
7. **W2-7a..f effects port** onto the effect host (`RaBbLE-NeBuLA/src/effects/README.md` is the contract). Several agents at once will collide on `modules.js` and `rabble.entity.json`: have each write its module and a registry fragment, then merge once.
8. Then W2-10 (retire dead code) and W2-11 (docs, gists).

## Small findings
- `>entity.pose=calm` after `joy` keeps reporting joy until it decays (calm does not clear happiness).
- Opening the port after `>orbit=close` can interleave an `@orbit` reply into a `>shot` dump; the page pauses polling during shots.
- `firmware/version.txt` is still 0.1.3 for all of this work; bump at the next gate only (versions move at gates).

## Rules for the next session
The rules block in HANDOFF-S353 applies. Flash only with `bash RaBbLE-Grimoire/spells/flash-pocket.sh --mode keep --board rabble_waveshare_175b --port /dev/ttyACM0`, from a clean committed tree, one agent on the port at a time, check `/proc/*/fd` for holders first (Mark's Firefox uses Web Serial), and after every flash check `>status` → `device.wifi.state` and `device.beam.token` presence only. Pin `model` on every spawn.
