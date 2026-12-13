# /// script
# requires-python = ">=3.12"
# dependencies = ["fonttools==4.55.3"]
# ///
"""Measure the candidate fonts for decision 0002: glyph coverage and metrics.

    uv run covers/scripts/measure_fonts.py FONTDIR

FONTDIR is the folder fetch_fonts.py wrote. Prints a Markdown table.
"""

import json
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

HERE = Path(__file__).parent

# Characters the book and its cover need. The subtitle uses ℤ with subscript 12; the book is
# about keys, so sharps, flats and naturals; and UK English punctuation.
NEEDED = {
    "ℤ (U+2124)": "ℤ",
    "₁₂ subscripts": "₁₂",
    "♯ ♭ ♮": "♯♭♮",
    "’ “ ” – —": "’“”–—",
    "× − (minus)": "×−",
}


def main() -> None:
    root = Path(sys.argv[1])
    data = json.loads((HERE / "fonts.json").read_text(encoding="utf-8"))
    head = ["Option", "Family", "Role", "Glyphs", "x-height / em", "Weights"] + list(NEEDED)
    print("| " + " | ".join(head) + " |")
    print("|" + " --- |" * len(head))
    seen = set()
    for f in data["files"]:
        if not f["path"].endswith(".ttf") or f["family"] in seen or "Italic" in f["path"]:
            continue
        seen.add(f["family"])
        font = TTFont(root / Path(f["path"]).relative_to("ofl"))
        cmap = font.getBestCmap()
        upm = font["head"].unitsPerEm
        xh = getattr(font["OS/2"], "sxHeight", 0) / upm
        if "fvar" in font:
            ax = {a.axisTag: a for a in font["fvar"].axes}
            w = ax.get("wght")
            weights = f"{int(w.minValue)} to {int(w.maxValue)} (variable)" if w else "static"
        else:
            fam = sorted(p.name for p in (root / Path(f["path"]).relative_to("ofl")).parent.glob("*.ttf"))
            weights = f"static ({len(fam)} files fetched)"
        cells = []
        for chars in NEEDED.values():
            have = sum(ord(c) in cmap for c in chars)
            cells.append("yes" if have == len(chars) else ("no" if have == 0 else f"{have} of {len(chars)}"))
        row = [f["option"], f["family"], f["role"], str(len(font.getGlyphOrder())), f"{xh:.3f}", weights]
        print("| " + " | ".join(row + cells) + " |")


if __name__ == "__main__":
    main()
