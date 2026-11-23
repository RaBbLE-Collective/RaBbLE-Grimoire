# NiBbLE review: AC2 sign-in (RaBbLE-sCoRE, uncommitted)

Verdict: no auth bypass / no direct takeover found. 2 CONFIRMED Medium, 3 Medium (by reading), several Low.
Probes: /tmp/nibble-ac2-probe/test_probe.py, test_merge.py (SQLite tmp DATA_DIR, no DATABASE_URL). Postgres not run.

## M1 CONFIRMED: refresh race defeats reuse detection (accounts.py:276-289)
rotate_refresh: winner does UPDATE used=1, then (after the expiry check) issue_refresh INSERTs the child.
A loser presenting the same token in that window revokes the family (UPDATE ... WHERE family_id) BEFORE
the child row exists, so the child is inserted with revoked=0 and lives on.
Scenario: attacker holds stolen T1 and races the victim's tab (sync routes run in the threadpool, so real
concurrency). Attacker wins: victim gets 401 + cleared cookie, attacker's T2 still rotates forever.
Probe: interleave loser between winner's UPDATE and INSERT -> rotate_refresh(T2) succeeds. PASS (hole).
Fix direction (CoBbLE): insert child first then mark parent, or make issue_refresh check family revoked
after insert / revoke by user_id+family including rows created after; or a `revoked_families` row checked on rotate.

## M2 CONFIRMED (by probe): reuse detection leaves access JWTs alive (accounts.py:282-286)
On detected reuse only the refresh family is revoked; sessions_valid_after is not bumped. The thief's 8 h
access JWT (acct claim) keeps decoding. Probe test_reuse_leaves_access_jwt PASS. Same for /logout
(accounts_routes.py:219): access JWT valid up to 8 h after sign-out. Suggest revoke_all(user_id) on reuse.

## M3 CONFIRMED: restore-merge orphans a local account's users row (db.py:375-385)
users merged before accounts; accounts INSERT OR IGNORE drops a local row whose email_lower/username_lower
collides with a different user_id in the snapshot (split-brain signup before a late restore). The users row
(handle, tier free) stays: counts toward ACCOUNT_CAP (count_accounts counts users), blocks the handle via
list_handles, cannot log in, invisible to the owner as an account. Probe test_merge PASS (users has
localuser, accounts does not). INSERT OR IGNORE also changed users/invites: it now silently skips NOT NULL
violations that used to raise. Fix: merge accounts first and skip/flag the matching users row, or log drops.

## M4: acct-JWT revocation check blocks the event loop (auth.py:84-88, accounts.py:305-314)
require_user is async; decode_token now runs a sync db.query (threading _lock + Neon round trip) on the
event-loop thread for every acct Bearer request and in beam.py:140. Any threadpool request holding db._lock
(or AC1-pass2's open issue: paused PG holds _lock indefinitely, no client timeout) freezes the whole loop:
all websockets, health checks. Fix: run_in_threadpool / anyio.to_thread, or cache sessions_valid_after briefly.

## M5: ConsoleMailer is the silent prod default (mailer.py:47-54, 31-34)
No MAIL_* env = console mailer, which logger.info's AND print()s the live verify/reset link. Deploy AC2 to
Render before Resend: anyone with log access (Mark, log drains, support screenshots) can POST
/forgot-password for any email and read a working reset link from the log = takeover. Users meanwhile get
no mail. Guard: refuse console mailer when not loopback / when RENDER or DATABASE_URL is set, or disable
the routes until MAIL_PROVIDER exists.

## M6 (design, noted by builder): signup 409 makes forgot-password enumeration-safety moot
accounts_routes.py:127 says "An account with that email already exists". Any email can be tested in one
request (only cap-full hides it). Also the 409 path skips the Argon2 hash (accounts.py:187-197) so it is
fast vs 201. Uniform reply option: 201-shaped "check your email" + an "you already have an account" mail.

## L findings
- L1 Login lockout DoS (accounts_routes.py:142): per-identifier limit is global, not per IP: anyone can keep
  a known username at 429 with 10 bad tries / 15 min. Usernames are public handles. Also username and email
  are separate keys, so the guess budget per account is 20/15 min not 10.
- L2 Unverified accounts never expire and count toward the cap (accounts.py:162). With IP header unset behind
  the Worker, signups are 5/hour GLOBAL (accounts_routes.py:115); with it set, a rotating-IP attacker fills
  100 slots with junk unverified accounts = signups closed for everyone. Count verified only, or expire.
- L3 AUTH_IP_HEADER takes the LAST x-forwarded-for entry (accounts_routes.py:58-64). Behind CF Worker ->
  Render the last hop is the Worker egress, so all users still share one key. Needs the right header
  (cf-connecting-ip forwarded by the Worker, or a Worker-set header) - unverified, open question.
- L4 issue_token voids earlier tokens (accounts.py:238): an attacker can hit /forgot-password (3/h per
  account) to keep invalidating a victim's pending reset link. Nuisance only.
- L5 Pre-hijack squat: attacker signs up with victim's email; victim clicks the verify mail and verifies
  an account whose password the attacker set. Recovery exists (forgot-password + revoke_all), but
  the verify mail does not say who chose the username. Mitigate: verify mail text names the username.
- L6 rate_limit._windows keys are never removed (rate_limit.py:23-29, new peek also creates keys):
  random identifiers grow memory unbounded (bounded per IP only by 20/5 min).
- L7 Cap race overshoot (accounts_routes.py:122 vs insert after Argon2 hash): known, small.
- L8 Two tabs refreshing at once log the user out (known; no grace window). Combined with M1 the
  "wrong" tab may keep the live chain.

## Checked, clean
- Migration 0004: plain types, INTEGER flags, partial-free unique indexes on *_lower columns: portable.
  Placeholders: `?` throughout, '' literal handled by db._translate (doubled-quote branch). Timestamps:
  accounts._ts == db.now_ts format, so string compares and _epoch() agree.
- Token storage: sha256 only for auth_tokens/refresh_tokens; raw tokens only in mail body; POST bodies
  (not URLs) on the API; rate-limit keys hash identifiers.
- consume_token single-use via UPDATE ... consumed=0 rowcount; reset peeks, validates, then consumes.
- Login timing: unknown user pays a dummy Argon2 verify; 403 unverified only after a correct password.
- Legacy paths: /auth/token needs api_key (accounts get an unseen random one); non-acct JWTs untouched;
  guests still tier "guest"; accounts are tier "free" so guests.require_turn does not cap them.
- Cookie: HttpOnly, Secure, SameSite=Lax, Path=/api/v1/auth, cleared with matching attrs.

## Open questions (for lead / Mark)
- Accounts are tier "free" on hosted_groq: no guest pool/Groq cutoff applies, only USER_LIMITS free
  (500/day each x 100). Intended spend posture?
- main.py:100 comment "never cookies" now false; allow_credentials is true for explicit origins: confirm
  the Worker origin list and that no untrusted *.joinrabble.world origin is allowed.
- Spec A3 "invite codes raise someone past the cap": not implemented.
- Postgres run of 0004 + accounts tests not done here (no TEST_DATABASE_URL).
