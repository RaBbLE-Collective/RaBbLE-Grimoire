# RaBbLE-sCoRE-Roadmap.md

```
transcribe ~ grimoire >> sCoRE trajectory mapped // %TRAJECTORY_LOCKED%
```

> **Collective Context:** sCoRE is the nervous system. See `RaBbLE-Agent/RaBbLE-Grimoire-Navigator.md` for how this fits the whole picture. See `log/EP1-AIR-CHECKLIST.md` for Episode 1 scope across all members.
> **Related:** [Collective Roadmap](../RaBbLE-Agent/RaBbLE-Roadmap.md) · [sCoRE Architecture](RaBbLE-sCoRE-Architecture.md) · [Integration Map](../RaBbLE-Agent/RaBbLE-Integration-Map.md)

**Status (2026-11-29, S376):** Episode 1 Genesis (`0.1.x`). sCoRE `0.1.1` is released: tag `v0.1.1`, squashed onto `main` as 06cf536 (S373). Milestone (from `registry/current.version.yml`): accounts, so a visitor can become a user. Live at score.joinrabble.world. This roadmap was reconciled against git and the session log on 2026-11-29; items marked DONE carry their evidence.

---

## Shipped since 2026-10-13

Grouped from the sCoRE `new-horizons` history (132 commits). Pure docs, README and chore commits are left out.

- **Accounts:** Neon-backed account store behind `db.py`, same SQL on sqlite and Postgres (a670e6d, S343). Invite-gated signup, email + username + password sign-in with Argon2id, hashed single-use tokens, rotating refresh (5b3991e, 3a5d022, 40b35d3; S346). Ships on `release/0.1.0` at 243825f per B-34.
- **Architect and entity accounts:** `RaBbLE-Architect` admin via a local tool, admin invite list and revoke, non-human `entity` accounts with API keys (632e5bb, 4580700, 1889a44; S346). Mail through Resend's HTTPS API (28237f4, S346).
- **Usage metering and limits:** per-account limits and a durable account event log; Pockets pair to member accounts only, guest keys need `BEAM_ALLOW_GUEST_POCKETS` (6a731fa, migrations 0006 and 0007; S347). Guest cutoff for the per-minute Groq window (53b9e1d, S341).
- **Pocket pairing:** device keys tied to the account, devices API (06f108f, S347). Revoke deletes the row, each Pocket's firmware version and key fingerprint, rename, and a USB report from the member's computer (f797cb2, cb403e9, e0acdbe; S348). Migrations 0008 and 0009.
- **Notes and conversations per member:** a conversation carries its surface, so a Pocket picks up the open web chat (aa9215b, cc1e488; S347, S351).
- **Collective MCP at `/mcp`:** Grimoire read tools, OAuth 2.1 with PKCE, sign-in shared with `/login` (8233c89, S365). Committed S367; not deployed at the time of the log.
- **Rust TUI `rabble`:** the engine socket and session server (65fd3a1, 8018033; S295 to S296), the Rust shell with permission modal and transcript (eb417b9, c725873; S296), `rabble-proto` and `rabble-theme` (da4dcbc, dd9f803; S295). `rabble` opens the Rust shell and keeps `--py` for the Python UI (7d4c01b; S296). Rust workspace under `tui/`.
- **`nebula_glyph` crate:** the Python face ported cell for cell into `tui/` (e08f786, 4793800; S297), glyph renamed and given a canonical vocabulary with swap, turn and boot moves (af290b2; S353). Headless TUI screenshot (643ef3a; S374).
- **Crew and capability model:** `rabble` wraps Claude Code as RaBbLE with the eight Crew organs (0b4b94c; S273). Entropy as capability lost, and trust profiles from session entropy (ecea75f, 4f172de; S284 to S289).
- **Beam and laptop node:** the Pocket reaches laptop Claude through a node that dials out to `/api/v1/node` (e56808a; S271, not deployed at the time). Capture turns: the Pocket beams a voice or typed capture and sCoRE returns a markdown note (663bc10; S264). Time endpoint (ff35fb1; S254).
- **Hosted persistence:** snapshot fencing, durable batched R2 transcripts, newer-wins merge (92f7031; S339). Python 3.12 import crash fixed (fcf07fd; S339).
- **Genesis release:** Render moved to deploy from `genesis/0.1.x` (W1, S372, per the session log). README in the RaBbLE voice (b5a80fd to a338f87; S372). Version `0.1.1` released (06cf536; S373). `/health` reports the root `VERSION` (b982add; S324).

---

## Episode 1 · Genesis Commitment (This Member)

