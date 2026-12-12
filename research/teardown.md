# Teardown: brand packs and design systems

Part 1 of issue #1, the Indigo Ape brand pack (first raised as indigoape/indigoape#4).
Sources read on 11 December 2026.

**Question:** what should the Indigo Ape brand pack contain, and how big should each part be?
An answer is a contents list with a size for each part, each tied to what well-regarded packs do.

**Not decided here:** the main colour and the palette values. That is a separate package and a
decision for the owner. This file only says how many colours, in what form.

## Headline findings

1. **Quarto's `_brand.yml` does not reach EPUB.** Quarto applies a brand file to `html`,
   `dashboard`, `revealjs` and `typst` only ([P6], grade B). The first consumer of this pack is
   an EPUB cover, so the cover and the EPUB styles need their own route from the tokens. Standard
   Ebooks shows one: an SVG cover template with fixed rules, built by a tool ([S1]).
2. **Small packs are small.** The three packs published by small teams hold 1 to 8 named colours
   (Django 1, Jupyter 5, Posit 8). Astral publishes no pack; its docs stylesheet names 22. No
   reference names more than 2 typefaces, monospace included. The big palettes (68 and up) belong
   to organisations with many products.
3. **Only one reference tests contrast.** GOV.UK and GitHub state a WCAG level (2 of 8). Only
   GitHub's Primer checks it in CI. Both steps are cheap to copy.
4. **One reference uses the Design Tokens format** the issue asks for (GitHub Primer). The rest
   ship Sass, YAML or plain CSS variables. The format is a W3C Community Group report
   (Format Module 2025.10, final on 28 October 2025), not a W3C standard ([T1], grade B).

## References

| Reference | Why chosen | What was read |
| --- | --- | --- |
| GOV.UK | Public-sector standard for plain, accessible design; has both a brand site and a code library | GOV.UK Frontend v6.6.0 source, Design System pages, brand guidelines site |
| GitHub | A brand toolkit and a token library (Primer) kept apart; uses the Design Tokens format | brand.github.com; `primer/primitives` at commit `e484b61` (release 11.10.1 was the latest) |
| Mozilla | Open-source organisation with a recent rebrand and public tokens | `mozilla/protocol-tokens` at commit `edc087a` (version 7.0.0), Protocol docs, rebrand blog post |
| Posit / Quarto | Quarto builds the first book and site, and reads a brand file | `posit-dev/brand-yml` docs and Posit example at commit `ffd9b0a`, Quarto brand docs |
| Astral (uv, ruff) | **Does it differently:** well-liked identity with no published pack | `ruff` (commit `93cce73`) and `uv` (commit `02f0d85`) docs stylesheets and assets |
| Standard Ebooks | Independent publisher; the only reference with EPUB cover rules | Manual of Style, section 10; the single-page manual, searched for typeface rules |
| Project Jupyter | Small open-source project with a complete 15-page guide | `jupyter/design` brand guide PDF at commit `969b623` |
| Django | The smallest pack that still works: one page | Official logos page |

Standard Ebooks, Jupyter and Django are my picks. Standard Ebooks is there because the first job
is a book cover. Jupyter and Django show the small end of the range: both publish a real guide
(checked), one of 15 pages and one of a single page. Obsidian and Julia were looked at and left
out: each publishes logo files and a few rules but no palette or type guidance.

## Measures

| Measure | Unit | How counted |
| --- | --- | --- |
| Pack contents | present / absent | Logo, palette, type, tokens, templates, usage rules, voice |
| Pack length | web pages or document pages | Counted from the site map or the file. The two units are kept apart |
| Core colours | count | Colours the pack calls primary, core or hero; black, white and grey left out. Not counted where the pack does not say |
| Supporting hues | count | Colour families in the brand palette, less every family that holds a core colour |
| Neutrals | count | Black, white and greys |
| Steps per hue | count | Tints and shades of one colour, base included |
| Named colour values | count | Every named value in the brand palette |
| Colour roles | count | Named uses such as text, link, error |
| Colour formats | list | Hex, RGB, CMYK, Pantone |
| Light and dark | yes / no | Whether dark-mode values ship |
| Token files | format | What a program can read |
| Typefaces | count | Families the pack names, with text families and monospace families counted apart; system fallbacks left out |
| Templates shipped | count | Files the pack publishes for others to start from. Pages of examples and themed output formats are not templates |
| Logo forms and colourways | count | Shapes (mark, wordmark, lock-up) and colour versions |
| Contrast rule | text | WCAG level or ratio, and how it is checked |
| Mandatory or optional | text | Words such as "must", lint rules, approvals |

**Grades.** A: counted from the work's own files. B: read by hand from the work's own pages.
C: from a secondary source. D: estimated.

## Data

Source keys such as [G1] link to the list at the end of this file.

### GOV.UK

