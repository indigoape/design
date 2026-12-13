# /// script
# requires-python = ">=3.12"
# dependencies = ["jinja2==3.1.5"]
# ///
"""Draw one type specimen per typography option in decision 0002, as PNG, with headless Chrome.

    uv run covers/scripts/specimen.py FONTDIR OUTDIR

Each specimen sets the same text in the option's heading, text and monospace faces, in the
accepted palette: a cover-size title, a heading, a reading paragraph at 18 px, and code.
"""

import base64
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build import REPO, colours, find_chrome, load_tokens, screenshot  # noqa: E402

OPTIONS = {
    "A": ("IBM Plex", "IBM Plex Sans", "IBM Plex Serif", "IBM Plex Mono"),
    "B": ("Standard Ebooks shape", "League Spartan", "Literata", "JetBrains Mono"),
    "C": ("Source", "Source Sans 3", "Source Serif 4", "Source Code Pro"),
}
PARA = (
    "Move a tune up a fifth and every note moves with it, yet the shapes under the fingers stay "
    "the same. This chapter counts the steps between keys, works out what each move costs, and "
    "shows why five neighbouring keys on the circle give the pentatonic scale. "
    "Sharps ♯ and flats ♭ appear in the text; the arithmetic is in ℤ₁₂."
)
CODE = "fifths = [(7 * k) % 12 for k in range(12)]  # 0 7 2 9 4 11 6 1 8 3 10 5"


def faces(fontdir: Path, families: set[str]) -> str:
    manifest = json.loads((REPO / "covers/scripts/fonts.json").read_text(encoding="utf-8"))
    out = []
    for f in manifest["files"]:
        if f["family"] in families and f["path"].endswith(".ttf"):
            name = Path(f["path"]).name
            style = "italic" if "Italic" in name else "normal"
            if "[" in name:
                weight = "100 900"
            else:
                weight = {"Regular": "400", "Italic": "400", "SemiBold": "600"}.get(
                    name.rsplit("-", 1)[-1].removesuffix(".ttf"), "400"
                )
            data = base64.b64encode((fontdir / Path(f["path"]).relative_to("ofl")).read_bytes()).decode()
            out.append(
                f"@font-face{{font-family:'{f['family']}';font-style:{style};font-weight:{weight};"
                f"src:url(data:font/ttf;base64,{data})}}"
            )
    return "\n".join(out)


def main() -> None:
    fontdir, outdir = Path(sys.argv[1]), Path(sys.argv[2])
    outdir.mkdir(parents=True, exist_ok=True)
    c = colours(load_tokens())
    chrome = find_chrome()
    with tempfile.TemporaryDirectory() as tmp:
        for key, (label, head, text, mono) in OPTIONS.items():
            css = faces(fontdir, {head, text, mono, "Noto Sans Math"})
            fb = "'Noto Sans Math'"
            html = f"""<!doctype html><meta charset=utf-8><style>{css}
body{{margin:0;width:1200px;height:900px;background:{c['flag']};color:{c['pitch']};font-family:'{text}',{fb},serif}}
.band{{background:{c['liver-patina']};color:{c['flag']};padding:48px 64px 40px}}
.t{{font:900 112px/1 '{head}',{fb},sans-serif;letter-spacing:-1px;margin:0}}
.s{{font-size:30px;margin:18px 0 0}}
.a{{font:700 26px '{head}',sans-serif;letter-spacing:4px;color:{c['double-yellow']};margin:20px 0 0}}
.body{{padding:36px 64px}}
h2{{font:700 34px '{head}',{fb},sans-serif;color:{c['liver-patina']};margin:0 0 14px}}
p{{font-size:18px;line-height:1.55;max-width:66ch;margin:0 0 20px}}
code{{display:block;font:16px '{mono}',monospace;background:#fff;border-left:6px solid {c['liver-patina']};padding:12px 16px}}
.meta{{font:15px '{mono}',monospace;color:{c['grit']};margin-top:22px}}
</style>
<div class=band><p class=t>Same place, new key</p>
<p class=s>Pentatonic shapes, the circle of fifths, and the arithmetic of ℤ₁₂</p>
<p class=a>INDIGO APE</p></div>
<div class=body><h2>Five shapes, twelve keys</h2><p>{PARA}</p><p><em>Italic: the same place, a new key.</em>
<strong> Bold: what each move costs.</strong></p><code>{CODE}</code>
<p class=meta>Option {key} ({label}): {head} / {text} / {mono}. Reading text 18 px.</p></div>"""
            src = Path(tmp) / f"{key}.html"
            src.write_text(html, encoding="utf-8")
            png = outdir / f"option-{key.lower()}.png"
            screenshot(chrome, src, png, 1200, 900)
            print(png)


if __name__ == "__main__":
    main()
