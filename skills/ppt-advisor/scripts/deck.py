"""Deck helpers for an advisor-meeting deck on the Maravelias group template.

A project's build script imports this module, creates a Deck, adds slides and saves:

    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path.home() / ".claude" / "skills" / "ppt-advisor" / "scripts"))
    from deck import Deck, add_table

    deck = Deck(output=Path("pptx/11-13-26.pptx"), figures=Path("results/slides"))
    deck.cover("Title of the Study", "Presenter", "11/13/2026", notes="...")
    slide = deck.slide("Topic in the title bar", "One-sentence message on the blue line", notes="...")
    add_table(slide, ...)
    deck.results("Topic", "Takeaway as a claim", ["figure_a", "figure_b"], ["bullet", "bullet"], notes="...")
    deck.closing(notes="...")
    deck.save()

The template's layouts are used as they are: "Title Slide" and "5_Title and Content" (topic in the title bar, the
message in the blue placeholder under it). Figures are named by file stem; a PDF is rendered at 300 dpi with pdftoppm,
a PNG or JPG is used as it is, and every figure is placed uncropped at its own aspect ratio. Text between $ signs is
typeset by PowerPoint's equation editor (equations.py). save() stops when a figure of the folder was not placed or
was placed twice.
"""

import shutil
import subprocess
from pathlib import Path

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt

import equations

GROUP_TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "group_template.pptx"
COVER_LAYOUT, CONTENT_LAYOUT = "Title Slide", "5_Title and Content"
RENDER_DPI = 300
VECTOR_SUFFIX, RASTER_SUFFIXES = ".pdf", (".png", ".jpg", ".jpeg")

FONT = "Cambria"  # the template's font
BLACK, BLUE, GREY, PANEL, RULE, WHITE = "000000", "0000CC", "595959", "F2F2F2", "BFBFBF", "FFFFFF"

LEFT, CONTENT_W = 0.417, 12.5  # the template's left margin, mirrored on the right of the 13.333 in slide
MESSAGE_Y, MESSAGE_H, MESSAGE_PT, MESSAGE_INDENT = 0.74, 0.62, 20, 0.375
TOP, BOTTOM = 1.45, 6.9  # the content area under a two-line message, above the slide number
FOOTER_Y = 7.08
LABEL_H = 0.22  # the strip above a figure that holds its panel letter
FIGURE_GAP = 0.4
PAIR_MAX_H = 3.7  # two figures side by side leave this much room for three bullets below
SINGLE_MAX_W = 8.4
BODY_PT = 18
MAX_TITLE_CHARS = 46  # one line at the template's 36 pt beside the logo
MAX_MESSAGE_CHARS = 150  # two lines at MESSAGE_PT
COVER_TITLE_BOX = (1.67, 1.75, 10.0, 2.0)  # x, y, width, height in inches; the title is anchored to the bottom
COVER_BELOW_BOX = (3.67, 4.65, 6.0, 0.75)
CLOSING_TITLE_BOX = (2.67, 1.6, 8.0, 3.2)


# --- text, shapes, tables -----------------------------------------------------------------


def rgb(hex_color: str) -> RGBColor:
    return RGBColor.from_string(hex_color)


def fill_paragraph(paragraph, text: str, size: float, bold: bool = False, color: str = BLACK, italic: bool = False) -> None:
    """Writes ``text`` into the paragraph; the parts between $ signs become equations."""
    parts = text.split("$")
    if len(parts) % 2 == 0:
        raise ValueError(f"unbalanced $ in {text!r}")
    if len(parts) == 3 and not parts[0] and not parts[2]:
        parts[2] = "​"  # PowerPoint centres a paragraph that holds only an equation; an empty run keeps it inline
    for index, part in enumerate(parts):
        if not part:
            continue
        if index % 2:
            paragraph._p.append(equations.equation(part, size, color))
            continue
        run = paragraph.add_run()
        run.text = part
        run.font.name, run.font.size, run.font.bold, run.font.italic = FONT, Pt(size), bold, italic
        run.font.color.rgb = rgb(color)


def set_bullet(paragraph, indent_in: float = 0.25) -> None:
    """The template's small square bullet."""
    properties = paragraph._p.get_or_add_pPr()
    properties.set("marL", str(Inches(indent_in)))
    properties.set("indent", str(-Inches(indent_in)))
    etree.SubElement(properties, qn("a:buFont"), typeface="Wingdings", pitchFamily="2", charset="2")
    etree.SubElement(properties, qn("a:buChar"), char="§")


