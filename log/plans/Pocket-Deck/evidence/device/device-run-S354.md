# Device run S354 (Pocket 1.75-B "RaBbLE-Pocket-5EB8", fw 0.1.3, USB)

Flashes (both `flash-pocket.sh --mode keep --board rabble_waveshare_175b`, NVS untouched; backup `~/.config/rabble/pocket-nvs-backup-2026-11-20.bin`, 24576 bytes at 0x9000, mode 600, outside git):
1. HEAD 16c5cdb (tree had an uncommitted additive edit to nl_entity_generated.h by another agent): flashed, verified. Post-flash `>status`: Wi-Fi configured and connected, beam token present, Linked.
2. HEAD 094d0f7 (clean tree): flashed, verified. Post-flash `>status`: Wi-Fi configured and connected, beam token present, Linked. Boot OK (status and entity commands answer, shots render, PSRAM bss present).
The script's own line "kept: no token is set" is wrong on both runs; `>status` shows `token: true`.

fps (nl_prof line, 10 s windows; render = busy core + other core, ms):
| state | fps | render ms |
|---|---|---|
| idle, live IMU (resting flat, face up, top-down view) | 59.5, 60.3 / 60.1, 60.4, 60.2 | 15.0 to 15.6 + 10 to 11 |
| idle, docked | 60.2, 60.4, 60.3 | 13.8 to 14.8 + 10.1 to 10.9 |
| swap looping, docked | 60.2, 60.3 | 13.9 to 14.1 |
| turn looping, docked | 60.2, 60.2, 60.3 | 13.4 to 14.4 |
| swap looping, live | 60.0, 60.0 | 14.6 to 16.0 |
| listening (pose), live | 34.4, 30.2 | 27.8 to 28.0 + 19.7 to 20.0 (717 prims) |
Before (v0.1.3 baseline): idle 60, listening 27.4 ms and 30 fps. Listening is still over budget (heaviest state, separate task). The device was not tilted by hand, so the rolled-idle check (about 15 degrees) was not done.

Commands exercised: pose calm/joy/sad/listening ok, angry -> parked error; swap, turn (13 turns counted), imu dock/live, state? all answer. Found: `>entity.pose=calm` after `joy` still reports joy (happiness decays on its own; calm does not clear it). `state?` reports no elevation.

Shots (`pocket-shot.py` logic, same session): `device-idle-live.png` (flat: top-down), `device-idle-docked.png`, `device-swap-mid-docked.png` and `-mid2-` (plateau, eyes gone, portals bowed apart), `device-turn-mid-docked.png` (edge-on), `device-turn-end-docked.png` (back at rest). `device-vs-host-sheet.png` pairs them with the host frames and the device-tilt baseline (idle e90 shows the same top-down discs layout). Swap frame times are approximate (wall-clock delay, not stepped).

For Mark (cannot be done remotely): hold at about 15 degrees idle and read fps from the 10 s log (expect near 60 with the sprite cache); tilt through 17/40/65 degrees and look at the infinity and portal tilt; one push-to-talk voice turn then idle in hand (the 30 fps fix); listening fps in hand.
