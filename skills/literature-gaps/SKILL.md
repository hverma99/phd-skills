---
name: literature-gaps
description: Analyzes an assembled literature set to identify genuine gaps, positions the current work against it, and flags overclaiming. Use for related-work sections, novelty framing, or answering "what's actually new here?"
---

# Literature Gaps

A workflow for turning a pile of related papers into an honest answer to "so
what's actually new about what I'm doing" — including the uncomfortable
answer "not much, here's the paper that already did it."

## Inputs

Either:

- A `literature/<topic>.md` table produced by `skills/literature-search`, or
- A hand-curated list of papers the user already knows about (pasted
  citations, a folder of PDFs, a `.bib` file) — this skill does not require
  having run the search skill first.

Also useful, if available: a short description of the user's own approach
and setting (the specific problem structure, constraints, data regime) to
check the literature against.

## Workflow

1. **Delegate the reasoning.** Hand the literature set and the user's
   described approach to the `gap-analyst` agent. Gap analysis requires
   holding many papers' assumptions in mind at once and cross-checking them
   against each other and against the user's setting — better done as a
   focused subagent pass than inline.

2. **Cluster by approach/assumption, not by topic label.** Group papers by
   what they actually assume or require, not by which sub-topic keyword they
   share. Two papers both tagged "membrane superstructure optimization" can
   belong in different clusters if one assumes fixed module costs and the
   other treats them as design variables.

3. **State what each cluster cannot handle.** For every cluster, write down
   the specific assumption or requirement that may not hold in the user's
   setting — concretely, not generically. Examples of the right level of
   specificity:
   - "Assumes a convex feasible region; the user's disjunctive membrane
     module selection is not convex."
   - "Requires a differentiable surrogate for the process model; the user's
     black-box CFD-derived flux correlation isn't one."
   - "Validated only on synthetic or lab-bench data; never tested against
     real plant/pilot data with the noise and missing-data structure the
     user actually has."
   - "Optimizes cost only; does not incorporate an LCA or multi-objective
     environmental term the user's problem requires."

4. **Find the specific combination no cluster covers.** The real gap is
   rarely "nobody has done X" — it's usually "nobody has done the
   combination of X and Y and Z together." State that combination precisely.
   If every individual piece of the user's approach appears somewhere in the
   literature, the gap claim rests on the combination or the setting, and the
   positioning paragraph needs to say so honestly rather than imply any
   single piece is unprecedented.

5. **Cross-check for a near-miss before concluding the gap is real.** Before
   writing the gap up as genuine, explicitly look for the one paper that
   comes closest to doing the same combination — check it more carefully
   than the rest of the pile. This is the step most likely to be skipped
   under time pressure, and skipping it is exactly how a paper ends up with
   a novelty claim a reviewer shoots down in the first round.

6. **Draft the positioning paragraph.** Produce a draft paragraph suitable
   for a related-work or introduction section, written with honest hedging —
   "to our knowledge", "the closest prior work is X, which differs in that
   Y" — rather than absolute claims ("no prior work has considered...")
   unless the search genuinely turned up nothing close.

7. **Flag non-novelty explicitly when found.** If the analysis concludes the
   claimed gap is not actually a gap — a specific existing paper already
   covers the combination the user thought was new — say so plainly, name
   the paper, and explain the overlap. This skill exists partly to catch this
   before a reviewer does. Do not soften a genuine overlap finding into a
   vague "related work exists" note; name the paper and the overlap
   specifically enough that the user can decide whether to reframe the
   contribution or drop the claim.

## Output

- A cluster-by-cluster gap breakdown (assumption/requirement per cluster).
- The specific uncovered combination, if one exists.
- A draft positioning paragraph.
- An explicit novelty verdict: gap appears real / gap is partially covered by
  [paper] / gap is not real, already covered by [paper].

## Notes

- Pairs naturally with `skills/literature-search` (consumes its output table)
  but is fully usable standalone on a hand-curated list — don't require the
  user to run a full search first if they already know their field well
  enough to hand you the relevant papers directly.
- The value of this skill is proportional to how willing it is to say "this
  isn't novel." A gap analysis that always confirms novelty is not doing its
  job — treat a clean "no gap found" or "overlap found" result as a valid and
  useful outcome, not a failure to find something.