def fill_frame(frame, paragraphs, size: float, bold: bool, color: str, align, bullets: bool, space_after: float) -> None:
    """``paragraphs``: a string, or a list of strings and (text, options) pairs with size, bold, color or italic."""
    for index, item in enumerate([paragraphs] if isinstance(paragraphs, str) else paragraphs):
        text, options = (item, {}) if isinstance(item, str) else item
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.alignment = align
        paragraph.space_after = Pt(space_after)
        if bullets:
            set_bullet(paragraph)
        fill_paragraph(paragraph, text, options.get("size", size), options.get("bold", bold), options.get("color", color), options.get("italic", False))


def add_text(slide, x, y, w, h, paragraphs, size: float = BODY_PT, bold: bool = False, color: str = BLACK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, bullets: bool = False, space_after: float = 0.0):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    frame.vertical_anchor = anchor
    fill_frame(frame, paragraphs, size, bold, color, align, bullets, space_after)
    return box


def add_equation(slide, x, y, w, h, latex: str, size: float = 22, color: str = BLACK):
    """A display equation, left-aligned and vertically centred in its box."""
    box = add_text(slide, x, y, w, h, "", anchor=MSO_ANCHOR.MIDDLE)
    box.text_frame.paragraphs[0]._p.append(equations.equation(latex, size, color, display=True))
    return box


def add_box(slide, x, y, w, h, paragraphs, fill: str = PANEL, line: str | None = None, size: float = 14, color: str = BLACK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE, margin: float = 0.12, space_after: float = 3.0):
    """A flat rectangle with text, for the nodes of a schematic."""
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    box.shadow.inherit = False
    box.fill.solid()
    box.fill.fore_color.rgb = rgb(fill)
    if line is None:
        box.line.fill.background()
    else:
        box.line.color.rgb = rgb(line)
        box.line.width = Pt(1.0)
    frame = box.text_frame
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = Inches(margin)
    frame.margin_top = frame.margin_bottom = Inches(0.05)
    frame.vertical_anchor = anchor
    fill_frame(frame, paragraphs, size, False, color, align, False, space_after)
    return box


def add_line(slide, x1, y1, x2, y2, color: str = BLACK, width_pt: float = 1.5, arrow: bool = False) -> None:
    connector = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    connector.line.color.rgb = rgb(color)
    connector.line.width = Pt(width_pt)
    if arrow:
        etree.SubElement(connector.line._get_or_add_ln(), qn("a:tailEnd"), type="triangle", w="med", len="med")


def bottom_rule(cell, color: str, width_pt: float) -> None:
    line = etree.Element(qn("a:lnB"), w=str(Pt(width_pt)), cap="flat", cmpd="sng", algn="ctr")
    etree.SubElement(etree.SubElement(line, qn("a:solidFill")), qn("a:srgbClr"), val=color)
    etree.SubElement(line, qn("a:prstDash"), val="solid")
    cell._tc.get_or_add_tcPr().insert(0, line)  # the line elements precede the fill in the schema


def add_table(slide, x, y, col_widths, rows, size: float = 15, row_height: float = 0.4, bold_first_column: bool = False):
    """A plain table as in the template: bold header over a black rule, a thin rule under every row; a cell is a string
    (it may hold $ equations) or a list of strings, one per line. PowerPoint grows a row whose text wraps."""
    shape = slide.shapes.add_table(len(rows), len(col_widths), Inches(x), Inches(y), Inches(sum(col_widths)), Inches(row_height * len(rows)))
    table = shape.table
    properties = table._tbl.tblPr
    properties.set("firstRow", "0")
    properties.set("bandRow", "0")
    properties.find(qn("a:tableStyleId")).text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # no style, no grid
    for j, width in enumerate(col_widths):
        table.columns[j].width = Inches(width)
    for i, row in enumerate(rows):
        if len(row) != len(col_widths):
            raise ValueError(f"row {i} has {len(row)} cells for {len(col_widths)} columns: {row!r}")
        table.rows[i].height = Inches(row_height)
        for j, value in enumerate(row):
            cell = table.cell(i, j)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.03)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            bottom_rule(cell, BLACK if i == 0 else RULE, 1.25 if i == 0 else 0.75)
            cell.fill.background()
            cell.text_frame.word_wrap = True
            for index, line in enumerate([value] if isinstance(value, str) else value):
                paragraph = cell.text_frame.paragraphs[0] if index == 0 else cell.text_frame.add_paragraph()
                fill_paragraph(paragraph, line, size, bold=i == 0 or (bold_first_column and j == 0))
    return shape


# --- figures ------------------------------------------------------------------------------


