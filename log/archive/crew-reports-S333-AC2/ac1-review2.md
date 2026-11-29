# AC1 re-review (NiBbLE pass 2), 2026-11-16 — RaBbLE-sCoRE uncommitted diff

Method: read new db.py / storage.py / auth_routes.py / snapshot.py / conftest.py / test_db_pg.py;
throwaway postgres:17-alpine container on 127.0.0.1:55432 (removed after). Probes: /tmp/nibble-probe/probe3.py,
probe4.py. .env.local not read; Neon not touched.
- TEST_DATABASE_URL=<container> pytest tests/test_db_pg.py tests/test_db_users.py: 31 passed, 7 skipped
  (the skips are the sqlite-param "Postgres only" and pg-param "SQLite-specific" mirrors; postgres params really ran).
- DATABASE_URL=<container> pytest tests: 458 passed, 39 skipped; container public schema has 0 tables
  afterwards, so conftest._sqlite_unless_parametrized isolates the suite.

## Closed (verified)
- H1 storage.py:229-231, 261: record x2 -> class_a 2; merge_usage keeps max (9). Covered by test_db_pg.py:24.
- H2 db.py:186-187 autocommit: transaction_status IDLE after a read (probe3); test_db_pg.py:55.
- M1 db.py:258-281: writes never retried; test_db_pg.py:111 fakes drop-after-apply, n == 1.
  Retry list excludes 57014/55P03/40xxx. sqlstate None only retries READS: a read the server already
  received is idempotent; no db.query() call site issues INSERT/UPDATE/DELETE/RETURNING (grep).
- L1 _translate (db.py:52-92): "why?", -- ok?, E'it\'s ?' all OK on PG (probe3).
- L2 str/repr/traceback of the connect error are clean (db.py:189).
- L3 db.py:182-183 refuses DATABASE_SCHEMA on a -pooler url; test_db_pg.py:85.
- L4 db.py:132: CREATE schema_migrations now under the advisory lock; test_db_pg.py:142 (3 procs) passes.
- L5 export now ships db.json on PG; test fixture needs explicit TEST_DATABASE_URL, refuses -pooler.
- SET LOCAL lock_timeout/statement_timeout (db.py:115-122) only inside explicit BEGIN..COMMIT:
  transaction-scoped, safe under pgbouncer transaction mode. Advisory xact lock released at COMMIT/ROLLBACK.

## OPEN

### N1 MEDIUM (CONFIRMED) no client-side timeout: a stalled server hangs the whole process
db.py:186-187 and _run (db.py:274): no statement_timeout/tcp keepalive/tcp_user_timeout on app
statements; the 30s ping (db.py:243-248) is itself an unbounded SELECT 1. probe4: `podman pause` the
server, guests.take_turn() blocked for the full 20s window and another thread could not take db._lock
(acquire(timeout=20) -> False); it completed only after unpause. Server-side statement_timeout cannot fire
either, the server is not running. Scenario: Neon compute restart or network blackhole mid-request ->
every request queues on _lock, and since db calls are sync inside async routes (M2, unchanged:
no to_thread in db.py/auth.py/users.py) the event loop stops too: health checks fail, Render restarts.
Writes are not lost or doubled (an error surfaces once the socket errors), but nothing bounds the wait.
Fix direction: connect kwargs keepalives=1, keepalives_idle, tcp_user_timeout (catches dead peers);
a client-side deadline for the frozen-server case (psycopg cancel from a timer, or run db calls in a
thread with a timeout); a session statement_timeout via options= is unreliable through the Neon pooler.

### N2 LOW _translate refuses legitimate literals containing $word$
db.py:57: the regex runs over the whole string before lexing, so `'cost $5$' <> ?` raises ValueError
(probe3). No current call site has it, but user-derived SQL never does either: impact is a future
query someone writes with a $..$ inside a string literal or comment. Refusing only outside literals fixes it.

### N3 LOW secret still reachable via __context__
db.py:189 `raise ... from None` sets __suppress_context__ but __context__ still holds the original
ProgrammingError with the password in its message (probe3: __context__ leaks: True; traceback: False).
traceback/logging/uvicorn honour suppress, so no current leak (no sentry or __context__ walkers in
server/). An error reporter that walks __context__ (Sentry does chain exceptions; whether it honours
__suppress_context__ unverified) would ship it. Could raise outside the except block to drop context.
test_db_pg.py:82 checks __cause__ (always None after `from None`), so it cannot catch this.

### N4 LOW migration-time edges
- db.py:118-122 lock_timeout 30s also bounds the advisory-lock wait: a second instance booting while the
  first runs a migration over 30s fails boot with LockNotAvailable (not retried). Tiny migrations today.
- db.py:132 / 148 run _pg_txn_lock outside the try: if BEGIN/SET/lock fails, no ROLLBACK, and conn()
  (db.py:207-212) drops the half-open psycopg connection without closing it (fd leaks until GC).
  db.py:141/161 ROLLBACK on a dropped connection raises and masks the original error.

### N5 LOW guests compensating decrement not atomic
guests.py:81-82: with writes now non-retried, a connection error on the shared-pool UPDATE or on the
decrement leaves the per-guest counter incremented with no turn taken (a guest loses one turn of the
daily cap). Pre-existing shape, made a little likelier by fail-fast writes.

## /admin/export db.json
auth_routes.py:251-256 / db.py:325-330: users rows include api_key (sha256 hash of the bearer key),
byo_key_enc (Fernet under JWT_SECRET, which is env, not in the db), email; meta holds groq_limits,
json_imported, last_snapshot, lineage (fallback_hold unused on PG). Same content the SQLite score.db
export already shipped, documented at auth_routes.py:241-243 as a secret. Caller: _require_admin
(auth_routes.py:79-88): X-Admin-Key compared with hmac.compare_digest, or an admin-tier user. No new exposure.
On PG, snapshot.state="disabled" -> uploads_enabled() True (snapshot.py:95-96), so _require_durable does not 503.
