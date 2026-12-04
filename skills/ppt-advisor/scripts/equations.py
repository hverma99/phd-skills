"""A LaTeX subset as Office Math (OMML), so PowerPoint typesets a deck's notation with its equation editor.

Supported: letters, digits and operators; Greek letters and the relation and operator commands of SYMBOLS; _ and ^
with a braced group or one atom; \\frac, \\sqrt, \\bar, \\hat, \\tilde, \\dot, \\vec; \\sum, \\prod and \\int with
limits and a braced body; \\underbrace{..}_{..}; \\left( .. \\right); \\min, \\max, \\lim and friends with a lower
limit; \\mathrm (upright), \\mathbf (bold upright, the group's style for sets), \\mathcal, \\mathbb, \\text.
Anything else raises with the formula in the message.
"""

import copy
import re

from lxml import etree

A = "http://schemas.openxmlformats.org/drawingml/2006/main"
M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
A14 = "http://schemas.microsoft.com/office/drawing/2010/main"
MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
MATH_FONT, TEXT_FONT = "Cambria Math", "Cambria"
LABEL_TEXT_SCALE = 0.62  # plain text under a brace is not scaled by PowerPoint the way math is

TOKEN = re.compile(r"\\[A-Za-z]+|\\.|\s+|.")
GREEK = {
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ϵ", "varepsilon": "ε", "zeta": "ζ", "eta": "η",
    "theta": "θ", "iota": "ι", "kappa": "κ", "lambda": "λ", "mu": "μ", "nu": "ν", "xi": "ξ", "pi": "π", "rho": "ρ",
    "sigma": "σ", "tau": "τ", "upsilon": "υ", "phi": "ϕ", "varphi": "φ", "chi": "χ", "psi": "ψ", "omega": "ω",
    "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ", "Lambda": "Λ", "Xi": "Ξ", "Pi": "Π", "Sigma": "Σ", "Phi": "Φ", "Psi": "Ψ", "Omega": "Ω",
}
SYMBOLS = GREEK | {
    "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "ne": "≠", "neq": "≠", "approx": "≈", "sim": "∼", "propto": "∝", "equiv": "≡",
    "ll": "≪", "gg": "≫", "in": "∈", "notin": "∉", "subset": "⊂", "subseteq": "⊆", "cup": "∪", "cap": "∩", "setminus": "∖",
    "forall": "∀", "exists": "∃", "times": "×", "cdot": "·", "pm": "±", "infty": "∞", "partial": "∂", "nabla": "∇",
    "to": "→", "rightarrow": "→", "Rightarrow": "⇒", "leftrightarrow": "↔", "mapsto": "↦", "ldots": "…", "cdots": "⋯", "mid": "∣",
    ",": " ", ";": " ", "quad": " ", "{": "{", "}": "}", "%": "%", "&": "&", "_": "_",
}
CHARS = {"-": "−", "*": "∗"}
DELIMITERS = {"\\{": "{", "\\}": "}", ".": ""}
RUN_STYLES = {"mathrm": "upright", "mathbf": "bold", "mathcal": "script", "mathbb": "double", "text": "text"}
STYLE_PROPERTIES = {"upright": ("sty", "p"), "bold": ("sty", "b"), "script": ("scr", "script"), "double": ("scr", "double-struck"), "text": ("nor", None)}
ACCENTS = {"hat": "̂", "tilde": "̃", "dot": "̇", "vec": "⃗"}
NARY = {"sum": ("∑", "undOvr"), "prod": ("∏", "undOvr"), "int": ("∫", "subSup")}
LIMIT_OPERATORS = {"min": "min", "max": "max", "argmin": "arg min", "argmax": "arg max", "lim": "lim", "sup": "sup", "inf": "inf"}
UPRIGHT_FUNCTIONS = ("exp", "log", "ln", "sin", "cos", "tan", "tanh", "det", "arg")