def find_figures(folder: Path, renders: Path) -> dict:
    """{figure name: image path} for the figures of ``folder``: a PDF rendered once at 300 dpi into ``renders``, else the PNG or JPG."""
    if not folder.is_dir():
        raise SystemExit(f"the figures folder {folder} does not exist")
    paths = {path.stem: path for path in sorted(folder.iterdir()) if path.suffix.lower() in RASTER_SUFFIXES}
    pdfs = sorted(path for path in folder.iterdir() if path.suffix.lower() == VECTOR_SUFFIX)
    if not pdfs:
        return paths
    tool = shutil.which("pdftoppm")
    if tool is None:
        raise SystemExit("pdftoppm (Poppler, ships with MiKTeX) is needed to render the figure PDFs")
    renders.mkdir(parents=True, exist_ok=True)
    for pdf in pdfs:
        png = renders / f"{pdf.stem}.png"
        if not png.exists() or png.stat().st_mtime < pdf.stat().st_mtime:
            subprocess.run([tool, "-png", "-r", str(RENDER_DPI), "-singlefile", str(pdf), str(png.with_suffix(""))], check=True)
        paths[pdf.stem] = png
    return paths


# --- the deck on the template -------------------------------------------------------------


def add_slide_number(slide) -> None:
    """The layout's slide-number placeholder, which python-pptx does not copy onto a new slide."""
    tree = slide.shapes._spTree
    shape_id = max(int(element.get("id")) for element in tree.iter(qn("p:cNvPr"))) + 1
    tree.append(parse_xml(
        f'<p:sp {nsdecls("p", "a")}><p:nvSpPr><p:cNvPr id="{shape_id}" name="Slide Number Placeholder {shape_id}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
        '<p:nvPr><p:ph type="sldNum" sz="quarter" idx="12"/></p:nvPr></p:nvSpPr><p:spPr/><p:txBody><a:bodyPr/><a:lstStyle/>'
        '<a:p><a:fld id="{813322BD-5D4F-49D0-87C6-5CD8364C333F}" type="slidenum"><a:rPr lang="en-US"/><a:t>‹#›</a:t></a:fld><a:endParaRPr lang="en-US"/></a:p></p:txBody></p:sp>'
    ))


