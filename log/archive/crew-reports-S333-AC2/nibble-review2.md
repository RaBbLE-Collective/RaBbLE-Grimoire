# NiBbLE review 2: sCoRE data-loss paths (snapshot.py rewrite, db.py, groqmeter.py)

Read-only. No network, R2, Render, Cloudflare or device. Local only: repo tests (50 passed) and four
scratch probes in /tmp/nibble-probe/ (test_probe*.py, FakeR2 from tests/conftest.py), which reproduce H1, M1, M5, L1.
Paths relative to ~/RaBbLE-Collective/RaBbLE-sCoRE.

Counts: HIGH 3 · MEDIUM 5 · LOW 9 · INFO/clean 7
Verdict: the old H1 (empty db over the only copy) is fixed. A data-loss path still exists: an automatic,
silent fallback restore plus count-based pruning deletes the newest good snapshot. Reproduced.

## HIGH

### H1. A silent fallback restore, then pruning, deletes the newest good snapshot for good (CONFIRMED, probe3)
- snapshot.py:153-169 (fallback), :228 (baseline = the OLDER snapshot's counts), :300-309, :346-361 (prune).
- Scenario: the pointer's object returns a 404 or fails integrity/sha256 once (a lone corrupt object, a same-second
  overwrite by a second instance (H2), a human delete). _find_snapshot quietly restores the next older snapshot.
  state = "restored", uploads on, baseline = older counts, latest = {"key": older}. Only one WARNING log line.
  Every following upload moves the pointer onto the older lineage. The newer object is protected only while it is
  `newest` or `latest` (:356), and it is neither, so it is pruned after SNAPSHOT_KEEP uploads.
- Probe3 (clock moves 60 s per flush): seed s0,s1,s2 -> one miss on the newest -> restored without s2 -> 9 uploads
  -> "s2 in R2 after 9 uploads: []". User s2 is gone from every R2 object.
- tests/test_snapshot.py:81-99 asserts this downgrade as the wanted behaviour. It locks the loss in.
- Fix direction (CoBbLE): a fallback is a degraded restore. Set hold (uploads off until an admin acks, the same
  as the shrink gate). Retry the pointer object a few times first. Never prune any key newer than the restore source.
  Take the baseline from max(pointer users/invites, restored counts), since the pointer carries them.

### H2. No single-writer fencing: Render deploy overlap gives two lineages, last pointer write wins (CONFIRMED by trace, design)
- snapshot.py:197-203, :300-309, :400-407. Nothing in the pointer says which instance wrote it, and no PUT is conditional.
- Scenario: A (old) is live. B (new) boots and restores pointer K. A keeps taking writes (guest issue, invite
  consume, summon) until SIGTERM. Then stop() uploads K_A and the pointer goes to K_A. B is uploading K_B, K_B2.
  Whichever writes the pointer last wins, and the other lineage's rows exist only in an orphan key. Prune drops that
  key after 8 more uploads, and no restore ever merges it. Devices hold guest keys that now 401.
- Also, key uniqueness is per process (`used` = own _known plus own latest, :300). A and B uploading in the same UTC
  second PUT the same name: the second overwrites the first, and the pointer's sha256 no longer matches. The next
  restore then falls back (H1).
- Same class: a laptop running with the prod R2_* env and its own data/score.db ("present" state, :200-203).
  Not checked: Render start command (`--workers N` would be the same race inside one deploy).
- Fix direction: pointer carries instance id + generation. Snapshot PUTs use If-None-Match: *. The pointer PUT uses
  If-Match on the etag read at restore. If it fails, another writer exists: stop uploading and re-merge.

### H3. Retention is 8 snapshots by count, which is minutes of history under guest traffic (CONFIRMED)
- snapshot.py:75-76, :346-361; DEBOUNCE_S 30 (:40); every guest turn is 2-4 tracked writes (guests.py:75-82).
- With active guests that is one upload every ~30 s, so 8 snapshots cover ~4 minutes. Any bad db that gets one upload
  past the gates wipes every recoverable copy within ~4 minutes: H1, H2, M1, L9, an app bug that deletes rows, or
  SNAPSHOT_ALLOW_SHRINK left set (L8). This turns every other bug here into permanent loss.
- Fix direction: tiered retention (e.g. keep the first snapshot of each hour for 48 h and of each day for 30-90 days,
  never pruned by count), and/or R2 bucket-side protection (lifecycle/Object Lock or a second bucket).

## MEDIUM

### M1. "present" with an unreadable pointer turns the shrink gate off; an empty local db then replaces the pointer (CONFIRMED, probe4)
- snapshot.py:238-247: a failed pointer GET only warns and leaves baseline {0,0}. _shrunk (:268-274) then never fires.
- How an empty/stale local db gets there with no .restore-pending:
  (a) try_restore creates the db at :215 (f.settle -> record -> db.conn()) BEFORE it writes the pending file at :217.
      A kill/OOM/SIGTERM between them, or write_text raising (the exception escapes try_restore and the lifespan dies),
      leaves an empty score.db and no marker. On a same-disk restart that is "present" with uploads on. R2 being
      unreachable is the likely cause of the first failure, and it is the same thing that makes the pointer
      unreadable at the restart, so the two failures tend to come together.
  (b) a laptop/persistent disk with a stale db and prod R2_* env.
