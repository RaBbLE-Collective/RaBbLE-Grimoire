# CoBbLE AC2 notes
Files: server/accounts.py (store+crypto+env doc), accounts_routes.py (8 routes), mailer.py, migrations/0004_accounts.sql,
 auth.py (make_token: iat + acct claim; decode_token checks revocation for acct tokens only), db.py (EXPORT_TABLES + accounts; restore-merge accounts, INSERT OR IGNORE),
 rate_limit.py (apply_limit, peek), main.py (router), requirements.txt (argon2-cffi>=23.1), env.defaults.
Tests: tests/test_accounts_signin.py (33), test_accounts_store.py (2), test_db_users.py migration list. Full: 493 passed/39 skipped; py3.12 (/tmp/venv312, argon2 installed there) db+accounts tests pass.
Env: ACCOUNT_CAP, REQUIRE_VERIFIED_EMAIL, AUTH_LINK_BASE, VERIFY_TTL_MIN, RESET_TTL_MIN, REFRESH_TTL_DAYS, AUTH_IP_HEADER, MAIL_PROVIDER/MAIL_*.
Deviations/decisions: accounts get users row tier "free", llm_backend hosted_groq (legacy default openrouter hits free cap). Login body field is `identifier`.
 Revoking access JWTs: accounts.sessions_valid_after vs JWT iat (DB hit only for acct JWTs). Signup 409 distinguishes username vs email (email enumeration via signup; trade-off).
 Waitlist is just the reply, nothing stored. Cap check/insert not atomic (small overshoot race). Two tabs refreshing the same cookie at once trips reuse detection (no grace window).
 Cookie Secure always; CORS allow_credentials is false for "*" so the cookie path assumes the same-origin Worker proxy.
 Per-IP limits use socket peer unless AUTH_IP_HEADER set; behind Render/CF all users share one IP otherwise -> set it.
 Mail is sent in a BackgroundTask (uniform reply timing). ConsoleMailer logs live tokens: not for public deploy.
 refresh_tokens/auth_tokens not in export or restore-merge (sessions lost on restore = re-login); accounts are.
Not run: Postgres (TEST_DATABASE_URL unset). Migration is portable by construction only.
