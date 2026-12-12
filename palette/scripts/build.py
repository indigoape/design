# /// script
# requires-python = ">=3.12"
# dependencies = ["coloraide==8.17.1", "pillow==13.0.0", "wcag-contrast-ratio==0.9"]
# ///
"""Tune the candidates, convert them to CMYK and check contrast.

Usage: uv run palette/scripts/build.py <fogra39l.icc> <out_dir>

Reads <out_dir>/samples.json (from sample.py) for the raw start samples. Writes
<out_dir>/palette.json (read by svg.py) and <out_dir>/tables.md (the value and contrast
tables in candidates.md).

- Tuning: OKLCH targets (coloraide), brought into sRGB by reducing chroma.
- CMYK: Pillow ImageCms (LittleCMS), sRGB to Coated FOGRA39L, relative colorimetric intent,
  no black point compensation: a flat colour should print as near its screen value as the
  press can get, not be rescaled the way a photo's shadows are. Each CMYK value is read back
  through the same profile to see what it looks like on paper. The script stops unless every
  colour either comes back within a CIEDE2000 difference of 1 or is listed, with the reason,
  in PRINT_LIMITS.
  Text colours also get a K-only value: the black tint whose OKLCH lightness, read back
  through the same profile, is nearest the screen colour.
- Contrast: wcag-contrast-ratio (WCAG 2.x), each ratio cross-checked against coloraide.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import wcag_contrast_ratio as wcag
from coloraide import Color
from PIL import Image, ImageCms

CSS_INDIGO = "#4B0082"
BYTE = 255
PERCENT = 100
TOLERANCE = 0.01
REPLACED = "replaced by Sandstone: the owner, 2026-12-11"
AA_TEXT = 4.5
STEP = 0.01
IN_GAMUT = 1.0
# Colours and neutrals whose CMYK value, on paper, differs from the screen value by a CIEDE2000
# difference of 1 or more, and why. The CMYK value given is the nearest the press can print.
PRINT_LIMITS = {
    "dock": "Outside the print gamut",
    "indigo": "Outside the print gamut",
    "sett": "Inside the gamut: the difference comes from rounding CMYK to whole percentages",
    "wet": "At the edge of the gamut: close to the darkest the press prints",
    "pitch": "Darker than the darkest the press prints",
}

# key, name, where it is from, OKLCH target (lightness, chroma, hue)
CANDIDATES = [
    ("york", "York Stone", "Pavement", (0.72, 0.018, 80)),
    ("tarmac", "Tarmac", "Road", (0.40, 0.006, 45)),
    ("yellow", "Double Yellow", "Road markings", (0.83, 0.160, 84)),
    ("sandstone", "Sandstone", "Anglican Cathedral", (0.52, 0.085, 40)),
    ("patina", "Liver Patina", "Liver Birds", (0.43, 0.065, 190)),  # darkened: see RETUNED
    ("mersey", "Mersey", "River, grey-green", (0.42, 0.040, 180)),
    ("slate", "Mersey Slate", "River, slate", (0.43, 0.055, 250)),
    ("dock", "Dock Red", "Albert Dock columns", (0.50, 0.170, 33)),
    ("indigo", "Indigo", "CSS `indigo`", (0.36, 0.150, 285)),
    ("copper", "Liver Copper", "Copper metal, not Liverpool", (0.53, 0.110, 47)),
]
# Tuning steps made after the first pass. Each lowers only the OKLCH lightness, in steps of
# STEP, until a pair passes AA as text; hue and chroma are kept, and so is the raw sample.
# key: (lightness at the first tuning, the text colour that must pass on it, why)
RETUNED = {
    "patina": (
        0.50,
        "yellow",
        (
            "Double Yellow on Liver Patina was 3.41, large text only. The owner asked for that "
            "to be fixed before choosing Liver Patina as a primary (2026-12-12)."
        ),
    ),
}
# Lighter versions of the deep colours, for dark mode.
TINTS = {
    "sandstone": (0.77, 0.070, 60),
    "patina": (0.78, 0.070, 190),
    "mersey": (0.76, 0.045, 180),
    "slate": (0.77, 0.055, 250),
    "dock": (0.74, 0.130, 33),
    "indigo": (0.76, 0.100, 285),
    "copper": (0.76, 0.095, 50),
}
# key, name, OKLCH target (None: the candidate of the same key), job, used as text in print
NEUTRALS = [
    ("flag", "Flag", (0.975, 0.006, 80), "Light-mode background; text in dark mode", False),
    ("chalk", "Chalk", (0.945, 0.010, 80), "Near-white text; text on dark colours", False),
    (
        "kerb",
        "Kerb",
        (0.86, 0.014, 80),
        "Decorative rules in light mode; secondary text in dark mode",
        False,
    ),
    ("york", "York Stone", None, "Decoration; secondary text in dark mode", False),
    (
        "grit",
        "Grit",
        (0.54, 0.010, 60),
        "Muted text in light mode; borders that carry meaning",
        True,
    ),
    ("tarmac", "Tarmac", None, "Secondary text in light mode; dark surfaces", True),
    ("sett", "Sett", (0.36, 0.006, 42), "Decorative rules in dark mode only", False),
    ("wet", "Wet Tarmac", (0.23, 0.006, 40), "Dark-mode background", False),
    ("pitch", "Pitch", (0.17, 0.006, 40), "Near-black text", True),
]
# label, foreground key, background key (neutral keys, or tint keys with a trailing "+")
NEUTRAL_PAIRS = [
    ("Pitch on Flag (light-mode body text)", "pitch", "flag"),
    ("Chalk on Wet Tarmac (dark-mode body text)", "chalk", "wet"),
    ("Flag on Wet Tarmac (dark-mode body text, five-neutral set)", "flag", "wet"),
    ("Tarmac on Flag (light-mode secondary text)", "tarmac", "flag"),
    ("Grit on Flag (light-mode muted text; borders that carry meaning)", "grit", "flag"),
    ("Grit on Wet Tarmac (dark-mode borders that carry meaning)", "grit", "wet"),
    ("York Stone on Flag", "york", "flag"),
    ("York Stone on Wet Tarmac (dark-mode secondary text)", "york", "wet"),
    ("Kerb on Flag (light-mode decorative rule)", "kerb", "flag"),
    ("Kerb on Wet Tarmac (dark-mode secondary text, five-neutral set)", "kerb", "wet"),
    ("Sett on Wet Tarmac (dark-mode decorative rule)", "sett", "wet"),
    ("Pitch on Kerb", "pitch", "kerb"),
    ("Pitch on York Stone", "pitch", "york"),
    ("Pitch on Grit", "pitch", "grit"),
    ("Chalk on Grit", "chalk", "grit"),
    ("Chalk on Tarmac", "chalk", "tarmac"),
]
COLOUR_PAIRS = [
    ("Double Yellow on Mersey", "yellow", "mersey"),
    ("Double Yellow on Mersey Slate", "yellow", "slate"),
    ("Double Yellow on Liver Patina", "yellow", "patina"),
    ("Double Yellow on Indigo", "yellow", "indigo"),
    ("Double Yellow on Dock Red", "yellow", "dock"),
    ("Double Yellow on Tarmac", "yellow", "tarmac"),
    ("Double Yellow on Mersey tint (dark mode)", "yellow", "mersey+"),
    ("Double Yellow on Mersey Slate tint (dark mode)", "yellow", "slate+"),
    ("Double Yellow on Liver Patina tint (dark mode)", "yellow", "patina+"),
    ("Double Yellow on Dock Red tint (dark mode)", "yellow", "dock+"),
    ("Pitch on Double Yellow", "pitch", "yellow"),
    ("Sandstone on Indigo", "sandstone", "indigo"),
    ("Sandstone tint on Indigo (a dark-mode value on a light-mode one)", "sandstone+", "indigo"),
    ("Sandstone tint on Indigo tint (dark mode)", "sandstone+", "indigo+"),
    ("Sandstone against Dock Red (told apart by colour only)", "sandstone", "dock"),
    ("Liver Patina against Mersey (near neighbours)", "patina", "mersey"),
    ("Liver Copper on Indigo (replaced)", "copper", "indigo"),
    ("Liver Copper tint on Indigo (replaced)", "copper+", "indigo"),
]


def from_oklch(target: tuple[float, float, float]) -> str:
    """Return the sRGB hex nearest an OKLCH target, reducing chroma to fit."""
    colour = Color("oklch", list(target)).fit("srgb", method="oklch-chroma").convert("srgb")
    return colour.to_string(hex=True).upper()


def rgb(hex_value: str) -> tuple[int, int, int]:
    """Split #RRGGBB into three 0-255 numbers."""
    return (int(hex_value[1:3], 16), int(hex_value[3:5], 16), int(hex_value[5:7], 16))


