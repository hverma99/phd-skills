---
name: reviewer-response
description: Turns raw reviewer comments (from a journal or conference decision letter) into a categorized, point-by-point action plan and drafts the response letter. Use when you've received reviews and need to plan or write a rebuttal/response.
---

# Reviewer Response

A workflow for going from a raw decision letter to a tracked, point-by-point
response letter — without silently capitulating to a reviewer who is simply
wrong, and without losing track of any point across a revision that runs
several days.

## Workflow

### 1. Parse

Take the raw reviewer comments — pasted text or a file — and split them into
individually numbered points per reviewer (`R1.1`, `R1.2`, `R2.1`, ...).
Preserve the reviewer's own wording for each point rather than paraphrasing
at this stage; paraphrasing too early is how a subtle misreading of the
reviewer's actual objection creeps in.

### 2. Categorize

Tag every point as one of:

- **Major** — requires new analysis, a new experiment/case study, a
  derivation, or a substantive rewrite of a technical claim.
- **Minor** — clarification, wording, formatting, a missing citation, a
  notation fix.
- **Disagreement** — the reviewer's point rests on a factual error or a
  misunderstanding of the method/results. Flag these explicitly rather than
  treating them as automatically Major or Minor. A disagreement is not an
  excuse to be dismissive — it means the response needs to correct the
  record with evidence, not just comply.

For any point where the categorization itself is unclear — is this really a
misunderstanding, or is the reviewer flagging a real methodological weakness
dressed up as a factual claim — send it to the `peer-reviewer` agent for a
second opinion on whether the reviewer's objection is methodologically
valid. Don't resolve that ambiguity by assumption.

### 3. Draft action + response per point

For every point, produce:

- **Proposed action** — the specific thing that will change in the paper
  (new figure, added paragraph, corrected statement, additional case study,
  or "no change" with a justification for Disagreement points).
- **Proposed response paragraph** — respectful, specific, non-defensive.
  Always point to the exact revised location (page, line, section, or
  figure/table number) so the reviewer can verify the change without
  re-reading the whole paper. For a Disagreement point, the paragraph should
  still be respectful in tone but should not concede a point the evidence
  doesn't support — state the correction plainly and back it with the
  specific evidence (a page reference, a derivation step, a control result)
  that resolves the misunderstanding.

Delegate this drafting step to the `reviewer-response-drafter` agent, feeding
it the categorization and a description of what's actually being revised in
the paper — it should never draft a response promising a change that isn't
actually in the revised manuscript.

### 4. Track

Maintain `reviews/response_tracker.md` with one row per point: reviewer,
point number, category, status (`open` / `addressed` / `deferred`), and a
short note. Update this file as work on the revision progresses — this is
the artifact that keeps a multi-day revision from silently dropping a point
that got deprioritized on day one and forgotten by day four.

### 5. Assemble the final letter

Group the finished per-point responses by reviewer, in the standard
point-by-point format expected for AIChE Journal / Computers & Chemical
Engineering revisions: reviewer's comment (verbatim or lightly trimmed for
length), followed immediately by the response, in the reviewer's original
order. Open each reviewer's section with a short, genuine note of thanks
before the point-by-point list — but keep it brief; the letter's job is the
substance, not the pleasantries.

## Disagreement handling — do not skip this

Never let this workflow quietly convert a Disagreement into a Minor
concession just to avoid friction. When a point is flagged as a
Disagreement:

1. Get a second opinion from `peer-reviewer` on whether the reviewer's
   underlying objection is methodologically sound, even if the specific
   wording of their comment is off-base.
2. Surface the disagreement to the user explicitly, with the evidence on
   both sides, and let the user make the final call on how hard to push
   back. This skill drafts the strongest honest case for the user's
   position — it does not unilaterally decide to back down, and it does not
   unilaterally decide to fight a point the user might prefer to concede for
   strategic reasons (e.g. a minor point not worth a confrontation with an
   otherwise favorable reviewer).

## Output

- `reviews/response_tracker.md` — running status table.
- A drafted, reviewer-grouped response letter, ready for the user's edit
  pass, with every Disagreement point clearly marked for a user decision
  before submission.
