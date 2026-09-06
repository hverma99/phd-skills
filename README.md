# phd-skills

A personal Claude Code skills/agents/commands repo for a process-systems /
chemical engineering PhD. It covers the full research workflow: literature
search and gap analysis, paper writing and figure synthesis, reviewer response,
experiment design/debugging/comparison, code-paper consistency auditing, and
PhD-milestone prep (committee meetings, proposal defense, DOE project reports).

## Inspired by

The ideas here were shaped by reviewing four public Claude Code skill/agent
repos. Nothing below is copied text — every skill, agent, and command in this
repo is written from scratch, adapted to a PSE/ChemE research workflow. See
`DESIGN.md` for more detail on what was borrowed from each and why it was
rewritten rather than reused directly.

- **[flonat/flonat-research](https://github.com/flonat/flonat-research)** —
  borrowed the idea of splitting a research workflow across skills, focused
  subagents, and rules/context files, and the specific pattern of a read-only
  auditor subagent that cross-checks a paper's claims against its supporting
  artifacts.
- **[andrehuang/academic-writing-agents](https://github.com/andrehuang/academic-writing-agents)** —
  borrowed the idea of running multiple narrow review passes in parallel over
  a draft rather than one monolithic "review my paper" pass, and of codifying
  house writing principles explicitly rather than leaving prose quality to
  taste.
- **[SNL-UCSB/paper-writing-skill](https://github.com/SNL-UCSB/paper-writing-skill)** —
  borrowed the idea of a staged writing pipeline with explicit style gates and
  a red-team-style pass before submission, and of synthesizing figures as a
  distinct step from prose drafting.
- **[fcakyon/phd-skills](https://github.com/fcakyon/phd-skills)** —
  borrowed the idea of guardrail skills around compute discipline: launching,
  debugging, reproducing, and comparing experiments as a distinct, codified
  workflow rather than ad hoc habits.

## Installation

```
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

Either script copies `skills/`, `agents/`, and `commands/` into `~/.claude/`.
Hooks are **not** installed by these scripts — see `hooks/README.md` if you
want those wired in.

## Contents

### Skills

| Skill | Description |
|---|---|
| `paper-writing` | Staged workflow for drafting a PSE/ChemE paper, from brainstorming through submission-ready prose. |
| `figure-synthesis` | Workflow for designing and generating publication-quality figures/tables from results. |
| `literature-search` | Structured search workflow for finding and triaging relevant prior work. |
| `literature-gaps` | Workflow for mapping a literature landscape and identifying the specific gap a paper fills. |
| `reviewer-response` | Workflow for drafting point-by-point responses to peer reviewer comments. |
| `proposal-committee-prep` | Prep workflow for PhD committee meetings, proposal defenses, and DOE-style project reporting. |
| `experiment-workflow` | Disciplined design/debug/compare workflow for optimization runs, PINN training, and case studies. |
| `code-paper-audit` | Cross-checks every quantitative claim in a paper against the code/data that produced it. |

### Agents

| Agent | Description |
|---|---|
| `prose-polisher` | Line-level prose editing pass against house writing principles. |
| `consistency-checker` | Cross-document/cross-section consistency checks (notation, terminology, numbers). |
| `figure-critic` | Critiques figures/tables for clarity, correctness, and publication standards. |
| `literature-scout` | Searches and triages literature for a given topic or gap. |
| `gap-analyst` | Synthesizes a literature landscape into an explicit, defensible gap statement. |
| `reviewer-response-drafter` | Drafts responses to individual reviewer comments. |
| `peer-reviewer` | Simulates a peer reviewer pass, anticipating objections. |
| `bibliography-auditor` | Verifies citations/BibTeX entries against the claims they support. |
| `code-paper-auditor` | Read-only mapping of quantitative claims to producing code/data artifacts. |

### Commands

| Command | Description |
|---|---|
| `/lit-search` | Run a literature search on a given topic. |
| `/lit-gaps` | Run a literature-gap analysis and produce a gap statement. |
| `/respond-reviewers` | Draft point-by-point responses to a reviewer letter. |
| `/xray` | Cross-check paper claims against code/data (code-paper-audit). |
| `/factcheck` | Verify citations/BibTeX against cited claims. |
| `/fortify` | Pre-submission strengthening pass: audit, weakest-ablation check, reviewer objections. |

## Usage examples

- "Find papers on PINN-based surrogate modeling for DAE-constrained
  optimization published in the last three years."
- "/respond-reviewers draft a response to Reviewer 2's comment questioning our
  optimality gap claim in Table 4."
- "Why is my PINN training loss diverging after epoch 200 — help me debug it."
- "Audit Table 3 against my Pyomo output logs before I submit to Computers &
  Chemical Engineering." (`/xray .`)
- "/lit-gaps summarize the gap between our decomposition approach and recent
  membrane network optimization literature."
- "/fortify AIChE Journal — what's the weakest part of this submission before
  I send it in?"

## Customize

Writing style, tone defaults, and venue-specific formatting expectations live
in `skills/paper-writing/author_profile/`. Edit that as your preferences and
target venues evolve — it's the one place meant to accumulate personal
customization rather than being treated as fixed reference content.

## License

MIT — see `LICENSE`.