def ratio(first: str, second: str) -> float:
    """WCAG 2.x contrast ratio, checked against a second library."""
    value = wcag.rgb([v / BYTE for v in rgb(first)], [v / BYTE for v in rgb(second)])
    check = Color(first).contrast(Color(second), method="wcag21")
    if abs(value - check) > TOLERANCE:
        message = f"contrast libraries disagree for {first} and {second}: {value} and {check}"
        raise ValueError(message)
    return value


def mark(value: float) -> str:
    """Format a ratio with AA for normal text, then for large text."""
    normal = "pass" if wcag.passes_AA(value, large=False) else "fail"
    large = "pass" if wcag.passes_AA(value, large=True) else "fail"
    return f"{value:.2f} ({normal}/{large})"


class Press:
    """sRGB to and from a CMYK print profile."""

    def __init__(self, icc_path: str) -> None:
        """Build both transforms: relative colorimetric, no black point compensation."""
        srgb = ImageCms.createProfile("sRGB")
        cmyk = ImageCms.getOpenProfile(icc_path)
        intent = ImageCms.Intent.RELATIVE_COLORIMETRIC
        self._out = ImageCms.buildTransform(srgb, cmyk, "RGB", "CMYK", intent)
        self._back = ImageCms.buildTransform(cmyk, srgb, "CMYK", "RGB", intent)

    def cmyk(self, hex_value: str) -> tuple[int, int, int, int]:
        """Convert a screen colour to CMYK percentages."""
        pixel = ImageCms.applyTransform(Image.new("RGB", (1, 1), rgb(hex_value)), self._out)
        c, m, y, k = (round(v / BYTE * PERCENT) for v in pixel.getpixel((0, 0)))
        return (c, m, y, k)

    def screen(self, cmyk: tuple[int, int, int, int]) -> str:
        """Convert CMYK percentages to the screen colour they look like on paper."""
        ink = tuple(round(v / PERCENT * BYTE) for v in cmyk)
        pixel = ImageCms.applyTransform(Image.new("CMYK", (1, 1), ink), self._back)
        return "#{:02X}{:02X}{:02X}".format(*pixel.getpixel((0, 0)))

    def on_paper(self, hex_value: str) -> tuple[str, float]:
        """Return what a colour's CMYK value looks like on paper, and how far that is from it.

        The distance is the CIEDE2000 difference between the screen colour and the printed
        one. Under 1 the press matches it; 1 or more means it is outside the print gamut.
        """
        printed = self.screen(self.cmyk(hex_value))
        return printed, Color(hex_value).delta_e(Color(printed), method="2000")

    def k_only(self, hex_value: str) -> int:
        """Return the black-only tint nearest in lightness to a screen colour."""
        target = Color(hex_value).convert("oklch")["lightness"]

        def miss(k: int) -> float:
            return abs(Color(self.screen((0, 0, 0, k))).convert("oklch")["lightness"] - target)

        return min(range(PERCENT + 1), key=miss)


