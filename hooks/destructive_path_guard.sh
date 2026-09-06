#!/usr/bin/env bash
# destructive_path_guard.sh
#
# Intended hook event: PreToolUse, matcher "Bash".
# NOT auto-installed — see hooks/README.md for how to wire this in.
#
# Reads the Claude Code hook input JSON from stdin, which for PreToolUse looks
# roughly like:
#   { "tool_name": "Bash", "tool_input": { "command": "...", ... }, ... }
#
# This is a HEURISTIC TRIPWIRE, not a guarantee. It pattern-matches a small
# set of obviously destructive command shapes and blocks only when the target
# also looks unusually broad/unscoped. It will not catch every dangerous
# command, and it can false-positive on legitimate scoped cleanup commands.
# The real judgment about whether a destructive command is safe still belongs
# to the user and to Claude in the moment — this script only stops the most
# careless cases (e.g., an `rm -rf` issued against a guessed/wildcard path)
# before they execute.

set -u

input="$(cat)"

command_str=""
if command -v jq >/dev/null 2>&1; then
  command_str="$(printf '%s' "$input" | jq -r '.tool_input.command // empty' 2>/dev/null)"
fi

if [ -z "$command_str" ]; then
  command_str="$(printf '%s' "$input" | grep -o '"command"[[:space:]]*:[[:space:]]*"[^"]*"' | head -n 1 | sed -E 's/.*:[[:space:]]*"(.*)"/\1/')"
fi

if [ -z "$command_str" ]; then
  # Nothing to inspect — don't block on a hook parsing failure.
  exit 0
fi

is_destructive=0
case "$command_str" in
  *"rm -rf"*|*"rm -fr"*) is_destructive=1 ;;
  *"git branch -D"*) is_destructive=1 ;;
  *"git reset --hard"*) is_destructive=1 ;;
  *"git push --force"*|*"git push -f"*) is_destructive=1 ;;
esac

if [ "$is_destructive" -eq 0 ]; then
  exit 0
fi

# Looks unusually broad if it contains a wildcard immediately after rm -rf,
# or if the destructive command does NOT obviously reference a scoped,
# expendable directory (results/, runs/, checkpoints/, tmp/). This is a
# coarse heuristic: it only checks for those substrings anywhere in the
# command, so a genuinely scoped command mentioning one of those directories
# will pass, and anything else is treated as suspicious.
looks_wildcard=0
case "$command_str" in
  *"rm -rf "*"*"*|*"rm -fr "*"*"*) looks_wildcard=1 ;;
esac

looks_scoped=0
case "$command_str" in
  *results/*|*runs/*|*checkpoints/*|*tmp/*|*/tmp/*) looks_scoped=1 ;;
esac

if [ "$looks_wildcard" -eq 1 ] || [ "$looks_scoped" -eq 0 ]; then
  echo "BLOCKED by destructive_path_guard.sh: command looks destructive and its target does not look clearly scoped to an expendable directory (results/, runs/, checkpoints/, tmp/)." >&2
  echo "Command: $command_str" >&2
  echo "If this is intentional, confirm the exact path/branch first, then rerun without relying on this hook (or adjust the command to make the scope explicit)." >&2
  exit 2
fi

exit 0
