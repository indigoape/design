# /// script
# requires-python = ">=3.12"
# dependencies = ["jinja2==3.1.5", "uharfbuzz==0.57.0", "fonttools==4.55.3", "pillow==13.0.0"]
# ///
"""Build the cover drafts for one book from the tokens and the cover template.

    uv run covers/scripts/build.py covers/same-place-new-key FONTDIR

For each draft in <book>/cover.json this:

1. fills covers/template/<layout>.svg.j2 with tokens/tokens.json and the book's text, and
   writes <book>/drafts/<id>.svg (text stays editable; fonts are named, not embedded);
2. checks every text pair the draft declares against WCAG 2.2 AA (4.5:1) and stops if one fails;
3. renders <book>/drafts/<id>.png at the cover size with headless Chrome, using the fonts in
   FONTDIR (from fetch_fonts.py), embedded only in a throwaway copy.

It also writes <book>/drafts/contact-sheet.png (all drafts at store-thumbnail size) and
<book>/drafts/contrast.md (the pairs and their ratios).

If cover.json names a chosen draft under "cover", it then writes, in <book>/:

- cover.svg: the source, with editable text and the logo-space placeholder;
- cover-outlined.svg: text turned into outlines (outline.py), no placeholder, no fonts needed;
- cover.jpg: cover-outlined.svg rendered by Chrome with no fonts loaded, as RGB JPEG,
  quality 92, with an sRGB profile.
"""

import base64
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