def spaced(values: tuple[int, ...]) -> str:
    """Join numbers with spaces."""
    return " ".join(str(v) for v in values)


def start_of(key: str, name: str, starts: dict[str, str]) -> str:
    """Return a candidate's raw start value: its start sample, or the CSS colour for indigo."""
    if name in starts:
        return starts[name]
    if key == "indigo":
        return CSS_INDIGO
    message = f"{name}: no region in regions.json is marked as its start sample"
    raise ValueError(message)


def build(press: Press, starts: dict[str, str]) -> dict:
    """Work out every value in the palette."""
    colours = {}
    hexes = {key: from_oklch(target) for key, _, _, target in CANDIDATES}
    for key, name, source, target in CANDIDATES:
        hex_value = hexes[key]
        printed, shift = press.on_paper(hex_value)
        colours[key] = {
            "name": name,
            "from": source,
            "raw": start_of(key, name, starts),
            "oklch": target,
            "hex": hex_value,
            "cmyk": press.cmyk(hex_value),
            "on_paper": printed,
            "print_shift": shift,
            "tint": from_oklch(TINTS[key]) if key in TINTS else None,
            "status": REPLACED if key == "copper" else None,
        }
    neutrals = {}
    for key, name, target, job, is_text in NEUTRALS:
        hex_value = hexes[key] if target is None else from_oklch(target)
        printed, shift = press.on_paper(hex_value)
        neutrals[key] = {
            "name": name,
            "hex": hex_value,
            "cmyk": press.cmyk(hex_value),
            "on_paper": printed,
            "print_shift": shift,
            "k_only": press.k_only(hex_value) if is_text else None,
            "job": job,
        }
    palette = {"colours": colours, "neutrals": neutrals}
    check_gamut(palette)
    return palette


