"""A small deck built with deck.py: the pattern for a project's pptx/build_deck.py and a check of the toolchain.

It draws three demo figures (two PDFs, one PNG) into <folder>/figures and writes <folder>/example.pptx with a title
slide, two setup slides, two results slides, the closing slide and one backup slide.

Usage: python example_build.py <folder>
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from deck import BLUE, CONTENT_W, LEFT, Deck, add_box, add_equation, add_line, add_table, add_text

SIZES = np.array([10, 20, 40, 80])


def draw_figures(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    series = {"error_vs_size": (0.5 / SIZES, "relative error"), "time_vs_size": (0.02 * SIZES**1.5, "solve time [s]"), "certified_vs_size": (1 - SIZES / 200, "certified fraction")}
    for (name, (values, label)), suffix in zip(series.items(), (".pdf", ".pdf", ".png")):
        fig, ax = plt.subplots(figsize=(6.0, 4.5))
        ax.loglog(SIZES, values, marker="o") if suffix == ".pdf" else ax.plot(SIZES, values, marker="o")
        ax.set_xlabel("hidden neurons")
        ax.set_ylabel(label)
        fig.savefig(folder / f"{name}{suffix}", bbox_inches="tight", dpi=200)
        plt.close(fig)


def build(folder: Path) -> None:
    deck = Deck(output=folder / "example.pptx", figures=folder / "figures")
    deck.cover("Example Study on the Group Template", "Presenter Name", "01/31/2026",
               notes="About 0.5 min. What the study asks, and the plan: two setup slides, two results slides, then discussion.")

    slide = deck.slide("What was run", "Two instances are solved by three methods each, on the same models",
                       notes="About 1 min. The instances, the variants and the methods, named as on every later slide.")
    add_box(slide, LEFT, 1.6, 2.4, 1.6, [("2 instances", {"bold": True, "color": BLUE, "size": 15}), "small (10 units)", "large (80 units)"], size=13)
    add_line(slide, LEFT + 2.45, 2.4, LEFT + 2.95, 2.4, arrow=True)
    add_table(slide, LEFT + 3.0, 1.6, [2.2, 3.0, 3.0], [["Model", "Exact methods", "Approximate methods"], ["A", ["a.native", "a.reformulated"], "a.piecewise"], ["B", "b.native", "none"]], size=13, row_height=0.35, bold_first_column=True)

    slide = deck.slide("Notation and metric", r"The relative error $\varepsilon$ divides the root-mean-square error on $\mathbf{E}$ by $\sigma$",
                       notes="About 1 min. One table of symbols, used unchanged on every later slide, and the metric as an equation.")
    add_table(slide, LEFT, 1.55, [1.6, CONTENT_W - 1.6], [["Symbol", "Meaning"], ["$f$", "true function"], ["$N$", "trained model"], [r"$\mathbf{E}$", "evaluation set"], [r"$\sigma$", "standard deviation of $f$ on $\\mathbf{E}$"]])
    add_equation(slide, LEFT, 4.2, CONTENT_W, 1.2, r"\varepsilon = \frac{1}{\sigma} \sqrt{\frac{1}{|\mathbf{E}|} \sum_{x \in \mathbf{E}}{\left( N(x) - f(x) \right)^2}}")
    add_text(slide, LEFT, 5.7, CONTENT_W, 0.4, r"A model qualifies for a tier $\tau$ if $\varepsilon \le \tau$.", size=16)

    deck.results("Accuracy and cost against size", "Doubling the size halves the error and nearly triples the solve time",
                 ["error_vs_size", "time_vs_size"],
                 [r"(a) Relative error $\varepsilon$ per size; (b) solve time of the exact method.", "The error falls as 1/size; the time grows as size to the power 1.5.", "Why: each added unit adds one nonlinear term to the model."],
                 notes="About 2 min. How to read both panels, the numbers behind the claim, and why the result occurs.")
    deck.results("Certificates against size", "The certified fraction falls from 95 % at 10 units to 60 % at 80",
                 ["certified_vs_size"],
                 ["Fraction of runs with a certificate within the time limit.", "Runs without a certificate still return a point."],
                 notes="About 1 min. The single figure, read from left to right, and the link to the time result.")
    deck.closing(notes="End of the main deck; the backup holds details only.")
    slide = deck.slide("Backup: study design", "One recipe for every model; only the size differs", notes="Settings of the runs, for questions.")
    add_table(slide, LEFT, 1.55, [2.0, CONTENT_W - 2.0], [["Item", "Setting"], ["Solver", "one thread, 3600 s"], ["Seeds", "five per size"]], bold_first_column=True)
    deck.save()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    draw_figures(Path(sys.argv[1]) / "figures")
    build(Path(sys.argv[1]))
