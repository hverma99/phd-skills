---
name: paper-writing
description: Drafts and edits PSE/ChemE papers in Word using the Maravelias group template, applying the Gopen & Swan clarity/cohesion framework (subject-verb distance, nominalizations, old-before-new information flow, passive voice) as the editing lens. Use when starting a new paper, drafting a section, or editing a draft for clarity and conciseness.
---

# Paper Writing

Drafting and editing for PSE/ChemE papers written in Word using the
Maravelias group template (`maravelias_format.md`). The editing lens is the
Gopen & Swan framework for scientific writing clarity — not an invented
rulebook, but the same four-problems/four-fixes framework taught in Duke's
Scientific Writing Workshop (Nathan Sheffield, Duke IGSP, based on Gopen &
Swan, *The Science of Scientific Writing*, 1990). Apply it as a mechanical
lens on every paragraph, not as background theory to keep in mind.

## Pipeline (condensed)

1. **Scope it before drafting.** In a sentence or two each: what claim is
   this paper/section making, what evidence in the paper backs it, what's the
   target venue/section and rough length. Don't start prose without this —
   it's the cheapest place to catch an unsupported claim or a missing result.
2. **Draft.** Formulation/methodology first (most stable notation), then
   results from the actual numbers, then related work, then the
   introduction (rewritten once results are known — a first-pass intro
   written before results exist routinely over- or under-claims), then the
   abstract (assembled last from the finished introduction and results).
3. **Edit** every paragraph against the Four Problems / Four Fixes below.
4. **Check formatting and notation** against `maravelias_format.md` — styles
   applied correctly, captions/cross-references are Word fields not typed
   text, set/variable/parameter styling consistent.
5. **Compress** toward the target length using the operations below.

## The editing lens: Four Problems

Not the complexity of the topic — these four things are what actually make
scientific prose hard to read.

**1. Subject and verb too far apart.** Readers expect the doer of an action
right next to the action itself. A long, clause-modified subject ("The
assumptions that X, that Y, and that Z... represent oversimplifications")
buries the verb so far past the subject that the reader has to hold the
whole subject in memory before finding out what it does.

**2. Nominalizations standing in for verbs.** A nominalization is an action
expressed as a noun instead of a verb ("the assumption," "an
oversimplification" instead of "assumes," "oversimplifies"). Readers expect
actions in verbs; burying the real action in a noun phase makes the sentence
do more work to parse. Nominalizations aren't always wrong — one used to
summarize the action of the *previous* sentence is a legitimate linking
device ("We analyzed the data with regression and clustering. This analysis
revealed..."). The defect is using a nominalization to introduce a *new*
action rather than to refer back to one already stated.

**3. Poor flow — old information not placed first.** A cohesive sentence
opens with something the reader already knows (from the previous sentence or
general context) and closes with the new information it's contributing.
Violating this — opening with an unfamiliar idea, or ending on a
backward-linking detail — breaks the chain a reader uses to follow an
argument across sentences and paragraphs.

**4. Passive voice used without regard to the above.** Passive voice is not
inherently unscientific, and most journals' actual guidance is narrower than
"never use passive": use passive when it's what puts old information first
("The proposed method was compared against three baselines" — reader already
knows what "the proposed method" is) and active when the old information is
the actor ("We compared the proposed method against three baselines"). The
defect is defaulting to passive out of habit rather than choosing voice
based on which word needs to lead the sentence.

## The fix: Four Techniques

Applied in this order tends to work best — omitting words first often
removes the nominalization or passive construction that the later steps
would otherwise have to fix.

1. **Omit unnecessary words.** "It is absolutely vital that we..." →
   "We must..."; "There were five instances that failed to converge..." →
   "Five instances failed to converge."
2. **Put actions in verbs.** Find nominalizations and convert them unless
   they're doing legitimate back-reference work (see Problem 2). "The
   quantification of the gap was performed" → "We quantified the gap."
3. **Place verbs near subjects.** Rewrite a long, clause-modified subject so
   the verb follows immediately, moving the modifying clauses after: "DNA in
   repeat regions or with long homopolymer runs causes sequencing errors" →
   "DNA causes sequencing errors when it is in repeat regions or has long
   homopolymer runs."
4. **Put familiar information first.** Reorder or reword each sentence so it
   opens with what the previous sentence already established and closes with
   the new contribution. Self-check: highlight the subject of every sentence
   in a paragraph — if the subjects jump between unrelated things instead of
   tracking the paragraph's actual topic, the paragraph needs reordering,
   not just word-level polish.

### PSE-domain examples

- Before: "The optimality gap reported by the solver being under 2% is a
  result of the tightened bound." → After: "The tightened bound reduced the
  solver's reported optimality gap below 2%." (nominalization → verb,
  familiar-first)
- Before: "A significant reduction in specific energy consumption was
  achieved by the optimized network configuration." → After: "The optimized
  network reduced specific energy consumption by 14%." (passive without
  reason → active, unnecessary words cut, vague claim made specific)
- Before: "The assumption that the feed composition remains constant across
  all operating points is an oversimplification of the actual process
  variability." → After: "Assuming constant feed composition across all
  operating points oversimplifies the process's actual variability."
  (nominalization → verb, subject-verb distance reduced)

## Compression (toward a target length)

Compress by restructuring, not deleting — say the same thing in less space,
not less. In order of how often each applies:

1. Collapse a bulleted list of short parallel items into prose, unless items
   need independent later reference or parallelism itself carries meaning.
2. Cut throat-clearing openers ("It is important to note that X has a
   significant effect on Y" → "X significantly affects Y").
3. Merge a stated result with its immediately-restated interpretation into
   one sentence.
4. Replace a step-by-step derivation walkthrough with a pointer to an
   appendix or supporting information; keep only the result and its role.
5. Tighten every figure/table caption to its single message — not a
   restatement of axis labels or methodology already in the text.
6. Drop repeated re-explanations of a standard tool/method after its first
   mention (don't re-define Pyomo or IPOPT every time they're named again).

## Formatting and notation

Every draft should conform to `maravelias_format.md` before being considered
done: correct Word styles applied, every figure/table/equation reference a
live Word field rather than typed text, and set/variable/parameter styling
consistent across every equation in the document.

## Collaboration

Use Word's Track Changes for any edit pass on a draft that already has
co-author input, and margin Comments for anything that needs a decision
rather than a silent edit. Keep a simple version-naming convention
(`manuscript_vN_<initials>.docx`) so it's unambiguous which copy is current
when multiple people are editing.

## Known gap

Citation/bibliography checking elsewhere in this repo (`bibliography-auditor`
agent, `/factcheck` command) assumes a `.bib` file, which doesn't apply to a
Word-drafted paper using EndNote or Zotero. That needs a separate pass — not
addressed by this skill.
