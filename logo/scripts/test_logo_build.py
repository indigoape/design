"""Tests for the rules in logo/scripts/logo_build.py. No Chrome or fonts needed.

    uv run --with pytest --with jinja2==3.1.5 --with pillow==13.0.0 --with skia-pathops==0.8.0.post2 \
        --with fonttools==4.55.3 pytest logo/scripts/test_logo_build.py
"""

import json
import re
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

from logo_build import CONCEPTS, check_concept, count_regions, expand_pixels, mark_svg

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


# Round 2: flattened masters (no masks), an ellipse type, and shapes drawn over the holes.

ROUND2 = CONCEPTS.parent / "round-2" / "concepts.json"


def flat(**kw):
    return concept(flatten=True, **kw)


def path_d(svg: str) -> str:
    return re.search(r' d="([^"]+)"', svg).group(1)


def test_flattened_mark_has_no_mask_and_one_path():
    svg = mark_svg(flat(), VARIANTS["light"], C)
    assert "<mask" not in svg
    assert svg.count("<path") == 1 and 'fill="#3a2786"' in svg


def test_flattened_hole_is_cut_into_the_path():
    assert len(re.findall(r"M", path_d(mark_svg(flat(), VARIANTS["light"], C)))) == 2  # disc and hole


def test_over_shapes_are_added_after_the_holes():
    # A bar drawn over the middle of the hole splits it in two: 3 contours.
    c = flat(shapes=[*concept()["shapes"], {"type": "rect", "x": 20, "y": 48, "w": 60, "h": 4, "role": "over"}])
    assert len(re.findall(r"M", path_d(mark_svg(c, VARIANTS["light"], C)))) == 3


def test_ellipse_shape():
    c = concept(shapes=[{"type": "ellipse", "cx": 50, "cy": 50, "rx": 30, "ry": 10}])
    assert "<ellipse" in mark_svg(c, VARIANTS["light"], C)
    assert "<path" in mark_svg({**c, "flatten": True}, VARIANTS["light"], C)


@pytest.mark.parametrize(
    "round_dir, ids",
    [
        ("round-2", ["a2a-subtle", "a2b-medium", "a2c-strong", "a2d-hand-up"]),
        ("round-3", ["a3a-soft", "a3b-raised", "a3c-smile"]),
    ],
)
def test_later_rounds_are_flat_one_colour_and_meet_the_limits(round_dir, ids):
    path = CONCEPTS.parent / round_dir / "concepts.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert [k["id"] for k in data["concepts"]] == ids
    assert data["limits"]["regions"] == 3 and data["limits"]["colours"] == 1
    for k in data["concepts"]:
        assert k["flatten"] is True
        assert all(s["type"] in {"circle", "ellipse", "rect", "polygon"} for s in k["shapes"])
        assert not any(s.get("role") == "detail" for s in k["shapes"])  # one colour
        check_concept(k, data["variants"], C, data["limits"])
        svgs = sorted((path.parent / "concepts" / k["id"]).glob("*.svg"))
        assert len(svgs) == len(data["variants"])
        for svg in svgs:
            assert "<mask" not in svg.read_text(encoding="utf-8"), svg


# Polish: a grid per concept, capsules, and hinted pixel versions for 16 and 32 px.

POLISH = CONCEPTS.parent / "polish" / "concepts.json"


def test_capsule_is_a_round_ended_bar_between_two_points():
    c = flat(shapes=[{"type": "capsule", "x1": 20, "y1": 20, "x2": 80, "y2": 80, "w": 10}])
    svg = mark_svg(c, VARIANTS["light"], C)
    assert svg.count("<path") == 1
    assert "<path" in mark_svg({**c, "flatten": False}, VARIANTS["light"], C)


def test_box_sets_the_grid():
    c = flat(box=64, shapes=[{"type": "circle", "cx": 32, "cy": 32, "r": 20}])
    assert 'viewBox="0 0 64 64"' in mark_svg(c, VARIANTS["light"], C)