| Measure | Value | Grade | Source |
| --- | --- | --- | --- |
| Contents | Logo system, colour, typography, graphic device (the dot), data, illustration, brand in use; code library with components and page template | B | [G11], [G13] |
| Pack length | 44 web pages on the brand site | B | [G11] |
| Core colours | 2: Primary blue `#1D70B8`, Accent teal `#00FFE0` | B | [G7] |
| Supporting hues | 7: the palette has 9 colour families; blue and teal hold the core colours, leaving green, purple, magenta, red, orange, yellow, brown | A | [G1] |
| Neutrals | 6: black, 4 grey tints, white | A | [G1] |
| Steps per hue | 7 for most (primary, 4 tints, 2 shades). Blue has 8 (a third shade), teal has 8 (the accent, `#00FFE0`), brown has 4. Black has 5 and white 1, which makes the 68 below | A | [G1] |
| Named values | 68 in the web palette | A | [G1] |
| Colour roles | 21 functional colours: text 3, link 4, border 2, background 2, focus 2, surface 3, plus brand, error, success, hover, print text | A | [G2] |
| How used | Blue for brand, links and pale surfaces; black for text; yellow for keyboard focus only; red for errors; green for success | A | [G2], [G4] |
| Formats | Web: hex and RGB. Print: CMYK and Pantone | B | [G7], [G8] |
| Light and dark | One set of functional colours; no dark-mode values | A | [G2] |
| Token files | Sass maps and functions; CSS custom properties (can be switched off). No JSON | A | [G2], [G14] |
| Templates shipped | 1: a page template in the code library. The "Brand in use" pages (web, app, social) show examples, not files | B | [G13], [G11] |
| Typefaces | Text 1: GDS Transport, in 2 weights (light and bold on the brand site). Monospace 0: none in the font settings | B, A | [G15], [G3] |
| Type scale | 7 sizes on large screens (16 to 80px) | B | [G6] |
| Logo | 3 forms: wordmark, crown, lock-up. 4 colourways: on blue, on light, all white, all black | B | [G9] |
| Logo sizes | Wordmark at least 50px wide, crown 16px; print logo 10mm high; clear space set by the dot | B | [G9], [G10] |
| Contrast | "You must" meet WCAG 2.2 AA, criterion 1.4.3 | B | [G4], [G7] |
| Voice | A tone scale ("inform to inspire") in the introduction; no writing guide in the pack | B | [G12] |
| Mandatory | Use the palette; use colour functions, not copied hex values; GDS Transport on `service.gov.uk` only; palette changes need brand-team approval; 5 logo "do nots", 4 colour "do nots" | B | [G4], [G5], [G7], [G9] |

### GitHub (brand toolkit and Primer)

| Measure | Value | Grade | Source |
| --- | --- | --- | --- |
| Contents | Brand identity (incl. voice), foundations (accessibility, colour, logo, type), graphic elements, brand in action, motion | B | [H5] |
| Pack length | 24 web pages | B | [H5] |
| Core colours | 1: GitHub Green `#0FBF3E` | B | [H1] |
| Supporting hues | 7 in the "wider spectrum" (blue, indigo, purple, red, yellow, orange, pink), 23 values | B | [H1] |
| Neutrals | 6 greys in the brand palette. Primer: 14 neutral steps plus black and white | B, A | [H1], [H7] |
| Steps per hue | Brand green: 6. Primer: 10 for each of 8 hues | B, A | [H1], [H7] |
| Named values | Brand: 35 (12 primary, 23 wider). Primer: 98 base colour tokens per theme | B, A | [H1], [H7] |
| How used | "Mostly neutral colours with small moments of green"; wider spectrum for illustration; logo only in white or black, rarely grey or green | B | [H1], [H3] |
| Formats | Brand: hex, RGB, CMYK and Pantone for each primary colour. Primer: HSL components plus hex | B, A | [H1], [H7] |
| Light and dark | 14 themes: light, dark, dimmed, high-contrast and colour-blind variants | A | [H9] |
| Token files | JSON5 in the Design Tokens format (`$value`, `$type`, `$extensions`), built with Style Dictionary to CSS variables | A | [H7], [H8] |
| Typefaces | Text 1: Mona Sans (open source), with headings in the same family. Monospace 1: Mona Sans Mono. Primer uses a system monospace stack | B, A | [H2], [H12] |
| Logo | 2 forms: Invertocat mark, wordmark lock-up; plus product lock-ups | B | [H3] |
| Templates shipped | 0 in public. "Brand in action" shows 6 kinds of example (eBooks, experiential, presentations, social, swag, web); templates and working files go to staff and agencies on request | B | [H5], [H13] |
| Contrast | Brand: all text at least WCAG AA; never colour alone. Primer: 4.5:1 for text (citing criterion 1.4.3); 3:1 for borders of empty controls (citing 1.4.11) and for focus borders; 7:1 and 4.5:1 in high-contrast themes; 91 base pairs checked on each pull request | B, A | [H4], [H10], [H11], [H14] |
| Voice | A page that points to a separate voice and tone guide | B | [H6] |
| Mandatory | 6 logo "don'ts", 4 type "don'ts"; new base graphic elements "heavily discouraged"; token names enforced by a lint step | B | [H3], [H2], [H13], [H8] |

### Mozilla (Protocol)

The brand portal at [M10] is a JavaScript-only site and could not be read. **Gaps:** logo set,
logo rules, print values and voice are not recorded. Nothing below is guessed from memory.

