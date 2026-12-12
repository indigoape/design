---
date: 2026-12-12
decision-makers: the owner
---

# Brand palette: which Liverpool colours lead, and where indigo sits

Status: **Proposed**

## Context and Problem Statement

Indigo Ape needs one palette for everything published under the name. The first uses are the
music-handbook EPUB cover and the book's website
([issue #1](https://github.com/indigoape/design/issues/1)). The issue asks for colours sampled
from Liverpool, with indigo as one candidate: as the primary, as a small accent, or not at all.

The candidate colours are sampled, tuned and measured in
[`palette/candidates.md`](https://github.com/indigoape/design/blob/palette-candidates/palette/candidates.md).
This record chooses how to put them together: **which colour is the primary, which is the
accent, and where does indigo sit?**

No design tokens exist yet. They follow this choice.

![All candidates: raw samples, tuned colours, dark-mode tints, the neutral ramp and the three options](https://raw.githubusercontent.com/indigoape/design/palette-candidates/palette/candidates.svg)

## Decision Drivers

The first four come from the "Recommended pack" in the
[brand teardown](../research/teardown.md).
The last two follow from the issue.

* **Shape:** 1 primary and at most 1 accent.
* **Size:** 7 to 11 named values in all. That is 1 to 2 core colours, 2 to 3 supporting colours,
  4 to 5 neutrals, and 0 to 1 tints (a lighter primary for dark backgrounds, only if the primary
  fails AA there).
* **Contrast:** WCAG 2.2 level AA in light and dark mode. Text needs 4.5:1, large text 3:1
  (criterion 1.4.3). Borders of controls, focus marks and graphics that carry meaning need 3:1
  (criterion 1.4.11).
* **Print and EPUB:** every colour has a CMYK value that prints on coated paper, and the palette
  still works on the EPUB cover, which is the first thing built from it.
* **From Liverpool:** each colour is sampled from a photo of the place, as the issue asks.
* **Comfortable to read at length:** the first uses are a book and its website.

## Considered Options

All three use the same five neutrals (Flag, Kerb, Grit, Wet Tarmac, Pitch) and the same shape:
one primary and one accent. Each preview shows the option's colours with name and hex, then a
mock page in light and dark mode. Apart from the white page, a preview draws only that option's
named values. Secondary text in the mock pages is Grit on Flag in light mode (4.73) and Kerb on
Wet Tarmac in dark mode (11.02).

* **Option 1: Mersey with Double Yellow.** Indigo is a small accent: the mark only. Dock Red is
  kept for errors and warnings.

  ![Option 1: Mersey primary, Double Yellow accent, Indigo mark, Dock Red errors, in light and dark mode](proposals/brand-palette/option-1.svg)

  Two variants keep the same roles and change only the primary.

  * **Variant 1a: Liver Patina as the primary.** The same green family as Mersey, more vivid.
    It was darkened on 2026-12-12 so that Double Yellow passes on it: see
    [the fix to variant 1a](#the-fix-to-variant-1a).

    ![Option 1 with Liver Patina as the primary](proposals/brand-palette/option-1-patina.svg)

  * **Variant 1b: Mersey Slate as the primary.** The slate blue-grey that most photos of the
    river show.

    ![Option 1 with Mersey Slate as the primary](proposals/brand-palette/option-1-slate.svg)

* **Option 2: Indigo with Sandstone.** Indigo is the primary. Dock Red is kept for errors and
  warnings.

  ![Option 2: Indigo primary, Sandstone accent, Dock Red errors, in light and dark mode](proposals/brand-palette/option-2.svg)

* **Option 3: Dock Red with Double Yellow.** No indigo. Mersey Slate is a second colour where
  one is needed. There is no separate error colour.

  ![Option 3: Dock Red primary, Double Yellow accent, Mersey Slate second colour, in light and dark mode](proposals/brand-palette/option-3.svg)

### Named values, counted against the teardown

The count is every value an option needs in both modes, as drawn in its preview. Each part is
marked against the teardown's range for that part, and the total against 7 to 11.

| | Core (1 to 2) | Supporting (2 to 3) | Neutrals (4 to 5) | Tints (0 to 1) | Total (7 to 11) |
| --- | --- | --- | --- | --- | --- |
| Option 1, and variants 1a and 1b | 2, inside: the primary, Double Yellow | 2, inside: Indigo, Dock Red | 5, inside | **3, two over:** the primary's tint, Indigo tint, Dock Red tint | **12, one over** |
| Option 2 | 2, inside: Indigo, Sandstone | **1, one under:** Dock Red | 5, inside | **3, two over:** Indigo tint, Sandstone tint, Dock Red tint | 11, inside (the top) |
| Option 3 | 2, inside: Dock Red, Double Yellow | **1, one under:** Mersey Slate | 5, inside | **2, one over:** Dock Red tint, Mersey Slate tint | 10, inside |

What the count shows:

* **No option fits every part of the range.** All three are over on tints. Option 1 fits every
  other part, and the tints take its total one over. Option 2 is inside the total only because
  it is one under on supporting colours: with a second supporting colour it would be 12, the
  same as option 1. Option 3 is one under on supporting colours too, but would still be inside
  the total with a second one, at 11.
* **Every option needs more tints than the teardown allowed for.** The teardown expected one
  tint, for the primary. But every deep colour fails on the dark background, not only the
  primary (1.46 to 2.95 against Wet Tarmac; 3:1 is the least any use needs). So each deep colour
  that appears in dark mode needs a tint. Double Yellow is the exception: it is the same in both
  modes.
* **Option 1 has one more value than option 2 because it keeps indigo as an extra colour, for
  the mark only.** The Indigo tint is needed only if the mark is drawn in indigo on dark
  backgrounds. If the logo's on-dark version is drawn in Flag instead, option 1 is 11, with 2
  tints. That is a choice for the logo decision.
* **The roles that supporting colours were meant for are not all filled.** The teardown wanted
  them for success and warning. Options 1 and 2 give errors and warnings to Dock Red, so success
  is unsettled. Option 3 has no error colour, so success and warning are unsettled as well as
  errors. Each colour added for a role adds a named value, or two if it needs a tint. In
  options 2 and 3 the first one added would bring the supporting colours inside their range.
  It would take option 2 to 12 named values (13 with a tint) and option 3 to 11 (12 with a
  tint).

## Decision Outcome

**Not decided: the owner chooses in this pull request's review.**

**The owner's stated preference (2026-12-12):** "I like variant 1a but we should fix the 3.5:1
thing first". The "3.5:1 thing" is Double Yellow on Liver Patina, which was 3.41. That is now
fixed, as set out below. This is a preference, not the decision: the status stays Proposed
until the owner approves this pull request.

### The fix to variant 1a

Liver Patina was darkened so that Double Yellow passes on it as normal text. Only the OKLCH
lightness was lowered, to the first 0.01 step that passes. Hue, chroma, the raw sample and the
dark-mode tint are unchanged.

| | Before | After |
| --- | --- | --- |
| Liver Patina | `#306F6B` | `#185B58` |
| OKLCH lightness (chroma 0.065, hue 190) | 0.50 | 0.43 |
| Double Yellow on it | 3.41: large text only | **4.60: passes** |
| On Flag, and Flag text on it | 5.40 | 7.28 |
| CMYK | 73 13 42 47 | 80 14 44 59 |
| On paper, against the screen colour (CIEDE2000) | 0.13 | 0.36 |
| Tint for dark mode, on Wet Tarmac | `#81C6C1`, 8.67 | the same |

One step lighter (0.44, `#1C5E5A`) gives 4.40, which fails. So on the 0.01 grid 0.43 is the
lightest value that passes (the smallest darkening), and the margin is 0.10. Between steps,
0.435 would pass at 4.53; the whole step keeps a little more margin.

What the fix changes about the choice:

* **Liver Patina is no longer the brighter green.** It is now almost as dark as Mersey: OKLCH
  lightness 0.430 against 0.419, measured from the hex values (the gap was 0.080). The two are
  1.06:1 against each other, and their CIEDE2000 difference is 5.9 (it was 10.1).
* **What still tells them apart is colour.** Liver Patina has chroma 0.065 against Mersey's
  0.039, and its hue is 9° further towards blue. It is a more vivid Mersey.
* **Dark mode is as before.** The tint is unchanged. Double Yellow on the tint is 1.14, so a
  dark-mode button takes Pitch text, as in every option.
* **The count is unchanged:** 12 named values.

The preview of variant 1a above is drawn with the new value.

### Recommendation

**Option 1 with Liver Patina as the primary (variant 1a), as darkened.** The evidence supports
the owner's preference. Before the fix I recommended Mersey.

Why option 1, whichever green leads:

1. **The accent can sit on the primary.** Double Yellow passes as text on all three primaries of
   option 1: 4.88 on Mersey, 4.74 on Mersey Slate and now 4.60 on Liver Patina. So yellow text
   or a yellow shape works on a cover. In option 2 the accent on the primary is 2.02 in light
   mode, and in option 3 it is 3.82.
2. **Red stays free for errors**, where readers expect it. Option 2 puts an accent beside the
   error red that is hard to tell from it, and option 3 has no error colour at all.
3. **The name is still in the brand.** Indigo is used in one place, the mark, so it stays
   distinctive.
4. **Both main colours come from Liverpool photos.** In option 2 the primary does not.
5. **Both main colours print.** The primary and the accent of option 1 come back from CMYK
   within 0.40 of the screen colour. The primaries of options 2 and 3, Indigo and Dock Red,
   are outside the print gamut (3.17 and 2.72 away).

Why Liver Patina, now that it is fixed:

1. **It passes every check that Mersey passes.** Double Yellow on it is 4.60 (Mersey 4.88). It
   is 7.28 on Flag (Mersey 7.72). Its tint is 8.67 on Wet Tarmac (Mersey's 8.04). It prints:
   the round trip through Coated FOGRA39L changes it by 0.36 (CIEDE2000), with CMYK 80 14 44 59
   (Mersey: 0.34). The one failure that separated the two is gone.
2. **Its source is firmer.** All five samples, from both photos of the Liver Birds, read this
   green. Mersey's grey-green comes from two of nine river samples, both from one photo.
3. **It answers Mersey's cost.** Mersey is muted and may look grey on a cover. Liver Patina has
   two thirds more chroma (0.065 against 0.039).

What it gives up against Mersey:

* **Margin.** 4.60 is 0.10 over the line; Mersey's 4.88 is 0.38 over. Liver Patina cannot be
  lightened again.
* **Calm.** Mersey is the least vivid of the deep colours (OKLCH chroma, measured from the hex
  values: Mersey 0.039, Mersey Slate 0.055, Liver Patina 0.065, Sandstone 0.085, Indigo 0.150,
  Dock Red 0.170). I ranked it first for that. But that the least vivid is the most comfortable
  was my judgement, not a measurement, and the primary sets headings, links and buttons, not
  body text. I do not think it outweighs the firmer source and the owner's preference.

No pass/fail result separates the two greens. The measured differences that remain are costs
of Liver Patina: a smaller margin for yellow text (0.10 against 0.38), more chroma (0.065
against 0.039) and a hue 9° further towards blue. Against those stand source and taste, and
both point to Liver Patina.

The cost of option 1 is its size: 12 named values, one over the teardown's range. Options 2 and
3 have fewer, but no option fits every part of the range (see the count above). I would accept
12 as a stated step above the range, and look again at the Indigo tint when the logo is decided.

### Questions for the owner

Each has my recommended answer first.

1. **Which option?** Recommended: option 1. Option 2 if the name's colour should lead; option 3
   for the boldest look.
2. **If option 1, which primary?** Recommended: Liver Patina as darkened (variant 1a), which is
   the owner's stated preference. Please look at the new preview first: the fix makes it darker
   than the `#306F6B` that was liked. Mersey if the darker Liver Patina no longer appeals, or if
   a wider margin for yellow text matters more. Mersey Slate if the river should look as most
   photos show it.
3. **If option 1, is 12 named values acceptable?** Recommended: yes for now, and settle the
   Indigo tint with the logo. The other way is to fix the on-dark mark as Flag now, which makes
   it 11.

### Consequences

These follow whichever option is chosen.

* Good, because the tokens can be written: one Design Tokens file with a light and a dark value
  for every role, and `_brand.yml`, SCSS and CSS generated from it. Only the chosen values
  become tokens. The other candidates stay in the candidates doc ([#3](https://github.com/indigoape/design/pull/3)) as evidence.
* Good, because type can be chosen without waiting on colour. Body text is the same in every
  option: Pitch on Flag (17.72) and Flag on Wet Tarmac (15.68).
* Good, because the logo has its colours. The ape's colours come from the palette: in the
  previews the mark is Indigo in options 1 and 2 and Dock Red in option 3. The logo decision
  still sets the four versions (on light, on dark, all black, all white).
* Good, because the templates have their values: the EPUB cover template reads the tokens, and
  the site and slide themes come from the generated `_brand.yml`.
* Bad, because not every role is settled here. In options 1 and 2 Dock Red takes errors and
  warnings, so success is unsettled. In option 3 success and warning are both unsettled, as
  well as errors. The token work has to map these roles to the chosen colours or propose
  another colour, which adds to the count above.
* Bad, because print values are starting points. CMYK is for coated paper (Coated FOGRA39L), and
  text prints in black ink only. A printer's proof is needed before a print run.
* Bad, because a later change of mind costs more once tokens, the logo and the cover use these
  values. A change needs a new record that supersedes this one.

### Confirmation

* The contrast pairs for the chosen option become a check that runs in CI, as the teardown
  recommends. The scripts in [#3](https://github.com/indigoape/design/pull/3) (`palette/scripts/`) already work out every pair.
* `svg.py`, one of those scripts, stops if any label in a preview is under 4.5:1 against the
  fill behind it. All five previews here pass.
* The tokens file is reviewed against this record: each role's light and dark value matches the
  chosen option.

## Pros and Cons of the Options

Ratios are WCAG 2.x contrast ratios. In every option, text on a deep colour is Flag and text on
a tint or on Double Yellow is Pitch.

### All options

* Good, because every deep colour passes AA as text on Flag (5.32 to 10.74), and every tint
  passes on Wet Tarmac (6.94 to 8.67). Double Yellow is the one exception, in light mode: see
  option 1.
* Neutral, because not every colour prints exactly. Each CMYK value was read back through the
  Coated FOGRA39L profile to see what it looks like on paper. Most colours come back within a
  CIEDE2000 difference of 0.56 of the screen colour. **Indigo (3.17) and Dock Red (2.72) are
  outside the print gamut**: each prints a little lighter and less vivid. A difference of about
  3 is small, and shows only side by side. Every option uses at least one of the two; what
  differs is the role it has, which is set out under each option. The darkest neutrals are
  limited too (Pitch 4.10 and Wet Tarmac 1.62 as solid areas), the same in every option.
* Neutral, because the neutrals have fixed jobs. Kerb is decoration only on Flag (1.42), and
  secondary text on Wet Tarmac (11.02), as the previews use it. A border that carries meaning
  uses Grit (4.73 on Flag, 3.31 on Wet Tarmac). Grit is secondary text on Flag, but not normal
  text in dark mode.
* Bad, because no deep colour works on the dark background, so dark mode uses the tints, and
  the tints all fail on Flag (1.81 to 2.26). Each is for one mode only.
* Bad, because the accent cannot be text on the primary in dark mode in any option (1.04 to
  1.43 against the primary's tint). A dark-mode button takes Pitch text.

### Option 1: Mersey with Double Yellow

* Good, because Mersey is the least vivid deep colour and has high contrast: 7.72 on Flag, and
  the same with Flag text on it. Its tint is 8.04 on Wet Tarmac.
* Good, because the accent works on the primary in light mode: Double Yellow on Mersey is 4.88.
* Good, because Double Yellow is the only bright colour, so a cover title or a button stands
  out.
* Good, because Dock Red is free for errors and warnings (6.05 on Flag; its tint 6.94 on Wet
  Tarmac).
* Good, because the primary and the accent are both sampled from Liverpool, and Mersey is the
  grey-green the issue asks for.
* Good, because indigo stays, in the mark. Mersey's hue is 104° from Indigo's (OKLCH, measured
  from the hex values), so the mark stands apart from the headings.
* Good, because the primary and the accent print: Mersey comes back from CMYK within 0.34 and
  Double Yellow within 0.40 (Liver Patina 0.36, Mersey Slate 0.00).
* Bad, because the mark and the error colour do not print exactly: Indigo is 3.17 away and
  Dock Red 2.72. On a printed cover the mark is a little lighter and less vivid than on screen.
* Neutral, because the photos only partly back a grey-green river. Two of nine river samples
  read grey-green, both from one photo. Five read slate blue-grey.
* Bad, because **Double Yellow cannot be text, a link or a thin line on a light background**
  (1.58 on Flag). It is a fill with Pitch text (11.19). On Flag a yellow control also needs a
  dark outline or label, because 1.58 is under the 3:1 for controls.
* Bad, because it needs 12 named values, one over the range. Its tints are two over their
  part of the range (3 against 0 to 1). Its supporting colours are inside theirs.
* Bad, because Mersey is muted. It may look grey on a cover.

**Variant 1a, Liver Patina (as darkened, `#185B58`):**

* Good, because **Double Yellow on Liver Patina is now 4.60** (it was 3.41), so yellow text on
  the primary works at normal sizes.
* Good, because it has the firmest source: all five samples, from both photos of the Liver
  Birds, read this green.
* Good, because it is more vivid than Mersey (chroma 0.065 against 0.039), which answers
  Mersey's cost.
* Good, because its contrast is high: 7.28 on Flag, and the same with Flag text on it. Its tint
  is 8.67 on Wet Tarmac.
* Neutral, because it is now almost as dark as Mersey: OKLCH lightness 0.430 against 0.419, and
  1.06:1 against each other. It differs from Mersey in colour, not in brightness.
* Neutral, because its hue is 95° from Indigo's (Mersey's is 104°), so the mark still stands
  apart.
* Bad, because the margin is small. 4.60 is 0.10 over the line, and one step lighter fails
  (4.40). It cannot be made lighter.
* Bad, because it is not the colour first previewed. The owner liked variant 1a at `#306F6B`;
  the fix makes it darker.

**Variant 1b, Mersey Slate:**

* Good, because it matches most photos of the river (five of nine samples), and the accent still
  works on it: Double Yellow on Mersey Slate is 4.74. It is 7.51 on Flag.
* Bad, because it is close to indigo. Its hue is 35° from Indigo's, so an indigo mark stands
  out less beside slate headings.
* Bad, because it is not the grey-green the issue asks for.

### Option 2: Indigo with Sandstone

* Good, because the name and the main colour match.
* Good, because Indigo has the highest contrast of any deep colour in light mode: 10.74 on Flag.
  Its tint is 7.68 on Wet Tarmac.
* Good, because the accent can be text in light mode, which Double Yellow cannot: Sandstone is
  5.32 on Flag.
* Good, because Sandstone has good evidence: six samples from three red sandstone buildings,
  four of them from the Anglican Cathedral.
* Neutral, because its 11 named values are inside the range, at the top, but its parts are not.
  Its tints are two over (3 against 0 to 1), as in option 1, and its supporting colours are one
  under (1 against 2 to 3).
* Bad, because **Sandstone is 1.14:1 against Dock Red**, and their hues are 7° apart. Lightness
  does not separate the accent from the error colour at all. Only colour does, mostly because
  Dock Red is more vivid. An accent fill beside an error message can be misread, and it may be
  harder still for readers who do not see red well (not checked). Dark mode is the same: 1.15
  between the two tints.
* Bad, because **the accent cannot sit on the primary in either mode**: Sandstone on Indigo is
  2.02, and the Sandstone tint on the Indigo tint is 1.04.
* Bad, because the primary is not from Liverpool. Indigo's source is the CSS named colour, moved
  towards blue.
* Bad, because **the primary is outside the print gamut.** Indigo prints as `#3C3181`, 3.17
  away (CMYK 98 100 0 5), so the main colour of a printed cover differs a little from the
  screen. The error colour, Dock Red, is 2.72 away. Sandstone prints (0.54).
* Bad, because nothing in it is loud. Sandstone is a quiet accent, so a cover has no bright
  colour to use.

### Option 3: Dock Red with Double Yellow

* Good, because it is the boldest, and all three colours are sampled from Liverpool: the dock's
  columns, road lines and the river.
* Neutral, because its 10 named values are inside the range, but its parts are not. Its tints
  are one over (2 against 0 to 1) and its supporting colours are one under (1 against 2 to 3).
  An error colour would add one or two values.
* Good, because Dock Red passes as text: 6.05 on Flag, and its tint is 6.94 on Wet Tarmac.
* Bad, because **there is no clear colour for errors.** Red is the primary, so an error needs an
  icon or words, or one more colour, which takes the count to 11, or to 12 with a tint.
* Bad, because Double Yellow on Dock Red is 3.82: large text only.
* Bad, because **the primary is outside the print gamut.** Dock Red prints as `#B33321`, 2.72
  away (CMYK 0 91 100 29). Double Yellow (0.40) and Mersey Slate (0.00) print.
* Bad, because Double Yellow has the same limits as in option 1 (1.58 on Flag).
* Bad, because red with yellow is loud for long reading. This is my judgement.
* Bad, because there is no indigo, so the name has no colour behind it. Red in Liverpool can
  also read as a football colour. This too is my judgement.

## More Information

**This decision depends on the palette-candidates pull request
([#3](https://github.com/indigoape/design/pull/3)).** Every value and ratio here comes from it.
Merge that first.

* The full method, values (hex, RGB, CMYK), contrast tables and photo sources:
  [`palette/candidates.md`](https://github.com/indigoape/design/blob/palette-candidates/palette/candidates.md).
* The ranges and the reasons for them: the [brand teardown](../research/teardown.md).
* The plan: [issue #1](https://github.com/indigoape/design/issues/1).

**The links to `palette/candidates.md` and the swatch at the top are absolute URLs to the
`palette-candidates` branch**, because those files are not on `main` yet. The repo is public,
so they show for anyone. When #3 has merged, change them to relative links
(`../palette/candidates.md`, `../palette/candidates.svg`) before this record merges. The branch
URLs stop working once the branch is deleted.

How the previews were made: `svg.py`, one of the scripts in [#3](https://github.com/indigoape/design/pull/3), drew the five files in
`proposals/brand-palette/` from the same data as the tables. They are plain SVG with no fonts,
scripts or images. If a value changes in #3, draw them again.

What was not checked, for any option:

* How the colours look to colour-blind readers. This matters most for option 2 (Sandstone beside
  Dock Red) and for option 1 (a green primary with red errors).
* WCAG AAA.
* Uncoated paper, and a real printed cover.
* A greyscale e-reader. There, only lightness contrast is left, so the ratios above are the best
  guide. The accent against the primary is 4.88 in option 1 (4.60 in variant 1a, 4.74 in
  variant 1b), 2.02 in option 2 and 3.82 in option 3. No device was tested.
