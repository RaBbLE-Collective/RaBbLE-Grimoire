# HANDOFF-S355: Pocket Parity (mock vs real frame)

Date: 2026-11-22. Branch `new-horizons` everywhere. Read HANDOFF-S354 first; its Next list still applies (D7 and the mirror are now done).

## State at stop
- Pocket flashed (keep) with swap 0.6 s, `arc_fu` 30. Dev servers may still run: `:8799` wrangler (Deck page, open `/?nebula=local`), `:8080` dev-serve `--world`, NeBuLA watcher.
- Mock Pocket (`<nebula-pocket>`): stays head-on, device look via the `pocket_web` profile (`mesh_nodes.params.halo false` selects FLAT in `alive-backend.js`), glass on a 466 canvas (`setGlass`), two buttons + USB-C slot.

## Parity method that worked
Close the Deck tab (Firefox holds `/dev/ttyACM0`), then over serial send `>entity.imu=dock`, `>entity.pose=rest`, `>shot` (rgb565 be, sha256 checked), `>entity.imu=live`; render the mock via the page (`pocket.snapshot()`) headless and diff in the 466 circle. Baseline now 14 mean diff (was 24).

## Next
1. Match the device mesh (small bright ring nodes, device layout), eye and portal size and crispness, ring colour split (cyan left, pink right), Wi-Fi icon size.
2. Profile web lag on Mark's GPU (fps line in the Entity panel); the `t` and DPR bugs fixed this session were likely part of it.
3. Feed battery to the glass; mirror blink/gaze if the firmware ever reports them.
4. Run NeBuLA `test/*.playwright.mjs` (needs Node playwright installed).
5. Swap depth fade ruling, hands-on checks, listening fps, W2-7, W2-10, W2-11 (HANDOFF-S354 items 4-8).

## Rules
Flash only with `flash-pocket.sh --mode keep`; check `/proc/*/fd` for ttyACM0 holders first; ask Mark to close the tab, never kill Firefox.
