---
name: response-to-reviewers
description: Draft and refine "Response to Reviewers" documents and revision cover letters for scientific/engineering journal submissions - point-by-point rebuttals, major/minor classification, disagreement strategy, manuscript-edit suggestions, and Maravelias Group Word formatting. Use whenever preparing or revising a response to reviewers, a rebuttal, or a revision cover letter, or when analyzing a fresh batch of reviewer comments for a manuscript under review.
---

# Response to Reviewers

Guidance for drafting the point-by-point "Response to Reviewers" document (and its companion revision cover letter) that accompanies a resubmitted manuscript, in the style used by the Maravelias group. Distilled from the group's official response guideline, a dozen+ real response letters spanning multiple journals (AIChE J., Green Chemistry, CACE, J. Membrane Science, etc.), and the group's Word template.

Load `reference/examples-and-templates.md` for full worked examples (one per quadrant below), cover-letter samples, and copy-paste skeletons — pull it in whenever you need a concrete model to imitate rather than a rule to follow.

## When to use this

- A reviewer report has just come in and you need to triage it before drafting anything.
- You're writing or revising a "Response to Reviewers" / rebuttal letter.
- You're writing the short cover letter that accompanies a revised submission.
- A second (or third) round of reviews has arrived and the response must stay consistent with what was already promised in round one.

## Core principles

1. **Every point gets a response.** Silence reads as evasion. Even a reviewer's pure compliment ("this is a great manuscript") gets a one-line acknowledgment.
2. **Action taken beats response-only.** The guideline's own advice: "Good to have action taken for many (most, if possible) points; show that we took reviews seriously." When a reasonable manuscript change can address a comment — even a comment you technically disagree with — make the change and say so.
3. **Never be defensive or dismissive.** Thank the reviewer, engage with the substance, and back disagreement with evidence (calculations, citations, definitions of scope) — not with assertions of authority. See "Writing rebuttals" below.
4. **Be concrete.** Point to the exact section, equation, table, or figure. Quote the actual new/revised manuscript text rather than describing it abstractly ("we clarified this" is weak; showing the clarified sentence is strong).
5. **The manuscript is the deliverable; the response is the argument for it.** Every "Action Taken" should correspond to a real, locatable edit in the revised manuscript, highlighted yellow so the editor/reviewer can find it instantly.
6. **Match the reviewer's register.** A terse, single-paragraph review gets a proportionate response. A reviewer who writes five dense sub-questions per point gets a response that addresses each sub-question in turn (don't compress them into one vague paragraph).

## Workflow

1. **Triage.** Read the full report once before writing anything. For each point ask: (a) Is it correct/fair? (b) Does it require a manuscript change, a clarification-only response, or push-back? (c) Is it major or minor (see classification below)? (d) Does answering it require new computation, a new case study, or literature lookup — i.e., does it block on the user/PI before you can draft a response?
2. **Flag anything that needs a human call.** Major disagreements with a reviewer, claims that the reviewer found an actual error, or requests that would materially change scope/novelty claims are exactly the kind of thing this group's own process routes through a PI discussion before drafting. If you're an AI assistant doing the drafting, surface these to the user explicitly rather than silently picking a side — draft your recommended response, but flag it as a recommendation, not a fait accompli, when the stakes are high (a conceded major error, a scope dispute with a reviewer who "recommends rejection", etc.).
3. **Draft point-by-point**, following the anatomy below.
4. **Draft the cover letter** — a short, high-level summary of what changed (see "Cover letter" below), not a repeat of the point-by-point.
5. **Cross-check consistency**: section/equation/figure/table numbers cited in the response must match the actual revised manuscript after all edits land (renumbering from earlier edits ripples forward — re-verify at the end, not just as you go).
6. **Verify every "Action Taken" is yellow-highlighted in the actual revised manuscript file**, not just described in the response letter.

## Document anatomy

```
[Opening line] We thank the reviewer(s) for carefully going through our manuscript and
providing valuable feedback. Our responses and actions taken to address the comments
are presented next.

Reviewer #1:
  [reviewer's overall/summary comment, if any — italicized]
  [Response: — only if the overall comment itself warrants a reply, e.g. pure praise]

  [reviewer's comment 1 — italicized]
  Response: [rebuttal / explanation / clarification]
  Action Taken: [what changed, where] "[verbatim new/revised manuscript text, section-
  cited, with the changed words highlighted yellow]"

  [reviewer's comment 2 — italicized]
  Response: [...]
  [no Action Taken if nothing in the manuscript needed to change]

  ...

Reviewer #2:
  ...
```

Both real examples on hand (the metal-recovery-membrane paper and the multicomponent-membrane paper) open with the exact sentence above — reuse it verbatim unless there's a reason not to.

### Word formatting map (Maravelias Group template)

