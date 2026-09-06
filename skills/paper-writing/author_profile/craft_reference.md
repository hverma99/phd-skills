# Craft Reference

Positive-guidance style reference at the sentence and paragraph level. Unlike
the gates (which flag violations), this file describes what good prose in this
field actually looks like, so drafting can aim at a target rather than only
avoiding a blacklist.

## Sentence length

- Target 15-25 words per sentence in methodology and results prose. Shorter
  sentences (8-12 words) are appropriate for a stated result or a claim you
  want to land hard; save them for emphasis rather than using them throughout,
  which reads as clipped.
- Sentences over 35 words are acceptable only when they're doing genuine
  coordinating work (e.g. listing parallel conditions of a theorem or
  constraint set) — not when they're two ideas joined by "and" that should be
  two sentences.
- A paragraph with every sentence the same length reads mechanically. Vary
  length deliberately: a longer explanatory sentence followed by a short one
  that states the consequence reads better than three same-length sentences in
  a row.

## Three registers

Match the register to the section; don't let one section's voice bleed into
another.

**Technical/precise — methodology, problem formulation, PINN architecture.**
Every sentence should be checkable against the equations. Prefer stating what
a term is over what it's "meant to capture." Write "the physics-residual loss
penalizes deviation from the governing PDE at collocation points" rather than
"the physics loss helps the network learn the underlying physics." Precision
here is not optional — a reader should be able to reimplement your model from
the prose alone, without needing the equations to disambiguate what a sentence
meant.

**Analytical/positioning — related work, discussion.** This register compares
and evaluates rather than states. It's appropriate to characterize a prior
method's strengths and limitations, weigh trade-offs, and state what a result
implies beyond the immediate numbers. Avoid drifting into the technical
register's flat declarative style here — positioning prose that reads like a
methods section usually means you're describing what a method does instead of
what it means that it does that.

**Direct/narrative — introduction, motivation, conclusion.** This register can
use momentum: a problem stated, its stakes, the gap, and the paper's response,
building toward the contribution statement. It tolerates more rhetorical
shaping than the other two registers, but "direct" is the operative word —
momentum is not an excuse for vagueness. A narrative sentence should still be
falsifiable; "this remains an open challenge" needs a reason, not just an
assertion.

## Calibrated claims

State claims at the strength the evidence actually supports, not the strength
you'd like it to support.

- If a case study covers three problem instances, say "across the three
  instances tested" rather than implying general applicability.
- If a speedup was observed under a specific solver, tolerance, and hardware
  configuration, name that configuration in the claim itself, or at minimum in
  the same sentence — not three paragraphs later where a skimming reader will
  miss the qualifier.
- Prefer "the results suggest" or "consistent with" when the evidence is
  correlational or limited in scope; reserve "demonstrates" and "proves" for
  claims backed by a proof or an exhaustive/definitive test.
- It is better to state a strong claim with its real scope attached than to
  state a vague claim to dodge the question of scope. "The method reduces
  energy consumption by 12% for the tested membrane configuration" is stronger
  and more honest than "the method can significantly reduce energy
  consumption."

## Reporting optimization results honestly

- Report optimality gaps as actually returned by the solver, with the
  termination criterion that produced them (e.g. "terminated at a 1.8%
  relative gap after the 3600 s time limit," not just "near-optimal").
- State the solver, version, and tolerance settings used to produce a result
  in the same place the result is reported, not only in an appendix — a
  reader evaluating whether a comparison is fair needs this next to the
  number.
- If any instance was infeasible, failed to converge, or hit a time limit
  without reaching the target gap, say so explicitly and report how many of
  the tested instances this affected. Silently dropping a failed run from a
  results table is a correctness problem, not a style one.
- When comparing wall-clock times across methods, state the hardware for both,
  since a speedup claim without matched hardware is not a claim a reviewer can
  evaluate.
