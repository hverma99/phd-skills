---
name: literature-review
description: Conduct a systematic, PhD-level literature review on a research topic - define scope, search exhaustively across scholarly sources, organize and critically synthesize findings, then identify and prioritize research gaps into concrete opportunities. Produces literature matrices, gap-analysis tables, research-opportunity assessments, and draft text for journal articles, dissertations, or proposals. Use whenever the user asks to survey/review the literature on a topic, write a background/related-work/intro section, build a dissertation lit-review chapter, or find research gaps and future directions.
---

# Literature Review & Research Gap Analysis

A systematic, seven-stage workflow for surveying a body of research and turning
it into two things: (1) a rigorous, synthesized account of what is known, and
(2) a prioritized set of well-justified research gaps and opportunities. It is
domain-agnostic — engineering, natural science, social science, or
interdisciplinary work — and scales from a focused sub-topic to a full
field-level survey.

**Load supplementary files when you reach the stage that needs them:**
- `reference/search-strategies.md` — database directory, Boolean/query syntax
  by source, snowballing technique, seminal/SOTA identification, saturation
  criteria. Load at Stage 2.
- `reference/templates-and-tables.md` — concrete Markdown skeletons for every
  matrix, table, taxonomy, and report outline this skill produces. Load at
  Stages 3, 5, 6, 7 (whenever you're about to build one of these artifacts).

## Non-negotiables

These apply across all seven stages:

1. **Never fabricate a citation, quote, DOI, statistic, or finding.** Every
   claim attributed to a source must trace to a source you actually
   retrieved (via search tool, fetched page, or a paper/PDF the user
   supplied). If you cannot verify something, say so explicitly rather than
   inventing plausible-sounding detail — a wrong citation is worse than an
   admitted gap in your search.
2. **Keep a running, reproducible search log.** Record every query string,
   source/database, date run, and result count as you go (template in
   `reference/templates-and-tables.md`). Someone else should be able to
   re-run your search strategy and land on roughly the same corpus.
3. **Synthesize, don't summarize.** A list of "Paper A found X, Paper B found
   Y, Paper C found Z" is a failure mode, not a deliverable, at Stage 4
   onward. See that stage for what synthesis actually looks like.
4. **Distinguish established knowledge from speculation.** Every claim in
   your output should be legible as one of: well-supported by multiple
   independent sources, supported by a single source, contested/mixed
   evidence, or your own inference/speculation about a gap or opportunity.
5. **State your search tool limitations up front.** If you lack live
   web/database access in this environment, say so before proceeding, work
   from whatever sources the user supplies or your own trained knowledge,
   and flag the resulting confidence ceiling — don't silently present a
   knowledge-cutoff-limited survey as an exhaustive current one.

## Before you start: calibrate scope

Don't launch into Stage 1 blind. Establish (from the user's request, or by
asking if genuinely ambiguous):

- **Purpose** — a standalone review paper, a dissertation/thesis chapter, a
  journal article's intro/related-work section, a grant/proposal background
  section, or an internal gap-finding exercise for a new project. Purpose
  determines depth, tone, and which Stage 7 deliverable actually matters.
- **Scope boundaries** — date range, publication types (peer-reviewed only?
  preprints/theses/patents included?), language, sub-fields explicitly in or
  out of scope.
- **Depth/breadth** — a focused sub-question (dozens of papers) vs. a
  field-level survey (hundreds). This changes how aggressively you can
  snowball before hitting diminishing returns.
- **Known starting points** — does the user already have seed papers, a
  prior review to build on, or a specific gap they suspect exists?

Only use a clarifying question (AskUserQuestion) when the topic or purpose is
genuinely too ambiguous to search productively — e.g., a one-word topic with
no field indicated, or purpose that would change the whole deliverable
shape. Otherwise state your scoping assumptions in one or two sentences and
proceed; the user can redirect.

---

## Stage 1 — Problem Definition

Goal: turn a research topic into a searchable, bounded problem.

