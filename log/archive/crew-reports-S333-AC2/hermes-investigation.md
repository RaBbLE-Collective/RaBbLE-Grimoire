# Hermes Agent investigation (GoBbLE, 2026-11-15)

Scope: Nous Research "Hermes Agent". Only the official project was investigated. Method: WebFetch on official docs and GitHub pages. No repo was cloned or modified. Source-level claims are from docs summaries, not code reads.

## 1. What it is
- Open-source self-improving AI agent by Nous Research. Python core (`cli.py`, `run_agent.py`, `gateway/run.py`, `hermes_state.py`, `cron/`). Single `AIAgent` class serves CLI, gateway, ACP, batch and API entry points.
- Repo: https://github.com/NousResearch/hermes-agent
- Docs: https://hermes-agent.nousresearch.com/docs/ (llms index: `/docs/llms.txt`)
- Architecture: https://hermes-agent.nousresearch.com/docs/developer-guide/architecture
- Latest GitHub release seen: v0.23.1 (10 Nov 2026, marked Latest), v0.23.0 "The Hearth Release" (5 Nov). Canaries to 15 Nov. https://github.com/NousResearch/hermes-agent/releases
- Name collision caution: hermes-agent.org is a third-party-looking site with conflicting claims. Star counts and release numbers differ across secondary sources (WebSearch). Treat as unreliable. Official sources used here.

## 2. Licence
- MIT. Verified in raw LICENSE: "MIT License", "Copyright (c) 2025 Nous Research". https://raw.githubusercontent.com/NousResearch/hermes-agent/main/LICENSE
- Passes RaBbLE's permissive-only rule. Borrowing ideas is always fine. Copying code still needs the NOTICE/LICENSE isolation rule.

## 3. Feature map (with what is and isn't documented)

### Skills and self-improvement
- Skill = `SKILL.md` with YAML frontmatter (name, description, version, platforms, metadata.hermes) and sections When to Use / Procedure / Pitfalls / Verification.
- Authoring: `skill_manage` tool (`create` takes name, content, category; `patch` does old_string/new_string edits, preferred over rewrite). `/learn <source>` distills a skill from a dir, URL, workflow or notes.
- Storage: `~/.hermes/skills/<category>/<name>/SKILL.md` plus `references/ templates/ scripts/`. Project-local `.hermes/skills/` and `.agents/skills/`, but not loaded until `hermes skills trust`.
- Loading is progressive: L0 `skills_list()` (~3k tokens, in fixed system prompt for cache), L1 `skill_view(name)`, L2 `skill_view(name, path)`.
- Approval gate: `skills.write_approval` (default false, writes freely). When true, writes stage in `~/.hermes/pending/skills/`, reviewed via `/skills pending|diff|approve|reject`. Gate does not cover generic file tools or terminal writes.
- Curator: background consolidation, `hermes curator run|pause|pin|status`. Advisory linter (`oversized-body` etc.) never blocks.
- Hub: agentskills.io open standard; taps; `hermes skills publish`. Trust levels builtin/official/trusted/community; dangerous verdict always blocks.
- Sources: https://hermes-agent.nousresearch.com/docs/user-guide/features/skills

### Persistent memory
- Built-in: `~/.hermes/memories/MEMORY.md` (2,200 chars cap) and `USER.md` (1,375 chars cap), frozen snapshot into system prompt at session start. Writes via `add|patch|remove` only (no read, no replace). Over cap = error, agent must consolidate.
- Sessions: `~/.hermes/state.db` (SQLite, FTS5). `session_search` is unbounded, no LLM summary, not injected per-prompt.
- Writes triggered by agent judgment plus "background self-improvement review" after turns. `memory.nudge_interval` and `skills.creation_nudge_interval` exist; mechanism not explained in docs.
- `memory.write_approval` stages writes (`/memory pending|approve|reject`).
- `/journey` (aliases /learning, /memory-graph): timeline of learned skills and memories, edit/delete, deleted skills archived and restorable.
- Honcho: external memory provider via plugin catalog; runs alongside built-ins. Not investigated further.
- Sources: https://hermes-agent.nousresearch.com/docs/user-guide/features/memory

