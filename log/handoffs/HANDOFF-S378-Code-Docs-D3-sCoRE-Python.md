# HANDOFF S378: code docs D3, batch 1 onward: sCoRE Python

```
transcribe ~ grimoire >> cold start for the first documentation batches: sCoRE's Python, comments only, proven // %S378_HANDOFF%
```

> **Written:** S378, 2026-11-29. **For:** the first D3 session. **Follows:** [done/HANDOFF-S377-Code-Docs-Pass.md](done/HANDOFF-S377-Code-Docs-Pass.md) (D1 and D2, built).
> **Read first:** `log/plans/Code-Docs-and-Graph-Plan-S376.md` part A, then `RaBbLE-Agent/RaBbLE-Code-Style.md`, then the `code-lint.py` section of `SPELLS.md`.

## The job

Write the missing headers and function comments in **sCoRE's Python**: 268 `function` and 16 `header` findings in 75 files. **Comments only.** Ruled (Mark, S377): Haiku writes, Sonnet samples. sCoRE's Rust, bash, JS and TS (114 and 3) are the next session.

| Batch | Tree | Files with findings | `function` | `header` | Note |
|---|---|---|---|---|---|
| B1 | `orchestra/` | 18 | 65 | 1 | not deployed; prove the protocol here |
| B2 | `ui/`, `crew/`, `scripts/`, `tui/` (its one Python script), `animated_popup.py` | 21 | 78 | 1 | desktop only |
| B3 to B5 | `server/` | 36 | 125 | 14 | deploys to Render; run-time docstrings; about 12 files a batch |

List one batch's findings: `python3 spells/code-lint.py --list RaBbLE-sCoRE | grep '^RaBbLE-sCoRE/orchestra/.*\.py:'`

## Batch protocol

1. Dispatch Haiku agents in the **foreground** (background sub-agents get Write and Edit denied: `log/lessons/2026-06-19-background-sub-agents-get-writebashedit-auto-denied-cannot-s.md`), `model: "haiku"` pinned on every one, 10 to 20 files each, no file in two agents. Each prompt carries `RaBbLE-Code-Style.md`, that agent's `--list` lines and the **agent rules** below.
2. `python3 spells/code-lint.py same RaBbLE-sCoRE`. Every file must be proven. A failure goes back to the agent or is reverted (`git -C ../RaBbLE-sCoRE checkout -- <file>`), never committed. `same` compares against `HEAD`, so commit each batch before the next.
3. Also read `git diff` for comments **removed or rewritten**: `same` passes those, and stripping a true comment breaks rule 3. `git -C ../RaBbLE-sCoRE diff | grep -E '^-' | grep -vE '^---'` should be empty or explained.
4. A Sonnet reviewer (`model: "sonnet"`) reads about 1 function in 10 and every new file header **against the code**, and lists comments that are untrue, vague or restate the name. Fix them. More than about 1 in 5 sampled untrue: redo the batch.
5. Tests (below). Then `python3 spells/code-lint.py ratchet RaBbLE-sCoRE` (the count must fall) and `python3 spells/rules-check.py RaBbLE-sCoRE`.
6. Commit sCoRE per batch: `transcribe ~ <organ> >> <what got documented> // %S<NNN>_DOCS%`. Commit `registry/code-lint.json` in the Grimoire. No AI attribution.

### Agent rules (paste into every Haiku prompt)

