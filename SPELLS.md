# RaBbLE Grimoire Spells

```
transcribe ~ grimoire >> the incantations that manifest realms // %SPELLS_CURRENT%
```

Spells are bash scripts in `spells/` that manage the RaBbLE Collective. Grimoire is the source; spells are the distribution mechanism. Run `bash spells/help.sh` for a quick reference.

**All spells run from Grimoire root:** `cd RaBbLE-Grimoire && bash spells/<name>.sh`
**Every spell supports `--help`** for usage, flags, and examples.

---

## Quick Reference

**Coordination & setup**

| Spell | Purpose | When to use |
|---|---|---|
| `help.sh` | List all spells with descriptions | Orienting — what's available |
| `status.sh` | Health dashboard: branch, git state, **episode alignment**, symlinks | Start of session — check member states & in-step status |
| `setup.sh` | Bootstrap: clone repos, wire symlinks | Fresh machine or new member added |
| `sync-symlinks.sh` | Create CLAUDE.md/CODEX.md/GEMINI.md → AGENT.md | After adding a repo or fixing broken links |
| `init-project.sh` | Scaffold a new Collective member + manifest | Creating a new repo |
| `install-hooks.sh` | Install the git hooks (pre-commit, post-commit breadcrumb, prepare-commit-msg `Session: SNNN` stamp) in all repos | Once per machine / after cloning a new member |

**Development**

| Spell | Purpose | When to use |
|---|---|---|
| `dev-serve.sh` | Launch local dev (Aether+NeBuLA+World on :8080) | Development — always use this, not manual servers |
| `chat-local.sh` | Local World UI + `chat-bridge.py` proxy to LIVE Render sCoRE, with on-disk transcripts | Chatting/testing against prod sCoRE without redeploying |
| `visual-screenshot.sh` | Capture browser screenshot for agent visual review | Verifying UI changes — agent sees the PNG |
| `asset-ingest.sh` | Ingest art into the SiGiL store + tracked sidecar index (human/captured/ai), `inbox`, `pending`, `verify`, `reindex` | Adding or auditing visual assets |
| `ingest-capabilities.sh` | Rewrite sCoRE's capability registry + `capabilities.lock` from curated benchmark rows (frontier-relative scale, `--check` previews) | Adding or rescaling model capabilities |
| `install-theme.sh` | Install RaBbLE theme on OS | RaBbLE-OS theming setup |

> sCoRE runs locally via its own `RaBbLE-sCoRE/spells/local-start.sh` (:8000) — a member
> spell, not a Grimoire spell. See the Development section below.

**Build, CDN & member deployment**

| Spell | Purpose | When to use |
|---|---|---|
| `cast-aether.sh` | Build + stage Aether CSS to World | After Aether CSS changes, before testing in World |
| `cast-cdn.sh` | Build all + deploy to joinrabble.world via wrangler | Production deploy |
| `publish-cdn.sh` | Build + publish Aether & NeBuLA to CDN subdomains (CF Pages, free tier) | Publishing versioned CDN bundles |
| `member-ctl.sh` | Unified member deploy control (setup/publish/status/monitor) | One entry point for Aether/NeBuLA/World/sCoRE deploys |
| `release.sh` | `rc`, `seal`, `check` on the Episode branch; dry run until `--go` (replaces `publish-rc.sh`, now a pointer) | Cutting a release candidate or sealing a release for a member |
| `deploy-member.sh` | Full member RC → CDN pipeline | Lower-level pipeline used by `member-ctl.sh` |
| `create-member-workflow.sh` | Generate + commit `.github/workflows/deploy.yml` | Wiring CI deploy for a member repo |
| `cloudflare-ctl.sh` | Unified Cloudflare control (R2, Workers, CDN, secrets) | Any Cloudflare infra operation |
| `setup-cloudflare-r2.sh` | One-time R2 + CDN setup (autonomous, no dashboard) | Initial Episode-1 CDN infrastructure |
| `render-ctl.sh` | Unified **sCoRE** Render control (env/deploy/status/logs via REST API) | sCoRE cloud deploy + key management |
| `railway-ctl.sh` | **Dormant** — single Railway spell (superseded by Render) | Only if Railway is re-adopted as backend |
| `groq-ctl.sh` | Groq control: verify key, list models, smoke-test/chat completion | Checking/using the Groq fast-chain provider |
| `openrouter-ctl.sh` | OpenRouter control: verify key/credits, list models, smoke-test/chat completion | Checking/using the OpenRouter fallback provider |
| `fcc-ctl.sh` | free-claude-code server control (start/stop/status/logs/keys/model routing) | Managing the local fcc systemd service + provider routing |

**Docs, analytics & episode**