### Multi-platform gateway
- One `gateway/run.py` (`GatewayRunner`) for all platforms: authorize user, resolve session key, build `AIAgent` with history, deliver via adapter. Adapters in `plugins/platforms/`. DM pairing in `pairing.py`.
- Platforms named: Telegram, Discord, Slack, WhatsApp (personal bridge and Cloud API), Signal, email, CLI. Docs say 20+ platforms.
- Service: `gateway run|start|stop|status|install` (systemd/launchd). `gateway attach` issues WebSocket URL + single-use ticket for local clients. `peer` registers other Hermes gateways to message each other's agents.
- Sources: https://hermes-agent.nousresearch.com/docs/user-guide/messaging/ ; architecture page above

### Cron and scheduled jobs
- Jobs in `~/.hermes/cron/jobs.json`. Schedules: one-shot ("in 30m"/ISO), interval ("every 2h"), 5-field cron or natural form. Per-job timezone.
- Each run = fresh `AIAgent`, no history, attached skills injected, prompt must be self-contained. `context_from` and `continuity` opt in to prior output.
- `deliver`: origin, local file, platform/chat/thread, all, `bot-chat`. `[SILENT]` suppresses.
- Tick: gateway checks due jobs every 60 s. Under systemd each job in transient scope. `hermes cron tick` for external scheduler.
- Unattended safeguards: cron sessions cannot schedule more cron by default (`allow_agent_scheduling` off), per-job toolset limits, pre-dispatch validation (keys, skills, delivery, MCP) blocks run before any LLM call, no-agent script jobs with provider creds stripped and scripts confined to `HERMES_HOME/scripts/`, failure streaks and incident tracking.
- Sources: https://hermes-agent.nousresearch.com/docs/user-guide/features/cron

### Subagents and delegation
- `delegate_task` in `delegation` toolset. Params `goal` (single) and `tasks` (parallel batch). Children get own conversation, terminal session, toolset; "only its final summary returns to you".
- Not documented on fetched pages: `context`, `toolsets`, `max_iterations`, `max_concurrent`, depth limit, blocked tools for children, approval inheritance. Reference page truncated.
- Subagents cannot open sudo password prompts and cannot receive background-process completion notices.
- Sources: https://hermes-agent.nousresearch.com/docs/user-guide/features/tools ; https://hermes-agent.nousresearch.com/docs/reference/tools-reference (partially read)
- RaBbLE note: Crew organs already cover this pattern. Low borrow value.

### Terminal backends and execution
- `tools/terminal_tool.py` orchestrates; backends in `tools/environments/`: local (default), docker, ssh, modal, daytona, vercel_sandbox, plugin singularity and sprites. Doc count inconsistent (six vs seven).
- Terminal tool: `background=true`, `notify_on_complete`, `heartbeat=N` (min 60 s). `process_manage` actions list|poll|log|wait|kill|write.
- Approval modes (manual/smart/yolo names from search) NOT confirmed in fetched docs. `hermes approvals` mines approval history into allowlist proposals. Refuses shapes like command substitution, nohup/disown wrappers, multi-line scripts in background.
- Also: `hermes security audit` (OSV.dev), `hermes egress` credential-injection firewall for remote sandboxes, filesystem checkpoints `/rollback`.

### Slash commands (in-session, per /reference/slash-commands)
- `/compress [here [N] | focus topic]`: flush memories, summarise; `here N` keeps last N exchanges verbatim (default 2); focus narrows the summary.
- `/new` (alias /reset), `/rewind [N | fork N]` (CLI, edit-and-resend prompt browser), `/undo`, `/retry`.
- `/branch [--here] [name]` (alias /fork): independent session copy, new thread on capable platforms.
- `/queue <prompt>` (alias /q): queue next turn without interrupting. Subcommands list/edit/remove/move/clear.
- `/btw <question>`: side question answered from read-only snapshot. Live session and prompt cache untouched.
- `/goal <text>`: standing goal, judge model checks after each turn, budget default 20 turns. status/pause/resume/clear.
- `/skills`, `/memory`, `/learn`, `/journey`, `/model [--global|--session|--once|--reasoning]`, `/sethome`, `/cron`.
- Source: https://hermes-agent.nousresearch.com/docs/reference/slash-commands

