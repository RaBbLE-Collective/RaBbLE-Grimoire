#!/usr/bin/env bash
# =============================================================================
# spells/release.sh: cut a release candidate, or seal a release, for one member.
#
# Replaces publish-rc.sh and does the job seal-episode.sh only promised.
# Plan: log/plans/Versioning-Episode-Lineage-Plan.md (W2, section 3).
#
# Branch model (all in the member's own repo):
#   new-horizons    dev, all daily work
#   genesis/0.1.x   the Episode line; rc tags (v0.1.z-rc.N) AND the version tag
#                   (v0.1.z) live here; the version file is set here
#   main            one squashed commit per release, tree equal to the v0.1.z tag
#
# Verbs:
#   rc    <member> <version>   merge new-horizons into the Episode branch, stamp the
#                              version file, tag vX-rc.N, push branch and tag
#                              (the tag push is what deploys an rc to the CDN)
#   seal  <member> <version>   tag vX on the Episode branch, squash that tree onto
#                              main as one commit (parent = origin/main, so the push
#                              is a fast-forward, never a force), then join the
#                              histories back with `merge -s ours`; append
#                              {"n":..,"released_in":..} lines to log/sessions.jsonl
#   check <member> <version>   the ward: main's tree equals the vX tag, the README
#                              at the tag equals its Grimoire source (S376), and
#                              a record in registry/releases/ lists the member at vX
#
# Safety: every verb is a DRY RUN until you add --go. seal refuses unless the
# a release record in registry/releases/ lists the member at that version (ward:
# every main head is a released version with a record). Nothing here ever
# force-pushes. A World push to main or a v* tag deploys prod: that is two deploys
# in a seal (main, then tag), by design of World's workflow.
#
# <member>: a name such as World, Aether, sCoRE; or `collective` (the root) or
# `grimoire`. Version is MAJOR.MINOR.PATCH, with or without a leading v.
# Options: --go (act), --line <branch> (override the Episode branch; the default
# is genesis/0.MINOR.x only for MINOR 1, any other minor needs --line).
#
# Examples:
#   bash spells/release.sh rc   Aether 0.1.1            # preview
#   bash spells/release.sh rc   Aether 0.1.1 --go
#   bash spells/release.sh seal World 0.1.1 --go
#   bash spells/release.sh check Pocket 0.1.0
#
# spark ~ grimoire >> release.sh: rc, seal and check on the Episode lineage // %S373_RELEASE%
# =============================================================================

set -euo pipefail

SPELLS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GRIMOIRE="$(cd "$SPELLS_DIR/.." && pwd)"
COLLECTIVE_ROOT="$(cd "$GRIMOIRE/.." && pwd)"
SESSIONS_LOG="$GRIMOIRE/log/sessions.jsonl"
RECORDS_DIR="$GRIMOIRE/registry/releases"
DEV_BRANCH="new-horizons"
MAIN_BRANCH="main"

say()  { echo "  · $*"; }
ok()   { echo "  ✓ $*"; }
die()  { echo "  ✗ $*" >&2; exit 1; }

usage() {
  sed -n '3,/^# ====/p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//' | head -n -1
  exit "${1:-0}"
}

# ── Arguments ────────────────────────────────────────────────────────────────
VERB="${1:-}"
MEMBER="${2:-}"
VERSION="${3:-}"
shift $(( $# < 3 ? $# : 3 )) || true

GO=false
LINE=""
while [ $# -gt 0 ]; do
  case "$1" in
    --go)   GO=true ;;
    --line) LINE="${2:-}"; shift ;;
    -h|--help) usage 0 ;;
    *) die "unknown option: $1" ;;
  esac
  shift
done

case "$VERB" in
  rc|seal|check) ;;
  -h|--help|"") usage 0 ;;
  *) die "unknown verb: $VERB (rc, seal or check)" ;;
esac
[ -n "$MEMBER" ] && [ -n "$VERSION" ] || usage 1

VERSION="${VERSION#v}"
[[ "$VERSION" =~ ^([0-9]+)\.([0-9]+)\.([0-9]+)$ ]] || die "version must be MAJOR.MINOR.PATCH, got: $VERSION"
MINOR="${BASH_REMATCH[2]}"
TAG="v${VERSION}"