| Spell | Purpose | When to use |
|---|---|---|
| `grimoire-doctor.sh` | **Self-healing drift scan**: broken nav links, unindexed docs, stale gists, stale door | Every commit (pre-commit hook); before/after restructures |
| `distill-gists.sh` | Regenerate gist/ summaries via Claude CLI (validates output) | After major doc changes; when `grimoire-doctor` flags a stale gist |
| `graph.sh` | **Collective code graph** (graphify 0.9.123, AST only, offline): `build`, `update`, `status`, `query`, `explain`, `path`; cache in `log/generated/graph/`, refreshed on commit | Finding code: `query '<question>'` before grep (docs: `graph-grimoire.sh`) |
| `graph-grimoire.sh` | Token-weighted doc graph; orphans/hubs/islands/heaviest; `--walk <doc>` low-token traversal | Auditing cross-links; planning a low-token reading path |
| `token-budget.sh` | Calculate token cost of onboarding paths | Auditing doc bloat, optimizing agent context |
| `session-tokens.sh` | Parse agent transcripts for token usage | Tracking token spend per session/project |
| `harvest-claude.sh` | Archive `~/.claude` transcripts, memory, prompt history to `~/claude-archive` (no delete); `--install-timer` = daily systemd timer; runs the digest | Keeping history past Claude Code's cleanup (`cleanupPeriodDays` also raised to 36500) |
| `digest-claude.py` | Per-session digest (`~/claude-archive/digest/sessions.jsonl`): tokens per model, prompts, files edited; seeds June pricing from `token-viz.json` | Run by harvest; cost history that outlives transcripts |
| `sync-insights.sh` | Mirror a project's Claude memory + its sessions into `<project>/insights/` | Each project holds its own context (Jobotron3000 committed; GCS, Incenergy pending) |
| `end-session.sh` | Record end-of-session feature breadcrumb (agent-agnostic) | Closing a session — tag its token spend |
| `distill-hypr-docs.sh` | Fetch + distill a Hyprland wiki page to a Grimoire note (LLM fast chain) | Capturing upstream Hyprland config knowledge |
| `seal-episode.sh` | Episode signing ceremony (DRAFT — needs Collective account) | Tagging an episode across the Collective |
| `sync-gists-to-world.sh` | Copy `gist/*.md` into `RaBbLE-World/gist/` for CF Worker serving | After any gist change, before deploying World (feeds `fetch_grimoire`) |
| `build-kb.sh` | Regenerate the flat 16-bundle Grimoire KB export (`generated/`, gitignored, this repo) | Before uploading/refreshing a Claude.ai project knowledge base |

**Multi-agent coordination & session logging**

| Spell | Purpose | When to use |
|---|---|---|
| `session-start.sh` | **Opening ritual** — pin session id, read lessons+blockers+who's-live, claim scope, start auto-heartbeat | **First thing every session** when another may be live |
| `agent-register.sh` | Claim file-scope globs so parallel agents don't stomp each other | Lower-level: claim/check/status/release/prune (status hides dead claims; `--all` shows them) (session-start wraps it) |
| `rotate-session-log.sh` | Move every month but the current one from `log/SESSION-LOG.md` to `log/archive/sessions/` (one file per month) | `--keep N`, `--dry-run`; nothing is deleted; `session-number.sh` reads the archive |
| `decision-log.sh` | Append structured decision/insight/stumble/scope entries (per-agent JSONL) | Recording why a choice was made, mid-session |
| `promote-insight.sh` | Crystallize logged insights/stumbles into durable Lessons | Read lessons at start (`ls`); promote at end (`auto`) |
| `blockers.sh` | Durable append-only blocker ledger → generates `log/BLOCKERS.md` | Any blocker — so it survives the SESSION-LOG `## LATEST` rewrite |

> Helper scripts (not run directly): `dev-cdn.js`, `playwright-capture.mjs` are invoked by
> `dev-serve.sh` / `visual-screenshot.sh`. `chat-bridge.py` is invoked by `chat-local.sh`.
> `build-kb.py` is invoked by `build-kb.sh`.

---

## Setup & Bootstrap

### `setup.sh` — Bootstrap the Collective

Clones or updates all registered member repos, creates symlinks, optionally syncs common docs.

```bash
bash spells/setup.sh                          # full: pull all + wire symlinks
bash spells/setup.sh --links-only             # symlinks only, no pulls
bash spells/setup.sh --pull-only              # pull/update only
bash spells/setup.sh --project RaBbLE-OS      # single project
```

**Reads:** `registry/manifests/*.manifest.yml`

### `sync-symlinks.sh` — Wire Agent Entry Points

Creates CLAUDE.md, CODEX.md, GEMINI.md as symlinks to AGENT.md in every member repo. Ensures those names are in `.gitignore`. AGENT.md is the canonical file — symlinks are gitignored derivatives.

```bash
bash spells/sync-symlinks.sh                  # create all symlinks
bash spells/sync-symlinks.sh --dry-run        # preview only
```

### `init-project.sh` — Scaffold New Member

Creates a new Collective member with standard structure: AGENT.md, CONTEXT.md, REFERENCES.md, manifest entry.