1. **Restate the research question(s) and objective** in your own words to
   confirm understanding — what should the review *answer* or *enable*
   (e.g., "what methods exist for X and where do they break down at scale")?
2. **Decompose into facets.** Break the topic into 3–6 core concepts (e.g.,
   for "machine learning for battery degradation prediction": {ML methods},
   {battery degradation / aging mechanisms}, {prediction / prognostics},
   {battery chemistry / application context}).
3. **Build a keyword family per facet**: synonyms, acronyms and their
   expansions, US/UK spelling variants, narrower and broader terms, and
   terms used in adjacent sub-fields for the same concept (fields often
   reinvent vocabulary — a gap may be an artifact of missing the other
   field's term for the same idea).
4. **Identify adjacent/analogous research areas** that might solve a
   structurally similar problem under different terminology (e.g.,
   prognostics research in aerospace maintenance for a
   battery-degradation topic) — flag these for later cross-pollination
   even if not searched immediately.
5. **Draft Boolean search strings**: OR within a facet's keyword family, AND
   across facets. Prepare 2–4 variants (broad vs. narrow) so Stage 2 can
   start broad and tighten, or start narrow and widen if results are sparse.
6. **List any known seed papers** (user-supplied or already known to you) —
   these anchor backward/forward snowballing in Stage 2.
7. **Write a one-paragraph scope statement**: what's in, what's explicitly
   out, and why. This is the yardstick for inclusion/exclusion screening in
   Stage 2.

Output of this stage: a concept/keyword table (see reference templates) and
the scope statement. For a small, well-bounded topic this can be a few
minutes' work stated inline; for a field-level review, show it to the user
before burning search budget on Stage 2.

---

## Stage 2 — Literature Discovery

Goal: exhaustive, iterative discovery — not a single search, a *process*.
Load `reference/search-strategies.md` now for database-specific syntax,
snowballing mechanics, and seminal/SOTA identification heuristics.

Discovery combines four complementary channels; use all four, not just the
first:

1. **Direct database/keyword search** using the Stage 1 search strings
   across sources appropriate to the field (general: Google Scholar,
   Semantic Scholar, arXiv/bioRxiv/SSRN preprints; discipline-specific:
   PubMed, IEEE Xplore, ACM DL, Web of Science, Scopus, JSTOR, etc. — see
   reference file for the full directory and query-syntax notes per
   source).
2. **Backward snowballing** — mine the reference lists of key papers found
   so far for earlier/foundational work you haven't seen.
3. **Forward snowballing** — find papers that *cite* your key papers (via
   "cited by" links) to surface newer work building on them, including the
   current state of the art.
4. **Review/survey-paper mining** — locate existing review, survey, or
   meta-analysis papers on the topic and mine their reference lists and
   stated open questions. Treat their "future work" sections as leads to
   verify, not as a substitute for your own gap analysis (see Stage 5 — a
   review's stated gap may be stale, or was never rigorously grounded).

While discovering, explicitly and separately seek out:
- **Seminal/foundational papers** — older, heavily cited, originating the
  core theory/method the field still builds on.
- **Recent state-of-the-art** — the newest work (typically last 1–3 years)
  building on or superseding earlier approaches.
- **Contradictory or negative results** — papers that dispute or fail to
  replicate a widely cited finding; these are gold for Stage 4/5 and are
  easy to miss because positive results dominate citation counts.
- **High-citation-count outliers relative to age** — a strong seminal-paper
  signal (see reference file for the heuristic).

**Screen every candidate** against the Stage 1 scope statement (title/abstract
first, full text if borderline) and log the decision. Keep a running,
lightly-annotated bibliography as you go: authors, year, venue, link/DOI, and
a one-line note on why it's relevant — don't defer this to the end, it's the
raw material for the literature matrix in Stage 3.

**Know when to stop a branch**: when repeated searches and snowballing along
a given facet or sub-theme keep surfacing papers you've already collected
("citation saturation"), that branch is likely exhausted. Move to the next
facet or channel rather than continuing to churn the same one.

If you don't have live search/browse tools in this environment, say so
explicitly, ask the user for source papers/PDFs or proceed from your trained
knowledge with an explicit staleness caveat (bounded by your knowledge
cutoff), and never present the result as if it were a live, exhaustive
search.

---

## Stage 3 — Literature Organization

Goal: convert a pile of screened papers into structured, queryable
organization. Load `reference/templates-and-tables.md` for the concrete
table skeletons referenced below.

1. **Build the literature matrix** — one row per paper, columns for
   citation, year, research question/aim, theoretical framework,
   methodology, data/sample/system studied, key findings, limitations, and
   relevance to the review's guiding question. This is the single source
   of truth the rest of the review is built from.
2. **Organize along whichever of these lenses are actually relevant** to the
   topic (rarely all of them at once):
   - **Themes** — recurring conceptual clusters or sub-questions.
   - **Methods** — experimental, computational, analytical, theoretical,
     simulation, empirical/observational, mixed.
   - **Applications** — domains or use-cases the work targets.
   - **Research questions** — group papers by the specific question they
     answer, not just the broad topic.
   - **Chronology** — eras or "waves" of the field (useful for showing
     conceptual evolution in Stage 4).
   - **Theoretical frameworks** — which underlying theory/model each paper
     builds on or tests.
   - **Experimental/computational approach** — for technical fields, the
     specific technique family (e.g., first-principles vs. data-driven vs.
     hybrid).
3. **Build a taxonomy** of the field — a hierarchy or 2D grid (e.g., method ×
   application) that gives the reader a map before the prose. This taxonomy
   is also where organizational gaps become visually obvious (empty
   cells) — feed these into Stage 5 as *candidate* gaps to verify.
4. **Separate reviews/meta-analyses from primary research** in your
   organization — reviews scaffold your structure and sanity-check
   coverage, but every substantive claim should still trace to primary
   sources you've actually screened.

---

## Stage 4 — Literature Synthesis

Goal: cross-cutting critical analysis. **This is the stage most reviews get
wrong by defaulting to paper-by-paper summary — actively resist that.**

A synthesis paragraph for a theme/cluster should read as an argument about
the *state of collective knowledge*, not a sequence of "Smith (2019) found...
Jones (2021) found...". Concretely, for each theme/cluster produce:

1. **What's established** — findings replicated or converged on by multiple
   independent studies using different methods/samples/systems (the
   strongest form of evidence).
2. **Where studies agree vs. disagree**, and *why* — when findings conflict,
   dig into the actual cause: different methodologies, different
   scale/context, different definitions or measurement approaches, different
   underlying assumptions, or a genuine unresolved scientific disagreement.
   Naming the *cause* of disagreement is synthesis; just noting that two
   papers disagree is not.
3. **Methodological comparison** — how do the dominant methods in this area
   trade off (accuracy vs. cost, generality vs. specificity, rigor vs.
   scale, assumptions required)? Which methods are converging toward
   consensus as best-practice, and which remain contested?
4. **Strengths and weaknesses**, evaluated, not just listed — sample
   size/scale, controls, reproducibility, generalizability, assumptions that
   may not hold outside the tested regime. Not every source deserves equal
   evidentiary weight; say so when a widely-cited finding rests on thin
   evidence.
5. **Trends and evolution** — how has the field's dominant framing, method,
   or assumption shifted over time, and what's driving the shift (new data,
   new tools, a failed assumption, a new application pressure)?
6. **Cross-study connections** — findings from one sub-area that bear on
   another sub-area's open question, even if the original papers never cite
   each other.

Use the agreement/disagreement ledger and strengths/weaknesses grid from
`reference/templates-and-tables.md` as working scaffolds while drafting —
but the *deliverable* is synthesized prose built from them, not the raw
tables themselves (the tables can optionally accompany the prose as
supporting evidence tables, per Stage 7).

---

## Stage 5 — Gap Identification

Goal: systematically surface genuine, well-justified research gaps — not
just "more research is needed" boilerplate.

### Gap taxonomy

For each theme/cluster from Stage 3–4, actively probe for each of these gap
types (not every type applies to every topic):

| Gap type | Diagnostic question |
|---|---|
| **Methodological** | Do all/most studies rely on one method with known limitations no one has addressed with an alternative? Is there a validated method in an adjacent field never applied here? |
| **Knowledge** | Is there a specific, answerable question the literature simply hasn't addressed, as opposed to addressed-but-contested? |
| **Data** | Is progress bottlenecked by missing datasets, missing measurement techniques, or data that exists but isn't shared/standardized? |
| **Theoretical** | Do empirical findings lack a unifying theoretical explanation, or does an existing theory fail to explain an observed anomaly? |
| **Scale-up / implementation** | Does work stop at lab/simulation/pilot scale with no studies addressing real-world, industrial, or field deployment? |
| **Contradictory findings** | Do two or more credible studies reach opposite conclusions with no reconciling follow-up work? |
| **Underexplored applications** | Is a mature method/theory from one domain unapplied to an adjacent domain where it plausibly fits? |
| **Emerging opportunities** | Has a recent development (new tool, dataset, technique, regulatory change) opened a question that didn't exist or wasn't askable before? |

### True gap vs. apparent gap — verify before declaring

A candidate gap is only a *true* gap after this checklist; otherwise it's
likely an artifact of incomplete search:

- [ ] Searched under alternate/adjacent-field terminology for the same
      concept (Stage 1's keyword-family and adjacent-area work should
      already cover this — double check the specific gap, not just the
      broad topic).
- [ ] Checked recent preprints / last 6–12 months of output, not just
      indexed peer-reviewed literature (this is where the newest work and
      the sharpest possible refutation of "no one has studied this" often
      hides).
- [ ] Checked whether an adjacent discipline has already solved a
      structurally analogous problem.
- [ ] Checked whether an existing review/survey already identifies (and
      possibly resolves) this exact gap — if so, either it's not a gap, or
      it's a *persistent* gap worth noting as such (which is itself a
      finding).
