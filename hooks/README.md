# Hooks (optional — not installed by setup)

Everything under `hooks/` is **optional** and is **not** copied or wired up by
`setup.ps1` or `setup.sh`. Those scripts only install `skills/`, `agents/`, and
`commands/` into `~/.claude/`. Hooks are kept out of the automatic install on
purpose: wiring a hook means editing the user's global (or project) Claude Code
`settings.json`, which is a shared, sensitive file — a bad edit there can affect
every Claude Code session, not just this repo. That should be a deliberate,
reviewed action, not a side effect of `git clone` + a setup script.

If you want either hook active, use the **`update-config`** Claude Code skill
to wire it in rather than hand-editing `settings.json` yourself — it knows the
current schema and will avoid clobbering other hooks or permissions you already
have configured.

## What's here

### `citation_reminder.sh`

Intended event: **PostToolUse**, matching `Edit` and `Write` calls whose
`tool_input.file_path` ends in `.bib` or `.tex`. When a matching file is
edited, it prints a short reminder to stderr nudging you to run
`bibliography-auditor` or `/factcheck` before relying on the new/edited
citation. It never blocks — it always exits 0.

### `destructive_path_guard.sh`

Intended event: **PreToolUse**, matching `Bash` tool calls. It inspects the
proposed shell command for destructive patterns (`rm -rf`, `git branch -D`,
`git reset --hard`, `git push --force`) combined with a path/branch argument
that looks unusually broad (e.g., a bare wildcard right after `rm -rf`, or a
target that isn't obviously scoped to a `results/`, `runs/`, `checkpoints/`, or
`tmp/`-style directory). If it matches, it prints a warning to stderr and exits
with code 2, which blocks the tool call and feeds the warning back to Claude
per the PreToolUse hook contract. This is a heuristic tripwire, not a
guarantee — see the comment at the top of the script.

## Example `settings.json` snippet

If you want both hooks active (adjust paths to wherever you cloned this repo),
the `hooks` object looks like this:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "bash /path/to/phd-skills/hooks/citation_reminder.sh"
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "bash /path/to/phd-skills/hooks/destructive_path_guard.sh"
          }
        ]
      }
    ]
  }
}
```

Note that both hooks receive the tool-call JSON on stdin regardless of file
type or command content — the filtering on `.bib`/`.tex` or on destructive
command patterns happens inside the scripts themselves, so the `matcher` above
only needs to narrow by tool name (`Edit|Write` vs. `Bash`), not by file
extension or command text.

Again: prefer asking the `update-config` skill to make this edit for you.
