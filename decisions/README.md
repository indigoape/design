# Decisions

Decision records for Indigo Ape design, in [MADR 4.0.0](https://adr.github.io/madr/) form.

| No. | Decision | Status | Date |
| --- | --- | --- | --- |
| [0001](0001-brand-palette.md) | Brand palette: which Liverpool colours lead, and where indigo sits | **Proposed** | 2026-12-12 |

## How decisions work

1. **A decision is proposed in a pull request.** The record is `decisions/NNNN-slug.md`. Its
   status line, under the title, reads "Status: **Proposed**". It sets out the question, the
   options, the evidence and a recommendation, and it gets a row in the index above. Previews
   and other material for the options go in `decisions/proposals/<slug>/`.
2. **The owner chooses in the review.** Until then the record's outcome says "not decided". It
   never names a chosen option on the owner's behalf.
3. **The status is set to accepted before the merge.** The same pull request is updated with
   the chosen option and the reason. The status line becomes "Status: **Accepted** by the owner
   on <date>", and the front matter and the index are changed to match. Then it is merged.
4. **A changed decision gets a new record** that supersedes the old one. The old record stays,
   with its status line changed to "Status: **Superseded** by NNNN". Records are never deleted,
   and numbers are never reused.