- Probe4: 5-user bucket, empty local db, pointer GET raises -> "present", baseline 0 -> one guest -> flush() True ->
  pointer {"users": 1}. The H3 pruning then removes the 5-user snapshots.
- Fix direction: write .restore-pending before anything can open the db. In "present", an unreadable pointer means hold,
  not baseline 0. Persist the baseline in local meta.

### M2. Writes taken while restore is "failed" exist only on ephemeral disk; a redeploy/crash before the retry drops them silently (CONFIRMED)
- snapshot.py:279 (flush returns False while failed), :400-407 (the shutdown flush does nothing), retry every 300 s (:52, :371).
- Scenario: R2 403 at boot (rotated token). Guests get keys, which are written into device NVS. Mark summons someone.
  Then Mark fixes the env, which redeploys. The new instance restores R2 and everything issued in the failed window
  is gone. Devices keep dead keys (401). The only signal is a log line and the inventory state.
- L4 below is the same loss through a shutdown race.
- Fix direction: return 503 from account-creating endpoints (guest issue, summon, invite create/consume) while state is
  failed or the budget is spent. Surface the state on /health.

### M3. Budget spent: no upload until the next UTC month, so every redeploy rolls back to the last snapshot (CONFIRMED)
- snapshot.py:279-281 (exhausted), storage.py:218-238.
- Nothing is deleted (prune runs only after a successful upload; delete is uncounted, storage.py:282-286), and boot
  restore ignores the budget (uncounted raw client, snapshot.py:104-115). Both are correct.
- But all writes made after exhaustion are lost at the next deploy. If the budget runs out between the snapshot PUT
  (:307) and the pointer PUT (:308), the newest data sits in an orphan the pointer does not name.
- Guest issuance 503s on budget (auth_routes.py:329). Summon, invites and member profile edits do not.
- The budget test (test_snapshot.py:213) proves only "stays dirty".

### M4. Transcripts are not durable: the default backend is the ephemeral file, and in R2 mode a failed write falls back to the file with no retry (CONFIRMED)
- env.defaults:111 TRANSCRIPT_BACKEND=file; transcripts.py:48-51, :62-67 (Unavailable/error -> _write_file, never retried).
  They are not in the snapshot either. audit.jsonl (audit.py:9) is also ephemeral and outside the snapshot.
- Mark's requirement names transcripts. Not checked: the prod Render value of TRANSCRIPT_BACKEND.

### M5. Snapshot names can be reused and stop sorting by upload order; prune and the fallback both order by name (CONFIRMED probe2, needs a clock step back or skew)
- snapshot.py:300-303 (`used` lacks pruned keys: _known.remove at :360), :151 (fallback = name-newest), :355-357.
- Probe2 (frozen clock): after the bump runs ahead, a pruned name (…T061710Z) is chosen again. The pointer goes to the
  name-oldest key, and the next prune deletes the restore source.
- In prod the trigger is an NTP step back, or H2 with two clocks apart. Then the fallback restores a content-old key
  that has a newer name.
- Fix direction: monotonic generation in the pointer; never make a name <= latest's.

## LOW

- L1 (CONFIRMED, probe). The late-restore merge folds only users, invites, guest_turns and r2_usage (db.py:169-179).
  guest_turns_by_user, guest_issue and meta are dropped (probe: by_user [] issue [] after merge), so the per-guest
  daily cap and the hourly issuance limit reset. The docstring at db.py:157-158 claims "guest counters".
- L2 (CONFIRMED). Duplicate handles. A summon/register in the failed state checks handles against the empty local db
  (auth_routes.py:108, :278). After the merge two users share a handle, and get_user_by_handle (users.py:100) returns
  either one. The handle index is not UNIQUE (0001_init.sql:16), so concurrent summons with one handle race (TOCTOU)
  too. id/api-key collisions: random 12/32 bytes, nothing found.
- L3 (PLAUSIBLE). _flush clears dirty (snapshot.py:282) before db.backup/tempdir (:283-286). An exception there
  (tmp full) escapes with dirty cleared. With no further write, those changes never go up, and at shutdown they are lost.
- L4 (PLAUSIBLE). stop() cancels the loop while a retry try_restore may still run in its thread (:373). The final
  flush reads state == "failed" (:279) before the thread sets "restored", and the merged db is never uploaded
  (a subset of M2).
- L5 (PLAUSIBLE). conn() sets _conn before the hooks run (db.py:90-92). If _hash_existing_keys raises partway, the hooks
  never rerun in that process, and rows still plaintext (from a restored older snapshot) cannot authenticate (401)
  until a restart. A crash mid-hash is otherwise safe: per-row, idempotent, rerun on the next open.