def check_gamut(palette: dict) -> None:
    """Stop unless the colours that print 1 or more away are exactly those in PRINT_LIMITS.

    Colours and neutrals are checked in turn (York Stone and Tarmac are in both), and the
    difference is compared before any rounding.
    """
    for key, value in every_value(palette):
        outside, listed = value["print_shift"] >= IN_GAMUT, key in PRINT_LIMITS
        if outside and not listed:
            message = (
                f"{value['name']} prints {value['print_shift']:.2f} away from its screen value "
                f"(CIEDE2000; the limit is {IN_GAMUT}). List it in PRINT_LIMITS or retune it."
            )
            raise ValueError(message)
        if listed and not outside:
            message = f"{value['name']} is listed in PRINT_LIMITS but prints within {IN_GAMUT}"
            raise ValueError(message)


def every_value(palette: dict) -> list[tuple[str, dict]]:
    """List every colour, then every neutral, as (key, value): nothing hides a shared key."""
    return [*palette["colours"].items(), *palette["neutrals"].items()]


def lookup(palette: dict, key: str) -> str:
    """Find a hex by key: a neutral, a colour, or a colour's tint ("key+")."""
    if key.endswith("+"):
        return palette["colours"][key[:-1]]["tint"]
    if key in palette["neutrals"]:
        return palette["neutrals"][key]["hex"]
    return palette["colours"][key]["hex"]


