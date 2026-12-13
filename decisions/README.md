# Decisions

Decision records for Indigo Ape design, in [MADR 4.0.0](https://adr.github.io/madr/) form.

| No. | Decision | Status | Date |
| --- | --- | --- | --- |
| [0001](0001-brand-palette.md) | Brand palette: which Liverpool colours lead, and where indigo sits | **Accepted** | 2026-12-12 |
| [0002](0002-typography.md) | Typography: which open-licence faces set headings, text and code | **Accepted** | 2026-12-12 |
| [0003](0003-logo.md) | Logo: a chimpanzee bust with one hand raised, framed and frameless | **Accepted** | 2026-12-13 |

## How decisions work

1. **A decision is proposed in a pull request.** The record is `decisions/NNNN-slug.md`. Its
   status line, under the title, reads "Status: **Proposed**". It sets out the question, the
   options, the evidence and a recommendation, and it gets a row in the index above. Previews
   and other material for the options go in `decisions/proposals/<slug>/`.
2. **The owner chooses in the review.** Until then the record's outcome says "not decided". It
   never names a chosen option on the owner's behalf.
3. **The status is set to accepted before the merge.** The same pull request is updated with
   the chosen option and the reason. The status line becomes "Status: **Accepted** by the owner
   on <date>", and the index row is changed to match.
4. **Before merging, links point at `main` (relative).** A record may link to files on another
   branch while the pull requests it depends on are open. Those branch URLs break once the
   branch is deleted. So every such link is changed to a relative link to the file on `main`
   before the record merges, and the pull request lists them until then.
5. **A changed decision gets a new record** that supersedes the old one. The old record stays,
   with its status line changed to "Status: **Superseded** by NNNN". Records are never deleted,
   and numbers are never reused.

The status is written in two places, and they are kept in step: the status line under the
record's title, and the record's row in the index above. It is not in the front matter.
