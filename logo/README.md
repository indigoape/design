# Logo

The Indigo Ape logo: a chimpanzee bust, one hand raised, in a rounded square. It was chosen by the
owner on PR 6 ([decision 0003](../decisions/0003-logo.md)). The files are in `final/`, and the
sheet is `final/views/sheet.png`.

## Framed or frameless

| Use | Version | File |
| --- | --- | --- |
| Avatar, favicon, app icon, anything under 64 px, a sticker | **Framed** | `final/masters/framed/`, `final/exports/` |
| Cover band, social card, banners, a t-shirt, anything large | **Frameless** | `final/masters/frameless/` |

- **Framed** is the complete mark. The frame keeps the bust whole at small sizes and in a crop to
  a square or a circle.
- **Frameless** is the bust with no frame, cut straight across the bottom. The straight cut always
  sits on an edge, such as the bottom edge of a card. Don't float it with its cut in open space.
  **Open question:** the owner asked for the cover logo to be inset at the top of the band, and
  not span its width. Inset, the frameless cut floats. `covers/same-place-new-key/drafts/logo-inset.png`
  compares the inset frameless bust (on the cover for now) with the inset framed mark.

## Clear space and minimum sizes

- **Clear space:** keep at least 1/16 of the mark's width clear on every side of the framed
  mark (4 units of its 64, the frame's own thickness), and the same round the frameless
  bust except at its straight cut. The exports leave more: about 6 units on the avatar and 5
  on the touch icon.
- **Minimum sizes:**

  | Version | Smallest | Notes |
  | --- | --- | --- |
  | Framed | 16 px | Use `framed-16` from 16 to 23 px and `framed-32` from 24 to 47 px. These are drawn pixel by pixel. Use the master from 48 px. Smallest in print: 8 mm. |
  | Frameless | 64 px | Smallest in print: 20 mm. Below that, use the framed mark. |

## Colours

Only from `tokens/tokens.json`, in these pairs, each at least 3:1 (WCAG 2.2, criterion 1.4.11).
The ratios are in `final/contrast.md`.

| Variant | Mark | Background | Ratio |
| --- | --- | --- | --- |
| `light` | `indigo` | `flag` | 10.74 |
| `dark` | `indigo-tint` | `wet-tarmac` | 7.68 |
| `mono-black` | `pitch` | `flag`, or any light ground | 17.72 |
| `mono-white` | `flag` | `wet-tarmac`, or any dark ground | 15.68 |
| `band` | `indigo` | `double-yellow` | 6.78 |

## Don'ts

- Don't recolour it outside the pairs above. Don't use `indigo` on a dark ground; use
  `indigo-tint` there.
- Don't add outlines, strokes, shadows, gradients or a second colour.
- Don't stretch, slant, rotate or flip it.
- Don't move the hand outside the frame, and don't change the gaps between the figure and the
  frame.
- Don't crop the framed mark, and don't put a frame round the frameless bust.
- Don't scale the master below 48 px; use the hinted versions.
- Don't set it on a photo or a pattern where the mark falls below 3:1.

## Licence

No licence has been set. The repo has no licence file, so the owner keeps all rights to the logo
until the owner chooses one. The fonts' OFL doesn't cover it.

## Files

| Path | What |
| --- | --- |
| `final/concepts.json` | The final marks as data: `framed`, `frameless` and the hinted `framed-32` and `framed-16` |
| `final/masters/<id>/<variant>.svg` | One plain path each, no masks, with a viewBox and title: `light`, `dark`, `mono-black`, `mono-white` and `band` |
| `final/exports/` | `favicon.ico` (16 and 32 from the hinted grids, 48 from the master), `favicon.svg` (switches to Indigo Tint in dark mode), `apple-touch-icon.png` (180), `github-avatar.png` (500, framed), `social-card.png` and `.svg` (1280 by 640, frameless with the INDIGO APE wordmark outlined in the cover's type) |
| `final/views/sheet.png` | The masters on light and dark, every export, and the rebuilt cover |
| `scripts/logo_build.py` | Draws every SVG, export and view from a `concepts.json` and `tokens/tokens.json` |

The cover of *Same place, new key* uses the frameless `band` master
(`covers/same-place-new-key/cover.json`, under `logo`).

## How it got here

All the rounds below are kept as history. Each folder has its own `concepts.json`, `concepts/`,
`views/` and `contrast.md`.

- **Round 1** (`concepts.json`, `concepts/`, `views/`, `contrast.md`): four concepts, A to D.
  The owner chose A, which read as a monkey or teddy bear.
- **Round 2** (`round-2/`): A pushed towards an ape (heavier brow, small head, broad shoulders,
  long arms with knuckles down, small low ears) in three steps, A2a to A2c, plus A2d, the medium
  ape with one hand up. Masters are flattened: one plain path each, no masks.
- **Round 3** (`round-3/`): the owner chose A2a's body with A2d's raised arm, a mitten hand that
  waves, and a friendlier face: no brow band, brows that arch up, a rounder face with a smile at
  the bottom. A3a to A3c differ in the expression.
- **Polish** (`polish/`): the owner chose A3c. `a3c-polished` is the same design on a 64-unit
  grid: whole-unit centres and radii, bars with fully round ends, arms 8 wide and the thumb 4,
  and tangent joins. `a3c-hinted-32` and `a3c-hinted-16` are drawn pixel by pixel.
  `views/before-after.png` compares it with round 3.
- **Legs** (`legs/`): the owner said the polished A3c looked as if its legs were cut off. Two
  options: folded legs and a framed bust, compared in `legs/views/options.png`.
- **Bust** (`bust/`): the owner chose the framed bust. Its body is unchanged. The figure is 3
  units clear of the frame all round. The head leans chimpanzee: prominent ears level with the
  eyes, a narrow eye area over a broader muzzle, and a light brow. A bonobo variant adds a centre
  parting. Everything is compared with option 2 in `bust/views/refine.png`. The owner chose
  `bust-chimp`, which is marked final there.
- **Final** (`final/`): `bust-chimp` with the eye area slightly smaller (rx 5 to 4) and smaller
  face holes at 32 px. Nothing else changed.

## Rules the build keeps

- **Colours only from the tokens, in declared pairs**, at 3:1. The build reuses the cover build's
  contrast sum and drawn-colour check, and stops if either fails.
- **At most 3 regions and 1 colour** (teardown rules 1 and 2, in
  [research/logo-teardown.md](../research/logo-teardown.md)). Regions are measured from the
  one-colour mark rendered at 512 px.
- **Hand-built from primitives:** circles, ellipses, rectangles, polygons, pie slices, capsules
  and a frame ring; the hinted versions from pixel rows. No traced or generated art.
- **No masks.** With `"flatten": true` the build unites the body shapes, subtracts the holes,
  adds back `over` shapes and cuts to `clip` shapes with skia-pathops. It writes one plain path.
  Round 1 keeps its masks, as recorded.

## Build

```sh
uv run covers/scripts/fetch_fonts.py "$FONTS"                          # once: the cover type, outside the repo
uv run logo/scripts/logo_build.py logo/final/concepts.json "$FONTS"   # masters, exports, sheet
uv run covers/scripts/build.py covers/same-place-new-key "$FONTS"     # the cover, with the frameless logo
uv run logo/scripts/logo_build.py logo/final/concepts.json "$FONTS"   # again, so the sheet shows the new cover
uv run --with pytest --with jinja2==3.1.5 --with pillow==13.0.0 --with skia-pathops==0.8.0.post2 \
  --with fonttools==4.55.3 --with uharfbuzz==0.57.0 pytest logo/scripts/test_logo_build.py
```

Earlier rounds build the same way: `uv run logo/scripts/logo_build.py logo/<round>/concepts.json`,
with no fonts (round 1 is `logo/concepts.json`). Rendering uses headless Google Chrome, as the
cover build does. Set `CHROME` to use another binary.
