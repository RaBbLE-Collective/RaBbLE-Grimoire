#!/usr/bin/env bash
# =============================================================================
# RaBbLE-Grimoire — end-session.sh
# Agent-agnostic end-of-session breadcrumb. Records ONE ledger row tying the
# current session to a feature, so session-tokens.sh --by-feature can attribute
# token spend. Any agent (Claude, Codex, Gemini, …) can call this — no settings
# .json, no agent-specific hooks.
#
# Also auto-writes the ## LATEST block in SESSION-LOG.md when --synopsis is
# given, eliminating the manual step that causes clobber between concurrent
# sessions. Agents should write the dated session entry body, then call this.
#
# Usage:
#   bash spells/end-session.sh <feature-slug> [note] [--synopsis "..."] [--next "..."] [--session "SNN"]
#
#   feature-slug   short kebab tag grouping spend (e.g. os-vmctl, token-tracking)
#   note           optional free text (positional, before flags)
#   --synopsis     one-liner of what this session accomplished (writes ## LATEST)
#   --next         what happens next (written into LATEST; defaults to "see session entry")
#   --session      session label, e.g. "S184" (inferred from SESSION-LOG if omitted)
#
# Resolves the session id from the active Claude transcript for the cwd; if none
# (non-Claude agent), falls back to a git-commit key so the convention still
# holds (token join is Claude-only, but the breadcrumb is recorded either way).
# Upserts: any existing row for this session is replaced.
#
# spark ~ grimoire >> close the loop on what you spent // %END_SESSION%
# =============================================================================

set -euo pipefail

GRIMOIRE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LEDGER="$GRIMOIRE_ROOT/log/token-ledger.tsv"
# shellcheck source=lib/session-id.sh
source "$GRIMOIRE_ROOT/spells/lib/session-id.sh"
source "$GRIMOIRE_ROOT/spells/lib/session-log.sh"

if [[ "${1:-}" == "--help" || "${1:-}" == "-h" || -z "${1:-}" ]]; then
  echo "end-session.sh — agent-agnostic end-of-session token breadcrumb + LATEST auto-write"
  echo ""
  echo "Usage: bash spells/end-session.sh <feature-slug> [note] [--synopsis \"...\"] [--next \"...\"] [--session SNN]"
  echo "  feature-slug   short kebab tag grouping spend (e.g. os-vmctl, token-tracking)"
  echo "  note           optional free text"
  echo "  --synopsis     one-liner summary → auto-writes ## LATEST (eliminates the manual step)"
  echo "  --next         what comes next (written into LATEST; defaults to 'see session entry')"
  echo "  --session      session label e.g. S184 (inferred from SESSION-LOG if omitted)"
  echo ""
  echo "Upserts one row into log/token-ledger.tsv for the current session."
  echo "When --synopsis is given, ## LATEST in log/SESSION-LOG.md is rewritten automatically."
  exit 0
fi

# --- Parse args (positional + flags mixed) ------------------------------------
feature=""
note=""
synopsis=""
next_actions=""
session_label=""
sid_override=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --synopsis) synopsis="${2:-}"; shift 2 ;;
    --next)     next_actions="${2:-}"; shift 2 ;;
    --session)  session_label="${2:-}"; shift 2 ;;
    --sid)      sid_override="${2:-}"; shift 2 ;;
    --help|-h)  shift ;;  # handled above
    -*)         echo "Unknown flag: $1" >&2; exit 1 ;;
    *)
      if   [[ -z "$feature" ]]; then feature="$1"
      elif [[ -z "$note"    ]]; then note="$1"
      fi
      shift
      ;;
  esac
done

if [[ -z "$feature" ]]; then
  echo "Error: feature-slug is required." >&2
  echo "Usage: bash spells/end-session.sh <feature-slug> [note] [--synopsis \"...\"]" >&2
  exit 1
fi

# --- Resolve session id -------------------------------------------------------
# Exact, from the agent process ancestry (lib/session-id.sh). The old "newest transcript
# for $(pwd)" guess filed rows under a stranger whenever two sessions were live.
[[ -n "$sid_override" ]] && export RABBLE_SID="$sid_override"
if SID=$(rabble_sid); then
  :
else
  SID="commit-$(git rev-parse --short HEAD 2>/dev/null || date +%Y%m%d%H%M%S)"
  echo "No agent session found for this process — using fallback key '$SID'." >&2
  echo "(Pass --sid <id> or set RABBLE_SESSION_ID. Token join is Claude-only.)" >&2
fi
[[ -z "$session_label" ]] && session_label=$(rabble_label "$SID" || true)
rec=$(rabble_session_json 2>/dev/null || echo '{}')
who_h=$(jq -r '.harness // "unknown"' <<<"$rec"); who_p=$(jq -r '.provider // "unknown"' <<<"$rec"); who_m=$(jq -r '.model // "unknown"' <<<"$rec")

# One writer at a time for the shared files (ledger + SESSION-LOG).
mkdir -p "$GRIMOIRE_ROOT/log"
exec 9>"$GRIMOIRE_ROOT/log/.lock"
flock -w 30 9 || { echo "Could not take log/.lock within 30s; another session is writing. Retry." >&2; exit 1; }

[[ -f "$LEDGER" ]] || { echo "Ledger not found: $LEDGER" >&2; exit 1; }

