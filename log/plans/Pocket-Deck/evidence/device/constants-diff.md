# scene.c constants the generated header changes (W2-3), S354

Source: `RaBbLE-Pocket/firmware/entities/RaBbLE/src/nl_entity_generated.h` (registry v0.1.0, profile `pocket_hw`, hash 0ef4683f363d9fe6), written by `RaBbLE-Grimoire/registry/entity/gen/c.py`.
Written before wiring. Each group is wired in its own commit; the "same" rows prove nothing moves, the "changes" rows are what Mark will see.
The registry is in eye widths (ew) and fu; the header gives pixels (1 ew = 87 fu x 0.506 = 44.022 px).

| # | Group | scene.c today | Generated | Effect |
|---|---|---|---|---|
| A1 | eye semi-width (`a_ = 22`) | 22 | `NL_ENT_EYE_RX` 22.011 | same (0.05%) |
| A2 | eye semi-height (`b_ = 58`) | 58 | `NL_ENT_EYE_RY` 58.109 | same (0.2%) |
| A3 | portal semi-width (`44`, 4 places incl. the clip) | 44 | `NL_ENT_PORTAL_RX` 44.022 | same |
| A4 | portal semi-height (`11`) | 11 | `NL_ENT_PORTAL_RY` 11.0055 (flatten 0.25) | same |
| A5 | eye x (`base 190 / 276`, symmetric about 233) | 190 / 276 (+-43) | C_X +- `NL_ENT_SPACING_HALF` 42.921 | changes by 0.08 px |
| A6 | portal x (same table) | 190 / 276 | same as the eyes (portal_y shifts y only) | same |
| A7 | eye y (`235 / 239`, per side, layout) | 235 / 239 | `LY` 240 both (registry has no per-side offset) | changes: left eye +5 px, right +1 px |
| A8 | portal y (`185 / 285`, i.e. -50 / +46 from the eye, 0.86 / 0.79 eye half-heights) | 185 / 285 | eye y -/+ `NL_ENT_PORTAL_Y` 58.109 (portal_y 1.00, S353 ruling 16) | changes: portals 8 and 12 px further from the eye; the lower portal no longer covers its eye at rest |
| A9 | squash anchor (`+-58`) | 58 | `NL_ENT_PORTAL_Y` 58.109 | same |
| B1 | blink period `4.2f` | 4.2 | `NL_ENT_BLINK_PERIOD` 4.2 | same |
| B2 | blink dip `.16f` | 0.16 | `NL_ENT_BLINK_DIP` 0.16 | same |
| B3 | double blink every 3rd, second dip `.24 .. .4` | 3, 0.24, 0.40 | `NL_ENT_BLINK_DOUBLE_EVERY`, `_SECOND_START`, `_SECOND_END` | same |
| B4 | blink squash `.95f` | 0.95 | `NL_ENT_BLINK_SQUASH` 0.95 | same |
| C1 | boot cyan portal in `b / .35` | 0 .. 0.35 | `NL_ENT_BOOT_CYAN_START` 0.0, `_PORTAL_LEN` 0.35 | same |
| C2 | boot magenta portal `(b - .12) / .35` | 0.12 .. 0.47 | `NL_ENT_BOOT_MAGENTA_START` 0.12, `_PORTAL_LEN` | same |
| C3 | boot eyes and rest `(b - .67) / .25` | 0.67 .. 0.92 | `NL_ENT_BOOT_REST_START` 0.67, `_REST_END` 0.92 | same |
| C4 | OFF fade `1 - st` | 1.0 s | `NL_ENT_POWER_OFF_S` 1.0 | same |
| D1 | expression blend tau `0.25f` | 0.25 | `NL_ENT_BLEND_TAU` 0.25 | same |
| D2 | ponder then process at `st < 1.5f` | 1.5 s | `NL_ENT_PONDER_S` 1.5 | same |
| D3 | ponder squint `.22f`, tilt `5` | 0.22, 5 deg | `NL_ENT_PONDER_SQUINT`, `NL_ENT_PONDER_TILT_DEG` | same |
| D4 | process squint `.08f` | 0.08 | `NL_ENT_PROCESS_SQUINT` | same |
| E1 | capture swap duration (`FLIP_S 0.7f`, `rabble_entity.c`) | 0.7 s | `NL_ENT_SWAP_S` 1.45 | changes: slower, canon length |
| E2 | swap clock (`fl*fl*(3-2fl)` = smoothstep) | smoothstep | smoothstep (registry `clock`) | same |
| E3 | eye withdraw (`sin(pi fl)`, no plateau) | sin(pi m) | `smootherstep(clamp(sin(pi m) * NL_ENT_SWAP_PLATEAU_K 1.6))` | changes: eyes stay fully withdrawn for about progress 0.40 .. 0.60 |
| E4 | eye floor (`fmaxf(.03f, ..)`) | 0.03 | `NL_ENT_SWAP_EYE_FLOOR` 0.0 | changes: the eye vanishes on the plateau instead of leaving a 3% sliver |
| E5 | portals pass at one x (they touch: spacing 85.8 < 2 x 44) | no arc | outward bow `NL_ENT_SWAP_ARC` 37.95 px x plateau (head-on form of the depth arc) | changes: portals never touch |
| E6 | eye width bulge in withdraw | none | `NL_ENT_SWAP_BULGE` 0.18 | new |
| E7 | rim arcs (back / front) chosen by `flipped = fl >= 0.5` | at the flip, with the eye still visible | `flipped` taken at the plateau centre, where the eyes are gone; portal draw order fixed for the whole move (ruling 25) | changes |
| E8 | ghost trail (`NL_ENT_SWAP_GHOSTS` 3, dt 0.05, alpha 0.13) | none | not drawn on the device (prim budget, see the fps notes) | not wired |
| E9 | fresh start `FRESH_S 0.8f` | 0.8 s | `NL_ENT_FRESH_S` 0.8 (cue `fresh` hold) | same |
| F1 | turn (device has hardware roll only) | none | `NL_ENT_TURN_S` 1.4, `_ANGLE_DEG` 180, `_FLIP_AT` 0.5 | new move |

## Not wired (and why)

- **Pose table (`F_JOY`, `F_SAD`, `F_LISTEN`, `F_SPEAK`, wander amplitudes, `EX 0.6`, `S 0.42`).** The registry stores role-relative poses in fu (x 0.506 to px); scene.c scales stage units by `EX 0.6`, `S 0.42` and mirrors per side differently. The numbers match for the eyes (joy dy -6, rot 6, sx 1.05, sy 0.86) but the unit paths differ, so a straight swap would move every pose. That needs the registry's `poses.role.json` convention ported, which is its own slice (W2-14 touches the same code).
- **Mesh, strands, ring, glass, orbit constants.** The registry holds effect params for these but `pocket_hw` still has `cost.device.measured: null` (V11 warning) and the effect params for `mesh.edges`, `strands.mic` do not carry the numbers scene.c uses.
- **Idle float, breathe, portal bob** (`idle.float` etc.): scene.c uses the loop-safe noise wander, not the sines in the registry.
- **Infinity / tilt / elevation:** head-on, ruling 27; `NL_ENT_ELEVATION_DEG` is 0 and nothing reads it yet (W2-14).