- Comments only. No code edits, no import changes, no reformatting, no moved blank lines inside code.
- Say what the function does, the **units** and range of its arguments, what it returns, and its limits. Never restate the name. Read the code and its callers before writing; if you cannot tell what is true, say so in your report and leave it.
- Never delete or rewrite an existing comment or docstring that is still true.
- **A `#` comment, not a docstring**, directly above the decorator, on any web route (`@router.get`, `@app.post`, `.websocket`), `@tool` or command decorator, and on any pydantic model: that text is published. Do not touch such docstrings that exist.
- In a module that uses `__doc__`, leave the module docstring as it is: `orchestra/cache_probe.py`, `fetch_benchmarks.py`, `ingest.py`, `probe.py`, `serve.py`; `server/tools/make_architect.py`, `make_entity.py`, `revoke_guests.py`.
- No em dashes. Spell RaBbLE, sCoRE, NeBuLA. Lines of 100 columns, 120 at most.
- A function that needs no comment (the name and signature say it all): do not pad it; report it, with the reason, as a candidate for `code-lint: ok, <reason>`.
- Report anything that looks like a bug or a duplicate of another function. Do not fix it.

A comment inside a function counts toward its 8 lines, so documenting an inner function can bring the outer one into the list. Rerun `--list` before the ratchet.

## Tests

Render runs `server/` on **Python 3.12**; the local `.venv` is 3.14. Build a throwaway 3.12 environment outside the repo:

```bash
cd ../RaBbLE-sCoRE
uv venv --python 3.12 "$SCRATCH/v312"
VIRTUAL_ENV="$SCRATCH/v312" uv pip install -r server/requirements.txt -r ui/requirements.txt pytest
skip=(); for f in tests/test_orchestra_{engine,entropy,events,remote,serve}.py tests/test_park.py tests/test_ui_*.py; do skip+=(--ignore=$f); done
"$SCRATCH/v312/bin/python" -m pytest tests -q -p no:cacheprovider "${skip[@]}"    # server side, 3.12
.venv/bin/python -m pytest tests -q -p no:cacheprovider                           # everything, 3.14
```

**Baseline on the untouched tree (S378, commit `0b14555`):**

| Run | Passed | Skipped | Failed |
|---|---|---|---|
| 3.12, server side | 535 | 32 | 1: `test_orchestra_config.py::test_backend_options_carry_the_config` (it imports `orchestra.events`) |
| 3.14 `.venv`, all | 672 | 45 | 1: `test_orchestra_events.py::test_models_event_marks_the_newest_of_each_family` (`claude_agent_sdk` is not in `.venv`) |

Both failures predate the pass: **do not fix them in a comment batch.** `orchestra` does not import on 3.12 at all (`orchestra/events.py:35`, zero-argument `super()` in a slots dataclass; blocker filed S378). `server/` does not import `orchestra`.

## Wards

| Ward | Check that breaks it | State |
|---|---|---|
| No documentation batch changed code | a D3 commit fails `code-lint.py same --base <sha>^ --head <sha> RaBbLE-sCoRE` | not checked |
| No true comment was stripped | a `-` line in the batch diff that removed a comment still true | not checked |
| Comments are true | the Sonnet sample finds more than about 1 in 5 untrue and the batch was committed anyway | not checked |
| Published text did not change | `same` reports a run-time docstring, and it was committed | not checked |
| sCoRE still runs on Render | a test passes in the baseline and fails after, on 3.12 or 3.14 | not checked |
| The count fell and is guarded | `jq '."RaBbLE-sCoRE".python' registry/code-lint.json` still reads 268 and 16 | not checked |

## Gotchas

- **sCoRE deploys from `genesis/0.1.x`**: moving the line redeploys Render. Test on 3.12 first, then `git push origin new-horizons:new-horizons new-horizons:genesis/0.1.x`. Local `genesis/0.1.x` branches lag the remote: `git fetch . new-horizons:genesis/0.1.x`.
- `same` fails any new file, so keep scratch files out of the repo.
- The shell is zsh: use arrays for lists of paths.
- Stage with `bash spells/mine.sh --paths <repo>` and check `git status`: it can miss files that sub-agents edited.
- Claim a session number first: `bash spells/session-number.sh claim code-docs-score-python`.

## After

Rerun the graph queries in plan B3 once sCoRE is done and note whether the answers improved. Write the handoff for sCoRE Rust (D3 order in plan part A) and move this one to `done/`.
