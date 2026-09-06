# Semantic Gate

Reader-judgment checks. These can't be grepped for — they require actually
reading the passage as a reader would and judging whether it works. Run this
gate before a submission or a major revision, and whenever the red-team
protocol calls for a cold-reader pass.

## Define-before-use

- **S1** — Every symbol is defined at its first use, in the section it first
  appears in, not assumed carried over from a different paper or a prior
  chapter.
- **S2** — Every acronym is expanded at first use, including in the abstract
  independently of the body if the venue requires the abstract to stand alone.
- **S3** — Every non-obvious term specific to this work (a named method, a
  named case study system) is introduced with enough description that a
  reader can tell what it refers to before it's used as shorthand.

## Followability

- **S4** — A reader outside the immediate subgroup, with general PSE/ChemE
  background but not necessarily this paper's specific subfield, can follow
  the argument from introduction through conclusion without needing outside
  context.
- **S5** — Each section's opening paragraph states what the section is about
  to do, so a reader can decide whether to read closely or skim.
- **S6** — Transitions between sections make the logical connection explicit
  (why the reader is moving from formulation to results now) rather than
  relying on section headers alone to carry the structure.
- **S7** — Jargon or field-specific shorthand is either defined or replaced
  with plain description on first use, even if it's common within the
  author's own subgroup.

## Consistency

- **S8** — The abstract's claims match what the results section actually
  shows — no claim in the abstract that isn't backed by a specific result, and
  no important result buried that the abstract should be claiming.
- **S9** — The introduction's stated contributions match the paper's actual
  structure — every contribution has a section, and every major section
  supports a stated contribution.
- **S10** — The conclusion doesn't introduce new claims that weren't
  established earlier in the paper.

## Rigor / grounding

- **S11** — Every quantitative claim in the results is traceable to a specific
  table, figure, or number — no claim like "the method performs well" without
  a pointer to what "well" means numerically.
- **S12** — Every comparison to a baseline states the exact configuration of
  that baseline (same solver tolerance, same hardware, same problem instance)
  so the comparison is actually apples-to-apples.
- **S13** — Limitations and negative results are stated in the paper, not only
  known to the authors — a reader should be able to learn where the method
  breaks down from reading the paper alone.

## Honest positioning

- **S14** — Related work describes competing methods the way their own
  authors would recognize the description — no strawmanning a baseline to make
  the paper's contribution look larger by comparison.
- **S15** — The paper's positioning ("we are the first to...", "unlike prior
  work...") is checked against the actual related-work landscape, not asserted
  from memory of a partial literature review.

## Figure quality

- **S16** — Every figure carries one clear message, statable in a single
  sentence, not a jumble of everything that was easy to plot.
- **S17** — Every figure is referenced in the prose and interpreted there (what
  it shows and why it matters), not just dropped in with a caption and no
  in-text discussion.
- **S18** — Every figure caption is self-sufficient: a reader looking only at
  the figure and caption, without reading the body text, understands what's
  being shown.

## Closure

- **S19** — Every section ends by tying back to the paper's central claim, not
  trailing off on a subordinate detail (e.g. a section on solver tuning that
  ends on a minor parameter note instead of what the tuning result means for
  the paper's argument).
- **S20** — The paper's final paragraph restates the central claim at the
  level of confidence the evidence actually supports, not inflated for a
  strong closing line.
