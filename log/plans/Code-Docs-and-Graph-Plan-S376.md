# Code documentation pass and a queryable code graph (S376)

Status (2026-11-29): **B built (S377, section B3); A ruled (D-a, D-b, S377), not started: `log/handoffs/HANDOFF-S377-Code-Docs-Pass.md`.** Asked by Mark in S376: "make sure that the code is documented well", and use [graphify](https://github.com/Graphify-Labs/graphify) "to make my codebase more queryable and use less context when finding things". Both are decisions for Mark (rule 9); defaults in brackets.

The two halves help each other: graphify turns docstrings and header comments into searchable nodes, so every function documented in part A makes part B answer better.

## A. Documentation pass

### Where the code stands

`spells/code-lint.py` measures C only (Pocket: 466 functions of 8+ lines with no comment, 27 files with no header; `registry/code-lint.json`). A rough S376 count of the rest (functions of 8+ lines with no comment or docstring; scratch script, not a spell yet):

| Member | Language | Files | No header | Undocumented functions |
|---|---|---|---|---|
| sCoRE | Python | 139 | 17 | 597 |
| sCoRE | Rust (TUI) | 48 | 1 | 104 |
| NeBuLA | JS | 73 | 13 | 315 |
| Grimoire | bash spells | 60 | 0 | 236 |
| Grimoire | Python spells | 32 | 4 | 72 |
| OS | bash + Python | 77 | 1 | 171 |
| World | JS + Python | 13 | 0 | 58 |
| Pocket | JS + Python (host tools) | 19 | 0 | 69 |
| the rest | | | | about 30 |

About 2,200 functions outside Pocket's C, plus its 466. File headers are mostly there; function comments are the gap.

### Plan

1. **D1 Measure every language.** Extend `code-lint.py` with the same `header` and `function` rules for Python, JS/TS, Rust and bash; store a per-member baseline in `registry/code-lint.json`, so `rules-check` ratchets every member, not only Pocket.
2. **D2 Prove nothing changed** (rule 4). Extend `code-lint.py same` beyond C: Python compares the AST with docstrings removed; JS/TS compares the esbuild output with comments stripped; Rust compares the built objects as Pocket does; bash compares the script with comments stripped, plus `bash -n`. A batch that fails `same` is not committed.
3. **D3 Write the comments, worst first:** sCoRE Python, NeBuLA, Grimoire spells, Pocket C, OS, World. Each comment says what the function does, its units and its limits (`RaBbLE-Agent/RaBbLE-Code-Style.md`). [Haiku agents write a member at a time, comments only; a Sonnet reviewer reads a sample of each batch for comments that are not true; `same` proves the code is untouched; the ratchet is lowered after each batch.]
4. A comment that would only restate the name is not written: the target is "someone else can read it", not a count of zero.

Size: several sessions. sCoRE alone is about two.

## B. graphify, a local code graph

### What the S376 trial showed

A throwaway export of sCoRE, `GRAPHIFY_BACKEND=none`, `graphify extract . --code-only`, run with `uvx` so nothing was installed:

- **9 s, offline, no API key:** 227 files, 4,922 nodes, 12,056 edges; `graph.json` is 4.4 MB.
- **`query "where are guest chat rate limits enforced"`** returned `server/rate_limit.py`, `usage.py` limits and `main.py` `chat()`, with lines, in about 2,000 tokens (it truncates to a budget). **`explain "beam"`** about 250 tokens. **`path A B`** asks for `file::symbol` when a name is ambiguous.
- SQL migrations need the `[sql]` extra (11 files skipped).
- **Licence:** Apache-2.0 and MIT, so it passes rule 8. Python 3.11.5 to 3.14, PyPI `graphifyy`.
- Maturity: large and active (155k stars), but 828 open issues and no tagged GitHub releases, so pin a version.

### Proposed shape

- **Install** [`uv tool install "graphifyy[sql]==<pinned>"`, user-level; if you want it on every machine, it goes in the OS package manifest instead].
- **Local only.** Code-only extraction, `GRAPHIFY_BACKEND=none`. Never the hosted MCP endpoint (`api.graphify.com`): it sends code off the laptop (local-first).
- **Do not run `graphify install` or `graphify hook install`.** They write assistant-specific skill files and git hooks; the Collective keeps tooling agent-agnostic, and the doors are synced by spells.
- **A spell instead:** `spells/graph.sh build [Member|all]`, `query`, `explain`, `path`. It builds per member and merges into one Collective graph with `graphify merge-graphs`, so a single query covers every repo.
- **Where the graph lives** [gitignored `graphify-out/` in each repo plus the merged graph in the Grimoire's `log/generated/`, also gitignored: 4 MB per member is a cache, not a doc]. It retires the stale `spells/graph-grimoire.sh` output (`log/generated/grimoire-graph.md`, generated 2026-06-21).
- **Door line.** One line in `RaBbLE-Agent/RaBbLE-Grimoire-Navigator.md` and the gists: "finding code: `bash spells/graph.sh query '…'` before grep".
- **Optional later:** the local `graphify-mcp` stdio server (`[mcp]` extra) over the merged graph, alongside the Grimoire MCP.

## B2. Mark's direction (S376) and the shape it gives

Mark: add graphify to RaBbLE-OS as a package; the Grimoire keeps a cached graph ready; the graph is recomputed when it could be stale or when changes are committed.

**Proven local (S376):** inside `unshare -rn` (no network interface) `graphify extract --code-only` and `explain` gave the identical graph. The source has no telemetry (its query log is off by default, written to `~/.cache`). Network appears only in opt-in features: the LLM pass for docs/PDF/images, `graph.html` (loads vis-network, d3 and mermaid from public CDNs when opened), `graphify clone`, the hosted `app.graphify.com` and its MCP, and printed signup links.

**Releases:** PyPI `graphifyy`, 289 releases since 0.1.1 (2026-04-04), 20 to 28 a month lately, still `0.x` (latest `0.9.123`, 2026-11-28), one yanked (0.8.48), no GitHub release tags. Effectively rolling, so it is **pinned** and bumped on purpose.

| Piece | Where | How |
|---|---|---|
| Install | RaBbLE-OS `ansible/roles/ai-harnesses` (Aider's pattern: `uv tool install`, version in `defaults/main.yml`) and `ansible/packages/manifest.yml` | `uv tool install "graphifyy[sql]==0.9.123"`; Mark applies it with the layerctl command (agents never run live installs) |
| Offline posture | the spell's environment | `GRAPHIFY_BACKEND=none`, `--code-only`, `uvx --offline`/the installed tool; `graph.html` never generated |
| Build | `spells/graph.sh build [Member\|all]` | `graphify extract <member> --code-only` per member, then `graphify merge-graphs` into one Collective graph |
| Cache | `RaBbLE-Grimoire/log/generated/graph/` (gitignored): one `graph.json` per member plus `collective.json`, and a `stamp` per member (the commit sha it was built from) | a cache, not a doc: about 4 MB per member |
| Staleness | `spells/graph.sh status` | a member is stale when its `HEAD` differs from its stamp, or its working tree has changed code files |
| Refresh on commit | the Collective's own `spells/hooks/post-commit` (not `graphify hook install`) | after a commit in a member, start `graph.sh update <member>` in the background (`graphify update`, AST only, a few seconds), then re-merge; never blocks the commit, logs to the cache dir |
| Refresh when stale | `graph.sh query` | checks the stamps first and rebuilds stale members before answering, so a query never reads an old graph |
| Door line | `RaBbLE-Agent/RaBbLE-Grimoire-Navigator.md`, the gists | "finding code: `bash spells/graph.sh query '<question>'` before grep" |

**Supply chain (checked S376):** PyPI `graphifyy` 0.9.123 wheel and sdist both carry a PEP 740 attestation from PyPI Trusted Publishing: built by `Graphify-Labs/graphify`, workflow `publish.yml`, the repo the project page links to. wheel sha256 `91d8602f7f6a9d17…`. No package named `graphify` (one y) is active, so no near-name to confuse. 31 packages install with it (networkx, rapidfuzz, tree-sitter grammars and others): each is a dependency to trust.

**Code scan (S376, not a full audit: 109 files, about 114k lines):** no `eval`/`exec`, no `shell=True`, no `os.system`, no pickle or unsafe YAML loads. Subprocesses: `git` (repo detection, its own hooks), `gh` (PR features), the `claude` CLI (an LLM backend), `cpp` (Fortran preprocessing), a Google Drive helper (opt-in). `security.py` validates URLs and blocks private IPs on fetch, caps graph file size (memory bomb), guards paths, redacts secrets and sanitises labels.

**Install hardening:** pin the version **and the wheel's sha256** in the role defaults; the role downloads the wheel, checks the hash, then `uv tool install`s the local file. A bump is deliberate: read the changelog and the diff of `__main__.py`, `cli.py`, `install.py`, `hooks.py`, `llm.py` and `security.py`, re-run the no-network check, record the new hash.

Open: the version bump cadence [bump by hand when a feature is wanted, after a re-run of the offline check]; whether `graph.sh` also serves the local `graphify-mcp` over `collective.json` [later].

## B3. Built (S377)

`spells/graph.sh` (build | update | status | query | explain | path), cache in `log/generated/graph/` (gitignored), refresh from `spells/hooks/post-commit`, door lines in the Navigator, the Collective gist, the Grimoire `AGENT.md`, `SPELLS.md` and `INDEX.md`. `graph-grimoire.sh` was retired to a pointer, then **restored the same session** (Mark): it maps docs and their links (583 nodes, 19 s, no LLM), which graphify cannot do offline (zero doc nodes without its LLM pass). The two are complementary: `graph.sh` for code, `graph-grimoire.sh` for docs. The RaBbLE-OS task is written (`roles/ai-harnesses/tasks/graphify.yml`), not applied.

**Build, all ten members (2026-11-29, ProArt laptop):** 23 s wall, online or under `unshare -rn` (only a downed `lo`); the offline graph had the same node ids as the online one, apart from the four functions the retired spell lost in between.

| Member | Nodes | graph.json | Extract |
|---|---|---|---|
| sCoRE | 4,974 | 4.3 MB | 7 s |
| Pocket | 3,981 | 4.6 MB | 3 s |
| Grimoire | 1,991 | 1.4 MB | 2 s |
| NeBuLA | 1,147 | 0.9 MB | 3 s |
| OS | 1,087 | 0.9 MB | 2 s |
| Aether | 365 | 0.2 MB | 1 s |
| Xperimental | 307 | 0.2 MB | under 1 s |
| World | 201 | 0.1 MB | 1 s |
| ScRiBbLE | 102 | 60 KB | 1 s |
| Collective | 8 | 8 KB | under 1 s |
| **collective.json** | **14,039** (32,318 links) | **20 MB** | merge 1 to 2 s |

A query, explain or path takes about 1 s on a fresh cache. Every member tree stays clean: output goes to the cache through an absolute `GRAPHIFY_OUT`.

**Queries (real ones):**
- "where are guest chat rate limits enforced": `RaBbLE-sCoRE/server/main.py` `chat()` L308, `usage.py` `limits_for()` L115 and `set_limits()`, `usage_routes.py` `put_limits()`. Right first time.
- "pocket ota firmware partition update": the companion worker `firmware()` and `portal.js` `partitions()` in Pocket, plus one OS and one NeBuLA keyword false hit.
- Cross-repo, "where does World load the NeBuLA bundle": **missed.** World loads it with a `<script>` tag (`index.html`, then `world/js/RaBbLE-nebula-loader.js` reads `RABBLE_NEBULA_URL` from `RaBbLE-config.js`); graphify sees no HTML, and the loader node has degree 0. Cross-repo questions match keywords across members (palette: NeBuLA `look.js`, sCoRE `badge-colours`, Aether `check.py`) but do not follow wiring through HTML, CSS, CDN URLs or config. For those, grep. The SPELLS entry says so.

**Found while building:**
- The `[sql]` extra was not in the uv cache, so `uvx --offline` failed until one online warm-up (`uvx --from "graphifyy[sql]==0.9.123" graphify --help`). The OS package removes that step.
- `extract` and `update` write `graph.html` unless `GRAPHIFY_VIZ_NODE_LIMIT=0` (the spell sets it; `--no-viz` alone covers only extract).
- `merge-graphs` names each node's repo after the grandparent of its `graph.json`, so the cache keeps `<Member>/graphify/graph.json`. graphify keeps `source_file` member-relative; the spell prefixes the member in `collective.json` so answers say which repo. graphify's "ambiguous" hint then prints the member twice; `Member/path::symbol` is the form that resolves.
- `update` refuses a graph with fewer nodes than before (code deleted); the spell retries with `--force`, since the cache must mirror the tree.
- Excludes (`node_modules/`, `dist/`, `build/`, `vendor/`, `third_party/`, `managed_components/`, `.venv/`) are saved by graphify at the first extract and re-applied on update.

## Open for Mark

- **G1** Adopt graphify: **ruled yes (Mark, S376)**, code-only, offline, spell-wrapped.
- **G2** Install: **ruled, an OS package (S376)**, through the ai-harnesses role and the manifest, pinned.
- **G3** Graph: **ruled, a cached graph kept by the Grimoire (S376)**, refreshed on commit and when stale (section B2).
- **D-a** Run the documentation pass as planned: **ruled yes (Mark, S377)**, D1 and D2 in one session, then one member per session. Cold start: `log/handoffs/HANDOFF-S377-Code-Docs-Pass.md`.
- **D-b** **ruled (Mark, S377): Haiku writes, Sonnet samples.**