- L6 (CONFIRMED, availability only). groqmeter refuses guests on ANY window of any endpoint/model (groqmeter.py:118),
  including member-only models. A reset hint with no unit or an unknown format parses to 0 (:36-38), so that window
  counts as already reset (:106) and never cuts guests. Kinds with '-' are ignored (:46 `\w+`). Guests are never cut
  off forever: entries expire at reset_at, and any Groq reply refreshes them. A 429 records remaining 0, so guests stop
  until reset: correct. Members are never consulted (guests.py:111-113, beam.py:407-410): confirmed.
- L7 (PLAUSIBLE, perf). groqmeter.record is called synchronously from async code (llm.py:430 via :661/:737/:787;
  beam.py:208/:223). Every 30 s it does a sqlite write (:81-88) holding groqmeter._lock, so if db._lock is held by a
  backup or restore merge in a thread, the event loop stalls (all beam sockets). Lock order is groqmeter -> db only:
  no deadlock found.
- L8 (CONFIRMED, procedural). R2_ALLOW_FRESH_START and SNAPSHOT_ALLOW_SHRINK are Render env vars that persist. Only the
  docs say "unset after". ALLOW_SHRINK left on turns the gate off for good (:289). FRESH left on is still guarded by
  the marker and the root LIST (:182-187): fine.
- L9 (CONFIRMED). Shrink gate weaknesses (:268-274, :309):
  - Guests count as users, so up to 30/h of guest mints can mask lost members.
  - The baseline resets on every upload, so for base >= 10 each upload may drop 10% of the last one and losses compound.
  - For base < 10 any drop is refused (2 -> 1 refused, 0 -> 0 passes, correct).
  - Only users/invites are counted: any other table can shrink to nothing unchecked.

## INFO / checked clean
- The old H1 is fixed. With no local db the restore uses the raw client (snapshot.py:104-115) and does not open the db
  until the answer is known. On failure uploads stay off and .restore-pending persists the failed state. Tests at
  test_snapshot.py:241-348.
- R2 errors: 5xx/403/timeout/ListBucket denied raise -> "failed" (storage.py:108-120). Only a 404 or a corrupt body
  falls back, and the fallback is H1.
- Partial merge on crash: the merge runs in score.restore and is swapped in with an atomic replace (db.py:161-184).
  A crash before the swap leaves the old db plus pending -> retry. A crash after it leaves pending set -> re-merge
  (idempotent).
- API keys: verify_api_key (auth_routes.py:381-391), auth.py:97-99 and beam _authorize (beam.py:131-138) share one path.
  A stored "sha256:" value is refused as a credential (users.py:104-105). save_user re-hashing is idempotent
  (users.py:73-74). Old snapshots keep plaintext keys until they are pruned.
- The migration runner is transactional per file (db.py:56-76): the old L1 is fixed.
- The old L6 (shutdown flush race) is fixed by _flush_lock (snapshot.py:264).
- backup() runs under db._lock (consistent), and integrity_check runs on the copy, not the live file (snapshot.py:283-287).
  Accounting is atomic SQL increments. Check-then-count can overshoot the budget by a few requests: harmless.

## Tests worth adding (scenario -> expected)
1. Fallback restore (pointer object 404 once, or corrupt) -> hold set, uploads off, pointer's key never pruned (H1).
   Rewrite test_snapshot.py:81-99, which currently asserts the loss.
2. After any restore, N > KEEP uploads -> every key newer than the restore source still exists (H1/H3).
3. Two snapshot "instances" (swap module state) sharing one FakeR2: interleaved uploads in one second -> no overwrite;
   a second writer is detected (H2).
4. Kill between settle and pending: monkeypatch _pending_file().write_text to raise -> next try_restore must not be
   "present" with uploads on (M1).
5. "present" with a pointer GET that raises -> hold, no upload of a smaller db (M1; probe4 is the template).
6. Clock steps back 1 h between flushes -> a new key never <= latest, prune never deletes the pointer target (M5).
7. Late-restore merge keeps guest_turns_by_user and guest_issue (L1); duplicate handle across the merge (L2).
8. FakeR2 failure modes per key: 5xx only on the pointer, a truncated body (half the bytes), 403 on LIST -> "failed",
   never a fallback (current FakeR2.fail is all-or-nothing).
9. stop() while the retry thread is mid-restore -> the merged db is uploaded (L4).
10. groqmeter: reset "30" (no unit) and "6m0s"; headers object with mixed-case keys; 429 with remaining 0 -> guests
    refused until reset, members never.
11. TRANSCRIPT_BACKEND=r2 with R2 down -> the transcript must not end up only on ephemeral disk (M4).

## Not checked
Render start command/workers, zero-downtime settings, the prod values of TRANSCRIPT_BACKEND/ALLOW_* env, real R2
semantics (conditional PUT support assumed per S3 API), Pocket side.
