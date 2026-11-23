pass5 re-run (CrumBbLE). Harness /tmp/rabble-crew/crumble3/{e2e,overlap,overlap2,hang,down}.py
full suite x3: 448 passed, 15 skipped (40s each). test_pass5 x10: 5 passed each. test_transcripts x10: 10 passed each.
e2e: transcript lines in bucket 5; E2E_SURVIVE PASS
overlap2 (INSTANCE inst-A/B/C): A flush False/failed (fenced), FINAL u1 A-U1 u2 B-U2 inv consumed True restored
hang.py: PUT sleeps 6s, TRANSCRIPT_STOP_TIMEOUT_S=1: "shutdown flush still running after 1.0s", spilled 5; db snapshot HANGEDIT landed; bucket 5 + local spill 5 (hung PUT landed later => duplicates, no loss)
down.py: R2 down, stale db: "UPLOADS ON HOLD", flush False, puts while down [], bucket objects unchanged; recovery restart merged: GOOD1 GOOD2 LOCAL3, state restored
