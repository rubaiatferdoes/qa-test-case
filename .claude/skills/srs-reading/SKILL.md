---
name: srs-reading
description: How to read the extracted text of a requirement document (SRS, BRD, FRD, technical scope, change request) — citation markers, headings, tables, images placed in the text, callouts drawn on screenshots, repeated pictures, scanned PDFs — and how to cite every fact as DOC-nnn §section. Use whenever an agent reads projects/<project>/extracted/.
---

# Reading a requirement document

`/srs:setup` turned every file in `inputs/` into `extracted/<NN>_<file>.txt`
(+ `extracted/<NN>_media/` for pictures, `extracted/manifest.json` for the list).
Read the **extract**, never the original file.

## 1. What the markers mean

| Marker in the extract | Meaning | How to cite it |
|---|---|---|
| `# 2.1 Title` (1–6 `#`) | A heading. Everything below it, up to the next heading, is that section | `DOC-001 §2.1` |
| `- text` | A list item (one bullet = one statement — usually one requirement or rule) | `DOC-001 §2.1 #3` (3rd bullet) |
| plain line under a heading | A paragraph | `DOC-001 §1 #2` — `#n` counts paragraphs and bullets together, in order, under that heading |
| `[Table 2]` + rows | A table. Row 1 is the header | `DOC-001 §2.6 Table 2 row "FP-4108"` |
| `=== page 4 ===` | A PDF page | `DOC-001 §page 4` |
| `[Sheet!C14] value` | An Excel cell | `DOC-001 §Sheet!C14` |
| `[image: image2.png]` | A picture **at this place** in the document. Open `extracted/<NN>_media/image2.png` with Read | `DOC-001 §4 image2` |
| `[image: … — SAME picture as the one after "…"]` | The document **reuses** a picture. A "New UI" that shows the same picture as the "Existing UI" does **not** show the change | finding — see §3 |
| `[callout: text]` | A text box drawn on or next to a picture (an arrow label). It describes the picture; it is not body text. **What it points at is lost** (also in the saved picture): tie it to a field only when its own words name the field, otherwise raise a `Q-` | `DOC-001 §4 callout "Dropdown for existing DAD"` |

## 2. Rules

1. **Open every picture.** Screens, fields, buttons and messages in
   screenshots are requirements evidence too. Note each screen's name and
   visible fields; they become `SCR-` rows.
2. **Cite everything** as `DOC-nnn §<where>`. A statement you cannot cite is
   not a requirement — it is an assumption or a question.
3. **Quote, don't paraphrase, anything a tester must match**: field labels,
   button names, messages, codes (`FP-4101`), numbers and limits.
4. **The document's own hedges are findings.** Phrases like "not specified",
   "requires confirmation", "to be confirmed", "TBD", "if needed", "etc.",
   "as applicable" mark a gap the author already knows about → one `Q-` each.
5. **Version and date.** Look for them in the title block, header table or
   change log. Not found → `ASSUMPTION — verify (version/date not stated)`.
6. Read the whole document before writing anything: acceptance criteria and
   out-of-scope lists at the end often change how the start reads.

## 3. Pictures that do not prove what they claim

| What you see | What to write |
|---|---|
| "After change" picture identical to "before change" (`SAME picture`) | `SCR-` Change stays `changed` (an existing screen); its NEW fields come from the **text and callouts only**; testability finding "the new UI is not shown" + `Q-` asking for the real screen |
| A callout names a control the picture does not show | Field listed with source = the callout, `Partly` testable |
| Screenshot with real names or account numbers | Never copy them. Write placeholders |
| Scanned PDF (manifest `warning: almost no text`) | Read the page images; say so in the Documents table |