```bash
bash spells/init-project.sh --slug RaBbLE-[Name] --role [substrate|server|frontend|tooling]
```

### Grimoire propagation — there is none (retired S105)

The old "copy `RaBbLE-Agent/` docs into member `grimoire/` dirs" model is **retired**.
The Grimoire holds all knowledge; **members reference it directly** rather than carrying
a copy. A member's `AGENT.md` / `CONTEXT.md` point at Grimoire entries (e.g.
`~/RaBbLE-Collective/RaBbLE-Grimoire/RaBbLE-Agent/RaBbLE-Palette.md`) to establish working
state, and member documentation lives **in** the Grimoire under `RaBbLE-<Member>/`.
`sync-grimoire.sh` is now a stub that says exactly this. One source of truth — referenced,
never duplicated. See `RaBbLE-Agent/RaBbLE-DocTemplates.md`.

---

## Development

### `dev-serve.sh` — Local Dev Environment

Launches Aether watcher + NeBuLA watcher + World dev server. **Always use this** — never run `dev-cdn.js` or `esbuild --watch` manually.

```bash
bash spells/dev-serve.sh              # full: Aether + NeBuLA watchers + World on :8080
bash spells/dev-serve.sh --world      # World server only (no watchers)
bash spells/dev-serve.sh --aether     # Aether watcher only
bash spells/dev-serve.sh --nebula     # NeBuLA watcher only
DEV_PORT=9000 bash spells/dev-serve.sh  # override port
```

**Port:** `8080` (default) — intentionally leaves `8000` free for sCoRE API. Override with `DEV_PORT`.

**Prereqs:** Node.js, npm, repos cloned.

### `RaBbLE-sCoRE/spells/local-start.sh` — Start sCoRE API Locally

Installs Python deps and starts the sCoRE FastAPI server with hot-reload. Run this before opening RaBbLE-Chat so the entity has a backend to talk to.

```bash
# Cast from sCoRE root
cd ~/RaBbLE-Collective/RaBbLE-sCoRE && bash spells/local-start.sh
```

**Port:** `8000` (or `$PORT` from `server/.env`). Runs on `:8000` — World dev server uses `:8080`, so they coexist.

**Prereqs:** Python 3.11+, `server/.env` exists (see `server/env.defaults` and `server/secrets.example`). Minimum `.env` for local play:

```bash
DEMO_MODE=true          # bypass JWT — all requests come through as guest
CC_LOCAL_URL=http://localhost:3001   # adjust to wherever CC's local API is listening
```

**LLM provider chain (fast tier):**
1. Claude Code local API (`CC_LOCAL_URL`) — Haiku, uses CC's existing auth
2. Local inference (`LOCAL_LLM_URL`) — Ollama / llama.cpp / vllm, OpenAI-compatible
3. Groq (`GROQ_API_KEY`) — cloud fallback
4. OpenRouter (`OPENROUTER_API_KEY`) — cloud fallback

sCoRE falls through the chain automatically — if CC isn't running, it tries the next candidate.

**Full local stack:**
```bash
# Terminal 1 — CC local API (your existing workflow)
# Terminal 2 — sCoRE
cd ~/RaBbLE-Collective/RaBbLE-sCoRE && bash spells/local-start.sh
# Terminal 3 — World
cd ~/RaBbLE-Collective/RaBbLE-World && bash ../RaBbLE-Grimoire/spells/dev-serve.sh
# Browser
open http://localhost:8080/world/RaBbLE-Chat.html
```

**Quick smoke test:**
```bash
curl http://localhost:8000/health
curl -s -X POST http://localhost:8000/api/v1/chat \
  -H 'Content-Type: application/json' \
  -d '{"messages":[{"role":"user","content":"who are you?"}],"model_tier":"fast"}'
```

### `chat-local.sh` — Local Chat Against LIVE Render sCoRE

Runs a static server (:8080, World UI + Aether/NeBuLA bundles) plus `chat-bridge.py`
(:8000) — a local proxy that forwards `/api/*` to the live Render sCoRE backend, injects
the `@demo` account's auth (mints a fresh JWT from a stored API key, no token juggling
or 8h-expiry pain), adds permissive CORS, and tees every chat turn to a transcript on
disk. `RaBbLE-config.js` auto-targets `localhost:8000`, so the app talks to the bridge
with no config change.

```bash
bash spells/chat-local.sh                       # serve + bridge, Ctrl-C to stop
CHAT_LOG_DIR=~/logs bash spells/chat-local.sh   # custom transcript dir
```

**Env (via `chat-bridge.py`):** `RENDER_URL` (default the live Render URL), `BRIDGE_PORT`
(default 8000), `DEMO_ACCOUNT` (path to `demo_account.json` holding `api_key`),
`CHAT_LOG_DIR` (default `~/RaBbLE-Collective/RaBbLE-sCoRE/chats`).

### `visual-screenshot.sh` — Agent Visual Capture

