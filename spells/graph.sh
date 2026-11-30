#!/usr/bin/env bash
# =============================================================================
# RaBbLE-Grimoire — graph.sh : the Collective code graph (graphify, local only)
#
# Builds one code graph per member with graphify (AST only: no LLM, no network,
# no API key), merges them into one Collective graph, and answers questions
# against it, so an agent can find code by meaning before it greps.
#
# Usage:
#   bash spells/graph.sh build [Member|all]     # full extract, then re-merge (default: all)
#   bash spells/graph.sh update <Member>        # incremental re-extract, then re-merge
#   bash spells/graph.sh status                 # per member: fresh, stale or missing
#   bash spells/graph.sh query "<question>" [graphify query options]
#   bash spells/graph.sh explain "<symbol>"
#   bash spells/graph.sh path "<from>" "<to>"
#   Member is the folder name (RaBbLE-sCoRE) or the short name (sCoRE).
#
# Cache (gitignored, about 0.2 to 5 MB per member):
#   log/generated/graph/<Member>/graphify/graph.json   graphify's own output dir
#   log/generated/graph/<Member>/stamp                 "<HEAD sha> <dirty-code hash>" it was built from
#   log/generated/graph/collective.json                every member merged; queries read this
#   log/generated/graph/refresh.log                    what the post-commit refresh did
#
# A member is stale when its HEAD or its uncommitted code differs from its stamp.
# query, explain and path rebuild stale members before they answer, so they never
# read an old graph. spells/hooks/post-commit starts `update <repo>` in the
# background after every commit (only once the cache exists).
#
# Offline posture (S376 ruling G1): GRAPHIFY_BACKEND=none, --code-only, graph.html
# off (GRAPHIFY_VIZ_NODE_LIMIT=0), LLM keys unset for the child, uvx --offline.
# Never run `graphify install`, `graphify hook install`, `export html` or the hosted
# MCP: they write assistant-specific files, git hooks, or send code off the laptop.
#
# graphify: the installed `graphify` (RaBbLE-OS ai-harnesses role, pinned) if it is
# on PATH, else `uvx --offline --from "graphifyy[sql]==$GRAPHIFY_VERSION"` (needs the
# uv cache warmed once, online: uvx --from "graphifyy[sql]==0.9.123" graphify --help).
# Apache-2.0/MIT, used as a tool, never vendored (rule 8).
#
# spark ~ grimoire >> the Collective's code, mapped and asked // %S377_GRAPH%
# =============================================================================
set -uo pipefail

GRIMOIRE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
COLLECTIVE_ROOT="$(dirname "$GRIMOIRE_ROOT")"
CACHE_DIR="$GRIMOIRE_ROOT/log/generated/graph"
COLLECTIVE_GRAPH="$CACHE_DIR/collective.json"
LOCK_FILE="$CACHE_DIR/.lock"

# The pinned release. A bump is deliberate: read the changelog and the diff of
# __main__.py, cli.py, install.py, hooks.py, llm.py and security.py, re-run the
# offline check (unshare -rn), and bump RaBbLE-OS ai-harnesses defaults to match.
GRAPHIFY_VERSION="0.9.123"

# Seconds a writer waits for another build or update to finish before giving up.
# A full build of every member takes about a minute (S377 timings in the plan).
LOCK_WAIT_SECONDS=600

# Members in the graph: the releasing repos plus Xperimental. Chrysalis (the
# genesis archive) and BaBbLE (high-entropy intake) are left out on purpose.
MEMBERS=(
  RaBbLE-Grimoire
  RaBbLE-Collective
  RaBbLE-Aether
  RaBbLE-NeBuLA
  RaBbLE-World
  RaBbLE-sCoRE
  RaBbLE-OS
  RaBbLE-Pocket
  RaBbLE-ScRiBbLE
  RaBbLE-Xperimental
)

# Trees never worth graphing (gitignore-style lines; "name/" matches at any depth),
# passed to the first extract as --exclude; graphify saves them in
# .graphify_build.json and re-applies them on every update. Most are gitignored
# already (graphify honours .gitignore); these cover the ones that are not.
EXCLUDES=(
  "node_modules/"
  "dist/"
  "build/"
  "vendor/"
  "vendored/"
  "third_party/"
  "managed_components/"
  ".venv/"
)

# File types graphify parses into the graph; a dirty file of any other type cannot
# change the graph, so it does not make a member stale.
CODE_PATHSPECS=(
  ':(glob)**/*.py'  ':(glob)**/*.js'  ':(glob)**/*.mjs' ':(glob)**/*.cjs'
  ':(glob)**/*.ts'  ':(glob)**/*.tsx' ':(glob)**/*.jsx' ':(glob)**/*.rs'
  ':(glob)**/*.sh'  ':(glob)**/*.c'   ':(glob)**/*.h'   ':(glob)**/*.cc'
  ':(glob)**/*.cpp' ':(glob)**/*.hpp' ':(glob)**/*.go'  ':(glob)**/*.sql'
)

