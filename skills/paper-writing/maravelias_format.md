# Maravelias Group Format (Word)

Reference lookup, not prose guidance — the exact style names, specs, and
notation convention used for group papers and technical documents in Word.
Source: "Maravelias Group Format" template (Lingxun Kong). Apply these
directly; don't improvise a different convention.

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
