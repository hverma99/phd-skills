---
name: ppt-advisor
description: Build or revise the PowerPoint deck that takes new results of the open project to a meeting with the advisor - inventory the figures, propose an outline with timing for approval, then build on the Maravelias group template with a takeaway per slide, large equal-size figures, equation-editor math, speaker notes, and every number checked against the project's tables. Use whenever the user asks for slides, a deck, a ppt or a presentation for an advisor meeting, 1:1, research update or group meeting, wants new results or figures turned into slides, or asks to change such a deck, even if they do not say "advisor".
---

# Advisor results deck

The deck takes new results to the advisor so that he can judge them himself. It is short, built
around the figures, and every claim on it can be traced to a figure or a table. The bundled helpers
in `scripts/` do the mechanical work (template, layout, equations, figure rendering, checks); your
work is the inventory, the grouping, the claims and the explanations.

## Standing defaults

Apply these without asking; the user set them on 2026-11-12 to 2026-11-15. Anything the user says
in the request overrides them.

| Item | Default |
|---|---|
| Template | Maravelias group template, bundled as `assets/group_template.pptx` (layouts of `Group Meeting Presentations/02-10-26.pptx`); another template only if the user names one |
| File | `pptx/MM-DD-YY.pptx` in the open project, named by the meeting date; the build script `pptx/build_deck.py` next to it |
| Order | title, setup (3 to 5 slides), results (the bulk), "Thank You! Questions?", backup |
| Title slide | title, presenter, date as MM/DD/YYYY |
| Results slide | topic in the title bar; the takeaway as one sentence on the blue line; figures; 2 or 3 bullets |
| Figures | every figure of the folder appears once in the main deck, uncropped; at most two per slide, at one height |
| Framing | findings, not tests: no hypotheses, H-numbers, "supported" or verdicts on slides or in notes |
| Closing | no summary or conclusions slide; the main deck ends on the last result |
| Length | main deck no longer than the meeting slot (30 min unless told otherwise) |
| Outline | always shown for approval before building |

## 1. Collect what is missing

Read first, ask second. Find in the project: the folder of deck figures (often `results/slides`),
the tables behind them, and the documents that define the setup, notation and metrics (methodology
notes, README, configs, AGENTS.md or CLAUDE.md). Check `pptx/` for a deck of the same meeting: if
one exists this is a revision (section 7). Ask the user only for what you could not find, in one
round: the meeting date and length, the deck title, which folder holds the figures.

## 2. Inventory

List every figure file with what it shows: axes, variables, legend entries, the main trend, and the
table or script it comes from. Look at each image; do not describe a figure from its file name. A
PDF and a PNG of one stem are one figure. Figures in subfolders are not part of the set unless the
user says so; mention them.

## 3. Outline, then stop for approval

Group the figures by the point they make and order the groups as an argument: how the comparison is
set up and how well the setup held, then the main effect, then its explanation, then secondary
effects, then reliability and open issues. Draft the outline as a table: slide, topic, takeaway,
figures, minutes. Two figures share a slide when they make one point together. Budget about 0.5 min
for the title, 1 to 1.5 min per setup slide and 1 to 2 min per results slide, and keep the setup to
about a quarter of the time.

Setup slides, in this order unless the material calls for another:
1. **What was run**: a left-to-right schematic of the study (for example instances, then variants,
   then the methods of each variant), with every method named exactly as in the figures.
2. **Problem and notation**: one table of symbols; these symbols are used unchanged on every slide.
3. **Key equations**: each with every term defined.
4. **Metrics**: each as an equation, then how the study's categories follow from them.
5. **Selection or assignment rules**: as a schematic or table.

Show the inventory and the outline, state the defaults you will apply, and ask your open questions
(unclear figures, a grouping you are unsure of, figures you would leave out). Build only after the
user answers.

## 4. Audit the numbers

Write a script that prints, from the project's tables or raw records, every number you intend to
put on a slide or in a note, and compose the text from its output. Do not take numbers from summary
documents, earlier decks, or by reading values off a figure. Keep counts of different units apart
(cells, instances, runs). Where a pooled statistic and a paired one disagree with what the figure
shows at first sight, say on the slide which one the claim rests on.

## 5. Build

Write `pptx/build_deck.py` in the project and run it from the project root as
`python pptx/build_deck.py` with the Python that has python-pptx (on this machine
`"$LOCALAPPDATA/anaconda3/python.exe"`). `scripts/example_build.py` is the pattern; `scripts/deck.py`
documents the helpers.

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude" / "skills" / "ppt-advisor" / "scripts"))
from deck import CONTENT_W, LEFT, Deck, add_box, add_equation, add_line, add_table, add_text

