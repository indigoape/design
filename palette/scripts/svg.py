# /// script
# requires-python = ">=3.12"
# dependencies = ["wcag-contrast-ratio==0.9"]
# ///
"""Draw the swatch sheet and one preview per palette option, as plain SVG.

Usage: uv run palette/scripts/svg.py <palette.json> <sheet.svg> [<options_dir>]

Reads palette.json from build.py. Writes the candidates sheet, and with <options_dir> also
option-1.svg and so on (the decision record keeps its copies in
decisions/proposals/brand-palette/). Every piece of text is
checked against the fill behind it: the script stops if any label is under 4.5:1.
"""

from __future__ import annotations

import html
import json
import sys
from dataclasses import dataclass
from pathlib import Path

import wcag_contrast_ratio as wcag

AA = 4.5
SHORT_SWATCH, WIDE_SWATCH = 60, 200
WHITE, BLACK = "#FFFFFF", "#000000"
FONT = "system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
Box = tuple[float, float, float, float]


@dataclass(frozen=True)
class Style:
    """How a piece of text is set."""

    size: float = 13
    weight: int = 400
    anchor: str = "start"
    underline: bool = False


@dataclass(frozen=True)
class Option:
    """One palette option: which colour takes which role."""

    file: str
    title: str
    indigo: str
    primary: str
    accent: str
    mark: str
    error: str | None = None
    second: str | None = None


OPTIONS = [
    Option(
        "option-1",
        "Option 1: Mersey with Double Yellow",
        "Indigo: small accent (the mark only)",
        primary="mersey",
        accent="yellow",
        mark="indigo",
        error="dock",
    ),
    Option(
        "option-1-patina",
        "Option 1, Patina variant: Liver Patina with Double Yellow",
        "Indigo: small accent (the mark only)",
        primary="patina",
        accent="yellow",
        mark="indigo",
        error="dock",
    ),
    Option(
        "option-1-slate",
        "Option 1, Slate variant: Mersey Slate with Double Yellow",
        "Indigo: small accent (the mark only)",
        primary="slate",
        accent="yellow",
        mark="indigo",
        error="dock",
    ),
    Option(
        "option-2",
        "Option 2: Indigo with Sandstone",
        "Indigo: primary",
        primary="indigo",
        accent="sandstone",
        mark="indigo",
        error="dock",
    ),
    Option(
        "option-3",
        "Option 3: Dock Red with Double Yellow",
        "Indigo: none",
        primary="dock",
        accent="yellow",
        mark="dock",
        second="slate",
    ),
]
ON_SHEET = ("option-1", "option-2", "option-3")
CORE_NEUTRALS = ("flag", "kerb", "grit", "wet", "pitch")


def contrast(first: str, second: str) -> float:
    """WCAG 2.x contrast ratio of two #RRGGBB colours."""

    def unit(value: str) -> list[float]:
        return [int(value[i : i + 2], 16) / 255 for i in (1, 3, 5)]

    return wcag.rgb(unit(first), unit(second))


class Palette:
    """The values from palette.json, by key."""

    def __init__(self, data: dict) -> None:
        """Keep the colours and neutrals."""
        self.colours = data["colours"]
        self.neutrals = data["neutrals"]

    def neutral(self, key: str) -> str:
        """Hex of a neutral."""
        return self.neutrals[key]["hex"]

    def tone(self, key: str, *, dark: bool) -> str:
        """Hex of a colour: its tint in dark mode, if it has one."""
        colour = self.colours[key]
        return colour["tint"] if dark and colour["tint"] else colour["hex"]

    def ink(self, fill: str) -> str:
        """Text colour for a fill: Pitch or Flag if either passes AA, else black or white."""
        for pair in ((self.neutral("pitch"), self.neutral("flag")), (BLACK, WHITE)):
            best = max(pair, key=lambda text: contrast(text, fill))
            if contrast(best, fill) >= AA:
                return best
        message = f"no label colour passes {AA}:1 on {fill}"
        raise ValueError(message)


class Sheet:
    """An SVG being built."""

    def __init__(self, width: float) -> None:
        """Start an empty drawing."""
        self.width = width
        self.parts: list[str] = []

    def rect(self, box: Box, fill: str, stroke: str | None = None, radius: float = 0) -> None:
        """Add a rectangle."""
        x, y, w, h = box
        edge = f' stroke="{stroke}"' if stroke else ""
        self.parts.append(
            f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{radius:g}" '
            f'fill="{fill}"{edge}/>'
        )

    def circle(self, centre: tuple[float, float], radius: float, fill: str) -> None:
        """Add a circle."""
        self.parts.append(
            f'<circle cx="{centre[0]:g}" cy="{centre[1]:g}" r="{radius:g}" fill="{fill}"/>'
        )

    def text(
        self, at: tuple[float, float], content: str, fill: str, behind: str, style: Style = Style()
    ) -> None:
        """Add text, refusing any that is under 4.5:1 against the fill behind it."""
        if contrast(fill, behind) < AA:
            message = f"{content!r}: {fill} on {behind} is {contrast(fill, behind):.2f}:1"
            raise ValueError(message)
        line = ' text-decoration="underline"' if style.underline else ""
        self.parts.append(
            f'<text x="{at[0]:g}" y="{at[1]:g}" font-size="{style.size:g}" '
            f'font-weight="{style.weight}" text-anchor="{style.anchor}" fill="{fill}"{line}>'
            f"{html.escape(content)}</text>"
        )

    def render(self, height: float, title: str) -> str:
        """Return the finished SVG on a white ground."""
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width:g} {height:g}" '
            f'width="{self.width:g}" height="{height:g}" font-family="{FONT}" role="img" '
            f'aria-labelledby="t">\n<title id="t">{html.escape(title)}</title>\n'
            f'<rect width="{self.width:g}" height="{height:g}" fill="{WHITE}"/>\n'
            + "\n".join(self.parts)
            + "\n</svg>\n"
        )


