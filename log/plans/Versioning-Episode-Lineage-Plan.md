# Versioning: Episode lineage plan (S370)

Status (S372, 2026-11-29): **W1 and W4 built, D4 done; next W2.** Cold start: `log/handoffs/HANDOFF-S372-Versioning-W2-Release-Spell.md`. Earlier (S370): plan fully ruled (D1 to D8). Versions are three numbers, MAJOR reserved. Mark: "v0.1.x for the whole Collective as Ep1 Genesis". Nothing built. Evidence and the full audit: `/tmp/rabble-crew/versioning-audit.md` (not durable; the findings that matter are copied into section 1 below).

> **S376 (Mark, 2026-11-29):** the version is **Echo.Episode.Iteration**; Echo and Epoch are synonyms (replaces D1 below); the five-step ladder is retired; the position file is `registry/current.version.yml`; member READMEs are sourced in the Grimoire. W5 (docs) was done in S376. The live spec is `RaBbLE-Versioning.md`; this plan is the record of how it got there. `log/DECISIONS.md`, S376.

## Rulings (Mark, 2026-11-29)

- **Episodes return as lineage lines.** An Episode is a version line: Episode 1 Genesis is `0.1.x`, Episode 2 Exodus is `0.2.x`. What S318/S322 retired stays retired: no air date, no simultaneous air checklist, no Episode as a planning unit. Members still plan by milestone.
- **Branches:** `new-horizons` is the dev branch. Each Episode has a line branch, `genesis/0.1.x`, which carries the release candidates (`v0.1.1-rc.N`). Each release is squashed onto `main` and tagged there (`v0.1.1`). **`main` tracks the current stable point of the current Episode.**
- **The Exodus gate** opens when Mark is comfortable allowing fully public sign-ups. Genesis is used to build an invite-only audience first.
- **Remove contradictions from the live Grimoire; do not rewrite history.** Dated log entries, archives, handoffs and old tags stay as written.
- "Arc" was never Mark's word: Genesis and Exodus were Episode names from S30 (`735fe60`), and "arc" was coined in the S322 retirement sweep (`3df92f1`). It goes.
- **The Episode line is the Collective's number, not every member's.** Aether and NeBuLA carry it; every other member keeps its own semver, and the release record maps them (Pocket stays `0.1.4` and moves at its own pace).
- **The lab lane is `xperiment`** (each item an Xperiment); the repo stays RaBbLE-Xperimental.
- **The session number is claimed at session start**, so a number cannot be taken after the work. The commit hook is the backstop: it auto-claims at the first commit of any session that bypassed the start claim.
- **Deploys must not depend on Mark's laptop** (W8).
- Session isolation (feature branches per session) is a separate proposal, not part of this plan: `Session-Isolation-PROPOSAL.md`.

## 1. Why (audit findings that drive this)

- "Echo 1" has three live meanings: Genesis `0.1.0` (`RaBbLE-Versioning.md:90`), the first stable release after Exodus (`RaBbLE-Agent/RaBbLE-Roadmap.md:25,77`), an OS installer (`registry/epochs/current.epoch.yml:272`). "Echo 0, in progress" in `RaBbLE-Versioning.md:172` and the gist.
- Genesis is on `main` in Aether and NeBuLA only (`genesis` + `v0.1.0`). Grimoire, Collective root, OS, Pocket, ScRiBbLE and World cut `release/0.1.0` on 2026-11-11 and never merged it; sCoRE uses its `release/0.1.0` as Render's deploy branch (173 commits ahead of `main`, untagged).
- `v0.1.1-rc.1` is tagged on `new-horizons` with `0.1.1-rc.1` committed to `package.json` (Aether `d77ce27`, NeBuLA `025415d`).
- `registry/releases/` has never existed; `version_collective: "v0.0.0"` was only ever PROPOSED.
- `spells/publish-rc.sh` cuts `rc/v*` branches with five-slot examples.
- sCoRE's `VERSION` file exists only on `release/0.1.0`, and it reads `0.1.1-dev`: the `-dev` marker is committed, which `RaBbLE-Versioning.md:46` forbids; `new-horizons` has no `VERSION` at all.
- Sessions: 14 numbers have no entry (S28, S47, S133 to S137, S202, S282, S293, S305, S342, S344, S349); 28 numbers have 2 to 8 headings; 27 of 78 recorded sessions never claimed. Cause: `spells/end-session.sh:168-175` infers the number from the newest log heading when none was claimed. (This session claimed S370; S369 was taken between the audit and the claim, which is the problem in miniature.)

