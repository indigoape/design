# Covers

The book cover template and the covers made from it. The approach follows Standard Ebooks, the
one reference in the [teardown](../research/teardown.md) with cover rules: a fixed-size SVG
template, filled in by a tool, with text that stays editable in the source.

| Path | What |
| --- | --- |
| `template/` | The layouts, as Jinja2 SVG templates. `_base.svg.j2` is the frame; `_macros.svg.j2` draws the logo space |
| `scripts/build.py` | Fills a layout with `tokens/tokens.json` and a book's text, checks contrast, renders PNGs, exports the chosen cover |
| `scripts/outline.py` | Turns the cover's text into outlines for the export |
| `scripts/fonts.json`, `scripts/fetch_fonts.py` | The fonts: google/fonts at a pinned commit, SHA-256 for each file, all OFL 1.1 |
| `scripts/measure_fonts.py`, `scripts/specimen.py` | Evidence for [decision 0002](../decisions/0002-typography.md) |
| `<book>/cover.json` | One book's cover: its text, size, and the drafts with their text and colour pairs |
| `<book>/drafts/` | Built drafts: SVG, PNG, a contact sheet at thumbnail size, and `contrast.md` |

## Rules

- **Size: 1400 by 2100 px (2:3), RGB, PNG or JPEG.** Apple's
  [Apple Books asset guide](https://help.apple.com/itc/booksassetguide/en.lproj/itc1bda991ba.html)
  asks for cover art "at least 1400 pixels along the shorter axis", in RGB, as JPEG or PNG, and
  gives no ratio (read 2026-12-12). The 2:3 ratio is Standard Ebooks' exact size.
- **Colours only from declared pairs.** A layout takes every colour from `cover.json`:
  `pair[...]` (text pairs at 4.5:1, graphic pairs at 3:1) or `deco[...]` (decorative uses, each
  with a reason). It never sees the palette itself. The build then checks the drawn SVG: any
  fill or stroke not in a pair or the decorative list stops it.
- **Every text pair passes WCAG 2.2 AA at 4.5:1,** even where 3:1 would do for large text. The
  build stops before rendering if one does not.
- **The logo sits in the band.** A draft that sets `logo` in cover.json draws the frameless
  logo master there ([decision 0003](../decisions/0003-logo.md)); otherwise a dashed box marked
  "LOGO SPACE" holds its place.

## Build

```sh
FONTS=/tmp/indigoape-fonts                 # any folder outside the repo; fonts are not committed
uv run covers/scripts/fetch_fonts.py "$FONTS"
uv run covers/scripts/build.py covers/same-place-new-key "$FONTS"
```

Tests (the outline tests need the fonts):

```sh
INDIGOAPE_FONTS="$FONTS" uv run --with pytest --with jinja2==3.1.5 --with uharfbuzz==0.57.0 \
  --with fonttools==4.55.3 pytest covers/scripts
```

Using Jinja2 for the templates, and headless Chrome to render (rsvg-convert and Inkscape were
not installed here; Chrome was). Rendering uses headless Google Chrome (set `CHROME` to another Chrome or Chromium binary).
Fonts are embedded only in a throwaway copy for rendering, so the committed SVGs name them
without carrying them.

Once a draft is chosen (`"cover"` in `cover.json`), the build also writes the book's
`cover.svg` (source), `cover-outlined.svg` (text as outlines, as Standard Ebooks does, so no
fonts ship) and `cover.jpg`. The outlining is `scripts/outline.py`: HarfBuzz shaping and the
same font files. Hand-rolled because neither Inkscape nor resvg's `usvg` could be installed here
(no Homebrew bottle for this macOS; building it needs Rust). Swap in either where it is
available.
