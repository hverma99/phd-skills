# Mechanical Gate

Fast, rule-based checks. Every one of these should be checkable by reading the
text or grepping for a pattern, without needing to judge whether an argument
is convincing (that's `gate_semantic.md`). Run this after every drafting
session — it's cheap enough to run constantly, not just before submission.

- **M1 — No em-dashes in final prose.** Replace with a comma, period, colon,
  or parenthetical depending on the relationship between the clauses. An
  em-dash is a sign the sentence is doing two jobs; decide which one it's
  actually doing.
- **M2 — Minimize passive voice in methodology and results sections.** "We
  solve the NLP with IPOPT" instead of "the NLP is solved with IPOPT," unless
  the actor is genuinely irrelevant to the point (e.g. describing a general
  property of a formulation rather than an action you took).
- **M3 — Flag filler and hedge words.** Watch for "very," "clearly,"
  "obviously," "simply," "in order to" (use "to"), "it should be noted that,"
  and "a number of." These rarely add information and often signal a claim the
  writer isn't fully confident in but stated anyway.
- **M4 — Flag inconsistent notation for the same symbol.** If a variable is
  defined as \(x_i\) in the formulation section, it should not reappear as
  \(x_j\), \(x\), or a different subscript convention for the same quantity
  later. Grep for the symbol across the whole document, not just the section
  being edited.
- **M5 — Flag numbers reported without units.** A recovery rate, a solve time,
  a cost figure, or a concentration reported as a bare number is a defect —
  confirm every quantitative claim carries its unit at first mention in a
  given context (later repetitions in the same paragraph can omit it if
  unambiguous).
- **M6 — Flag "we" vs. "the authors" (or other self-reference) inconsistency.**
  Pick one convention for the paper and hold it everywhere, including in
  figure captions and footnotes.
- **M7 — Flag equation numbering gaps or duplicates.** Every displayed
  equation that's cross-referenced needs a number; numbers should be
  sequential with no skips introduced by a deleted equation left un-renumbered.
- **M8 — Flag TODO/XXX/FIXME markers left in text.** Also flag placeholder
  citations (`[CITE]`, `\cite{}` with an empty key) and placeholder numbers
  (`XX%`, `TBD`).
- **M9 — Flag figure/table references to labels that don't exist.** Every
  `\ref{fig:...}` or `\ref{tab:...}` (or prose equivalent, "see Figure 4")
  must resolve to an actual label in the document.
- **M10 — Flag inconsistent significant-figure precision for the same
  quantity.** If an optimality gap is 2% in one place, it should not appear as
  0.02 or 1.8% elsewhere referring to the same run. Pick one precision
  convention per quantity type and hold it.
- **M11 — Flag inconsistent abbreviation expansion.** An acronym (PINN, DAE,
  NLP, MINLP) should be expanded at first use per document (or per abstract
  and per body, if the venue requires both to stand alone) and used
  consistently in its abbreviated form afterward, not alternated with the
  full phrase.
- **M12 — Flag inconsistent variable/parameter naming across sections.** A
  parameter introduced in the formulation as "membrane permeability" should
  not become "permeance" or "flux coefficient" later unless those are
  genuinely distinct quantities.
- **M13 — Flag sentences over ~40 words that are not doing coordinating work**
  (see `craft_reference.md`'s sentence-length guidance) — these are usually
  two ideas that should be split.
- **M14 — Flag repeated words or duplicated phrases** from copy-paste edits
  ("the the," "is is," a clause pasted twice during a revision).
- **M15 — Flag inconsistent capitalization of proper nouns and tool names**
  (Pyomo, IPOPT, BARON, Gurobi, GAMS) — these should match their canonical
  capitalization every time, not be lowercased or re-cased inconsistently.