def swatch(sheet: Sheet, palette: Palette, box: Box, fill: str, lines: list[str]) -> None:
    """Add a filled swatch with its label lines; the first line is bold."""
    x, y, w, h = box
    size = 11 if h < SHORT_SWATCH else 15 if w >= WIDE_SWATCH else 13
    sheet.rect(box, fill)
    ink = palette.ink(fill)
    for number, line in enumerate(lines):
        weight = 600 if number == 0 else 400
        at = (x + 8, y + size + 7 + number * (size + 4))
        sheet.text(at, line, ink, fill, Style(size, weight))


def card(sheet: Sheet, palette: Palette, option: Option, box: Box, *, dark: bool) -> None:
    """Add a mock page card. The box height is ignored: it follows from the width.

    The card uses only the five-neutral core (CORE_NEUTRALS), so it shows what an option's
    named values can do on their own.
    """
    x, y, w, _ = box
    u = w / 185
    ground = palette.neutral("wet" if dark else "flag")
    body = palette.neutral("flag" if dark else "pitch")
    muted = palette.neutral("kerb" if dark else "grit")
    primary = palette.tone(option.primary, dark=dark)
    accent = palette.tone(option.accent, dark=dark)
    sheet.rect((x, y, w, 236 * u), ground, palette.neutral("grit" if dark else "kerb"))
    sheet.rect((x, y, w, 8 * u), accent)
    sheet.circle((x + 24 * u, y + 36 * u), 10 * u, palette.tone(option.mark, dark=dark))
    sheet.text((x + 42 * u, y + 42 * u), "Indigo Ape", primary, ground, Style(17 * u, 700))
    small = Style(12 * u)
    sheet.text((x + 14 * u, y + 70 * u), "Body text reads like this.", body, ground, small)
    sheet.text((x + 14 * u, y + 89 * u), "Secondary text.", muted, ground, small)
    link = Style(12 * u, underline=True)
    sheet.text((x + 14 * u, y + 108 * u), "A link in the primary", primary, ground, link)
    label = Style(12 * u, 600, "middle")
    sheet.rect((x + 14 * u, y + 120 * u, w - 28 * u, 28 * u), accent, radius=3 * u)
    sheet.text((x + w / 2, y + 139 * u), "Accent fill", palette.ink(accent), accent, label)
    sheet.rect((x + 14 * u, y + 158 * u, 74 * u, 30 * u), primary, radius=4 * u)
    sheet.text((x + 51 * u, y + 178 * u), "Button", palette.ink(primary), primary, label)
    if option.second:
        second = palette.tone(option.second, dark=dark)
        sheet.rect((x + 96 * u, y + 158 * u, 75 * u, 30 * u), second, radius=4 * u)
        sheet.text((x + 133.5 * u, y + 178 * u), "Second", palette.ink(second), second, label)
    at = (x + 14 * u, y + 214 * u)
    if option.error:
        error = palette.tone(option.error, dark=dark)
        sheet.text(at, "Error: in the error colour.", error, ground, small)
    else:
        sheet.text(at, "No separate error colour.", muted, ground, small)