### Context compression
- Default engine `agent/context_compressor.py`: lossy summarisation of middle turns once context exceeds configured thresholds. Pluggable ABC `agent/context_engine.py`, alternatives in `plugins/context_engine/`.
- Session lineage: parent/child session IDs tracked across compressions in `hermes_state.py`.
- Algorithm details, threshold config key and default NOT found in fetched pages (`/context` shows an "auto-compression threshold").
- Sources: architecture page above; slash-commands page

### Other notable
- Prompt stability as design principle: system prompt frozen mid-conversation for Anthropic cache breakpoints (`prompt_caching.py`). Relevant to RaBbLE on Claude Agent SDK.
- Provider layer: `runtime_provider.py` + `hermes_cli/auth.py`, 18+ providers, credential pools, fallback providers. Claude Code history import (`import-agent`).
- Kanban board with dispatcher (`hermes kanban`), `pause|resume` global stop for cron/kanban/gateway turns, `hermes approvals`, `hermes journey`.
- Architecture list also states "interruptibility" and "observable execution".

## 4. Top 5 borrowable (rough cost, my estimates, unverified against RaBbLE code)
1. Skills as SKILL.md + progressive disclosure + write-approval staging queue (`/skills pending|approve`). Cost: M, ~1 week. Fits Grimoire-as-source rule if skills stay file-based.
2. Bounded memory files (MEMORY.md / USER.md, frozen at session start, char caps) + FTS5 `session_search` over SQLite. Cost: S, 2-3 days. Hard cap forces curation.
3. Cron with fresh-agent jobs, pre-dispatch validation, no-agent script jobs, no-cron-from-cron default. Cost: M-L, 1-2 weeks (needs a daemon or systemd timer). Local-first compatible.
4. Session tree controls: `/branch`, `/rewind` edit-and-resend, `/queue`, `/btw` read-only side question. Cost: M, ~1 week. Good TUI fit (Rust front end).
5. `/compress here N` + focus topic, behind a pluggable context-engine interface. Cost: M, ~1 week. Algorithm not visible, so design our own.
Honourable mention: `/goal` judge loop (S, 2-3 days) for Crew missions.

## 5. Contradictions and cautions
- Secondary sources disagree on stars, release dates and backend counts. Official docs say six built-in backends in one section and seven in a diagram.
- Memory docs say writes go "freely by default" (write_approval false). That differs from RaBbLE's permission-mode posture. Worth a conscious choice.
- Architecture page calls the subagent doc "Subagent delegation" with no params. Thin.
- Honcho is referenced, not described.

## 6. Not checked
- No code read. Only doc summaries via WebFetch. Source files (`agent/context_compressor.py`, `tools/delegate_tool.py`, `cron/scheduler.py`) not opened.
- Full slash-commands and tools-reference pages truncated (text > 100k chars). Delegation params, compression threshold key, approval mode names not confirmed.
- Honcho memory, Kanban, computer-use, Desktop/Electron app, Nous Portal/Tool Gateway not investigated.
- No local install or run. No benchmarks.
- Did not verify RaBbLE's current harness against these features. Cost estimates are gut-level.

Sources (official unless noted):
- https://github.com/NousResearch/hermes-agent
- https://raw.githubusercontent.com/NousResearch/hermes-agent/main/LICENSE
- https://github.com/NousResearch/hermes-agent/releases
- https://hermes-agent.nousresearch.com/docs/
- https://hermes-agent.nousresearch.com/docs/developer-guide/architecture
- https://hermes-agent.nousresearch.com/docs/user-guide/features/skills
- https://hermes-agent.nousresearch.com/docs/user-guide/features/memory
- https://hermes-agent.nousresearch.com/docs/user-guide/features/cron
- https://hermes-agent.nousresearch.com/docs/user-guide/features/tools
- https://hermes-agent.nousresearch.com/docs/reference/cli-commands
- https://hermes-agent.nousresearch.com/docs/reference/slash-commands
- https://hermes-agent.nousresearch.com/docs/reference/tools-reference
- https://hermes-agent.nousresearch.com/docs/user-guide/messaging/
- Secondary (unreliable): https://hermes-agent.org//docs , https://noqta.tn/en/news/nous-research-hermes-agent-open-source-ai-2026