## 2. The vocabulary (to replace `RaBbLE-Versioning.md` sections 1, 5, 8, 9)

| Word | Means | Named |
|---|---|---|
| **Epoch** | the era; member MAJOR. Epoch 0 ends at the first closed loop (`current.epoch.yml` `exit_condition`, unchanged) | Epoch 0 = `0.x` |
| **Episode** | a lineage line of Collective releases; the Collective MINOR. Episode N = `0.N.x`. Opened by Mark at a gate he names | Genesis = Episode 1 = `0.1.x`; Exodus = Episode 2 = `0.2.x` |
| **Release** | a tagged version on `main`. A bare `vX.Y.Z` means the **Collective** release; its record `registry/releases/vX.Y.Z.yml` lists every member's version and commit | `v0.1.1` |
| **Member version** | the member's own semver, independent of the Episode (except the lockstep pair). Always written with the member name | `Pocket 0.1.4` |
| **Release candidate** | `vX.Y.Z-rc.N`, tagged on the Episode branch | `v0.1.1-rc.1` |
| **Event** | a commit | sha |
| **Lane** | `product` or `xperiment`; a tag on members and roadmap items, never a number. Xperiments are never in a release record | |

Aether and NeBuLA are the **lockstep pair**: their version always equals the Collective release number. Every other member's version only has to appear in the record; it never has to match.

```
Epoch 0 (0.x)                                  exit: first closed loop
 ├─ Episode 1 · Genesis  (0.1.x)   audience: invite      branch genesis/0.1.x
 │    v0.1.0  { Aether 0.1.0, NeBuLA 0.1.0, … }
 │    v0.1.1  { Aether 0.1.1, NeBuLA 0.1.1, Pocket 0.1.4, sCoRE 0.1.z, … }
 │       gate to Exodus: Mark comfortable with public sign-ups
 └─ Episode 2 · Exodus   (0.2.x)   audience: public      branch exodus/0.2.x
xperiment lane: RaBbLE-Xperimental  (no records; BaBbLE, Chrysalis never released)
```

Exodus reconciled: "observation, memory, the first closed loop" is the Epoch 0 exit, not the Exodus gate, so the `arc_next` comment goes. Resend email, the portal UI/UX and E2E encryption are what make public sign-ups comfortable, so they are Genesis-line work.

## 3. Branch flow (to replace `RaBbLE-Versioning.md` section 3)

| Branch | Role |
|---|---|
| `new-horizons` | dev, every member. All daily work. Builds stamp `-dev+sha` (not committed) |
| `genesis/0.1.x` | the Episode line, in every releasing repo. **Both the rc tags (`v0.1.z-rc.N`) and the version tags (`v0.1.z`) live here**; the version file is set here. sCoRE's Render service deploys from it (D4) |
| `main` | the current stable point: one squashed commit per release whose tree equals the `v0.1.z` tag. World `main` deploys prod |

A release: bring work into `genesis/0.1.x` (below) · set the version · tag `v0.1.z-rc.N` and publish the rc · when Mark signs (an Echo, in lore): tag `v0.1.z` on `genesis/0.1.x`, squash that tree onto `main` (the commit message names the tag), write the record · `git merge -s ours origin/main` into `genesis/0.1.x` and `new-horizons` so histories stay joined. The tag sits on the Episode branch so `rc.1`, `rc.2` and the release are one continuous line and `git describe` works; `main` is checked to match it (W2). Aether's and NeBuLA's existing `v0.1.0` tags on `main` stay where they are (history).

