---
name: code-paper-audit
description: Cross-checks every quantitative claim, number, table, and figure in a paper draft against the code and data that actually produced it. Use before submission, or when asked "do these numbers match the code".
---

# Code–Paper Audit

Papers in this field (optimization, PINNs, membrane/wastewater case studies, LCA)
live or die on numbers: optimality gaps, solve times, error metrics, dataset sizes,
emission factors. This skill defines the workflow for verifying that every number
that appears in the manuscript is actually traceable to the code and data that
produced it — not remembered, not copy-pasted from an earlier draft, not
transcribed by hand from a spreadsheet that has since changed.

## When to use this

- Before submitting a manuscript (to any of AIChE Journal, Computers & Chemical
  Engineering, ESCAPE, FOPAM, or an AIChE conference proceedings paper).
- Whenever asked directly whether the paper's numbers match the code.
- After any late-stage change to a table, figure, or results paragraph — a
  re-audit is cheap; a wrong headline number caught by a reviewer is not.

## Workflow

1. **Extract every quantitative claim.** Walk the manuscript text, tables, and
   figure captions and pull out every number that is a *claim about a result*
   rather than a citation or a physical constant: percentages, optimality gaps,
   solve times, iteration counts, error metrics (RMSE, MAE, R²), dataset sizes
   and split fractions, LCA impact values, case-study parameter values presented
   as outcomes. Build a flat list; each entry needs a location (section, table
   number, figure number, page) and the number itself as stated in the text.

2. **Locate the producing artifact for each claim.** For each extracted number,
   find the exact script, output log, results file, or notebook cell that should
   have produced it. This means actually opening the file and finding the number
   — not assuming a script "probably" produces something in that range. For
   dataset claims, this means opening the actual data file/directory and counting
   rows/samples/splits, not trusting a docstring or an old README.

3. **Flag every discrepancy class**, at minimum:
   - **No traceable source** — a number appears in the paper with no script,
     log, or data file that produces it. This includes numbers that used to have
     a source but the script has since changed without the paper being updated.
   - **Mismatch** — the paper's number and the artifact's number disagree (this
     includes disagreements hidden by rounding that change the story, e.g. paper
     says "under 5% gap" but the log shows 5.4%).
   - **Non-regenerable figure** — a figure exists in the manuscript but there is
     no script/notebook that can regenerate it from current data (orphaned plot,
     hand-edited image, or a plotting script that no longer runs against current
     data).
   - **Dataset description mismatch** — claimed dataset size, train/test split,
     or preprocessing steps in the paper do not match what the actual data
     pipeline does.

4. **Produce a findings report grouped by severity**, e.g.:
   - **Critical** — a headline result, an abstract number, or a claim central to
     the paper's contribution is wrong or unsourced.
   - **Major** — a table/figure value is wrong or unsourced, but not one of the
     paper's central claims.
   - **Minor** — a stale decimal, a rounding inconsistency, a units mismatch that
     doesn't change the conclusion.
   - **Unverifiable** — no artifact could be found either way; explicitly do not
     guess. This category must be reported, not silently dropped.

## Delegation

Do the actual claim-to-artifact mapping and verification via the
`code-paper-auditor` agent (see `agents/code-paper-auditor.md`). Prefer running
it read-only and, where possible, in an isolated session or worktree separate
from the main editing session — its job is to report mismatches, not to "helpfully"
fix a number it thinks is wrong or regenerate a result. Keeping it isolated from
the editing session also keeps its context clean of your in-progress draft edits,
so it audits what's actually on disk rather than what you intend to write next.

After the agent reports back, review the findings yourself before changing
anything in the manuscript — a flagged "mismatch" sometimes means the code is
stale, not the paper, so don't reflexively edit the paper to match the code.
