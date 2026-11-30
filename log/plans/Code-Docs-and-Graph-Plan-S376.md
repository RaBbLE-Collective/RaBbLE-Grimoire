# Code documentation pass and a queryable code graph (S376)

Status (2026-11-29): **PROPOSED, nothing built.** Asked by Mark in S376: "make sure that the code is documented well", and use [graphify](https://github.com/Graphify-Labs/graphify) "to make my codebase more queryable and use less context when finding things". Both are decisions for Mark (rule 9); defaults in brackets.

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

## Open for Mark

- **G1** Adopt graphify in this shape? [yes, code-only, spell-wrapped]
- **G2** Install user-level now, or through the OS manifest? [user-level now, manifest when it proves itself]
- **G3** Graph output committed or cache? [cache, gitignored]
- **D-a** Run the documentation pass as planned (D1, D2 first, then batches)? [yes; D1 and D2 in one session, then one member per session]
- **D-b** Haiku writes and Sonnet samples, or Sonnet writes? [Haiku writes, Sonnet samples]
