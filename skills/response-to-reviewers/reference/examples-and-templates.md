# Examples and Templates

Verbatim (lightly trimmed) worked examples from the group's own materials, plus fill-in skeletons. Pull individual examples in as models — don't reproduce them unedited into a new response.

## The four quadrants, worked

### Agree & Major: mistake (reviewer found a genuine error)

> **Comment:** *After the first fast overview of the paper my feeling was to accept the paper "as is". However, when I checked more carefully the results (I did it only for example 1) I found a result better than that reported by the authors and this should not be possible because the authors are using a global optimizer (BARON). ... I checked the solution using Aspen Energy Analyzer and the results are consistent.*
>
> **Response:** Thank you very much for pointing this out. We made a mistake in the heat balance (Eq. (27)) and a coding mistake when implementing Eqs. (18H) and (18C) in GAMS (forgot to fix and to zero). After the mistakes were corrected, we found the same solution as the reviewer did for example 1 ($10.2 MM/yr).
>
> **Action taken:** The mistakes were corrected (see Eq. (27)). Results from all three examples are updated in §7 as well as in the appendix.

Own the error plainly, state the corrected result concretely, and say exactly what downstream was re-run.

### Agree & Major: content (missing modeling justification)

> **Comment:** *The ideal gas model seems to have been used for all processes. This assumption needs to be justified for processes, in particular for pressures of several 100s bars.*
>
> **Action taken:** We have recalculated all thermodynamics data (enthalpy, entropy, heat capacity, etc.) from ASPEN PLUS property database using Schwartzentruber-Renon equation-of-state, which is recommended for non-ideal systems at high temperature and pressure [3]. Also, compressibility factors of gas streams are introduced in the calculation of compression work and storage tank volumes. We modified §2.4.4 accordingly, and provide the detailed calculation of compressibility factors in supplementary information.
>
> "The size of the storage tank (...) is calculated via, (6) where ... Based on these changes, we have rerun the process model for all case studies. Accordingly, the results of energy and economic analysis have been updated in the manuscript, including Table 4 and Fig. 11-15."

Note: no separate "Response:" here — when the comment is a request rather than a question, it's fine to go straight to "Action taken" if the action itself is the complete answer.

### Agree & Major: structure

> **Comment:** *The paper should have a single proposition that formally proves the validity of the formulation (M1). Currently, the argument for validity is scattered throughout Section 2, the appendix, and the supplemental materials, making it difficult to follow.*
>
> **Response:** We have restructured the manuscript, especially Section 2, to improve the sequence of presentation of results. Except some lengthy proofs, the argument for validity is now contained solely in Section 2.3.
>
> **Action taken:** Section 2.3 in the previous draft has been split into two subsections: Section 2.3 presents theoretical results necessary to derive the MIP formulation, which includes Theorem 1 and the discussion of variable bounds; Section 2.4 discusses the disjunction and its MIP reformulation along with the calculation of parameters for the variable upper bound constraints.

### Agree & Minor: content / typo

> **Comment:** *Page 14 and general – Why does the compressor energy go up with type of storage? ... Pointing this out earlier and perhaps in more detail would be an aid to the reader.*
>
> **Action taken:** We have added a brief explanation earlier, in §3.1.2 (p. 12), and refer to the detailed analysis in §3.3.2: "Adopting underground gas storage, where products are stored at much lower pressure, could significantly reduce the compression power consumption and enhance the storage energy efficiency. The influence of storage cost on storage pressures will be further discussed in §3.3.2."

> **Comment:** *Page 10 – I would suggest heliostat rather than mirror.*
>
> **Action taken:** We have changed the term "mirror field" to "heliostat".

Minor comments often skip "Response:" entirely and go straight to what changed — this is correct, not lazy.

### Disagree & Major: contribution/novelty

> **Comment:** *...the area targeting, using vertical heat transfer, underestimates the real area by sizable amounts. This is the reason why targeting procedures of this kind have been criticized... This is in my view the major flaw of this article. I recommend the authors go back to basics... This is why this article is not suitable for this journal, and probably not suitable at all for any.*
>
> **Response:** There are two points we would like to make. First, regarding the available literature, the approach of Jezowski et al. (2003) as well as the methods that followed, address problems with fixed stream temperatures and flows, whereas our approach addresses problems with variable temperatures and flows. Thus, in that respect, our approach is a major departure from the literature. Second, regarding the point about vertical heat transfer, we agree that our approach leads to an underestimation of the area. But, our approach addresses a new class of problems (variable FCp and T) while accounting simultaneously for utility and area targeting. Is this not sufficiently novel? If the reviewer believes that the answer is yes, then based on the argument of the reviewer, approaches such as the original pinch point and the transshipment model should have never been published because they either did not account for area or underestimated it. In short, our method not only addresses a more general problem than what has been done in the literature, but also accounts for both utilities and targeting, albeit, we admit, via an inexact approach for the latter.
>
> **Action taken:** The limitation of the vertical-heat-transfer assumption is explained and justified in Section 2. The LP model by Jezowski and other suggested MILP models are included in the literature review: "Recently, Jezowski et al. (2003) proposed a transportation-based LP model for area targeting. Alternatively, transportation-based MILP formulations have been proposed for simultaneous HENS (Barbaro and Bagajewicz 2005, Nguyen et al. 2010)."

