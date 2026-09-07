# Getting started

## 1. Clone and install

```bash
git clone <this-repo-url> phd-skills
cd phd-skills
```

Windows:

```powershell
.\setup.ps1
```

macOS/Linux:

```bash
./setup.sh
```

This copies `skills/` into `~/.claude/`.

## 2. Verify the install

macOS/Linux:

```bash
ls ~/.claude/skills/paper-writing
```

Windows (PowerShell):

```powershell
Get-ChildItem "$HOME\.claude\skills\paper-writing"
```

You should see the skill's files listed.

## 3. Example

Open Claude Code in the directory where you're working on a paper (a fresh
directory is fine — it doesn't need to already contain a draft) and invoke:

```
/paper-writing
```

## If a skill "isn't recognized"

- Re-run `setup.ps1` / `setup.sh` — the most common cause is simply that the
  install step wasn't run (or was run against a different `$HOME` than the one
  Claude Code is reading from).
- Check that the target directory actually exists and is non-empty:
  `~/.claude/skills/<skill-name>/SKILL.md` (or the PowerShell equivalent under
  `$HOME\.claude\skills\<skill-name>\SKILL.md`).
- If you cloned the repo to a new location, rerun setup — the scripts resolve
  paths relative to their own location (`$PSScriptRoot` / `SCRIPT_DIR`), so
  moving the repo doesn't break them, but a stale copy under `~/.claude/` from
  an older clone location won't update itself.