def test_expand_pixels_makes_one_rect_per_run():
    shapes = expand_pixels(["##..", "#..#", "####", "...."])
    assert sorted((s["x"], s["y"], s["w"], s["h"]) for s in shapes) == [
        (0, 0, 2, 1), (0, 1, 1, 1), (0, 2, 4, 1), (3, 1, 1, 1)]
    with pytest.raises(SystemExit, match="square"):
        expand_pixels(["##", "#"])


def test_pixel_concept_flattens_to_one_path_with_its_hole():
    c = flat(box=4, pixels=["####", "#..#", "####", "...."], shapes=[])
    d = path_d(mark_svg(c, VARIANTS["light"], C))
    assert len(re.findall(r"M", d)) == 2


def _numbers(s: dict) -> list[float]:
    out = []
    for k, v in s.items():
        if k in ("type", "part", "role", "limb"):
            continue
        out += [x for p in v for x in p] if k == "points" else [v]
    return out


def test_polished_master_is_on_its_grid_with_one_radius_family_and_matched_limbs():
    data = json.loads(POLISH.read_text(encoding="utf-8"))
    master = next(k for k in data["concepts"] if k["id"] == "a3c-polished")
    assert master["box"] in (48, 64, 512) and master["flatten"] is True
    for s in master["shapes"]:
        assert all(float(v).is_integer() for v in _numbers(s)), s  # whole units
        if s["type"] == "rect":
            assert s["rx"] * 2 == min(s["w"], s["h"]), s  # every bar has fully round ends
    widths = {s["limb"]: (s["w"] if s["type"] == "capsule" else min(s["w"], s["h"]))
              for s in master["shapes"] if "limb" in s}
    assert widths["raised arm"] == widths["ground arm"] == 2 * widths["thumb"]


def test_hinted_versions_are_pixel_grids_at_16_and_32():
    data = json.loads(POLISH.read_text(encoding="utf-8"))
    hinted = {k["box"]: k for k in data["concepts"] if "pixels" in k}
    assert sorted(hinted) == [16, 32]
    for box, k in hinted.items():
        assert len(k["pixels"]) == box and all(len(r) == box and set(r) <= {"#", "."} for r in k["pixels"])


def test_polish_concepts_meet_the_limits():
    data = json.loads(POLISH.read_text(encoding="utf-8"))
    for k in data["concepts"]:
        check_concept(k, data["variants"], C, data["limits"])
        for svg in (POLISH.parent / "concepts" / k["id"]).glob("*.svg"):
            assert "<mask" not in svg.read_text(encoding="utf-8"), svg


# Bust refinement: shapes may be clipped to the frame's outer edge, so nothing runs past the mark.

BUST = CONCEPTS.parent / "bust" / "concepts.json"


