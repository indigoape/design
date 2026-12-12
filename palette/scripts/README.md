# Palette scripts

These made the values, tables and swatches in [`../candidates.md`](../candidates.md). They are
one-off research scripts, not a package. Each names its own libraries at the top (PEP 723), so
`uv run` fetches what it needs and nothing is installed in the repo.

## Run them again

Use a scratch folder outside the repo. **Photos are never committed.**

```sh
SCRATCH=/tmp/palette          # any folder outside the repo
mkdir -p "$SCRATCH/photos" "$SCRATCH/out"

# 1. Download the reference photos (slow on purpose: Commons limits request rates).
uv run palette/scripts/fetch.py "$SCRATCH/photos"

# 2. Sample the regions. Writes samples.json, sources.md and overlay images to check by eye.
uv run palette/scripts/sample.py "$SCRATCH/photos" "$SCRATCH/out"

# 3. Get the print profile (8.6 MB, from the ICC profile registry).
curl -L -o "$SCRATCH/fogra39l.icc" \
  https://www.color.org/registry/profiles/Coated_Fogra39L_VIGC_300.icc

# 4. Tune, convert to CMYK, check contrast. Writes palette.json and tables.md.
uv run palette/scripts/build.py "$SCRATCH/fogra39l.icc" "$SCRATCH/out"

# 5. Draw the swatch sheet, and one preview per option for the decision record.
uv run palette/scripts/svg.py "$SCRATCH/out/palette.json" \
  palette/candidates.svg "$SCRATCH/out/options"
```

`sources.md` and `tables.md` hold the tables in `candidates.md`; paste them in after a change.
The text around them is written by hand. The decision record keeps its copies of the option
previews in `decisions/proposals/brand-palette/`.

## Files

| File | What it is |
| --- | --- |
| `photos.json` | The photos: a short key and the Wikimedia Commons file title. The order gives P1, P2 and so on. |
| `regions.json` | The sampling boxes, in pixels of the downloaded rendition, with any hue filter. `start` marks the sample a candidate starts from. |
| `fetch.py` | Downloads each photo's 1280 px rendition and its author and licence. |
| `sample.py` | Takes the median colour of each box. |
| `build.py` | Holds the tuning targets (OKLCH), the neutrals, the tints and the contrast pairs. Change a colour here. |
| `svg.py` | Draws the SVGs. It stops if any label is under 4.5:1 against the fill behind it. |

## Built on

The measuring is done by established libraries and a standard print profile, not by
hand-written formulas. Only the SVG drawing is plain string templates, so the files need no
drawing library and hold no fonts or scripts.

| What | Used for | Version used |
| --- | --- | --- |
| [Pillow](https://python-pillow.github.io/) | Reading the photos; ICC colour conversion through its ImageCms module (LittleCMS) | 13.0 |
| [coloraide](https://facelessuser.github.io/coloraide/) | OKLCH tuning, CIEDE2000 differences, and a second WCAG contrast figure to cross-check | 8.17 |
| [wcag-contrast-ratio](https://pypi.org/project/wcag-contrast-ratio/) | WCAG 2.x contrast ratios and the AA pass marks | 0.9 |
| [httpx](https://www.python-httpx.org/) | Downloads from the Wikimedia Commons API | 0.28 or later |
| [Coated FOGRA39L](https://www.color.org/registry/profiles/Coated_Fogra39L_VIGC_300.icc) ICC profile (`Coated_Fogra39L_VIGC_300.icc`, ICC profile registry) | The print condition for CMYK: ISO 12647-2:2004 coated paper, 300% ink limit | n/a |

The profile is downloaded when the scripts run and is not committed.
