# phd-skills

Claude Code Skills for PSE/ChemE PhD academic workflows: drafting and
editing papers, cover letters, literature reviews, response-to-reviewers
documents, proof checks, advisor-meeting slides, and committee/DOE reports —
plus a general-purpose coding-hygiene skill, a Della cluster skill, and a
job-search pipeline.

## Skills

| Skill | Use for |
|:------|:--------|
| [`paper-writing`](skills/paper-writing/SKILL.md) | Drafting/editing PSE/ChemE papers in Word (Maravelias group template), using the Gopen & Swan clarity framework |
| [`cover-letter`](skills/cover-letter/SKILL.md) | The pitch/motivation letter for a manuscript's first submission |
| [`response-to-reviewers`](skills/response-to-reviewers/SKILL.md) | Point-by-point rebuttals and revision cover letters |
| [`proof-review`](skills/proof-review/SKILL.md) | Comparing a typeset journal proof (ProofCentral or PDF) against the accepted manuscript and reporting every discrepancy |
| [`literature-review`](skills/literature-review/SKILL.md) | Systematic literature search, synthesis, and gap analysis |
| [`report-writing`](skills/report-writing/SKILL.md) | Thesis committee memos, prelim/proposal documents, DOE quarterly reports |
| [`ppt-advisor`](skills/ppt-advisor/SKILL.md) | Advisor-meeting slides on the Maravelias group template, with every number checked against the project's tables |
| [`code-skill`](skills/code-skill/SKILL.md) | General behavioral guidelines for writing/editing code with an LLM |
| [`connect-della`](skills/connect-della/SKILL.md) | Opening one Duo-authenticated SSH session to Princeton's Della cluster, then pushing code and submitting, monitoring, and collecting SLURM jobs through it |

`skills/_shared/` holds reference material shared across skills, e.g.
[`maravelias_format.md`](skills/_shared/maravelias_format.md) (Word styles and
notation conventions used by `paper-writing` and `response-to-reviewers`).

`ppt-advisor` bundles the group template
([`assets/group_template.pptx`](skills/ppt-advisor/assets/group_template.pptx))
and Python helpers in `scripts/` that need `python-pptx`; rendering figures
needs `pdftoppm` and exporting slide images needs PowerPoint.

`connect-della` bundles [`scripts/della.sh`](skills/connect-della/scripts/della.sh),
which is set up for one Windows machine: it expects an SSH host alias `della`,
the Anaconda MSYS bash, and the `/scratch/gpfs/MARAVELIAS/Harshit` base folder.

### Job search

A three-step pipeline that runs in order: find postings, tailor a resume for
each, then apply.

| Skill | Use for |
|:------|:--------|
| [`job-search`](skills/job-search/SKILL.md) | Finding new OR/optimization and process-modeling postings, screening each on its full description, and logging keepers in `jobApplications.xlsx` |
| [`resume-tailor`](skills/resume-tailor/SKILL.md) | Building a job-specific, exactly-2-page version of the LaTeX resume for each tracker row that needs one |
| [`apply-assist`](skills/apply-assist/SKILL.md) | Filling applications one at a time from the tracker, with a review and an explicit yes before every submit |

These three are written for the Claude desktop app's device bridge, not the
Claude Code CLI, and are personal: they hard-code the `Job Applications`
folder and its criteria. They also depend on helpers that live in that folder
and are not in this repo (`tools/tracker.py`, `tools/cloud_compile.sh`,
`tools/texshim/`, `applicant-profile.md`).

## Install

Windows:

```powershell
.\setup.ps1
```

macOS/Linux:

```bash
./setup.sh
```

This copies `skills/` into `~/.claude/skills/`. For how to use the skills in
Claude Code and the Claude apps, see Section 10 of the group's AI Usage
Handbook (`Handbook.docx`) in the
[AI Usage folder](https://drive.google.com/drive/folders/1kUwltm2TZ_6-ZVP84zZdFtsfkmFrRAaM)
on the group shared Drive (group members only). The same folder holds the
introductory seminar slides under `Using AI tools`.

## License

MIT — see [LICENSE](LICENSE).