| Measure | Value | Grade | Source |
| --- | --- | --- | --- |
| Contents (Protocol) | Colour, typography, design tokens, brand themes, components | B | [M8], [M7] |
| Core colours | Not counted. Nothing that could be read names a core colour. The rebrand post says the colours "start with black and white" with "a wider green palette", which is a description, not a count | C | [M9] |
| Brand hues | 6: green, aqua, seed, clay, orange, pink. With no core colour named, the supporting count is 5 or 6, so it is left out of the range | A | [M1] |
| Neutrals | 8 brand neutrals: 2 blacks, 2 whites, 4 greys | A | [M1], [M2] |
| Steps per hue | 4 for each brand hue (base, light, mid, dark); 10 for each general-purpose hue | A | [M1] |
| Named values | 32 Mozilla-brand colours inside 157 colour tokens | A | [M1] |
| How used | Mozilla theme is "a limited color palette, mostly black and white"; "avoid using colors outside this palette" | B | [M7], [M5] |
| Formats | Hex in the source; built to CSS custom properties, Sass, Less, JSON, JavaScript, Android XML, iOS and two swatch formats | A | [M2], [M3] |
| Light and dark | A dark theme class per component, not a full dark palette | B | [M7] |
| Token files | YAML source, built with Theo; published to npm | A | [M3], [M1] |
| Typefaces | Text 2 for the Mozilla brand: Mozilla Headline (over 24px) and Mozilla Text. Monospace 0: a system stack | B | [M6], [M8] |
| Templates shipped | Not measured. Protocol is a CSS framework with components; whether it ships page templates was not checked | B | [M7] |
| Type scale | 13 sizes: 8 title, 5 body | B | [M6] |
| Contrast | No rule found on the colour, typography or theme pages | B | [M5], [M6], [M7] |
| Mandatory | Use the token, not the hex value; the 2025 palette change shipped as a breaking release | B, A | [M5], [M4] |

### Posit and Quarto (`brand.yml`)

| Measure | Value | Grade | Source |
| --- | --- | --- | --- |
| Contents (`brand.yml`) | 5 sections: meta, logo, colour, typography, defaults. No usage rules, no voice | B | [P8] |
| Core colours | Posit's guide shows 4 primary blocks (blue, grey, orange, white), so 2 chromatic | C | [P2] |
| Supporting hues | 3 secondary: teal, green, burgundy | C | [P2] |
| Neutrals | 3: grey, black, white | A | [P1] |
| Steps per hue | 1 in the brand file. The guide also shows tints of each colour; their number could not be read | A, C | [P1], [P2] |
| Named values | 8 in Posit's own brand file (tints left out) | A | [P1] |
| Colour roles | 11 theme colours: foreground, background, primary, secondary, tertiary, success, info, warning, danger, light, dark | B | [P3] |
| How used | Blue primary, grey secondary, teal info, green success, orange warning, burgundy danger | A | [P1] |
| Formats | Hex in the brand file ("hex colors are recommended"); the guide also gives RGB and CMYK | B, C | [P3], [P2] |
| Light and dark | Any role colour or logo can have `light` and `dark` values; palette entries cannot | B | [P6] |
| Token files | One YAML file, checked against a JSON Schema | B | [P8] |
| Where it applies | Quarto `html`, `dashboard`, `revealjs`, `typst`; Shiny. **EPUB is not on Quarto's list** | B | [P6], [P7] |
| Templates shipped | 0. The brand file themes those four output formats; it is not a template | B | [P6] |
| Typefaces | Text 1: Open Sans, with headings in a lighter weight of it. Monospace 1: Source Code Pro. The format takes fonts from Google Fonts, Bunny Fonts or files | A, B | [P1], [P5] |
| Logo | 3 files: icon, full, full-reverse. The format has 3 slots (small, medium, large), each with light and dark | A, B | [P1], [P4] |
| Contrast | Foreground and background "must have high contrast"; no ratio | B | [P3] |
| Mandatory | Little: the docs show a file with no palette, and Quarto supports a brand with no logo | B | [P3], [P6] |

### Astral (uv, ruff)

| Measure | Value | Grade | Source |
| --- | --- | --- | --- |
| Contents | No published pack: `astral.sh/brand` and `/press` return "not found". Logo files and a docs stylesheet only | A | [A5], [A4] |
| Named values | 22 named CSS variables (21 distinct values), the same list in the ruff and uv docs | A | [A1], [A2] |
| How used | Light: primary "galaxy", links "flare", accent "cosmic". Dark: "galaxy" background, "radiate" links | A | [A1] |
| Formats | Hex only | A | [A1] |
| Light and dark | 2 schemes: `astral-light`, `astral-dark` | A | [A1], [A3] |
| Token files | CSS custom properties in one stylesheet, on top of Material for MkDocs | A | [A1], [A3] |
| Typefaces | None set in the docs config | A | [A3] |
| Templates shipped | 0 | A | [A5], [A4] |
| Logo | 1 logo as SVG and PNG, a docs icon, and a badge | A | [A4], [A6] |
| Contrast, voice, rules | None published | A | [A5] |

### Standard Ebooks

| Measure | Value | Grade | Source |
| --- | --- | --- | --- |
| Contents | A numbered Manual of Style (10 chapters); chapter 10 covers cover and title-page images | B | [S1] |
| Templates shipped | 2: `cover.svg` and `titlepage.svg`, made by a tool for each new book | B | [S1] |
| Cover size | Exactly 1400 by 2100 pixels (2:3) | B | [S1] |
| Palette | None. A black title box sits in the lower half of a full-colour painting | B | [S1] |
| Light and dark | SVGs avoid fill colour "for night mode compatibility" | B | [S1] |
| Typefaces | Text 2, both free, for the cover and title page: League Spartan (titles, capitals, 5px letter spacing) and Sorts Mill Goudy. Monospace 0: the whole manual names only these two typefaces (searched for "monospace", "font-family" and "typeface") | B | [S1], [S2] |
| Type sizes | Title lines 80, 60 or 50px by title length; author lines 40px | B | [S1] |
| Build | Text stays editable in the source SVG and is turned into paths for the EPUB, so no fonts ship | B | [S1] |
| Mandatory | Sizes are exact; cover art needs the editor-in-chief's approval and proof of public-domain status; no AI-generated art | B | [S1] |

