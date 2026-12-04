"""Checks of a built advisor deck; prints one block per slide and exits 1 when a check fails.

Checks: every figure of the folder appears once, in the main deck (before the closing slide); figures on one slide
share a height; no figure is cropped or distorted; every slide has speaker notes; the main-deck time (the "About N min"
that opens each note) is within the limit; no banned wording on slides or in notes.

Usage: python verify_deck.py <deck.pptx> [--figures <folder>] [--left-out name ...] [--limit-min 30] [--banned <regex>]
"""

import argparse
import io
import posixpath
import re
import sys
import zipfile
from pathlib import Path

from lxml import etree
from PIL import Image

NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main", "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships", "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
      "a14": "http://schemas.microsoft.com/office/drawing/2010/main"}
EMBED = f"{{{NS['r']}}}embed"
FIGURE_SUFFIXES = (".pdf", ".png", ".jpg", ".jpeg")
DEFAULT_BANNED = r"hypothes|\bH\d\b|pre-registered|verdict"
EMU_PER_INCH = 914400
ASPECT_TOLERANCE, HEIGHT_TOLERANCE_IN = 0.005, 0.005


def relations(archive: zipfile.ZipFile, part: str) -> dict:
    """{relationship id: (type, target part)} of ``part``."""
    folder, name = posixpath.split(part)
    rels = etree.fromstring(archive.read(f"{folder}/_rels/{name}.rels"))
    return {rel.get("Id"): (rel.get("Type"), posixpath.normpath(posixpath.join(folder, rel.get("Target")))) for rel in rels}


def paragraphs_text(element) -> str:
    return " ".join("".join(paragraph.itertext()) for paragraph in element.iter(f"{{{NS['a']}}}p")).strip()