class Parser:
    """Recursive descent over the tokens of one formula; nodes are tuples headed by their kind."""

    def __init__(self, source: str):
        self.source, self.tokens, self.position = source, TOKEN.findall(source), 0

    def peek(self):
        return self.tokens[self.position] if self.position < len(self.tokens) else None

    def take(self) -> str:
        if self.position >= len(self.tokens):
            raise ValueError(f"formula ends early: {self.source!r}")
        self.position += 1
        return self.tokens[self.position - 1]

    def skip_spaces(self) -> None:
        while self.peek() is not None and self.peek().isspace():
            self.take()

    def sequence(self, stop: str | None = None) -> list:
        nodes = []
        self.skip_spaces()
        while self.peek() is not None and self.peek() != stop:
            nodes.append(self.scripted(self.atom()))
            self.skip_spaces()
        if stop is not None and self.take() != stop:
            raise ValueError(f"expected {stop!r} in {self.source!r}")
        return nodes

    def group(self) -> list:
        """A braced group, or the single atom that follows."""
        self.skip_spaces()
        if self.peek() == "{":
            self.take()
            return self.sequence("}")
        return [self.atom()]

    def raw_group(self) -> str:
        if self.take() != "{":
            raise ValueError(f"expected a braced group in {self.source!r}")
        parts = []
        while (token := self.take()) != "}":
            parts.append(token)
        return "".join(parts)

    def scripts(self) -> tuple:
        sub = sup = None
        while self.peek() in ("_", "^"):
            if self.take() == "_":
                sub = self.group()
            else:
                sup = self.group()
        return sub, sup

    def scripted(self, base: tuple) -> tuple:
        sub, sup = self.scripts()
        return base if sub is None and sup is None else ("script", base, sub, sup)

    def atom(self) -> tuple:
        token = self.take()
        if token == "{":
            return ("row", self.sequence("}"))
        if not token.startswith("\\"):
            return ("run", CHARS.get(token, token), "math")
        name = token[1:]
        if name in SYMBOLS:
            return ("run", SYMBOLS[name], "math")
        if name in RUN_STYLES:
            return ("run", self.raw_group(), RUN_STYLES[name])
        if name in UPRIGHT_FUNCTIONS:
            return ("run", name, "upright")
        if name == "frac":
            return ("frac", self.group(), self.group())
        if name == "sqrt":
            return ("sqrt", self.group())
        if name == "bar":
            return ("bar", self.group())
        if name in ACCENTS:
            return ("accent", ACCENTS[name], self.group())
        if name in NARY:
            sub, sup = self.scripts()
            return ("nary", name, sub, sup, self.group())
        if name == "underbrace":
            body = self.group()
            if self.take() != "_":
                raise ValueError(f"\\underbrace needs a label in {self.source!r}")
            return ("underbrace", body, self.group())
        if name in LIMIT_OPERATORS:
            sub, _ = self.scripts()
            return ("run", LIMIT_OPERATORS[name], "upright") if sub is None else ("limit", LIMIT_OPERATORS[name], sub)
        if name == "left":
            opening = self.take()
            body = self.sequence("\\right")
            closing = self.take()
            return ("delimited", DELIMITERS.get(opening, opening), DELIMITERS.get(closing, closing), body)
        raise ValueError(f"unsupported command {token!r} in {self.source!r}")


def math(parent, name: str, val: str | None = None):
    node = etree.SubElement(parent, f"{{{M}}}{name}")
    if val is not None:
        node.set(f"{{{M}}}val", val)
    return node


def run_properties(parent, size_pt: float, color: str, italic: bool, bold: bool = False, font: str = MATH_FONT) -> None:
    properties = etree.SubElement(parent, f"{{{A}}}rPr", lang="en-US", sz=str(round(size_pt * 100)), b="1" if bold else "0", i="1" if italic else "0")
    etree.SubElement(etree.SubElement(properties, f"{{{A}}}solidFill"), f"{{{A}}}srgbClr", val=color)
    etree.SubElement(properties, f"{{{A}}}latin", typeface=font)


def control_properties(parent, size_pt: float, color: str) -> None:
    run_properties(math(parent, "ctrlPr"), size_pt, color, italic=True)


def render_run(parent, text: str, style: str, size_pt: float, color: str, text_size_pt: float | None) -> None:
    run = math(parent, "r")
    if style in STYLE_PROPERTIES:
        math(math(run, "rPr"), *STYLE_PROPERTIES[style])
    if style == "text":
        run_properties(run, text_size_pt or size_pt, color, italic=False, font=TEXT_FONT)
        text = text.replace("-", "‑")  # a hyphen in a math zone is drawn as a minus sign
    else:
        run_properties(run, size_pt, color, italic=style in ("math", "script"), bold=style == "bold")
    math(run, "t").text = text


