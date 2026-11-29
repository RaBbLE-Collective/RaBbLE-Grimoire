# HANDOFF-S363: Pocket Deck parity, Orbit chip, Deck UI, and the portal (parked)

Date: 2026-11-24. Branch `new-horizons`. Parked because of the rate limit and a heavy context; nothing is half-edited. Read HANDOFF-S355 (parity method) and `log/plans/Portal-Plan.md` first.

## Done and committed
- **Firmware palette:** already in source (`rabble_palette.h`: magenta #ff2d9b, red #ff2d6a); `palette.py check` agrees on all 14 colours; the Pocket runs 0.1.4. Real frames show the new palette.
- **Orbit back chip** (Pocket firmware): says "RaBbLE" (was "face") and takes the colour of the side it came from: cyan for Applets (left), magenta for Settings (right). Orbit suite 1202 checks pass. Commits `mend ~ orbit >> back chip ...` x2. Flashed in keep mode (1.75-B, token kept). Not yet seen on the device by Mark.
- **Mock glass** (NeBuLA `pocket.js`, Pocket `portal.js`): battery as a number plus `charging` (green bolt, red under 15 %), Wi-Fi icon at device size; the mirror now feeds `st.battery` and `st.charging`. `dist/` rebuilt (`npm run build`). `portal_test.py`: 0 failures.
- **Deck mirror** was already committed and tested (the S354 handoff Next 2 is stale).

## Parity findings (S363)
Real docked frame vs mock at 466 px: mean diff about 11.5, mostly the random mesh. The first captures were misleading, so: feed the glass the page's real inputs (`wifi:'on'`, `link:'on'`, `capture:false`, never `'connected'`), and size the mock host to 466 px (a 264 px cradle upscales and blurs). Remaining gaps, in order: mesh nodes smaller and fainter than the device's bright ring nodes (FLAT path, `nimbus-backend.js:535`, check `E.s` and the boot pop), ring thinner and softer than the device's, eyes and portals slightly softer, portal ring weight.
Tools: `log/plans/Pocket-Deck/wip/S363-parity-tools/` (`parity_grab.py` docks, shoots and puts the Pocket back live in ONE serial session, because opening the port resets the board; `mock_snap.py` renders the mock; `deck_shot.py` screenshots the Deck tabs with mocked routes). They expect a uv venv with playwright, pyserial, pillow (was `RaBbLE-BaBbLE/tmp/.venv-pw`, gitignored). Evidence: `evidence/s363/`.

## Not done
1. **Deck UI usability** (Mark: hard to use; settings page and FW manager should be more usable). Only looked at: the screen is a small area (about 700 x 330) and panels crowd it (Home has clock, rename, chat placeholder, entity controls). Mark: use the Deck rendered by NeBuLA (`<nebula-deck>`, unified component), do not redraw it. Read `RaBbLE-Design-System.md` first; `design-lint.py` must stay at 0. Screenshots of the other tabs are not taken yet (`deck_shot.py` times out on `text="Settings"`: click `button[role=tab][data-panel=...]` instead). Needs a plan Mark can see before large changes.
2. **Portal** (`log/plans/Portal-Plan.md`): no code yet. Rulings: new `portal.html` in World, guests get an unsaved demo, right column is a Collective/Grimoire browser, log reserved for boot-up. Server side (migration 0010, persisted web chat, resume routes) shipped in S351.
3. Parity gaps above; feed blink/gaze if the firmware reports them.
4. Check the Orbit chip on the device (Mark).

## State left running
Dev servers: wrangler `:8799` (Deck, open `/?nebula=local`) and `dev-serve.sh --world` `:8080`. Stop them if unwanted. The Pocket is live (not docked) on 0.1.4 plus the chip build.

## Rules still in force
Flash only with `flash-pocket.sh --mode keep` from a clean committed tree; check `/proc/*/fd` for ttyACM0 holders (Firefox) first. `RaBbLE-NeBuLA/src/backends/nimbus-backend.js` has an uncommitted one-line change (`C.pink` to `C.b` in drawGrid) that is not mine: leave it.
