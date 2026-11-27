# CoBbLE sCoRE fix pass 3
Files: server/snapshot.py, server/storage.py (PreconditionFailed, conditional put), server/db.py (merge fields), tests/test_snapshot.py, tests/conftest.py (FakeR2 conditional put, state reset).
H1 hold (.restore-hold, SNAPSHOT_ACCEPT_FALLBACK=<key>), pointer retries (SNAPSHOT_POINTER_RETRIES/_RETRY_S), protect list in pointer, baseline=max.
H2 gen names score-gNNNNNNNN-<ts>.db, create-only PUT, pointer If-Match(md5 etag); loser -> failed -> re-merge; stop() re-merges. Doc in snapshot.py docstring (Render overlap, run ONE worker).
H3 tiers: newest 8 + hourly 48h + daily 90d (SNAPSHOT_KEEP_HOURLY_H / _DAILY_D).
Mediums done: pending written before db opens; present+unreadable pointer = hold; L3 backup exception re-marks dirty; late-restore merge (guest_turns_by_user, guest_issue, meta); stop() merges failed restore (L4/M2 partial).
Not done: 503 on credential-minting endpoints (auth_routes.py, outside brief; snapshot.status()/uploads_enabled() is the signal), durable transcript spool (transcripts.py), counters-trigger already track=False in storage.record; groqmeter not checked.
