#!/usr/bin/env bash
# =============================================================================
# spells/readmes.sh: member READMEs are sourced in the Grimoire; this copies them out.
#
# Ruled S376 (Mark): every member's README is tracked in the Grimoire, next to
# its art. The source is RaBbLE-Grimoire/RaBbLE-<Member>/README.md; the README.md
# at the member's root is a copy GitHub can show, never edited by hand.
# The Collective root's README is sourced at RaBbLE-Grimoire/RaBbLE-Collective/README.md.
# The Grimoire's own README.md is its own source and is not handled here.
# Spec: RaBbLE-Versioning.md section 7.
#
# Links inside a README are written as the member sees them (LICENSE, CONTEXT.md,
# raw URLs for art), so they resolve in the member, not in the Grimoire copy.
#
# Verbs:
#   check            list members whose copy differs from the source; exit 1 if any
#   sync  [--go]     copy each source over the member's README.md (dry run without --go)
#   adopt [--go]     one time, S376: copy each member's README.md into the Grimoire as the source
#
# Copies land in the working tree only. Commit them in each member like any edit;
# release.sh then carries them onto genesis/0.1.x and main.
#
# spark ~ grimoire >> readmes.sh: READMEs sourced in the Grimoire, copied to members // %S376_READMES%
# =============================================================================

set -euo pipefail

SPELLS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GRIMOIRE="$(cd "$SPELLS_DIR/.." && pwd)"
COLLECTIVE_ROOT="$(cd "$GRIMOIRE/.." && pwd)"

# Members whose README is sourced here. Collective means the root repo.
MEMBERS=(Collective Aether NeBuLA World sCoRE OS Pocket ScRiBbLE BaBbLE Xperimental Reliquary)

VERB="${1:-check}"
GO=false
if [ "${2:-}" = "--go" ]; then
  GO=true
fi

# source_of <member>: the Grimoire path that is the README's source.
source_of() {
  echo "$GRIMOIRE/RaBbLE-$1/README.md"
}

# copy_of <member>: the README.md that GitHub shows for that member.
copy_of() {
  if [ "$1" = "Collective" ]; then
    echo "$COLLECTIVE_ROOT/README.md"
  elif [ "$1" = "Reliquary" ] && [ ! -d "$COLLECTIVE_ROOT/RaBbLE-Reliquary" ] && [ -d "$COLLECTIVE_ROOT/RaBbLE-Chrysalis" ]; then
    # The archive was renamed from Chrysalis; a clone made before the rename still has the old folder name.
    echo "$COLLECTIVE_ROOT/RaBbLE-Chrysalis/README.md"
  else
    echo "$COLLECTIVE_ROOT/RaBbLE-$1/README.md"
  fi
}

case "$VERB" in
  -h|--help|help)
    sed -n '3,/^# ====/p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//' | head -n -1
    exit 0
    ;;
esac

differing=0
for member in "${MEMBERS[@]}"; do
  source_path="$(source_of "$member")"
  copy_path="$(copy_of "$member")"

  # A member that is not cloned here is skipped, not an error.
  if [ ! -d "$(dirname "$copy_path")" ]; then
    echo "  · $member: not cloned, skipped"
    continue
  fi

  case "$VERB" in
    check)
      if [ ! -f "$source_path" ]; then
        echo "  ✗ $member: no source at ${source_path#$COLLECTIVE_ROOT/}"
        differing=$((differing + 1))
      elif ! cmp -s "$source_path" "$copy_path"; then
        echo "  ✗ $member: README.md differs from its Grimoire source"
        differing=$((differing + 1))
      else
        echo "  ✓ $member"
      fi
      ;;
    sync)
      if [ ! -f "$source_path" ]; then
        echo "  ✗ $member: no source, nothing copied"
        continue
      fi
      if cmp -s "$source_path" "$copy_path"; then
        echo "  ✓ $member: already in step"
        continue
      fi
      if $GO; then
        cp "$source_path" "$copy_path"
        echo "  ✓ $member: copied"
      else
        echo "  · $member: would copy (add --go)"
      fi
      ;;
    adopt)
      if [ -f "$source_path" ] && cmp -s "$source_path" "$copy_path"; then
        echo "  ✓ $member: source already adopted"
        continue
      fi
      if $GO; then
        mkdir -p "$(dirname "$source_path")"
        cp "$copy_path" "$source_path"
        echo "  ✓ $member: adopted into ${source_path#$COLLECTIVE_ROOT/}"
      else
        echo "  · $member: would adopt (add --go)"
      fi
      ;;
    *)
      echo "unknown verb: $VERB (check, sync, adopt)" >&2
      exit 2
      ;;
  esac
done

if [ "$VERB" = "check" ] && [ "$differing" -gt 0 ]; then
  echo "  $differing README(s) out of step: bash spells/readmes.sh sync --go"
  exit 1
fi
