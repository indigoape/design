---
date: 2026-12-12
decision-makers: the owner
---

# Typography: which open-licence faces set headings, text and code

Status: **Accepted** by the owner on 12 December 2026

## Context and Problem Statement

[Issue #1](https://github.com/indigoape/design/issues/1) asks for one heading face, one text
face and one monospace, all with an open licence. The first use is the EPUB cover of
*Same place, new key* (the music handbook), then its website. The palette is settled
([0001](0001-brand-palette.md)); the type is not.

**Which three faces should Indigo Ape use?**

The [brand teardown](../research/teardown.md) found that no reference names more than 2 type
families, monospace included, and recommended 1 text family plus 1 monospace. It allowed a
separate heading face only "as a stated, deliberate step above the range", for covers. Three
faces, as the issue asks, is that step. So this record looks for three faces that cost as little
as two.

## Decision Drivers

From the teardown, unless marked.

* **Few families.** Range 1 to 2 families; no reference has 3. Faces from one superfamily (one
  designer, one licence, matched proportions) keep the cost of a third face low.
* **Open licence.** The repo is public, and the fonts ship in EPUBs and on the site. All
  options here are SIL Open Font License 1.1 (OFL), from the
  [google/fonts](https://github.com/google/fonts) repository at a pinned commit.
* **A monospace.** GitHub and Posit, the two references that name one, pair it with one text
  family. Posit's is Source Code Pro.
* **The book's characters** (from the issue's first output). The subtitle needs ℤ and the
  subscripts ₁₂; the text uses ♯ and ♭; UK punctuation needs ’ “ ” – —.
* **Weights.** The teardown asks for 2 weights of the text family. A cover title wants a heavy
  weight as well.
* **Files to load and embed.** Each style is a file on the site and in the EPUB.
* **Comfortable to read at length** (from decision 0001).

## Considered Options

* **Option A: IBM Plex.** IBM Plex Sans (headings), IBM Plex Serif (text), IBM Plex Mono.
* **Option B: Standard Ebooks shape.** League Spartan (headings, as Standard Ebooks sets its
  cover titles), Literata (text; made for reading on screens), JetBrains Mono.
* **Option C: Source.** Source Sans 3 (headings), Source Serif 4 (text), Source Code Pro.

Each specimen sets the same text in the accepted palette: a title, the subtitle, a heading, an
18 px reading paragraph, and code.

| Option A: IBM Plex | Option B: League Spartan, Literata, JetBrains Mono | Option C: Source |
| --- | --- | --- |
| ![Option A specimen](proposals/typography/option-a.png) | ![Option B specimen](proposals/typography/option-b.png) | ![Option C specimen](proposals/typography/option-c.png) |

### Measured

Counted from the font files with [`measure_fonts.py`](../covers/scripts/measure_fonts.py)
(grade A). "Glyphs" is every glyph in the file. x-height is the font's stated x-height over its
em; a bigger one reads larger at the same size.

| Option | Face | Role | Glyphs | x-height / em | Weights | ℤ | ₁₂ | ♯ ♭ ♮ | ’ “ ” – — |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | IBM Plex Sans | heading | 1025 | 0.516 | 100 to **700** (variable) | no | yes | no | yes |
| A | IBM Plex Serif | text | 836 | 0.516 | static, one file per style | no | yes | no | yes |
| A | IBM Plex Mono | mono | 1033 | 0.516 | static, one file per style | no | yes | no | yes |
| B | League Spartan | heading | 635 | **0.410** | 100 to 900 (variable) | no | **no** | no | yes |
| B | Literata | text | 1789 | 0.507 | 200 to 900 (variable, optical sizes) | no | yes | no | yes |
| B | JetBrains Mono | mono | 1179 | 0.550 | 100 to 800 (variable) | no | yes | no | yes |
| C | Source Sans 3 | heading | 2478 | 0.478 | 200 to 900 (variable) | no | yes | no | yes |
| C | Source Serif 4 | text | 1463 | 0.475 | 200 to 900 (variable, optical sizes) | no | yes | no | yes |
| C | Source Code Pro | mono | 1568 | 0.478 | 200 to 900 (variable) | no | yes | no | yes |

Files and bytes for a working set (heading bold; text regular, italic, bold and bold italic;
mono regular), before subsetting:

| Option | Files | Bytes |
| --- | --- | --- |
| A | 6 (Plex Serif ships a file per style) | about 1.35 MB |
| B | 4 | about 2.14 MB |
| C | 4 | about 2.92 MB |

What the measures show:

* **No option has ℤ or the music signs.** None of the nine faces does. A fourth font, Noto Sans
  Math (OFL, 5130 glyphs), fills them in as a fallback. It is named in the tokens as
  `font.family.math-fallback`, for symbols only. In the specimens ♯ and ♭ come from it and look
  small beside the text. How the book's own pages set them was not checked.
* **Options A and C are one superfamily each,** with matched x-heights (A: 0.516 in all three;
  C: 0.475 to 0.478). Option B is three unrelated families (0.410 to 0.550).
* **League Spartan lacks subscripts,** and has the smallest x-height. That is fine for a cover
  title, but not for headings that hold maths.
* **IBM Plex Sans stops at weight 700.** A cover title in it is lighter than in B or C, and
  wider: "Same place, new key" wraps at 112 px in the specimen, where B and C fit on one line.
* **Option C is the largest download, option A the smallest.** Variable files hold every
  weight, so they are big; subsetting to the characters used cuts all three.

## Decision Outcome

**Chosen: option C, Source** (Source Sans 3 for headings, Source Serif 4 for text, Source Code
Pro for code), with Noto Sans Math as a fallback for symbols. Chosen by the owner on
12 December 2026, in the review of [PR 5](https://github.com/indigoape/design/pull/5), which
also chose cover draft 5b set in these faces. The reasons are the recommendation's, below.

### Recommendation

**Option C, Source,** with Noto Sans Math as a fallback for symbols.

1. **It is the cheapest way to have three faces.** One superfamily, one designer, one licence,
   matched x-heights: the teardown's "at most 2 families" in spirit, with a heading face for
   covers as the issue asks.
2. **It has the weights a cover needs.** 200 to 900 in every face. A heavy title (900) and a
   bold author line come from the same file as the headings.
3. **It covers a lot.** The most glyphs of the three in the heading and monospace roles
   (Literata has more in the text role: 1789 against 1463), and the subscripts the subtitle needs.
4. **It has a reference behind the monospace:** Posit names Source Code Pro.
5. **Source Serif 4 has optical sizes,** so one text face works at 18 px in the book and larger
   on the site.

What it gives up:

* **Size.** About 2.9 MB unsubset, twice option A. If the EPUB embeds fonts, subset them.
* **Character.** Source Sans is plain and widely used. Its look will come from the palette and
  the logo, not the type. That is my judgement.

If file size matters most, choose **option A**: the smallest set and the largest x-height, at
the cost of a lighter cover title and six files. It is also IBM's corporate face, which may
read as IBM's (my judgement). Choose **option B** for the most character on a cover; it is
three families, the step furthest outside the teardown's range.

### Consequences

* Good, because the tokens name the type: `tokens/tokens.json` holds option C, marked
  accepted (tokens 0.1.1). The cover template reads them.
* Good, because the cover uses it already (`covers/same-place-new-key/`).
* Bad, because a fourth font (Noto Sans Math) is needed for ℤ in any option.
* Bad, because three faces is one more than any reference uses. This is the deliberate step the
  teardown allowed for.

### Confirmation

* The record and `tokens/tokens.json` agree: the `font.family` tokens name the chosen option,
  and the token group's status moves from proposed to accepted.
* `covers/scripts/fonts.json` pins every font file by commit and SHA-256, with its licence.

## Pros and Cons of the Options

### Option A: IBM Plex

* Good, because it is one superfamily with one x-height (0.516) in all three faces, the largest
  here.
* Good, because it is the smallest working set (about 1.35 MB).
* Neutral, because Plex Serif ships as one file per style (6 files in the working set).
* Bad, because Plex Sans stops at weight 700, so a cover title is lighter and wider.
* Bad, because it has the fewest glyphs in its text face (836).
* Bad, because it is IBM's corporate typeface, so it may read as IBM's (my judgement).

### Option B: League Spartan, Literata, JetBrains Mono

* Good, because League Spartan is what Standard Ebooks sets cover titles in, the one reference
  with cover rules.
* Good, because Literata was made for long reading on screens, and has optical sizes.
* Good, because it has the most character of the three (my judgement).
* Bad, because it is three unrelated families: one more than any reference.
* Bad, because League Spartan has no subscripts and the smallest x-height (0.410).
* Neutral, because its size (about 2.14 MB) is between A and C.

### Option C: Source

* Good, because it is one superfamily, with matched x-heights (0.475 to 0.478).
* Good, because every face has weights 200 to 900, and the text face has optical sizes.
* Good, because it has the most glyphs in the heading and monospace roles (2478 and 1568);
  Literata has more in the text role (1789 against 1463).
* Good, because Posit, a reference, uses Source Code Pro.
* Bad, because it is the largest working set (about 2.92 MB unsubset).
* Bad, because Source Sans is plain and common (my judgement).

## More Information

* How the fonts were fetched and checked: [`covers/scripts/fonts.json`](../covers/scripts/fonts.json)
  (google/fonts commit `97b86ff`, SHA-256 for each file, OFL for every family) and
  [`fetch_fonts.py`](../covers/scripts/fetch_fonts.py). Fonts are not committed.
* The specimens: [`specimen.py`](../covers/scripts/specimen.py), rendered with headless Chrome.
* Not checked: how the faces render on e-ink readers, hinting at small sizes on Windows, and
  languages other than English.
