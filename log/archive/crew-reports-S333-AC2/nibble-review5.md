# NiBbLE review 5: sCoRE fix pass 5 (F1 hold-path lineage, F2 lifespan finally, F3 transcripts lock)

Read-only. Full suite once (repo .venv, py3.14): 448 passed, 15 skipped, 41 s. git status unchanged after the run.
Probes: /tmp/nibble-probe5/t/ (test_p4.py = the 3 pass-4 probes, now PASS = fixed; test_p5.py = 4 new, 3 FAIL = confirmed LOW findings).

## F1 CLOSED (snapshot.py:516-530)
- After the held pointer re-read, hold=None then _diverged(); mismatch -> state failed + pending marker, dirty stays set, return False.
  Pass-4 probe test_hold_path_skips_lineage now prints `uploaded: False pointer db users: ['a', 'late']`.
- No loop: the retry (try_restore, failed branch) restores + merges, sets LINEAGE to the pointer key (:373), unlinks the pending marker.
  The next flush uploads the union with If-Match on the etag _find_snapshot just read (:198). A pointer moved in between
  -> 412 -> _fenced -> another merge: bounded by real concurrent writers, not self-sustaining. Probe
  test_hold_then_pointer_missing_uploads: two transient pointer failures keep it held (no upload), the third read diverges,
  merge, upload, a second flush is a no-op, 'late' and 'x' both survive. PASS.
- No strand: the pending-marker write failure is logged; state is failed in memory, so the loop retries anyway; after a
  restart without the marker the boot-time _diverged (:326) catches the same db again.
- No stale upload: the only exits that upload after the re-read are lineage match or pointer absent (_ptr_etag "" ->
  If-None-Match "*", the same rule as boot). stop() (:688-701) runs two rounds, so a diverge found in the final flush still merges + uploads.
- tests/test_snapshot.py:484-513 change is SOUND. The test was new in pass 4 (not in HEAD), and the empty db has no lineage,
  so diverging is the correct outcome; merge -> 6 users is strictly safer than a shrink hold. Coverage lost: the
  "held pointer, readable again, matching lineage, then shrink gate" path. That combination is near impossible (a shrunk db
  that still carries the head lineage). The shrink gate stays covered by the other tests.

## F2 CLOSED (main.py:56-64)
- try/finally; transcripts.stop() Exception logged; snapshot.stop() always runs. The pass-4 probe now PASSES.
- Bound: wait_for(to_thread(flush_sync), TRANSCRIPT_STOP_TIMEOUT_S=10) (transcripts.py:197-202); the test measured <2 s at 0.3.
  The zombie thread holds only transcripts._flush_lock, never db._lock across the network (storage._count takes it briefly), so it cannot block snapshot.stop.
- Duplicate-on-late-PUT: accepted as stated (dup, not loss).
- LOW L1 (CONFIRMED test_stop_cancelled_skips_spill_and_snapshot): main.py:62 catches Exception only. A CancelledError during
  transcripts.stop() skips both the spill (transcripts.py:203-209 is not in a finally) and snapshot.stop(). Probe: `snap stop: [] file: 0`.
  Trigger is theoretical under uvicorn's normal SIGTERM path (it does not cancel the lifespan). Fix direction: spill in a finally; snapshot.stop
  under `except BaseException` or an outer finally.
- LOW: TRANSCRIPT_STOP_TIMEOUT_S is not in server/env.defaults (grep: no hit). Docs only.

## F3 CLOSED with LOW residuals (transcripts.py:119-185)
- Swap under _lock, PUT outside, merge-back `rest + _buf` in finally: correct ordering (test_failed_put_merges_entries_back_in_order).
  id()-based filtering is safe, because batch holds the refs. The pass-4 loop-stall probe now shows `record() took 0.00s, max loop tick gap 0.05s`.
- record() vs flush: record only takes _lock (brief); a cap-triggered flush runs on a worker thread, waiting on _flush_lock there, not on the loop.
- CancelledError in record() (client disconnect while awaiting the cap flush): the thread runs on and the entries sit in _inflight/_buf. Safe.
  Timer cancel at stop(): same thing. Safe.
- LOW L2 (CONFIRMED test_stop_when_flush_raises_loses_entries): storage.exhausted() at :142 sits outside the inner try. If it
  raises (it is a db read), the outer except re-raises (:159). The finally keeps the entries buffered ("keeping 1 entries buffered"),
  but stop() propagates before its spill (:203), so the entries die with the process. Probe: `buf: 1 file: 0 r2: 0`.
  Logged at ERROR, but the log does not say the entries were LOST. Trigger is narrow (the sqlite read failing at shutdown).
  Same root as L1: the stop() spill should be in a finally.
- LOW L3 (CONFIRMED test_stop_during_timer_flush_duplicates): with _buf empty and a timer flush in flight, stop() skips the wait (:197)
  and spills _inflight at once, even with HEALTHY R2. Probe: `file: 1 r2: 1`. Every shutdown that lands inside a timer PUT duplicates its
  batch, not only the hang case the builder notes. Fix direction: `if _buf or _inflight:` (the flush_sync waits on _flush_lock, bounded).
- Not a bug: during stop's timeout, the zombie flusher's finally later re-adds `rest` to _buf after the spill; nothing reads it. Dup at most.

## tests/test_pass5.py quality
- Five tests, all behavioural, mapping to F1/F2/F3. Weak spots: test_stop_is_bounded leaves a thread waiting on release.wait(5) past
  the test (it is set after, so OK). The tests mutate module globals (_buf/_inflight/_task) by hand instead of through a fixture:
  a mid-test failure leaks state into later transcript tests. No test covers stop() with an in-flight timer flush (L3)
  or a raising flush (L2).

## Not checked
uvicorn/Render cancellation semantics in the lifespan, Render SIGTERM grace, real R2 conditional PUTs, interpreter-exit delay from a zombie
to_thread (builder caveat, up to the httpx 30 s timeout; asyncio.run's executor join).