def slide_report(archive: zipfile.ZipFile, part: str) -> dict:
    slide = etree.fromstring(archive.read(part))
    rels = relations(archive, part)
    tree = slide.find("p:cSld/p:spTree", NS)
    shapes = [shape.find("mc:Choice", NS)[0] if shape.tag.endswith("AlternateContent") else shape for shape in tree]  # the equation branch
    texts = {}
    for shape in shapes:
        placeholder = shape.find("p:nvSpPr/p:nvPr/p:ph", NS)
        if placeholder is not None:
            texts[placeholder.get("type", "body")] = paragraphs_text(shape)
    figures = []
    for picture in tree.iter(f"{{{NS['p']}}}pic"):
        extent = picture.find("p:spPr/a:xfrm/a:ext", NS)
        width, height = int(extent.get("cx")) / EMU_PER_INCH, int(extent.get("cy")) / EMU_PER_INCH
        with Image.open(io.BytesIO(archive.read(rels[picture.find("p:blipFill/a:blip", NS).get(EMBED)][1]))) as image:
            source_aspect = image.width / image.height
        figures.append({
            "name": picture.find("p:nvPicPr/p:cNvPr", NS).get("descr") or "(unnamed picture)", "width": width, "height": height,
            "is_distorted": abs(width / height / source_aspect - 1) > ASPECT_TOLERANCE,
            "is_cropped": picture.find("p:blipFill/a:srcRect", NS) is not None,
        })
    bullets = [shape for shape in shapes if shape.find(".//a:buChar", NS) is not None]
    notes_part = next((target for kind, target in rels.values() if kind.endswith("/notesSlide")), None)
    notes = ""
    if notes_part:
        note_shapes = etree.fromstring(archive.read(notes_part)).iter(f"{{{NS['p']}}}sp")
        notes = " ".join(paragraphs_text(shape) for shape in note_shapes if shape.find("p:nvSpPr/p:nvPr/p:ph[@type='body']", NS) is not None).strip()
    return {
        "title": texts.get("title") or texts.get("ctrTitle", ""), "is_title_layout": "ctrTitle" in texts, "message": texts.get("body", ""),
        "figures": figures, "n_bullets": sum(len(shape.findall(".//a:buChar", NS)) for shape in bullets),
        "bullet_words": sum(len(re.findall(r"[^\W_][\w.%×-]*", paragraphs_text(shape))) for shape in bullets),
        "n_equations": len(slide.findall(".//mc:Choice//a14:m", NS)), "notes": notes, "text": paragraphs_text(slide),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("deck", type=Path)
    parser.add_argument("--figures", type=Path, default=None, help="the folder whose figures the deck must show")
    parser.add_argument("--left-out", nargs="*", default=[], help="figure names left out on purpose")
    parser.add_argument("--limit-min", type=float, default=30.0, help="the longest main deck allowed, in minutes")
    parser.add_argument("--banned", default=DEFAULT_BANNED, help="a regular expression of wording that must not appear")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    archive = zipfile.ZipFile(args.deck)
    presentation = etree.fromstring(archive.read("ppt/presentation.xml"))
    targets = relations(archive, "ppt/presentation.xml")
    order = [targets[item.get(f"{{{NS['r']}}}id")][1] for item in presentation.find("p:sldIdLst", NS)]
    banned = re.compile(args.banned, re.IGNORECASE)
    failures, placed, minutes_total, in_main = [], {}, 0.0, True
    for number, part in enumerate(order, start=1):
        report = slide_report(archive, part)
        if number > 1 and report["is_title_layout"]:
            in_main = False  # the closing slide; what follows is backup
        minutes = re.match(r"About ([\d.]+) min", report["notes"])
        if in_main and minutes:
            minutes_total += float(minutes.group(1))
        print(f"\n{number:>2} {'main  ' if in_main else 'after '} | {report['title']}")
        if report["message"]:
            print(f"   message: {report['message']}")
        print(f"   bullets: {report['n_bullets']} ({report['bullet_words']} words), equations: {report['n_equations']}, "
              f"notes: {len(report['notes'].split())} words, time: {minutes.group(1) if minutes else '-'}")
        for figure in report["figures"]:
            flaws = ", DISTORTED" * figure["is_distorted"] + ", CROPPED" * figure["is_cropped"]
            print(f"   figure: {figure['name']}: {figure['width']:.2f} x {figure['height']:.2f} in{flaws}")
            placed.setdefault(figure["name"], []).append(number)
            if flaws:
                failures.append(f"slide {number}: figure {figure['name']} is{flaws.replace(',', '').lower()}")
            if not in_main:
                failures.append(f"slide {number}: figure {figure['name']} sits after the closing slide")
        heights = [figure["height"] for figure in report["figures"]]
        if heights and max(heights) - min(heights) > HEIGHT_TOLERANCE_IN:
            failures.append(f"slide {number}: figures differ in height ({', '.join(f'{height:.2f}' for height in heights)} in)")
        if not report["notes"]:
            failures.append(f"slide {number}: no speaker notes")
        if in_main and number > 1 and not minutes:
            failures.append(f"slide {number}: notes do not open with 'About N min'")
        for hit in banned.findall(report["text"] + " " + report["notes"]):
            failures.append(f"slide {number}: banned wording {hit!r}")

    if args.figures:
        folder = {path.stem for path in args.figures.iterdir() if path.suffix.lower() in FIGURE_SUFFIXES}
        missing = sorted(folder - set(placed) - set(args.left_out))
        if missing:
            failures.append(f"figures of {args.figures} not in the deck: {missing}")
        print(f"\nfigures placed: {len(set(placed) & folder)} of {len(folder)} in {args.figures}")
    failures += [f"figure {name} is on slides {slides}" for name, slides in placed.items() if len(slides) > 1]
    if minutes_total > args.limit_min:
        failures.append(f"main deck takes {minutes_total:.1f} min, over the limit of {args.limit_min:g}")
    print(f"slides: {len(order)}; main-deck time: {minutes_total:.1f} min (limit {args.limit_min:g})")
    for failure in failures:
        print("FAIL:", failure)
    if failures:
        raise SystemExit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