- [ ] Ran at least one additional targeted search specifically trying to
      disprove the gap (search *for* the thing you think doesn't exist,
      not just around it).

Only gaps that survive this checklist should be presented as genuine in
Stage 7 output; note any that remain uncertain as "candidate, not fully
verified" rather than overstating confidence.

### Low-value vs. high-value gaps

Not every true gap is worth pursuing. A gap is **low-value** when it's a
trivial parameter sweep or incremental variation, is implicitly answered by
existing results even if never stated explicitly, or has no plausible
scientific or practical stakes attached to filling it. A gap is
**high-value** when it blocks a broader theoretical question, has direct
practical/translational stakes, would resolve a genuine contradiction in the
field, or would unlock a cluster of follow-on work rather than a single
isolated study. Flag this distinction explicitly for every gap you carry
into Stage 6 — don't let a long gap list imply equal importance.

---

## Stage 6 — Research Opportunity Assessment

Goal: rank gaps into prioritized, justified research directions using an
explicit rubric (full scoring table in `reference/templates-and-tables.md`).

Score each surviving gap 1–5 on:

- **Novelty** — how unaddressed is this, really (per the Stage 5 verification)?
- **Scientific significance** — does resolving it advance theory/understanding?
- **Practical importance** — does it matter to real-world application, policy, or industry?
- **Feasibility** — is it answerable with current or near-term methods/data/tools?
- **Potential impact** — how much follow-on work or capability would this unlock?
- **Alignment with current trends** — is the field's momentum (funding, tooling, data availability) moving toward making this tractable and timely?

