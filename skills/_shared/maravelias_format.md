# Maravelias Group Format (Word)

Reference lookup, not prose guidance — the exact style names, specs, and
notation convention used for group papers and technical documents in Word.
Source: "Maravelias Group Format" template (Lingxun Kong). Apply these
directly; don't improvise a different convention.

Shared across every skill that drafts or edits a Maravelias-group Word
document — currently `paper-writing` (manuscripts) and
`response-to-reviewers` (rebuttal letters, which layer a few
document-specific labels on top of the same base styles/notation defined
here). Not used by `cover-letter`: an original-submission cover letter is a
plain business letter on group letterhead, not an academic document, so
none of the `M.*` styles below apply to it.

## Word styles

Apply via Home → Styles in Word. Cambria is the default font everywhere
except equations.

| Style     | Used for            | Font (pts) | Line spacing    | Paragraph spacing     | Keep with next?  |
|:----------|:--------------------|:----------:|:---------------:|:---------------------:|:----------------:|
| `CTM STY` | Main text           |     11     | 16 pts exact    | 6 pts before          |       No         |
| `M.Title` | Title               |     16     | single          | —                     |       Yes        |
| `M.1st`   | 1st-level heading   |     14     | single          | 18 pts before         |       Yes        |
| `M.2nd`   | 2nd-level heading   |     12     | single          | 12 pts before         |       Yes        |
| `M.3rd`   | 3rd-level heading   |     12     | single          | 6 pts before          |       Yes        |
| `M.Eqn`   | Equations           |     11     | single          | 6 pts before & after  |       No         |
| `M.Fig`   | Figures             |     —      | single          | 12 pts before         |       Yes        |
| `M.Fig.c` | Figure captions     |     10     | single          | 12 pts after          |       No         |
| `M.Table` | Tables              |     —      | single          | —                     |       No         |
| `M.Tbl.c` | Table captions      |     10     | single          | 12 pts before         |       Yes        |

## Notation convention for equations

- **Sets** — bold, non-italic (e.g. a stage index set).
- **Variables and parameters** — italic, non-bold.
- **Subsets** — bold, with italic non-bold sub/superscripts (e.g. a subset of
  stages restricted by some qualifier, with the qualifier itself not bolded).

This is a formatting convention, not a naming convention — it doesn't dictate
what symbols to use, only how sets vs. variables/parameters vs. subsets are
styled once chosen. Apply it consistently across every equation in a
document; an equation that switches a set from bold to non-bold partway
through is a defect the same way inconsistent capitalization was under the
old LaTeX-era mechanical gate.

Example (illustrative, not from any specific paper): a constraint indexed
over a stage set **S**, a subset of that set restricted to some property
(bold set symbol, italic non-bold restricting superscript), and a
temperature parameter and binary variables (italic, non-bold) — the set
itself stays bold throughout the document even as it's sliced into
different subsets for different constraints.

## Case convention (confirmed directly from published papers)

Beyond the bold/italic styling above, two group papers state their case
convention explicitly in a "Notation" or model-formulation section — the
two statements agree with each other and with the bold/italic rule:

- **Indices** — lowercase Latin letters, non-bold, italic (e.g. a task
  index, a unit index, a time-period index).
- **Sets** — bold, UPPERCASE Latin letters (matches the bold-set rule
  above exactly).
- **Parameters** — Greek letters where a natural one exists (a capacity,
  a conversion coefficient, a cost coefficient); lowercase italic Latin
  letters otherwise.
- **Variables** — UPPERCASE Latin letters, italic (a flow, a temperature,
  a binary selection variable) — one explicit source states this as
  "italic uppercase for variables" directly.

One paper's exact wording: "We use lowercase Latin letters for indices,
bold uppercase Latin letters for sets, Greek letters for parameters, and
uppercase Latin letters for variables." Another's: "...bold uppercase for
sets...italic lowercase for parameters (a); italic uppercase for variables
(VARIABLE)..." Treat this case convention as the default for choosing new
symbols; the bold/italic *styling* rule above still governs once a symbol
class is chosen.
