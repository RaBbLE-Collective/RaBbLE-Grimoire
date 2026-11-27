# NiBbLE review 3: sCoRE fix pass 3 (snapshot.py, storage.py, db.py, tests)

Read-only. Full suite run once: 418 passed, 15 skipped (33.97 s). Scratch probes, not in the repo:
/tmp/nibble-probe3/test_p3.py, test_p3b.py (they use the repo FakeR2 through conftest). Paths are relative to RaBbLE-sCoRE.

Verdict: H1, H2 (for inserts) and H3 are closed. One silent-loss class is still open: every merge only
inserts rows, so UPDATEs made by a fenced, failed or self-fenced instance are thrown away. Fencing now
puts that merge on the normal path of every deploy overlap. Not a deploy-ready persistence layer yet.

## Prior findings: closed?
- H1 CLOSED (probe test_p3b). A corrupt pointer object gives a fallback with fallback_hold set and uploads off.
  After a disk wipe (Render redeploy) the hold is re-derived from R2, because the pointer never moved.
  The ack via SNAPSHOT_ACCEPT_FALLBACK resumes uploads. Then 60 uploads 7 min apart (about 7 h) ran.
  The bad pointer key is still in R2, and the protect list is carried in the pointer (snapshot.py:475-477, :558).
  The baseline is max(pointer, restored) (:332).
- H2 CLOSED for row inserts. Snapshot PUTs are create-only (:480). The pointer PUT uses If-Match on the md5
  etag (:482-485). Cloudflare documents If-Match and If-None-Match on PutObject as atomic with 412 on failure.
  Etag = md5 holds here: the pointer is always a small single-part PUT from our own client, so multipart etags
  never apply (SSE-C would break it; it is not used). Generations order the names across clocks (:466) and fix the
  old M5. Header signing includes the conditions (storage.py:63,104). But see N1: updates are not covered.
- H3 CLOSED. Retention keeps the newest 8, the first snapshot of each hour for 48 h and the first of each day for
  90 d (:528-547). Prune runs only after a successful upload and never removes newest, latest or protect.
- Old M1(a) closed (pending is written before the db opens, :315, :327). M1 "present + unreadable pointer" is now
  a hold (:376-379). L1 closed (db.py:177-182). L3 closed (:449-452). L4/M2 partly closed (stop() re-merges, :609-614).

## New / remaining findings

### HIGH
N1. A merge only inserts, so UPDATEs from the losing instance are reverted silently (CONFIRMED, test_p3.py::test_fence_merge_drops_updates)
- db.py:169-175: `INSERT ... WHERE id/token NOT IN main`. Restored rows win. Updates go through
  ON CONFLICT DO UPDATE / UPDATE (users.py:115 save_user, :144 _save_invite, :167 consume_invite).
- Scenario: on deploy overlap, B (new) restores pointer P. A (old) stays dirty, because guest turns write
  with track=True (guests.py:75-82, db.py:103). A's stop() flush moves the pointer, and B's next flush gets 412,
  so it is fenced (:416-426). In the window between restore and re-merge (debounce 30 s + RETRY_S 300 s),
  B takes profile edits, BYO-key changes (auth_routes.py:375) and invite consumes. The re-merge restores A's
  rows over them.
- Probe output: `display_name = N | invite consumed = False` after the merge (EDITED and consumed=1 before).
  So a single-use invite becomes reusable (a security side effect), and the profile/BYO key silently reverts.
- The same loss applies to every late restore after "failed" (M2 window) and to N2.
- Fix direction (CoBbLE): track per-row updated_at/rev (or a local change journal since the restore)
  and merge last-writer-wins per row. consumed must be monotonic (MAX). Or refuse writes while fenced/failed (N4).

### MEDIUM
N2. Self-fence when a pointer PUT lands but its response is lost (CONFIRMED, test_self_fence_after_lost_pointer_response)
- snapshot.py:484-486: _ptr_etag only advances on a clean return. A timeout after R2 committed leaves the old
  etag, and the next flush gets 412 and goes "failed" (:493-496), even though the pointer's writer == INSTANCE.
  Probe: `state: failed, pointer writer is us: True`. After the re-merge the edit is reverted (N1).