REPO = Path(__file__).resolve().parents[2]
TEMPLATES = REPO / "covers" / "template"
CHROME_CANDIDATES = [
    os.environ.get("CHROME", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome",
    "chromium",
]
AA_TEXT = 4.5
AA_GRAPHIC = 3.0  # WCAG 2.2 criterion 1.4.11, for graphics that carry meaning


def load_tokens() -> dict:
    return json.loads((REPO / "tokens" / "tokens.json").read_text(encoding="utf-8"))


def colours(tokens: dict) -> dict[str, str]:
    return {k: v["$value"]["hex"] for k, v in tokens["color"].items() if not k.startswith("$")}


def css_family(values: list[str]) -> str:
    generic = {"serif", "sans-serif", "monospace", "system-ui", "ui-monospace"}
    return ", ".join(v if v in generic else f"'{v}'" for v in values)


def fonts(tokens: dict) -> dict[str, str]:
    fam = tokens["font"]["family"]
    fallback = fam["math-fallback"]["$value"]
    out = {}
    for role in ("heading", "text", "mono"):
        vals = fam[role]["$value"]
        out[role] = css_family([vals[0], *fallback, *vals[1:]])
    out.update({k: v["$value"] for k, v in tokens["font"]["weight"].items() if not k.startswith("$")})
    return out


def luminance(hex_: str) -> float:
    def ch(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (int(hex_[i : i + 2], 16) / 255 for i in (1, 3, 5))
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def check_colours_used(d: dict, svg: str, c: dict[str, str]) -> None:
    """Stop if the drawn SVG uses a fill or stroke that no declared pair or decorative use names."""
    import xml.etree.ElementTree as ET

    allowed = {p[k] for p in d["text_pairs"] + d.get("graphic_pairs", []) for k in ("fg", "bg")}
    for x in d.get("decorative", []):
        if not x.get("why"):
            sys.exit(f"{d['id']}: decorative use {x['use']!r} needs a 'why'")
        allowed.add(x["colour"])
    names = {v.lower(): k for k, v in c.items()}
    bad = set()
    for el in ET.fromstring(svg).iter():
        for attr in ("fill", "stroke"):
            v = el.get(attr)
            if v is None or v == "none":
                continue
            name = names.get(v.lower())
            if name is None or name not in allowed:
                bad.add(f"{attr}={v} ({name or 'not a token'})")
    if bad:
        sys.exit(f"{d['id']}: colours drawn but not declared in cover.json: " + ", ".join(sorted(bad)))


def logo_path(d: dict) -> str:
    """The path data of the logo master a draft names under "logo" (one plain path), or "" if none."""
    if "logo" not in d:
        return ""
    svg = (REPO / d["logo"]["src"]).read_text(encoding="utf-8")
    paths = re.findall(r'<path[^>]* d="([^"]+)"', svg)
    if len(paths) != 1:
        sys.exit(f"{d['id']}: {d['logo']['src']} should hold one path, not {len(paths)}")
    return paths[0]


def font_faces(fontdir: Path) -> str:
    """@font-face rules with the font files inlined, for rendering only."""
    manifest = json.loads((REPO / "covers" / "scripts" / "fonts.json").read_text(encoding="utf-8"))
    tokens = load_tokens()["font"]["family"]
    wanted = {tokens[r]["$value"][0] for r in ("heading", "text", "mono", "math-fallback")}
    rules = []
    for f in manifest["files"]:
        if f["family"] not in wanted or not f["path"].endswith(".ttf"):
            continue
        data = base64.b64encode((fontdir / Path(f["path"]).relative_to("ofl")).read_bytes()).decode()
        style = "italic" if "Italic" in f["path"] else "normal"
        weight = "200 900" if "[" in f["path"] else "400"
        rules.append(
            f"@font-face{{font-family:'{f['family']}';font-style:{style};font-weight:{weight};"
            f"src:url(data:font/ttf;base64,{data}) format('truetype');}}"
        )
    return "\n".join(rules)


def find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if c and (Path(c).exists() or shutil.which(c)):
            return c
    sys.exit("Chrome not found: set CHROME to a Chrome or Chromium binary")


def screenshot(chrome: str, src: Path, png: Path, w: int, h: int) -> None:
    subprocess.run(
        [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            "--default-background-color=00000000",
            "--virtual-time-budget=3000",
            f"--window-size={w},{h}",
            f"--screenshot={png}",
            src.as_uri(),
        ],
        check=True,
        capture_output=True,
    )


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    book_dir = (REPO / sys.argv[1]).resolve() if not Path(sys.argv[1]).is_absolute() else Path(sys.argv[1])
    fontdir = Path(sys.argv[2])
    cfg = json.loads((book_dir / "cover.json").read_text(encoding="utf-8"))
    tokens = load_tokens()
    c = colours(tokens)
    f = fonts(tokens)
    w, h = cfg["size"]["width"], cfg["size"]["height"]
    out = book_dir / "drafts"
    out.mkdir(exist_ok=True)

    env = Environment(
        loader=FileSystemLoader(TEMPLATES),
        autoescape=select_autoescape(default=True, default_for_string=True),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.globals.update(cos=math.cos, sin=math.sin)

    # Contrast first: nothing is rendered if a pair fails.
    rows, failures = [], []
    for d in cfg["drafts"]:
        checks = [(p, AA_TEXT) for p in d["text_pairs"]] + [(p, AA_GRAPHIC) for p in d.get("graphic_pairs", [])]
        for p, need in checks:
            r = contrast(c[p["fg"]], c[p["bg"]])
            rows.append((d["id"], p["text"], p["fg"], p["bg"], r, need))
            if r < need:
                failures.append(f"{d['id']}: {p['text']} {p['fg']} on {p['bg']} is {r:.2f}, needs {need}")
    if failures:
        sys.exit("Contrast too low:\n" + "\n".join(failures))

    faces = font_faces(fontdir)
    chrome = find_chrome()
    with tempfile.TemporaryDirectory() as tmp:
        tmpdir = Path(tmp)
        for d in cfg["drafts"]:
            # Templates get colours only through the declared pairs and decorative uses, never
            # the palette itself, so every colour drawn has been checked or justified.
            pairs = d["text_pairs"] + d.get("graphic_pairs", [])
            pair = {p["text"]: {"fg": c[p["fg"]], "bg": c[p["bg"]]} for p in pairs}
            deco = {x["use"]: c[x["colour"]] for x in d.get("decorative", [])}
            ctx = {"f": f, "book": cfg["book"], "d": d, "pair": pair, "deco": deco, "W": w, "H": h,
                   "logo_d": logo_path(d)}
            svg = env.get_template(d["template"]).render(**ctx, font_faces="")
            check_colours_used(d, svg, c)
            (out / f"{d['id']}.svg").write_text(svg, encoding="utf-8")
            render = tmpdir / f"{d['id']}.svg"
            render.write_text(env.get_template(d["template"]).render(**ctx, font_faces=faces), encoding="utf-8")
            screenshot(chrome, render, out / f"{d['id']}.png", w, h)
            print(f"drafts/{d['id']}.png")

        # Logo options: the chosen draft with each logo placement in "logo_inset", whole and the band at 1:1.
        if "logo_inset" in cfg:
            chosen = next(d for d in cfg["drafts"] if d["id"] == cfg["cover"]["draft"])
            figs = []
            for opt in cfg["logo_inset"]["options"]:
                d = {**chosen, "logo": opt}
                pairs = d["text_pairs"] + d.get("graphic_pairs", [])
                pair = {p["text"]: {"fg": c[p["fg"]], "bg": c[p["bg"]]} for p in pairs}
                deco = {x["use"]: c[x["colour"]] for x in d.get("decorative", [])}
                ctx = {"f": f, "book": cfg["book"], "d": d, "pair": pair, "deco": deco, "W": w, "H": h,
                       "logo_d": logo_path(d)}
                check_colours_used(d, env.get_template(d["template"]).render(**ctx, font_faces=""), c)
                render = tmpdir / f"logo-{opt['option']}.svg"
                render.write_text(env.get_template(d["template"]).render(**ctx, font_faces=faces), encoding="utf-8")
                png = tmpdir / f"logo-{opt['option']}.png"
                screenshot(chrome, render, png, w, h)
                figs.append(
                    f"<figure><img src='{png.as_uri()}' width=467 height=700><figcaption>{opt['label']}</figcaption></figure>"
                    f"<figure><div style='width:340px;height:700px;overflow:hidden'><img src='{png.as_uri()}' "
                    f"style='margin-left:-{w - 340}px'></div><figcaption>{opt['label']}: band at 1:1</figcaption></figure>"
                )
            page = tmpdir / "logo-inset.html"
            page.write_text(
                "<!doctype html><meta charset=utf-8><style>body{margin:0;padding:24px;background:#fff;display:flex;"
                "gap:24px;font:14px sans-serif}figure{margin:0}img{display:block}div,img[width]{box-shadow:0 0 0 1px #ccc}"
                "</style>" + "".join(figs),
                encoding="utf-8",
            )
            subprocess.run(
                [
                    chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--allow-file-access-from-files",
                    f"--window-size={24 + len(figs) * (467 + 340 + 48)},{24 + 700 + 48}",
                    f"--screenshot={out / 'logo-inset.png'}", page.as_uri(),
                ],
                check=True,
                capture_output=True,
            )
            print("drafts/logo-inset.png")

        # Contact sheet: every draft at 200 px wide, about the size of a store thumbnail.
        imgs = "".join(
            f"<figure><img src='{(out / (d['id'] + '.png')).as_uri()}'><figcaption>{d['id']}</figcaption></figure>"
            for d in cfg["drafts"]
        )
        sheet = tmpdir / "sheet.html"
        sheet.write_text(
            "<!doctype html><meta charset=utf-8><style>body{margin:0;padding:24px;background:#fff;"
            "display:flex;gap:24px;font:14px sans-serif}figure{margin:0}img{width:200px;height:300px;"
            "display:block;box-shadow:0 0 0 1px #ccc}</style>" + imgs,
            encoding="utf-8",
        )
        sw = 24 + len(cfg["drafts"]) * 224
        subprocess.run(
            [
                chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                "--force-device-scale-factor=1", "--allow-file-access-from-files",
                f"--window-size={sw},{24 + 300 + 40}", f"--screenshot={out / 'contact-sheet.png'}", sheet.as_uri(),
            ],
            check=True,
            capture_output=True,
        )

    lines = [
        "# Cover drafts: contrast",
        "",
        "Written by `covers/scripts/build.py`. WCAG 2.2 contrast ratio for every text pair on each",
        "draft. AA needs 4.5:1 for normal text and 3:1 for large text (criterion 1.4.3); the build",
        "holds every cover text to 4.5:1, so all of it would pass even at small sizes. Graphics that",
        "carry meaning (the dots and lines of the circle) need 3:1 (criterion 1.4.11).",
        "",
        "| Draft | Element | Colour | On | Ratio | Needs | AA |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for did, text, fg, bg, r, need in rows:
        lines.append(f"| {did} | {text} | {fg} `{c[fg]}` | {bg} `{c[bg]}` | {r:.2f} | {need:g} | pass |")
    lines += [
        "",
        "## Decorative colours",
        "",
        "Colours drawn that carry no meaning of their own, so need no ratio. The build fails if the",
        "drawn SVG uses any colour not in a pair above or in this list.",
        "",
        "| Draft | Use | Colour | Why |",
        "| --- | --- | --- | --- |",
    ]
    for d in cfg["drafts"]:
        for x in d.get("decorative", []):
            lines.append(f"| {d['id']} | {x['use']} | {x['colour']} `{c[x['colour']]}` | {x['why']} |")
    (out / "contrast.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("drafts/contact-sheet.png, drafts/contrast.md")

    if "cover" in cfg:
        export_cover(cfg, book_dir, fontdir, tokens, chrome, w, h)


def export_cover(cfg: dict, book_dir: Path, fontdir: Path, tokens: dict, chrome: str, w: int, h: int) -> None:
    from io import BytesIO

    from PIL import Image, ImageCms

    from outline import load_manifest, outline

    chosen = cfg["cover"]["draft"]
    source = (book_dir / "drafts" / f"{chosen}.svg").read_text(encoding="utf-8")
    (book_dir / "cover.svg").write_text(source, encoding="utf-8")
    fam = tokens["font"]["family"]
    families = {r: fam[r]["$value"][0] for r in ("heading", "text", "mono", "math-fallback")}
    outlined = outline(source, fontdir, families, load_manifest(REPO))
    if "<text" in outlined or "@font-face" in outlined:
        sys.exit("cover-outlined.svg still has text or fonts")
    (book_dir / "cover-outlined.svg").write_text(outlined, encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / "cover.png"
        screenshot(chrome, book_dir / "cover-outlined.svg", png, w, h)
        img = Image.open(png).convert("RGB")
    if img.size != (w, h):
        sys.exit(f"cover.jpg is {img.size}, not {(w, h)}")
    srgb = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    buf = BytesIO()
    img.save(buf, "JPEG", quality=92, subsampling=0, optimize=True, icc_profile=srgb)
    (book_dir / "cover.jpg").write_bytes(buf.getvalue())
    print(f"cover.svg, cover-outlined.svg, cover.jpg (from draft {chosen})")


if __name__ == "__main__":
    main()
