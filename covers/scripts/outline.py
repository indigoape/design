"""Turn the text of a built cover SVG into outlines, so the EPUB needs no fonts.

Used by build.py. Hand-rolled, small on purpose: Standard Ebooks does this with Inkscape's
text-to-path, and resvg's `usvg` does it too, but neither could be installed here (no Inkscape;
Homebrew has no resvg bottle for this macOS, and building it needs Rust). Swap in `usvg` or
`inkscape --export-text-to-path` where they are available.

It handles only what the cover templates write: <text> with x, y, an optional transform, and
font settings on the element or an ancestor <g> (class heading/text/mono, font-size,
font-weight, letter-spacing, text-anchor, fill). Shaping is HarfBuzz (uharfbuzz); outlines come
from the same font files the render uses, at the same variable-font settings as Chrome.

A character the main face lacks is set in the math-fallback face (Noto Sans Math), as the
browser's font fallback does. If neither face has it, outlining fails: no .notdef boxes.
"""

import json
import xml.etree.ElementTree as ET
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

SVG = "http://www.w3.org/2000/svg"
INHERITED = ("class", "font-size", "font-weight", "letter-spacing", "text-anchor", "fill")
FALLBACK = "math-fallback"


class MissingGlyph(ValueError):
    """A character that neither the main face nor the fallback can draw."""


class Fonts:
    """The cover's font files, by role, with HarfBuzz fonts cached by (role, weight, size)."""

    def __init__(self, fontdir: Path, families: dict[str, str], manifest: dict):
        self.files: dict[str, Path] = {}
        for role, family in families.items():
            for f in manifest["files"]:
                if f["family"] == family and f["path"].endswith(".ttf") and "Italic" not in f["path"]:
                    self.files[role] = fontdir / Path(f["path"]).relative_to("ofl")
                    break
        self._cache: dict[tuple[str, int, float], tuple[hb.Font, int]] = {}

    def get(self, role: str, weight: int, size: float) -> tuple[hb.Font, int]:
        key = (role, weight, size)
        if key not in self._cache:
            face = hb.Face(hb.Blob.from_file_path(str(self.files[role])))
            font = hb.Font(face)
            axes = {a.tag: a for a in face.axis_infos}
            variations = {}
            if "wght" in axes:
                variations["wght"] = weight
            if "opsz" in axes:  # Chrome's font-optical-sizing: auto sets opsz to the size in px
                variations["opsz"] = max(axes["opsz"].min_value, min(axes["opsz"].max_value, size))
            if variations:
                font.set_variations(variations)
            self._cache[key] = (font, face.upem)
        return self._cache[key]


def runs(text: str, role: str, weight: int, size: float, fonts: Fonts) -> list[tuple[str, str]]:
    """Split text into (role, substring) runs: the main face where it has the glyph, else the fallback."""
    main, _ = fonts.get(role, weight, size)
    fallback, _ = fonts.get(FALLBACK, 400, size)
    out: list[tuple[str, str]] = []
    for ch in text:
        if main.get_nominal_glyph(ord(ch)):
            r = role
        elif fallback.get_nominal_glyph(ord(ch)):
            r = FALLBACK
        else:
            raise MissingGlyph(f"U+{ord(ch):04X} {ch!r} is in neither the {role} face nor the fallback")
        if out and out[-1][0] == r:
            out[-1] = (r, out[-1][1] + ch)
        else:
            out.append((r, ch))
    return out


def shape(text: str, role: str, weight: int, size: float, fonts: Fonts) -> list[tuple[str, list, list]]:
    """Shape each run; return (role, glyph_infos, glyph_positions) per run. Fails on any .notdef."""
    shaped = []
    for r, chunk in runs(text, role, weight, size, fonts):
        font, _ = fonts.get(r, weight if r == role else 400, size)
        buf = hb.Buffer()
        buf.add_str(chunk)
        buf.guess_segment_properties()
        hb.shape(font, buf)
        if any(i.codepoint == 0 for i in buf.glyph_infos):
            raise MissingGlyph(f"{chunk!r} shaped to .notdef in the {r} face")
        shaped.append((r, buf.glyph_infos, buf.glyph_positions))
    return shaped


def text_path(text: str, a: dict, fonts: Fonts) -> tuple[str, float]:
    role = a.get("class", "text").split()[0]
    size = float(a.get("font-size", 16))
    weight = int(a.get("font-weight", 400))
    spacing = float(a.get("letter-spacing", 0))
    pen = SVGPathPen(None)
    x = 0.0
    for r, infos, positions in shape(text, role, weight, size, fonts):
        font, upem = fonts.get(r, weight if r == role else 400, size)
        scale = size / upem
        for info, pos in zip(infos, positions):
            gx = x + pos.x_offset * scale
            gy = -pos.y_offset * scale
            font.draw_glyph_with_pen(info.codepoint, TransformPen(pen, (scale, 0, 0, -scale, gx, gy)))
            x += pos.x_advance * scale + spacing
    return pen.getCommands(), x


def _attrs(el: ET.Element, parents: dict) -> dict:
    out, node = {}, el
    while node is not None:
        for k in INHERITED:
            if k not in out and k in node.attrib:
                out[k] = node.attrib[k]
        node = parents.get(node)
    return out


def outline(svg_text: str, fontdir: Path, families: dict[str, str], manifest: dict) -> str:
    """Return svg_text with every <text> turned into a <path>, and the logo space removed."""
    ET.register_namespace("", SVG)
    root = ET.fromstring(svg_text)
    parents = {c: p for p in root.iter() for c in p}
    fonts = Fonts(fontdir, families, manifest)

    for g in [e for e in root.iter() if e.get("data-role") == "logo-space"]:
        parents[g].remove(g)
    for style in root.findall(f"{{{SVG}}}style"):
        root.remove(style)

    parents = {c: p for p in root.iter() for c in p}
    for el in list(root.iter(f"{{{SVG}}}text")):
        a = _attrs(el, parents)
        d, width = text_path(el.text or "", a, fonts)
        x = float(el.get("x", 0))
        y = float(el.get("y", 0))
        anchor = a.get("text-anchor", "start")
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        path = ET.Element(f"{{{SVG}}}path", {"d": d, "fill": a.get("fill", "#000")})
        t = f"translate({x:.2f} {y:.2f})"
        if el.get("transform"):
            t = f"{el.get('transform')} {t}"
        path.set("transform", t)
        path.set("data-text", el.text or "")
        parent = parents[el]
        parent.insert(list(parent).index(el), path)
        parent.remove(el)
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root, encoding="unicode") + "\n"


def load_manifest(repo: Path) -> dict:
    return json.loads((repo / "covers" / "scripts" / "fonts.json").read_text(encoding="utf-8"))
