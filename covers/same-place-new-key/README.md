# Cover: Same place, new key

The EPUB and Apple Books cover for *Same place, new key*
([indigoape/music-handbook](https://github.com/indigoape/music-handbook)), by Indigo Ape.

![The cover](cover.jpg)

| File | What |
| --- | --- |
| `cover.svg` | The source: editable text, fonts named, and the logo space as a marked placeholder group (`data-role="logo-space"`) |
| `cover-outlined.svg` | Export: text turned into outlines, so the EPUB needs no fonts. No placeholder |
| `cover.jpg` | Export for the EPUB and Apple Books: 1400 by 2100 px, RGB, sRGB profile, JPEG quality 92. Rendered from `cover-outlined.svg` with no fonts loaded |
| `cover.json` | The text, the size, the drafts, and which draft was chosen |
| `drafts/` | Every draft, kept as the record of the choice, with `contrast.md` and a contact sheet |

## The chosen draft: 5b

The owner chose draft 5b on [PR 5](https://github.com/indigoape/design/pull/5) on
12 December 2026, with the subtitle "From pentatonic shapes to major, minor and
sixth-diminished scales". The book will add that subtitle to its own repo once it is settled.

Why, in the owner's words from the review: the cover should "encompass the book in one
visualisation on the circle of fifths, without making it fussy". So the circle shows the whole
book in one picture:

* **Twelve keys on the circle of fifths**, C at the top, clockwise.
* **Colour tiers, 5 → 7 → 8 notes:** the pentatonic shapes, the book's hook, in Double Yellow
  (C G D A E); the two notes that make the major scale in Liver Patina (F, B); the flat 6 that
  makes the sixth-diminished scale in Dock Red (Ab). The other four keys are small grey dots.
  Minor scales are the relative minors of the same notes, so they need no mark.
* **The diminished square:** a thin line through B D F Ab, the diminished seventh that the
  sixth-diminished scale (Barry Harris's idea) alternates with C6. On the circle of fifths it
  is a square.

Every text pair passes WCAG 2.2 AA at 4.5:1, and every graphic that carries meaning passes
3:1. Double Yellow dots have a dark outline, because Double Yellow on the pale page is only
1.58:1. See [`drafts/contrast.md`](drafts/contrast.md).

## The logo

**The exports leave the yellow band clean.** The logo is not drawn yet. Only `cover.svg` keeps
the dashed "LOGO SPACE" box, in the band at the top right. Once the logo is drawn, it goes in
that space, and the exports are built again.

## Fonts

Source Sans 3 (title and author) and Source Serif 4 (subtitle), by Adobe, under the
[SIL Open Font License 1.1](https://openfontlicense.org/), from
[google/fonts](https://github.com/google/fonts) at the commit pinned in
[`../scripts/fonts.json`](../scripts/fonts.json). The OFL allows the glyph outlines in
`cover-outlined.svg` and the pixels in `cover.jpg`. No font files are in this repo.

The typeface is still a proposal ([decision 0002](../../decisions/0002-typography.md),
**Proposed**). If the owner chooses another option, change the font tokens and rebuild.

## Rebuild

From the repo root, with Google Chrome installed:

```sh
FONTS=/tmp/indigoape-fonts                 # any folder outside the repo
uv run covers/scripts/fetch_fonts.py "$FONTS"
uv run covers/scripts/build.py covers/same-place-new-key "$FONTS"
```

This redraws every draft, checks contrast, and writes `cover.svg`, `cover-outlined.svg` and
`cover.jpg` from the draft named under `"cover"` in `cover.json`.
