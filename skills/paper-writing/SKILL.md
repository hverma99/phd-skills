---
name: paper-writing
description: Disciplined pipeline for drafting, structuring, and polishing a research paper or thesis chapter — brainstorming through submission-ready compression. Use when starting a new paper, drafting a section, reviewing a draft for style/consistency, or compressing to a page limit.
---

# Paper Writing

A five-stage pipeline for taking a paper from a rough idea to a submission-ready
draft. The stages are meant to be run roughly in order, but you will loop back —
especially between drafting and integration — as the paper's actual content
sharpens your understanding of what it's arguing.

The pipeline exists because papers in this field fail less often from bad
science than from bad sequencing: writing the introduction before the results
are final, skipping a consistency pass so notation drifts across sections, or
compressing prose by deleting content instead of restructuring it. Each stage
below has a specific failure mode it's designed to prevent.

## Stage 1 — Brainstorming

Before opening the editor, work through `brainstorming_guide.md`. It's a set of
~25-30 questions grouped into phases (motivation, contribution, technical
approach, evaluation design, positioning, logistics) that force you to commit
to decisions you'd otherwise make implicitly and inconsistently while drafting.

The output is a `project_context.md` file for this specific paper — not a
generic template, but the actual answers: what the claims are, what the
contributions are, the target venue and page budget, what related work you're
positioning against, and what figures/tables you plan to build the results
around. Keep this file next to the manuscript. Every later session — yours or
an agent's — should read it before touching the draft, so decisions made in
week 1 don't get silently overwritten in week 6.

## Stage 2 — Architecture

Turn `project_context.md` into a section outline before writing prose:

- **Claim-to-section mapping.** Every contribution claimed in the introduction
  needs a home — a specific section and, ideally, a specific figure or table —
  where it gets substantiated. If a claim has no assigned home, either cut the
  claim or add the section.
- **Figure/table plan.** List every planned figure and table with its one-line
  message before generating any of them (see `skills/figure-synthesis` for
  non-data figures). A figure without a predetermined message becomes a figure
  nobody can write a caption for.
- **Page budget allocation.** Split the venue's page limit across sections
  proportional to their argumentative weight, not proportional to how much
  work they took. A case study that took three months of solver runs may still
  deserve less space than the problem formulation if the formulation is the
  actual contribution.

## Stage 3 — Section Drafting

Draft in this order, not in reading order:

1. **Draft-0 Introduction.** A rough, disposable pass — just enough to orient
   yourself and any collaborators. It will be wrong in places; that's fine.
2. **Problem Formulation / Methodology.** This is usually the most stable part
   of a PSE optimization paper — the model, the decision variables, the
   constraint structure, the PINN architecture — and drafting it early gives
   you fixed notation to draft everything else against.
3. **Case Study / Results.** Write this from the actual numbers, figures, and
   solver logs, not from what you expected to find. Report what happened,
   including negative or partial results.
4. **Related Work.** Easier to position honestly once you know exactly what
   your method does and does not achieve.
5. **Final Introduction.** Rewritten from scratch against the real results and
   related work. You cannot write a sharp introduction before you know what
   the paper actually shows — a Draft-0 introduction written on hope routinely
   claims things the results don't support, or undersells things they do.
6. **Abstract.** Written last, compressed from the final introduction and the
   results section. It is the most-read part of the paper and should be
   assembled, not drafted fresh.

Every edit made during drafting should be checked against
`author_profile/gate_mechanical.md` — it's fast and mechanical enough to run
after every section, not just at the end.

## Stage 4 — Integration

Once every section has a full draft, do a cross-section consistency pass
before polishing prose further:

- Notation is identical everywhere the same quantity appears (a symbol defined
  in the formulation section is not silently redefined in the case study).
- The symbol table (if the venue/paper has one) matches actual usage in the
  text — no symbols used but not listed, no symbols listed but not used.
- Terminology is consistent (don't call the same object a "module" in one
  section and a "unit" in another).
- Figure and table numbering is continuous, and every cross-reference
  (`Fig. 3`, `Table 2`) points at a label that exists.

This is also the point to run the full `red_team_protocol.md` pass — a cold,
adversarial read of the whole draft — rather than only spot-checking sections
in isolation.

## Stage 5 — Compression

Once the draft is complete and internally consistent, compress it toward the
venue's page or word budget using the operations in
`author_profile/compression_patterns.md`. Compression is restructuring, not
deletion: the goal is to say the same thing in less space, not to say less.
Re-run `gate_mechanical.md` after compression — cutting sentences is a common
source of new inconsistencies (dangling cross-references, orphaned notation
that was only defined in a sentence you just removed).

## Before Submission

Run the full red-team pass (`red_team_protocol.md`) one more time on the final
compressed draft. It applies both gates:

- `author_profile/gate_mechanical.md` — fast, rule-based, and gate-able by
  grep. Run this constantly.
- `author_profile/gate_semantic.md` — slower, requires actual reader judgment
  (does the abstract's claim match the results, does every figure carry one
  message). Run this before any submission or major revision, not on every
  edit.

## Domain Defaults

`author_profile/field_defaults_pse.md` holds this project's conventions for
notation, DAE-constrained formulations, PINN loss-term naming, solver
reporting, and venue-specific quirks (AIChE Journal, Computers & Chemical
Engineering, ESCAPE, FOPAM). It is intentionally a living document — edit it
as your conventions evolve or as a new venue imposes new constraints, rather
than treating it as fixed policy.
