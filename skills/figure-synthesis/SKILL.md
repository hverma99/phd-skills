---
name: figure-synthesis
description: Workflow for creating non-data figures — process flow diagrams, superstructures, PINN/optimization architecture schematics, pipeline diagrams. Use when you need a conceptual or architecture figure, not a data plot.
---

# Figure Synthesis

A three-step workflow for conceptual and architecture figures: process flow
diagrams, superstructures, PINN or optimization pipeline schematics, and
similar box-and-arrow figures. This is not for data plots — convergence
curves, Pareto fronts, solver benchmark comparisons, or anything plotting
measured or computed values belongs in whatever plotting workflow you already
use (e.g. a `/viz`-style skill), since those have their own concerns around
axes, color encoding, and honest representation of data that this skill
doesn't cover.

## Step 1 — Spec

Before generating anything, write down:

- **The single message.** One paragraph stating the one thing this figure
  needs to communicate. If you can't state it in one paragraph, the figure is
  trying to do two jobs and should probably be two figures.
- **Every element the figure needs.** List every box, arrow, label, and
  grouping explicitly — every process unit, every stream, every optional vs.
  fixed connection in a superstructure; every layer, loss term, and data flow
  in an architecture schematic. This list becomes the checklist for whether
  the generated figure is complete.
- **What varies vs. what's fixed**, if relevant (e.g. in a superstructure,
  which units/connections are candidates subject to selection versus always
  present). This distinction usually needs to be visually encoded (dashed vs.
  solid, grayed vs. solid) and stated in the caption.

Skipping the spec and generating directly from a vague idea is the most common
way these figures end up needing a full redo — it's much cheaper to fix a
one-paragraph spec than a finished diagram.

## Step 2 — Generate

Prefer TikZ (or pgfplots for anything with an axis) for LaTeX-native output,
since it typesets consistently with the paper's fonts and math, and it's
well-suited to the box-and-arrow structure of process flow diagrams,
superstructures, and pipeline schematics:

- Use `tikz` libraries suited to the content: `positioning` and `arrows.meta`
  for general box-and-arrow layouts, `chains` for linear pipelines (e.g. a PINN
  forward pass into its loss terms), `calc` for precise superstructure stream
  routing.
- Match notation to the formulation section exactly (see
  `skills/paper-writing/author_profile/field_defaults_pse.md`) — a stream
  labeled \(F_3\) in the figure must correspond to \(F_3\) in the equations,
  not an unlabeled or renamed version of it.
- Keep visual encoding consistent across figures in the same paper: if dashed
  lines mean "candidate connection" in one superstructure figure, they should
  mean the same thing in every other figure in the paper, not be repurposed.
- For architecture schematics (PINN, surrogate model, optimization pipeline),
  group by function, not by chronology of when you built the pieces — inputs,
  network body, loss terms, and outputs should read left-to-right or top-to-
  bottom in an order a first-time reader would expect.

## Step 3 — Critique

Before the figure goes into the paper, check it against
`skills/paper-writing/author_profile/gate_semantic.md`'s figure-quality rules
(S16-S18):

- **One message.** Does the finished figure still communicate the single
  message from the spec, or did adding every element from the checklist bury
  it in visual noise? It's fine to cut an element from the spec's list if
  including it dilutes the point.
- **Referenced and interpreted in text.** The figure must be referenced by
  number somewhere in the prose, and that reference must say what the figure
  shows and why it matters — not just "see Figure 2" with no follow-up.
  Confirm this while the prose is still being drafted, not as an afterthought
  during integration.
- **Self-sufficient caption.** Read only the caption, without the figure or
  the body text. Does it convey what the reader needs (what's shown, what
  varies, what the reader should take away)? If not, the caption needs work
  independent of the figure itself.

If the figure fails any of these, don't patch it — go back to the spec, adjust
the single-message statement or the element list, and regenerate. A figure
that's been patched several times without revisiting its spec tends to
accumulate exactly the visual noise this step is checking for.

For a figure that already exists (inherited from a prior draft, or produced
outside this workflow), the `figure-critic` agent applies this same critique
independently.