MAGENTA='\033[38;2;255;45;155m'
CYAN='\033[38;2;0;245;255m'
GREEN='\033[38;2;80;250;123m'
YELLOW='\033[38;2;241;250;140m'
MUTED='\033[38;2;107;104;128m'
RESET='\033[0m'

# say <text>: progress for a person, on stderr so query output stays clean.
say() {
  echo -e "$*" >&2
}

usage() {
  sed -n '2,/^# =====/p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//; /^=====/d'
}

# run_graphify <args...>: run graphify with the offline environment. Uses the
# installed tool when present, else uvx from the local cache only.
run_graphify() {
  local -a runner
  if command -v graphify >/dev/null 2>&1; then
    runner=(graphify)
  else
    runner=(uvx --offline --quiet --from "graphifyy[sql]==$GRAPHIFY_VERSION" graphify)
  fi
  env -u ANTHROPIC_API_KEY -u OPENAI_API_KEY -u GEMINI_API_KEY -u GOOGLE_API_KEY \
      -u MOONSHOT_API_KEY -u DEEPSEEK_API_KEY \
      GRAPHIFY_BACKEND=none \
      GRAPHIFY_VIZ_NODE_LIMIT=0 \
      GRAPHIFY_NO_TIPS=1 \
      "${runner[@]}" "$@"
}

# check_installed_version: warn when an installed graphify is not the pinned one.
check_installed_version() {
  command -v graphify >/dev/null 2>&1 || return 0
  local installed
  installed=$(graphify --version 2>/dev/null | awk '{print $2}')
  if [[ "$installed" != "$GRAPHIFY_VERSION" ]]; then
    say "${YELLOW}graph: installed graphify is ${installed:-unknown}, the spell pins $GRAPHIFY_VERSION${RESET}"
  fi
}

# member_name <name>: the full folder name for a short or full member name.
member_name() {
  local wanted="$1"
  local member
  for member in "${MEMBERS[@]}"; do
    if [[ "$member" == "$wanted" || "$member" == "RaBbLE-$wanted" ]]; then
      echo "$member"
      return 0
    fi
  done
  return 1
}

# member_dir <Member>: where the member's git tree lives. The Collective is the root.
member_dir() {
  if [[ "$1" == "RaBbLE-Collective" ]]; then
    echo "$COLLECTIVE_ROOT"
  else
    echo "$COLLECTIVE_ROOT/$1"
  fi
}

# member_cloned <Member>: true when the member's git tree is on this machine.
member_cloned() {
  [[ -d "$(member_dir "$1")/.git" ]]
}

# graph_out <Member>: graphify's output dir for the member. graphify names a merged
# node's repo after the grandparent of its graph.json, so this must stay
# <Member>/graphify/graph.json for nodes to carry the member's name.
graph_out() {
  echo "$CACHE_DIR/$1/graphify"
}

# current_stamp <Member>: "<HEAD sha> <hash of uncommitted code>" right now. The
# second field is "clean" when no code file differs from HEAD.
current_stamp() {
  local dir
  dir=$(member_dir "$1")
  local head
  head=$(git -C "$dir" rev-parse HEAD 2>/dev/null || echo "no-head")
  local dirty
  dirty=$( {
    git -C "$dir" diff HEAD -- "${CODE_PATHSPECS[@]}" 2>/dev/null
    git -C "$dir" ls-files --others --exclude-standard -- "${CODE_PATHSPECS[@]}" 2>/dev/null
  } )
  if [[ -z "$dirty" ]]; then
    echo "$head clean"
  else
    echo "$head $(printf '%s' "$dirty" | sha256sum | cut -c1-16)"
  fi
}

# member_state <Member>: missing, stale or fresh.
member_state() {
  local stamp_file="$CACHE_DIR/$1/stamp"
  if [[ ! -f "$(graph_out "$1")/graph.json" || ! -f "$stamp_file" ]]; then
    echo "missing"
  elif [[ "$(cat "$stamp_file")" != "$(current_stamp "$1")" ]]; then
    echo "stale"
  else
    echo "fresh"
  fi
}

# take_lock: serialise writers (a build, a commit's refresh, a query's rebuild) so
# two never write the same graph.json or collective.json at once.
take_lock() {
  mkdir -p "$CACHE_DIR"
  exec 8>"$LOCK_FILE"
  if ! flock -w "$LOCK_WAIT_SECONDS" 8; then
    say "${YELLOW}graph: another build held the lock for ${LOCK_WAIT_SECONDS}s; giving up${RESET}"
    exit 1
  fi
}