Opens a URL in Firefox on a scratch Hyprland workspace, captures via `grim`, closes, returns. Prints `SCREENSHOT: /path` for agent file reading.

```bash
bash spells/visual-screenshot.sh                                      # default dev server
bash spells/visual-screenshot.sh --url http://localhost:8000/Boot.html
bash spells/visual-screenshot.sh --delay 5                            # heavy pages
```

**Requires:** Hyprland session, Firefox, `grim`.

---

## Build & Deploy

### `cast-aether.sh` — Publish Aether CSS

Builds Aether CSS bundle and stages it into World for Cloudflare deploy.

```bash
bash spells/cast-aether.sh
```

### `cast-cdn.sh` — Full CDN Deploy

Builds Aether + NeBuLA, stages into World, deploys to `joinrabble.world` via Wrangler.

```bash
bash spells/cast-cdn.sh
```

### sCoRE cloud deploy — `render-ctl.sh` (current)

sCoRE's Episode-1 cloud target is **Render** (free tier). `render-ctl.sh` is the unified
control spell — env vars, deploys, status, and logs all run via the Render REST API
(no dashboard). It supersedes the old `deploy-render.sh` (removed S106; that one stubbed
`env-set`/`logs` to "use the dashboard"). Mirrors `railway-ctl.sh` in shape.

```bash
bash spells/render-ctl.sh preflight     # validate render.yaml (catches free-tier disk conflict)
bash spells/render-ctl.sh setup         # save API key, verify auth, link service by name
bash spells/render-ctl.sh env-sync      # push provider keys from sCoRE/server/.env → Render
bash spells/render-ctl.sh deploy --wait # trigger + poll to live
bash spells/render-ctl.sh status        # status, branch, URL, /health probe
bash spells/render-ctl.sh logs 200      # recent logs
```