Base style names and equation/notation conventions (`CTM STY`, `M.1st`,
`M.Eqn`, bold/italic set-variable-parameter rules) are defined once in
`../_shared/maravelias_format.md`; the table below only adds the labels
specific to a response-to-reviewers document.

| Document element | Style / formatting |
|---|---|
| "Reviewer #1:", "Reviewer #2:", ... | `M.1st` heading style (14pt, bold, single spacing, 18pt before) |
| Body text — reviewer comments, Response, Action Taken, quoted manuscript prose | `CTM STY` (11pt Cambria, 16pt exact line spacing, 6pt before) |
| The reviewer's own comment text | *Italic*, within `CTM STY` — this is what visually separates "what they said" from "what we said" |
| `Response:` and `Action Taken:` labels | **Underlined** (not bold, not a separate heading style) then continue in the same paragraph/run with the normal-weight response text |
| Verbatim new/revised manuscript text quoted in "Action Taken" | Enclosed in curly quotes `" "`, `CTM STY`, with the specific new/changed wording **highlighted yellow** — mirrors the yellow highlighting applied in the actual revised manuscript file |
| Equations reproduced from the manuscript | `M.Eqn` style, following the manuscript's own math conventions: sets bold+upright, variables/parameters italic non-bold, subsets bold with italic non-bold sub/superscripts |
| A new figure/table introduced only in the response (rare) | `M.Fig`/`M.Fig.c` or `M.Table`/`M.Tbl.c` as appropriate |