# extract_member <Member>: full AST extract of one member into its cache dir.
# Runs from inside the member so every source_file is member-relative.
extract_member() {
  local member="$1"
  local out
  out=$(graph_out "$member")
  local -a exclude_args=()
  local pattern
  for pattern in "${EXCLUDES[@]}"; do
    exclude_args+=(--exclude "$pattern")
  done
  rm -rf "$out"
  mkdir -p "$out"
  local started=$SECONDS
  if ! (cd "$(member_dir "$member")" && GRAPHIFY_OUT="$out" run_graphify extract . --code-only --no-viz "${exclude_args[@]}") >"$out/../extract.log" 2>&1; then
    say "${YELLOW}graph: $member extract failed, see ${out%/graphify}/extract.log${RESET}"
    return 1
  fi
  current_stamp "$member" > "$CACHE_DIR/$member/stamp"
  say "${GREEN}  built${RESET} $member ${MUTED}($((SECONDS - started)) s, $(node_count "$out/graph.json") nodes)${RESET}"
}

# update_member <Member>: incremental re-extract (only files changed since the last
# build). graphify refuses to write a graph with fewer nodes than before, which is
# right for a hand-kept graph but wrong for a cache that must mirror the tree, so
# a refusal falls back to --force (a full re-extract).
update_member() {
  local member="$1"
  local out
  out=$(graph_out "$member")
  if [[ ! -f "$out/graph.json" ]]; then
    extract_member "$member"
    return
  fi
  local started=$SECONDS
  local log="$out/../update.log"
  if ! (cd "$(member_dir "$member")" && GRAPHIFY_OUT="$out" run_graphify update .) >"$log" 2>&1; then
    if ! (cd "$(member_dir "$member")" && GRAPHIFY_OUT="$out" run_graphify update . --force) >>"$log" 2>&1; then
      say "${YELLOW}graph: $member update failed, see ${log}${RESET}"
      return 1
    fi
  fi
  current_stamp "$member" > "$CACHE_DIR/$member/stamp"
  say "${GREEN}  updated${RESET} $member ${MUTED}($((SECONDS - started)) s, $(node_count "$out/graph.json") nodes)${RESET}"
}

# node_count <graph.json>: how many nodes a graph holds.
node_count() {
  jq '.nodes | length' "$1" 2>/dev/null || echo "?"
}