For each score, note *why* — evidence-grounded scores (tied to specific
findings from Stage 4/5) are more defensible than speculative ones; mark
speculative scores as such. Sum or weight the scores (weighting is
topic-dependent — a proposal for a funding agency that prioritizes
translational impact should weight practical importance/feasibility higher;
a theory-focused venue should weight novelty/significance higher — make the
weighting choice explicit rather than silent).

Produce a ranked list of research directions, each with a 2–3 sentence
justification that names the specific gap(s) it addresses and the evidence
behind the score.

---

## Stage 7 — Final Deliverables

Which deliverables matter depends on the purpose established up front. Load
`reference/templates-and-tables.md` for the concrete outline/skeleton of
each:

| Purpose | Primary deliverable(s) |
|---|---|
| Standalone review/survey paper | Full structured report: intro/scope → organized synthesis by theme → gap analysis → prioritized future directions → conclusion |
| Dissertation/thesis lit-review chapter | Same structure, typically deeper on theoretical framing and explicit positioning of the thesis's own contribution against the gaps identified |
| Journal article intro/related-work | Condensed synthesis (a few paragraphs) establishing what's known, positioning the paper's contribution against 1–2 specific gaps — not the full apparatus |
| Grant/proposal background section | Synthesis + gap analysis compressed into a "here's what's known, here's the specific gap, here's why it matters and why now" arc, feeding directly into the proposed-work section |
| Internal gap-finding exercise | Literature matrix + gap-analysis table + research-opportunity assessment; prose write-up optional |

