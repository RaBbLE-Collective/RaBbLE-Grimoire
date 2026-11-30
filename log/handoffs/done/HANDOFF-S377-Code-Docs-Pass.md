> **SUPERSEDED (S378):** D1 and D2 are built. Cold start for D3: `log/handoffs/HANDOFF-S378-Code-Docs-D3-sCoRE-Python.md`.

# HANDOFF S377: the code documentation pass

```
transcribe ~ grimoire >> cold start for the code docs pass: measure, prove, then comment // %S377_HANDOFF%
```

> **Written:** S377, 2026-11-29. **For:** a fresh agent session (D1 and D2), then one session per member (D3).
> **Source of truth:** `log/plans/Code-Docs-and-Graph-Plan-S376.md` part A (read it whole, about 600 words); the comment standard is `RaBbLE-Agent/RaBbLE-Code-Style.md` (read it before writing a comment).

## State

- **Ruled (Mark, S377):** **D-a** run the pass as planned: D1 and D2 in one session, then one member per session, worst first. **D-b** Haiku writes, Sonnet samples. Recorded in the plan's "Open for Mark".
- **Built:** nothing for part A yet. `spells/code-lint.py` (235 lines) measures **C only**: `MEMBERS = ["RaBbLE-Pocket"]`; rules `header`, `function`, `packed`, `long`; `check` ratchets against `registry/code-lint.json` (Pocket today: function 466, header 27, long 65, packed 16); `same` proves a Pocket C change is comments only (tokens, or `--object` for machine code). `rules-check.py` runs `code-lint.py check`.
- **S376 rough count** (scratch script, not a spell; the plan's table): about 2,200 undocumented functions of 8+ lines outside Pocket C. sCoRE Python 597, NeBuLA JS 315, Grimoire bash 236, OS 171, sCoRE Rust 104, Grimoire Python 72, Pocket host JS/Python 69, World 58, the rest about 30. File headers are mostly present; function comments are the gap.
- **Helps:** S377's code graph (`bash spells/graph.sh query '<question>'`) turns docstrings into searchable nodes, so every batch makes queries answer better. Rebuild it after a batch (`graph.sh update <Member>`, the post-commit hook does it anyway).
- Branches: `new-horizons` and `genesis/0.1.x` hold the same commit in all nine releasing repos. Keep it so.

## The job

**Session 1: D1 and D2 (tooling, no comments written).**

1. **D1 measure every language** in `spells/code-lint.py`: the same `header` and `function` rules (8+ line body, no comment above it or at its start) for Python (a docstring counts), JS/TS (a `//` or JSDoc block above counts), Rust (`///` or `//` above), bash (a `#` block above the `name() {` line counts). `packed` and `long` stay C-only unless they come cheap. Extend `MEMBERS`, and key the store by member and language: `{"RaBbLE-sCoRE": {"python": {"function": N, "header": N}, "rust": {...}}}`. Pocket's C entry keeps its numbers (a migration that resets them is a ward break). Skip: `node_modules`, `dist`, `build*`, `vendor*`, `third_party`, `managed_components`, `.venv`, generated files (the existing `GENERATED` regex), tests (as for C), Chrysalis and BaBbLE. `ratchet` stores the first baseline; `check` must stay green on the untouched tree.
2. **D2 prove nothing changed** (rule 4): extend `code-lint.py same` per language. A batch that fails `same` is not committed.
   - Python: `ast.dump()` of HEAD and the working tree with every docstring `Expr` removed (comments are not in the AST).
   - JS/TS: the plan says compare esbuild output with comments stripped. `esbuild` is not on PATH; NeBuLA has `node_modules/.bin/esbuild`. World has no bundler.
   - Rust: build objects compared as Pocket does, or a comment-free token stream.
   - bash: comments stripped, plus `bash -n`. `shfmt` is not installed; a naive `#` strip breaks on `#` inside strings and `${#var}`.
   - **Option to put to Mark, not decide:** the tree-sitter grammars already pinned with graphify (bash, JS, TS, Rust, Python) give one comment-free comparison for every language (parse, drop `comment` nodes, compare the rest). It ties `code-lint.py` to graphify's environment. Name the files behind it if proposed (rule 9).
   - Prove `same` itself: a comment-only edit passes, a one-character code edit fails, for each language. Record the test in the plan.
3. Write D1's baseline numbers into plan part A (replacing the rough table), and the order for D3.

**Sessions 2 onward: D3, one member per session, worst first:** sCoRE Python (about two sessions), NeBuLA, Grimoire spells, Pocket C, OS, World, the rest.

4. **Batch protocol** (D-b):
   - Haiku agents write, **comments only**, a file list per agent (about 10 to 20 files). Pin `model: "haiku"` on every dispatch; they inherit the parent model otherwise. Run them in the **foreground**: background sub-agents get Write/Edit denied (`log/lessons/2026-06-19-background-sub-agents-...`).
   - Each prompt carries `RaBbLE-Code-Style.md` and these rules: say what the function does, its units and its limits; never restate the name; never strip or rewrite a comment that is still true; no em dashes; no code edits, not even whitespace.
   - Then `python3 spells/code-lint.py same` on the batch. A failure goes back to the agent or gets reverted, never committed.
   - Then a Sonnet reviewer (`model: "sonnet"`) reads a sample, about 1 function in 10 and every file header, against the code, and lists comments that are untrue, vague or restate the name. Fix those. If more than about 1 in 5 sampled comments are untrue, re-do the batch.
   - Then `code-lint.py ratchet` (the count must fall), `rules-check.py`, and a commit per batch: `transcribe ~ <organ> >> <what got documented> // %S<NNN>_DOCS%`.
5. A comment that would only restate the name is not written: the target is "someone else can read it", not a count of zero. Exempt with `code-lint: ok, <reason>` when a function needs none.

## Wards

| Ward | Check that breaks it | State |
|---|---|---|
| Every member's code is measured, not only Pocket's | `python3 spells/code-lint.py` lists no counts for sCoRE, NeBuLA, the Grimoire, OS, World | holds (S378): `code-lint.py` lists all ten members. zsh, QML, Lua, CSS and HTML have no rule |
| The ratchet guards every member | `jq 'keys' registry/code-lint.json` lacks a measured member, or `rules-check.py` does not run `code-lint.py check` | holds (S378): `jq 'keys'` shows all ten; `rules-check.py` runs `check` for any code change |
| Pocket's C numbers survive the store change | `jq '."RaBbLE-Pocket"' registry/code-lint.json` differs from function 466, header 27, long 65, packed 16 (or lower) | holds (S378): `."RaBbLE-Pocket".c` is 466, 27, 65, 16 |
| `same` catches a code change in every language | a one-character code edit in a .py, .js, .rs and .sh file passes `code-lint.py same` | holds (S378): `spells/tests/code-lint.test.py`, 82 checks |
| No documentation batch changed code | any D3 commit whose files fail `code-lint.py same` against its parent | not checked: no D3 commit yet |
| Comments are true | the Sonnet sample finds more than about 1 in 5 untrue, and the batch was committed anyway | not checked: no D3 batch yet |
| sCoRE still runs on Render | sCoRE's tests fail under Python 3.12 after a sCoRE batch (Render is 3.12; local `.venv` is 3.14; check sCoRE's `AGENT.md` for how it runs them) | not checked: no sCoRE batch yet (baseline in the S378 handoff) |