# The Episode line is named for the Collective Episode, not the member's own
# version. Only Genesis (MINOR 1) is known; later Episodes must say their line.
if [ -z "$LINE" ]; then
  [ "$MINOR" = "1" ] || die "no default Episode line for minor $MINOR: pass --line <branch>"
  LINE="genesis/0.1.x"
fi

# ── Member to repo path ──────────────────────────────────────────────────────
case "$(echo "$MEMBER" | tr '[:upper:]' '[:lower:]')" in
  collective|root) REPO="$COLLECTIVE_ROOT"; MEMBER_KEY="RaBbLE-Collective" ;;
  grimoire)        REPO="$GRIMOIRE";        MEMBER_KEY="RaBbLE-Grimoire" ;;
  *)
    NAME="${MEMBER#RaBbLE-}"
    REPO="$COLLECTIVE_ROOT/RaBbLE-$NAME"
    MEMBER_KEY="RaBbLE-$NAME"
    ;;
esac
[ -d "$REPO/.git" ] || die "not a git repo: $REPO"
# The release record that lists this member at this version (ruled S376: a member's
# Iteration joins the record of the Collective release it ships in, so Grimoire 0.1.2
# can sit in v0.1.1.yml). A line matches when it names the member and its version:
#   RaBbLE-Grimoire: { version: 0.1.2, commit: ... }
# Empty when no record lists it. The newest matching record wins.
find_record() {
  local record_path
  for record_path in $(ls -1 "$RECORDS_DIR"/v*.yml 2>/dev/null | sort -V -r); do
    if grep -qE "^[[:space:]]*${MEMBER_KEY}:[[:space:]]*\{[[:space:]]*version:[[:space:]]*${VERSION//./\\.}[[:space:]]*," "$record_path"; then
      echo "$record_path"
      return 0
    fi
  done
  echo ""
}
RECORD="$(find_record)"

git_in() { git -C "$REPO" "$@"; }

# Run a mutating step only under --go; otherwise print what would run.
act() {
  if $GO; then
    "$@"
  else
    echo "  [dry-run] $*"
  fi
}

# ── Version stamping ─────────────────────────────────────────────────────────
# Writes VERSION into the member's one source (RaBbLE-Versioning.md section 2):
# a one-line VERSION file if present, else package.json. Members whose version
# lives elsewhere (Pocket's ESP-IDF version.txt, the OS manifest) are stamped by
# hand: this refuses rather than guess.
stamp_version() {
  if [ -f "$REPO/VERSION" ]; then
    printf '%s\n' "$VERSION" > "$REPO/VERSION"
    echo "VERSION"
  elif [ -f "$REPO/package.json" ]; then
    (cd "$REPO" && npm version "$VERSION" --no-git-tag-version --allow-same-version >/dev/null)
    echo "package.json"
  else
    die "$MEMBER_KEY has no VERSION file or package.json: stamp its version by hand, commit it on $LINE, rerun"
  fi
}

# ── README source (S376: READMEs are sourced in the Grimoire) ─────────────────
# The source is RaBbLE-Grimoire/RaBbLE-<Name>/README.md; the member's README.md is
# a copy made by spells/readmes.sh. The Grimoire's own README is its own source.
readme_source() {
  if [ "$MEMBER_KEY" = "RaBbLE-Grimoire" ]; then
    echo ""
  else
    echo "$GRIMOIRE/$MEMBER_KEY/README.md"
  fi
}

# readme_in_step <file>: 0 when <file> equals the Grimoire source (or there is none to compare).
readme_in_step() {
  local source_path
  source_path="$(readme_source)"
  [ -z "$source_path" ] && return 0
  [ -f "$source_path" ] || return 0
  cmp -s "$source_path" "$1"
}

require_clean_tree() {
  [ -z "$(git_in status --porcelain)" ] || die "$MEMBER_KEY working tree is dirty: commit or stash first"
}

