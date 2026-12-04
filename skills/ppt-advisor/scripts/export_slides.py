"""Slide images of a deck as PowerPoint itself renders them (Windows, PowerPoint installed), for the visual check.

The deck is opened read-only without a window; PowerPoint is quit only when nothing else is open in it.

Usage: python export_slides.py <deck.pptx> <output folder> [slide numbers ...]   (no numbers: every slide)
"""

import argparse
from pathlib import Path

import win32com.client

WIDTH_PX = 1600


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("deck", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("slides", type=int, nargs="*")
    args = parser.parse_args()
    if not args.deck.exists():
        raise SystemExit(f"no deck at {args.deck}")
    args.out.mkdir(parents=True, exist_ok=True)

    app = win32com.client.Dispatch("PowerPoint.Application")
    presentation = app.Presentations.Open(str(args.deck.resolve()), True, False, False)  # read-only, titled, no window
    try:
        height_px = round(WIDTH_PX * presentation.PageSetup.SlideHeight / presentation.PageSetup.SlideWidth)
        numbers = args.slides or range(1, presentation.Slides.Count + 1)
        for number in numbers:
            if not 1 <= number <= presentation.Slides.Count:
                raise SystemExit(f"slide {number} asked for; the deck has {presentation.Slides.Count}")
            presentation.Slides(number).Export(str((args.out / f"slide{number:02d}.png").resolve()), "PNG", WIDTH_PX, height_px)
        print(f"{len(numbers)} of {presentation.Slides.Count} slides written to {args.out}")
    finally:
        presentation.Close()
        if app.Presentations.Count == 0:
            app.Quit()


if __name__ == "__main__":
    main()
