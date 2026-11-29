# Crew reports, S333 to AC2 (2026-11-13 to 2026-11-16)

Rescued from `/tmp` before a reboot. Archive, not live docs: findings were current when written.

- `nibble-review*.md` (1 to 5): NiBbLE review passes on the sCoRE snapshot/R2 work. Pass 5: no deploy blocker, 3 LOW residuals.
- `ac1-review*.md`, `ac1-notes.md`, `ac1-run.md`, `ac1-pytest-plain.txt`: AC1 (Postgres storage) review and run.
- `nibble-ac2.md`, `cobble-ac2.md`, `crumble-ac2-*.txt`: AC2 (accounts) review. Open at the time: refresh race at `accounts.py:276-289`, console mailer as silent prod default. Check against current code before treating as live.
- `cobble-*.md`, `crumble-*.md`: builder and verifier notes.
- `crosstalk.md`: organ-to-organ one-liners for the same period.
- `hermes-investigation.md`: Nous Research Hermes Agent survey (MIT; ideas borrowable, code needs NOTICE isolation).
- `eyes-report.md`, `pull_notes.py`: eyes pass report and a transcript-pull helper.
- `scripts/`: `crumble-smoke.sh` (sCoRE auth e2e smoke), `cutover.sh` (S333 dev domain cutover, has undo), `flasher.sh` (S334 Pocket flasher deploy), `csp_check.py`, `fit_check.py`.

Dropped on purpose: build logs, screenshots, venvs, backup copies, probe scratch.
