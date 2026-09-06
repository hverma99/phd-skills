---
name: literature-search
description: Finds and organizes related work on a topic — searches academic sources, deduplicates, classifies by relevance/method/venue. Use when starting related-work research, or asked "find papers on X".
---

# Literature Search

A workflow for turning a vague "go find out what's out there" into a
maintained, queryable table of related work — one you can keep appending to
across the life of a project instead of re-searching from scratch every time
a committee member asks "did you look at X".

## Inputs

At minimum, a topic or query. Useful optional constraints, when the user
supplies them or they're implied by context:

- **Year range** — e.g. restrict to the last 5 years for a fast-moving method
  family (PINNs), or leave open for a slower one (superstructure optimization).
- **Venue list** — e.g. restrict to AIChE Journal, Computers & Chemical
  Engineering, ESCAPE/FOPAM proceedings, Journal of Membrane Science, Water
  Research, when the user wants field-appropriate coverage rather than a
  generic ML-conference sweep.
- **Method family** — e.g. "surrogate-based optimization", "physics-informed
  neural networks", "superstructure MINLP", so the search can branch into
  synonym and adjacent-subfield queries rather than one literal string.

## Workflow

1. **Delegate the search legwork.** Hand the topic and constraints to the
   `literature-scout` agent rather than running the searches inline in the
   main conversation. Paper search burns a lot of context on raw search
   results and half-relevant abstracts — keeping that in a subagent keeps the
   main thread focused on synthesis, not scraping.

2. **Multi-source coverage.** The scout should not rely on a single search
   engine call. Depending on what web-search/fetch tools are available in the
   session, it should pull from:
   - Structured APIs/listings where available — Semantic Scholar API,
     OpenAlex API, arXiv's listing/API — because these return clean
     title/author/year/venue metadata instead of requiring it be scraped from
     a rendered page.
   - General web search (including Google Scholar via web search) to catch
     venue-hosted papers, preprints, and technical reports that don't show up
     in the structured sources — this matters a lot for DOE-adjacent and
     conference-proceedings work that is thin on Semantic Scholar/OpenAlex.

3. **Deduplicate.** Merge hits that are the same paper under different guises
   — an arXiv preprint and its later journal version, a conference paper and
   its extended journal follow-up. Match primarily on DOI where present, and
   on normalized title (case/punctuation-insensitive, ignoring subtitle
   variation) otherwise. Keep the more authoritative version (published over
   preprint) as the primary row, but note the preprint link if it's more
   accessible.

4. **Classify each hit.** For every surviving paper, tag:
   - **Sub-topic** — which slice of the query it actually addresses (e.g.
     within "membrane network synthesis", tag as superstructure MINLP,
     data-driven surrogate, or process-and-economic co-optimization).
   - **Method** — the actual technical approach (e.g. "GDP with disjunctive
     branching", "PINN with hard constraint enforcement", "Bayesian
     optimization over a black-box simulator").
   - **Venue tier** — flagship journal, proceedings, preprint-only — this
     matters when the user is deciding what to cite as strong precedent
     versus what to cite as "concurrent/emerging work".

5. **Write the running table.** Produce or update `literature/<topic>.md`
   with a table of columns: `title | authors | year | venue | method summary
   | relevance note | link`. The "relevance note" should be one sentence
   tying the paper back to the user's actual project — not a restatement of
   the abstract. If the file already exists (repeat search on the same
   topic, or a follow-up search), append new rows and re-run deduplication
   against the existing table rather than overwriting it.

## Example invocations

- "Find papers on physics-informed neural networks for DAE-constrained
  optimization problems, last 5 years, prioritize ones that handle hard
  constraints rather than just soft penalty losses."
- "Find recent work on membrane network synthesis using superstructure
  optimization — I want to know who else has combined GDP formulations with
  techno-economic objectives."
- "Search for prior work on selective metal recovery from wastewater using
  membrane-based separation, both experimental and process-modeling papers,
  and flag anything that also does an LCA comparison."

## Notes

- This skill only casts the net and organizes what it catches — it does not
  judge whether the resulting literature set reveals a real gap or whether
  the user's contribution is actually novel. That's `skills/literature-gaps`,
  which typically consumes the `literature/<topic>.md` table this skill
  produces.
- Keep relevance notes honest about partial matches. A table padded with
  loosely-related hits marked as directly relevant makes the later gap
  analysis less trustworthy, not more thorough.
