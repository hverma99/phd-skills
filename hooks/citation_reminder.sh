#!/usr/bin/env bash
# citation_reminder.sh
#
# Intended hook event: PostToolUse, matcher "Edit|Write".
# NOT auto-installed — see hooks/README.md for how to wire this in.
#
# Reads the Claude Code hook input JSON from stdin, which for PostToolUse
# looks roughly like:
#   { "tool_name": "Edit", "tool_input": { "file_path": "...", ... }, ... }
#
# If the edited/written file is a .bib or .tex file, prints a short reminder
# to stderr. This hook is advisory only: it must never block the tool call,
# so it always exits 0 regardless of what it finds.

set -u

input="$(cat)"

# Try to extract tool_input.file_path with jq if available, since that's the
# robust way to pull a field out of arbitrary JSON. Fall back to a plain
# string search if jq isn't installed, so this hook degrades gracefully
# rather than erroring out on a minimal system.
file_path=""
if command -v jq >/dev/null 2>&1; then
  file_path="$(printf '%s' "$input" | jq -r '.tool_input.file_path // empty' 2>/dev/null)"
fi

if [ -z "$file_path" ]; then
  # Fallback: grep/sed a "file_path":"..." pattern out of the raw JSON text.
  # This is a heuristic and can miss escaped paths, but it's good enough for
  # a non-blocking reminder.
  file_path="$(printf '%s' "$input" | grep -o '"file_path"[[:space:]]*:[[:space:]]*"[^"]*"' | head -n 1 | sed -E 's/.*:[[:space:]]*"(.*)"/\1/')"
fi

if [ -z "$file_path" ]; then
  # Nothing to check against — stay silent and exit clean.
  exit 0
fi

case "$file_path" in
  *.bib|*.tex)
    echo "Reminder: run the bibliography-auditor or /factcheck before relying on new/edited citations in '$file_path'." >&2
    ;;
  *)
    ;;
esac

exit 0