## Gotchas

- **sCoRE deploys from `genesis/0.1.x`.** A comment-only batch still redeploys Render when the line moves. Test under Python 3.12 before pushing: lazy annotations hid an import crash once.
- **Comments can break code.** A docstring with a stray `"""`, a JS `*/` inside a block comment, or a Rust `///` above an item that cannot take docs. `same` and the build catch them. Keep the order: build or parse, then `same`, then review.
- **Never strip a comment that is still true** (rule 3). An agent that "tidies" old comments is a ward break even when `same` passes.
- **The shell is zsh:** an unquoted `$VAR` holding paths is one word. Use arrays, or `bash -c '…'`.
- **Commits:** stage `bash spells/mine.sh --paths <repo>`; it can miss files edited by a heredoc script, so check `git status`. The post-commit hook rewrites `log/sessions/*.jsonl` after every commit, so commit or stash those before switching branches. After pushing new-horizons, fast-forward the line: `git push origin new-horizons:new-horizons new-horizons:genesis/0.1.x`.
- **Pocket C** already has `same --object`; it needs `firmware/build*/compile_commands.json` from a real build. Pocket is independent of the lockstep branches but follows the same commit style.
- Claim a session number first: `bash spells/session-number.sh claim code-docs-<member>`.

## After this

When every member's counts are down and the ratchet holds, the code graph gets a re-check: rerun the S377 queries (plan B3) and note whether answers improved. Then move this handoff to `done/`.
