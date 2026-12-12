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
[brand teardown](https://github.com/indigoape/design/blob/setup-and-teardown/research/teardown.md).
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

  * **Variant 1a: Liver Patina as the primary.** The same green family as Mersey, brighter.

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

* **No option fits every part of the range.** All three are over on tints. Options 2 and 3 are
  inside the total only because they are one under on supporting colours. Option 1 fits every
  part but the tints, and that takes its total one over.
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

## Decision Outcome

**Not decided: the owner chooses in this pull request's review.**

### Recommendation

**Option 1 with Mersey as the primary.** The reasons, in order of weight:

1. **It is the calmest for long reading.** Mersey is the least vivid of the deep colours (OKLCH
   chroma, measured from the hex values: Mersey 0.039, Mersey Slate 0.055, Liver Patina 0.065,
   Sandstone 0.085, Indigo 0.150, Dock Red 0.170), and it still has strong contrast: 7.72 on
   Flag, and 8.04 for its tint on Wet Tarmac. That the least vivid is the most comfortable is my
   judgement, not a measurement.
2. **The accent can sit on the primary.** Double Yellow on Mersey is 4.88, so yellow text or a
   yellow shape works on a Mersey cover. With Mersey Slate (variant 1b) it is 4.74, which also
   passes. With Liver Patina (variant 1a) it is 3.41, large text only. In option 2 the accent on
   the primary is 2.02 in light mode, and in option 3 it is 3.82.
3. **Red stays free for errors**, where readers expect it. Option 2 puts an accent beside the
   error red that is hard to tell from it, and option 3 has no error colour at all.
4. **The name is still in the brand.** Indigo is used in one place, the mark, so it stays
   distinctive.
5. **Both main colours come from Liverpool photos.** In option 2 the primary does not.

Its cost is the size: 12 named values, one over the teardown's range. Options 2 and 3 have
fewer, but no option fits every part of the range (see the count above). I would accept 12 as a
stated step above the range, and look again at the Indigo tint when the logo is decided.

### Questions for the owner

Each has my recommended answer first.

1. **Which option?** Recommended: option 1. Option 2 if the name's colour should lead; option 3
   for the boldest look.
2. **If option 1, which primary?** Recommended: Mersey. Liver Patina if Mersey looks too grey,
   at the cost of yellow text on the primary (3.41, large text only). Mersey Slate if the river
   should look as most photos show it.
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
* Good, because every colour prints. Converting each to Coated FOGRA39L and back changes it by a
  CIEDE2000 difference of at most 0.86, so print does not separate the options.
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
* Neutral, because the photos only partly back a grey-green river. Two of nine river samples
  read grey-green, both from one photo. Five read slate blue-grey.
* Bad, because **Double Yellow cannot be text, a link or a thin line on a light background**
  (1.58 on Flag). It is a fill with Pitch text (11.19). On Flag a yellow control also needs a
  dark outline or label, because 1.58 is under the 3:1 for controls.
* Bad, because it needs 12 named values, one over the range. Its tints are two over their
  part of the range (3 against 0 to 1). Its supporting colours are inside theirs.
* Bad, because Mersey is muted. It may look grey on a cover.

**Variant 1a, Liver Patina:**

* Good, because it is brighter, and it has the firmest source: both photos of the Liver Birds
  show this green.
* Bad, because **Double Yellow on Liver Patina is 3.41**: large text only. Yellow text on the
  primary, which is the point of option 1 on a cover, is lost for normal sizes.
* Bad, because its margin is thinner: 5.40 on Flag and with Flag text on it. It cannot be made
  lighter.

**Variant 1b, Mersey Slate:**

* Good, because it matches most photos of the river (five of nine samples), and the accent still
  works on it: Double Yellow on Mersey Slate is 4.74. It is 7.51 on Flag.
* Bad, because it is close to indigo. Its hue is 35° from Indigo's, so an indigo mark stands
  out less beside slate headings.
* Bad, because it is not the grey-green the issue asks for.

### Option 2: Indigo with Sandstone

* Good, because the name and the main colour match.
* Good, because Indigo has the highest contrast of any candidate in light mode: 10.74 on Flag.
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
* The ranges and the reasons for them: the
  [brand teardown](https://github.com/indigoape/design/blob/setup-and-teardown/research/teardown.md)
  ([#2](https://github.com/indigoape/design/pull/2)).
* The plan: [issue #1](https://github.com/indigoape/design/issues/1).

**The links above and the swatch at the top are absolute URLs to the `palette-candidates` and
`setup-and-teardown` branches**, because those files are not on `main` yet. The repo is public,
so they show for anyone. When #2 and #3 have merged, change them to relative links
(`../palette/candidates.md`, `../palette/candidates.svg`, `../research/teardown.md`) before this
record merges. The branch URLs stop working once the branches are deleted.

How the previews were made: `svg.py`, one of the scripts in [#3](https://github.com/indigoape/design/pull/3), drew the five files in
`proposals/brand-palette/` from the same data as the tables. They are plain SVG with no fonts,
scripts or images. If a value changes in #3, draw them again.

What was not checked, for any option:

* How the colours look to colour-blind readers. This matters most for option 2 (Sandstone beside
  Dock Red) and for option 1 (a green primary with red errors).
* WCAG AAA.
* Uncoated paper, and a real printed cover.
* A greyscale e-reader. There, only lightness contrast is left, so the ratios above are the best
  guide. The accent against the primary is 4.88 in option 1 (3.41 in variant 1a, 4.74 in
  variant 1b), 2.02 in option 2 and 3.82 in option 3. No device was tested.
