# Logo

Concepts for the owner to choose from (issue #1). Not a final logo yet: no clear space, minimum
size, favicon or social card until one is chosen.

- **Round 1** (`concepts.json`, `concepts/`, `views/`, `contrast.md`): four concepts, A to D.
  The owner chose A, which read as a monkey or teddy bear.
- **Round 2** (`round-2/`): A pushed towards an ape (heavier brow, small head, broad shoulders,
  long arms with knuckles down, small low ears) in three steps, A2a to A2c, plus A2d, the medium
  ape with one hand up. Masters are flattened: one plain path each, no masks.
- **Round 3** (`round-3/`): the owner chose A2a's body with A2d's raised arm, a mitten hand that
  waves, and a friendlier face: no brow band, brows that arch up, a rounder face with a smile at
  the bottom. A3a to A3c differ in the expression.
- **Polish** (`polish/`): the owner chose A3c. `a3c-polished` is the same design on a 64-unit
  grid: whole-unit centres and radii, bars with fully round ends (radius half the width), arms
  8 wide and the thumb 4, the arms' outer edges tangent to the shoulders, the mitten's lower end
  concentric with the wrist, 2 units clear between ears and shoulders and between seat and
  knuckles, and the figure placed halfway between its box centre and its ink centroid so it
  sits centred in a square. `a3c-hinted-32` and `a3c-hinted-16` are drawn pixel by pixel for
  favicons and small icons only (thumb merged, ears enlarged, every edge on a pixel).
  `views/before-after.png` compares it with round 3, with the joins enlarged.
- **Legs** (`legs/`): the owner said the polished A3c looked as if its legs were cut off. Two
  options on the same grid, limb widths and radii: folded legs (feet forward) and a framed bust
  (rounded square), each with hinted 32 and 16 px versions, side by side in
  `legs/views/options.png`. Not final.
- **Bust** (`bust/`): the owner chose the framed bust. Its body is unchanged. The figure is moved
  so it is 3 units clear of the frame all round (head, hand and shoulder), and the head leans
  chimpanzee: prominent ears level with the eyes, a narrow eye area over a broader muzzle, and a
  light brow. A bonobo variant adds a centre parting. The 16 px version has a 1 px frame and a
  larger figure. The cover band is shown framed and frameless, with the band's edges cropping the
  bust. All of this is compared with option 2 in `bust/views/refine.png`. Not final.

The owner's direction: a simple geometric ape, the whole ape in form, built from a few bold
shapes, in palette colours, simple enough to print on a t-shirt or sticker, mastered as SVG.

| Path | What |
| --- | --- |
| `concepts.json` | The concepts as data: shapes in a 100 by 100 box, the variants and their token colours, and the limits from the [teardown](../research/logo-teardown.md) |
| `scripts/logo_build.py` | Draws every SVG and view from a round's `concepts.json` and `tokens/tokens.json`, into that round's folder |
| `concepts/<id>/<variant>.svg` | Each concept in five variants: `light` (Indigo), `dark` (Indigo Tint), `mono-black`, `mono-white`, `band` (for the cover's yellow band) |
| `views/` | `contact-sheet.png` (512, 64, 32, 16 px, light and dark), `monochrome.png`, `cover-band.png`, `avatars.png` and `avatars/<id>.png` (460 by 460) |
| `contrast.md` | Every colour pair and its ratio, and each concept's region and colour count |

## Rules

- **Colours only from the tokens, in declared pairs.** The mark on its background, and a detail
  on the mark, need 3:1 (WCAG 2.2, criterion 1.4.11). The build reuses the cover build's
  contrast sum and drawn-colour check, and stops if either fails.
- **At most 3 regions and 2 colours** (teardown rules 1 and 2). Regions are measured from the
  one-colour mark rendered at 512 px, so the count is of what is drawn, not of what is declared.
- **Hand-built from primitives:** circles, ellipses, rectangles, polygons, pie slices and
  capsules (a bar of a given width with round ends between two points); the hinted versions
  from pixel rows. No traced or generated art, and nothing from the reference marks.
- **Masters from round 2 on have no masks.** With `"flatten": true` the build unites the body shapes,
  subtracts the holes and adds back `over` shapes (round 2's brow), using skia-pathops (Skia's PathOps,
  as fontTools and picosvg use it), and writes one plain path. Round 1 keeps its masks, as
  recorded.

## Build

```sh
uv run logo/scripts/logo_build.py                             # round 1
uv run logo/scripts/logo_build.py logo/round-2/concepts.json  # round 2
uv run logo/scripts/logo_build.py logo/round-3/concepts.json  # round 3
uv run logo/scripts/logo_build.py logo/polish/concepts.json   # polish of A3c
uv run logo/scripts/logo_build.py logo/legs/concepts.json     # legs options
uv run logo/scripts/logo_build.py logo/bust/concepts.json     # framed bust, refined
uv run --with pytest --with jinja2==3.1.5 --with pillow==13.0.0 --with skia-pathops==0.8.0.post2 \
  --with fonttools==4.55.3 pytest logo/scripts/test_logo_build.py
```

Rendering uses headless Google Chrome, as the cover build does (set `CHROME` for another
binary). No fonts are needed for the marks.