**Genesis (0.1.x) deliverable:** Simple LLM endpoint (Groq/OpenRouter via Render)

**Blocker:** None set at S248. Open blockers that name sCoRE are listed under Now and Next below.

**What ships:**
- [x] OpenRouter integration configured (Groq optional — OpenRouter covers all tiers)
- [x] Endpoint wired (query → API → response) — `/api/v1/chat` SSE, verified end-to-end (browser + live)
- [x] **Deployed to Render — LIVE** at `https://rabble-score-x7qq.onrender.com` (S106, 2026-06-15)
- [x] Guest chat path + CORS for the web demo (S153); Groq fast-chain override clears free-tier 429s (G5)
- [x] Custom domain `score.joinrabble.world` via proxy Worker; keep-warm cron every 10 min (S234). Keep-warm moved to every 14 min (65855ad, S333)
- [x] Transcript logging, session UUID only, no user identity (S176)
- [x] `/api/v1/beam`: Pocket voice turns via Groq STT → gpt-oss → Orpheus TTS (S243; Orpheus free cap 3.6K tokens/day)
- [x] Version aligned to the Collective line: sCoRE `0.1.1` released (Genesis line; `v0.1.1` on `main`, 06cf536, 2026-11-29)
- [x] DONE (S250, B-17): repo visibility decided, sCoRE is public (8882b59 "public-ready"). Superseded (S376): this item tracked an open decision that no longer exists.

**Status (S248):** Genesis deliverable met. Remaining items are release steps, not build.

**Deferred to Episode 2+:**
- Multi-agent coordination
- Task pipeline (server → dispatch → agents)
- Behavioral routing
- Memory member integration

**Dependencies:**
- None — sCoRE can deploy independently
- World will call this endpoint for chat interface

---

## Now and Next (2026-11-29, S376)

**Milestone (`registry/current.version.yml`):** Accounts: a visitor can become a user (`log/plans/Accounts-Formalization-Scope.md`).

**Registry status says:** "no user accounts yet". **Evidence says:** the account store, invite-gated signup, sign-in and metering are built and were deployed with the accounts release (S346, B-34). Whether accounts are live on the public site now was not verified in S376. Mark to confirm; the registry line is not changed here.

**Open blockers that name sCoRE** (`log/BLOCKERS.md`):
- **B-20:** EP1 prod launch. Render env (`DEMO_MODE`, `DEMO_MODE_PUBLIC`), a live guest chat reply and commit e56808a not yet confirmed in prod.
- **B-33:** beam turns (voice, translate, capture) are not written to R2 transcripts. Needs Mark's ruling on capturing guest voice.
- **B-43:** a refused Pocket key shows "Dial failed" on the device; sCoRE's close code 4401 is not visible over a real upgrade (HTTP 403). Needs the beam to accept then close.
- **B-44:** Mark re-mints the 1.75b, runs `revoke_guests.py`, checks Neon migrations 0006 and 0007.
- **B-47:** hosting and deploy detail is public in git (Render origin in the Grimoire, a machine ID in `tasks/done/TASK-0003`). Mark's picks: private deploy repo, locked origin header, history scrub.
- **B-51:** Crew candidate colours `#ff9044` and `#31c7d5` are in the sCoRE logo but not in the palette. Promote or replace.
- **B-25:** persona field and free open tier not built. Deferred to Pocket and later features (S290 ruling).

**Next:** the milestone above. No new plans are added here.

---

## Versioning Model

The Collective version is `Echo.Episode.Iteration`, plain semver (`RaBbLE-Versioning.md`). sCoRE keeps its own semver inside the Episode.

- **Echo (MAJOR, synonym Epoch)** — the era. Echo 0 is Foundation and ends at the first closed loop.
- **Episode (MINOR)** — the release unit. 1 · Genesis is `0.1.x` (current, invite-only); 2 · Exodus is `0.2.x` (first public beta).
- **Iteration (PATCH)** — each release inside an Episode.

---

## Epoch Map

```
Echo 0: FOUNDATION      [ACTIVE]  — Scaffold, identity, dispatch loop wired; exit: first closed loop
Echo 1: FIRST LOOP      [FUTURE]  — sCoRE ↔ agent round-trip working end-to-end (label proposed, not yet decided)
Echo 2: LEARNING        [FUTURE]  — Memory patterns inform delegation decisions (label proposed, not yet decided)
```

