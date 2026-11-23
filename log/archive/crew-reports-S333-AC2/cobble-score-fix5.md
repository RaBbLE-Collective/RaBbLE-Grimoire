# CoBbLE sCoRE fix pass 5
- snapshot.py _flush: after the held pointer re-read, _diverged(); mismatch -> state failed, pending marker, return False (restore+merge next retry). _diverged left as is (the skip was benign once _flush rechecks).
- transcripts.py: flush_sync swaps buffer out under _lock, PUTs outside, merges back in order (finally); _flush_lock serialises flushers; _inflight tracked; stop() bounded by TRANSCRIPT_STOP_TIMEOUT_S (10s), on timeout spills inflight+buf to the file with ERROR.
- main.py lifespan: try/finally, transcripts.stop errors logged, snapshot.stop always runs.
- conftest.py: resets snapshot._last_put_key.
- tests/test_pass5.py (5 new). tests/test_snapshot.py:508 changed: unreadable-pointer test now ends in a merge (6 users) rather than the shrink hold; safer outcome, same no-upload.
- Caveats: a hung to_thread worker may still delay interpreter exit up to the httpx 30s timeout; spill after timeout may duplicate if the PUT later lands (dup, not loss).
- Suite: 448 passed, 15 skipped, twice (repo .venv).