# ── check: the ward ──────────────────────────────────────────────────────────
do_check() {
  git_in fetch -q origin
  local status=0

  if git_in rev-parse -q --verify "refs/tags/$TAG" >/dev/null; then
    if git_in diff --quiet "origin/$MAIN_BRANCH" "$TAG"; then
      ok "origin/$MAIN_BRANCH tree equals $TAG"
    else
      echo "  ✗ origin/$MAIN_BRANCH tree differs from $TAG" >&2
      status=1
    fi
  else
    echo "  ✗ tag $TAG not found in $MEMBER_KEY" >&2
    status=1
  fi

  # README ward: the README released at TAG is the Grimoire source.
  local tagged_readme
  tagged_readme="$(mktemp)"
  if git_in show "$TAG:README.md" > "$tagged_readme" 2>/dev/null && readme_in_step "$tagged_readme"; then
    ok "README.md at $TAG equals its Grimoire source"
  else
    echo "  ✗ README.md at $TAG differs from its Grimoire source (spells/readmes.sh)" >&2
    status=1
  fi
  rm -f "$tagged_readme"

  if [ -n "$RECORD" ]; then
    ok "record ${RECORD#$GRIMOIRE/} lists $MEMBER_KEY $VERSION"
  else
    echo "  ✗ no record in registry/releases/ lists $MEMBER_KEY $VERSION" >&2
    status=1
  fi
  return "$status"
}

# ── rc ───────────────────────────────────────────────────────────────────────
do_rc() {
  require_clean_tree
  readme_in_step "$REPO/README.md" \
    || die "$MEMBER_KEY README.md differs from its Grimoire source: bash spells/readmes.sh sync --go, commit on $DEV_BRANCH, rerun"
  git_in fetch -q origin

  # Next rc number: first N with no tag vX-rc.N.
  local rc_num=1
  while git_in rev-parse -q --verify "refs/tags/${TAG}-rc.${rc_num}" >/dev/null; do
    rc_num=$(( rc_num + 1 ))
  done
  local rc_tag="${TAG}-rc.${rc_num}"

  say "member:   $MEMBER_KEY ($REPO)"
  say "line:     $LINE  <-  $DEV_BRANCH"
  say "rc tag:   $rc_tag"

  local start_branch
  start_branch="$(git_in rev-parse --abbrev-ref HEAD)"

  git_in rev-parse -q --verify "refs/heads/$LINE" >/dev/null \
    || git_in rev-parse -q --verify "refs/remotes/origin/$LINE" >/dev/null \
    || die "Episode branch $LINE exists neither locally nor on origin"

  if ! $GO; then
    say "dry run: would merge $DEV_BRANCH into $LINE, stamp $VERSION, tag $rc_tag, push $LINE and $rc_tag"
    return 0
  fi

  git_in checkout -q "$LINE"
  git_in merge --no-edit "$DEV_BRANCH"

  local stamped
  stamped="$(stamp_version)"
  if [ -n "$(git_in status --porcelain)" ]; then
    # Stage only the version files this member has: one missing path makes
    # `git add` refuse the whole call, which left the stamp uncommitted (S376).
    local version_file
    for version_file in VERSION package.json package-lock.json; do
      if [ -e "$REPO/$version_file" ]; then
        git_in add -- "$version_file"
      fi
    done
    git_in commit -q -m "spark ~ $MEMBER_KEY >> stamp $VERSION in $stamped for $rc_tag // %RC_STAMP%"
    ok "stamped $VERSION in $stamped"
  fi

  git_in tag -a "$rc_tag" -m "$MEMBER_KEY $rc_tag"
  git_in push origin "$LINE"
  git_in push origin "$rc_tag"
  git_in checkout -q "$start_branch"
  ok "pushed $LINE and $rc_tag (a tag push deploys the rc where a workflow listens)"
}

# ── seal ─────────────────────────────────────────────────────────────────────
# Append one {"n":..,"released_in":..} line per session whose commits carry a
# `Session: SNNN` trailer in the range previous-version-tag..TAG, skipping any
# (n, version) pair already recorded. Append-only: no existing line is rewritten.
record_sessions() {
  local previous_tag
  previous_tag="$(git_in describe --tags --abbrev=0 --match 'v[0-9]*' --exclude '*-rc.*' "${TAG}^" 2>/dev/null || true)"
  local range="$TAG"
  [ -n "$previous_tag" ] && range="${previous_tag}..${TAG}"

  local numbers
  numbers="$(git_in log --format=%B "$range" | sed -n 's/^Session: S\([0-9][0-9]*\).*/\1/p' | sort -un)"
  [ -n "$numbers" ] || { say "no Session: trailers in $range"; return 0; }

  local n
  for n in $numbers; do
    if grep -q "\"n\":${n},\"released_in\":\"${TAG}\"" "$SESSIONS_LOG" 2>/dev/null; then
      continue
    fi
    printf '{"n":%s,"released_in":"%s","member":"%s"}\n' "$n" "$TAG" "$MEMBER_KEY" >> "$SESSIONS_LOG"
  done
  ok "recorded released_in for sessions: $(echo $numbers | tr '\n' ' ')"
}

