# The 30 fps that stays after a voice turn: what the code and the host show (S354, not yet verified on the device)

Baseline: `registry/entity/measurements/pocket_hw-device-2026-11-18.md` (finding 2: after the first voice turn the device holds 30 fps with idle prim counts; sprites go 0.13 to 3.4 ms, the ring 1.3 to 2.7 ms).

**Cause found (code, plus host proxy): any non-zero roll.** `nl_draw_sprite` (`nebula_lite/src/raster.c:337`) copies a sprite pixel for pixel only when the entity's turn is within 0.002 of 0 or a quarter turn; at any other angle it takes the bilinear inverse-mapped path, per pixel, every frame. The glass text (clock, status row, caption, mode icon) are `upright` sprites, so they take that path whenever the device is not lying exactly flat. The ring LUT (`compose.c`) indexes by `floor(roll * 256 / 2pi)` and costs more rolled. A push-to-talk turn needs the device in the hand, so from the turn onward the device sits at a small non-zero roll, and "idle" is then rolled idle. The 21 to 32 s idle windows in the baseline were the device lying flat (roll 0). So this is not state left behind by the turn (no sprite or ring state sticks); it is the rolled cost, and finding 4 ("rolling could not be measured separately") is the same thing.

**Host proxy** (`sim/host_render` with per-stage timers, 200 frames, idle, three glass sprites like the device; us per frame):

| roll | sprite | ring | ellipse | line |
|---|---|---|---|---|
| 0 | 7.3 | 35.5 | 133.8 | 122.5 |
| 0.3 degrees | 30.7 | 38.1 | 141.0 | 130.2 |
| 20 degrees | 34.3 | 38.1 | 151.3 | 130.0 |

The sprite stage is 4 to 5 times dearer at any roll above 0.002 (device: 26 times, 0.13 to 3.4 ms, the LX7 has no fast bilinear). It does not depend on the angle, only on leaving the snap. That matches the device numbers: +3.3 ms (sprites) and +1.4 ms (ring) is +4.7 ms on a core already at 13.7 to 14.2 ms.

**Not changed in this session.** The fix is in the rasteriser, not in `scene.c`, and cannot be proved without a tilted device, which a remote console cannot do (the Pocket was held by the browser, see the report). Candidates, cheapest first: (1) turn the glass sprites into a cached rotated copy, re-rasterised only when roll moves by more than half a degree (idle in the hand is constant, so it costs the rotation once); (2) nearest-neighbour sampling for upright text sprites under roll (a quarter of the cost, softer text); (3) snap the glass sprites' turn to whole degrees and cache by that. Verify with the passive capture after a flash: hold the device at an angle, idle, and read `rabble_entity.c:327` every 10 s.

Measure first: after the next flash, `>entity.imu=dock` (roll 0) against live with the device tilted gives the rolled cost directly, with no voice turn.
