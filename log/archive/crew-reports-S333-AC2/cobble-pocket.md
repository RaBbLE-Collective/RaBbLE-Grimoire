# cobble-pocket notes
Files: see verdict. Deviations: translate speak = true only when speaker on (muted = no TTS wasted; audio would be dropped anyway at rabble_beam_score.c speaker gate / rabble_audio play()).
No caption change in rabble_voice.c (kept voice_test stubs untouched); cue = green ring + shuffle icon + 3-letter lang on the glass; tap on mode icon cycles Converse>Capture>Translate; swipe up=Capture, down=Converse.
Offline translate turn: voice outbox stores it like a note and replays it later under whatever mode is current then (existing outbox design, not changed).
Version: not found in firmware CMake; release-firmware.py takes it as an argument (unverified where else).
Worker 503 from sCoRE is passed to the page as 502 with the readable budget message.
Tests: input_test 60 serial checks (was ~35), score_test V28t, test/run.sh net voice app = 22 passed 0 failed. Builds: ops/build-flash.sh firmware -B -b rabble_waveshare_175c|175b both exit 0 (logs /tmp/rabble-crew/build-175*.log).
