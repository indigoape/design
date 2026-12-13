# /// script
# requires-python = ">=3.12"
# dependencies = ["jinja2==3.1.5", "pillow==13.0.0", "skia-pathops==0.8.0.post2", "fonttools==4.55.3"]
# ///
"""Build logo concepts from a round's concepts.json and tokens/tokens.json.

    uv run logo/scripts/logo_build.py                            # round 1: logo/concepts.json
    uv run logo/scripts/logo_build.py logo/round-2/concepts.json # round 2

Each round writes beside its own concepts.json: concepts/, views/ and contrast.md.

Reuses the cover build (covers/scripts/build.py): the same token reader, WCAG contrast sum,
drawn-colour check, headless Chrome and screenshot. For each concept and variant this:

1. checks every declared pair (mark on background, detail on mark) at 3:1, that every colour is
   a token, and that the concept keeps to the teardown's colour limit; nothing is drawn if not;
2. writes concepts/<id>/<variant>.svg (transparent background) and checks the drawn SVG
   uses no colour outside its pairs;
3. renders the one-colour mark at 512 px and counts its regions (shapes plus holes, as the
   teardown counts Simple Icons subpaths); stops above the limit.

Then it renders the review views into views/ and writes contrast.md.
"""

import json
import math
import re
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

def _cover_build():
    """covers/scripts/build.py, loaded under its own name so it never clashes with this file."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("cover_build", REPO / "covers" / "scripts" / "build.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_cb = _cover_build()
AA_GRAPHIC, check_colours_used, colours, contrast = _cb.AA_GRAPHIC, _cb.check_colours_used, _cb.colours, _cb.contrast
find_chrome, load_tokens, screenshot = _cb.find_chrome, _cb.load_tokens, _cb.screenshot

CONCEPTS = REPO / "logo" / "concepts.json"
OUT = REPO / "logo" / "concepts"
VIEWS = REPO / "logo" / "views"
BOX = 100  # every concept is drawn in a 100 by 100 box


def _num(v: float) -> str:
    return f"{v:g}"


def shape_svg(s: dict) -> str:
    t = s["type"]
    if t == "circle":
        return f'<circle cx="{_num(s["cx"])}" cy="{_num(s["cy"])}" r="{_num(s["r"])}"/>'
    if t == "ellipse":
        return f'<ellipse cx="{_num(s["cx"])}" cy="{_num(s["cy"])}" rx="{_num(s["rx"])}" ry="{_num(s["ry"])}"/>'
    if t == "rect":
        rx = f' rx="{_num(s["rx"])}"' if s.get("rx") else ""
        return f'<rect x="{_num(s["x"])}" y="{_num(s["y"])}" width="{_num(s["w"])}" height="{_num(s["h"])}"{rx}/>'
    if t == "polygon":
        return '<polygon points="' + " ".join(f"{_num(x)},{_num(y)}" for x, y in s["points"]) + '"/>'
    if t in ("capsule", "frame"):
        return f'<path d="{shape_d(s)}"/>'
    if t == "sector":
        # A pie slice from angle start to end (degrees, clockwise from +x, SVG y down).
        cx, cy, r, a0, a1 = s["cx"], s["cy"], s["r"], math.radians(s["start"]), math.radians(s["end"])
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        large = 1 if (s["end"] - s["start"]) % 360 > 180 else 0
        return (f'<path d="M{_num(cx)} {_num(cy)} L{x0:.3f} {y0:.3f} '
                f'A{_num(r)} {_num(r)} 0 {large} 1 {x1:.3f} {y1:.3f} Z"/>')
    sys.exit(f"unknown shape type {t!r}")


def capsule_d(s: dict) -> str:
    """A bar of width w with fully round ends, from (x1, y1) to (x2, y2): a stroked line, as a shape."""
    x1, y1, x2, y2, r = s["x1"], s["y1"], s["x2"], s["y2"], s["w"] / 2
    length = math.hypot(x2 - x1, y2 - y1)
    nx, ny = -(y2 - y1) / length * r, (x2 - x1) / length * r

    def f(v: float) -> str:
        return f"{round(v, 3):g}"

    return (f"M{f(x1 + nx)} {f(y1 + ny)} L{f(x2 + nx)} {f(y2 + ny)} A{f(r)} {f(r)} 0 0 0 {f(x2 - nx)} {f(y2 - ny)} "
            f"L{f(x1 - nx)} {f(y1 - ny)} A{f(r)} {f(r)} 0 0 0 {f(x1 + nx)} {f(y1 + ny)} Z")


def expand_pixels(rows: list[str]) -> list[dict]:
    """Pixel rows ('#' ink, '.' clear) as one rect per horizontal run, for the hinted small sizes."""
    if any(len(r) != len(rows) for r in rows):
        sys.exit("pixels must be square: as many rows as columns")
    out = []
    for y, row in enumerate(rows):
        for m in re.finditer(r"#+", row):
            out.append({"type": "rect", "x": m.start(), "y": y, "w": m.end() - m.start(), "h": 1, "part": "pixels"})
    return out


def shape_d(s: dict) -> str:
    """The shape as SVG path data, for the boolean operations."""
    t = s["type"]
    if t == "capsule":
        return capsule_d(s)
    if t == "frame":
        # A rounded-square ring of thickness t: the outer edge clockwise, the inner edge drawn the
        # other way round, so it stays a hole under the non-zero fill rule.
        outer = {"type": "rect", "x": s["x"], "y": s["y"], "w": s["w"], "h": s["h"], "rx": s["rx"]}
        k = s["t"]
        x, y, w, h, r = s["x"] + k, s["y"] + k, s["w"] - 2 * k, s["h"] - 2 * k, max(s["rx"] - k, 0)
        a = f"A{_num(r)} {_num(r)} 0 0 0"
        inner = (f"M{_num(x + r)} {_num(y)} {a} {_num(x)} {_num(y + r)} V{_num(y + h - r)} {a} {_num(x + r)} "
                 f"{_num(y + h)} H{_num(x + w - r)} {a} {_num(x + w)} {_num(y + h - r)} V{_num(y + r)} {a} "
                 f"{_num(x + w - r)} {_num(y)} Z")
        return shape_d(outer) + " " + inner
    if t in ("circle", "ellipse"):
        cx, cy = s["cx"], s["cy"]
        rx, ry = (s["r"], s["r"]) if t == "circle" else (s["rx"], s["ry"])
        return (f"M{_num(cx - rx)} {_num(cy)} A{_num(rx)} {_num(ry)} 0 1 0 {_num(cx + rx)} {_num(cy)} "
                f"A{_num(rx)} {_num(ry)} 0 1 0 {_num(cx - rx)} {_num(cy)} Z")
    if t == "rect":
        x, y, w, h = s["x"], s["y"], s["w"], s["h"]
        r = min(s.get("rx", 0), w / 2, h / 2)
        if not r:
            return f"M{_num(x)} {_num(y)} H{_num(x + w)} V{_num(y + h)} H{_num(x)} Z"
        a = f"A{_num(r)} {_num(r)} 0 0 1"
        return (f"M{_num(x + r)} {_num(y)} H{_num(x + w - r)} {a} {_num(x + w)} {_num(y + r)} "
                f"V{_num(y + h - r)} {a} {_num(x + w - r)} {_num(y + h)} H{_num(x + r)} "
                f"{a} {_num(x)} {_num(y + h - r)} V{_num(y + r)} {a} {_num(x + r)} {_num(y)} Z")
    if t == "polygon":
        (x0, y0), *rest = s["points"]
        return f"M{_num(x0)} {_num(y0)} " + " ".join(f"L{_num(x)} {_num(y)}" for x, y in rest) + " Z"
    return re.search(r' d="([^"]+)"', shape_svg(s)).group(1)  # sector


def flatten(body: list[dict], holes: list[dict], over: list[dict], clip: list[dict] | None = None) -> str:
    """(union of body) minus (union of holes), plus (union of over), cut to (union of clip) if any,
    as one path's data.

    Boolean operations by skia-pathops (Skia's PathOps, as fontTools and picosvg use it); SVG path
    parsing and writing by fontTools. Arcs become cubic curves.
    """
    import pathops
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.svgLib.path import parse_path

    def union(shapes: list[dict]) -> "pathops.Path":
        out = pathops.Path()
        for s in shapes:
            p = pathops.Path()
            parse_path(shape_d(s), p.getPen())
            out = pathops.op(out, p, pathops.PathOp.UNION)
        return out

    result = union(body)
    if holes:
        result = pathops.op(result, union(holes), pathops.PathOp.DIFFERENCE)
    if over:
        result = pathops.op(result, union(over), pathops.PathOp.UNION)
    if clip:
        result = pathops.op(result, union(clip), pathops.PathOp.INTERSECTION)
    pen = SVGPathPen(None, ntos=lambda v: f"{round(v, 3):g}")
    result.draw(pen)
    return pen.getCommands()


def mark_svg(concept: dict, variant: dict, c: dict[str, str], vid: str = "v", size: int | None = None) -> str:
    """The mark as a standalone SVG, transparent background.

    With "flatten" in the concept, the mark is one plain path with its holes cut out (no masks), so
    it prints cleanly. Otherwise (round 1) holes are cut with a mask.
    """
    shapes = expand_pixels(concept["pixels"]) + concept["shapes"] if "pixels" in concept else concept["shapes"]
    box = concept.get("box", BOX)
    body = [s for s in shapes if s.get("role", "body") == "body"]
    over = [s for s in shapes if s.get("role") == "over"]
    clip = [s for s in shapes if s.get("role") == "clip"]
    detail = [s for s in shapes if s.get("role") == "detail"]
    holes = [s for s in shapes if s.get("role") == "hole"]
    if not variant.get("detail"):
        holes, detail = holes + detail, []
    mid = f"m-{concept['id']}-{vid}"
    wh = f' width="{size}" height="{size}"' if size else ""
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {box} {box}"{wh} role="img" '
           f'aria-label="Indigo Ape logo concept: {concept["name"]}">',
           f"<title>Indigo Ape: {concept['name']}</title>"]
    if concept.get("flatten"):
        out.append(f'<path fill="{c[variant["mark"]]}" d="{flatten(body, holes, over, clip)}"/>')
        if detail:
            out.append(f'<path fill="{c[variant["detail"]]}" d="{flatten(detail, [], [])}"/>')
        out.append("</svg>")
        return "\n".join(out) + "\n"
    if over or clip:
        sys.exit(f"{concept['id']}: 'over' and 'clip' shapes need \"flatten\": true")
    mask = ""
    if holes:
        out.append(f'<defs><mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="{box}" height="{box}">'
                   f'<rect width="{box}" height="{box}" fill="#fff"/><g fill="#000">'
                   + "".join(shape_svg(s) for s in holes) + "</g></mask></defs>")
        mask = f' mask="url(#{mid})"'
    out.append(f'<g fill="{c[variant["mark"]]}"{mask}>' + "".join(shape_svg(s) for s in body) + "</g>")
    if detail:
        out.append(f'<g fill="{c[variant["detail"]]}">' + "".join(shape_svg(s) for s in detail) + "</g>")
    out.append("</svg>")
    return "\n".join(out) + "\n"


def pairs(concept: dict, variant: dict) -> list[dict]:
    """The declared pairs for one variant, in the cover build's graphic_pairs form."""
    ps = [{"text": "mark", "fg": variant["mark"], "bg": variant["bg"]}]
    if variant.get("detail") and any(s.get("role") == "detail" for s in concept["shapes"]):
        ps.append({"text": "detail", "fg": variant["detail"], "bg": variant["mark"]})
    return ps


def strip_masks(svg: str) -> str:
    """Mask contents are not drawn colours; take them out before the drawn-colour check."""
    masks = re.findall(r"<mask\b.*?</mask>", svg, flags=re.S)
    for m in masks:
        if set(re.findall(r'fill="([^"]+)"', m)) - {"#fff", "#000"}:
            sys.exit("a mask uses a colour other than #fff and #000")
    return re.sub(r"<mask\b.*?</mask>", "", svg, flags=re.S)


def check_concept(concept: dict, variants: dict, c: dict[str, str], limits: dict) -> list[tuple]:
    """Check one concept in every variant. Returns (variant, element, fg, bg, ratio) rows."""
    rows, failures = [], []
    most = 0
    for vid, v in variants.items():
        for key in ("mark", "detail", "bg"):
            if v.get(key) and v[key] not in c:
                sys.exit(f"{concept['id']}/{vid}: {key} {v[key]!r} is not a token")
        ps = pairs(concept, v)
        most = max(most, len({p["fg"] for p in ps}))
        for p in ps:
            r = contrast(c[p["fg"]], c[p["bg"]])
            rows.append((vid, p["text"], p["fg"], p["bg"], r))
            if r < AA_GRAPHIC:
                failures.append(f"{concept['id']}/{vid}: {p['text']} {p['fg']} on {p['bg']} is {r:.2f}, needs {AA_GRAPHIC}")
        svg = mark_svg(concept, v, c, vid)
        check_colours_used({"id": f"{concept['id']}/{vid}", "text_pairs": [], "graphic_pairs": ps}, strip_masks(svg), c)
    if failures:
        sys.exit("Contrast too low:\n" + "\n".join(failures))
    if most > limits["colours"]:
        sys.exit(f"{concept['id']}: {most} colours in the mark, the limit is {limits['colours']}")
    return rows


def count_regions(img) -> int:
    """Shapes plus enclosed holes in a one-colour image (dark ink on light).

    Ink is joined 8-way and background 4-way, the usual pairing so a hole and its rim agree.
    A ring is 2, as Simple Icons would draw it with 2 subpaths.
    """
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    ink = [[px[x, y] < 128 for x in range(w)] for y in range(h)]
    seen = [[False] * w for _ in range(h)]
    shapes = holes = 0
    for y0 in range(h):
        for x0 in range(w):
            if seen[y0][x0]:
                continue
            kind = ink[y0][x0]
            steps = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            if kind:
                steps += [(1, 1), (1, -1), (-1, 1), (-1, -1)]
            stack, border = [(x0, y0)], False
            seen[y0][x0] = True
            while stack:
                x, y = stack.pop()
                if x in (0, w - 1) or y in (0, h - 1):
                    border = True
                for dx, dy in steps:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < w and 0 <= ny < h and not seen[ny][nx] and ink[ny][nx] == kind:
                        seen[ny][nx] = True
                        stack.append((nx, ny))
            if kind:
                shapes += 1
            elif not border:
                holes += 1
    return shapes + holes


def chrome_shot(chrome: str, html: str, png: Path, w: int, h: int, tmp: Path) -> None:
    import subprocess

    page = tmp / f"{png.stem}.html"
    page.write_text(html, encoding="utf-8")
    subprocess.run(
        [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
         "--allow-file-access-from-files", "--virtual-time-budget=5000", f"--window-size={w},{h}",
         f"--screenshot={png}", page.as_uri()],
        check=True, capture_output=True,
    )


SHEET_CSS = (
    "<!doctype html><meta charset=utf-8><style>body{margin:0;background:#fff;font:15px 'Source Sans 3',"
    "system-ui,sans-serif;color:#120f0d}.row{display:flex;gap:28px;align-items:flex-end;padding:20px 24px}"
    ".panel{display:flex;gap:18px;align-items:flex-end;padding:18px;border-radius:6px}"
    "figure{margin:0;text-align:center}figcaption{font-size:12px;margin-top:6px;opacity:.75}"
    "h2{font-size:18px;margin:18px 24px 0}canvas{image-rendering:pixelated}</style>"
)


def zoom16(src: str, bg: str, size: int = 16, caption: str | None = None) -> str:
    """The raster at a small size, enlarged 4 times with no smoothing, so the sheet shows what it loses."""
    cap = caption if caption is not None else f"{size} px, 4&times;"
    return (f"<figure><canvas width={size} height={size} style='width:{4 * size}px;height:{4 * size}px' "
            f"data-src='{src}' data-bg='{bg}'></canvas><figcaption>{cap}</figcaption></figure>")


ZOOM_JS = """<script>
for (const c of document.querySelectorAll('canvas[data-src]')) {
  const i = new Image(); i.onload = () => { const x = c.getContext('2d'); const n = c.width;
    x.fillStyle = c.dataset.bg; x.fillRect(0, 0, n, n); x.drawImage(i, 0, 0, n, n); };
  i.src = c.dataset.src; }
</script>"""


def options_sheet(chrome: str, options: list[dict], variants: dict, c: dict, band_pngs: dict, png: Path,
                  tmp: Path) -> None:
    """Each option in a column: 512, 64, 32, 16 px on light and dark; its hinted 32 and 16 px at 4x;
    the cover band at 1:1; and the 460 px avatar."""
    html = [SHEET_CSS, "<div class=row style='align-items:flex-start'>"]
    for o in options:
        d = OUT / o["master"]
        html.append(f"<div style='width:820px'><h2 style='margin:0 0 4px'>{o['name']}</h2>"
                    f"<p style='margin:0 0 12px;font-size:14px'>{o['why']}</p>")
        for vid in ("light", "dark"):
            bg, fg = c[variants[vid]["bg"]], c["pitch"] if vid == "light" else c["flag"]
            src = (d / f"{vid}.svg").as_uri()
            html.append(f"<div class=panel style='background:{bg};color:{fg};margin-bottom:12px'>")
            for s in (512, 64, 32, 16):
                html.append(f"<figure><img src='{src}' width={s} height={s}><figcaption>{s} px</figcaption></figure>")
            html.append("</div>")
        html.append("<div style='display:flex;gap:12px;margin-bottom:12px'>")
        for vid in ("light", "dark"):
            bg, fg = c[variants[vid]["bg"]], c["pitch"] if vid == "light" else c["flag"]
            html.append(f"<div class=panel style='background:{bg};color:{fg}'>")
            for s in (32, 16):
                hint = OUT / o["hinted"][str(s)] / f"{vid}.svg"
                html.append(zoom16(hint.as_uri(), bg, s, f"{s} px hinted, 4&times;"))
            html.append("</div>")
        html.append("</div><div style='display:flex;gap:12px;align-items:flex-start'>")
        band = band_pngs[o["master"]].as_uri()
        avatar = (VIEWS / "avatars" / f"{o['master']}.png").as_uri()
        html.append(f"<figure><div style='width:340px;height:520px;overflow:hidden'><img src='{band}' "
                    f"style='margin-left:-1060px'></div><figcaption>cover band, 1:1</figcaption></figure>"
                    f"<figure><img src='{avatar}' width=230 height=230 style='border-radius:20px;box-shadow:0 0 0 1px #ccc'>"
                    f"<br><img src='{avatar}' width=40 height=40 style='border-radius:6px;box-shadow:0 0 0 1px #ccc'> "
                    f"<img src='{avatar}' width=20 height=20 style='border-radius:4px;box-shadow:0 0 0 1px #ccc'>"
                    "<figcaption>460 px avatar at 230, 40, 20</figcaption></figure></div></div>")
    html.append("</div>" + ZOOM_JS)
    chrome_shot(chrome, "".join(html), png, 48 + len(options) * 848, 2180, tmp)


def frameless(concept: dict, crop: list[int]) -> dict:
    """The framed mark without its frame, cut straight to crop [x, y, w, h], for the band to frame instead."""
    x, y, w, h = crop
    shapes = [s for s in concept["shapes"] if s["type"] != "frame" and s.get("role") != "clip"]
    return {**concept, "id": concept["id"] + "-frameless",
            "shapes": shapes + [{"type": "rect", "x": x, "y": y, "w": w, "h": h, "rx": 0, "role": "clip"}]}


def refine_sheet(chrome: str, ref: dict, before_dir: Path, variants: dict, c: dict, bands: dict, png: Path,
                 tmp: Path) -> None:
    """One column each for the mark before and the refined marks: 512, 64, 32 and 16 px on light and
    dark; the hinted 32 and 16 px at 4x; the 460 px avatar; the cover band framed, and without the frame."""
    cols = [("before", "Before: option 2 as chosen", before_dir / ref["before"]["id"],
             {s: before_dir / i for s, i in ref["before"]["hinted"].items()},
             REPO / "logo/legs/views/avatars" / f"{ref['before']['id']}.png")]
    for cid in ref["after"]:
        cols.append((cid, f"After: {cid}", OUT / cid, {s: OUT / i for s, i in ref["hinted"].items()},
                     VIEWS / "avatars" / f"{cid}.png"))
    html = [SHEET_CSS, "<div class=row style='align-items:flex-start'>"]
    for key, title, d, hinted, avatar in cols:
        html.append(f"<div style='width:960px'><h2 style='margin:0 0 12px'>{title}</h2>")
        for vid in ("light", "dark"):
            bg, fg = c[variants[vid]["bg"]], c["pitch"] if vid == "light" else c["flag"]
            src = (d / f"{vid}.svg").as_uri()
            html.append(f"<div class=panel style='background:{bg};color:{fg};margin-bottom:12px'>")
            for s in (512, 64, 32, 16):
                html.append(f"<figure><img src='{src}' width={s} height={s}><figcaption>{s} px</figcaption></figure>")
            html.append("</div>")
        html.append("<div style='display:flex;gap:12px;margin-bottom:12px'>")
        for vid in ("light", "dark"):
            bg, fg = c[variants[vid]["bg"]], c["pitch"] if vid == "light" else c["flag"]
            html.append(f"<div class=panel style='background:{bg};color:{fg}'>")
            html.append(zoom16((d / f"{vid}.svg").as_uri(), bg, 32, "32 px master, 4&times;"))
            for s in ("32", "16"):
                html.append(zoom16((hinted[s] / f"{vid}.svg").as_uri(), bg, int(s), f"{s} px hinted, 4&times;"))
            html.append("</div>")
        html.append("</div><div style='display:flex;gap:12px;align-items:flex-start'>")
        html.append(f"<figure><img src='{avatar.as_uri()}' width=230 height=230 style='border-radius:20px;"
                    "box-shadow:0 0 0 1px #ccc'><figcaption>460 px avatar at 230</figcaption></figure>")
        for label, band in bands[key]:
            html.append(f"<figure><div style='width:340px;height:540px;overflow:hidden'><img src='{band.as_uri()}' "
                        f"style='margin-left:-1060px'></div><figcaption>band, {label}</figcaption></figure>")
        html.append("</div></div>")
    html.append("</div>" + ZOOM_JS)
    chrome_shot(chrome, "".join(html), png, 48 + len(cols) * 988, 1980, tmp)


def before_after_sheet(chrome: str, ba: dict, concepts: dict, variants: dict, c: dict, png: Path, tmp: Path) -> None:
    """Before and after at 512, 64, 32 and 16 px on light and dark; the hinted small sizes beside the
    master at the same size; and the joins enlarged 4 times (a 256 px render shown at 1024)."""
    before = REPO / ba["before"]
    after = OUT / ba["after"]
    html = [SHEET_CSS]
    for label, d in (("Before: round 3, A3c", before), ("After: polished", after)):
        html.append(f"<h2>{label}</h2><div class=row>")
        for vid in ("light", "dark"):
            bg, fg = c[variants[vid]["bg"]], c["pitch"] if vid == "light" else c["flag"]
            src = (d / f"{vid}.svg").as_uri()
            html.append(f"<div class=panel style='background:{bg};color:{fg}'>")
            for s in (512, 64, 32, 16):
                html.append(f"<figure><img src='{src}' width={s} height={s}><figcaption>{s} px</figcaption></figure>")
            html.append(zoom16(src, bg) + "</div>")
        html.append("</div>")
    html.append("<h2>Small sizes: before, polished master, and the hinted versions, each 4&times;</h2><div class=row>")
    for vid in ("light", "dark"):
        bg, fg = c[variants[vid]["bg"]], c["pitch"] if vid == "light" else c["flag"]
        html.append(f"<div class=panel style='background:{bg};color:{fg}'>")
        for s in (32, 16):
            hint = OUT / ba["hinted"][str(s)] / f"{vid}.svg"
            for name, src in (("before", before / f"{vid}.svg"), ("polished", after / f"{vid}.svg"), ("hinted", hint)):
                html.append(zoom16(src.as_uri(), bg, s, f"{s} px {name}"))
        html.append("</div>")
    html.append("</div><h2>Joins, 4&times; (before above, after below)</h2>")
    for label, d in (("before", before), ("after", after)):
        html.append("<div class=row>")
        for crop in ba["crops"]:
            w, h, x, y = (round(crop[k] * 1024) for k in ("w", "h", "x", "y"))
            html.append(f"<figure><div style='width:{w}px;height:{h}px;overflow:hidden;background:{c['flag']};"
                        f"box-shadow:0 0 0 1px #ccc'><img src='{(d / 'light.svg').as_uri()}' width=1024 height=1024 "
                        f"style='margin:-{y}px 0 0 -{x}px'></div><figcaption>{label}: {crop['name']}</figcaption></figure>")
        html.append("</div>")
    html.append(ZOOM_JS)
    width = max(2 * (512 + 64 + 32 + 16 + 64 + 4 * 18 + 36) + 76, 48 + sum(round(k["w"] * 1024) + 28 for k in ba["crops"]))
    height = 2 * 640 + 260 + 2 * (max(round(k["h"] * 1024) for k in ba["crops"]) + 60) + 80
    chrome_shot(chrome, "".join(html), png, width, height, tmp)


def main() -> None:
    from PIL import Image

    global OUT, VIEWS
    src_json = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else CONCEPTS
    here = src_json.parent  # each round writes beside its own concepts.json
    OUT, VIEWS = here / "concepts", here / "views"
    data = json.loads(src_json.read_text(encoding="utf-8"))
    tokens = load_tokens()
    c = colours(tokens)
    variants, limits = data["variants"], data["limits"]

    # Checks first: nothing is written if a pair or a colour fails.
    rows = {k["id"]: check_concept(k, variants, c, limits) for k in data["concepts"]}

    for k in data["concepts"]:
        d = OUT / k["id"]
        d.mkdir(parents=True, exist_ok=True)
        for vid, v in variants.items():
            (d / f"{vid}.svg").write_text(mark_svg(k, v, c, vid), encoding="utf-8")
    print(f"{here.relative_to(REPO)}/concepts/: {len(data['concepts'])} concepts x {len(variants)} variants")

    chrome = find_chrome()
    VIEWS.mkdir(exist_ok=True)
    (VIEWS / "avatars").mkdir(exist_ok=True)
    regions: dict[str, int] = {}
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)

        # Regions, measured from the one-colour mark at 512 px on white.
        for k in data["concepts"]:
            src = (OUT / k["id"] / "mono-black.svg").as_uri()
            png = tmp / f"{k['id']}-regions.png"
            chrome_shot(chrome, f"<body style='margin:0;background:#fff'><img src='{src}' width=512 height=512 "
                        "style='display:block'>", png, 512, 512, tmp)
            regions[k["id"]] = count_regions(Image.open(png))
            if regions[k["id"]] > limits["regions"]:
                sys.exit(f"{k['id']}: {regions[k['id']]} regions, the limit is {limits['regions']}")

        # 1. Contact sheet: 512, 64, 32 and 16 px, on light and on dark.
        html = [SHEET_CSS]
        for k in data["concepts"]:
            html.append(f"<h2>{k['id']}: {k['name']} &middot; {regions[k['id']]} regions</h2><div class=row>")
            for vid in ("light", "dark"):
                bg = c[variants[vid]["bg"]]
                src = (OUT / k["id"] / f"{vid}.svg").as_uri()
                cap = "on Flag" if vid == "light" else "on Wet Tarmac"
                fg = c["pitch"] if vid == "light" else c["flag"]
                html.append(f"<div class=panel style='background:{bg};color:{fg}'>")
                for s in (512, 64, 32, 16):
                    html.append(f"<figure><img src='{src}' width={s} height={s}><figcaption>{s} px {cap if s == 512 else ''}"
                                "</figcaption></figure>")
                html.append(zoom16(src, bg) + "</div>")
            html.append("</div>")
        html.append(ZOOM_JS)
        n = len(data["concepts"])
        chrome_shot(chrome, "".join(html), VIEWS / "contact-sheet.png", 2*(512+64+32+16+64+4*18+36)+28+48, n*660+40, tmp)

        # 2. Monochrome: black on Flag and Flag on Wet Tarmac.
        html = [SHEET_CSS, "<div class=row>"]
        for k in data["concepts"]:
            for vid in ("mono-black", "mono-white"):
                bg = c[variants[vid]["bg"]]
                fg = c["pitch"] if vid == "mono-black" else c["flag"]
                src = (OUT / k["id"] / f"{vid}.svg").as_uri()
                html.append(f"<div class=panel style='background:{bg};color:{fg};flex-direction:column;align-items:center'>"
                            f"<img src='{src}' width=200 height=200><img src='{src}' width=32 height=32>"
                            f"<figcaption>{k['id']}<br>{vid}</figcaption></div>")
        html.append("</div>")
        chrome_shot(chrome, "".join(html), VIEWS / "monochrome.png", 24 + n * 2 * (236 + 28), 380, tmp)

        # 3. In the cover's yellow band, at the logo-space size.
        cover = (REPO / data["cover"]["source"]).read_text(encoding="utf-8")
        ls = data["cover"]["logo_space"]
        html = [SHEET_CSS, "<div class=row style='align-items:flex-start'>"]
        full = [k for k in data["concepts"] if not k.get("small_only")]  # hinted marks are for 16 and 32 px only
        band_pngs: dict[str, Path] = {}
        marks = [(k["id"], mark_svg(k, variants["band"], c, "band"), k.get("box", BOX)) for k in full]
        if "before_after" in data:  # the earlier mark first, as it was committed
            before_svg = (REPO / data["before_after"]["before"] / "band.svg").read_text(encoding="utf-8")
            box = float(re.search(r'viewBox="0 0 ([\d.]+)', before_svg).group(1))
            marks.insert(0, ("before: " + data["before_after"]["before"].split("/")[-1], before_svg, box))

        def place(label: str, svg_text: str, x: float, y: float, scale: float) -> Path:
            inner = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", svg_text.strip()).replace("<title>", "<desc>").replace("</title>", "</desc>")
            placed = cover.replace("</svg>", f'<g id="logo" transform="translate({x:g} {y:g}) '
                                   f'scale({scale:g})">{inner}</g></svg>')
            slug = re.sub(r"[^a-z0-9-]", "", label.replace(" ", "-"))
            svg = tmp / f"{slug}-cover.svg"
            svg.write_text(placed, encoding="utf-8")
            png = tmp / f"{slug}-cover.png"
            screenshot(chrome, svg, png, 1400, 2100)
            return png

        for label, svg_text, box in marks:
            png = band_pngs[label] = place(label, svg_text, ls["x"], ls["y"], ls["size"] / box)
            html.append(f"<figure><div style='display:flex;gap:12px;align-items:flex-start'>"
                        f"<div style='width:340px;height:560px;overflow:hidden'><img src='{png.as_uri()}' "
                        f"style='margin-left:-1060px'></div><img src='{png.as_uri()}' width=187 height=280 "
                        f"style='box-shadow:0 0 0 1px #ccc'></div><figcaption>{label}: band at 1:1, and the "
                        "whole cover at thumbnail size</figcaption></figure>")
        html.append("</div>")
        chrome_shot(chrome, "".join(html), VIEWS / "cover-band.png", 24 + len(marks) * (540 + 28), 640, tmp)

        if "before_after" in data:
            before_after_sheet(chrome, data["before_after"], {k["id"]: k for k in data["concepts"]}, variants, c,
                               VIEWS / "before-after.png", tmp)

        # 4. GitHub avatar crops, 460 by 460: the mark on Flag with clear space.
        html = [SHEET_CSS, "<div class=row>"]
        for k in full:
            src = (OUT / k["id"] / "light.svg").as_uri()
            png = VIEWS / "avatars" / f"{k['id']}.png"
            chrome_shot(chrome, f"<body style='margin:0;background:{c['flag']}'><img src='{src}' width=380 height=380 "
                        "style='display:block;margin:40px'>", png, 460, 460, tmp)
            html.append(f"<figure><img src='{png.as_uri()}' width=230 height=230 style='border-radius:20px;"
                        f"box-shadow:0 0 0 1px #ccc'> <img src='{png.as_uri()}' width=40 height=40 style='border-radius:6px;"
                        f"box-shadow:0 0 0 1px #ccc'> <img src='{png.as_uri()}' width=20 height=20 style='border-radius:4px;"
                        f"box-shadow:0 0 0 1px #ccc'><figcaption>{k['id']}: 460 px avatar shown at 230, 40, 20</figcaption></figure>")
        html.append("</div>")
        chrome_shot(chrome, "".join(html), VIEWS / "avatars.png", 24 + n * (330 + 28), 310, tmp)

        # 5. Refinement: option 2 before, then each refined mark, in the band framed and without its frame.
        if "refine" in data:
            ref = data["refine"]
            before_dir = REPO / Path(ref["before"]["json"]).parent / "concepts"
            before_svg = (before_dir / ref["before"]["id"] / "band.svg").read_text(encoding="utf-8")
            bands = {"before": [("framed", place("before", before_svg, ls["x"], ls["y"], ls["size"] / 64))]}
            fl = ref["frameless"]
            for cid in ref["after"]:
                k = next(k for k in full if k["id"] == cid)
                bare = mark_svg(frameless(k, fl["crop"]), variants["band"], c, "band")
                bands[cid] = [("framed", band_pngs[cid]),
                              ("frameless", place(cid + "-frameless", bare, fl["x"], fl["y"], fl["scale"]))]
            refine_sheet(chrome, ref, before_dir, variants, c, bands, VIEWS / "refine.png", tmp)

        # 6. Options side by side, where the data asks for them.
        if "options" in data:
            options_sheet(chrome, data["options"], variants, c, band_pngs, VIEWS / "options.png", tmp)

    lines = [
        f"# Logo concepts, round {data.get('round', 1)}: contrast and counts",
        "",
        "Written by `logo/scripts/logo_build.py`. The mark is a graphic that carries meaning, so each mark",
        "on its background, and each detail on the mark, needs 3:1 (WCAG 2.2, criterion 1.4.11).",
        "Regions are measured from the one-colour mark rendered at 512 px (shapes plus holes); the",
        f"limit is {limits['regions']} and the colour limit {limits['colours']}, from `{limits['source']}`.",
        "",
        "| Concept | Regions | Colours | Variant | Element | Colour | On | Ratio | Needs |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for k in data["concepts"]:
        ncol = len({p["fg"] for p in pairs(k, variants["light"])})
        for vid, el, fg, bg, r in rows[k["id"]]:
            lines.append(f"| {k['id']} | {regions[k['id']]} | {ncol} | {vid} | {el} | {fg} `{c[fg]}` | {bg} `{c[bg]}` "
                         f"| {r:.2f} | {AA_GRAPHIC:g} |")
    (here / "contrast.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    rel = here.relative_to(REPO)
    print(f"{rel}/views/: contact-sheet.png, monochrome.png, cover-band.png, avatars.png, avatars/*.png; {rel}/contrast.md")
    for k in data["concepts"]:
        print(f"  {k['id']}: {regions[k['id']]} regions")


if __name__ == "__main__":
    main()