# merge_all: merge every built member graph into collective.json, then prefix each
# node's source_file with its member (graphify keeps them member-relative, which is
# ambiguous across repos: src/main.js exists in several). Written to a temp file and
# moved into place, so a reader never sees half a graph.
merge_all() {
  local -a graphs=()
  local member
  for member in "${MEMBERS[@]}"; do
    [[ -f "$(graph_out "$member")/graph.json" ]] && graphs+=("$(graph_out "$member")/graph.json")
  done
  if [[ ${#graphs[@]} -eq 0 ]]; then
    say "${YELLOW}graph: nothing built yet${RESET}"
    return 1
  fi
  local merged="$CACHE_DIR/.collective.merging.json"
  if [[ ${#graphs[@]} -eq 1 ]]; then
    # merge-graphs needs two inputs; one graph still gets its repo tag below.
    jq --arg repo "$(basename "$(dirname "$(dirname "$(dirname "${graphs[0]}")")")")" \
       '.nodes |= map(. + {repo: (.repo // $repo)})' "${graphs[0]}" > "$merged"
  elif ! run_graphify merge-graphs "${graphs[@]}" --out "$merged" >"$CACHE_DIR/merge.log" 2>&1; then
    say "${YELLOW}graph: merge failed, see $CACHE_DIR/merge.log${RESET}"
    return 1
  fi
  # Prefix source_file with the repo tag unless it already starts with it.
  if ! jq '.nodes |= map(
        (.repo // "") as $repo
        | (.source_file // "") as $file
        | if ($repo != "" and $file != "" and ($file | startswith($repo + "/") | not))
          then .source_file = ($repo + "/" + $file)
          else . end)' "$merged" > "$merged.tmp"; then
    say "${YELLOW}graph: could not tag source files with their member${RESET}"
    rm -f "$merged" "$merged.tmp"
    return 1
  fi
  mv "$merged.tmp" "$COLLECTIVE_GRAPH"
  rm -f "$merged"
  say "${CYAN}  merged${RESET} ${#graphs[@]} members ${MUTED}-> collective.json, $(node_count "$COLLECTIVE_GRAPH") nodes, $(du -h "$COLLECTIVE_GRAPH" | cut -f1)${RESET}"
}

# cmd_build [Member|all]: full extract of one member or every cloned member.
cmd_build() {
  local target="${1:-all}"
  local -a todo=()
  if [[ "$target" == "all" ]]; then
    todo=("${MEMBERS[@]}")
  else
    local member
    member=$(member_name "$target") || { say "graph: unknown member '$target'"; exit 2; }
    todo=("$member")
  fi
  check_installed_version
  take_lock
  local started=$SECONDS
  local member
  for member in "${todo[@]}"; do
    if member_cloned "$member"; then
      extract_member "$member"
    else
      say "${MUTED}  skip${RESET} $member ${MUTED}(not cloned)${RESET}"
    fi
  done
  merge_all
  say "${MAGENTA}graph: built in $((SECONDS - started)) s${RESET}"
}

# cmd_update <Member>: refresh one member (the post-commit hook's call).
cmd_update() {
  local member
  member=$(member_name "${1:-}") || { say "graph: update needs a member (got '${1:-}')"; exit 2; }
  member_cloned "$member" || { say "graph: $member is not cloned"; exit 2; }
  take_lock
  # A commit made while another refresh held the lock may already be covered.
  if [[ "$(member_state "$member")" == "fresh" ]]; then
    say "${MUTED}  fresh${RESET} $member"
    return 0
  fi
  update_member "$member" && merge_all
}

# refresh_stale: before a query, update every stale member and build missing ones,
# then re-merge. With no cache at all this is the first full build.
refresh_stale() {
  local -a stale=()
  local member
  for member in "${MEMBERS[@]}"; do
    member_cloned "$member" || continue
    [[ "$(member_state "$member")" != "fresh" ]] && stale+=("$member")
  done
  if [[ ${#stale[@]} -eq 0 && -f "$COLLECTIVE_GRAPH" ]]; then
    return 0
  fi
  take_lock
  say "${MUTED}graph: refreshing ${#stale[@]} member(s) before answering${RESET}"
  for member in "${stale[@]}"; do
    # Re-check under the lock: a refresh that just finished may have covered it.
    [[ "$(member_state "$member")" == "fresh" ]] && continue
    update_member "$member"
  done
  merge_all
}

# cmd_status: one line per member: state, nodes, size, when built.
cmd_status() {
  echo -e "${MAGENTA}Collective code graph${RESET} ${MUTED}($CACHE_DIR)${RESET}"
  printf "  %-20s %-9s %8s %7s  %s\n" "Member" "State" "Nodes" "Size" "Built"
  local member
  for member in "${MEMBERS[@]}"; do
    if ! member_cloned "$member"; then
      printf "  %-20s %-9s\n" "$member" "uncloned"
      continue
    fi
    local state
    state=$(member_state "$member")
    local graph
    graph="$(graph_out "$member")/graph.json"
    local colour="$GREEN"
    [[ "$state" == "stale" ]] && colour="$YELLOW"
    [[ "$state" == "missing" ]] && colour="$MUTED"
    if [[ -f "$graph" ]]; then
      printf "  %-20s ${colour}%-9s${RESET} %8s %7s  %s\n" "$member" "$state" \
        "$(node_count "$graph")" "$(du -h "$graph" | cut -f1)" "$(date -r "$graph" '+%Y-%m-%d %H:%M')"
    else
      printf "  %-20s ${colour}%-9s${RESET}\n" "$member" "$state"
    fi
  done
  if [[ -f "$COLLECTIVE_GRAPH" ]]; then
    printf "  %-20s %-9s %8s %7s  %s\n" "collective.json" "merged" \
      "$(node_count "$COLLECTIVE_GRAPH")" "$(du -h "$COLLECTIVE_GRAPH" | cut -f1)" "$(date -r "$COLLECTIVE_GRAPH" '+%Y-%m-%d %H:%M')"
  fi
  if [[ -f "$CACHE_DIR/refresh.log" ]]; then
    echo -e "${MUTED}  last refresh: $(tail -1 "$CACHE_DIR/refresh.log" | sed 's/\x1b\[[0-9;]*m//g')${RESET}"
  fi
}

# cmd_ask <graphify subcommand> <args...>: query, explain or path against the
# Collective graph, after any stale member is rebuilt.
cmd_ask() {
  local subcommand="$1"
  shift
  [[ $# -ge 1 ]] || { say "graph: $subcommand needs an argument"; exit 2; }
  check_installed_version
  refresh_stale || exit 1
  run_graphify "$subcommand" "$@" --graph "$COLLECTIVE_GRAPH"
}

main() {
  local command="${1:-}"
  shift || true
  case "$command" in
    build)   cmd_build "$@" ;;
    update)  cmd_update "$@" ;;
    status)  cmd_status ;;
    query|explain|path) cmd_ask "$command" "$@" ;;
    -h|--help|help|"") usage ;;
    *) say "graph: unknown command '$command'"; usage; exit 2 ;;
  esac
}

main "$@"