This is the model for a hard, "recommend rejection"-flavored comment: concede the one factual point (yes, area is underestimated), reframe the scope difference precisely, use a reductio ("by that logic, pinch/transshipment should never have been published either"), and still land on a concrete manuscript addition (added citations + explicit limitation statement) rather than pure argument.

### Recurring pattern: "we serve a different purpose than validation" (scope defense)

Seen verbatim in both membrane-paper examples, useful as a reusable scope-limiting move:

> **Response:** Please note that this study serves as a methodological process design contribution. The proposed networks are not validated against experimental or industrial data due to the lack of existing literature on multi-stage [X] networks. However, the [core model] employed in this work is a reformulation of the [established model], which has been extensively validated in [X] studies, ensuring reliable stage-level predictions.

Shape: (1) name the paper's actual genre/contribution type, (2) explain concretely why the requested validation isn't available/feasible (not just "out of scope" asserted), (3) redirect to what *has* been validated (the underlying sub-model), to show the concern was taken seriously rather than waved away.

### Recurring pattern: answering "why didn't you address trade-off/robustness X more" with new sensitivity analysis

> **Action Taken:** ... To further address the reviewer's feedback, we conducted a sensitivity analysis on variations in [parameter] and [parameter]. We have added the following text in Section 6.1. "Additionally, we evaluate the impact of [parameter] on network performance at a fixed [spec] (refer to Figure S_ in the Supplementary Material). Increasing [parameter] from X to Y significantly reduces/increases [metric], highlighting the critical role of [parameter]. In contrast, variations in [other parameters] have minimal impact. ... Therefore, [network/model] performance remains robust across variations in [inputs]."

Good default move when a reviewer asks about uncertainty/robustness and you can produce a quick sensitivity sweep rather than a full rebuttal.

## Cover letter samples

General shape (from the group's cover-letter guideline):
- Start with a statement about submitting the revision (name the special issue if relevant).
- *[Optional]* If a review was unfair or missed something major, explain why — and why some points weren't addressed as a result.
- Describe, at a high level: (1) major actions taken to address referee points (new section, new case study, major modeling extension), and (2) other major changes made independent of the referees.
- *[Optional]* Explain why some points were not addressed, if not already covered above.
- Closing statement + signature block.

### Sample — minimal

> Dear Editor,
>
> We would like to thank the reviewers for going through our manuscript carefully and providing valuable feedback. As you will see, we have addressed all the points raised by the referees. Specifically, we have reduced the length of the manuscript by more than 10%.
>
> The point-by-point responses to all the comments and suggestions of the referees, as well as the actions taken to address them are documented in a separate file labeled "Response to Reviewers". We hope that you will find our revised manuscript entitled *[Title]* acceptable for publication in *[Journal]*.
>
> Sincerely,
> [Corresponding author]

### Sample — summarizing multiple major actions ("First, ... Second, ... Finally, ...")

> Dear Editor,
>
> We are submitting a revision of our paper (Manuscript ID: [ID]). We would like to thank the reviewers for going through our manuscript carefully and providing valuable feedback. As you will see, we have addressed all the points raised by the referees and made changes to substantially improve our manuscript.
>
> First, to address reviewer #1's concern on [X], we [describe change]. We also explain why [assumption] is valid for this analysis. Second, to account for [Y] raised by reviewer #2, we [describe change] and updated all the results, including figures, accordingly. Third, [Z]. Finally, we have modified the title and abstract of our manuscript to better align with the readership of *[Journal]*, as suggested by the Guest Editor.
>
> The point-by-point responses to all the comments and suggestions of the referees, as well as the actions taken to address them are attached. All the changes are highlighted yellow in the revised manuscript. Please feel free to contact us if you have any questions or if you desire further information.
>
> Sincerely,
> [Corresponding author]

## Fill-in skeleton for a new "Response to Reviewers" document

```
We thank the reviewer(s) for carefully going through our manuscript and providing
valuable feedback. Our responses and actions taken to address the comments are
presented next.

Reviewer #1:
[If the reviewer gave an overall/summary comment, quote it here in italics and,
 if it's pure praise with no actionable point, respond with a one-line thanks only.]

[Comment 1 - italic]
Response: [engage with the substance - agree, clarify, or rebut with evidence]
Action Taken: [First, ... in Section X. "[quoted revised text, changed words
highlighted yellow]" Second, ... in Section Y. "[...]"]

[Comment 2 - italic]
Response: [...]
[Omit Action Taken if nothing in the manuscript changed as a result.]

Reviewer #2:
...
```

## Notes on numbering seen in practice

- Reviewer headers appear as `Reviewer #1:`, `Reviewer 1`, or `Reviewer \#1` across different papers/journals — pick one style and hold it constant within a document; `Reviewer #1:` (with colon) is the most common in recent examples.
- Comment numbering, when used, is a plain `1.`, `2.`, `3.` list — not lettered, not roman numeral.
- Section references appear both as `Section 4.2` and `§4.2` in different papers — again, pick one per document and hold it constant (don't mix within the same response letter).