deck = Deck(output=Path("pptx/11-13-26.pptx"), figures=Path("results/slides"))
deck.cover("Title of the Study", "Presenter", "11/13/2026", notes="About 0.5 min. ...")
slide = deck.slide("Problem setup and notation", "Message on the blue line", notes="About 1.5 min. ...")
add_table(slide, LEFT, 1.55, [1.9, CONTENT_W - 1.9], rows)
deck.results("Topic", "Takeaway as a claim", ["figure_a", "figure_b"], ["bullet", "bullet"], notes="About 2 min. ...")
deck.closing(notes="End of the main deck. ...")
deck.save()
```

| Helper | Use |
|---|---|
| `Deck(output, figures, template, left_out)` | opens the template without its slides; renders PDFs of the figures folder at 300 dpi; `left_out` names figures the user agreed to omit |
| `deck.cover`, `deck.closing` | the template's title slide and its "Thank You! Questions?" slide |
| `deck.slide(title, message, notes)` | a content slide; add tables, equations, boxes and arrows to it between y = 1.45 and 6.9 in |
| `deck.results(title, message, figures, bullets, notes)` | one figure with bullets beside it, or two figures at one height with bullets below |
| `add_table`, `add_equation`, `add_text`, `add_box`, `add_line` | text between `$` signs becomes an equation; a table cell may be a list of lines |

The helpers refuse a title over 46 characters, a message over 150, a slide without notes, and a
deck that leaves a figure of the folder out or shows one twice.

### What goes on a slide

- **Title bar**: a short topic. **Blue line**: the takeaway as one sentence that makes a claim with
  its number ("X needs 2 to 5 times the units of Y"), not a label ("Size results").
- **Bullets**: 2 or 3, about 40 words in all. Say how to read the figure (what each panel, axis and
  marker is), then why the result occurs, tied to an equation, metric or definition from the setup
  slides. Phrases, not paragraphs.
- **Context**: if a figure needs a reference case or a reminder of a definition, add it in a bullet
  or the notes.
- **Explanations you inferred**: keep them distinguishable in your own records and list them for the
  user at hand-over. Do not mark them on the slide unless the user asks (then `footnote=`).
- **Speaker notes**: on every slide. Open with "About N min.", then 2 to 4 sentences: the numbers
  behind the claim and the explanation of the result.
- **Language**: precise standard terms in plain sentences. Use the project's terms exactly as its
  documents define them; where two terms mean one thing, pick one and keep it.
- **Notation**: every symbol as in the notation table, in the equation editor (`$...$`), including
  inside tables, bullets and the blue line. Follow the group convention: sets bold upright
  (`\mathbf{S}`), variables and parameters italic. One symbol, one meaning: rename a clash (for
  example a count `n` used for two things) before building.
- **Backup**: details and derivations only (methods as the solver sees them, study design, proofs).
  No results figure goes to the backup.

## 6. Verify, then look

```bash
python "$HOME/.claude/skills/ppt-advisor/scripts/verify_deck.py" pptx/MM-DD-YY.pptx --figures <figures folder> --limit-min 30
python "$HOME/.claude/skills/ppt-advisor/scripts/export_slides.py" pptx/MM-DD-YY.pptx <scratch folder>
```

`verify_deck.py` fails on a figure that is missing, repeated, cropped, distorted or placed after the
closing slide, on unequal figure heights within a slide, on a slide without notes, on a main deck
over the limit, and on banned wording (hypotheses and verdicts by default). `export_slides.py`
renders the slides with PowerPoint itself. Read every slide image: text overflow or wrapping that
strands a symbol, overlaps with the slide number, equations that failed to typeset, a message that
runs to three lines, figures too small to read. Fix in the build script, rebuild, and re-export the
slides you changed. If the pptx skill is available, also run its `scripts/office/validate.py` with
`--original` set to the template.

Then check each claim once more against its figure: if the eye reads the figure differently from
the claim (a point that rests on few instances, a pooled against a paired statistic), the slide must
say why.

## 7. Revising a deck

Change the existing file; never create a second copy beside it. Before rebuilding, compare the
deck's modified time with the last build: the user edits decks by hand before a meeting (titles,
slide order, wording). If the .pptx is newer than `build_deck.py`'s last output, read it
(`verify_deck.py` prints every title and message), carry the user's edits into the build script
first, and say what you carried over. If the edits cannot be reproduced by the script, ask before
overwriting. When a slide is inserted or moved, update every "slide N" reference and the time
estimates.

## 8. Hand over

Send the .pptx and report briefly: the slide-to-figure mapping with minutes, the checks that passed,
and what the user should look at: explanations that are your inference, claims that rest on a
statistic the figure does not show directly, slides over the word budget, anything left out.

## Pitfalls on this machine

- The project folder `pptx/` shadows the python-pptx package when the project root is on the import
  path. Run the build script by path; never with `python -m` or from an interactive session started
  in the root.
- PDFs are rendered by `pdftoppm` (ships with MiKTeX). Low-resolution PNGs look soft at slide size;
  prefer the PDF of a figure when both exist, which the helpers do.
- Two figures at one height have equal plot areas only if they were drawn at one axes size; a legend
  outside the axes makes its figure wider, not taller. Wide legends cap the height of a pair.
- `export_slides.py` needs PowerPoint; it opens the deck read-only and leaves a running PowerPoint
  with other files open alone. If the user has the deck open, the build cannot overwrite it: ask
  them to close it.
- In the Bash tool a Python heredoc that contains triple quotes fails; write helper scripts to the
  scratchpad and run them.
- To refresh the bundled template from a newer group deck: open it with python-pptx, drop its slides
  (as `Deck.drop_template_slides` does) and save it over `assets/group_template.pptx`. The helpers
  expect the layouts "Title Slide" and "5_Title and Content".