- Fix direction: on 412, GET the pointer. If writer == INSTANCE and key == the last key we PUT, adopt its etag.

N3. "present" uploads with no lineage check: the fence proves "nobody wrote since my boot read", not "my db descends from the pointer" (CONFIRMED, test_present_stale_db_wins_pointer)
- snapshot.py:298-302, :360-375. A stale local db (laptop with prod R2_* env, or a restarted disk) reads the
  current pointer, so it gets the current etag and a max baseline. It passes the 10% gate (:400-406) and wins
  the pointer. Probe: 10-user stale db vs an 11-user pointer -> `stale upload accepted: True`,
  `pointer db has 'late': False`. If prod is running, it is fenced and merges its inserts back (updates lost, N1).
  If prod is asleep or redeploying, the next boot restores the stale db and 'late' survives only in tiered snapshots.
- Fix direction: store the restored/uploaded pointer key (or gen) in local meta. In "present", a mismatch with
  the pointer means restore-and-merge (local=True path) or hold, never upload.

N4. Writes taken during fallback_hold / hold / "failed" are lost for certain, because every remedy is a redeploy (CONFIRMED, test_p3b)
- The ack (SNAPSHOT_ACCEPT_FALLBACK), SNAPSHOT_ALLOW_SHRINK and credential fixes are all env changes, so each one
  restarts on a fresh disk. Probe: user "x" created while held -> `x survived: False` after the wipe.
  Guest keys minted in that window are already in device NVS and then 401. See deferral 1.

### LOW
- L-a storage.py:115: 409/412 on ANY put becomes PreconditionFailed, including the unconditional usage PUT
  (snapshot.py:491). Any 409 there fences a healthy writer -> N1 window.
- L-b snapshot.py:270-273: if writing the hold file fails, it only logs. A restart on the same disk is then
  "present" with no hold, so uploads continue on the fallback lineage and the skipped keys were never added to
  protect (only ack adds them, :282). Unlikely: the pending write on the same disk succeeded moments before.
- L-c snapshot.py:366-370: "present" with the pointer missing and no marker uploads with baseline 0 and a
  create-only pointer. It does not check for existing snapshot keys the way _fresh_refusal (:255) does.
- L-d Transition: the first deploy of this change overlaps an instance running the old code. That instance
  writes the pointer unconditionally and prunes by count, so the fence holds only when both sides run pass-3
  code. Not checked: whether prod runs any snapshot code today (AGENT.md says nothing deployed).
- L-e snapshot.py:541-546: retention trusts the wall clock. A forward step of more than 90 d prunes everything
  but the newest 8 and protect in one prune.
- L-f snapshot.py:609-614: stop() may do 2x (try_restore + flush), each with up to 3 x 1 s pointer retries
  plus downloads. Past Render's SIGTERM grace, SIGKILL drops the fenced rows (not checked: the grace value).
- Carried over, untouched: L2 duplicate handles across a merge, L9 gate compounding and guests counted as users,
  L6/L7 groqmeter (groqmeter.py is unchanged in this diff). guests.take_turn marks dirty even when it refuses
  (an INSERT ... DO NOTHING with track=True).

## Deferrals: deploy blocker?
1. 503 on credential minting (guest issue, summon, invite create/consume, profile save) while state is failed,
   hold or fallback_hold: BLOCKER. N4 means those writes are lost for certain, and they are credentials stored
   on devices. It also closes most of N1/N2's window if fenced is included.
2. Durable transcript spool: BLOCKER under Mark's invariant as stated, because transcripts are named data and
   env.defaults:111 defaults to the ephemeral file. It becomes a non-blocker only if Mark rules transcripts
   best-effort. Not checked: the prod TRANSCRIPT_BACKEND.
3. guests.py counter-write tracking: NOT a blocker for data safety. It costs budget: an upload every 30 s
   under guest traffic is about 3 class-A ops each. If that exhausts the budget, M3 applies: no uploads until
   next month, and every redeploy rolls back. Size SNAPSHOT_DEBOUNCE_S / the budget against it.

## Not checked
Render grace period, overlap timing, worker count. Real R2 (docs only, no live conditional-PUT test; worth one
smoke test against a scratch bucket: If-Match with a stale etag -> 412). Pocket side.
