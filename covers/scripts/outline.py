"""Turn the text of a built cover SVG into outlines, so the EPUB needs no fonts.

Used by build.py. Hand-rolled, small on purpose: Standard Ebooks and Inkscape do this with
Inkscape's text-to-path, and resvg's `usvg` does it too, but neither could be installed here
(no Inkscape; Homebrew has no resvg bottle for this macOS, and building it needs Rust). Swap
in `usvg` or `inkscape --export-text-to-path` where they are available.

It handles only what the cover templates write: <text> with x, y, an optional transform, and
font settings on the element or an ancestor <g> (class heading/text/mono, font-size,
font-weight, letter-spacing, text-anchor, fill). Shaping is HarfBuzz (uharfbuzz), outlines come
from the same font files the render uses, at the same variable-font settings as Chrome.
"""

import json
import xml.etree.ElementTree as ET
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

SVG = "http://www.w3.org/2000/svg"
INHERITED = ("class", "font-size", "font-weight", "letter-spacing", "text-anchor", "fill")


class _Fonts:
    def __init__(self, fontdir: Path, families: dict[str, str], manifest: dict):
        self.files = {}
        for role, family in families.items():
            for f in manifest["files"]:
                if f["family"] == family and f["path"].endswith(".ttf") and "Italic" not in f["path"]:
                    self.files[role] = fontdir / Path(f["path"]).relative_to("ofl")
                    break
        self.cache: dict[tuple, tuple] = {}

    def get(self, role: str, weight: int, size: float):
        path = self.files[role]
        blob = hb.Blob.from_file_path(str(path))
        face = hb.Face(blob)
        font = hb.Font(face)
        axes = {a.tag for a in face.axis_infos}
        variations = {}
        if "wght" in axes:
            variations["wght"] = weight
        if "opsz" in axes:  # Chrome's font-optical-sizing: auto sets opsz to the size in px
            info = next(a for a in face.axis_infos if a.tag == "opsz")
            variations["opsz"] = max(info.min_value, min(info.max_value, size))
        if variations:
            font.set_variations(variations)
        return font, face.upem


def _attrs(el: ET.Element, parents: dict) -> dict:
    out, node = {}, el
    while node is not None:
        for k in INHERITED:
            if k not in out and k in node.attrib:
                out[k] = node.attrib[k]
        node = parents.get(node)
    return out


def _text_path(text: str, a: dict, fonts: _Fonts) -> tuple[str, float]:
    role = a.get("class", "text").split()[0]
    size = float(a.get("font-size", 16))
    weight = int(a.get("font-weight", 400))
    spacing = float(a.get("letter-spacing", 0))
    font, upem = fonts.get(role, weight, size)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    scale = size / upem
    pen = SVGPathPen(None)
    x = 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gx = x + pos.x_offset * scale
        gy = -pos.y_offset * scale
        font.draw_glyph_with_pen(info.codepoint, TransformPen(pen, (scale, 0, 0, -scale, gx, gy)))
        x += pos.x_advance * scale + spacing
    return pen.getCommands(), x


def outline(svg_text: str, fontdir: Path, families: dict[str, str], manifest: dict) -> str:
    """Return svg_text with every <text> turned into a <path>, and the logo space removed."""
    ET.register_namespace("", SVG)
    root = ET.fromstring(svg_text)
    parents = {c: p for p in root.iter() for c in p}
    fonts = _Fonts(fontdir, families, manifest)

    for g in [e for e in root.iter() if e.get("data-role") == "logo-space"]:
        parents[g].remove(g)
    for style in root.findall(f"{{{SVG}}}style"):
        root.remove(style)

    parents = {c: p for p in root.iter() for c in p}
    for el in [e for e in root.iter(f"{{{SVG}}}text")]:
        a = _attrs(el, parents)
        d, width = _text_path(el.text or "", a, fonts)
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