### Project Jupyter

| Measure | Value | Grade | Source |
| --- | --- | --- | --- |
| Contents | 7 sections: origins, voice and tone, colour, typography, logos, design elements, "Powered by Jupyter" | B | [J1] |
| Pack length | 15 document pages (one PDF) | A | [J1] |
| Core colours | 1: Jupyter Orange `#F37626` | B | [J1] |
| Supporting hues | 0. The colour page gives one orange and four greys, and no other hue | B | [J1] |
| Neutrals | 4 greys | B | [J1] |
| Steps per hue | 1. Orange "should never be used in tints or shades" | B | [J1] |
| How used | Orange on everything that is not greyscale, and for headers; dark grey for body text, not black on white | B | [J1] |
| Formats | Hex; CMYK for coated and uncoated paper; greys as a percentage of black | B | [J1] |
| Typefaces | Text 2: Myriad Pro (primary) and Helvetica Neue (website, and where Myriad Pro is missing). Monospace 0. Third parties "are not required to use these fonts" | B | [J1] |
| Templates shipped | 0. The repository holds logos, badges and the guide; no document or slide templates | A | [J2] |
| Logo | 3 forms: main, figure only, condensed. Versions for light, dark and bright backgrounds | B | [J1] |
| Logo sizes | 40px high recommended, 20px minimum; 10mm in print. Clear space a quarter of the height on screen, half in print | B | [J1] |
| Contrast | "Enough contrast between the logo and the background"; no ratio | B | [J1] |
| Voice | 1 page, 3 themes ("Professional, but enjoyable" and two more) | B | [J1] |
| Token files | None; assets live in a repository | B | [J2] |

### Django

| Measure | Value | Grade | Source |
| --- | --- | --- | --- |
| Contents | One page: logo files, 1 colour, the logo font, 3 logo standards, trademark policy | B | [D1] |
| Pack length | 1 web page | B | [D1] |
| Core colours | 1: `#092E20` | B | [D1] |
| Supporting hues, neutrals | 0 and 0. White appears only as the reverse of the logo | B | [D1] |
| Steps per hue | 1 | B | [D1] |
| Formats | RGB, hex and CMYK | B | [D1] |
| Logo | 1 form in 2 colourways (green on white, white on green), each as PNG, SVG and EPS | B | [D1] |
| Typefaces | Text 1, for the logo only (DTL Prokyon). Monospace 0 | B | [D1] |
| Mandatory | Keep the official colours; keep proportions; add no text | B | [D1] |
| Tokens, templates, contrast, voice | None. The page offers site badges, not templates | B | [D1] |

## Limits and open questions

- **Mozilla's brand portal was not read** (see above). Its logo, print and voice rules are a gap,
  and so is its core colour, so Mozilla is left out of the core and supporting-hue ranges.
- **Posit's full guide is not public.** Its core and secondary counts come from image
  descriptions in the `brand-yml` docs (grade C).
- **Font licences were not checked** beyond what each source says. GitHub calls Mona Sans open
  source; Standard Ebooks calls its two fonts free.
- **Apple Books' current cover size was not measured.** Standard Ebooks uses 1400 by 2100; check
  Apple's rule before fixing ours.
- **Type scale has two data points** (7 and 13 sizes). Treat it as a pattern so far.
- Counts say nothing about how a pack feels. Astral has no pack and a strong identity.

## Ranges found

Eight references. "n" is how many values were found. Middle is the median. GitHub gives two
values for neutrals and for steps per hue (its brand toolkit and Primer), and both are counted.
The small teams are Posit, Astral, Jupyter and Django. Astral publishes no pack, so its one
value (named colours) comes from its docs stylesheet and is marked as such.

