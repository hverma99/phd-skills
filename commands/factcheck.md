---
description: Verify citations/BibTeX entries against the claims they're cited to support.
argument-hint: [path to paper or bib file, or "." for current project]
---

Verify the citations and BibTeX entries used in the paper at `$ARGUMENTS`
(if `$ARGUMENTS` is `.` or empty, use the current project). This means, for
every citation attached to a specific factual or quantitative claim in the
text: checking that the cited source actually supports the claim as stated
(not just that the citation exists and is topically related), and checking the
BibTeX entry itself for correctness (year, venue, author list, DOI) against the
actual source.

Delegate this verification to the `bibliography-auditor` agent (defined
elsewhere in this repo). If that agent is unavailable in the current
installation, fall back to performing the same checks directly: list every
claim-bearing citation, locate or fetch the cited source, compare the claim in
the paper against what the source actually states, and flag any citation that
is missing, mismatched, or unsupported.

Report findings grouped by whether the citation is confirmed, mismatched
(source doesn't support the claim as stated), or unverifiable (source could not
be located/accessed). Do not edit the paper's citations or bibliography as part
of this command — report only.
