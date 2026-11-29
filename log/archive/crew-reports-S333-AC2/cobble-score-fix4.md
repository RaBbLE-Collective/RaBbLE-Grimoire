# CoBbLE sCoRE fix pass 4 (uncommitted, RaBbLE-sCoRE)
- migrations/0003_updated_at.sql: updated_at on users + invites (the only UPDATEd tables with rows worth merging; guest/r2 counters already MAX; meta restored-wins), backfilled from join_date/created_at.
- db.py: now_ts(); replace_with migrates the local db first, then newer-updated_at wins per row, invites consumed/consumed_by only move forward.
- users.py: updated_at set in save_user, _save_invite, consume_invite (_hash_existing_keys deliberately not bumped).
- snapshot.py: lineage meta (snapshot_lineage) set on restore/upload; _diverged() makes a "present" db restore+merge instead of upload (legacy dbs with no lineage merge once); _put_pointer adopts own landed pointer on 412 (writer==INSTANCE and key==last put) then retries once; usage PUT failure no longer fails the flush; fallback hold persisted to file AND db meta, neither => state failed + CRITICAL log; _clear_hold.
- storage.py: 409/412 -> PreconditionFailed only for conditional puts.
- auth_routes.py: _require_durable() 503 (Retry-After 300) on register, admin invite, summon, guest issue, profile update when not snapshot.uploads_enabled().
- tests/test_snapshot_pass4.py (19 tests), test_db_users.py migration list updated.
Suite: 443 passed, 15 skipped (x3). One earlier full run showed 4 transcript-test failures that did not reproduce in 3 reruns: unexplained, CrumBbLE should watch.
Note: 503 is also returned while a fallback hold is up; unconfigured R2 (state disabled) is unaffected.
