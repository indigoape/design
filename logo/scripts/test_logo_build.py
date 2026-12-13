"""Tests for the rules in logo/scripts/logo_build.py. No Chrome or fonts needed.

    uv run --with pytest --with jinja2==3.1.5 --with pillow==13.0.0 pytest logo/scripts/test_logo_build.py
"""

import json
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

from logo_build import CONCEPTS, check_concept, count_regions, mark_svg

C = {
    "flag": "#f9f6f2",
    "wet-tarmac": "#201c1b",
    "indigo": "#3a2786",
    "indigo-tint": "#aaa8ee",
    "double-yellow": "#f8bd2c",
    "pitch": "#120f0d",
    "kerb": "#d6d0c7",
}
VARIANTS = {
    "light": {"mark": "indigo", "detail": "double-yellow", "bg": "flag"},
    "dark": {"mark": "indigo-tint", "detail": None, "bg": "wet-tarmac"},
}
LIMITS = {"regions": 3, "colours": 2}


def concept(**kw):
    base = {
        "id": "t",
        "name": "test",
        "shapes": [
            {"type": "circle", "cx": 50, "cy": 50, "r": 30},
            {"type": "circle", "cx": 50, "cy": 50, "r": 8, "role": "hole"},
        ],
    }
    return {**base, **kw}


def test_mark_svg_draws_body_in_mark_colour_and_holes_in_a_mask():
    svg = mark_svg(concept(), VARIANTS["light"], C)
    assert 'fill="#3a2786"' in svg
    assert "<mask" in svg and 'fill="#000"' in svg


def test_detail_is_drawn_in_detail_colour_where_the_variant_has_one():
    c = concept(shapes=[{"type": "rect", "x": 10, "y": 10, "w": 80, "h": 80},
                        {"type": "circle", "cx": 50, "cy": 50, "r": 10, "role": "detail"}])
    assert 'fill="#f8bd2c"' in mark_svg(c, VARIANTS["light"], C)
    dark = mark_svg(c, VARIANTS["dark"], C)
    assert "#f8bd2c" not in dark and 'fill="#000"' in dark  # detail becomes a hole


def test_polygon_and_sector_shapes():
    c = concept(shapes=[{"type": "polygon", "points": [[0, 0], [10, 0], [5, 9]]},
                        {"type": "sector", "cx": 50, "cy": 50, "r": 20, "start": 180, "end": 270}])
    svg = mark_svg(c, VARIANTS["light"], C)
    assert "<polygon" in svg and "<path" in svg


def test_check_concept_passes_a_good_concept():
    check_concept(concept(), VARIANTS, C, LIMITS)


def test_low_contrast_pair_stops_the_build():
    bad = {"light": {"mark": "kerb", "detail": None, "bg": "flag"}}
    with pytest.raises(SystemExit, match="kerb on flag"):
        check_concept(concept(), bad, C, LIMITS)


def test_detail_on_mark_is_checked_too():
    c = concept(shapes=[{"type": "circle", "cx": 50, "cy": 50, "r": 30},
                        {"type": "circle", "cx": 50, "cy": 50, "r": 8, "role": "detail"}])
    bad = {"light": {"mark": "indigo-tint", "detail": "double-yellow", "bg": "wet-tarmac"}}
    with pytest.raises(SystemExit, match="double-yellow on indigo-tint"):
        check_concept(c, bad, C, LIMITS)


def test_colour_not_in_tokens_stops_the_build():
    with pytest.raises(SystemExit, match="not a token"):
        check_concept(concept(), {"light": {"mark": "#ff00ff", "detail": None, "bg": "flag"}}, C, LIMITS)


def test_too_many_colours_stops_the_build():
    limits = {**LIMITS, "colours": 1}
    c = concept(shapes=[{"type": "circle", "cx": 50, "cy": 50, "r": 30},
                        {"type": "circle", "cx": 50, "cy": 50, "r": 8, "role": "detail"}])
    with pytest.raises(SystemExit, match="colours"):
        check_concept(c, VARIANTS, C, limits)


def img_with(draw_fn) -> Image.Image:
    im = Image.new("L", (100, 100), 255)
    draw_fn(ImageDraw.Draw(im))
    return im


def test_count_regions_solid_ring_and_dots():
    assert count_regions(img_with(lambda d: d.ellipse((10, 10, 90, 90), fill=0))) == 1
    ring = img_with(lambda d: (d.ellipse((10, 10, 90, 90), fill=0), d.ellipse((40, 40, 60, 60), fill=255)))
    assert count_regions(ring) == 2  # the shape and its hole, as Simple Icons subpaths count
    dots = img_with(lambda d: (d.ellipse((5, 5, 25, 25), fill=0), d.ellipse((60, 60, 80, 80), fill=0)))
    assert count_regions(dots) == 2


def test_committed_concepts_meet_the_limits():
    data = json.loads(CONCEPTS.read_text(encoding="utf-8"))
    assert 3 <= len(data["concepts"]) <= 5
    for c in data["concepts"]:
        check_concept(c, data["variants"], C, data["limits"])
    assert data["limits"]["regions"] == 3  # research/logo-teardown.md, rule 1
    assert Path(data["limits"]["source"]).name == "logo-teardown.md"
