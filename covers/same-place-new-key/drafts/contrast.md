# Cover drafts: contrast

Written by `covers/scripts/build.py`. WCAG 2.2 contrast ratio for every text pair on each
draft. AA needs 4.5:1 for normal text and 3:1 for large text (criterion 1.4.3); the build
holds every cover text to 4.5:1, so all of it would pass even at small sizes. Graphics that
carry meaning (the dots and lines of the circle) need 3:1 (criterion 1.4.11).

| Draft | Element | Colour | On | Ratio | Needs | AA |
| --- | --- | --- | --- | --- | --- | --- |
| 1-double-yellow | title | flag `#f9f6f2` | liver-patina `#185b58` | 7.28 | 4.5 | pass |
| 1-double-yellow | subtitle | flag `#f9f6f2` | liver-patina `#185b58` | 7.28 | 4.5 | pass |
| 1-double-yellow | author | double-yellow `#f8bd2c` | liver-patina `#185b58` | 4.60 | 4.5 | pass |
| 1-double-yellow | logo-space label | flag `#f9f6f2` | liver-patina `#185b58` | 7.28 | 4.5 | pass |
| 1-double-yellow | double yellow lines | double-yellow `#f8bd2c` | liver-patina `#185b58` | 4.60 | 3 | pass |
| 2-flag-page | title | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 4.5 | pass |
| 2-flag-page | subtitle | pitch `#120f0d` | flag `#f9f6f2` | 17.72 | 4.5 | pass |
| 2-flag-page | author | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 2-flag-page | logo-space label | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 2-flag-page | rule | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |
| 3-twelve-steps | title | flag `#f9f6f2` | wet-tarmac `#201c1b` | 15.68 | 4.5 | pass |
| 3-twelve-steps | subtitle | kerb `#d6d0c7` | wet-tarmac `#201c1b` | 11.02 | 4.5 | pass |
| 3-twelve-steps | author | double-yellow `#f8bd2c` | wet-tarmac `#201c1b` | 9.90 | 4.5 | pass |
| 3-twelve-steps | logo-space label | kerb `#d6d0c7` | wet-tarmac `#201c1b` | 11.02 | 4.5 | pass |
| 3-twelve-steps | pentatonic dots | double-yellow `#f8bd2c` | wet-tarmac `#201c1b` | 9.90 | 3 | pass |
| 3-twelve-steps | other dots | liver-patina-tint `#81c6c1` | wet-tarmac `#201c1b` | 8.67 | 3 | pass |
| 3-twelve-steps | ring | grit `#736d69` | wet-tarmac `#201c1b` | 3.31 | 3 | pass |
| 4a-band-and-circle | title | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 4.5 | pass |
| 4a-band-and-circle | subtitle | pitch `#120f0d` | flag `#f9f6f2` | 17.72 | 4.5 | pass |
| 4a-band-and-circle | author | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 4a-band-and-circle | logo-space label | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 4a-band-and-circle | pentatonic dot outline | pitch `#120f0d` | flag `#f9f6f2` | 17.72 | 3 | pass |
| 4a-band-and-circle | other dots | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |
| 4a-band-and-circle | ring | grit `#736d69` | flag `#f9f6f2` | 4.73 | 3 | pass |
| 4a-band-and-circle | rule | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |
| 4a-band-and-circle | seven-note outline | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |
| 4b-band-and-circle | title | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 4.5 | pass |
| 4b-band-and-circle | subtitle | pitch `#120f0d` | flag `#f9f6f2` | 17.72 | 4.5 | pass |
| 4b-band-and-circle | author | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 4b-band-and-circle | logo-space label | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 4b-band-and-circle | pentatonic dot outline | pitch `#120f0d` | flag `#f9f6f2` | 17.72 | 3 | pass |
| 4b-band-and-circle | other dots | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |
| 4b-band-and-circle | ring | grit `#736d69` | flag `#f9f6f2` | 4.73 | 3 | pass |
| 4b-band-and-circle | rule | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |
| 4c-band-and-circle | title | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 4.5 | pass |
| 4c-band-and-circle | subtitle | pitch `#120f0d` | flag `#f9f6f2` | 17.72 | 4.5 | pass |
| 4c-band-and-circle | author | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 4c-band-and-circle | logo-space label | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 4c-band-and-circle | pentatonic dot outline | pitch `#120f0d` | flag `#f9f6f2` | 17.72 | 3 | pass |
| 4c-band-and-circle | other dots | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |
| 4c-band-and-circle | ring | grit `#736d69` | flag `#f9f6f2` | 4.73 | 3 | pass |
| 4c-band-and-circle | rule | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |
| 5a-band-and-tiers | title | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 4.5 | pass |
| 5a-band-and-tiers | subtitle | pitch `#120f0d` | flag `#f9f6f2` | 17.72 | 4.5 | pass |
| 5a-band-and-tiers | author | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 5a-band-and-tiers | logo-space label | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 5a-band-and-tiers | pentatonic dot outline | pitch `#120f0d` | flag `#f9f6f2` | 17.72 | 3 | pass |
| 5a-band-and-tiers | major-scale dots | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |
| 5a-band-and-tiers | flat-6 dot | dock-red `#af2e13` | flag `#f9f6f2` | 6.05 | 3 | pass |
| 5a-band-and-tiers | other keys | grit `#736d69` | flag `#f9f6f2` | 4.73 | 3 | pass |
| 5a-band-and-tiers | rule | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |
| 5b-band-tiers-square | title | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 4.5 | pass |
| 5b-band-tiers-square | subtitle | pitch `#120f0d` | flag `#f9f6f2` | 17.72 | 4.5 | pass |
| 5b-band-tiers-square | author | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 5b-band-tiers-square | logo-space label | pitch `#120f0d` | double-yellow `#f8bd2c` | 11.19 | 4.5 | pass |
| 5b-band-tiers-square | pentatonic dot outline | pitch `#120f0d` | flag `#f9f6f2` | 17.72 | 3 | pass |
| 5b-band-tiers-square | major-scale dots | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |
| 5b-band-tiers-square | flat-6 dot | dock-red `#af2e13` | flag `#f9f6f2` | 6.05 | 3 | pass |
| 5b-band-tiers-square | other keys | grit `#736d69` | flag `#f9f6f2` | 4.73 | 3 | pass |
| 5b-band-tiers-square | diminished square | grit `#736d69` | flag `#f9f6f2` | 4.73 | 3 | pass |
| 5b-band-tiers-square | rule | liver-patina `#185b58` | flag `#f9f6f2` | 7.28 | 3 | pass |

## Decorative colours

Colours drawn that carry no meaning of their own, so need no ratio. The build fails if the
drawn SVG uses any colour not in a pair above or in this list.

| Draft | Use | Colour | Why |
| --- | --- | --- | --- |
| 4a-band-and-circle | pentatonic dot fill | double-yellow `#f8bd2c` | 1.58:1 on Flag; the Pitch outline carries the shape |
| 4b-band-and-circle | pentatonic dot fill | double-yellow `#f8bd2c` | 1.58:1 on Flag; the Pitch outline carries the shape |
| 4c-band-and-circle | pentatonic dot fill | double-yellow `#f8bd2c` | 1.58:1 on Flag; the Pitch outline carries the shape |
| 5a-band-and-tiers | pentatonic dot fill | double-yellow `#f8bd2c` | 1.58:1 on Flag; the Pitch outline carries the shape |
| 5a-band-and-tiers | ring | kerb `#d6d0c7` | a guide only; the dots carry the meaning |
| 5b-band-tiers-square | pentatonic dot fill | double-yellow `#f8bd2c` | 1.58:1 on Flag; the Pitch outline carries the shape |
| 5b-band-tiers-square | ring | kerb `#d6d0c7` | a guide only; the dots carry the meaning |
