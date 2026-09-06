---
description: Pre-submission strengthening pass — audit numbers, find the weakest ablation gap, anticipate reviewer objections.
argument-hint: [optional target venue, e.g. "AIChE Journal", "Computers & Chemical Engineering", "ESCAPE", "FOPAM"]
---

Run a pre-submission strengthening pass on the current paper. If `$ARGUMENTS`
names a target venue, tailor steps (b) and (c) to that venue's typical review
standards and scope expectations; otherwise infer the likely venue from the
manuscript itself (or ask if genuinely ambiguous) among AIChE Journal, Computers
& Chemical Engineering, ESCAPE, FOPAM, or an AIChE conference proceedings paper.

Do the following, in order:

1. **Run `code-paper-audit`** (see `skills/code-paper-audit/SKILL.md` / `/xray`)
   against the current paper. Surface any Critical or Major findings first —
   these should be resolved before anything else in this pass matters.

2. **Identify the weakest ablation or case-study gap.** Using the
   experiment-design half of `skills/experiment-workflow/SKILL.md`, look at the
   claims the paper makes and the ablations/case studies actually included, and
   name the single most important missing comparison or ablation — the one a
   sharp reviewer is most likely to ask for. Propose the strongest additional
   case study or ablation to add if time allows, stated concretely enough to
   act on (what varies, what's held fixed, what result would strengthen vs.
   undercut the claim).

3. **Run a peer-reviewer pass.** Anticipate the top 3–5 objections a reviewer
   at the target venue would raise (e.g., a Computers & Chemical Engineering
   reviewer pressing on solver reproducibility and computational cost reporting;
   an AIChE Journal reviewer pressing on physical interpretability and
   generalizability beyond the studied case; an ESCAPE/FOPAM reviewer pressing
   on novelty relative to closely related recent work). For each objection,
   note whether the current draft already addresses it, and if not, what
   specific change (added sentence, added ablation, added limitation statement)
   would address it.

4. **Summarize as a pre-submission checklist** — a short list of concrete,
   checkable items (e.g., "[ ] Table 3 gap values re-verified against solver
   logs," "[ ] add ablation on physics-loss weight below 1e-3," "[ ] address
   reproducibility of Gurobi run times by reporting hardware/version") that the
   user can work through before submitting.
