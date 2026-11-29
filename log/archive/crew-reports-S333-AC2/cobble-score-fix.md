# cobble-score-fix
Tests: 378 passed, 15 skipped (was 359).
1 HIGH restore: snapshot.try_restore; 404 = fresh (uploads on); other failure = state "failed", uploads off, retry every SNAPSHOT_RESTORE_RETRY_S (300); GET runs before the db exists (counted after); late restore merges local users/invites/counters (db.replace_with); inventory r2.restore + uploads_enabled.
2 guests: take_turn(user_id) per-guest (GUEST_PER_GUEST_DAILY_TURNS=100) + shared pool, after rate limit on /chat and after TOO SHORT/STT on beam (migration 0002).
3 GUEST_ISSUE_PER_HOUR=30 -> 429, db counted.
4 _require_admin: X-Admin-Key alone OK; Bearer admin tier OK; else 401/403.
5 audit defaults to DATA_DIR/audit.jsonl (AUDIT_LOG_PATH empty in env.defaults/.env.example); export only that file, streamed from a temp file (also fixes L8).
6 api_key hashed at rest (sha256:, lookup hashes input, a stored hash is rejected as a credential, old rows hashed on open). Documented the rest (snapshot/export hold accounts, BYO enc, transcripts).
7 SigV4 query built once (%20), migrations one transaction each, lang [A-Za-z -'] <=32, transcript tag strip loops + case-insens, L6 flush lock.
8 `error` documented terminal in the Beam doc (firmware rabble_beam_score.c:1147 treats done|error identically).
Skipped: L2 list() paging count (list unused in prod); L5, M3, M1 Worker, I1 (Pocket side); L7 (laptop edge: legacy JSON import skipped when a snapshot restores; users/*.json stay on disk); per-guest/issue counters not merged on late restore (tiny).
Note: server/.env (gitignored, local) still has AUDIT_LOG_PATH=audit.jsonl; clear it to use the new default. Existing deployed users get their keys hashed on first boot; the old plaintext rbbl_ keys keep working (lookup hashes the presented key).
