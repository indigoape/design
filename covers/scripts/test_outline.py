"""Tests for outline.py. They need the fonts from fetch_fonts.py:

    uv run covers/scripts/fetch_fonts.py "$FONTS"
    INDIGOAPE_FONTS="$FONTS" uv run --with pytest --with uharfbuzz==0.57.0 \
        --with fonttools==4.55.3 pytest covers/scripts
"""

import json
import os
from pathlib import Path

import pytest

from outline import FALLBACK, Fonts, MissingGlyph, load_manifest, outline, shape

REPO = Path(__file__).resolve().parents[2]
FONTDIR = os.environ.get("INDIGOAPE_FONTS")
pytestmark = pytest.mark.skipif(not FONTDIR, reason="set INDIGOAPE_FONTS to the fetch_fonts.py folder")


@pytest.fixture(scope="module")
def families() -> dict[str, str]:
    fam = json.loads((REPO / "tokens" / "tokens.json").read_text(encoding="utf-8"))["font"]["family"]
    return {r: fam[r]["$value"][0] for r in ("heading", "text", "mono", FALLBACK)}


@pytest.fixture(scope="module")
def fonts(families) -> Fonts:
    return Fonts(Path(FONTDIR), families, load_manifest(REPO))


def test_symbols_fall_back_with_no_notdef(fonts):
    shaped = shape("ℤ₁₂ ♯ ♭", "text", 400, 50, fonts)
    glyphs = [i.codepoint for _, infos, _ in shaped for i in infos]
    assert glyphs and 0 not in glyphs
    roles = [r for r, _, _ in shaped]
    assert roles[0] == FALLBACK  # ℤ is not in Source Serif 4
    assert "text" in roles  # the subscripts and spaces stay in the text face


def test_main_face_used_when_it_has_the_glyphs(fonts):
    shaped = shape("Same place, new key", "heading", 900, 158, fonts)
    assert [r for r, _, _ in shaped] == ["heading"]


def test_fails_when_neither_face_has_the_glyph(fonts):
    with pytest.raises(MissingGlyph):
        shape("", "text", 400, 50, fonts)


def test_outline_removes_text_and_logo_space(families):
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100">'
        '<g data-role="logo-space"><rect width="10" height="10"/></g>'
        '<text class="text" font-size="50" x="0" y="50" fill="#000000">ℤ₁₂ ♯ ♭</text></svg>'
    )
    out = outline(svg, Path(FONTDIR), families, load_manifest(REPO))
    assert "<text" not in out
    assert "logo-space" not in out
    assert "<path" in out


def test_font_cache_reuses_fonts(fonts):
    a = fonts.get("text", 400, 50)
    b = fonts.get("text", 400, 50)
    c = fonts.get("text", 400, 51)
    assert a is b
    assert a is not c