One-time manual bootstrap only: mint a Render API key
(`https://dashboard.render.com/account/api-keys`) and create the service once via Blueprint
(connects GitHub, reads `render.yaml`). Everything after is CLI. Credentials live in the
gitignored `.render/`. (Resolves AUDITS gap #11.)

The Railway path is **dormant**: its three former spells were consolidated into the
single `railway-ctl.sh` (marked dormant in its header), retained intact in case Railway
is ever re-adopted as the backend provider. `deploy-railway.sh` and `deploy-score.sh`
were removed (S105).

**Note:** For local dev use `RaBbLE-sCoRE/spells/local-start.sh` instead — see Development section above.

### `groq-ctl.sh` — Groq Provider Control

Mirrors `render-ctl.sh` / `openrouter-ctl.sh` in shape. Reads `$GROQ_API_KEY`, else falls
back to `RaBbLE-sCoRE/server/.env`. Never prints the key. Note: Groq blocks proton.me
signups, so the key in `.env` may be a personal account, not the Collective identity.

```bash
bash spells/groq-ctl.sh key                                  # verify key, show model count
bash spells/groq-ctl.sh models llama                          # list models (optional filter)
bash spells/groq-ctl.sh test                                  # smoke-test completion
bash spells/groq-ctl.sh chat llama-3.3-70b-versatile "hello"   # one completion
```

### `openrouter-ctl.sh` — OpenRouter Provider Control

Mirrors `render-ctl.sh` / `railway-ctl.sh` in shape. Reads `$OPENROUTER_API_KEY`, else
`RaBbLE-sCoRE/server/.env`. Never prints the key.

```bash
bash spells/openrouter-ctl.sh key                              # verify key, show tier/credits/usage
bash spells/openrouter-ctl.sh models gemma                     # list models (free vs paid)
bash spells/openrouter-ctl.sh test                              # smoke-test completion (free model)
bash spells/openrouter-ctl.sh chat openai/gpt-4o-mini "hello"   # one completion
```

### `fcc-ctl.sh` — free-claude-code Server Control

Manages the local `free-claude-code` systemd user service and its provider/model routing.

```bash
fcc-ctl start | stop | restart | status | logs   # service lifecycle
fcc-ctl admin                                     # open Admin UI in browser
fcc-ctl keys                                      # show which API keys are set
fcc-ctl key <KEYNAME> <VALUE>                     # set a key in ~/.config/RaBbLE/fcc.env
fcc-ctl model haiku|sonnet|opus <provider:model>  # set model routing
fcc-ctl sync                                      # re-apply routing from RaBbLE-OS fcc.env.example
```

### `install-theme.sh` — OS Theme Installation

Installs RaBbLE synthwave theme across OS components. RaBbLE-OS specific.

```bash
bash spells/install-theme.sh
```

---

## Docs & Maintenance

### `distill-gists.sh` — Regenerate Gist Summaries

Uses Claude CLI to distill canonical docs into `gist/` summaries (~200 words each). Gists are the primary low-token onboarding path.

```bash
bash spells/distill-gists.sh                  # regenerate all
bash spells/distill-gists.sh identity         # one gist (by slug)
```

**Available slugs:** identity, collective, roadmap, commitstyle, versioning, palette, overview, integration (the entity gist is hand-written)

**Requires:** `claude` CLI in PATH.

### `sync-gists-to-world.sh` — Publish Gists to World for CF Serving

World serves static assets at `joinrabble.world/*` via Cloudflare Workers. This copies
`gist/*.md` into `RaBbLE-World/gist/`, served at `https://joinrabble.world/gist/{filename}`.
sCoRE's `GRIMOIRE_URL` should point at `https://joinrabble.world` so `fetch_grimoire` can
read these at runtime.

```bash
bash spells/sync-gists-to-world.sh
```

Run after any `gist/*.md` change, then commit World and deploy via wrangler.

### `distill-hypr-docs.sh` — Distill Hyprland Wiki Pages

Fetches a Hyprland wiki page and distills it to a Grimoire markdown note via the LLM fast chain (Groq). Falls back to the raw GitHub wiki source when the live wiki is unreachable.

```bash
bash spells/distill-hypr-docs.sh <page> [output-file]
bash spells/distill-hypr-docs.sh window-rules                 # → stdout (+ appends to Grimoire note)
bash spells/distill-hypr-docs.sh window-rules /tmp/wr.md      # → file
```

**Page slugs:** window-rules, dispatchers, variables, binds, animations, workspace-rules, keybinds, monitors, env — or any path appended as-is to the wiki base.

**Requires:** `curl`, `jq`, `GROQ_API_KEY` (or `RaBbLE-sCoRE/server/.env` with one). Optional: `pandoc` (HTML→text; falls back to `lynx`, then raw curl).

### `build-kb.sh` — Regenerate the Flat Grimoire KB Export

Concatenates canonical Grimoire docs into ~16 self-contained Markdown bundles for upload to a Claude.ai project knowledge base — the workaround until the live `RaBbLE-Grimoire-MCP` (`RaBbLE-Collective/RaBbLE-Grimoire-MCP.md`) exists. Delegates the actual bundling to `build-kb.py` (bundle map lives there — edit `BUNDLES` to change scope).

```bash
bash spells/build-kb.sh
```

**Output:** `generated/grimoire-kb/` in this repo — gitignored, not canonical; regenerate anytime, never commit. Re-run after any meaningful Grimoire change before re-uploading to a Claude project.

**Requires:** `python3`.

---

## Analytics

### `token-budget.sh` — Onboarding Token Cost

Calculates approximate token cost for each agent reading path defined in the Navigator. Answers: "how much does onboarding cost?"

```bash
bash spells/token-budget.sh                   # full per-file breakdown
bash spells/token-budget.sh --summary         # totals only
```

### `graph.sh`: the Collective code graph

One code graph per member, built by [graphify](https://pypi.org/project/graphifyy/) from the AST alone (no LLM, no network, no API key), merged into one `collective.json` so a single question covers every repo. Finding code: ask it before you grep.

```bash
bash spells/graph.sh query "where are guest chat rate limits enforced"   # nodes with file and line, ~2k tokens
bash spells/graph.sh explain "limits_for()"                             # one symbol and its neighbours, ~250 tokens
bash spells/graph.sh path "chat()" "limits_for()"                       # shortest path between two symbols
bash spells/graph.sh status                                              # per member: fresh, stale or missing
bash spells/graph.sh build [Member|all]                                  # full rebuild (about 25 s for all)
```

- **Members:** the releasing repos plus Xperimental (not Chrysalis or BaBbLE). Paths in answers start with the member (`RaBbLE-sCoRE/server/usage.py`); an ambiguous name takes `Member/path::symbol`.
- **Cache:** `log/generated/graph/` (gitignored): `<Member>/graphify/graph.json`, `<Member>/stamp` (HEAD and a hash of uncommitted code), `collective.json`, `refresh.log`.
- **Fresh:** `query`, `explain` and `path` rebuild stale members first. `spells/hooks/post-commit` starts `graph.sh update <repo>` detached after every commit, once the cache exists.
- **Offline:** `GRAPHIFY_BACKEND=none`, `--code-only`, graph.html off, `uvx --offline` when graphify is not installed (the RaBbLE-OS `ai-harnesses` role installs the pinned wheel). Never `graphify install`, `hook install`, `export html` or the hosted MCP.
- **Sees:** functions, classes, imports and calls in Python, JS/TS, Rust, C, bash, SQL. **Does not see:** HTML `<script>` loading, CSS, config wiring between members; for those, grep.

### `graph-grimoire.sh`: the documentation graph

Scans all `.md` files, extracts **both** markdown `[](links)` **and** backtick `` `path.md` `` nav refs (the Grimoire's nav docs cite docs in backticks), builds an adjacency graph. Every node and edge carries a `tokens` estimate (words × 1.33) — each edge is the **cost of reading the doc it points to**, so agents can plan a low-token reading walk. Reports orphans, hubs, islands, and the heaviest docs.

```bash
bash spells/graph-grimoire.sh                 # graph + summary (orphans/hubs/islands/heaviest)
bash spells/graph-grimoire.sh --json-only     # JSON only, skip Mermaid
bash spells/graph-grimoire.sh --walk AGENT.md # low-token traversal: neighbors by token cost, cheapest first
```

**Outputs:** `log/generated/grimoire-graph.json` (nodes & edges with `tokens`), `log/generated/grimoire-graph.md` (Mermaid; token cost in each label). No LLM: tokens are words × 1.33.

Docs, where `graph.sh` maps code: graphify finds no doc nodes without its LLM pass, which the offline ruling keeps off (S377). Known noise: it walks gitignored trees (`.venv`, `generated/`), about 52 of 583 nodes.

### `grimoire-doctor.sh` — Self-Healing Drift Scan

One command that catches the ways the Grimoire rots. Full protocol + forward plan: `RaBbLE-Agent/RaBbLE-Grimoire-SelfHealing.md`.

```bash
bash spells/grimoire-doctor.sh                # full report (always exit 0)
bash spells/grimoire-doctor.sh --strict       # exit 1 on any ERROR (hooks/CI)
bash spells/grimoire-doctor.sh --quiet        # problems + summary only
```

**Checks:** C1 broken links in nav docs · C2 docs not reachable from `INDEX.md` · C3 gists whose source is newer · C4 the Collective-root "door" falling behind `SESSION-LOG`. Wired into the **pre-commit hook** (warn-only) so drift surfaces the moment it's committed.

### `session-tokens.sh` — Claude Code Token Telemetry

Parses Claude Code session JSONL transcripts to extract token usage per session.

```bash
bash spells/session-tokens.sh                 # all sessions (weighted-cost table)
bash spells/session-tokens.sh --recent 10     # last 10 sessions
bash spells/session-tokens.sh --json          # write log/session-tokens.json
bash spells/session-tokens.sh --onboarding    # orientation cost before first edit
bash spells/session-tokens.sh --by-feature    # group spend by feature (ledger)
```

**Reads:** `~/.claude/projects/-home-rabble-RaBbLE-*/*.jsonl`

**Weighted cost:** raw counts mislead (output ≈5× input, cache-read ≈0.1×, cache-write
≈1.25×). The **Weighted** column normalizes to input-equivalent tokens — a single
honest spend figure. `$` estimate uses `RABBLE_INPUT_PRICE` ($/MTok input, default 15).

**Per-feature attribution** needs a breadcrumb: a row in `log/token-ledger.tsv` —
`session_id <TAB> feature <TAB> note`. `--by-feature` joins ledger → weighted spend.
Don't write the row by hand — use `end-session.sh` (explicit) or the post-commit hook
(automatic). This is the seed of the self-learning loop: each session records what it
spent where, so per-feature cost sharpens over time.

### `end-session.sh` — End-of-Session Breadcrumb (agent-agnostic)

The deliberate way to close a session. Records one ledger row tying the session to a
feature. Pure bash — works under Claude, Codex, Gemini, any agent. **No `.claude/`
settings, no agent-specific hooks** (the Collective is LLM-agnostic; settings.json
hooks would only fire for Claude).

```bash
bash spells/end-session.sh <feature-slug> [note]     # upsert this session's breadcrumb
```

Resolves the session id from the active Claude transcript for the cwd; falls back to a
git-commit key for non-Claude agents. **Upserts** — re-running replaces the row, and it
overrides any provisional row the hook wrote.

### `install-hooks.sh` + post-commit hook — automatic fallback

So the breadcrumb still lands when the agent forgets. `install-hooks.sh` symlinks
`spells/hooks/post-commit` into every member repo's `.git/hooks/`. The hook fires on any
commit (git-level → agent-agnostic) and, **only if the session isn't already tagged**,
appends a provisional row using the commit's `~ organ` as the feature. Explicit
`end-session.sh` tags always win.

`spells/hooks/prepare-commit-msg` stamps `Session: SNNN` on an agent's commit. If the
session never claimed a number it claims the next one itself at its first commit (it never
refuses). A commit from a plain terminal is untouched. `session-start.sh` claims the number
at session start; every claim appends a line to `log/sessions.jsonl`.

```bash
bash spells/install-hooks.sh    # once per machine, and after cloning a new member
```

Git hooks live in `.git/` and are not cloned — re-run after cloning. The end-of-session
ritual in every member's AGENT.md calls `end-session.sh`; the hook is the safety net.

---

## Multi-Agent Coordination & Session Logging

**Required whenever another session may be live** (solo sessions may skip). Each spell writes one
file per agent (keyed by session id), so concurrent agents never produce git merge conflicts.
Session id resolves from `RABBLE_SESSION_ID`, then the active Claude transcript, then a git-commit
fallback — agent-agnostic, like `end-session.sh`. **Under concurrency, always `export
RABBLE_SESSION_ID` yourself** — the transcript auto-resolver picks the newest transcript for the
cwd, which is a coin-flip between two live sessions.

### `session-start.sh` — Opening Ritual (run this first)

The front line of anti-clobber: clobbering happens *during editing*, so coordinate at the **start**,
not at commit. One call: surfaces durable lessons + open blockers + who else is live, claims your
file-scope (loud conflict + non-zero exit on overlap), and starts a **self-terminating background
heartbeat** so your claim doesn't die mid-session (the maintenance burden that previously made the
system go unused). The heartbeat stops within one cycle of `agent-register.sh release`.

```bash
export RABBLE_SESSION_ID="S<NN>-<topic>"                    # FIRST — pin a stable id
bash spells/session-start.sh "<glob>"... --task "desc"     # context + claim + auto-heartbeat
bash spells/session-start.sh                               # context-only (no scope = no claim)
bash spells/session-start.sh "<glob>" --no-heartbeat       # claim but don't spawn the daemon
# Env: HEARTBEAT_INTERVAL (default 240s, under the 300s stale threshold)
```

> Pairs with the End-of-session ritual (`blockers.sh`, `end-session.sh`, `promote-insight.sh auto`,
> `agent-register.sh release`). The pre-commit auto-register (`log/HANDOFF-PreCommit-AntiClobber.md`,
> not yet built) is only a *backstop* for when this ritual is skipped.

### `agent-register.sh` — Parallel Agent Scope Coordination

Agents claim file-scope globs before working. Overlapping claims from a live agent produce
a loud warning and a non-zero exit, so parallel agents never silently stomp each other.
Claims live in `log/agents/<session-id>.json` (one file per agent); heartbeats mark agents
stale after 5 min and dead after 15 min (slot auto-released).

```bash
bash spells/agent-register.sh claim "<glob>"... --task "desc" [--agent kind]  # claim scope
bash spells/agent-register.sh heartbeat                                       # keep claim alive
bash spells/agent-register.sh check <path>                                    # is this path claimed?
bash spells/agent-register.sh status                                          # all live agents + claims
bash spells/agent-register.sh release                                         # free this agent's slot
```

### `decision-log.sh` — Structured Decision / Insight Stream

Appends JSONL lines to `log/decisions/<session-id>.jsonl` — a machine-friendly parallel
stream that feeds `promote-insight.sh`. Human-curated `DECISIONS.md` / `AUDITS.md` are left
untouched.

```bash
bash spells/decision-log.sh log <type> <message...>   # type: decision|insight|stumble|scope
bash spells/decision-log.sh show [session-id]         # full log for a session
bash spells/decision-log.sh tail [session-id]         # last 10 entries
bash spells/decision-log.sh list                      # all sessions with logs
```

**Types:** `decision` (choice made) · `insight` (something future agents should know) ·
`stumble` (mistake / failed approach — most valuable for learning) · `scope` (what this
agent is / isn't doing).

### `promote-insight.sh` — Crystallize Stumbles into Lessons

Scans `log/decisions/*.jsonl` for `insight` and `stumble` entries and writes durable Lessons
to `log/lessons/<slug>.md`, so future agents benefit automatically. Read lessons at session
start; promote your own at session end.

```bash
bash spells/promote-insight.sh ls                          # list all durable lessons
bash spells/promote-insight.sh list [session-id]           # promotable entries for a session
bash spells/promote-insight.sh promote <session-id> [idx...] # promote selected entries
bash spells/promote-insight.sh auto [session-id]           # promote all from a session
bash spells/promote-insight.sh show <lesson-slug>          # read one lesson
```

> Note: `ls` lists existing Lessons; `list` lists the not-yet-promoted entries in a session's
> decision log. Lesson frontmatter carries title, date, agent, session, tags, and source.

### `blockers.sh` — Durable Blocker Ledger

Blockers used to live ONLY in the 75-word `## LATEST` box of `SESSION-LOG.md`, which is
rewritten every session — so open/resolved state got **clobbered** and lost between sessions.
`blockers.sh` is the durable home: an append-only event stream (`log/blockers/blockers.jsonl`,
events `open`/`resolve`) that **generates** `log/BLOCKERS.md`. The LATEST box now only *points*
to it. `status.sh` surfaces the open count.

```bash
bash spells/blockers.sh add "<summary>" --owner Mark --tag ep1-gate [--since SNNN]  # open (prints B-NN)
bash spells/blockers.sh resolve B-NN "<how it cleared>"                             # close
bash spells/blockers.sh ls [--all]                                                 # OPEN (--all adds RESOLVED)
bash spells/blockers.sh sync                                                        # regenerate log/BLOCKERS.md
bash spells/blockers.sh open-count [--tag ep1-gate]                                 # bare integer (status.sh)
```

> Source of truth is the JSONL (conflict-friendly across parallel sessions, like `decision-log.sh`).
> Never hand-edit `log/BLOCKERS.md` — it's regenerated. Same agent-agnostic session-id resolution.

---

## Spell Authoring Conventions

- Root: `GRIMOIRE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"`
- Parent: `RABBLE_ROOT="$(dirname "$GRIMOIRE_ROOT")"`
- Every spell must support `--help` / `-h`
- Headers: `# RaBbLE-Grimoire — {script-name}` + purpose line + Pulse Protocol commit tag
- Colors: use the MAGENTA/CYAN/GREEN/YELLOW/MUTED constants from `status.sh`
- Pulse Protocol commit: `spark ~ grimoire >> ...` for new spells

---

```
transcribe ~ grimoire >> spells documented // %SPELLS_CURRENT%
```

## boot-art.sh

Boot pictures (GRUB, Plymouth, login, lock), all drawn by NeBuLA and Aether. Guide: `RaBbLE-OS/layers/RaBbLE-OS-Boot-Art.md`.

```bash
bash spells/boot-art.sh check     # older than NeBuLA, Aether, the palette or boot.json? exit 1
bash spells/boot-art.sh build     # redraw what is stale (--all: everything, 45 s)
bash spells/boot-art.sh shots     # the real GRUB, Plymouth, login and lock, in VMs and a headless compositor
```

## rules-check.py

Every check that enforces `RaBbLE-Agent/RaBbLE-Rules.md`. The pre-commit hook runs it with `--staged` (warns, never blocks).

```bash
python3 spells/rules-check.py [Member]       # all of the below
python3 spells/sync-rules.py check | apply   # the rules block in every AGENT.md
python3 spells/door-check.py [--docs]        # do the doors lead somewhere, is anything in them retired
python3 spells/code-lint.py [--list]         # missing headers and function comments, per member and language
python3 spells/code-lint.py same             # did anything but comments change?
```

## code-lint.py

Counts what a reader is missing, and proves that a change made for the reader changed nothing. Members: the releasing repos and Xperimental. Languages: C, Python, JavaScript, TypeScript, Rust, bash. Not measured: tests, simulators, vendored and generated code, the Grimoire's `log/`, Chrysalis, BaBbLE, zsh, QML, CSS, HTML, Lua.

```bash
python3 spells/code-lint.py [Member]            # counts per member, language and rule
python3 spells/code-lint.py --list [Member]     # every finding, file:line
python3 spells/code-lint.py check [Member]      # exit 1 if a count rose above registry/code-lint.json (rules-check runs it)
python3 spells/code-lint.py ratchet [Member]    # lower the stored counts; never raises one
python3 spells/code-lint.py same [file | Member]                       # working tree against HEAD
python3 spells/code-lint.py same --base <sha>^ --head <sha> <Member>   # a commit against its parent
python3 spells/code-lint.py same --object [file]                       # Pocket C: the same machine code
python3 spells/tests/code-lint.test.py                                 # the spell's own test
```

- **Rules:** `header` (a file that does not say what it is for) and `function` (a body of 8 lines or more with no comment above it or at its start; a Python docstring counts). C also has `packed` and `long`. Exempt a line with `code-lint: ok, <reason>`. Comments added inside a function count toward its 8 lines, so documenting an inner function can bring the outer one into the rule.
- **`same`** passes comment edits (and, outside JavaScript and TypeScript, layout edits). It fails an added, deleted or re-moded file, any file it cannot read, and a comment that a program reads: a `#!` line; a Python docstring on a web route, command, tool or pydantic model, or a module that uses `__doc__` (write a `#` comment there); the header of a shell script that prints itself; Rust doc comments under a help-deriving `derive`, and doc code blocks. Markdown, the Grimoire's `log/` and the ratchet store are listed as not code.
- **Needs:** JavaScript and TypeScript need esbuild (`npm install` in RaBbLE-NeBuLA); without it `same` fails rather than guesses. `--object` needs a firmware build.
- **Limits:** guards look at one file at a time (a pydantic model that inherits through another file is missed); a JavaScript arrow with no braces is not counted; `same` is not a build: still build or run the tests.

## palette.py

Colour is data. `registry/palette/rabble.palette.json` decides every value.

```bash
python3 spells/palette.py apply --dry-run   # what a change would touch
python3 spells/palette.py apply             # carry it to every surface, then regenerate
python3 spells/palette.py check             # exit 1 if any surface disagrees
```

## svg-tokens.py

Makes an SVG's palette colours Aether tokens: `fill="#00f5ff"` becomes `style="fill:var(--rabble-cyan,#00f5ff)"`. In a README (an `<img>`) the fallback paints, so it looks the same; inlined in a page with Aether it takes the theme. Colours not in the palette are reported, not changed. Run it on any new README art.

```bash
python3 spells/svg-tokens.py assets/ RaBbLE-*/assets/   # rewrite in place
python3 spells/svg-tokens.py --check <path>             # exit 1 if a palette hex is still a bare attribute
```
