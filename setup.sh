#!/usr/bin/env bash
# Installs this repo's skills into ~/.claude/ (global claude directory).
#
# Copies skills/* from this repo into ~/.claude/skills

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_SKILLS="$SCRIPT_DIR/skills"
TARGET_SKILLS="$HOME/.claude/skills"

echo "phd-skills setup"
echo "Repo root: $SCRIPT_DIR"
echo ""

mkdir -p "$TARGET_SKILLS"

count=0
for item in "$SOURCE_SKILLS"/*; do
    cp -R "$item" "$TARGET_SKILLS/"
    count=$((count + 1))
done

echo "Installed skills: $count item(s) -> $TARGET_SKILLS"
echo ""
echo "Done."