**How work reaches the Episode branch (upstream first, from the Linux stable trees):**
- **While the Episode is current** (Genesis now): `new-horizons` is merged into `genesis/0.1.x` for each rc.
- **Once the next Episode opens** (Exodus, at Mark's public sign-up gate): `exodus/0.2.x` is cut from `new-horizons`, and `genesis/0.1.x` becomes a stable line. It takes **fixes only, and only fixes already on `new-horizons`**, cherry-picked with `git cherry-pick -x` so each carries the upstream sha. A fix is never made on the old line alone, so it cannot vanish from the next Episode. Each batch ships as the next PATCH. `genesis/0.1.x` stays until Mark closes it (Linux keeps one line a year as long-term; Mark picks which Episodes live on).

## 4. Work, in order

- **W1 Branches (no history rewrite). DONE S372:** `genesis/0.1.x` is on origin in all nine repos, `release/0.1.0` pruned, Render switched; World `main` was also squashed to two commits (Mark's call, backup tag kept). Every releasing repo gets `genesis/0.1.x` (D3). Aether, NeBuLA: at their `v0.1.1-rc.1` commits (they already have `v0.1.0` on `main`). The others: at the tip of `release/0.1.0`, then stabilised to `v0.1.0` and squashed onto `main`, so Genesis `v0.1.0` exists in every repo. The branch is named for the Collective Episode in every member, whatever the member's own version. `release/0.1.0` is deleted only once `genesis/0.1.x` contains it, so no commit is lost; sCoRE's Render switch is D4.
- **W2 Release spell.** `spells/release.sh` replaces `publish-rc.sh` (rc on the Episode branch, CDN publish) and implements `seal-episode.sh` (the name is correct again): squash, tag, record, merge back. Retire `publish-rc.sh` to a pointer.
- **W3 Records.** `registry/releases/v0.1.0.yml` from what is live (D3), then `v0.1.1.yml` at the release, `audience: invite`.
- **W4 Sessions. BUILT S372** (launcher claim is not possible, see the handoff). Append-only `log/sessions.jsonl` (`n, sid, topic, repos, version_at_start, version_released_in`; commits come from the existing post-commit hook). **Claim at session start:** `session-start.sh` claims the number itself (today it only registers scope; S370 lost S369 in the gap between the two), and the `rabble` launcher (`RaBbLE-sCoRE/scripts/rabble`) calls it before the first prompt. Delete the inference in `end-session.sh:168-175`. A `prepare-commit-msg` hook adds `Session: SNNN`; for an unclaimed agent session it claims the number itself at the first commit (D7). Mark's hand commits are never touched. `release.sh` stamps `version_released_in`.
- **W5 Docs, contradictions only.** `RaBbLE-Versioning.md` and its gist, `current.epoch.yml` (`arc*` becomes `episode*`, `version_collective` removed, OS and TaskViSoR "Echo 1" lines), `RaBbLE-Roadmap.md`, `RaBbLE-Post-EP1-Roadmap.md` header, member roadmaps' five-slot version lines. Each changed term gets a dated "superseded S370" note, not a silent rewrite. `spells/rules-check.py` (doors check) still flags `Episode 1` as retired (S322); it must allow Episode as a version line and flag `arc`, `Echo 0`, `version_collective` instead. Archives, logs and handoffs are not touched. The doors (`AGENT.md` Current State) are fixed in the same commit as the doc that makes them wrong (rule 5), after Mark approves the wording.
- **W6 Archive.** At `v0.1.1`: sessions up to the `v0.1.0` cut move to `log/archive/genesis/v0.1.0.md` (S1 to the cut), monthly files become pointers, the 14 gaps become `gap` records and the 28 duplicates `alias` records in `sessions.jsonl`; tag `archive/genesis-v0.1.0`.
- **W7 MCP (after its three deploy gates, `Collective-MCP-Plan.md:32-38`).** Read-only resources `version/current`, `episode/current`, `roadmap/<lane>`, `session/<n>`, and tool `release_contents(version)`. No claim over MCP until slice 3.

- **W8 Deploys off the laptop.** Every deploy runs in GitHub Actions from a tag or a button, with secrets in GitHub, so a phone can ship. Today:

  | Target | Today | Needs the laptop |
  |---|---|---|
  | World, ScRiBbLE, sCoRE proxy Worker, Xperimental, Chrysalis | Actions on push or tag | no |
  | sCoRE server | Render redeploys on push to its branch | no |
  | Aether, NeBuLA CDN | Actions, `workflow_dispatch` only. Made manual in S324 because a deploy from a clean checkout replaces the Worker's `dist/` and deletes every older versioned CDN path, the rc paths prod loads included (`SESSION-LOG.md`, S324 entry) | no, but someone presses run |
  | Pocket firmware to R2 | `RaBbLE-Pocket/ops/release-firmware.py`, local; no `.github/` | **yes** |
  | Pocket web companion Worker, R2 buckets, secrets | `wrangler deploy` by hand | **yes** |
  | `spells/cast-cdn.sh`, `publish-cdn.sh`, `cloudflare-ctl.sh` | local wrangler | **yes** |

  Steps: Aether and NeBuLA deploy on `v*-rc.*` and `v*` tags, **after** the S324 hazard is fixed: CI must add the new version's path without dropping the old ones (for example versioned bundles kept in R2 and served by the Worker, or CI restoring every published version before deploying). Proposal in the W8 build, Mark picks; a Pocket workflow builds the ESP-IDF firmware in a container and uploads to the private R2 bucket (D8); a companion Worker workflow; the CDN spells become thin wrappers that trigger the workflow (`gh workflow run`) instead of deploying locally. R2 buckets and secrets are created once and recorded in `log/plans/Subdomain-Registry-and-Maintenance.md`.

## Open for Mark (my default in brackets)

- **D1 Echo: ruled (Mark, S370).** Kept, with no meaning assigned now: reserved as a future versioning word, possibly the first release at `1.x.x`. Note for that ruling: `RaBbLE-Versioning.md:39` already reserves `1.0.0` for leaving Epoch 0, so Echo and Epoch 1 would name the same moment unless Echo is given a different job.
- **D2 Evolution: ruled (Mark, S370).** Retired from versioning; the five-step ladder is too much for now. Evolution is kept as a lore word for individuated entity work in RaBbLE-Xperimental, not a version step.
- **D3 Genesis everywhere: ruled (Mark, S370).** Every repo gets a `genesis/0.1.x` branch, and the work is to land `v0.1.0` on `main` across the whole Collective. Aether and NeBuLA already have it; the other seven land theirs from `genesis/0.1.x`.
- **D4 sCoRE deploy: ruled (Mark, S370).** Render tracks `genesis/0.1.x`.
- **D5 Grimoire and Collective root: ruled yes (Mark, S370).** Both get `genesis/0.1.x`, release tags, and a place in the records.
- **D6 Xperiment lane: ruled (Mark, S370).** Prototype work lives in RaBbLE-Xperimental (no `/lab/*` in World). BaBbLE and Chrysalis are not released at all, so need no lane.
- **D7 Unclaimed agent commits: ruled auto-claim (Mark, S370).** The `prepare-commit-msg` hook claims the next number itself, atomically, at the session's first commit and prints it; it never warns-only and never refuses. Plain-terminal commits are untouched.
- **D8 Pocket firmware in CI: ruled go (Mark, S370).** Build in GitHub Actions on the private repo; publish only to R2 for the flash install, while Mark sorts out the public firmware release (B-24, B-27).

## Wards

| Ward | Check that breaks it | State |
|---|---|---|
| No commit is lost moving to Episode branches | for each repo, `git rev-list release/0.1.0 ^genesis/0.1.x` is non-empty before the old branch is deleted | holds (0 in all nine, S372) |
| Every `main` head is a released version with a record | `main`'s tree differs from the newest `v*` tag on the Episode branch (`git diff --quiet origin/main v0.1.z` fails), or `registry/releases/<tag>.yml` is missing | not checked |
| Upstream first holds on closed-to-features lines | a commit on `genesis/0.1.x` after Exodus opens with no `(cherry picked from commit …)` line pointing at a `new-horizons` sha | not checked |
| No live doc contradicts the vocabulary | grep live docs (not `log/archive`, `log/episodes`, `*/done/`) for `Echo 0`, `Echo 1` as a gate, `version_collective`, `v0.0.0.`, `arc_next`, `rc/v` | not checked |
| History is not rewritten | `git diff` over `log/archive/`, dated `SESSION-LOG.md` entries and `log/handoffs/` is empty except the W6 move, and the session heading count is unchanged (403 refs, 354 numbers) | not checked |
| Every session after this plan lands claims before its first commit | `sessions.jsonl`: a `commit` for `n` with no earlier `claim` | not checked |
| No member version is forced by the Episode (except the pair) | a release record where a non-pair member's version changed with no commit in that member | not checked |
| Nothing deploys only from the laptop | any deploy target in W8 with no workflow, or a CDN spell that still calls `wrangler deploy` directly | not checked |
| A CI deploy never deletes a published CDN version | after a tag deploy, fetch every earlier `v*` path listed in `registry/releases/`; any non-200 breaks it | not checked |