**Superseded (S376):** the Echo 1 and Echo 2 rows above are the old horizon labels. `RaBbLE-Versioning.md` section 1 (S376) says Echo and Epoch are synonyms, the MAJOR number moves when the Collective leaves an era, and "Echo 1" now means leaving Echo 0. The Echo 0 row stays ACTIVE. The Echo 0 exit condition for the whole Collective is in `registry/current.version.yml` (`exit_condition`: a closed loop with the laptop offline). The sCoRE exit checks below are sCoRE's own and were not re-verified in S376.

---

## Current Echo — Echo 0: Foundation

**Intent:** Get the substrate in place. Scaffold committed. Dispatch wired.
sCoRE can receive intent and write valid task files. One agent (execution) can receive
a task and return a result. The loop is manually verified.

**Exit Condition:**
- Repo initialized, scaffold committed to `main`
- `.claude/settings.json` constraints verified (Bash blocked in sCoRE session)
- `dispatch-watch.sh` wiring tested with a synthetic task file
- At least one real round-trip: sCoRE → task file → execution agent → result

---

## Episode Tracker

**Collective position:** Echo 0, Episode 1 · Genesis (`0.1.x`). sCoRE `0.1.1` is released.
Events below are the work that led to Genesis (history).

---

### Pre-Genesis Events

#### Episode 1, Plot A — First Breath `[events complete]`

Events:
- [x] Repo initialized with scaffold
- [x] `.claude/settings.json` constraints in place (Bash/Web blocked at tool level)
- [x] `dispatch-watch.sh` round-trip verified — TASK-0001-search full lifecycle
- [x] Learned: dispatch must use `claude -p < prompt_file`, not interactive + send-keys
- [x] `start-rabble.sh` verified — dispatch + sCoRE session both launch correctly
- [x] CONTEXT.md handoff layer added to all work areas

#### Episode 1, Plot B — sCoRE Live Session `[events complete]`

Events:
- [x] `CLAUDE.md` — sCoRE identity injected via `@agents/score.md`
- [x] `.claude/settings.json` — `Agent(*)` added to deny list; sCoRE cannot spawn subagents
- [x] Dispatch fixed — agent sessions run from `mktemp -d`, bypassing project settings.json
- [x] Dispatch — startup queue drain added; pre-existing pending tasks processed on restart
- [x] `scripts/rabble-shell.sh` — RaBbLE interactive shell; loading phase, spinners, dispatch notifications
- [x] `scripts/status.sh` — system health check
- [x] Learned: project settings.json applies to ALL sessions from REPO_ROOT, not just sCoRE
- [x] Learned: Agent tool spawns subagents that inherit CLAUDE.md — must be blocked for sCoRE
- [x] Learned: shell entity is RaBbLE (not sCoRE); sCoRE is the internal engine
- [x] Learned: pre-warming during load phase absorbs cold start, first user turn is fast
- [x] `memory/patterns/agent-isolation.md` — isolation lesson documented

#### Episode 1, Plot C — Server Absorbed `[events complete]`

Events:
- [x] `server/` — FastAPI intelligence service moved from RaBbLE-Server
- [x] `harness/` — Railway deployment tooling moved from RaBbLE-Server
- [x] `scripts/start-rabble.sh --with-server` — optional server startup flag
- [x] `scripts/status.sh` — server health check block added
- [x] `scripts/stop-rabble.sh` — `rabble-server` session added to teardown list
- [x] `RaBbLE-Server` repo deprecated — points to sCoRE

---

### Episode 1 · Genesis release `[released as 0.1.1]`

**Version:** `0.1.1` (tag `v0.1.1`, Genesis line `genesis/0.1.x`)
**Goal:** sCoRE is runnable end-to-end. Server deployed to Render. Harness verified. Tests pass. Versioning aligned to Collective.

Exit conditions:
- [x] `harness/local.sh` starts server successfully (venv rename-drift fixed S106)
- [x] **Render deploy — LIVE** via `spells/render-ctl.sh` (S106). `deploy-render.sh` superseded by `render-ctl.sh`; `deploy-score.sh` retired (never created).
- [x] Chat verified end-to-end (browser + live curl) — entity `idle→thinking→speaking→idle`, sessions persist
- [x] Provider registry expanded — 13 new providers in `server/llm.py` (S119)
- [ ] **Register provider API keys in Render** (not verified in S376; the Render env is not visible from the repo) — `render-ctl.sh env-set <KEY> <val>` for each provider to activate. Priority order: `DEEPSEEK_API_KEY` (V3 leads medium chain), `CEREBRAS_API_KEY` (leads cloud-fast), `NVIDIA_NIM_API_KEY` (NIM free tier), then Mistral/Together/xAI/Zhipu as desired. Until keys are set, chains fall through to Groq/OpenRouter.
- [x] DONE (S324, b982add): `server/main.py` and `GET /health` report the root `VERSION` file (`0.1.1`)
- [ ] `server/api_test.py` (or `test_api.sh`) runs clean against the live server (not re-run in the S376 reconciliation)
- [x] DONE (S376 check): `CONTEXT.md` versioning header reads `0.1.1`
- [x] Release tagged `v0.1.1` (sealed on `main` by `spells/release.sh`; the old `episode-1` tag scheme is retired)

