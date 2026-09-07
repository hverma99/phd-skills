---
name: paper-writing
description: Drafts and edits PSE/ChemE papers in Word using the Maravelias group template, applying the Gopen & Swan clarity/cohesion framework (subject-verb distance, nominalizations, old-before-new information flow, passive voice) as the editing lens. Use when starting a new paper, drafting a section, or editing a draft for clarity and conciseness.
---

# Paper Writing

Drafting and editing for PSE/ChemE papers written in Word using the
Maravelias group template (`../_shared/maravelias_format.md`). The editing lens is the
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
4. **Check formatting and notation** against `../_shared/maravelias_format.md` — styles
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

## House style, from the group's own papers

Derived from a targeted read of Maravelias-group papers (2016-2026) across
AIChE Journal, Computers & Chemical Engineering, IECR, Joule, RSC
Sustainability, Nature Energy, and others — full text now checked for 8+
papers (several supplied directly as PDFs, others via NSF PAR / DOE OSTI
accepted-manuscript archives; the group's own site blocks automated
fetches), verbatim abstracts for several more. Patterns below are flagged by
how many independent papers actually support them — a single-paper pattern
is a lead to verify against your specific co-authors' preference, not a
settled rule to apply blindly.

**Strongly confirmed (3+ independent papers, different first authors):**

- Open the introduction with a direct declarative statement of fact about
  the problem domain — not a throat-clearing sentence. Quantify it when the
  topic is energy/environmental ("Industrial manufacturing accounts for
  more than one third of energy use and a quarter of CO2 emissions
  worldwide"); state it as a definition for a methods paper ("Production
  scheduling of batch processes is decision-making that involves the
  batching, sequencing, and timing of activities...").
- Abstract skeleton: motivation → gap → **"In this paper/article/work/
  study, we ..."** (or the variant **"the goal of this study/paper is
  to ..."**) stating the core move → a sequential contribution list
  ("First, ... Second, ... Next, ...") → a quantified or so-what closing
  result.
- The **ordinal-enumeration-in-prose device** ("First, ... Second, ...
  Third, ... Fourth, ...") is not just an abstract habit — it's used
  wherever a short list needs stating without breaking into bullets:
  contribution lists, modeling assumptions ("For both types of problems, we
  make the following general assumptions. First, preemption of tasks is not
  allowed... Second, the processing times are deterministic..."), and
  conclusion findings alike. Prefer it over a bulleted list in prose
  contexts.
- Refer to your own contribution consistently as **"the proposed"** or
  **"the developed"** **[reformulation/approach/model/framework]** —
  both words are in active use across papers (the developed framework/
  methods/suite of tools; the proposed reformulations/approach) — but pick
  one per paper and hold it, rather than varying the label section to
  section.
- Voice is mixed, not uniformly active — and the split is meaningful, not
  random. "We" + active narrates what the paper does ("we propose," "we
  present," "we develop," "we analyze"); passive shows up specifically
  inside method-description sentences where the technique, not the authors,
  is the old/topic information ("an optimization-based approach is
  introduced," "the modified equations are adopted"). This refines Problem
  4 above for this group specifically: don't read "avoid passive" as a
  blanket rule — read it as active-for-narration, passive-for-method-
  description.
- The conclusion opens by restating the approach in one sentence, then a
  "We show/find that ..." result statement — not a generic summary
  paragraph. And it is a combined **"Discussion and Conclusion(s)"**
  section, not two separate sections — confirmed across three different
  venues (AIChE Journal, RSC Sustainability, IECR).
- When reporting a computational/optimization result, state — together, in
  one place, not scattered — the **model size** (number of equations/
  constraints, continuous variables, binary variables), the **solver name
  and version** (and modeling layer, e.g. GAMS/Pyomo version), the
  **specific type of nonlinearity present** if any (bilinear, power-law,
  logarithmic, etc. — this tells a reader what solver class is even
  applicable), and the **solve time or optimality gap actually achieved**
  ("solved to global optimality in 149 seconds using BARON (19.7.13)" /
  "The best solution, with 1% gap, is obtained in 9598 seconds using BARON
  (19.7.13)"). State explicitly how unsolved, infeasible, or excluded
  instances were handled ("Unsolved instances are excluded from the
  training and test data sets") rather than silently reporting only the
  solved ones.

**Confirmed, but genuinely venue-dependent (check against your target venue):**

- A "this paper is structured as follows" / "the structure of the paper is
  as follows" roadmap paragraph at the end of the introduction shows up
  consistently in IECR-style papers but not in the AIChE Journal or RSC
  Sustainability papers checked (which move straight from the introduction
  into numbered section headers). Include it for IECR/CACE-style venues,
  skip it for AIChE Journal/RSC-style ones unless a co-author asks for it.
- A dedicated hardware/HPC-cluster paragraph (CPU model, thread count, time
  limit) at the start of the Results section is standard in the two
  scheduling/optimization IECR papers checked, but not present in the more
  analytical/parametric AIChE Journal paper checked (which reports model
  size — equation/variable/binary counts — without naming hardware). Match
  this to how computationally intensive your own results are, not to venue
  alone.

**House vocabulary** — recognize and reuse rather than substituting a
synonym: "tightening constraints," "valid constraints," "bound tightening,"
"computational enhancements" recur across multiple scheduling/optimization
titles from this group. If your contribution is doing something similar,
prefer this vocabulary over inventing a new term for the same idea.

**Sentence complexity** (rough impression from the full texts checked, not
a rigorous count): mostly 20-35 word sentences built from one main clause
plus a single "which/that/because/since" subordinate clause — not long
compound run-ons, not clipped aphorisms.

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

Every draft should conform to `../_shared/maravelias_format.md` before being
considered done: correct Word styles applied, every figure/table/equation
reference a live Word field rather than typed text, and set/variable/parameter
styling consistent across every equation in the document.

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
