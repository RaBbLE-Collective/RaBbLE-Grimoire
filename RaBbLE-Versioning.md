# RaBbLE-Versioning.md — Echo.Episode.Iteration, lines and releases

```
harmonize ~ grimoire >> Echo.Episode.Iteration, the Episode is the release unit, three lines per repo // %VERSIONING_S376%
```

One shared language for "where are we" and one rule for "what code is running". Kept simple on purpose, so versioning does not get in the way of the work.

> **Changed S376 (Mark, 2026-11-29):** the version is **Echo.Episode.Iteration**. The Episode is the release unit again; Echo (synonym: Epoch) is the next big step. The five-step ladder (Event, Release, Echo, Evolution, Epoch) is retired. The position file is `registry/current.version.yml` (was `registry/epochs/current.epoch.yml`, door-check: ok). Member READMEs are sourced in the Grimoire.
> **Changed S370:** Episodes returned as version lines; `genesis/0.1.x` is the Episode branch; the Exodus gate is public sign-ups. Plan and rulings D1 to D8: `log/plans/Versioning-Episode-Lineage-Plan.md`.
> **Earlier:** S322 retired Episodes as a planning unit with an air date (that stays retired); S323/S324 moved every member to semver and made Genesis the origin. Dated log entries keep the words of their day.

---

## 1. The version: Echo.Episode.Iteration

A version is three numbers, `MAJOR.MINOR.PATCH`, which is standard semver, so npm and Cargo read it as is.

| Slot | Name | Moves when | Now |
|---|---|---|---|
| MAJOR | **Echo** (synonym: **Epoch**) | the next big step: the Collective leaves an era. **The gate to Echo 1 is the first closed loop**: with the laptop offline, RaBbLE observes something, stores it, recalls it and expresses it (ruled S376; `registry/current.version.yml`, `exit_condition`) | `0` (Foundation), for a while |
| MINOR | **Episode** | Mark opens a new Episode at a gate he names. The Episode is the **release unit** | `1` (Genesis) |
| PATCH | **Iteration** | each release inside an Episode: new work, fixes, docs | `0.1.1` |

Allowed extras, both standard semver:

- **Release candidate:** `v0.1.2-rc.1`. Sorts before `v0.1.2`.
- **Build metadata:** `0.1.2-dev+4caa7d3`. A build that tracks `new-horizons` stamps itself `-dev+sha` at build or run time (planned, S324; not built yet). The marker is never committed to a version file.

Between releases the work is commits, named by sha. They carry no number.

**Echo and Epoch are synonyms** (Mark, S376). Either word is correct; the field in the registry is `echo`.

**Reading older plans.** Under the retired ladder, "Echo 1" named the First Stable horizon and "Echo 2" Community Ignition, both inside today's Echo 0. Plans written before S376 still use those labels for horizons. Read them as later stages of Echo 0, not as `1.0.0` or `2.0.0`; Echo 1 (Epoch 1) now means leaving Echo 0: its gate is the first closed loop (ruled S376); Sovereignty is a goal on the horizon, not a gate. Rename a label when you next work on that plan.

---

## 2. The Episodes

| Episode | Version line | Audience | Line branch | State |
|---|---|---|---|---|
| **1 · Genesis** | `0.1.x` | invite-only, gated preview | `genesis/0.1.x` | current; published across the Collective |
| **2 · Exodus** | `0.2.x` | public: the first public beta | `exodus/0.2.x` (cut when it opens) | next |

- **The Exodus gate** opens when Mark is comfortable allowing fully public sign-ups (S370). Genesis builds an invite-only audience first. What makes public sign-ups comfortable (account email, the portal, encryption) is Genesis work.
- Later Episodes are named as the work reaches them (Covenant, Wilderness, Promised Land are the lore candidates). The names are intentional lore: do not neutralise them, do not schedule against them.
- What S322 retired stays retired: no air date, no simultaneous air checklist, no Episode as a planning unit. Members plan by **milestone**, one each, in `registry/current.version.yml` under `focus:`.

---

## 3. Whose number is it

- A bare `vX.Y.Z` means the **Collective release**. Its record is `registry/releases/vX.Y.Z.yml` (section 5).
- **Aether and NeBuLA are the lockstep pair:** their version always equals the Collective release number.
- **Every other member keeps its own semver** inside the Episode, written with the member name (`Pocket 0.1.4`). It only has to appear in the release record; it never has to match.
- One source per member: its native manifest (`package.json`, ESP-IDF `version.txt`, OS `rabble_os_version`), or a one-line `VERSION` file at the root where there is none or several. Other places read it; nothing else states it.
- Every build can say what it is at runtime, version plus sha: sCoRE on `/health`, NeBuLA and Aether in the bundle header, Pocket in firmware info, the OS in `os-release`.
- Git tags are `v` + the version. CDN paths use the same string. `registry/manifests/*.yml` mirror the released version; they are not the source.
- Tags from older schemes (`v0.0.0.0.*`, `echo-1.0` to `echo-3.0`, `genesis`, CDN `v0.0.0.1-rc.*`) stay as history and are never reused.