Yellow highlighting rule (from the group's own guideline): highlight the specific words that changed, not the entire quoted passage — *unless* the addition is a wholly new, extensive block (e.g., an entire new subsection), in which case highlighting the full block (or leaving it unhighlighted with a note that it is new text) are both acceptable; use judgment based on what helps the editor scan the change fastest.

### Reviewer-comment numbering — two acceptable conventions

The group's material shows both; pick one per document and stay consistent within it:

- **Unnumbered, sequential italic paragraphs** (used in the two most recent membrane-journal examples): each distinct reviewer point is its own italicized paragraph, immediately followed by Response/Action Taken, no "1., 2., 3." markers. Works well when the reviewer's own report is unstructured running prose.
- **Numbered list** (the official guideline's own examples, and most legacy samples): `1.`, `2.`, `3.` per reviewer, mirroring the reviewer's own numbering if they numbered their comments. Easier to cross-reference later ("see our response to Reviewer 2, Comment 4") — prefer this when a reviewer has more than ~5 discrete points, or when you anticipate a second review round that will need to refer back to specific points.

If the reviewer numbered their own comments, **mirror their numbering exactly** — don't renumber.

## Classifying comments: Major/Minor × Agree/Disagree

|  | **Agree with reviewer** | **Disagree with reviewer** |
|---|---|---|
| **Major** (mistakes, substantive content, structure, novelty/contribution) | Response can be brief — a short acknowledgment is enough if the Action Taken speaks for itself. Action Taken: make the substantive changes (new analysis, new case study, restructured section, corrected results). | Response must explain, with evidence, why the reviewer's point does not hold or is out of scope. Action Taken: still make any manuscript changes that improve clarity/defensibility, even if you don't concede the core point. |
| **Minor** (typos, citation formatting, wording, clarifying questions, small suggestions) | Response: brief or none. Action Taken: make the change directly (swap a term, fix a citation, add a sentence). | Rare, but occurs for language/phrasing preferences — briefly explain the reasoning for keeping the current wording, or make the change if it costs nothing and avoids friction. |

Practical signal for **major**: the comment concerns correctness (a result might be wrong), a missing/misapplied assumption, whether the contribution is novel/sufficient, or the paper's overall structure/argument. Practical signal for **minor**: the comment is local (one sentence, one citation, one figure label) and doesn't touch the paper's claims or results.

When a reviewer explicitly recommends "reject" or challenges the paper's novelty/validity outright, that is *always* major, regardless of how it's phrased, and is exactly the case to flag to the user/PI before committing to a rebuttal position.

## Writing rebuttals (when the reviewer is wrong, mistaken, or out of scope)

A good disagreement in this group's letters follows a consistent shape:

1. **Acknowledge the point seriously** — never "the reviewer is incorrect" as an opener.
2. **Make the strongest version of the counter-argument**, grounded in something checkable: a definition of the problem being solved, a citation, a calculation, or an explicit scope statement ("this study is a methodological process-design contribution; validation against experimental/industrial data is outside its scope because...").
3. **If the reviewer has a valid partial point, concede it explicitly** and separate it from the part you're contesting — don't let disagreement on one sub-point read as dismissal of the whole comment.
4. **Still look for a manuscript improvement.** Even a full disagreement usually ends in an Action Taken: adding a paragraph that anticipates/forecloses the same objection for future readers, adding the citation the reviewer implicitly wanted discussed, or clarifying the scope statement in the text itself. A rebuttal with zero manuscript change is the least persuasive kind and should be rare.
5. **Close on common ground when possible** — e.g., agreeing the underlying phenomenon (fouling, uncertainty, nonideality, etc.) is real and worth flagging as a limitation/future-work item, even while declining to redo the analysis around it.

Reusable phrasing:
- Opening a rebuttal: *"There are two points we would like to make regarding this comment."* / *"We appreciate this concern, and would like to clarify..."* / *"Please note that this study serves as a methodological/process-design contribution; ..."*
- Conceding a point while still pushing back: *"We agree that X; however, Y remains the case because..."*
- Scope limitation: *"...is beyond the scope of this paper"* / *"...represents a promising direction for future work, which we now note in Section X."*
- When a reviewer's cited calculation genuinely turns up a mistake, own it plainly and fast: *"Thank you very much for pointing this out. We made a mistake in [X]. After the mistake was corrected, we found [result]."* Don't bury a real error in hedging.

See `reference/examples-and-templates.md` for full verbatim examples of each quadrant (Agree/Major/mistake, Agree/Major/content, Agree/Major/structure, Agree/Minor, Disagree/Major/contribution).

## Structuring the "Action Taken" for multi-location edits

When one comment requires edits in more than one place, use ordinal transitions rather than a bulleted list — this is the consistent group convention:

> *Action Taken: First, in response to the reviewer's comment on X, we have added the following text in Section 6. "..." Second, to address the reviewer's suggestion on Y, the following clarification is added in Section 6.1. "..."*

For very short additions, skip "First/Second" and just state the section and quote directly.

## Multi-round consistency

When a second (or third) round of review arrives:

- **Reference the previous round explicitly** where relevant: *"As described in our response to the original Comment 4 from Reviewer 2, ..."* — don't re-litigate from scratch.
- **Don't contradict a position already taken.** If round 1 said a validation was out of scope, round 2's response should build on that stance (or explicitly explain what changed your mind), not silently reverse it.
- **Keep terminology, notation, and section-reference style identical** across rounds — if round 1 called it "§4.2", don't switch to "Section 4.2" in round 2 (or vice versa) without reason.
- **Re-verify every section/equation/figure/table number** cited in the new response against the *current* manuscript state — earlier edits shift numbering.
- Name response files by round if keeping multiple on disk (`Response to Reviewers - Round 1.docx`, `... Round 2.docx`) so nothing is edited in place and lost.

## Cover letter (companion document)

This is the **revision** cover letter — the short note to the editor that accompanies a *resubmission*. It is a different document from the **original-submission** cover letter that goes out with a manuscript's first submission (contribution/motivation pitch, suggested reviewers, etc.) — for that, use the `cover-letter` skill instead.

A short cover letter to the editor accompanies the response (see `reference/examples-and-templates.md` for full samples). Keep it high-level — it summarizes, it does not duplicate the point-by-point:

1. Thank the reviewers; state the manuscript has been revised to address all points.
2. In 2-4 sentences (often "First, ... Second, ... Finally, ...") summarize only the *major* actions taken (new section, new case study, corrected result, major clarification) — skip minor/typo-level fixes entirely.
3. Optionally, if a review was unfair or missed something, briefly say so and why (this is the one place a *disagreement with the review process itself*, as opposed to a specific comment, belongs).
4. State that all manuscript changes are highlighted yellow in the revised file, and that responses are attached/enclosed.
5. Close: *"Please feel free to contact us if you have any questions or if you desire further information."* then the standard signature block — see the `cover-letter` skill's reference file for the current letterhead/signature block, shared by both cover-letter types.

## Pre-submission checklist

- [ ] Every reviewer comment has either a Response, an Action Taken, or both.
- [ ] Every "Action Taken" quote matches the actual revised manuscript text verbatim, with the changed words highlighted yellow in the manuscript file.
- [ ] Section/equation/figure/table references are correct against the *final* manuscript numbering.
- [ ] No disagreement reads as dismissive; every rebuttal is evidence-based and, wherever possible, paired with some manuscript improvement.
- [ ] Tone is uniformly thankful/professional, including for reviewers who were curt or harsh.
- [ ] Reviewer numbering convention (numbered vs. unnumbered) is consistent throughout the document.
- [ ] Cross-round consistency checked if this is a second/later round.
- [ ] Cover letter written at the right altitude — major actions only, no point-by-point duplication.
- [ ] Word styles applied per the formatting map (M.1st for reviewer headers, CTM STY body, italics for reviewer text, underline for Response:/Action Taken: labels, yellow highlight for manuscript-text changes).
