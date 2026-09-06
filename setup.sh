#!/usr/bin/env bash
# Installs this repo's skills, agents, and commands into ~/.claude/.
#
# Copies skills/*, agents/*, and commands/* from this repo into
# $HOME/.claude/skills, $HOME/.claude/agents, and $HOME/.claude/commands
# respectively, creating the target directories if needed.
#
# This script does NOT touch hooks/ or any settings.json. Hooks are optional
# and documented in hooks/README.md -- wire them in yourself (ideally via the
# `update-config` Claude Code skill) if you want them.

set -euo pipefail

# Location-independent: resolve everything relative to this script's own
# directory rather than assuming a fixed install path.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

CLAUDE_HOME="${HOME}/.claude"
TARGET_SKILLS="${CLAUDE_HOME}/skills"
TARGET_AGENTS="${CLAUDE_HOME}/agents"
TARGET_COMMANDS="${CLAUDE_HOME}/commands"

SOURCE_SKILLS="${SCRIPT_DIR}/skills"
SOURCE_AGENTS="${SCRIPT_DIR}/agents"
SOURCE_COMMANDS="${SCRIPT_DIR}/commands"

install_component() {
  local name="$1"
  local source_dir="$2"
  local target_dir="$3"

  if [ ! -d "$source_dir" ]; then
    echo "Skipping ${name}: source directory not found (${source_dir})."
    return
  fi

  mkdir -p "$target_dir"
  cp -r "${source_dir}/." "$target_dir"

  local count
  count="$(find "$source_dir" -mindepth 1 -maxdepth 1 | wc -l | tr -d ' ')"
  echo "Installed ${name}: ${count} item(s) -> ${target_dir}"
}

echo "phd-skills setup"
echo "Repo root: ${SCRIPT_DIR}"
echo ""

install_component "skills"   "$SOURCE_SKILLS"   "$TARGET_SKILLS"
install_component "agents"   "$SOURCE_AGENTS"   "$TARGET_AGENTS"
install_component "commands" "$SOURCE_COMMANDS" "$TARGET_COMMANDS"

echo ""
echo "Done. Skills, agents, and commands are installed under ${CLAUDE_HOME}."
echo "NOTE: hooks/ was NOT installed and settings.json was NOT modified."
echo "Hooks are optional -- see hooks/README.md if you want to wire them in"
echo "(prefer the 'update-config' Claude Code skill over hand-editing settings.json)."
