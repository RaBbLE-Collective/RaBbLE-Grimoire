# AC1 review (NiBbLE) — Postgres backend in RaBbLE-sCoRE, uncommitted diff, 2026-11-16

Method: read diff + all db call sites; ran tests/test_db_users.py against a throwaway local
postgres:17-alpine container (16 passed, 2 skipped); probe scripts in /tmp/nibble-probe/ (container removed).
.env.local not read. Neon itself not touched.

## H1 (CONFIRMED) R2 accounting SQL is not portable: every R2 request fails on Postgres
server/storage.py:259-261 record(): `ON CONFLICT(month) DO UPDATE SET class_a = class_a + excluded.class_a`
-> psycopg AmbiguousColumn: column reference "class_a" is ambiguous (Postgres needs r2_usage.class_a).
storage.py:276 _count() runs before every R2 call, so with DATABASE_URL + R2 configured, transcripts PUTs,
firmware/companion blobs, usage object all raise. storage.py:228-230 merge_usage(): same ambiguity, and
2-arg MAX() is SQLite-only (Postgres: GREATEST). merge_usage is currently only reached via snapshot.load_usage,
which start() skips on Postgres, so latent, but it is the same bug. Tests: no Postgres test covers storage.py
or guests.py (fixture is only in tests/test_db_users.py). guests.take_turn probed OK on PG.
Note replace_with's MAX(n, excluded.n) is sqlite-only by design (guarded).

## H2 (CONFIRMED) reads leave the connection idle in transaction
db.py:186-190 _run(commit=False) never commits/rolls back; autocommit=False, so the first SELECT opens
a transaction that stays open until the next write. Probe: after users.get_user(): transaction_status=INTRANS,
pg_stat_activity state 'idle in transaction'; it holds AccessShareLock on users.
Failure: rolling deploy (Render boots new instance while old one serves): new instance's migration
(any future ALTER TABLE users) waits forever for AccessExclusiveLock (probe: ALTER from 2nd conn hit
LockNotAvailable under lock_timeout=2s; there is no lock_timeout in _migrate, so it hangs) while
holding the advisory lock, boot never finishes. Also pins a server conn under pgbouncer transaction
mode (defeats the pooled url) and keeps the session non-idle. Fix direction: autocommit=True for
single statements, or commit/rollback after reads.

## M1 retry can double-apply a non-idempotent write
db.py:184-197: the retry wraps c.commit(). If the connection drops after the server committed but
before the ack (pooler reset, Neon compute restart), OperationalError -> close -> statement re-run.
Doubles: guests.py:77/81 `n = n + 1` (guest burns two turns, can hit cap early), storage.record
`class_a + 1`, guests.py:101 issuance slot. consume_invite / upserts are idempotent. Only retry
when the failure happened before COMMIT was sent (or only for reads). Also psycopg.OperationalError
includes QueryCanceled, LockNotAvailable, DeadlockDetected, SerializationFailure: these are retried
too after a full reconnect + _migrate + hooks; benign but not what the docstring says. Reasoned, not probed.

## M2 synchronous network I/O on the event loop under a global lock
db calls are sync inside async routes (auth_routes.py:162, 365; auth.require_user deps). With Neon,
each query is a network round trip; a cold compute or reconnect (connect_timeout=15, db.py:131) blocks
the whole event loop and every other request queues on _lock. Pre-existing design, newly expensive.
Not measured.

## L1 _translate is a naive lexer (no injection, but wrong placeholder counts)
db.py:51-65: `?` inside "double-quoted ident", -- comments, /* */, E'..\'..' escapes, or $$ bodies
becomes %s -> ProgrammingError "2 placeholders but 1 parameters" (probed: all three fail). Params
stay bound, so no SQL injection; `%` doubling is correct (probed LIKE 'a%' with params OK; users.py:179
LIKE 'sha256:%' with no params passes through untouched, psycopg skips % parsing when params is None).
No current call site trips it. Postgres jsonb `?` operator would also break.

## L2 DATABASE_URL leak path on a malformed value
psycopg ProgrammingError on an unparseable DSN echoes the full string incl. password (probed: a
quoted env value `"postgresql://u:pw@..."` -> `missing "=" after ""postgresql://u:pw@...""`). conn()
raises it to the request; uvicorn/FastAPI logs the traceback to host logs. Well-formed URL errors
(auth failure, bad URI param) are clean. Consider catching in _open_pg and re-raising without the text.

## L3 DATABASE_SCHEMA with a pooled url silently drops search_path
db.py:132-137: SET search_path is session state; on pgbouncer transaction mode later statements can
land on a server conn with default search_path -> tables in public. Docstring says direct url only,
but nothing enforces it (e.g. refuse when host contains -pooler). Prod does not set it today.

## L4 migration bootstrap race
db.py:98 CREATE TABLE IF NOT EXISTS schema_migrations runs before the advisory lock; two instances
first-booting on an empty db can race to "duplicate key value violates unique constraint
pg_type_typname_nsp_index". Rest of the locking is right: xact lock + re-check per file, released at
COMMIT/ROLLBACK, works through a transaction-mode pooler. Also `done` read before lock is fine (re-checked).

## L5 behaviour changes without tests
- auth_routes.py:252: admin export on Postgres silently omits all user data (no score.db, no note in the
  tarball). auth_routes.py:209 inventory still reports db_file size for a file that does not exist.
- tests/test_db_users.py:20-27: falls back to .env.local and strips "-pooler": runs CREATE SCHEMA/DROP
  SCHEMA ... CASCADE on whatever database that url points at (likely the real Neon db); schema leaks
  if teardown never runs (it is after yield, so a crash in the fixture body or a killed run leaves it).
- Only test_db_users.py is parametrised; if DATABASE_URL is exported in the shell, other suites
  (conftest data_dir does not delenv it) run against Postgres unintentionally.

## Checked, fine
dict_row + dict(r) path; _migrate pg/sqlite branches; prepare_threshold=None disables server-side
prepares (pooler-safe); close() swallowing errors; RLock re-entry close() inside _run; snapshot
start/flush/stop guards; backup/replace_with guards; schema name validation (alnum/_ only, quoted).
