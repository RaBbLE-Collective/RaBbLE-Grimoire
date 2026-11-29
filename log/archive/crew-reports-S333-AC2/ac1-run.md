migrations OK; versions: ['0001_init', '0002_guest_caps', '0003_updated_at']
current_schema: ac1_conc_14825
create_guest ok guest-50c590
get_user True by_key True
update upd
take_turn True True
turns [{'n': 2}]

AC1 run notes (CrumBbLE). Scripts: /tmp/ac1_pooled.py, /tmp/ac1_ro.py.
plain pytest: 460 passed, 17 skipped (/tmp/rabble-crew/ac1-pytest-plain.txt)
test_db_users.py -v: 16 passed, 2 skipped (backup + failed_migration on PG)
pytest with .env.local exported globally: 82 failed/378 passed (env pollution of non-PG tests; not a standard run)
pooled+DATABASE_SCHEMA: 7/8 OK; 1 early run failed 'relation "meta" does not exist' while another pytest ran concurrently, not reproduced in 6 reruns
concurrent first boot (3 procs, fresh schema): 2 of 3 die UniqueViolation pg_type_typname_nsp_index (schema_migrations); CREATE SCHEMA race pg_namespace_nspname_index when schema absent