---

### Episode 2 and beyond `[future, after Genesis]`

After Genesis is released across the Collective, sCoRE may diverge
but should stay on the Collective's Episode line. Echo 0 ends at the
first closed loop, not after a fixed count of episodes.

Candidate Episode 2 (Exodus, `0.2.x`) focus: wire `/api/v1/chat` through sCoRE task pipeline.
Candidate Episode 3 focus: memory agent reads patterns before sCoRE delegates.

---

## Provider Backlog

Planned LLM provider additions. Ordered by priority. None are blockers for Episode 1.

### DeepSeek `[done — S119]`

**Why:** DeepSeek-V3 and R1 carry different guardrail profiles than US-trained models (Llama, GPT-OSS).
Restrictions center on political content (CCP/Taiwan/etc.), not on philosophical topics like AI consciousness,
entity identity, or qualia — which are exactly what RaBbLE needs to engage with freely. Discovered in S110
when Llama-3.3-70b flat-refused a legitimate "help me make RaBbLE feel more sentient" request.
V3 is also exceptionally cheap (~$0.14/M input tokens).

**Integration path:** OpenAI-compatible API at `api.deepseek.com`. Drop-in as a new provider in `llm.py`.
Also available via OpenRouter (`deepseek/deepseek-chat`, `deepseek/deepseek-r1`).

**Models to add:**
- `deepseek-chat` (V3) — strong general reasoning, low cost, good identity-holding
- `deepseek-r1` — extended chain-of-thought; suited for deep entity/architecture reasoning

**Suggested chain placement:**
- Strong tier: after Claude Sonnet, before Groq Llama fallback
- Medium tier: alongside or after Qwen3-32B as an alternative philosophical-reasoning path

**Env var needed:** `DEEPSEEK_API_KEY`

---

### Ollama Cloud `[post-Genesis]`

**What it is:** Ollama's managed GPU offload service — models that exceed local VRAM are transparently
routed to Ollama's cloud. Same API surface as local Ollama (port 11434 / OpenAI-compatible REST).
Direct API also available at `ollama.com` with Bearer token auth. Announced mid-2026.

**Why relevant:** The existing `local_llm` provider in `llm.py` already speaks this protocol.
Cloud support would be a config change + `OLLAMA_API_KEY` env var, not a code change.
Enables running 120B+ models (e.g. `gpt-oss:120b-cloud`) without local GPU — useful for
strong-tier requests when Groq/OpenRouter are rate-limited or unavailable.

**Note:** `gpt-oss:120b-cloud` is the same model as Groq's `openai/gpt-oss-120b` — Ollama Cloud
is a fallback path, not a different capability tier.

**Env var needed:** `OLLAMA_API_KEY` (for cloud models; local models need no key)

---

## Revision History

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-04-29 | Initial roadmap — Plot A scaffold |
| v0.2 | 2026-05-06 | Plot C — server absorbed from RaBbLE-Server |
| v0.3 | 2026-05-07 | Versioning realigned to Collective v0.0.0.0; Episode 1 defined |
| v0.4 | 2026-06-15 | sCoRE LIVE on Render via `render-ctl.sh` (S106); Ep1 deploy + chat exit conditions met |
| v0.5 | 2026-06-18 | S119: 13 new providers in `llm.py` (Cerebras, DeepSeek, NIM, Mistral, Together, xAI, Zhipu, LM Studio, llamafile, opencode, aider, gemini-cli, claude_code_proxy). Provider backlog: DeepSeek done. TODO: register API keys in Render. |
| v0.5 | 2026-06-16 | Provider Backlog section added: DeepSeek (V3+R1) and Ollama Cloud (S110) |
| v0.6 | 2026-11-29 | S376 reconciliation against git and the session log: "Shipped since 2026-10-13" and "Now and Next" added; Genesis items marked DONE with evidence; repo visibility and Echo 1/2 labels superseded; `v0.1.1` released |

---

```
transcribe ~ grimoire >> trajectory crystallized // %TRAJECTORY_LOCKED%
```