Across all of them, produce as applicable:
- **Structured literature review report** (or the condensed version fit to
  purpose).
- **Literature matrix** (Stage 3 artifact, can be included as an appendix/
  supplementary table).
- **Taxonomy** of existing work (diagram or outline).
- **Gap-analysis table** (Stage 5 output, one row per verified gap with type,
  evidence, and true/apparent-gap check status).
- **Research-opportunity assessment** (Stage 6 scoring table + ranked list).
- **Draft prose** suitable for direct inclusion in the target document,
  written synthesis-first (per Stage 4), with the gap → significance →
  proposed direction arc made explicit wherever the purpose calls for
  proposing future work.

When drafting prose, maintain the established/speculative distinction from
the non-negotiables: hedge appropriately ("the evidence consistently shows,"
"a single study suggests," "no study to date has directly tested") rather
than flattening everything to the same confident register.

---

## Quality checklist (apply before delivering)

- [ ] Search process is logged and could be reproduced by someone else.
- [ ] Seminal/foundational papers and current state-of-the-art are both
      explicitly identified, not just "the papers I happened to find."
- [ ] Output synthesizes across sources rather than summarizing paper by
      paper (spot-check: does any paragraph read as a list of "X found...Y
      found..."? Rewrite it.).
- [ ] Every claim traces to a verifiable source; nothing fabricated.
- [ ] Contradictory/negative findings are surfaced, not smoothed over.
- [ ] Each claimed gap passed the true-vs-apparent-gap checklist in Stage 5.
- [ ] Gaps are differentiated by value (low vs. high-impact), not listed
      flatly.
- [ ] Research-opportunity scores are justified with evidence, and
      speculative scores are marked as such.
- [ ] Established knowledge and speculative opportunity are visibly
      distinct in the final text.
- [ ] Deliverables match the stated purpose (don't hand a proposal-style
      gap pitch to someone who asked for a related-work paragraph, or
      vice versa).

## Common failure modes to avoid

- **Summarization masquerading as synthesis** — the single most common
  failure; see Stage 4.
- **Declaring gaps without the verification checklist** — "no one has
  studied X" is a claim that requires the Stage 5 checklist, not an
  assumption from a handful of searches.
- **Fabricating or misremembering citation details** — always prefer "I
  found this via [source]" traceability over confident-sounding invention.
- **Unbounded scope** — searching without the Stage 1 scope statement leads
  to an unfocused, unfinishable review.
- **Ignoring contradictions** — smoothing over conflicting findings instead
  of interrogating why they conflict throws away the most synthesis-worthy
  material in the corpus.
- **Outsourcing gap-finding to a single review paper's "future work"
  section** — treat it as a lead to independently verify, not a citable
  gap in its own right.
- **Equal-weighting all gaps** — a long undifferentiated gap list is less
  useful than a short, ranked, justified one.
