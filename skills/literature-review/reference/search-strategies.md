# Search Strategies & Source Directory

Reference material for Stage 2 (Literature Discovery). Load this when you're
about to run searches, not before.

## Source directory by discipline

Search breadth should match the topic's disciplinary home(s) — an
interdisciplinary topic should be searched across *all* relevant lists
below, since a gap often hides in the mismatch between fields.

**General / cross-disciplinary**
- Google Scholar — broadest coverage, weak Boolean support, good for
  citation counts and "cited by" forward-snowballing links.
- Semantic Scholar — strong API/citation-graph access, "highly influential
  citations" signal, good TL;DR summaries for fast triage.
- Web of Science / Scopus — strong Boolean + field-tag search, citation
  export, good for systematic/PRISMA-style reviews requiring precise counts.
- Base, CORE — aggregate open-access repositories, useful when paywalled
  databases aren't accessible.

**Preprints**
- arXiv (physics, CS, math, quantitative biology, some econ/stats)
- bioRxiv / medRxiv (biology / medicine)
- SSRN (social science, economics, finance, law)
- ChemRxiv, engrXiv — chemistry / engineering preprints

**Discipline-specific**
- PubMed / MEDLINE — biomedical; supports MeSH (Medical Subject Headings)
  controlled vocabulary, which often finds papers that free-text keyword
  search misses.
- IEEE Xplore — electrical engineering, CS, telecom.
- ACM Digital Library — computer science, HCI.
- JSTOR — humanities, social science.
- Web of Science Core Collection categories / Scopus subject areas — filter
  by discipline within a broad search.
- Compendex / Inspec — engineering and physics.
- PsycINFO — psychology.
- ERIC — education.

**Tools for citation-graph navigation** (if available in your environment):
Connected Papers, Litmaps, ResearchRabbit, Inciteful — these visualize
citation networks and are excellent for the snowballing steps below, but
verify anything they surface the same way as a direct search result (don't
trust a visualization's implied relevance without checking the paper).

## Constructing search strings

- **OR within a facet's keyword family**, **AND across facets** (from Stage
  1's concept table). Example skeleton for 3 facets:
  `(term1a OR term1b OR term1c) AND (term2a OR term2b) AND (term3a OR term3b)`
- **Truncation/wildcards** (`*` or `$` depending on database) catch word
  variants: `predict*` matches predict, predicts, prediction, predictive.
- **Phrase search** with quotes for multi-word technical terms:
  `"machine learning"` not `machine AND learning`.
- **Field-restricted search** (title/abstract/keyword only, vs. full text)
  reduces noise for a broad topic; full-text search helps for a narrow one
  where title/abstract search returns too little.
- **MeSH or other controlled vocabulary**, where the database supports it,
  often outperforms free-text keywords for recall in biomedical/health
  topics — look up the controlled term for each Stage 1 concept.
- Start with 2–3 string variants: one broad (looser OR groups, fewer AND
  facets) and one narrow (tight phrase matches, all facets required). Use
  the broad variant to gauge field size and catch outlier terminology; use
  the narrow variant for the core corpus.

## Snowballing mechanics

**Backward snowballing** (find what a key paper builds on):
1. Take a key paper's reference list.
2. Screen references by title relevance to your scope statement.
3. Pull in any that pass; repeat from the newly added papers if they turn
   out to be central.
4. This is how you find seminal/foundational work that predates the
   keyword vocabulary you searched with.

**Forward snowballing** (find what builds on a key paper):
1. Use the "cited by" feature (Google Scholar, Semantic Scholar, Web of
   Science, Scopus all support this) on a key paper.
2. Sort by date to prioritize recent citing papers — this is your fastest
   route to current state-of-the-art.
3. Screen citing papers the same way as any other search result; a paper
   citing a key work isn't automatically relevant (citation could be
   tangential).

**Review-paper mining**:
1. Search explicitly for `("review" OR "survey" OR "meta-analysis") AND
   (topic terms)`.
2. Read the review's structure/taxonomy first — it can save you Stage 3
   organization work if a good one already exists (verify it's not stale).
3. Mine its reference list like a backward snowball, and note its stated
   "future work"/"open questions" as leads to independently verify in
   Stage 5, not as citable gaps on their own.

**Author- and venue-based search**:
- Once you've identified 2–3 prolific/central authors, search their full
  publication list directly (Google Scholar profile, ORCID, institutional
  page) for work your keyword search may have missed (different
  terminology, same author).
- Identify the top 3–5 journals/conferences for the field and browse recent
  issues/proceedings directly — catches very recent work not yet
  well-cited or indexed under your search terms.

## Identifying seminal papers

Heuristics, not a single rule — combine several:
- Citation count high *relative to age* (a 3-year-old paper with 500
  citations is a stronger seminal signal than a 20-year-old paper with 500).
- Appears in the reference list of most/all review papers found.
- Introduces a named method, model, dataset, or theory still referred to by
  name in current papers ("the X model," "the Y dataset").
- Cited approvingly across multiple otherwise-unrelated sub-clusters of the
  literature (i.e., it's foundational across the field, not just within one
  niche).

## Identifying current state-of-the-art

- Most recent papers (last 1–3 years, adjust window to field's publication
  velocity) that cite multiple seminal papers together — signals they're
  building on established foundations at the frontier.
- Recent review papers' own "state of the art" sections, cross-checked
  against your direct search.
- Preprints and top-venue proceedings from the last 6–12 months — often not
  yet reflected in review papers, which lag by design.

## Saturation criteria (when to stop a branch)

Stop expanding a given facet/sub-theme when:
- The last 2–3 searches (new keyword variants, new snowball rounds) return
  only papers already in your bibliography, or clearly out-of-scope results.
- Forward snowballing on your most-cited papers surfaces the same recent
  cluster you've already found via direct search.
- A review paper's reference list is now a subset of what you've already
  collected.

Log that a branch is saturated (with the queries/rounds that established
it) rather than silently stopping — this is part of the reproducible search
log and matters if the review is later challenged on completeness.
