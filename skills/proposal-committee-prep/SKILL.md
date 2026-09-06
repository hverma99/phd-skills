---
name: proposal-committee-prep
description: Prepares materials for PhD milestones — committee meetings, prelim/proposal defense, DOE quarterly reports. Use when preparing slides, anticipating committee questions, or drafting a progress report.
---

# Proposal / Committee Prep

Three related sub-workflows for the recurring, non-paper deliverables a PhD
in this program actually has to produce: committee meeting updates, the
proposal/prelim defense, and DOE quarterly reports. Unlike the other skills
in this repo, this one has no direct analog in the public repos it was
synthesized from — it's specific to this program's structure and this
project's funding obligations.

## (a) Committee Meeting Prep

Given recent results and progress notes, produce:

- **A structured update**, organized as: goals set at the last meeting, what
  worked, what didn't (including negative or inconclusive results — a
  committee meeting is not a venue for hiding failed directions, and a clean
  narrative with no dead ends reads as either unlikely or underexplored),
  what's planned next, and a short list of open questions to actually put to
  the committee (not rhetorical ones — genuine points where their input
  would change your direction).

- **Anticipated committee questions with draft answers.** Generate these
  tuned to an interdisciplinary committee: some members will be deep in
  optimization/PSE and will push on formulation details, solver choices, and
  convergence/scalability claims; others may be process-side experts with
  limited patience for optimization jargon, or from an adjacent area (e.g.
  membrane science, environmental engineering) with no optimization
  background at all. For each anticipated question, draft:
  - A technically precise answer for the optimization-literate members.
  - A plain-language reframing of the same answer — what the result means
    for the actual process/system, without leaning on notation — for
    members who won't follow a formulation-level explanation. A good
    plain-language answer explains *why the result matters*, not just a
    restatement of the technical answer with the symbols removed.

## (b) Proposal / Prelim Defense Prep

Given a proposal draft:

- **Run a "hostile committee member" pass.** Read the central thesis claim
  and actively look for the strongest objection a skeptical committee member
  would raise — not surface nitpicks about wording, but structural
  challenges: Is the central claim actually falsifiable within the proposed
  work? Does the proposed validation actually test the claim, or something
  weaker? Is there a simpler baseline that might already achieve the claimed
  benefit?
- **Check scope against a thesis timeline.** Flag if the proposed work is
  either too ambitious (would require several more theses' worth of results
  to actually deliver what's claimed) or too thin (could be finished in a
  fraction of the remaining timeline, leaving the committee to ask "then
  what's the rest of the thesis"). Be concrete: map proposed chapters/aims to
  a rough time budget against the time actually remaining before the
  expected defense.
- **Draft a slide outline** — the standard defense structure (motivation,
  gap, thesis statement, completed work, proposed work with milestones,
  timeline, risks/contingencies) — populated with the actual content from
  the proposal draft, not generic placeholders.

## (c) DOE Quarterly Report Drafting

Given raw progress notes for the quarter, draft a report in the terse,
milestone/deliverable-tracking format typical of DOE-funded project reports:

- **Accomplishments this quarter** — specific, evidence-backed statements
  tied to the funded scope of work, not a general activity log.
- **Milestones met / at risk** — for each milestone in the project's
  statement of work, report status against it. Never mark a milestone
  "complete" or "met" unless the underlying evidence in the progress notes
  actually supports full completion. If the notes describe partial progress,
  the correct status is "in progress" or "at risk" with a stated reason, not
  a rounded-up "complete" — a milestone marked complete on shaky evidence is
  a real risk to the project's standing with the program officer, not just a
  wording nicety.
- **Plans for next quarter** — concrete, tied to what's realistically
  achievable given current progress, not a restatement of the original
  project plan regardless of where things actually stand.

Before finalizing, do one pass specifically checking for overclaiming:
for every "complete" or "achieved" statement in the draft, verify the
progress notes actually contain evidence for it (a result, a test outcome, a
delivered artifact) rather than an intention or a plan. Downgrade any
statement that doesn't clear this bar.

## Notes

- All three sub-workflows should be run directly (no dedicated subagent) —
  they depend heavily on this project's specific context and the user's own
  judgment about scope and risk, which is harder to hand off cleanly than a
  literature search or a reviewer-response draft.
- When in doubt about how far the evidence in the user's notes actually
  supports a claim, ask rather than round up — this applies to committee
  answers, defense claims, and DOE milestone status alike.
