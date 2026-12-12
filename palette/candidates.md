# Palette candidates: colours sampled from Liverpool

Part of [issue #1](https://github.com/indigoape/design/issues/1) (step 2, the colour scheme).
These are **candidates for the owner to choose from**, not a final palette. No design tokens
exist yet; they follow the choice.

![Swatches: raw samples, tuned colours, dark-mode tints, neutral ramp and three options](candidates.svg)

## What to decide

The choice is made in decision record 0001 (`decisions/0001-brand-palette.md`, proposed in its
own pull request), which has a larger preview of each option. It comes down to:

1. Which option (1, 2 or 3 below), or a mix.
2. If option 1: which primary. **Mersey** (grey-green, as the issue says), **Liver Patina** (the
   same hue family, more vivid) or **Mersey Slate** (what most photos of the river show). The
   owner's stated preference is Liver Patina, once Double Yellow passed on it. It was darkened
   for that on 2026-12-12: see [Tuning steps](#tuning-steps).

## Method

1. **Photos.** Openly licensed photos from Wikimedia Commons, listed under
   [Sources](#sources). No photo is in this repo. Each is pinned in
   [`scripts/photos.json`](scripts/photos.json) by the SHA-1 of the original file on Commons,
   and by the width, height and SHA-256 of the rendition sampled. The scripts stop if any of
   these has changed.
2. **Sampling.** Each photo's 1280 px Commons rendition (the original where it is smaller) was
   converted to sRGB, honouring any embedded colour profile, with Pillow 13.0. A box was picked
   by hand on each surface. The raw value is the median of each channel over the box, rounded
   to a whole number. For thin road lines and for the bird against the sky, only pixels in a
   stated hue and saturation range were kept.
3. **Tuning.** In OKLCH with coloraide 8.17: keep the sampled hue, raise the chroma that haze
   and shade take out of a photo, and set the lightness for the job. Colours that could be a
   primary or an accent are set dark enough to pass AA as text on the light background and
   behind near-white text. Each has a lighter **tint** for dark mode. **Double Yellow is the
   exception:** it stays light, so it is a fill with Pitch text on it, not a text colour, and it
   has no tint (it is the same in both modes). One colour, Liver Patina, was tuned again later:
   see [Tuning steps](#tuning-steps).
4. **Print.** CMYK by ICC conversion, not a formula: Pillow ImageCms (LittleCMS), sRGB to
   **Coated FOGRA39L**
   ([`Coated_Fogra39L_VIGC_300.icc`](https://www.color.org/registry/profiles/Coated_Fogra39L_VIGC_300.icc)
   from the ICC profile registry; ISO 12647-2:2004 coated paper, 300% ink limit), relative
   colorimetric intent, without black point compensation. A flat colour should print as near
   its screen value as the press can get. Each CMYK value is then read back through the same
   profile, to see what it looks like on paper. Twelve of the seventeen values come back within
   a CIEDE2000 difference of 0.56 of the screen colour. Five do not: Dock Red and Indigo are
   outside the print gamut, and three dark neutrals are listed with them under
   [Print differences of 1 or more](#print-differences-of-1-or-more). `build.py` stops if any
   other colour is 1 or more away. The four-colour values are for solid areas. **Text is set in
   black ink only** (the "As text in print" column): Pitch is 0 0 0 100, and the two greys used
   for text are the black tints nearest in lightness. These are starting values: ask the
   printer for a proof.
5. **Contrast.** WCAG 2.x contrast ratio from the `wcag-contrast-ratio` library (0.9), with
   every ratio cross-checked against coloraide's `wcag21` method. AA needs 4.5:1 for normal text
   and 3:1 for large text (18 pt, or 14 pt bold). The borders of controls, focus marks and
   graphics that carry meaning also need 3:1, so "pass" for large text below also means "pass"
   for those.

The scripts are in [`scripts/`](scripts/README.md), with how to run them again.

## What the photos showed

- **Liver Birds are green, not copper.** Both photos show verdigris, a grey-teal patina
  (`#799391` over the whole bird). No bare copper shows. **Liver Patina** is sampled from the
  birds.
- **Liver Copper is replaced by Sandstone** (the owner, 2026-12-11). Its evidence was the weakest
  here: a photo of pure copper that is not from Liverpool (P8), standing in for a colour the
  birds no longer show. Its values are kept in the tables, marked "replaced".
- **Sandstone depends on the light.** The Anglican Cathedral is built of pinkish-red sandstone
  from Woolton. It reads light pinkish tan in full sun (`#D3AD86`, P20), red-brown in low sun
  (`#8A6457`, P21) and dark brown in shade or under cloud at two other red sandstone churches
  (`#423836`, P22; `#57423B`, P23). **Sandstone** follows the low-sun cathedral sample. Its
  dark-mode tint (`#D6AA87`) lands almost on the cathedral in full sun.
- **The Mersey is rarely grey-green.** Of nine samples, two read grey-green to grey-teal (both
  from P12), five read slate blue-grey (the river reflecting the sky) and two read silt taupe
  (close to the bank). **Mersey** follows the issue and P12; **Mersey Slate** follows the
  majority.
- **Road yellow is worn.** The one clear pair of lines (P5) reads amber (`#D59B45`). The tuned
  yellow is brighter and a little less orange, closer to fresh paint.
- **Paving is warm grey**, but none of the photos is confirmed York stone. P1 to P3 show newer
  paving. The old flags in P4 look most like York stone and read a cooler grey (`#8A8B88`).
- **Dock columns depend on the light:** orange-red in sun (`#B94526`, `#902A15` in P9), dull
  maroon in overcast distance (`#632C38`, P10). The tuned red follows the sunlit hue.
- **Indigo** has no photo. Its source is the CSS named colour `indigo`, `#4B0082`
  ([CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/#named-colors)). The tuned value
  is moved from purple towards blue-violet (OKLCH hue 302 to 285) and lightened a little.
  Indigo dye is bluer still (`#00416A` in Wikipedia's
  [Indigo](https://en.wikipedia.org/wiki/Indigo_(color)) article), if a blue reading is wanted.

## Candidates

"Raw sample" is the one sample used as the starting point (the chip in the swatch file); all
samples are listed under [Sources](#sources).

| Name | From | Raw sample | Tuned hex | RGB | CMYK (C M Y K) | Dark-mode tint |
| --- | --- | --- | --- | --- | --- | --- |
| York Stone | Pavement | `#9D9489` | `#ABA498` | 171, 164, 152 | 28 25 33 18 | n/a |
| Tarmac | Road | `#5E5C5B` | `#4B4745` | 75, 71, 69 | 42 39 38 73 | n/a |
| Double Yellow | Road markings | `#D59B45` | `#F8BD2C` | 248, 189, 44 | 1 28 91 2 | same |
| Sandstone | Anglican Cathedral | `#8A6457` | `#925742` | 146, 87, 66 | 9 60 65 47 | `#D6AA87` |
| Liver Patina | Liver Birds | `#799391` | `#185B58` | 24, 91, 88 | 80 14 44 59 | `#81C6C1` |
| Mersey | River, grey-green | `#7A8280` | `#34544E` | 52, 84, 78 | 67 21 46 65 | `#93BBB2` |
| Mersey Slate | River, slate | `#607180` | `#38526D` | 56, 82, 109 | 74 45 15 52 | `#9AB8D7` |
| Dock Red | Albert Dock columns | `#B94526` | `#AF2E13` | 175, 46, 19 | 0 91 100 29 | `#F18A74` |
| Indigo | CSS `indigo` | `#4B0082` | `#3A2786` | 58, 39, 134 | 98 100 0 5 | `#AAA8EE` |
| Liver Copper (replaced by Sandstone: the owner, 2026-12-11) | Copper metal, not Liverpool | `#9D6F5B` | `#9E552F` | 158, 85, 47 | 2 65 84 43 | `#E29F7A` |

Near neighbours: Liver Patina and Mersey are the same hue family, and so are Sandstone, Dock Red
and Liver Copper. Use one of each family as a main colour, not two. Sandstone and Dock Red are
also alike in lightness (1.14:1 against each other) and close in hue (OKLCH hue 40 and 33), so
mostly it is how vivid Dock Red is that tells them apart. Since Liver Patina was darkened, the
same is true of Liver Patina and Mersey: see below.

### Tuning steps

One colour was tuned again after the first pass. The raw sample is unchanged.

**Liver Patina was darkened on 2026-12-12.** Double Yellow on it was 3.41, large text only. The
owner asked for that to be fixed before choosing Liver Patina as a primary. Only the OKLCH
lightness was lowered, in steps of 0.01. On that grid 0.43 is the lightest value where Double
Yellow passes as normal text, so it is the smallest darkening. (Between steps, 0.435 would pass
at 4.53; the whole step keeps a little more margin.) Chroma (0.065) and hue (190) are
unchanged. `build.py` stops if the final value is not the lightest step that passes.

| Step | OKLCH lightness | Hex | Double Yellow on it | On Flag |
| --- | --- | --- | --- | --- |
| First tuning | 0.50 | `#306F6B` | 3.41 (fail/pass) | 5.40 (pass/pass) |
| One step lighter than the final value | 0.44 | `#1C5E5A` | 4.40 (fail/pass) | 6.97 (pass/pass) |
| Final value | 0.43 | `#185B58` | 4.60 (pass/pass) | 7.28 (pass/pass) |

What the step changes:

- **The margin is small.** 4.60 is 0.10 over the 4.5 needed. Liver Patina cannot be lightened
  again without losing yellow text on it.
- **It is now almost as dark as Mersey.** Measured from the hex values, Liver Patina is OKLCH
  lightness 0.430 and Mersey 0.419 (before the step the gap was 0.080). Their contrast against
  each other is 1.06:1 and their CIEDE2000 difference is 5.9 (it was 10.1). What still tells
  them apart is colour: Liver Patina has chroma 0.065 against Mersey's 0.039, and its hue is 9°
  further towards blue. Liver Patina is now a more vivid Mersey, not a brighter one.
- **The tint is unchanged** (`#81C6C1`, 8.67 on Wet Tarmac), so dark mode is as before. Double
  Yellow on the tint is 1.14, as on every primary's tint (1.14 to 1.43): in dark mode a button
  in the tint takes Pitch text.
- **It prints.** The new value is CMYK 80 14 44 59, which reads back within a CIEDE2000
  difference of 0.36 of the screen colour.

### Neutral ramp

Nine neutrals to choose from. The light end takes the stone hue, the dark end the tarmac hue.
York Stone and Tarmac are the sampled ones; the rest are derived from them. The
[teardown](../research/teardown.md) recommends 4 to 5 neutrals: a five-neutral core that covers
both modes is Flag, Kerb, Grit, Wet Tarmac and Pitch.

| Name | Hex | RGB | CMYK (C M Y K) | As text in print | Job |
| --- | --- | --- | --- | --- | --- |
| Flag | `#F9F6F2` | 249, 246, 242 | 3 3 6 0 | n/a | Light-mode background; text in dark mode |
| Chalk | `#F0ECE5` | 240, 236, 229 | 7 7 11 0 | n/a | Near-white text; text on dark colours |
| Kerb | `#D6D0C7` | 214, 208, 199 | 19 16 22 1 | n/a | Decorative rules in light mode; secondary text in dark mode |
| York Stone | `#ABA498` | 171, 164, 152 | 28 25 33 18 | n/a | Decoration; secondary text in dark mode |
| Grit | `#736D69` | 115, 109, 105 | 34 32 34 51 | 0 0 0 72 | Muted text in light mode; borders that carry meaning |
| Tarmac | `#4B4745` | 75, 71, 69 | 42 39 38 73 | 0 0 0 88 | Secondary text in light mode; dark surfaces |
| Sett | `#403C3B` | 64, 60, 59 | 44 42 40 80 | n/a | Decorative rules in dark mode only |
| Wet Tarmac | `#201C1B` | 32, 28, 27 | 64 66 54 99 | n/a | Dark-mode background |
| Pitch | `#120F0D` | 18, 15, 13 | 71 68 56 100 | 0 0 0 100 | Near-black text |

"Flag" is a flagstone, as in Exchange Flags. A "sett" is a paving block, as at the Albert Dock.

### Print differences of 1 or more

"On paper" is the CMYK value read back through the print profile: the nearest colour the press
can print, shown as a screen colour. Every colour and neutral not in this table is within 0.56.

| Name | Screen | CMYK (C M Y K) | On paper, as a screen colour | CIEDE2000 | Why |
| --- | --- | --- | --- | --- | --- |
| Dock Red | `#AF2E13` | 0 91 100 29 | `#B33321` | 2.72 | Outside the print gamut |
| Indigo | `#3A2786` | 98 100 0 5 | `#3C3181` | 3.17 | Outside the print gamut |
| Sett | `#403C3B` | 44 42 40 80 | `#3F3C3A` | 1.04 | Inside the gamut: the difference comes from rounding CMYK to whole percentages |
| Wet Tarmac | `#201C1B` | 64 66 54 99 | `#211F1E` | 1.62 | At the edge of the gamut: close to the darkest the press prints |
| Pitch | `#120F0D` | 71 68 56 100 | `#1F1D1D` | 4.10 | Darker than the darkest the press prints |

What this means:

- **Indigo and Dock Red cannot be printed exactly on coated paper.** Each prints a little
  lighter and less vivid than on screen. A difference of about 3 is small: it shows when the
  two are side by side, not on its own. LittleCMS's own gamut check marks the same two colours.
- **Pitch as a solid area prints as the press's darkest black** (`#1F1D1D`), with 295% ink.
  Wet Tarmac needs 283%. Both are under the profile's 300% limit, but they are heavy: ask the
  printer. Text is not affected, because text is black ink only.
- **This corrects an earlier version of this doc**, which said every colour was inside the
  print gamut. That check converted with black point compensation in both directions, and the
  two cancel out, so it could not see a difference. The CMYK values then were also 2 to 3 away
  from the screen colours on paper, for every dark colour. The values in the tables above are
  the corrected ones.

## Contrast

Each cell is the ratio, then AA for normal text / large text. Light mode is Pitch text on a Flag
background. Dark mode is light text on a Wet Tarmac background: Flag in the five-neutral core
(15.68), or Chalk if the whole ramp is kept (14.34).

**Chalk is outside the five-neutral core.** The "Chalk text on it" column applies only if Chalk
is kept. In the core, Flag is the light text. A contrast ratio is the same either way round, so
Flag text on a colour has the ratio in that colour's "On Flag" column: 7.72 on Mersey, 7.51 on
Mersey Slate, 7.28 on Liver Patina, 5.32 on Sandstone, 6.05 on Dock Red and 10.74 on Indigo.

### Each colour

| Colour | Hex | On Flag (light mode) | On Wet Tarmac (dark mode) | Pitch text on it | Chalk text on it |
| --- | --- | --- | --- | --- | --- |
| York Stone | `#ABA498` | 2.29 (fail/fail) | 6.83 (pass/pass) | 7.72 (pass/pass) | 2.10 (fail/fail) |
| Tarmac | `#4B4745` | 8.53 (pass/pass) | 1.84 (fail/fail) | 2.08 (fail/fail) | 7.80 (pass/pass) |
| Double Yellow | `#F8BD2C` | 1.58 (fail/fail) | 9.90 (pass/pass) | 11.19 (pass/pass) | 1.45 (fail/fail) |
| Sandstone | `#925742` | 5.32 (pass/pass) | 2.95 (fail/fail) | 3.33 (fail/pass) | 4.87 (pass/pass) |
| Liver Patina | `#185B58` | 7.28 (pass/pass) | 2.15 (fail/fail) | 2.43 (fail/fail) | 6.66 (pass/pass) |
| Mersey | `#34544E` | 7.72 (pass/pass) | 2.03 (fail/fail) | 2.29 (fail/fail) | 7.07 (pass/pass) |
| Mersey Slate | `#38526D` | 7.51 (pass/pass) | 2.09 (fail/fail) | 2.36 (fail/fail) | 6.87 (pass/pass) |
| Dock Red | `#AF2E13` | 6.05 (pass/pass) | 2.59 (fail/fail) | 2.93 (fail/fail) | 5.53 (pass/pass) |
| Indigo | `#3A2786` | 10.74 (pass/pass) | 1.46 (fail/fail) | 1.65 (fail/fail) | 9.83 (pass/pass) |
| Liver Copper | `#9E552F` | 5.14 (pass/pass) | 3.05 (fail/pass) | 3.45 (fail/pass) | 4.70 (pass/pass) |
| Sandstone tint | `#D6AA87` | 1.96 (fail/fail) | 8.01 (pass/pass) | 9.05 (pass/pass) | 1.79 (fail/fail) |
| Liver Patina tint | `#81C6C1` | 1.81 (fail/fail) | 8.67 (pass/pass) | 9.80 (pass/pass) | 1.65 (fail/fail) |
| Mersey tint | `#93BBB2` | 1.95 (fail/fail) | 8.04 (pass/pass) | 9.08 (pass/pass) | 1.78 (fail/fail) |
| Mersey Slate tint | `#9AB8D7` | 1.91 (fail/fail) | 8.21 (pass/pass) | 9.28 (pass/pass) | 1.75 (fail/fail) |
| Dock Red tint | `#F18A74` | 2.26 (fail/fail) | 6.94 (pass/pass) | 7.84 (pass/pass) | 2.07 (fail/fail) |
| Indigo tint | `#AAA8EE` | 2.04 (fail/fail) | 7.68 (pass/pass) | 8.68 (pass/pass) | 1.87 (fail/fail) |
| Liver Copper tint | `#E29F7A` | 2.06 (fail/fail) | 7.62 (pass/pass) | 8.61 (pass/pass) | 1.88 (fail/fail) |

### Neutrals

| Pair | Ratio (AA normal/large) |
| --- | --- |
| Pitch on Flag (light-mode body text) | 17.72 (pass/pass) |
| Chalk on Wet Tarmac (dark-mode body text) | 14.34 (pass/pass) |
| Flag on Wet Tarmac (dark-mode body text, five-neutral set) | 15.68 (pass/pass) |
| Tarmac on Flag (light-mode secondary text) | 8.53 (pass/pass) |
| Grit on Flag (light-mode muted text; borders that carry meaning) | 4.73 (pass/pass) |
| Grit on Wet Tarmac (dark-mode borders that carry meaning) | 3.31 (fail/pass) |
| York Stone on Flag | 2.29 (fail/fail) |
| York Stone on Wet Tarmac (dark-mode secondary text) | 6.83 (pass/pass) |
| Kerb on Flag (light-mode decorative rule) | 1.42 (fail/fail) |
| Kerb on Wet Tarmac (dark-mode secondary text, five-neutral set) | 11.02 (pass/pass) |
| Sett on Wet Tarmac (dark-mode decorative rule) | 1.55 (fail/fail) |
| Pitch on Kerb | 12.46 (pass/pass) |
| Pitch on York Stone | 7.72 (pass/pass) |
| Pitch on Grit | 3.75 (fail/pass) |
| Chalk on Grit | 4.33 (fail/pass) |
| Chalk on Tarmac | 7.80 (pass/pass) |

### Colour on colour, as used in the options

| Pair | Ratio (AA normal/large) |
| --- | --- |
| Double Yellow on Mersey | 4.88 (pass/pass) |
| Double Yellow on Mersey Slate | 4.74 (pass/pass) |
| Double Yellow on Liver Patina | 4.60 (pass/pass) |
| Double Yellow on Indigo | 6.78 (pass/pass) |
| Double Yellow on Dock Red | 3.82 (fail/pass) |
| Double Yellow on Tarmac | 5.38 (pass/pass) |
| Double Yellow on Mersey tint (dark mode) | 1.23 (fail/fail) |
| Double Yellow on Mersey Slate tint (dark mode) | 1.21 (fail/fail) |
| Double Yellow on Liver Patina tint (dark mode) | 1.14 (fail/fail) |
| Double Yellow on Dock Red tint (dark mode) | 1.43 (fail/fail) |
| Pitch on Double Yellow | 11.19 (pass/pass) |
| Sandstone on Indigo | 2.02 (fail/fail) |
| Sandstone tint on Indigo (a dark-mode value on a light-mode one) | 5.49 (pass/pass) |
| Sandstone tint on Indigo tint (dark mode) | 1.04 (fail/fail) |
| Sandstone against Dock Red (told apart by colour only) | 1.14 (fail/fail) |
| Liver Patina against Mersey (near neighbours) | 1.06 (fail/fail) |
| Liver Copper on Indigo (replaced) | 2.09 (fail/fail) |
| Liver Copper tint on Indigo (replaced) | 5.22 (pass/pass) |

### Problems found

- **Double Yellow cannot be text, a link or a thin line on a light background** (1.58), and
  cannot carry near-white text (1.45). It works as a fill with Pitch text (11.19) and on dark
  colours. At 1.58 it is also under the 3:1 that buttons and icons need, so on Flag a yellow
  control needs a dark outline or a dark label.
- **No deep colour passes as normal text on the dark background** (1.46 to 3.05; Indigo is
  worst). Only Liver Copper (3.05) reaches the 3:1 for large text and non-text; Sandstone (2.95)
  just misses it. Dark mode must use the tints, which all pass (6.94 to 8.67). The tints all
  fail on Flag, so they are for dark mode only.
- **Kerb fails 3:1 on Flag** (1.42), and so does Sett on Wet Tarmac (1.55). On those
  backgrounds both are for decoration only: rules and dividers that carry no meaning. A border
  that carries meaning (an input, a focus ring, a chart axis) uses **Grit**, which passes 3:1
  in both modes (4.73 on Flag, 3.31 on Wet Tarmac). Kerb does pass as text on Wet Tarmac
  (11.02), where the five-neutral core uses it for secondary text.
- **Grit is a poor background for text:** Chalk on Grit is 4.33 and Pitch on Grit is 3.75, both
  large-text only. Flag on Grit passes (4.73), by a small margin.
- **Deep colours need light text, not Pitch.** Sandstone passes by a small margin: 5.32 with
  Flag text (the five-neutral core), 4.87 with Chalk. Do not lighten it.
- **York Stone fails on Flag** (2.29): decoration only in light mode. Use Grit for muted text.
- **Grit on Wet Tarmac** (3.31) is not for normal text. For secondary text in dark mode use
  Kerb (the five-neutral core) or York Stone.
- **Double Yellow on Dock Red** (3.82) is large-text only, which limits option 3. **Double
  Yellow on Liver Patina** was too (3.41) until Liver Patina was darkened. It is now 4.60, with
  little to spare: see [Tuning steps](#tuning-steps).
- **In dark mode Double Yellow cannot be text on a primary's tint** (1.14 to 1.43). A button in
  a tint takes Pitch text.
- **Sandstone on Indigo fails** (2.02), either way round. The Sandstone tint passes on Indigo
  (5.49), but that puts a dark-mode value on a light-mode one. In dark mode Indigo is its tint,
  and the Sandstone tint on the Indigo tint is 1.04. So in option 2 the accent cannot sit on
  the primary in either mode.

Sandstone in one place: it passes as text on Flag (5.32) and behind light text (5.32 with Flag,
4.87 with Chalk). It fails as text on Indigo (2.02) and on Wet Tarmac (2.95), and Pitch text on
it is large-text only (3.33). Its tint passes on Wet Tarmac (8.01) and carries Pitch text
(9.05).

## Options

All three use the same neutrals and the same shape: one primary, one accent. The
[teardown](../research/teardown.md) recommends 1 primary, at most 1 accent, 2 to 3 supporting
colours, 4 to 5 neutrals and 7 to 11 named values in all. Decision record 0001 counts each
option against that. The mock cards in the swatch file use only the five-neutral core, with
Flag as the light text on dark fills.

### Option 1 (recommended): Mersey with Double Yellow

Indigo is a **small accent**: the mark only.

| Role | Light mode | Dark mode |
| --- | --- | --- |
| Primary (headings, links, buttons) | Mersey `#34544E` | Mersey tint `#93BBB2` |
| Accent (fills and highlights) | Double Yellow `#F8BD2C` | Double Yellow `#F8BD2C` |
| The mark | Indigo `#3A2786` | Indigo tint `#AAA8EE` |
| Error and warning | Dock Red `#AF2E13` | Dock Red tint `#F18A74` |

Why this one first:

- **It reads well.** The first uses are a book cover and a book website. Mersey is the quietest
  deep colour, so long pages stay calm, and of the deep colours only Indigo has more contrast
  (Mersey: 7.72 on Flag, and the same behind Flag text).
- **One loud colour.** Double Yellow is the only bright colour, so a cover or a button stands
  out. Yellow on Mersey passes AA (4.88).
- **Red stays free** for errors and warnings, where readers expect it.
- **The name is still there.** Indigo appears in the mark and nowhere else, so it stays
  distinctive.

Cost: Mersey is muted. The primary can be Liver Patina (`#185B58`, tint `#81C6C1`) or Mersey
Slate (`#38526D`, tint `#9AB8D7`) instead; the roles do not change. Yellow text passes on all
three: 4.88 on Mersey, 4.74 on Mersey Slate and 4.60 on Liver Patina. Decision record 0001
says which primary is recommended; the swatch file draws option 1 with Mersey.

### Option 2: Indigo with Sandstone

Indigo is the **primary**.

| Role | Light mode | Dark mode |
| --- | --- | --- |
| Primary | Indigo `#3A2786` | Indigo tint `#AAA8EE` |
| Accent | Sandstone `#925742` | Sandstone tint `#D6AA87` |
| Error and warning | Dock Red `#AF2E13` | Dock Red tint `#F18A74` |

For: the name and the colour match; indigo is cool and sandstone is warm, so they set each other
off; the accent is sampled from the Anglican Cathedral; Indigo has the highest contrast of any
deep colour in light mode. Against: the primary itself is not sampled from Liverpool; Sandstone is
close to the error red in hue and lightness; Sandstone on Indigo fails (2.02), and so do their
tints on each other in dark mode (1.04), so the accent cannot sit on the primary in either
mode; and Sandstone is a quiet accent, so nothing in this option is loud.

### Option 3: Dock Red with Double Yellow

**No indigo.**

| Role | Light mode | Dark mode |
| --- | --- | --- |
| Primary | Dock Red `#AF2E13` | Dock Red tint `#F18A74` |
| Accent | Double Yellow `#F8BD2C` | Double Yellow `#F8BD2C` |
| Second colour, where one is needed | Mersey Slate `#38526D` | Mersey Slate tint `#9AB8D7` |

For: the boldest and the most plainly Liverpool (dock columns, road lines). Against: a red
primary leaves no clear colour for errors; red and yellow together are loud for long reading;
yellow on red is large-text only (3.82); red in Liverpool also reads as a football colour.

## Sources

Photos were found and downloaded on 2026-12-11. Sampling boxes are in pixels of the sampled
rendition.

The stone of the three sandstone buildings is as Wikipedia gives it:
[Liverpool Cathedral](https://en.wikipedia.org/wiki/Liverpool_Cathedral) (pinkish-red sandstone
from Woolton), [St Peter's Church, Woolton](https://en.wikipedia.org/wiki/St_Peter%27s_Church,_Woolton,_Liverpool)
(red sandstone) and
[Church of All Hallows, Allerton](https://en.wikipedia.org/wiki/Church_of_All_Hallows,_Allerton)
(red sandstone outside).

| Ref | Photo (Wikimedia Commons) | Author | Licence |
| --- | --- | --- | --- |
| P1 | [Castle Street, Liverpool - geograph.org.uk - 5725057](https://commons.wikimedia.org/wiki/File:Castle_Street,_Liverpool_-_geograph.org.uk_-_5725057.jpg) | Jonathan Hutchins | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) |
| P2 | [Lower Castle Street - geograph.org.uk - 5734194](https://commons.wikimedia.org/wiki/File:Lower_Castle_Street_-_geograph.org.uk_-_5734194.jpg) | Jonathan Hutchins | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) |
| P3 | [Exchange Flags 2021](https://commons.wikimedia.org/wiki/File:Exchange_Flags_2021.jpg) | Rodhullandemu | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| P4 | [Cycle contraflow Liverpool](https://commons.wikimedia.org/wiki/File:Cycle_contraflow_Liverpool.jpg) | Man vyi | Public domain |
| P5 | [Two feral pigeons on a pavement beside a road, Liverpool](https://commons.wikimedia.org/wiki/File:Two_feral_pigeons_on_a_pavement_beside_a_road,_Liverpool.jpg) | Pigeonpedia (pigeonpedia.com) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| P6 | [Bella the Liver Bird](https://commons.wikimedia.org/wiki/File:Bella_the_Liver_Bird.jpg) | Rodhullandemu | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| P7 | [Upper part of Royal Liver Building](https://commons.wikimedia.org/wiki/File:Upper_part_of_Royal_Liver_Building.jpg) | Rodhullandemu | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| P8 | [Cu-Scheibe](https://commons.wikimedia.org/wiki/File:Cu-Scheibe.JPG) (pure copper disc; not Liverpool) | Alchemist-hp (pse-mendelejew.de) | [CC BY-SA 3.0 de](https://creativecommons.org/licenses/by-sa/3.0/de/deed.en) |
| P9 | [Liverpool, Royal Albert Dock column detail - geograph.org.uk - 7768621](https://commons.wikimedia.org/wiki/File:Liverpool,_Royal_Albert_Dock_column_detail_-_geograph.org.uk_-_7768621.jpg) | Michael Garlick | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) |
| P10 | [The Colonnades of the Albert Dock - geograph.org.uk - 7979194](https://commons.wikimedia.org/wiki/File:The_Colonnades_of_the_Albert_Dock_-_geograph.org.uk_-_7979194.jpg) | Bernard Czenkusz | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) |
| P11 | [Warehouse B Royal Albert Dock, Liverpool](https://commons.wikimedia.org/wiki/File:Warehouse_B_Royal_Albert_Dock,_Liverpool.jpg) | Ubahnverleih | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| P12 | [River Mersey Ferry 'The Royal Iris' in Liverpool Outside The Beatles Story Museum (12th May 2016)](https://commons.wikimedia.org/wiki/File:River_Mersey_Ferry_%27The_Royal_Iris%27_in_Liverpool_Outside_The_Beatles_Story_Museum_(12th_May_2016).jpg) | Vintage Fan 5678 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0) |
| P13 | [Mersey ferry 'Royal Iris of the Mersey' leaving Liverpool pierhead - geograph.org.uk - 3095339](https://commons.wikimedia.org/wiki/File:Mersey_ferry_%27Royal_Iris_of_the_Mersey%27_leaving_Liverpool_pierhead_-_geograph.org.uk_-_3095339.jpg) | Richard Hoare | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) |
| P14 | [Borealis (ship, 1997) at Liverpool Cruise Terminal 2](https://commons.wikimedia.org/wiki/File:Borealis_(ship,_1997)_at_Liverpool_Cruise_Terminal_2.jpg) | Rodhullandemu | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| P15 | [Royal Iris River Mersey](https://commons.wikimedia.org/wiki/File:Royal_Iris_River_Mersey.jpg) | ARG_Flickr | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| P16 | [Mersey Ferry - geograph.org.uk - 8195926](https://commons.wikimedia.org/wiki/File:Mersey_Ferry_-_geograph.org.uk_-_8195926.jpg) | Philip Halling | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) |
| P17 | [River Mersey at Birkenhead - geograph.org.uk - 6088091](https://commons.wikimedia.org/wiki/File:River_Mersey_at_Birkenhead_-_geograph.org.uk_-_6088091.jpg) | Anthony O'Neil | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) |
| P18 | [Ferry cross the Mersey - geograph.org.uk - 2166235](https://commons.wikimedia.org/wiki/File:Ferry_cross_the_Mersey_-_geograph.org.uk_-_2166235.jpg) | Steve Daniels | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) |
| P19 | [Pier Head rescue station, River Mersey (geograph 4556105)](https://commons.wikimedia.org/wiki/File:Pier_Head_rescue_station,_River_Mersey_(geograph_4556105).jpg) | El Pollock | [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) |
| P20 | [Tower of Liverpool Anglican Cathedral 2019](https://commons.wikimedia.org/wiki/File:Tower_of_Liverpool_Anglican_Cathedral_2019.jpg) | Rodhullandemu | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| P21 | [Liverpool Anglican Cathedral from 54 St James Street](https://commons.wikimedia.org/wiki/File:Liverpool_Anglican_Cathedral_from_54_St_James_Street.jpg) | Rodhullandemu | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| P22 | [St Peter's Church, Woolton, Liverpool](https://commons.wikimedia.org/wiki/File:St_Peter%27s_Church,_Woolton,_Liverpool.jpg) | James Pye | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| P23 | [All Hallows, Allerton 1](https://commons.wikimedia.org/wiki/File:All_Hallows,_Allerton_1.jpg) | Rodhullandemu | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) |

### Samples

"Filter" keeps only pixels whose HSV hue (degrees) and saturation are in the range given. The
samples marked **start** are the raw values in the Candidates table.

| Candidate | Photo | Surface | Box (x0, y0, x1, y1) | Filter | Pixels | Raw median |
| --- | --- | --- | --- | --- | --- | --- |
| York Stone | P1 | Paving, left foreground (**start**) | 60, 890, 240, 950 | none | 10800 | `#9D9489` |
| York Stone | P1 | Paving, centre | 380, 860, 470, 940 | none | 7200 | `#A6A198` |
| York Stone | P2 | Paving, left | 20, 1420, 200, 1560 | none | 25200 | `#9E968B` |
| York Stone | P3 | Paving, foreground | 450, 845, 950, 875 | none | 15000 | `#9E9C93` |
| York Stone | P4 | Old flags, right | 780, 1100, 880, 1350 | none | 25000 | `#8A8B88` |
| Tarmac | P5 | Dry road (**start**) | 60, 565, 500, 630 | none | 28600 | `#5E5C5B` |
| Tarmac | P5 | Wet, dark patch | 30, 190, 300, 320 | none | 35100 | `#3D3938` |
| Tarmac | P1 | Road, right | 900, 830, 1250, 900 | none | 24500 | `#6B6B68` |
| Tarmac | P4 | Road, left | 60, 1050, 300, 1200 | none | 36000 | `#7A7E82` |
| Double Yellow | P5 | Double yellow lines (**start**) | 0, 420, 1200, 590 | hue 35-55, sat > 0.6 | 7497 | `#D59B45` |
| Double Yellow | P4 | Single line, faded | 520, 1000, 730, 1390 | hue 35-60, sat > 0.3 | 2280 | `#B4A87B` |
| Double Yellow | P2 | Double lines, faded | 700, 1350, 900, 1670 | hue 35-60, sat > 0.3 | 1762 | `#E4CB9B` |
| Sandstone | P21 | Cathedral tower, low sun (**start**) | 503, 290, 545, 500 | none | 8820 | `#8A6457` |
| Sandstone | P20 | Cathedral tower, right buttress, full sun | 745, 900, 825, 1230 | none | 26400 | `#D3AD86` |
| Sandstone | P20 | Cathedral tower, left buttress, full sun | 350, 960, 430, 1280 | none | 25600 | `#C09B77` |
| Sandstone | P20 | Cathedral tower, band above the rose window | 470, 1030, 650, 1070 | none | 7200 | `#D4AF89` |
| Sandstone | P22 | St Peter's, Woolton: porch wall, evening shade | 300, 330, 400, 620 | none | 29000 | `#423836` |
| Sandstone | P23 | All Hallows, Allerton: tower, overcast | 605, 400, 735, 440 | none | 5200 | `#57423B` |
| Liver Patina | P6 | Whole bird (**start**) | 250, 260, 1020, 930 | hue 140-195, sat > 0.12 | 106306 | `#799391` |
| Liver Patina | P6 | Right wing, lit | 740, 430, 940, 500 | none | 14000 | `#788C8E` |
| Liver Patina | P6 | Left wing, shaded | 330, 460, 520, 540 | none | 15200 | `#324A56` |
| Liver Patina | P6 | Neck and breast | 590, 430, 640, 560 | none | 6500 | `#8FB4B5` |
| Liver Patina | P7 | Whole bird, distant | 600, 170, 712, 278 | hue 140-195, sat > 0.12 | 2587 | `#597475` |
| Mersey | P12 | River, near (**start**) | 20, 320, 150, 600 | none | 36400 | `#7A8280` |
| Mersey | P12 | River, far | 30, 200, 1250, 280 | none | 97600 | `#788588` |
| Mersey Slate | P14 | River (**start**) | 100, 500, 1200, 620 | none | 132000 | `#607180` |
| Mersey Slate | P13 | River, evening | 900, 700, 1250, 940 | none | 84000 | `#364459` |
| Mersey Slate | P15 | River, under blue sky | 100, 380, 1200, 500 | none | 132000 | `#749AAD` |
| Mersey Slate | P16 | River, brown with sky reflections | 100, 600, 1200, 840 | none | 264000 | `#656C7C` |
| Mersey Slate | P17 | River, through a window | 420, 450, 880, 800 | none | 161000 | `#7C7E89` |
| (silt, not used) | P18 | River, overcast | 100, 650, 1200, 820 | none | 187000 | `#B2A8A8` |
| (silt, not used) | P19 | River by the landing stage | 300, 590, 900, 670 | none | 48000 | `#A99F91` |
| Dock Red | P9 | Column capital, sunlit (**start**) | 70, 300, 280, 350 | none | 10500 | `#B94526` |
| Dock Red | P9 | Column shaft, sunlit | 30, 450, 220, 800 | none | 66500 | `#902A15` |
| Dock Red | P10 | Column, overcast, distant | 1106, 380, 1134, 450 | none | 1960 | `#632C38` |
| Dock Red | P11 | Column, phone HDR | 1000, 150, 1200, 600 | none | 90000 | `#B11102` |
| Liver Copper (replaced) | P8 | Copper disc, centre (**start**) | 300, 300, 1000, 1000 | none | 490000 | `#9D6F5B` |

## Guesses and limits

- **Paving type.** None of the photos is confirmed York stone; "York Stone" is the warm grey of
  Liverpool city-centre paving. Its start sample is from P1, which is titled Castle Street,
  Liverpool.
- **P2's place.** Its title does not say Liverpool. It is taken to be Lower Castle Street,
  Liverpool, because the same photographer took P1 the day before. It is one of five paving
  samples and not the start sample.
- **Which quarry.** Only the cathedral is confirmed as Woolton stone. P22 and P23 are confirmed
  as red sandstone, not by quarry.
- **Tuning is judgement.** The hue comes from the photo; lightness and chroma were chosen for
  contrast and for how the set looks together. The raw values are here so they can be retuned.
- **A median over mixed water.** P16 is brown water with blue reflections; its median is a
  blue-grey that is neither.
- **Photos are not measurements.** Camera, light and white balance shift every value: the
  cathedral alone ranges from light tan to red-brown. Sampling on site with a grey card would
  be better if a colour matters.
- **Not checked:** colour-blind simulation, WCAG AAA, uncoated paper (the CMYK values are for
  coated stock), and how the colours look on a real cover.
