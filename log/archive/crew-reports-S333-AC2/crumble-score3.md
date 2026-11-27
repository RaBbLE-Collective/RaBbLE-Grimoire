# CrumBbLE sCoRE pass 3 (uncommitted tree, .venv/bin/python, py3.14, pytest 9.2.0)
- Full suite x5: 443 passed, 15 skipped, 1 warning each (~35s). -x: same. 3 shuffled file orders: same.
- pytest-randomly and xdist NOT installed: no random-order or -n run possible with plugins (shuffled file order by hand only).
- tests/test_transcripts.py alone x20: 0 failures (10 passed each). Prior 4-failure flake did not reproduce.
- Probes: /tmp/rabble-crew/crumble3/e2e.py, overlap2.py
- e2e (FakeR2, real lifespan via TestClient): admin invite -> summon -> profile edit -> 5 transcript turns -> lifespan stop -> restart on wiped DATA_DIR: user EDITED, invite consumed True, 5 transcript lines in bucket. PASS.
- Overlap (instance ids distinct; B moves pointer, stale A edits other user, flush -> FENCED, stop() re-merges): FINAL u1=A-U1, u2=B-U2, B's consumed invite True. No lost edit. PASS.
- Harness gotcha: two instances in one process share snapshot.INSTANCE; with same id the 412 is "adopted" as lost response (_put_pointer) and B's edits were overwritten. Not a real-world case (INSTANCE per process) but note FakeR2.put returns no etag.
- Same-row concurrent edit (A and B both edit the SAME user row): newer updated_at wins whole row, so a stale-copy save of another field can revert the other writer's field (row-level LWW, field-level loss). By design of the merge, worth knowing.
- Render: server/Procfile (see below); render.reference.yaml in sCoRE repo is absent (render.yaml absent); Grimoire reference has startCommand `uvicorn main:app --host 0.0.0.0 --port $PORT`, no --workers (uvicorn default 1), healthCheckPath /health, no shutdown grace set (Render default), file says it has drifted from the live service and live env is via render-ctl.sh.
web: uvicorn main:app --host 0.0.0.0 --port $PORT