do_seal() {
  require_clean_tree
  git_in fetch -q origin

  [ -n "$RECORD" ] \
    || die "no record in registry/releases/ lists $MEMBER_KEY $VERSION: add it to the open release's record, then seal"
  git_in rev-parse -q --verify "refs/remotes/origin/$LINE" >/dev/null \
    || die "origin/$LINE not found: push the Episode branch first"
  git_in rev-parse -q --verify "refs/tags/$TAG" >/dev/null \
    && die "tag $TAG already exists in $MEMBER_KEY"

  local line_tip main_tip
  line_tip="$(git_in rev-parse "origin/$LINE")"
  main_tip="$(git_in rev-parse "origin/$MAIN_BRANCH")"

  say "member:   $MEMBER_KEY ($REPO)"
  say "seal:     $TAG = tree of origin/$LINE ($line_tip) as one commit on origin/$MAIN_BRANCH ($main_tip)"
  say "version:  $(git_in show "origin/$LINE:VERSION" 2>/dev/null || echo "see package.json / native manifest") on the line"

  if ! $GO; then
    say "dry run: would tag $TAG on $LINE, commit-tree onto $MAIN_BRANCH, push $MAIN_BRANCH and $TAG, merge -s ours back into $LINE and $DEV_BRANCH"
    return 0
  fi

  local start_branch
  start_branch="$(git_in rev-parse --abbrev-ref HEAD)"

  # 1. Tag the Episode line tip. The tag sits on the line so rc.N and the release
  #    are one continuous history and `git describe` works.
  git_in tag -a "$TAG" "$line_tip" -m "$MEMBER_KEY $TAG"

  # 2. Squash: a new commit holding the tag's tree, parent origin/main. commit-tree
  #    writes no working-tree state, so nothing local is touched and the push is a
  #    fast-forward.
  local squash
  squash="$(git_in commit-tree "$TAG^{tree}" -p "origin/$MAIN_BRANCH" \
    -m "spark ~ ${MEMBER_KEY#RaBbLE-} >> $TAG, squashed from $LINE // %${TAG//[^A-Za-z0-9]/_}%")"
  git_in update-ref "refs/heads/$MAIN_BRANCH" "$squash"

  # 3. Ward: the new main must equal the tag before anything leaves this machine.
  git_in diff --quiet "$MAIN_BRANCH" "$TAG" || die "squash tree differs from $TAG: not pushing"

  git_in push origin "$MAIN_BRANCH"
  git_in push origin "$TAG"

  # 4. Join the histories back so the next merge to main is not a conflict.
  local branch
  for branch in "$LINE" "$DEV_BRANCH"; do
    git_in checkout -q "$branch"
    git_in merge -s ours --allow-unrelated-histories --no-edit "$MAIN_BRANCH"
    # `-s ours` keeps this branch's tree, so the version files would still hold the
    # pre-release number and the next merge would revert main's (S376). Carry the
    # released version files back from the tag.
    local version_file
    for version_file in VERSION package.json package-lock.json; do
      if git_in cat-file -e "$TAG:$version_file" 2>/dev/null; then
        git_in checkout "$TAG" -- "$version_file"
      fi
    done
    if [ -n "$(git_in status --porcelain --untracked-files=no)" ]; then
      git_in commit -q -m "spark ~ ${MEMBER_KEY#RaBbLE-} >> $branch carries the released version $VERSION // %SEAL_VERSION%"
    fi
    git_in push origin "$branch"
  done
  git_in checkout -q "$start_branch"

  record_sessions
  ok "sealed $MEMBER_KEY $TAG. Commit the new lines in $SESSIONS_LOG in the Grimoire."
}

echo ""
echo "release.sh $VERB $MEMBER_KEY $TAG$($GO && echo ' (--go)' || echo ' (dry run)')"
case "$VERB" in
  rc)    do_rc ;;
  seal)  do_seal ;;
  check) do_check ;;
esac