---

## 4. Three lines per repo

Every releasing repo has the same three branches, and each line is kept coherent with the same line in the other repos.

| Branch | Role | Promise across the Collective |
|---|---|---|
| `main` | the current stable point of the current Episode: one squashed commit per release, its tree equal to the `vX.Y.Z` tag. World `main` deploys production | **the mains work together** |
| `genesis/0.1.x` | the Episode line. Release candidates (`v0.1.z-rc.N`) and version tags (`v0.1.z`) live here; the version file is set here. sCoRE's Render service deploys from it | **the Genesis lines are coherent** |
| `new-horizons` | dev, every member, all daily work | **no guarantee**; it tries to stay coherent |

**A release, step by step** (`spells/release.sh`, dry run until `--go`):

1. `release.sh rc <member> <version>`: merge `new-horizons` into `genesis/0.1.x`, set the version file, tag `vX-rc.N`, push. An rc tag deploys the CDN rc for Aether and NeBuLA.
2. When Mark signs it, write or extend `registry/releases/vX.Y.Z.yml`.
3. `release.sh seal <member> <version>`: tag `vX.Y.Z` on `genesis/0.1.x`, squash that tree onto `main` as one commit (a fast-forward, never a force push), then `git merge -s ours origin/main` into `genesis/0.1.x` and `new-horizons` so the histories stay joined.
4. `release.sh check <member> <version>`: `main`'s tree equals the tag, and the record lists the member.

Aether's and NeBuLA's first `v0.1.0` tags sit on `main` (made before the Episode line existed); they stay there as history.

**How work reaches the Episode line:**

- **While the Episode is current** (Genesis now): `new-horizons` is merged into `genesis/0.1.x` for each rc.
- **Once the next Episode opens:** `exodus/0.2.x` is cut from `new-horizons`, and `genesis/0.1.x` takes fixes only, and only fixes already on `new-horizons`, cherry-picked with `git cherry-pick -x`. A fix is never made on an old line alone, so it cannot vanish from the next Episode. Mark decides how long an old line lives.

RaBbLE-Chrysalis (the archive), RaBbLE-BaBbLE (intake) and RaBbLE-Xperimental (the `xperiment` lane) are not released and have no Episode line.

---

## 5. The release record

`registry/releases/vX.Y.Z.yml` writes down the claim "these member versions were run together and work", so it can be checked later and returned to.

```yaml
# registry/releases/v0.1.1.yml
name: v0.1.1
episode: genesis
line: genesis/0.1.x
date: 2026-11-29
verified_by: Mark
audience: invite
members:
  RaBbLE-Aether:  { version: 0.1.1, commit: 0a9503a }
  RaBbLE-sCoRE:   { version: 0.1.1, commit: b486fbd }
```

- **What is running:** compare a service's reported version and sha with the record.
- **A way back:** check out every member at the recorded commits.
- **Compatibility:** versions in the same record are known to work together; anything else is untested together.

A member that releases a new Iteration joins the record of the Collective release it ships in. A human signs a release, not CI.

---

## 6. What keeps members coherent

Contracts, not calendars.

| Contract | Pinned where |
|---|---|
| sCoRE API and engine protocol version | sCoRE, and each client's config |
| Aether and NeBuLA bundle versions World loads | `RaBbLE-World/world/js/RaBbLE-config.js` |
| The entity (body, moves, palette tokens) | `registry/entity/` |
| Palette | `registry/palette/`, carried by `spells/palette.py` |

A contract may break **only at an Episode boundary**, with a migration note. Inside an Episode, contracts stay compatible.

Branch alignment: members with `release_track: lockstep` in their manifest work on `active_branch` in `registry/current.version.yml`, and `spells/status.sh` flags any that are not; `independent` members are exempt.

---

## 7. Docs and READMEs

- Every doc lives in the Grimoire (rule 5). **Member READMEs are sourced here too** (S376): `RaBbLE-<Member>/README.md` in the Grimoire is the source, next to the member's README art in `RaBbLE-<Member>/assets/`. `spells/readmes.sh` copies the source into each member; the member's `README.md` is a copy GitHub can show, never edited by hand.
- A release carries its READMEs: the README a member shows on `main` is the one sourced in the Grimoire at that release.

---

## 8. Current position

```
Echo 0 · Foundation                      exit: the first closed loop
 └─ Episode 1 · Genesis (0.1.x)          audience: invite        line: genesis/0.1.x
      v0.1.0  { Collective, Grimoire, OS, Pocket, ScRiBbLE 0.1.0 }
      v0.1.1  { Aether, NeBuLA, World, sCoRE 0.1.1 }
      gate to Exodus: Mark comfortable with public sign-ups
```

Authoritative position and per-member milestones: `registry/current.version.yml`. Release records: `registry/releases/`.

---

## 9. Impulse vocabulary

| Verb | Usually means |
|---|---|
| `spark`, `ingest`, `mend`, `transcribe`, `harmonize` | a commit |
| `crystallize` | a release sealed |
| `evolve` | an Episode or an Echo opened |
