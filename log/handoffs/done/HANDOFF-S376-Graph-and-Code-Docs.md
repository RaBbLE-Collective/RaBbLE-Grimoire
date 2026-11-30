> **Status (S377): done.** Code graph built (`spells/graph.sh`, plan B3); OS task written for Mark (`layerctl apply graphify`); the docs pass moved to `log/handoffs/done/HANDOFF-S377-Code-Docs-Pass.md`.

# HANDOFF S376: the Collective code graph (graphify), then the code docs pass

Cold start for the next session. Plan and every finding: `log/plans/Code-Docs-and-Graph-Plan-S376.md` (read section B2 in full first).

## Where things stand (2026-11-29, end of S376)

- **Ruled (Mark, S376):** adopt graphify, code-only and offline (G1); install it as a RaBbLE-OS package through the Ansible `ai-harnesses` role and `ansible/packages/manifest.yml`, pinned (G2); the Grimoire keeps a cached graph, refreshed on commit and when stale (G3).
- **Not ruled:** the documentation pass (D-a: extend `code-lint.py` to Python, JS, Rust and bash plus a per-language "only comments changed" proof; D-b: Haiku writes, Sonnet samples). Do not start it without Mark.
- **Proven:** `graphifyy` 0.9.123 builds sCoRE's graph (4,922 nodes, 12,056 edges) in 9 s with no network (`unshare -rn`); queries about 2k tokens, `explain` about 250. PyPI release attested by Trusted Publishing (`Graphify-Labs/graphify`, `publish.yml`); code scan clean (no eval/exec/shell=True/pickle). Wheel sha256 starts `91d8602f7f6a9d17`: fetch the full value from `https://pypi.org/pypi/graphifyy/0.9.123/json` and record it.
- **Branches:** in all nine releasing repos `genesis/0.1.x` and `new-horizons` hold the same commit. Keep it that way: after committing on new-horizons, fast-forward the line (`git push origin new-horizons:new-horizons new-horizons:genesis/0.1.x`). sCoRE's Render deploys from the line.

## Do now (no OS packaging needed)

Run graphify through `uvx --offline --from "graphifyy[sql]==0.9.123" graphify …` until the OS package lands; the spell must work either way (installed `graphify` first, else `uvx`).

1. **`spells/graph.sh`** (Grimoire, bash, header and comments per `RaBbLE-Agent/RaBbLE-Code-Style.md`):
   - `build [Member|all]`: `graphify extract <repo> --code-only` with `GRAPHIFY_BACKEND=none`, output moved to `log/generated/graph/<Member>/graph.json`, writes `stamp` (the member's `HEAD` sha); then `graphify merge-graphs … --out log/generated/graph/collective.json`.
   - `update <Member>`: `graphify update` (AST only) then re-merge.
   - `status`: per member, fresh or stale (stale = `HEAD` differs from `stamp`, or code files dirty).
   - `query "<q>"`, `explain "<x>"`, `path "<a>" "<b>"`: rebuild stale members first, then run against `collective.json` (`--graph`).
   - Never generate `graph.html`, never call `graphify install` or `graphify hook install`, never the hosted MCP.
   - Members: the nine releasing repos plus Xperimental; skip Chrysalis and BaBbLE; exclude `node_modules`, `dist`, vendored and `managed_components` trees (a `.graphifyignore` written by the spell into its own temp copy, or graphify's exclude flags: check `graphify extract --help`).
2. **Cache:** `log/generated/graph/` gitignored in the Grimoire (add to `.gitignore`); the stale `log/generated/grimoire-graph.md` and `spells/graph-grimoire.sh` retire to a pointer (condense, do not delete history).
3. **Refresh on commit:** in `spells/hooks/post-commit`, after the existing work, start `graph.sh update <this repo>` detached (`nohup … &`, output to `log/generated/graph/refresh.log`); it must never slow or fail a commit, and must do nothing when the cache dir does not exist yet.
4. **Door lines:** one line in `RaBbLE-Agent/RaBbLE-Grimoire-Navigator.md`, `gist/RaBbLE-Collective-gist.md` and the Grimoire `AGENT.md` Workspaces table: "finding code: `bash spells/graph.sh query '<question>'` before grep". Add `graph.sh` to `SPELLS.md` and `INDEX.md`.
5. **Verify:** build all, run 3 real queries against `collective.json` (one cross-repo, for example "where does World load the NeBuLA bundle"), run `graph.sh status` after a commit to see the refresh, and run the build once under `unshare -rn` to prove it offline. Record timings and graph sizes in the plan.

## Write, Mark applies (OS packaging)

6. **RaBbLE-OS Ansible**, following Aider's pattern in `ansible/roles/ai-harnesses/tasks/aider.yml`: `defaults/main.yml` gets `graphify_version: "0.9.123"` and `graphify_wheel_sha256: "<full hash>"`; a `tasks/graphify.yml` downloads the wheel, checks the sha256, `uv tool install`s the local file with the `[sql]` extra; add it to `ansible/packages/manifest.yml`. Do not run it: hand Mark the layerctl command (memory: Ansible-driven installs, never live installs by agents).

## Rules that bite here

- Rule 8: graphify is Apache-2.0/MIT, used as a tool, not vendored. Rule 3/4: comment the spell; readable bash.
- Agent-agnostic tooling: bash spells and git hooks only, nothing Claude-specific.
- Commit with `bash spells/mine.sh --paths <repo>`; the post-commit hook rewrites `log/sessions/*.jsonl` after every commit, so stash or include those before switching branches.
- Claim a session number first (`spells/session-number.sh claim graph-spell`).

## Also open from S376 (not this handoff's job)

- CDN `v0.1.1` for Aether and NeBuLA (B-49: `publish-cdn.sh` still wants four-slot versions), then member README releases onto each `main` (they still show the S373 READMEs).
- B-47: the Render origin is out of the public tree but still in git history (scrub, or lock the origin with a secret header); sCoRE TASK-0003 machine ID, wrangler configs, `neon.ts`.
