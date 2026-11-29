# HANDOFF S372: Versioning, W2 release spell next

```
transcribe ~ grimoire >> cold start for W2 release.sh, the Genesis squash of the other mains, and the hosting-privacy decision // %S372_HANDOFF%
```

> **Written:** S372, 2026-11-29. **For:** a fresh agent session working for Mark.
> **Source of truth:** `log/plans/Versioning-Episode-Lineage-Plan.md` (W1 to W8, D1 to D8, Wards). This file says where the plan stands; the plan says what to build.

## State

**Done this session (all pushed to `new-horizons`; nothing else is unpushed except BaBbLE, which has no `origin`):**

- **W1.** `genesis/0.1.x` exists on origin in the nine releasing repos (Collective root, Grimoire, Aether, NeBuLA, OS, Pocket, sCoRE, ScRiBbLE, World). Aether and NeBuLA were cut at `v0.1.1-rc.1`, the rest at the old `release/0.1.0` tip. `release/0.1.0` is deleted locally and on origin everywhere (ward checked first: 0 commits lost in each).
- **D4.** Render tracks `genesis/0.1.x` (set with `spells/render-ctl.sh branch genesis/0.1.x`, then a deploy). Live health was OK after.
- **W4.** `session-start.sh` claims the S-number; `end-session.sh` claims one instead of guessing; `spells/hooks/prepare-commit-msg` stamps `Session: SNNN` (auto-claims at an agent's first commit, never touches a plain terminal), installed in all 12 repos; every claim appends to `log/sessions.jsonl`. Not done: the `rabble` launcher claim (it cannot: the session id comes from the agent process, which does not exist yet when the launcher runs). The auto-claim-at-first-commit path was not exercised end to end.
- **World `main`** is two commits: the original stub `e7bcca7` and `c28e529`, "Genesis 0.1.0", whose tree equals `genesis/0.1.x`, tagged `v0.1.0`. The old 160-commit main is the tag `backup/world-main-pre-genesis-S372`. `new-horizons` and `genesis/0.1.x` had `origin/main` merged in with `-s ours` (trees unchanged). The force-push redeployed prod; `joinrabble.world` returned 200 with the `v0.1.0` CDN pins.
- **READMEs.** All nine member READMEs cut to overview, Human and Agent quickstart, doc map; sections they shed live verbatim in `RaBbLE-<Member>-Reference.md` in the Grimoire (listed in `INDEX.md`, marked "not re-audited"). "License" is American in every README. The sCoRE README is the style pilot (first person, recursive acronym, two badges); **Mark: "okay readme for v0.1.0 atm"**, docs are links to the Grimoire, keep sCoRE vague about deployment.
- **sCoRE Worker** (`cf-proxy.js`) now serves `/badge/live.svg` (cyan LIVE, magenta DOWN, text reversed) and `/badge/version.svg` (violet), probing `/health` with an 8 s timeout, cached 5 minutes. Colours come from `RaBbLE-sCoRE/badge-colours.generated.js`, written by a new emitter in `spells/aether_native.py` (rule 2). Tests: `node --test tests/cf-proxy.test.mjs` (10 pass). Deployed by the repo's own `deploy-proxy.yml`.

**Not done / open:**

- sCoRE `0.1.1-dev` is live: `VERSION` is committed with `-dev` on `genesis/0.1.x` (B-48).
- Hosting detail is public in git (B-47): Render origin hostname in about 35 places in the public Grimoire (including `RaBbLE-Pocket/RaBbLE-Pocket-Getting-Started.md:110`), a machine and boot ID in `RaBbLE-sCoRE/tasks/done/TASK-0003-execution-result.md`, wrangler configs in a dozen files, and `RaBbLE-sCoRE/neon.ts` (stock scaffold, no IDs, unreferenced; says a Neon database backs accounts). No secrets or Cloudflare IDs were found.
- The other `main` branches are not squashed: Grimoire, OS, Pocket, ScRiBbLE have 1 commit; Aether, NeBuLA, sCoRE, Collective root have 3 (Aether and NeBuLA already have `v0.1.0` there).
- READMEs link `blob/main` in the Grimoire; the new Reference docs 404 until the Grimoire has its Genesis squash on `main`.

## The job

1. **Ask Mark the hosting question first (B-47).** Options he was given: (1) a private deploy repo for wrangler configs, `render.reference.yaml`, hosting docs and the Subdomain Registry, checked out by CI with a deploy key (recommended); (2) lock the origin with a secret header from the Worker so a leaked hostname is harmless (Pocket talks to the origin directly and would need the header or the proxy); (3) `git filter-repo` over the public repos, only after 1 and 2. Architecture is his (rule 9).
2. **W2: `spells/release.sh`** replacing `publish-rc.sh`: rc on the Episode branch, then squash onto `main`, tag, record, `merge -s ours` back. Stamp `VERSION` at release time (closes B-48 once Mark rules the number) and append `{"n":..,"released_in":..}` lines to `log/sessions.jsonl`. World's two-commit `main` is the model for what the spell produces.
3. **W3: `registry/releases/v0.1.0.yml`** from what is live, then the Genesis squash for the other seven mains (same shape as World: initial commit plus one `Genesis 0.1.0` commit tagged `v0.1.0`). Mark chose a force-push with a backup tag for World; ask before repeating it elsewhere.
4. **W5 docs, contradictions only, after Mark approves door wording.** Still wrong: `RaBbLE-Versioning.md` and the doors (`AGENT.md` Current State, branch sections) mention `release/X.Y.Z`.
5. **Restyle the other READMEs in the sCoRE pilot style only when Mark asks.** Draft one, get his read first.

## Wards

| Ward | Check that breaks it | State |
|---|---|---|
| No commit is lost moving to Episode branches | `git rev-list origin/release/0.1.0 ^origin/genesis/0.1.x` non-empty before delete | holds (0 in all nine, S372) |
| Every `main` head is a released version with a record | `git diff --quiet origin/main v0.1.z` fails, or `registry/releases/<tag>.yml` missing | broken: World's tree matches, no record exists; the other eight mains are not squashed |
| History is not rewritten | `git diff` over `log/archive/`, dated SESSION-LOG entries, `log/handoffs/` | holds except the deliberate World `main` rewrite (backed up, Mark chose it) |
| Every session after this plan lands claims before its first commit | `sessions.jsonl`: a `commit` with no earlier `claim` | not checked (the hook is built; the first-commit auto-claim is untested) |
| No live doc contradicts the vocabulary | grep live docs for `Echo 0`, `version_collective`, `arc_next`, `rc/v`, `release/X.Y.Z` | not checked |
| Nothing deploys only from the laptop | any W8 target with no workflow | not checked (sCoRE Worker and World deploy from CI; Pocket firmware and the Aether and NeBuLA CDN still need a human) |
| A CI deploy never deletes a published CDN version | fetch every earlier `v*` path after a tag deploy | not checked |
| The sCoRE badges tell the truth | stop the origin (or point `UPSTREAM` at a dead host in a test) and fetch `/badge/live.svg`: it must be magenta DOWN | holds in unit tests; not tried against a real outage |

## Gotchas

- World `main` deploys prod on any push **and** on a `v*` tag: a force-push plus tag is two deploys.
- `mine.sh --paths` did not list `end-session.sh` or `session-start.sh` as mine though they were edited this session; stage by name until that is looked at.
- Importing `spells/palette.py` runs its check; to write one generated file call `aether_native.emitters(...)` directly (see how `badge-colours.generated.js` was written) and avoid a full `palette.py apply`, which also calls cargo.
- Pocket's repo is private: its README links need a signed-in viewer.
- Chrysalis README still has about 30 em dashes (rule 7) and RaBbLE-Xperimental has no README; both were left for Mark.
- The `rabble` launcher claim is impossible from the launcher; do not retry it there.

## After this

W6 archive, W7 MCP, W8 deploys off the laptop: `log/plans/Versioning-Episode-Lineage-Plan.md` sections 4 and "Open for Mark".
