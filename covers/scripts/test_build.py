"""Tests for the colour check in build.py. No fonts needed.

    uv run --with pytest --with jinja2==3.1.5 pytest covers/scripts/test_build.py
"""

import pytest

from build import check_colours_used

C = {"flag": "#f9f6f2", "pitch": "#120f0d", "kerb": "#d6d0c7", "dock-red": "#af2e13"}
DRAFT = {
    "id": "t",
    "text_pairs": [{"text": "title", "fg": "pitch", "bg": "flag"}],
    "decorative": [{"use": "ring", "colour": "kerb", "why": "guide only"}],
}


def svg(*fills: str) -> str:
    shapes = "".join(f'<rect fill="{f}"/>' for f in fills)
    return f'<svg xmlns="http://www.w3.org/2000/svg">{shapes}<circle fill="none" stroke="#d6d0c7"/></svg>'


def test_declared_and_decorative_colours_pass():
    check_colours_used(DRAFT, svg("#f9f6f2", "#120F0D"), C)


def test_undeclared_token_colour_fails():
    with pytest.raises(SystemExit, match="dock-red"):
        check_colours_used(DRAFT, svg("#af2e13"), C)


def test_colour_outside_the_tokens_fails():
    with pytest.raises(SystemExit, match="not a token"):
        check_colours_used(DRAFT, svg("#ff00ff"), C)


def test_decorative_use_needs_a_reason():
    draft = {**DRAFT, "decorative": [{"use": "ring", "colour": "kerb", "why": ""}]}
    with pytest.raises(SystemExit, match="needs a 'why'"):
        check_colours_used(draft, svg(), C)