def test_clip_cuts_the_mark_to_the_clip_shape():
    c = flat(box=64, shapes=[{"type": "circle", "cx": 32, "cy": 60, "r": 20},
                             {"type": "rect", "x": 0, "y": 0, "w": 64, "h": 64, "rx": 0, "role": "clip"}])
    nums = [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?", path_d(mark_svg(c, VARIANTS["light"], C)))]
    assert max(nums) <= 64 and min(nums) >= 0


def test_refined_bust_keeps_option_2s_body_grid_and_limbs():
    data = json.loads(BUST.read_text(encoding="utf-8"))
    ids = {k["id"]: k for k in data["concepts"]}
    before = json.loads(LEGS.read_text(encoding="utf-8"))
    option2 = next(k for k in before["concepts"] if k["id"] == "bust-framed")
    assert data["refine"]["after"] == ["bust-chimp", "bust-bonobo"]

    def body(k):  # the body's shapes and sizes, ignoring where the whole figure sits
        return sorted((s["type"], s.get("r"), s.get("w"), s.get("h")) for s in k["shapes"]
                      if s["part"].startswith(("shoulder", "chest", "torso", "ground arm")))

    for cid in data["refine"]["after"]:
        k = ids[cid]
        assert k["box"] == 64 and k["flatten"] is True
        for s in k["shapes"]:
            assert all(float(v).is_integer() for v in _numbers(s)), s
        widths = {s["limb"]: (s["w"] if s["type"] == "capsule" else min(s["w"], s["h"]))
                  for s in k["shapes"] if "limb" in s}
        assert widths["raised arm"] == 8 and widths["thumb"] == 4
        # Option 2's shoulders and chest are unchanged; only the torso and arm run 2 further down to meet the frame.
        assert [b[:2] for b in body(k)] == [b[:2] for b in body(option2)]
    assert sorted(ids[i]["box"] for i in data["refine"]["hinted"].values()) == [16, 32]
    hinted16 = ids[data["refine"]["hinted"]["16"]]["pixels"]
    assert hinted16[0][8] == "#" and hinted16[8][0] == "#"  # the frame is at least 1 px
    for c in data["concepts"]:
        check_concept(c, data["variants"], C, data["limits"])
        for svg in (BUST.parent / "concepts" / c["id"]).glob("*.svg"):
            assert "<mask" not in svg.read_text(encoding="utf-8"), svg


# Legs: two options on the polished A3c, folded legs and a framed bust.

LEGS = CONCEPTS.parent / "legs" / "concepts.json"


def test_frame_is_a_rounded_square_ring():
    c = flat(box=64, shapes=[{"type": "frame", "x": 0, "y": 0, "w": 64, "h": 64, "rx": 12, "t": 4}])
    assert len(re.findall(r"M", path_d(mark_svg(c, VARIANTS["light"], C)))) == 2  # outer edge and inner edge
    assert "<path" in mark_svg({**c, "flatten": False}, VARIANTS["light"], C)


def test_legs_options_keep_the_polished_grid_and_limbs():
    data = json.loads(LEGS.read_text(encoding="utf-8"))
    ids = {k["id"]: k for k in data["concepts"]}
    assert [o["master"] for o in data["options"]] == ["legs-folded", "bust-framed"]
    for o in data["options"]:
        master = ids[o["master"]]
        assert master["box"] == 64 and master["flatten"] is True and o["why"]
        for s in master["shapes"]:
            assert all(float(v).is_integer() for v in _numbers(s)), s
        widths = {s["limb"]: (s["w"] if s["type"] == "capsule" else min(s["w"], s["h"]))
                  for s in master["shapes"] if "limb" in s}
        assert widths["raised arm"] == 8 and widths["thumb"] == 4  # as polished
        assert sorted(ids[i]["box"] for i in o["hinted"].values()) == [16, 32]
    for k in data["concepts"]:
        check_concept(k, data["variants"], C, data["limits"])
        for svg in (LEGS.parent / "concepts" / k["id"]).glob("*.svg"):
            assert "<mask" not in svg.read_text(encoding="utf-8"), svg


# Final: bust-chimp, tidied, with framed and frameless masters and the exports.

FINAL = CONCEPTS.parent / "final"
MASTERS = ["framed", "frameless", "framed-32", "framed-16"]
TONES = ["light", "dark", "mono-black", "mono-white"]


def test_viewbox_sets_a_non_square_view():
    c = flat(box=64, viewbox=[7, 7, 50, 53], shapes=[{"type": "circle", "cx": 32, "cy": 32, "r": 20}])
    assert 'viewBox="7 7 50 53"' in mark_svg(c, VARIANTS["light"], C)


def test_bust_chimp_is_marked_final():
    data = json.loads(BUST.read_text(encoding="utf-8"))
    assert data["final"]["id"] == "bust-chimp"
    assert next(k for k in data["concepts"] if k["id"] == "bust-chimp").get("final") is True


def _eye(k):
    return next(s for s in k["shapes"] if s["part"].startswith("face: narrow upper"))


def test_final_tidy_only_shrinks_the_eye_area_and_the_32_px_holes():
    bust = {k["id"]: k for k in json.loads(BUST.read_text(encoding="utf-8"))["concepts"]}
    final = {k["id"]: k for k in json.loads((FINAL / "concepts.json").read_text(encoding="utf-8"))["concepts"]}
    old, new = _eye(bust["bust-chimp"]), _eye(final["framed"])
    assert new["rx"] * new["ry"] < old["rx"] * old["ry"]
    assert [s for s in final["framed"]["shapes"] if s != new] == [s for s in bust["bust-chimp"]["shapes"] if s != old]

    def holes(rows):  # background cells inside the head (rows 4 to 13, columns 14 to 23)
        return sum(r[14:24].count(".") for r in rows[4:14])

    assert holes(final["framed-32"]["pixels"]) < holes(bust["bust-chimp-hinted-32"]["pixels"])
    assert final["framed-16"]["pixels"] == bust["bust-chimp-hinted-16"]["pixels"]


@pytest.mark.parametrize("master", MASTERS)
@pytest.mark.parametrize("tone", TONES)
def test_final_masters_are_one_plain_path_with_a_viewbox_and_title(master, tone):
    svg = (FINAL / "masters" / master / f"{tone}.svg").read_text(encoding="utf-8")
    assert "viewBox=" in svg and "<title>" in svg
    assert "<mask" not in svg and svg.count("<path") == 1


def test_final_concepts_meet_the_limits():
    data = json.loads((FINAL / "concepts.json").read_text(encoding="utf-8"))
    assert [k["id"] for k in data["concepts"]] == MASTERS
    for k in data["concepts"]:
        check_concept(k, data["variants"], C, data["limits"])


def test_favicon_ico_holds_16_32_48_and_the_small_ones_are_the_hinted_pixels():
    ico = Image.open(FINAL / "exports" / "favicon.ico")
    assert sorted(ico.info["sizes"]) == [(16, 16), (32, 32), (48, 48)]
    concepts = json.loads((FINAL / "concepts.json").read_text(encoding="utf-8"))["concepts"]
    for n in (16, 32):
        ico.size = (n, n)
        img = ico.convert("RGBA")
        assert img.size == (n, n)
        opaque = {"#%02x%02x%02x" % p[:3] for p in img.get_flattened_data() if p[3] == 255}
        assert opaque == {C["indigo"]}  # crisp: every opaque pixel is Indigo
        pixels = next(k for k in concepts if k["id"] == f"framed-{n}")["pixels"]
        alpha = img.getchannel("A")
        assert all((alpha.getpixel((x, y)) == 255) == (pixels[y][x] == "#") for y in range(n) for x in range(n))


def test_favicon_svg_switches_to_indigo_tint_in_dark_mode():
    svg = (FINAL / "exports" / "favicon.svg").read_text(encoding="utf-8")
    assert C["indigo"] in svg and C["indigo-tint"] in svg and "prefers-color-scheme: dark" in svg
    assert "<mask" not in svg


@pytest.mark.parametrize("name, size, colours", [
    ("apple-touch-icon.png", (180, 180), ("flag", "indigo")),
    ("github-avatar.png", (500, 500), ("flag", "indigo")),
    ("social-card.png", (1280, 640), ("double-yellow", "indigo", "pitch")),
])
def test_png_exports_have_their_size_and_only_their_colours(name, size, colours):
    img = Image.open(FINAL / "exports" / name)
    assert img.size == size and img.mode == "RGB"
    counts = sorted(img.getcolors(1 << 21), reverse=True)
    assert {"#%02x%02x%02x" % rgb for _, rgb in counts[:len(colours)]} == {C[k] for k in colours}
    # Everything else is anti-aliasing at the edges: under 5% of the pixels (the 180 px icon has 3.7%).
    assert sum(n for n, _ in counts[len(colours):]) < 0.05 * size[0] * size[1]


def test_cover_has_the_frameless_bust_in_place_of_the_logo_space():
    book = CONCEPTS.parents[1] / "covers" / "same-place-new-key"
    svg = (book / "cover.svg").read_text(encoding="utf-8")
    assert 'id="logo"' in svg and "logo-space" not in svg
    frameless = (FINAL / "masters" / "frameless" / "band.svg").read_text(encoding="utf-8")
    assert re.search(r' d="([^"]+)"', frameless).group(1) in svg
