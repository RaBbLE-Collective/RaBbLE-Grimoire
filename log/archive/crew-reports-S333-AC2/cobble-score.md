# cobble-score notes

Tests: .venv/bin/python -m pytest tests -q -> 359 passed, 15 skipped (baseline 316 passed, 15 skipped; 43 new).
Venv: created /RaBbLE-sCoRE/.venv (uv); installed server/requirements.txt + pytest, pytest-asyncio, rich, textual (the last two for existing ui tests). No new runtime deps.

## Files
server/storage.py (new)    R2 S3 client (hand-rolled SigV4 over httpx; verified against the AWS docs example signature), accounting, budgets
server/db.py (new), server/migrations/0001_init.sql   sqlite + numbered-SQL runner
server/snapshot.py (new)   restore on boot, debounced upload (30 s), shutdown flush, usage object, INFO log every 10 min
server/guests.py (new)     issue guest, shared daily turn budget
server/translate.py (new)  pure prompt
server/users.py            same public API on the db, one-time JSON import (files left in place)
server/auth.py             guest tier: Groq pin on api-key path, blocked in require_member
server/auth_routes.py      POST /users/guest, GET /admin/inventory, GET /admin/export, guests cannot PUT /users/me
server/main.py             lifespan (snapshot start/stop), guest limit on /chat and /chat/complete
server/beam.py             translate mode, guest auth pin/chain/limit
server/transcripts.py      storage.py, file fallback; CF REST path gone
server/env.defaults, CONTEXT.md
tests/: conftest.py (FakeR2, data_dir/r2 fixtures, audit to tmp), test_storage, test_db_users, test_snapshot, test_guests, test_transcripts, test_translate
Grimoire: RaBbLE-Pocket/RaBbLE-Pocket-Beam-Protocol.md (Translate turns section)

## Mark: R2 steps
1. Cloudflare dashboard > R2 > Create bucket, e.g. `rabble-score` (new, NOT the firmware bucket). Leave public access off.
2. R2 > Manage API tokens > Create API token. Permission: Object Read & Write. Specify bucket: only `rabble-score`. No TTL needed. Copy Access Key ID, Secret Access Key, and the S3 endpoint (https://<account id>.r2.cloudflarestorage.com).
## Render env (service > Environment)
R2_ENDPOINT, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET=rabble-score
GUEST_ISSUE_SECRET=<long random, also give to the Pocket builder/device config>
Optional: R2_PREFIX (default score/), R2_CLASS_A_BUDGET (800000), R2_CLASS_B_BUDGET (8000000), GUEST_DAILY_TURNS (400), TRANSCRIPT_BACKEND=r2
Existing: RABBLE_ADMIN_KEY (for inventory/export), GROQ_API_KEY, JWT_SECRET.
Before the first deploy with R2: GET /api/v1/admin/export (header X-Admin-Key) to keep a copy. First boot with R2 and no snapshot starts empty (imports JSON files if present).

## Differences from the brief
- Hand-rolled SigV4, not boto3 (fewer deps, ~60 lines, checked against AWS's published test vector).
- The usage object in R2 lags its own put by one request (written after the snapshot put is counted); db counts exactly. On restore the larger of db/object wins.
- Guest turns counted at beam turn start (voice, text, translate, capture) and on /chat + /chat/complete; the demo "guest" (no key) is untouched.
- Guests are additionally blocked from PUT /users/me (else they could switch llm_backend off Groq).
- Beam guest: chain filtered to groq providers (falls back to default chain), no laptop-node route.
- Brief says reply ends with turn.end; the real wire is `done` (as voice), kept.
- list() pagination counts as one Class A for the whole call (list is unused today).
- Pocket-voice caveat: TTS model is Orpheus English-only; translated speech in other languages will sound wrong. Reused voice param as asked; a multilingual TTS model is a follow-up for Mark.
- Admin export contains plaintext api_key column (same as the old JSON files) and transcripts: treat as secret.
- Beam history/kept notes remain in memory (not in scope).
- sessions/ dir still file-based on ephemeral disk (not in scope).
- Grimoire has other uncommitted changes (log/) that are not mine.