def render(parent, nodes: list, size_pt: float, color: str, text_size_pt: float | None = None) -> None:
    """Appends the OMML of ``nodes`` to ``parent``; adjacent runs of one style become one m:r. Plain text takes ``text_size_pt``."""
    merged = []
    for node in nodes:
        if node[0] == "row":
            merged.extend(node[1])
        else:
            merged.append(node)
    index = 0
    while index < len(merged):
        node = merged[index]
        kind = node[0]
        if kind == "run":
            text, style = node[1], node[2]
            while index + 1 < len(merged) and merged[index + 1][0] == "run" and merged[index + 1][2] == style:
                index += 1
                text += merged[index][1]
            render_run(parent, text, style, size_pt, color, text_size_pt)
        elif kind == "script":
            _, base, sub, sup = node
            tag = "sSubSup" if sub is not None and sup is not None else "sSub" if sub is not None else "sSup"
            element = math(parent, tag)
            control_properties(math(element, tag + "Pr"), size_pt, color)
            render(math(element, "e"), [base], size_pt, color)
            if sub is not None:
                render(math(element, "sub"), sub, size_pt, color)
            if sup is not None:
                render(math(element, "sup"), sup, size_pt, color)
        elif kind == "frac":
            element = math(parent, "f")
            control_properties(math(element, "fPr"), size_pt, color)
            render(math(element, "num"), node[1], size_pt, color)
            render(math(element, "den"), node[2], size_pt, color)
        elif kind == "sqrt":
            element = math(parent, "rad")
            properties = math(element, "radPr")
            math(properties, "degHide", "1")
            control_properties(properties, size_pt, color)
            math(element, "deg")
            render(math(element, "e"), node[1], size_pt, color)
        elif kind == "bar":
            element = math(parent, "bar")
            properties = math(element, "barPr")
            math(properties, "pos", "top")
            control_properties(properties, size_pt, color)
            render(math(element, "e"), node[1], size_pt, color)
        elif kind == "accent":
            element = math(parent, "acc")
            properties = math(element, "accPr")
            math(properties, "chr", node[1])
            control_properties(properties, size_pt, color)
            render(math(element, "e"), node[2], size_pt, color)
        elif kind == "nary":
            _, name, sub, sup, body = node
            symbol, limit_location = NARY[name]
            element = math(parent, "nary")
            properties = math(element, "naryPr")
            math(properties, "chr", symbol)
            math(properties, "limLoc", limit_location)
            if sub is None:
                math(properties, "subHide", "1")
            if sup is None:
                math(properties, "supHide", "1")
            control_properties(properties, size_pt, color)
            render(math(element, "sub"), sub or [], size_pt, color)
            render(math(element, "sup"), sup or [], size_pt, color)
            render(math(element, "e"), body, size_pt, color)
        elif kind == "underbrace":
            element = math(parent, "limLow")
            control_properties(math(element, "limLowPr"), size_pt, color)
            brace = math(math(element, "e"), "groupChr")
            properties = math(brace, "groupChrPr")
            math(properties, "chr", "⏟")
            math(properties, "pos", "bot")
            math(properties, "vertJc", "top")
            control_properties(properties, size_pt, color)
            render(math(brace, "e"), node[1], size_pt, color)
            render(math(element, "lim"), node[2], size_pt, color, text_size_pt=size_pt * LABEL_TEXT_SCALE)
        elif kind == "limit":
            element = math(parent, "limLow")
            control_properties(math(element, "limLowPr"), size_pt, color)
            render(math(element, "e"), [("run", node[1], "upright")], size_pt, color)
            render(math(element, "lim"), node[2], size_pt, color)
        elif kind == "delimited":
            element = math(parent, "d")
            properties = math(element, "dPr")
            math(properties, "begChr", node[1])
            math(properties, "endChr", node[2])
            control_properties(properties, size_pt, color)
            render(math(element, "e"), node[3], size_pt, color)
        else:
            raise ValueError(f"no OMML for node {kind!r}")
        index += 1


def equation(latex: str, size_pt: float, color: str, display: bool = False):
    """The a14:m element of ``latex`` for an a:p: inline (m:oMath), or a left-aligned display paragraph (m:oMathPara)."""
    wrapper = etree.Element(f"{{{A14}}}m", nsmap={"a14": A14, "m": M, "a": A})
    holder = wrapper
    if display:
        holder = math(wrapper, "oMathPara")
        math(math(holder, "oMathParaPr"), "jc", "left")
    render(math(holder, "oMath"), Parser(latex).sequence(), size_pt, color)
    return wrapper


def add_fallbacks(shape_tree) -> int:
    """Wraps every shape that holds an equation in mc:AlternateContent with a plain-text copy for readers without
    a14 (PowerPoint writes equations the same way); returns the number of shapes wrapped."""
    wrapped = 0
    for shape in list(shape_tree):
        if shape.find(f".//{{{A14}}}m") is None:
            continue
        plain = copy.deepcopy(shape)
        for equation_element in plain.findall(f".//{{{A14}}}m"):
            run = etree.Element(f"{{{A}}}r")
            etree.SubElement(run, f"{{{A}}}rPr", lang="en-US")
            etree.SubElement(run, f"{{{A}}}t").text = "".join(equation_element.itertext())
            equation_element.getparent().replace(equation_element, run)
        alternate = etree.Element(f"{{{MC}}}AlternateContent", nsmap={"mc": MC, "a14": A14})
        shape_tree.replace(shape, alternate)
        etree.SubElement(alternate, f"{{{MC}}}Choice", Requires="a14").append(shape)
        etree.SubElement(alternate, f"{{{MC}}}Fallback").append(plain)
        wrapped += 1
    return wrapped
