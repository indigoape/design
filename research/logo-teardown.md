# Teardown: simple animal marks

Part of issue #1, the logo item. Sources read on 13 December 2026.

**Question:** how many shapes and colours can a geometric animal mark have and still work at
favicon size (16 px), and which poses do such marks use? An answer is a range for each, so the
first Indigo Ape concepts can be held to it.

**Not decided here:** the logo itself. This sets limits for the first round of concepts.

## References

Ten well-known marks that are an animal (or an animal's head), flat, and used as an icon.
Seven are simple; three are more detailed and are there to show where favicon size breaks.

| Reference | Why chosen |
| --- | --- |
| GitLab (tanuki) | Head built from triangles and polygons: the polygon construction |
| GitHub (Octocat, mark) | Whole figure, front-facing, cut out of a circle |
| Swift (bird) | Whole body, side profile, in a rounded square |
| Bluesky (butterfly) | Whole body, front, one shape |
| Puma (leaping cat) | Whole body, side profile, one shape, in print on clothing for decades |
| DuckDB (duck) | The most reduced: a head from a circle, a dot and a rounded bar |
| Docker (whale) | Whole body, side profile; the current mark is one shape |
| Ollama (llama) | **More detail:** whole body front, drawn as lines |
| PostgreSQL (elephant) | **More detail:** head, outlined, three colours |
| Mailchimp (Freddie) | **More detail:** head with face features |

## Measures

| Measure | Unit | How counted |
| --- | --- | --- |
| Regions | count | Separate closed shapes in the one-colour mark: the number of subpaths (move-to commands) in its [Simple Icons] drawing. A hole counts as one, so a ring is 2 |
| Colours | count | Colours in the full-colour mark, background tile included if the mark is always shown on one |
| Body | whole / head | Whether the mark shows the whole animal |
| Pose | name | Front, side profile, and what the animal is doing |
| Container | yes / no | Whether the mark sits in a circle or square |
| Works at 16 px | yes / partly / no | The one-colour mark drawn at 16 by 16 px in Chrome and enlarged with no smoothing; "yes" if the animal still reads |

Grades follow the evidence-led-design skill: **A** counted from the work's own files, **B**
measured by hand from the work, **C** from a secondary source, **D** estimated (how is given).

## Data

Simple Icons at commit `7dad6e3` (`develop`, 13 Dec 2026). Its icon data is CC0; the marks
themselves are trade marks of their owners. Nothing from the references is copied into this
repo: only the counts below.

| Reference | Regions (A) | Colours | Body (B) | Pose (B) | Container (B) | 16 px (B) |
| --- | --- | --- | --- | --- | --- | --- |
| GitLab | 1 | 3 (D) | head | front | no | yes |
| GitHub | 1 | 1 (D) | whole | front, seated figure | circle | yes |
| Swift | 2 | 2 (D) | whole | side, flying | rounded square | yes |
| Bluesky | 1 | 1 (D) | whole | front, wings open | no | yes |
| Puma | 1 | 1 (D) | whole | side, leaping | no | yes, thin |
| DuckDB | 3 | 2 (D) | head | side | circle | yes |
| Docker | 1 | 1 (D) | whole | side, swimming | no | yes |
| Ollama | 8 | 1 (D) | whole | front, standing | no | partly: ears read, face goes |
| PostgreSQL | 10 | 3 (C) | head | front | no | no: outline lines merge |
| Mailchimp | 11 | 2 (D) | head | three-quarter | no | no: face features merge |

Sources and notes:

- **Regions:** counted with a regular expression over each icon's path in
  [Simple Icons] (`icons/<slug>.svg`), read through the GitHub API. Simple Icons redraws every
  mark in one colour, so inner colour borders (GitLab's facets) are not counted.
- **Colours, grade D:** taken from the full-colour marks as each brand shows them on its own
  site and in its Simple Icons brand colour; not checked against each brand's logo files in this
  pass. PostgreSQL is grade C: its [logo page][pg] offers "a 3-colour elephant" and one-colour
  versions in black, blue and white.
- **Body, pose, container, 16 px:** by hand from the Simple Icons drawings rendered in Chrome
  (from `cdn.simpleicons.org`) at 64, 32 and 16 px, the 16 px row enlarged four times with no
  smoothing. Viewed only; no image was saved.
- **Every reference has a one-colour version** (each is in Simple Icons, which is one colour by
  rule).

## Ranges

| Measure | Low | Middle | High |
| --- | --- | --- | --- |
| Regions, all ten | 1 | 1.5 (median) | 11 |
| Regions, the seven that work at 16 px | 1 | 1 | 3 |
| Regions, the three that do not fully work | 8 | 10 | 11 |
| Colours, all ten | 1 | 1.5 (median) | 3 |
| Colours, the seven that work at 16 px | 1 | 1 | 3 (GitLab) |
| Whole body | 6 of 10 | | |
| Side profile | 4 of 10 (all whole-body except DuckDB) | | |
| In a container | 3 of 10 | | |

## Agree (rules)

1. **At most 3 regions.** Every mark with 1 to 3 regions reads at 16 px; every mark with 8 or
   more loses its face or its lines. There is nothing between 3 and 8 to measure, so 3 is the
   limit the evidence supports, not a hard edge.
2. **One colour carries the mark.** Six of ten are one colour, and all ten have a one-colour
   version. Where a second colour appears it is a background tile (Swift) or a fill behind the
   shape (DuckDB), not detail inside the animal. GitLab's three oranges are close tints of one
   hue.
3. **Solid shapes, not lines.** The two that fail at 16 px (PostgreSQL, Mailchimp) and the one
   that partly fails (Ollama) draw with outlines. The seven that work are solid silhouettes with
   at most a hole or two.

## Differ (choices)

| Measure | Trade-off |
| --- | --- |
| Whole body or head | Whole body (6) gives a pose and a story; a head (4) fills a small square better, so it is larger at 16 px |
| Front or side | Front (6) is symmetric and calm and fills a square; side (4) shows movement but leaves empty corners in a square avatar |
| Container | A circle or square (3) gives a fixed outline at small size and a ready avatar; without one (7) the animal's own shape is the outline and prints alone on a t-shirt |

## Where we sit

| Measure | Our value | Reason |
| --- | --- | --- |
| Regions | 1 to 3 per concept | Rule 1. The build measures it from the rendered mark and stops above 3 |
| Colours | 1 (Indigo), one concept tries 2 | Rule 2, and decision 0001 gives the mark Indigo. One concept adds a Double Yellow face, to show the owner what a second colour does; it falls back to one colour on dark and in monochrome |
| Body | whole | The owner's direction: "the whole ape in form, not only the face" |
| Pose | front seated, knuckle-walking, side profile, sitting with an arm raised | A spread across the choice above, so the owner can see the trade-off |
| Container | none | So the ape prints alone on a t-shirt or sticker. Could be added later for the avatar |

## Open

- Colour counts are grade D for nine of ten: check against each brand's logo files if the
  count matters later.
- The 16 px judgement is one person's reading. A second reader, or a test with people who do not
  know the marks, would firm it up.
- Not measured: minimum sizes and clear space in each brand's guidelines. Needed for the final
  logo, not for concepts.

[Simple Icons]: https://github.com/simple-icons/simple-icons
[pg]: https://wiki.postgresql.org/wiki/Logo