# --- Upsert (drop existing rows for SID, append the explicit one) -------------
# Guard: at most our OWN row may disappear. If anything else would be lost, abort and
# leave the ledger untouched (this is the clobber that recurred at S190/193/196/197/252/258/261/273/279).
tmp=$(mktemp)
awk -F'\t' -v s="$SID" '$1 != s' "$LEDGER" > "$tmp"
before=$(wc -l < "$LEDGER"); after=$(wc -l < "$tmp")
if (( before - after > 1 )); then
  echo "REFUSED: writing this row would drop $((before - after)) ledger rows (expected at most 1)." >&2
  echo "The id '$SID' matches several rows; the ledger is untouched. Pass --sid <your id>." >&2
  rm -f "$tmp"; exit 1
fi
printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$SID" "$feature" "$note" "$who_h" "$who_p" "$who_m" >> "$tmp"
chmod --reference="$LEDGER" "$tmp"
mv "$tmp" "$LEDGER"   # atomic for readers; appenders flock log/.lock

echo "Breadcrumb recorded: $SID -> $feature${note:+  ($note)}  [$who_h / $who_p / $who_m]"
bash "$GRIMOIRE_ROOT/spells/crew-log.sh" sync >/dev/null 2>&1 || true   # subagents -> their own attributed events
rabble_log_event end "feature=$feature" "note=$note" "synopsis=$synopsis" "next=$next_actions" "session=$session_label" 2>/dev/null || true

# --- Auto-write ## LATEST in SESSION-LOG.md -----------------------------------
# Only runs when --synopsis is given. This removes the manual "hand-write LATEST"
# step from the session protocol, which is the primary source of clobber.
if [[ -z "$synopsis" ]]; then
  exit 0
fi

SESSION_LOG="$GRIMOIRE_ROOT/log/SESSION-LOG.md"
if [[ ! -f "$SESSION_LOG" ]]; then
  echo "Warning: SESSION-LOG.md not found at $SESSION_LOG — LATEST not updated." >&2
  exit 0
fi

# Read the phase (Echo and Episode) from the Collective's position file.
# Written into LATEST as, for example, "Echo 0 · Episode 1 Genesis (v0.1.1)".
version_yml="$GRIMOIRE_ROOT/registry/current.version.yml"
if [[ -f "$version_yml" ]]; then
  echo_num=$(grep "^echo:" "$version_yml" | awk '{print $2}')
  episode_num=$(grep "^episode:" "$version_yml" | awk '{print $2}')
  episode_name=$(grep "^episode_name:" "$version_yml" | sed 's/^episode_name:[[:space:]]*//; s/[[:space:]]*#.*//' | tr -d '"')
  release=$(grep "^release:" "$version_yml" | sed 's/^release:[[:space:]]*//; s/[[:space:]]*#.*//' | tr -d '"')
  phase="Echo ${echo_num} · Episode ${episode_num} ${episode_name} (${release})"
else
  phase="Echo 0 · Episode 1 Genesis"
fi

# Read open blocker IDs from JSONL (compute live set: open minus resolved)
blocker_file="$GRIMOIRE_ROOT/log/blockers/blockers.jsonl"
open_ids=""
if [[ -f "$blocker_file" ]] && command -v jq &>/dev/null; then
  open_ids=$(jq -rs '
    reduce .[] as $e ({};
      if   $e.event == "open"    then .[$e.id] = true
      elif $e.event == "resolve" then del(.[$e.id])
      else .
      end
    ) | keys | join("/")
  ' "$blocker_file" 2>/dev/null || true)
fi

if [[ -n "$open_ids" ]]; then
  blocker_line="→ \`log/BLOCKERS.md\`. ${open_ids} open."
else
  blocker_line="→ \`log/BLOCKERS.md\`. None open."
fi

# A session that never claimed a number claims one now. The old code guessed from the newest
# SESSION-LOG heading, which gave one number to several sessions (28 numbers had 2 to 8 headings).
if [[ -z "$session_label" ]]; then
  session_label=$(bash "$GRIMOIRE_ROOT/spells/session-number.sh" claim "$feature" 2>/dev/null || true)
  [[ -z "$session_label" ]] && session_label="SNN"
fi


# Never overwrite a NEWER session's LATEST box (S243: a late end-session clobbered S244's).
snum() { grep -oE 'S[0-9]+' <<<"$1" | head -1 | tr -d S; }
current_latest=$(grep -m1 '^## LATEST' "$SESSION_LOG" || true)
cur_n=$(snum "$current_latest"); my_n=$(snum "$session_label")
if [[ -n "$cur_n" && -n "$my_n" ]] && (( 10#$cur_n > 10#$my_n )); then
  echo "LATEST belongs to S$cur_n, newer than this session ($session_label): left as is." >&2
  echo "(Ledger row was recorded. Your session entry in SESSION-LOG is enough.)" >&2
  exit 0
fi

today=$(date +%Y-%m-%d)

# Build new LATEST block in a temp file (avoids awk -v escaping issues)
latest_tmp=$(mktemp)
cat > "$latest_tmp" <<LATEST_EOF
## LATEST — ${today} · ${session_label} (${feature})

**Phase:** ${phase}.
**This session:** ${synopsis}
**Blockers:** ${blocker_line}
**Next:** ${next_actions:-see session entry}

LATEST_EOF

# Replace existing ## LATEST block (from ## LATEST line up to and including the next ---)
log_tmp=$(mktemp)
awk -v ltmp="$latest_tmp" '
  BEGIN { state=0 }
  state==0 && /^## LATEST/ {
    state=1
    while ((getline line < ltmp) > 0) print line
    close(ltmp)
    next
  }
  state==1 && /^---/ { state=2; print; next }
  state==1 { next }
  { print }
' "$SESSION_LOG" > "$log_tmp"
mv "$log_tmp" "$SESSION_LOG"
rm -f "$latest_tmp"

echo "## LATEST updated in SESSION-LOG.md (${session_label}, phase: ${phase})"
