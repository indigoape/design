# Changelog

Changes to the design tokens in [`tokens/tokens.json`](tokens/tokens.json). The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html): a removed or renamed token, or a
changed value, is a major change once 1.0.0 is out. Until then, any release may change values.

## [0.1.1] - 2026-12-12

### Changed

- `font`: accepted. The owner chose option C of [decision 0002](decisions/0002-typography.md)
  (Source Sans 3, Source Serif 4, Source Code Pro). The values are unchanged; only the status
  moves from proposed to accepted.

## [0.1.0] - 2026-12-12

### Added

- `color`: the 12 named values of [decision 0001](decisions/0001-brand-palette.md) (accepted),
  with hex, sRGB components and, for the values that print, CMYK.
- `role.light` and `role.dark`: the roles decision 0001 names, as aliases. Success and warning
  are left out, because decision 0001 does not settle them.
- `font`: heading, text and monospace families, a symbol fallback, and three weights, from
  option C of [decision 0002](decisions/0002-typography.md). **Proposed, not decided:** these
  may change when the owner chooses.