def value_tables(palette: dict) -> list[str]:
    """Render the candidate table and the neutral ramp."""
    lines = [
        "### Candidates",
        "",
        "| Name | From | Raw sample | Tuned hex | RGB | CMYK (C M Y K) | Dark-mode tint |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for key, colour in palette["colours"].items():
        tint = f"`{colour['tint']}`" if colour["tint"] else "n/a"
        if key == "yellow":
            tint = "same"
        name = colour["name"] + (f" ({colour['status']})" if colour["status"] else "")
        lines.append(
            f"| {name} | {colour['from']} | `{colour['raw']}` | `{colour['hex']}` | "
            f"{', '.join(str(v) for v in rgb(colour['hex']))} | {spaced(colour['cmyk'])} | {tint} |"
        )
    lines += [
        "",
        "### Neutral ramp",
        "",
        "| Name | Hex | RGB | CMYK (C M Y K) | As text in print | Job |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for neutral in palette["neutrals"].values():
        text = "n/a" if neutral["k_only"] is None else f"0 0 0 {neutral['k_only']}"
        lines.append(
            f"| {neutral['name']} | `{neutral['hex']}` | "
            f"{', '.join(str(v) for v in rgb(neutral['hex']))} | {spaced(neutral['cmyk'])} | "
            f"{text} | {neutral['job']} |"
        )
    lines += [
        "",
        "### Print differences of 1 or more",
        "",
        "| Name | Screen | CMYK (C M Y K) | On paper, as a screen colour | CIEDE2000 | Why |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    lines += [
        f"| {value['name']} | `{value['hex']}` | {spaced(value['cmyk'])} | "
        f"`{value['on_paper']}` | {value['print_shift']:.2f} | {PRINT_LIMITS[key]} |"
        for key, value in every_value(palette)
        if key in PRINT_LIMITS
    ]
    return lines


def tuning_steps(palette: dict) -> list[str]:
    """Render the later tuning steps, checking each is the smallest step that passes."""
    targets = {key: target for key, _, _, target in CANDIDATES}
    lines = ["", "### Tuning steps", ""]
    for key, (first, text_key, why) in RETUNED.items():
        colour, text = palette["colours"][key], palette["colours"][text_key]
        lightness, chroma, hue = targets[key]
        lighter = round(lightness + STEP, 3)
        rows = [
            ("First tuning", first, from_oklch((first, chroma, hue))),
            ("One step lighter than the final value", lighter, from_oklch((lighter, chroma, hue))),
            ("Final value", lightness, colour["hex"]),
        ]
        if ratio(text["hex"], rows[1][2]) >= AA_TEXT or ratio(text["hex"], rows[2][2]) < AA_TEXT:
            message = f"{colour['name']}: {lightness} is not the smallest step that passes"
            raise ValueError(message)
        lines += [
            f"{colour['name']}: {why} Chroma {chroma} and hue {hue} are unchanged.",
            "",
            f"| Step | OKLCH lightness | Hex | {text['name']} on it | On Flag |",
            "| --- | --- | --- | --- | --- |",
        ]
        lines += [
            f"| {label} | {value:.2f} | `{hex_value}` | {mark(ratio(text['hex'], hex_value))} | "
            f"{mark(ratio(hex_value, lookup(palette, 'flag')))} |"
            for label, value, hex_value in rows
        ]
    return lines


def contrast_tables(palette: dict) -> list[str]:
    """Render the three contrast tables."""
    flag, wet, pitch, chalk = (lookup(palette, key) for key in ("flag", "wet", "pitch", "chalk"))
    lines = [
        "",
        "### Each colour",
        "",
        (
            "| Colour | Hex | On Flag (light mode) | On Wet Tarmac (dark mode) | "
            "Pitch text on it | Chalk text on it |"
        ),
        "| --- | --- | --- | --- | --- | --- |",
    ]
    rows = [(c["name"], c["hex"]) for c in palette["colours"].values()]
    rows += [(f"{c['name']} tint", c["tint"]) for c in palette["colours"].values() if c["tint"]]
    lines += [
        f"| {name} | `{value}` | {mark(ratio(value, flag))} | {mark(ratio(value, wet))} | "
        f"{mark(ratio(pitch, value))} | {mark(ratio(chalk, value))} |"
        for name, value in rows
    ]
    for title, pairs in (
        ("Neutrals", NEUTRAL_PAIRS),
        ("Colour on colour, as used in the options", COLOUR_PAIRS),
    ):
        lines += ["", f"### {title}", "", "| Pair | Ratio (AA normal/large) |", "| --- | --- |"]
        lines += [
            f"| {label} | {mark(ratio(lookup(palette, fg), lookup(palette, bg)))} |"
            for label, fg, bg in pairs
        ]
    return lines


def main() -> int:
    """Build the palette and write palette.json and tables.md."""
    press = Press(sys.argv[1])
    out_dir = Path(sys.argv[2])
    samples = json.loads((out_dir / "samples.json").read_text(encoding="utf-8"))
    marked = [row for row in samples if row.get("start")]
    counts = Counter(row["candidate"].removesuffix(" (replaced)") for row in marked)
    for key, name, _, _ in CANDIDATES:
        wanted = 0 if key == "indigo" else 1
        if counts[name] != wanted:
            message = f"{name}: {counts[name]} regions are marked as its start; it needs {wanted}"
            raise ValueError(message)
    starts = {row["candidate"].removesuffix(" (replaced)"): row["hex"] for row in marked}
    palette = build(press, starts)
    parts = value_tables(palette) + tuning_steps(palette) + contrast_tables(palette)
    tables = "\n".join(parts) + "\n"
    (out_dir / "tables.md").write_text(tables, encoding="utf-8")
    (out_dir / "palette.json").write_text(json.dumps(palette, indent=2), encoding="utf-8")
    inside = [value for key, value in every_value(palette) if key not in PRINT_LIMITS]
    worst = max(inside, key=lambda value: value["print_shift"])
    sys.stdout.write(tables)
    sys.stdout.write(
        "\nLargest print difference not in PRINT_LIMITS (CIEDE2000): "
        f"{worst['print_shift']:.2f} ({worst['name']})\n"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