| Measure | Low | Middle | High | n | Values |
| --- | --- | --- | --- | --- | --- |
| Core colours (not grey) | 1 | 1 | 2 | 5 | GitHub, Jupyter, Django 1; GOV.UK, Posit 2. Mozilla names none |
| Supporting hues (core families removed) | 0 | 3 | 7 | 5 | Jupyter, Django 0; Posit 3; GitHub, GOV.UK 7. Mozilla (5 or 6) is left out; it would move the middle to 4 or 4.5 |
| Neutrals | 0 | 6 | 16 | 7 | Django 0; Posit 3; Jupyter 4; GOV.UK, GitHub brand 6; Mozilla 8; Primer 16. Small teams: 0, 3, 4 |
| Steps per hue | 1 | 4 | 10 | 7 | Jupyter, Django, Posit's brand file 1; Mozilla 4; GitHub brand 6; GOV.UK 7; Primer 10. Small teams: 1 |
| Named colour values | 1 | 22 | 68 | 7 | Django 1; Jupyter 5; Posit 8; Astral 22 (docs stylesheet, not a pack); Mozilla 32; GitHub brand 35; GOV.UK 68. Small-team packs: 1 to 8 |
| Colour roles | 11 | n/a | 21 | 2 | `brand.yml` 11; GOV.UK 21; Primer has more |
| Text typefaces | 1 | 1 | 2 | 7 | GOV.UK, GitHub, Posit, Django 1; Mozilla, Standard Ebooks, Jupyter 2 |
| Monospace typefaces | 0 | 0 | 1 | 7 | GOV.UK, Mozilla, Standard Ebooks, Jupyter, Django 0; GitHub, Posit 1 |
| All typefaces | 1 | 2 | 2 | 7 | GOV.UK, Django 1; the other five 2. No reference has 3 |
| Type scale sizes | 7 | n/a | 13 | 2 | GOV.UK 7; Mozilla 13 |
| Logo forms | 1 | 2 | 3 | 5 | Django 1; GitHub, Posit 2; GOV.UK, Jupyter 3 |
| Logo colourways | 2 | 2 | 4 | 5 | Django, Posit, GitHub 2; Jupyter 3; GOV.UK 4 |
| Smallest full logo on screen, by width | 50px | n/a | 50px | 1 | GOV.UK wordmark, 50px wide |
| Smallest full logo on screen, by height | 20px | n/a | 20px | 1 | Jupyter, 20px high (40px recommended) |
| Smallest mark on screen, by width | 16px | n/a | 16px | 1 | GOV.UK crown, 16px wide |
| Smallest logo, print | 10mm | 10mm | 10mm | 2 | GOV.UK (10mm high) and Jupyter (10mm) agree |
| "Do not" rules per topic | 3 | 4 | 6 | 3 | Django 3; GOV.UK 4 and 5; GitHub 4 and 6 |
| Templates shipped in public | 0 | 0 | 2 | 7 | GitHub, Posit, Astral, Jupyter, Django 0; GOV.UK 1; Standard Ebooks 2 |
| Pack length, web pages | 1 | 24 | 44 | 3 | Django 1; GitHub 24; GOV.UK 44 |
| Pack length, document pages | 15 | n/a | 15 | 1 | Jupyter: one 15-page PDF in 7 sections |

| Feature | Present in | Who |
| --- | --- | --- |
| Hex values | 7 of 7 with a palette | All |
| RGB values | 4 of 7 | GOV.UK, GitHub, Posit, Django |
| CMYK values | 5 of 7 | GOV.UK, GitHub, Posit, Jupyter, Django |
| Pantone values | 2 of 7 | GOV.UK, GitHub |
| Dark-mode values | 4 of 8 | Primer, `brand.yml`, Astral, Mozilla (per component) |
| Machine-readable colours | 5 of 8 | GOV.UK (Sass), Primer (JSON5), Mozilla (YAML), Posit (YAML), Astral (CSS) |
| Design Tokens format | 1 of 8 | Primer |
| Named monospace typeface | 2 of 8 | GitHub, Posit (Mozilla and Primer use a system stack) |
| WCAG level or ratio stated | 2 of 8 | GOV.UK, GitHub |
| Contrast checked by a program | 1 of 8 | Primer |
| Logo rules | 4 of 8 | GOV.UK, GitHub, Jupyter, Django |
| Logo clear space and minimum size | 2 of 8 | GOV.UK, Jupyter |
| Voice section | 3 of 8 | GOV.UK (tone scale), GitHub, Jupyter |

## What this means for Indigo Ape

Indigo Ape is one person publishing books and sites, so it sits with the small teams (Jupyter,
Django, Posit, and Astral, which has no pack) for size, and borrows rules from the large ones
(GOV.UK, GitHub) where they are cheap.

### Likely rules (the references agree)

- **Hex for every colour** (7 of 7), and **CMYK for print** (5 of 7). No Pantone: only the two
  largest organisations give it.
- **One or two core colours** (range 1 to 2). Three of five name one; GOV.UK and Posit name two.
- **Two typefaces at most, monospace included** (7 of 7). Four packs have 1 text family and
  three have 2. The two packs that name a monospace (GitHub, Posit) pair it with 1 text family.
