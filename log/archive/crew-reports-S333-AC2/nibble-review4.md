# NiBbLE review 4: sCoRE pass 4 (merge by updated_at, lineage, self-fence, 503 gate, batched R2 transcripts)

Read-only. Suite: 443 passed, 15 skipped (35 s, repo .venv; server/.venv lacks `rich` and aborts collection on
tests/test_ui_*.py). Probes outside the repo: /tmp/nibble-probe4/t/test_p4.py (3 probes, all CONFIRMED),
/tmp/nibble-probe4/t/test_transcripts_head.py (HEAD test file against the new module).

## (1) Pass-3 findings
- N1 CLOSED. db.py:179-206: shared rows take the newer updated_at (string order works: now_ts is fixed width
  with Z; backfills are isoformat +00:00, and '+' sorts below '.' and 'Z' at the same second). Ties go to the
  restored side. consumed/consumed_by are monotone (:186-195). No DELETE of users/invites exists anywhere
  (grep), so deletes cannot resurrect. The only UPDATE without a bump is _hash_existing_keys (users.py:180),
  which is idempotent. meta is restored-wins, counters MAX. Migration 0003 backfills prod rows in one transaction.
  The merge migrates both sides first (db.py:170-177). Old-code snapshot vs new local: both sides backfill to
  join_date, so unchanged rows tie and go to the restored side; local edits have now_ts and win. Correct.
  Residual (LOW): row-level LWW. Two instances editing DIFFERENT columns of the same user inside the overlap
  window: the whole older row loses. Clock skew between hosts reverses same-row edits made within the skew.
  Residual (LOW): split-brain double consume. A and B can each consume invite T before either is fenced
  (users.py:169 is atomic only per db). After the merge both users exist and consumed_by names one of them.
  No data is lost, but one single-use invite can make two accounts.
- N2 CLOSED. snapshot.py:489-503 adopts only when writer == INSTANCE (a per-process uuid4) and key == our previous
  put. A second writer always writes its own INSTANCE, so this cannot mask it. If the GET at :490 fails, or two
  lost responses come in a row, it falls back to a self-fence. With N1 closed that is now benign:
  a merge of our own data plus a 503 window of up to RETRY_S.
- N3 PARTLY OPEN, see F1. _diverged (:381-390) runs only on the boot path. There is no loop: lineage is set on
  restore (:373) and on upload (:563). A crash between the pointer PUT and :563 costs one extra, harmless merge on the next boot.
  Legacy dbs merge once.
- N4 CLOSED by the 503 gate (see 3).
- L-a CLOSED (storage.py:115). L-b CLOSED (:283-296).

## F1 MEDIUM: a hold at boot skips the lineage check, so a stale db wins the pointer (CONFIRMED test_hold_path_skips_lineage)
- In "present", a failed pointer GET sets hold and _ptr_etag=UNKNOWN (:424-426). _diverged returns None while hold is set (:385).
- The first tracked write triggers _flush. It re-reads the pointer (:516-520), clears hold and uploads with If-Match on the fresh etag.
  It never re-checks lineage.
- Probe: `boot state present hold True` ... `uploaded: True pointer db users: ['a', 'x']`. 'late', present in the
  previous pointer's db, is gone from the head lineage (it survives only in a tiered snapshot).
- Trigger: a same-disk restart or a laptop holding prod R2_* env, plus one transient R2 error on boot.
- Fix direction: after a successful re-read at :517, run _diverged(). On a mismatch, go failed (restore+merge), never upload.

## (2) Transcripts
- The intermittent 4 failures are EXPLAINED, not flaky. HEAD's tests/test_transcripts.py (test_file_backend_is_the_default,
  test_r2_backend_writes_one_object_per_conversation, test_r2_failure_or_budget_falls_back_to_file,
  test_r2_backend_without_r2_uses_file) run against the new transcripts.py fail exactly those 4
  (`4 failed in 0.08s`). Both files have the same mtime (13:17:55.566/.569). The snapshot builder's suite ran while
  the transcripts sibling was mid-rewrite. That is a concurrent edit, not timers or the event loop.
- F2 MEDIUM (CONFIRMED test_lifespan_transcript_error_skips_snapshot_stop): main.py:58-59 have no try/finally. Any exception
  from transcripts.stop() skips snapshot.stop(): no final db flush, and a fenced instance never re-merges.
  Plausible raisers: storage.exhausted -> db query (transcripts.py:133), or _write_file outside OSError.
  It also spends the SIGTERM grace first: with R2 slow, one PUT per day buffered at httpx timeout=30 s
  (storage.py:96) can use up the grace before the db flush (not checked: Render's grace value).
  Fix direction: snapshot.stop in finally, or db first with a time cap on transcripts.
- F3 MEDIUM (CONFIRMED test_record_blocks_event_loop_during_slow_put): flush_sync holds threading._lock across
  storage.put (:123-161), and record() takes the same lock on the event-loop thread (:94). Probe: a 1.5 s PUT gives
  a 1.40 s loop stall. With R2 hanging (30 s timeout), every /chat completion freezes the whole server,
  including health checks. Fix direction: swap the buffer out under the lock and PUT outside it.
- LOW: a spill goes to DATA_DIR, which is ephemeral on Render, so spilled entries (budget spent, shutdown with R2 down)
  are lost at the next redeploy. Each one is logged at ERROR, so the loss is not silent, but it is still a loss under Mark's
  invariant: a ruling for Mark. Also, record() at the cap awaits the PUT inside the /chat stream after [DONE]: latency only.
- Budget: at most 1 PUT/min/day touched, about 44.6k/month against R2_CLASS_A_BUDGET 800k. Counting is track=False, so no snapshot churn. OK.
- Concurrency of the module buffer: id()-based removal is correct (batch keeps the refs). A timer on a stale loop is
  replaced (:107). Multi-day partial success keeps the rest. A lost PUT response gives duplicate objects, not loss. OK.

## (3) 503 gate (auth_routes.py:98-104)
- Scope is right. It gates only the 5 credential writes: register :114, admin invite :170, summon :275 (before
  create_user :310 / consume :313), guest issue :340, profile :367. All GETs stay open, including admin inventory/export.
  Recovery is env plus redeploy, not an endpoint, so the gate blocks no recovery path. Guest turns stay open (MAX-merged).
- LOW liveness: a "present" boot hold (F1's path) clears only inside _flush, which runs only when dirty (:509).
  If only gated writes arrive, nothing ever dirties the db, so credentials return 503 until restart.
  This is moot on Render (fresh disk = never "present").
- The fallback hold 503s guest issue for hours until an admin acks. That is deliberate, but Pocket devices get no guest accounts meanwhile.

## Test hygiene (LOW)
- conftest.py and _forget() do not reset snapshot._last_put_key. INSTANCE is per process, so a later test whose pointer
  key equals an earlier test's last put could take the adoption branch. Order-dependent, unlikely.

## Not checked
Render SIGTERM grace and overlap timing; real R2 conditional PUT; the Pocket side; Postgres portability of UPDATE..FROM.
