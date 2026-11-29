# cobble-pocket-fix
Fixed: M3 stale status (portal.js), L5/exclusivity (rabble_capture.c one atomic mode + test/core/capture_test), M1 guest limiter in Worker (10/h per IP+cookie), translate outbox replay (voice.c admit never stores translate; rabble_beam_turn_begin_stored for stored-note replay so never translate), error-without-done translate test (score_test V28t).
Skipped: voice_test scenario for translate-offline refusal (scenario tables live in Grimoire cleanroom, other builder's area; stubs added only). NiBbLE items on sCoRE side (H1,M2,M4,L1-4,L6-8) not mine. Worker limiter is per isolate (I1) and stays best effort. Lang is read when the turn starts on the session task, not at the button press (tiny window; left).
Semantics change: capture_set(false) now only ends Capture (leaves Translate); mode=converse and swipe-down clear both.
Builds: 175c exit 0, 175b exit 0 (/tmp/rabble-crew/build2-*.log). Hosts: test/run.sh core/capture_test net voice app = 23 passed 0 failed.
CrumBbLE report file did not exist at /tmp/rabble-crew/crumble-report.md when read.

## Flash page: device check + Send gate
portal.js: askBoardName (console @status before esptool), device check line (#deviceCheck) with chip/flash/MAC/firmware/layout, wrong-board stop via confirm(), flash-size guard, blank board continues on selection, writes/erase only after check.done. Send: disabled until showStatus from the current console (state.statusFrom), submit handler re-checks itself.
Test: companion-app/web/test/portal_test.py (Playwright chromium, mocked navigator.serial, esptool bundle and Worker routes, python http.server not needed beyond static): 10 checks, 0 failures.
Note: upstream guest 503 is passed to the page as 502. confirm() is native dialog.
