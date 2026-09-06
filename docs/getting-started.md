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

This copies `skills/`, `agents/`, and `commands/` into `~/.claude/`. Hooks are
not installed by this step — see `hooks/README.md` if you want those.

## 2. Verify the install

macOS/Linux:

```bash
ls ~/.claude/skills/paper-writing
```

Windows (PowerShell):

```powershell
Get-ChildItem "$HOME\.claude\skills\paper-writing"
```

You should see the skill's files listed. Do the same for `agents/` and
`commands/` if you want to double check everything copied.

## 3. Start a paper

Open Claude Code in the directory where you're working on a paper (a fresh
directory is fine — it doesn't need to already contain a draft) and invoke:

```
/paper-writing
```

This walks you through a brainstorming stage that produces a `project_context.md`
file capturing the paper's working title, target venue, core claim,
contributions, related-work landscape, planned case study, and planned
figures/tables. See `examples/project_context_template.md` for what a filled-out
version of this file looks like for a representative PSE paper — use it as a
reference for the level of detail expected, not as a file to copy verbatim.

## 4. Example next steps

Once `project_context.md` exists, natural next steps include:

- Draft the introduction: ask Claude to draft the intro section using
  `project_context.md` as the source of truth for the claim and contributions.
- Run a gap analysis: `/lit-gaps` to sharpen the related-work landscape into an
  explicit, defensible gap statement before writing more of the paper around it.
- Search for supporting/competing literature: `/lit-search <topic>`.
- Once you have a results section and code, run `/xray .` (code-paper-audit)
  before trusting any number in the draft.
- Before submission, run `/fortify <venue name>` for a full pre-submission pass.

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
