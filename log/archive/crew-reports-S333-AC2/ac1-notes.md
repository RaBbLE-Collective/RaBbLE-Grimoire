AC1 notes (CoBbLE)
- db.py: DATABASE_URL -> psycopg3 (dict_row, prepare_threshold=None for pooled pgbouncer), else SQLite. ? -> %s translated in db._translate (quote-aware, % doubled when params). Single conn + lock; one reconnect-retry on OperationalError (Neon idle drop); rollback on failed stmt. Migrations: same files, advisory xact lock per file on PG.
- DATABASE_SCHEMA optional (creates + search_path); needs DIRECT url (tests strip "-pooler"). Production = pooled url, no schema.
- Migrations needed no changes (already portable).
- snapshot.start/flush/stop skip on PG; auth_routes /admin/export skips db copy on PG; db.backup/replace_with raise on PG; dirty tracking off on PG.
- Not checked: Render deploy, pooled-url run (tests use direct url for search_path), concurrency under multiple instances, transcripts R2 unaffected.
- .gitignore modified + neon.ts/package*.json untracked were already in tree, not mine.

## Fix pass (NiBbLE/CrumBbLE findings)
- H1 storage.py record/merge_usage: qualified r2_usage.col, CASE instead of MAX (portable both engines).
- H2 PG connection is autocommit (no idle-in-transaction); migrations use explicit BEGIN with SET LOCAL lock_timeout 30s / statement_timeout 120s.
- M1 writes never retried; reads retried once on connection-level sqlstate only (None/08/57P01-03). _live() pings SELECT 1 after 30s idle so stale sockets fail on the ping, not a write.
- M2 global lock still held across the network (single-process, kept simple); connect_timeout=10 documented in db._CONNECT_TIMEOUT.
- First-boot: advisory lock taken before CREATE TABLE schema_migrations and before CREATE SCHEMA.
- Low: _translate lexer (comments, "idents", E'', refuses $$); connect errors re-raised without driver text; DATABASE_SCHEMA refused on -pooler; /admin/export ships db.json on PG; conftest forces SQLite (delenv DATABASE_URL) and `backend` fixture needs TEST_DATABASE_URL (direct url), throwaway schema.
- New tests/test_db_pg.py. Run PG: export TEST_DATABASE_URL=<direct url>.
