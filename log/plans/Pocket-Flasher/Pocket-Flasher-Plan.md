# Pocket Flasher screens + Orbit mirror (S356)

Source: Mark's sketch (Downloads/Untitled_Artwork(2).png), rulings in S356 chat. Related: Pocket-Deck-Plan.md, HANDOFF-S355-Pocket-Parity.md (parity mock vs device still holds).

## Version
Mark (S356): this work builds toward Pocket firmware v0.1.4 (NeBuLA lite changes warrant the bump). Files still say 0.1.3 (`firmware/version.txt`); the stamp moves at the gate, not per commit, unless Mark says otherwise.

## Done (S356)
`<nebula-deck>` shell: D-pad left / ABXY right, L/R shoulders on the top edge, power socket top right, volume thumb wheel on the right edge, Start/Select. NeBuLA a3896e8, 0806313. Events added: shoulder_r start select power vol_up vol_down. Keys e, z, x, = and -.

## Flasher screens (Pocket companion-app/web, track A)
Tabs replace Flash/Wi-Fi/Setup/Captures/Entity/About/Debug:
1. Home/chat: time, chat with RaBbLE, view chats, rename.
2. Captures/Notes: capture manager (today's Captures panel).
3. Apps: installed apps, app store, app settings. Opens the Applets orbit on the Pocket and the mock.
4. Debugger/terminal: device log, commands, debug terminal (today's Debug panel).
5. Settings: the settings page for the device; has every settings orbit page. Opening it sends `>orbit=open` to the Pocket and the mock opens the same Orbit; turning on one moves the other (page, chosen, value mirrored).
6. Manage: flash, pair, FW; Quick settings launches into the Settings tab at the right spot.
One status strip at the screen's top right (no second bar by the D-pad). Existing Flash/Wi-Fi/Setup content moves under Manage and Settings, nothing deleted.

## Orbit control contract (serial, exists today)
`>orbit=open|applets|close|back|state|turn:N|tap|hold|value:N|type:S` -> one line `@orbit {"page","chosen","value","slide"}` or `{"error"}`. Pages: home more wifi networks saved score choice text pomo about. Applets = from_left, today the Pomodoro page. Page must pause `>entity.state?` polling while sending (interleave gotcha, S354).

## Mock mirror contract (new, tracks B and C)
Firmware adds `>orbit=view` -> `@orbit_view {...}` (track C): the Orbit's view as data, from orbit_view_t + the frame: `{page, from_left, slide, dial, fan, items_k, arc_v, arc_opa, accent, track_r, value_mode, text_page, bars, lock, chip, chip_right, title, value, hint, big, unit, clock, dots, chosen, items:[{ang, glyph, font, opa, ring, disc_r, disc_rgb, glyph_rgb, text, label}]}` (colours as 0xRRGGBB numbers, angles radians clockwise from 12, glyph = OG_* name). Static fields only; the web animates slide/dial itself (same springs, nebula_lite orbit.c is the reference).
`<nebula-pocket>` gets `setOrbit(viewOrNull)` and `orbitState()` (track B). Page code calls `pocket.setOrbit(view)` after each `@orbit` reply and `>orbit=view`.
Parity: render orbit scenes on the host (`sim/orbit_scenes.c`, `sim/out`), diff against the mock in the 466 circle with the S355 method. Target: same as the face (mean diff ≤ 14).

## Tracks (semi parallel, disjoint files)
- A Pocket web: `companion-app/web/public/*` + test stub. Uses a fake `setOrbit` if track B is not merged.
- B NeBuLA: `src/elements/pocket.js` + new `src/elements/orbit-glass.js`; fixtures from track C's JSON shape; own test.
- C Firmware: `rabble_orbit.c/.h`, `rabble_input.c` (`orbit=view`), host test in `firmware/test/app/orbit_test`. May flash in keep mode per the rules below.
Then: integration (A+B on real `@orbit_view`), parity pass, hands-on check by Mark.

## Rules
Agents MAY flash (Mark, S356) but only via `RaBbLE-Pocket` `flash-pocket.sh --mode keep` (never erase NVS: Wi-Fi and sCoRE data must survive; check `device.wifi.state` and `device.beam.token` after), clean committed tree, one agent on the port at a time, check `/proc/*/fd` for ttyACM0 holders, ask Mark to close the Deck tab, never kill Firefox. No pin model on spawns, commit only own paths, no Co-Authored-By.