- **Small teams publish 1 step for each colour** (Jupyter, Django, Posit's brand file). A pattern
  so far, not a rule: Posit's full guide also shows tints.
- **The logo is never altered**, and the rules are a short "do not" list (3 to 6 items).
- **Programs read names, not hex values.** GOV.UK and Mozilla both tell people to use the token.

### Choices (the references differ)

| Choice | Trade-off | Recommendation |
| --- | --- | --- |
| Tints and shades: 1 step (small teams) or 4 to 10 (Mozilla, GitHub, GOV.UK) | Many steps suit interfaces with states; one step keeps a book brand recognisable | One step, as the small teams do |
| Type: 1 text family with weights, plus a monospace (GitHub, Posit) or 2 text families and no monospace (Mozilla, Standard Ebooks, Jupyter) | A second text face gives covers and headings more character; it is one more font to license, load and embed | 1 text family plus 1 monospace. See the note under the table below |
| Templates: none in public (5 of 7) or 1 to 2 (GOV.UK, Standard Ebooks) | Each template has to be kept working | Build the book cover; get the site and slide themes from the brand file |
| Token source: Design Tokens JSON (Primer) or `_brand.yml` (Posit) | `_brand.yml` works in Quarto with no build step but skips EPUB, CMYK and dark palette entries; Design Tokens JSON is tool-neutral but Quarto cannot read it | Design Tokens file as the source; generate `_brand.yml`, SCSS and CSS variables from it |
| Dark mode: full (Primer, Astral) or none (GOV.UK) | Dark values double the contrast checks | Ship both; the issue asks for it and Quarto's brand file supports it |
| Contrast: stated only (GOV.UK) or tested (Primer) | A test needs a small script | Test it; the pair list is short |
| Voice: none (5 of 8) or a page (Jupyter) | More to keep current | One page |

### Recommended pack

| Part | Recommended size | Tied to |
| --- | --- | --- |
| Core colours | 1 primary, plus at most 1 accent (1 to 2) | Range 1 to 2 |
| Supporting colours | 2 to 3 | Range 0 to 7, middle 3; small teams 0, 0 and 3. Not 0, because the issue asks for success and warning roles, which the primary and accent may not cover |
| Neutrals | 4 to 5, from near-white to near-black | Range 0 to 16, middle 6; small teams 0, 3 and 4. One more than the small teams is allowed because dark mode needs a dark surface and a light text colour, and neither Posit's file nor Jupyter's guide defines a dark-mode palette |
| Tints and shades | None: 1 step for each colour. One exception: a second, lighter value of the primary for dark backgrounds, only if the primary fails AA there (0 to 1) | Small teams 1 step; range 1 to 10. Astral does the same job with a different link colour in each scheme ([A1]) |
| Total named values | 7 to 11: the sum of the four rows above | Small-team packs 1 to 8; Astral's docs stylesheet 22; all references 1 to 68. The top of our range is 3 above Posit's 8: two more neutrals and the optional lighter primary, all for dark mode |
| Colour roles | The 11 `brand.yml` roles, plus link and muted text | Range 11 to 21; Quarto reads these 11 |
| Colour values | Hex and RGB for all; CMYK for all; a name for each | 7 of 7 hex; 4 of 7 RGB; 5 of 7 CMYK. RGB is kept on a bare majority because it is the hex value written another way, so it costs nothing to generate |
| Light and dark | A light and a dark value for every role | 4 of 8, including Quarto's brand file, which the site will use |
| Contrast | WCAG 2.2 level AA. Criterion 1.4.3: 4.5:1 for text, 3:1 for large text ([W1]). Criterion 1.4.11: 3:1 for focus marks, the borders of controls and graphics needed to understand the content ([W2]). A table of pairs for light and dark, checked by a script in CI | GOV.UK requires 1.4.3; Primer applies both and checks 91 pairs in CI. My estimate for ours is 12 to 20 pairs (grade D) |
| Tokens | One Design Tokens file (Format Module 2025.10, [T1]), with generated `_brand.yml`, SCSS and CSS | 5 of 8 ship machine-readable colours; Primer uses this format |
| Typefaces | 2: 1 text family, used for headings in another weight, plus 1 monospace. Both open licence; 2 weights of the text family | All typefaces: range 1 to 2, no reference has 3. This is the GitHub and Posit shape, the only two that name a monospace |
| Type scale | 7 sizes | GOV.UK 7; Mozilla 13 (pattern so far) |
| Logo | 2 forms (full lock-up, mark only) in 4 colourways (on light, on dark, all black, all white), as SVG and PNG | Forms 1 to 3, middle 2; colourways 2 to 4 |
| Logo rules | Clear space as a fraction of logo height; minimum size in px and mm (start from 20px high on screen and 10mm in print); 4 to 6 "do nots" | Jupyter's 20px height; GOV.UK and Jupyter's 10mm; rules range 3 to 6 |
| Templates | 1 to 2 built by hand: the book cover, and a title page if the book needs one. The site theme and the slide theme come from the generated `_brand.yml`, with extra SCSS only where it falls short. The social card waits until it is needed | Range 0 to 2 shipped; Standard Ebooks ships 2, both for the book. Quarto themes `html` and `revealjs` from the brand file ([P6]). No reference ships a social card template |
| Book cover | A fixed-size SVG template that reads the tokens, with text turned into paths at build time | Standard Ebooks; needed because `_brand.yml` does not reach EPUB |
| Voice | 1 page, about 3 traits | Jupyter: 1 page, 3 themes |
| Pack length | A README and one short page for each topic, 5 to 7 topics. No page-count target | Jupyter covers 7 sections; GitHub's foundations are 4 pages. The references' lengths are in different units (1 to 44 web pages, one 15-page PDF), so they give no page count to aim for |

**Typefaces: where this differs from the issue.** The issue asks for three faces: heading, text
and monospace. That is above every reference: none has more than 2 families, and the two that
name a monospace use 1 text family with it. My judgement is to start with 2 (1 text family plus
1 monospace), because each extra font has to be licensed, loaded on the site and embedded in the
EPUB. The case for a third is the book cover: Standard Ebooks and Mozilla both set titles in a
separate face. If the owner wants that, add a heading face as a stated, deliberate step above the
range, and decide it when the cover is laid out.

**Templates: where this differs from the issue.** The issue lists four templates. Only the cover
needs building by hand. The site and slide themes still exist, but as output of the brand file
rather than as templates to maintain, and the social card is put off.

### Mandatory and optional

Following GOV.UK, GitHub and Standard Ebooks, a short list is mandatory and the rest is free.

- **Mandatory:** use token names, not hex values; every text and background pair passes AA; the
  logo is used unaltered; covers come from the cover template at its fixed size.
- **Optional:** supporting colours; the brand fonts for third parties (Jupyter lets them skip
  its fonts); a separate heading face; the social card.

### What comes next

1. The owner agrees this teardown (the review point).
2. The colour package chooses the main colour and tunes the values, inside the sizes above.
3. Lay the palette and cover out cheaply and get them approved before building the templates.

## Sources

GOV.UK

- [G1] <https://github.com/alphagov/govuk-frontend/blob/v6.6.0/packages/govuk-frontend/src/govuk/settings/_colours-palette--internal.scss>
- [G2] <https://github.com/alphagov/govuk-frontend/blob/v6.6.0/packages/govuk-frontend/src/govuk/settings/_colours-functional.scss>
- [G3] <https://github.com/alphagov/govuk-frontend/blob/v6.6.0/packages/govuk-frontend/src/govuk/settings/_typography-font.scss>
- [G4] <https://design-system.service.gov.uk/styles/colour/>
- [G5] <https://design-system.service.gov.uk/styles/typeface/>
- [G6] <https://design-system.service.gov.uk/styles/type-scale/>
- [G7] <https://brand.design-system.service.gov.uk/colour/govuk-blue>
- [G8] <https://brand.design-system.service.gov.uk/colour/print>
- [G9] <https://brand.design-system.service.gov.uk/logo-system/logo-elements>
- [G10] <https://brand.design-system.service.gov.uk/typography/print>
- [G11] <https://brand.design-system.service.gov.uk/sitemap/>
- [G12] <https://brand.design-system.service.gov.uk/introduction>
- [G13] <https://design-system.service.gov.uk/styles/>
- [G14] <https://github.com/alphagov/govuk-frontend/blob/v6.6.0/packages/govuk-frontend/src/govuk/settings/_custom-properties.scss>
- [G15] <https://brand.design-system.service.gov.uk/typography>

GitHub

- [H1] <https://brand.github.com/foundations/color>
- [H2] <https://brand.github.com/foundations/typography>
- [H3] <https://brand.github.com/foundations/logo>
- [H4] <https://brand.github.com/foundations/accessibility>
- [H5] <https://brand.github.com/>
- [H6] <https://brand.github.com/brand-identity/voice-and-tone>
- [H7] <https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/src/tokens/base/color/light/light.json5>
- [H8] <https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/README.md>
- [H9] <https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/scripts/themes.config.ts>
- [H10] <https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/scripts/colorContrast.config.ts>
- [H11] <https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/contributor-docs/adrs/adr-010-color-contrast.md>
- [H12] <https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/src/tokens/functional/typography/font-stack.json5>
- [H13] <https://brand.github.com/guides/getting-started>
- [H14] <https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/.github/workflows/a11y-contrast.yml>

Mozilla

- [M1] <https://github.com/mozilla/protocol-tokens/blob/edc087af2389edb2668aa829ca97b7cd59953f38/tokens/colors.yml>
- [M2] <https://github.com/mozilla/protocol-tokens/blob/edc087af2389edb2668aa829ca97b7cd59953f38/tokens/_aliases.yml>
- [M3] <https://github.com/mozilla/protocol-tokens/blob/edc087af2389edb2668aa829ca97b7cd59953f38/gulpfile/tasks/colors.js>
- [M4] <https://github.com/mozilla/protocol-tokens/blob/edc087af2389edb2668aa829ca97b7cd59953f38/CHANGELOG.md>
- [M5] <https://protocol.mozilla.org/docs/fundamentals/color>
- [M6] <https://protocol.mozilla.org/docs/fundamentals/typography>
- [M7] <https://protocol.mozilla.org/docs/fundamentals/brand-themes>
- [M8] <https://protocol.mozilla.org/docs/fundamentals/design-tokens>
- [M9] <https://blog.mozilla.org/en/mozilla/mozilla-brand-next-era-of-tech/>
- [M10] <https://mozilla.design/> (not readable without a browser)

Posit and Quarto

- [P1] <https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/inspiration/brand-guidelines/posit/_brand.yml>
- [P2] <https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/inspiration/brand-guidelines/posit/index.qmd>
- [P3] <https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/brand/color.qmd>
- [P4] <https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/brand/logo.qmd>
- [P5] <https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/brand/typography.qmd>
- [P6] <https://quarto.org/docs/authoring/brand.html>
- [P7] <https://posit-dev.github.io/brand-yml/>
- [P8] <https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/brand/index.qmd>

Astral

- [A1] <https://github.com/astral-sh/ruff/blob/93cce734297dd055b0c5892e463065ae040aaac0/docs/stylesheets/extra.css>
- [A2] <https://github.com/astral-sh/uv/blob/02f0d85f2358964a18114c08cb2260cc06684c43/docs/stylesheets/extra.css>
- [A3] <https://github.com/astral-sh/ruff/blob/93cce734297dd055b0c5892e463065ae040aaac0/mkdocs.template.yml>
- [A4] <https://github.com/astral-sh/ruff/tree/93cce734297dd055b0c5892e463065ae040aaac0/assets>
- [A5] <https://astral.sh/brand> and <https://astral.sh/press> (both "not found")
- [A6] <https://github.com/astral-sh/ruff/blob/93cce734297dd055b0c5892e463065ae040aaac0/assets/badge/v2.json>

Standard Ebooks, Jupyter, Django, Design Tokens

- [S1] <https://standardebooks.org/manual/latest/10-art-and-images>
- [S2] <https://standardebooks.org/manual/latest/single-page>
- [J1] <https://github.com/jupyter/design/blob/969b623cd3b7428822a758952b8a7d6646fff658/brandguide/brand_guide.pdf>
- [J2] <https://github.com/jupyter/design/tree/969b623cd3b7428822a758952b8a7d6646fff658>
- [D1] <https://www.djangoproject.com/community/logos/>
- [T1] <https://www.designtokens.org/TR/2025.10/format/>
- [W1] <https://www.w3.org/TR/WCAG22/#contrast-minimum>
- [W2] <https://www.w3.org/TR/WCAG22/#non-text-contrast>

Links to GitHub files are pinned to the tag or commit that was read. Web pages cannot be pinned;
they were read on the date at the top.

[G1]: https://github.com/alphagov/govuk-frontend/blob/v6.6.0/packages/govuk-frontend/src/govuk/settings/_colours-palette--internal.scss
[G2]: https://github.com/alphagov/govuk-frontend/blob/v6.6.0/packages/govuk-frontend/src/govuk/settings/_colours-functional.scss
[G3]: https://github.com/alphagov/govuk-frontend/blob/v6.6.0/packages/govuk-frontend/src/govuk/settings/_typography-font.scss
[G4]: https://design-system.service.gov.uk/styles/colour/
[G5]: https://design-system.service.gov.uk/styles/typeface/
[G6]: https://design-system.service.gov.uk/styles/type-scale/
[G7]: https://brand.design-system.service.gov.uk/colour/govuk-blue
[G8]: https://brand.design-system.service.gov.uk/colour/print
[G9]: https://brand.design-system.service.gov.uk/logo-system/logo-elements
[G10]: https://brand.design-system.service.gov.uk/typography/print
[G11]: https://brand.design-system.service.gov.uk/sitemap/
[G12]: https://brand.design-system.service.gov.uk/introduction
[G13]: https://design-system.service.gov.uk/styles/
[G14]: https://github.com/alphagov/govuk-frontend/blob/v6.6.0/packages/govuk-frontend/src/govuk/settings/_custom-properties.scss
[G15]: https://brand.design-system.service.gov.uk/typography
[H1]: https://brand.github.com/foundations/color
[H2]: https://brand.github.com/foundations/typography
[H3]: https://brand.github.com/foundations/logo
[H4]: https://brand.github.com/foundations/accessibility
[H5]: https://brand.github.com/
[H6]: https://brand.github.com/brand-identity/voice-and-tone
[H7]: https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/src/tokens/base/color/light/light.json5
[H8]: https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/README.md
[H9]: https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/scripts/themes.config.ts
[H10]: https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/scripts/colorContrast.config.ts
[H11]: https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/contributor-docs/adrs/adr-010-color-contrast.md
[H12]: https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/src/tokens/functional/typography/font-stack.json5
[H13]: https://brand.github.com/guides/getting-started
[H14]: https://github.com/primer/primitives/blob/e484b61007d251589f298829ab5a817707023072/.github/workflows/a11y-contrast.yml
[M1]: https://github.com/mozilla/protocol-tokens/blob/edc087af2389edb2668aa829ca97b7cd59953f38/tokens/colors.yml
[M2]: https://github.com/mozilla/protocol-tokens/blob/edc087af2389edb2668aa829ca97b7cd59953f38/tokens/_aliases.yml
[M3]: https://github.com/mozilla/protocol-tokens/blob/edc087af2389edb2668aa829ca97b7cd59953f38/gulpfile/tasks/colors.js
[M4]: https://github.com/mozilla/protocol-tokens/blob/edc087af2389edb2668aa829ca97b7cd59953f38/CHANGELOG.md
[M5]: https://protocol.mozilla.org/docs/fundamentals/color
[M6]: https://protocol.mozilla.org/docs/fundamentals/typography
[M7]: https://protocol.mozilla.org/docs/fundamentals/brand-themes
[M8]: https://protocol.mozilla.org/docs/fundamentals/design-tokens
[M9]: https://blog.mozilla.org/en/mozilla/mozilla-brand-next-era-of-tech/
[M10]: https://mozilla.design/
[P1]: https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/inspiration/brand-guidelines/posit/_brand.yml
[P2]: https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/inspiration/brand-guidelines/posit/index.qmd
[P3]: https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/brand/color.qmd
[P4]: https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/brand/logo.qmd
[P5]: https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/brand/typography.qmd
[P6]: https://quarto.org/docs/authoring/brand.html
[P7]: https://posit-dev.github.io/brand-yml/
[P8]: https://github.com/posit-dev/brand-yml/blob/ffd9b0aec3ce75385abfb911907d2679479b9350/docs/brand/index.qmd
[A1]: https://github.com/astral-sh/ruff/blob/93cce734297dd055b0c5892e463065ae040aaac0/docs/stylesheets/extra.css
[A2]: https://github.com/astral-sh/uv/blob/02f0d85f2358964a18114c08cb2260cc06684c43/docs/stylesheets/extra.css
[A3]: https://github.com/astral-sh/ruff/blob/93cce734297dd055b0c5892e463065ae040aaac0/mkdocs.template.yml
[A4]: https://github.com/astral-sh/ruff/tree/93cce734297dd055b0c5892e463065ae040aaac0/assets
[A5]: https://astral.sh/brand
[A6]: https://github.com/astral-sh/ruff/blob/93cce734297dd055b0c5892e463065ae040aaac0/assets/badge/v2.json
[S1]: https://standardebooks.org/manual/latest/10-art-and-images
[S2]: https://standardebooks.org/manual/latest/single-page
[J1]: https://github.com/jupyter/design/blob/969b623cd3b7428822a758952b8a7d6646fff658/brandguide/brand_guide.pdf
[J2]: https://github.com/jupyter/design/tree/969b623cd3b7428822a758952b8a7d6646fff658
[D1]: https://www.djangoproject.com/community/logos/
[T1]: https://www.designtokens.org/TR/2025.10/format/
[W1]: https://www.w3.org/TR/WCAG22/#contrast-minimum
[W2]: https://www.w3.org/TR/WCAG22/#non-text-contrast