class Deck:
    def __init__(self, output: Path, figures: Path | None = None, template: Path = GROUP_TEMPLATE, left_out: tuple = ()):
        """``figures``: the folder whose figures the deck must show; ``left_out``: names the user agreed to leave out."""
        if not template.exists():
            raise SystemExit(f"the template is expected at {template}")
        self.output = output
        self.prs = Presentation(template)
        self.layouts = {layout.name: layout for layout in self.prs.slide_layouts}
        missing = {COVER_LAYOUT, CONTENT_LAYOUT} - set(self.layouts)
        if missing:
            raise SystemExit(f"{template} lacks the layouts {sorted(missing)}; it has {sorted(self.layouts)}")
        self.drop_template_slides()
        self.figures = find_figures(figures, output.parent / "figures_300dpi") if figures else {}
        self.left_out = set(left_out)
        self.placed = []  # the figure names in slide order, for the coverage check

    def drop_template_slides(self) -> None:
        id_list = self.prs.slides._sldIdLst
        for slide_id in list(id_list):
            self.prs.part.drop_rel(slide_id.rId)
            id_list.remove(slide_id)

    def title_layout_slide(self, runs: list, title_box: tuple, notes: str):
        """A slide on the template's title layout; ``runs``: (text, size or None, colour) with "\\n" for a line break."""
        slide = self.prs.slides.add_slide(self.layouts[COVER_LAYOUT])
        title = slide.shapes.title
        title.left, title.top, title.width, title.height = (Inches(value) for value in title_box)
        title.text_frame.word_wrap = True
        paragraph = title.text_frame.paragraphs[0]
        for text, size, color in runs:
            if text == "\n":
                paragraph.add_line_break()
                continue
            run = paragraph.add_run()
            run.text = text
            run.font.bold = True
            run.font.color.rgb = rgb(color)
            if size:
                run.font.size = Pt(size)
        slide.notes_slide.notes_text_frame.text = notes
        return slide

    def cover(self, title: str, presenter: str, date: str, notes: str):
        """The title slide: title, presenter and date (MM/DD/YYYY, as on the template)."""
        slide = self.title_layout_slide([(title, None, BLACK)], COVER_TITLE_BOX, notes)
        below = slide.placeholders[1]
        below.left, below.top, below.width, below.height = (Inches(value) for value in COVER_BELOW_BOX)
        below.text_frame.word_wrap = True
        for index, (text, size) in enumerate(((presenter, 20), (date, 18))):
            paragraph = below.text_frame.paragraphs[0] if index == 0 else below.text_frame.add_paragraph()
            run = paragraph.add_run()
            run.text = text
            run.font.size = Pt(size)
        return slide

    def closing(self, notes: str):
        """The template's closing slide; it separates the main deck from the backup."""
        slide = self.title_layout_slide([("Thank You!", 88, BLUE), ("\n", None, BLACK), ("\n", None, BLACK), ("Questions?", 48, BLACK)], CLOSING_TITLE_BOX, notes)
        below = slide.placeholders[1]
        below._element.getparent().remove(below._element)
        return slide

    def slide(self, title: str, message: str, notes: str, footnote: str = ""):
        """A content slide of the template: the topic in the title bar, the message on the blue line under it."""
        if len(title) > MAX_TITLE_CHARS:
            raise ValueError(f"title of {len(title)} characters does not fit the title bar (at most {MAX_TITLE_CHARS}): {title!r}")
        if len(message.replace("$", "")) > MAX_MESSAGE_CHARS:
            raise ValueError(f"message of {len(message)} characters does not fit two lines (at most {MAX_MESSAGE_CHARS}): {message!r}")
        if not notes.strip():
            raise ValueError(f"slide {title!r} has no speaker notes")
        slide = self.prs.slides.add_slide(self.layouts[CONTENT_LAYOUT])
        slide.shapes.title.text_frame.text = title
        placeholder = slide.placeholders[1]
        placeholder.left, placeholder.top, placeholder.width, placeholder.height = Inches(LEFT), Inches(MESSAGE_Y), Inches(CONTENT_W), Inches(MESSAGE_H)
        paragraph = placeholder.text_frame.paragraphs[0]
        properties = paragraph._p.get_or_add_pPr()
        properties.set("marL", str(Inches(MESSAGE_INDENT)))
        properties.set("indent", str(-Inches(MESSAGE_INDENT)))
        fill_paragraph(paragraph, message, MESSAGE_PT, bold=True, color=BLUE)
        add_slide_number(slide)
        if footnote:
            add_text(slide, LEFT, FOOTER_Y, 8.0, 0.25, footnote, size=12, color=GREY)
        slide.notes_slide.notes_text_frame.text = notes
        return slide

    def aspect(self, name: str) -> float:
        if name not in self.figures:
            raise KeyError(f"no figure named {name!r}; the folder has {sorted(self.figures)}")
        with Image.open(self.figures[name]) as image:
            return image.width / image.height

    def picture(self, slide, name: str, x, y, height, letter: str | None = None) -> float:
        """Figure ``name`` at ``height`` inches and its own aspect ratio, uncropped, its panel letter above it; returns its width."""
        width = height * self.aspect(name)
        if letter:
            add_text(slide, x, y, 0.6, LABEL_H, f"({letter})", size=13, bold=True)
            y += LABEL_H
        picture = slide.shapes.add_picture(str(self.figures[name]), Inches(x), Inches(y), width=Inches(width), height=Inches(height))
        picture._element.nvPicPr.cNvPr.set("descr", name)  # the verifier reads the figure name here
        self.placed.append(name)
        return width

    def results(self, title: str, message: str, figures: list, bullets: list, notes: str, footnote: str = ""):
        """A results slide: one figure with the bullets beside it, or two figures of one height with the bullets below."""
        if len(figures) not in (1, 2):
            raise ValueError(f"{len(figures)} figures on slide {title!r}; one or two keep them large")
        slide = self.slide(title, message, notes, footnote)
        if len(figures) == 1:
            height = min(BOTTOM - TOP - 0.2, SINGLE_MAX_W / self.aspect(figures[0]))
            x = LEFT + self.picture(slide, figures[0], LEFT, TOP, height) + 0.4
            add_text(slide, x, TOP + 0.25, LEFT + CONTENT_W - x, BOTTOM - TOP, bullets, bullets=True, space_after=14)
            return slide
        total_aspect = sum(self.aspect(name) for name in figures)
        height = min(PAIR_MAX_H, (CONTENT_W - FIGURE_GAP) / total_aspect)
        x = LEFT + (CONTENT_W - FIGURE_GAP - height * total_aspect) / 2
        for name, letter in zip(figures, "ab"):
            x += self.picture(slide, name, x, TOP, height, letter) + FIGURE_GAP
        y = TOP + LABEL_H + height + 0.25
        add_text(slide, LEFT, y, CONTENT_W, BOTTOM - y, bullets, bullets=True, space_after=6)
        return slide

    def save(self) -> None:
        missing = sorted(set(self.figures) - set(self.placed) - self.left_out)
        repeated = sorted({name for name in self.placed if self.placed.count(name) > 1})
        if missing or repeated:
            raise SystemExit(f"figures of the folder not placed: {missing}; placed more than once: {repeated}")
        for slide in self.prs.slides:
            equations.add_fallbacks(slide.shapes._spTree)
        self.output.parent.mkdir(parents=True, exist_ok=True)
        self.prs.save(self.output)
        print(f"{len(self.prs.slides)} slides, {len(self.placed)} figures written to {self.output}")
