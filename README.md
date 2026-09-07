# phd-skills

Claude Code Skills for PSE/ChemE PhD academic workflows: drafting and
editing papers, cover letters, literature reviews, response-to-reviewers
documents, and committee/DOE reports — plus a general-purpose coding-hygiene
skill.

## Skills

| Skill | Use for |
|:------|:--------|
| [`paper-writing`](skills/paper-writing/SKILL.md) | Drafting/editing PSE/ChemE papers in Word (Maravelias group template), using the Gopen & Swan clarity framework |
| [`cover-letter`](skills/cover-letter/SKILL.md) | The pitch/motivation letter for a manuscript's first submission |
| [`response-to-reviewers`](skills/response-to-reviewers/SKILL.md) | Point-by-point rebuttals and revision cover letters |
| [`literature-review`](skills/literature-review/SKILL.md) | Systematic literature search, synthesis, and gap analysis |
| [`report-writing`](skills/report-writing/SKILL.md) | Thesis committee memos, prelim/proposal documents, DOE quarterly reports |
| [`code-skill`](skills/code-skill/SKILL.md) | General behavioral guidelines for writing/editing code with an LLM |

`skills/_shared/` holds reference material shared across skills, e.g.
[`maravelias_format.md`](skills/_shared/maravelias_format.md) (Word styles and
notation conventions used by `paper-writing` and `response-to-reviewers`).

## Install

Windows:

```powershell
.\setup.ps1
```

macOS/Linux:

```bash
./setup.sh
```

This copies `skills/` into `~/.claude/skills/`. See
[docs/getting-started.md](docs/getting-started.md) for verification steps and
troubleshooting.

## License

MIT — see [LICENSE](LICENSE).