def candidates_sheet(palette: Palette) -> str:
    """Draw the sheet for candidates.md."""
    sheet = Sheet(1200)
    pitch, tarmac = palette.neutral("pitch"), palette.neutral("tarmac")
    head = Style(14, 600)
    pad = 30
    sheet.text((pad, 44), "Indigo Ape: palette candidates", pitch, WHITE, Style(24, 700))
    sheet.text(
        (pad, 66),
        "Sampled from Liverpool reference photos, then tuned. Candidates only: nothing here is "
        "final. See candidates.md.",
        tarmac,
        WHITE,
    )
    step = (sheet.width - 2 * pad) / len(palette.colours)
    rows = (
        ("Raw samples (median of a hand-picked photo region; Indigo is the CSS named colour)", 46),
        ("Tuned for screen (light mode)", 110),
        ("Dark-mode tints (same hue family, lighter; derived, not sampled)", 46),
    )
    y = 100.0
    for row, (caption, height) in enumerate(rows):
        sheet.text((pad, y), caption, pitch, WHITE, head)
        for column, colour in enumerate(palette.colours.values()):
            box = (pad + column * step, y + 10, step - 6, height)
            if row == 0:
                swatch(sheet, palette, box, colour["raw"], ["raw", colour["raw"]])
            elif row == 1:
                lines = [colour["name"], colour["hex"]] + (["replaced"] if colour["status"] else [])
                swatch(sheet, palette, box, colour["hex"], lines)
            elif colour["tint"]:
                swatch(sheet, palette, box, colour["tint"], ["tint", colour["tint"]])
        y += height + 44
    caption = "Neutral ramp (stone hue at the light end, tarmac hue at the dark end)"
    sheet.text((pad, y), caption, pitch, WHITE, head)
    step = (sheet.width - 2 * pad) / len(palette.neutrals)
    for column, neutral in enumerate(palette.neutrals.values()):
        box = (pad + column * step, y + 10, step - 6, 80)
        swatch(sheet, palette, box, neutral["hex"], [neutral["name"], neutral["hex"]])
        if neutral["hex"] == palette.neutral("flag"):
            sheet.rect(
                (box[0] + 0.5, box[1] + 0.5, box[2] - 1, 79), "none", palette.neutral("kerb")
            )
    y += 134
    sheet.text((pad, y), "Options (left: light mode, right: dark mode)", pitch, WHITE, head)
    y += 14
    step = (sheet.width - 2 * pad) / len(ON_SHEET)
    shown = [option for option in OPTIONS if option.file in ON_SHEET]
    for column, option in enumerate(shown):
        x = pad + column * step
        title = option.title.replace("Option 1:", "Option 1 (recommended):")
        sheet.text((x, y + 14), title, pitch, WHITE, Style(13, 600))
        sheet.text((x, y + 32), option.indigo, tarmac, WHITE, Style(12))
        width = (step - 18) / 2
        card(sheet, palette, option, (x, y + 44, width, 0), dark=False)
        card(sheet, palette, option, (x + width + 6, y + 44, width, 0), dark=True)
    y += 44 + 236 * ((step - 18) / 2 / 185) + 30
    return sheet.render(
        y,
        "Indigo Ape palette candidates: raw samples, tuned colours, dark-mode tints, neutral "
        "ramp and three palette options",
    )


def option_sheet(palette: Palette, option: Option) -> str:
    """Draw one option: its colours as labelled swatches, and a light and a dark mock card.

    Apart from the white page, the drawing uses only the option's own named values.
    """
    sheet = Sheet(1000)
    pitch, grit = palette.neutral("pitch"), palette.neutral("grit")
    pad = 30
    sheet.text((pad, 42), option.title, pitch, WHITE, Style(22, 700))
    sheet.text((pad, 66), option.indigo, grit, WHITE, Style(14))
    roles = [
        ("Primary: headings, links, buttons", option.primary),
        ("Accent: fills", option.accent),
    ]
    if option.mark != option.primary:
        roles.append(("The mark", option.mark))
    if option.error:
        roles.append(("Error and warning", option.error))
    if option.second:
        roles.append(("Second colour, where one is needed", option.second))
    caption = Style(13, 600)
    y = 100.0
    for role, key in roles:
        colour = palette.colours[key]
        sheet.text((pad, y), role, pitch, WHITE, caption)
        light = [colour["name"], colour["hex"], "light mode"]
        swatch(sheet, palette, (pad, y + 8, 212, 84), colour["hex"], light)
        dark = [f"{colour['name']} tint", colour["tint"], "dark mode"]
        if palette.tone(key, dark=True) == colour["hex"] or key == "yellow":
            dark = [colour["name"], colour["hex"], "dark mode (same)"]
        swatch(sheet, palette, (pad + 220, y + 8, 212, 84), palette.tone(key, dark=True), dark)
        y += 118
    sheet.text((pad, y), "Neutrals (the five-neutral core)", pitch, WHITE, caption)
    for column, key in enumerate(CORE_NEUTRALS):
        neutral = palette.neutrals[key]
        box = (pad + column * 87, y + 8, 81, 56)
        swatch(sheet, palette, box, neutral["hex"], [neutral["name"], neutral["hex"]])
        if key == "flag":
            sheet.rect((box[0] + 0.5, box[1] + 0.5, 80, 55), "none", palette.neutral("kerb"))
    left_bottom = y + 8 + 56
    width = 225
    for column, dark in enumerate((False, True)):
        x = 500 + column * (width + 20)
        sheet.text((x, 100), "Dark mode" if dark else "Light mode", pitch, WHITE, caption)
        card(sheet, palette, option, (x, 108, width, 0), dark=dark)
    height = max(left_bottom, 108 + 236 * width / 185) + pad
    return sheet.render(height, f"{option.title}. {option.indigo}. Swatches and mock page cards.")


def main() -> int:
    """Write the candidates sheet and, if asked, the option previews."""
    palette = Palette(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    Path(sys.argv[2]).write_text(candidates_sheet(palette), encoding="utf-8")
    options_arg = 3
    if len(sys.argv) > options_arg:
        folder = Path(sys.argv[options_arg])
        folder.mkdir(parents=True, exist_ok=True)
        for option in OPTIONS:
            path = folder / f"{option.file}.svg"
            path.write_text(option_sheet(palette, option), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
