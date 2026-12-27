# Field validation checklist — every field, every kind

Used by `/srs:analyze` (field inventory), `/srs:plan` (validation scenarios),
`/srs:cases` (data rows) and `/srs:review` (R3).

**Every field the change adds, changes or makes conditional gets validation
coverage** — even when the document says nothing about its format. The
document decides the expected result; when it is silent the row is still
tested, with `ASSUMPTION — verify (Q-nnn)`.

## 1. Classes every field gets (G — generic)

| # | Class | Inputs to try | Expected when the document is silent |
|---|---|---|---|
| G1 | Mandatory | leave empty / only spaces, then save | ASSUMPTION (Q): save is blocked and the field is marked or a message is shown |
| G2 | Valid value | one typical valid value | value is accepted and saved as typed |
| G3 | Leading / trailing spaces | `  qa-value  ` | ASSUMPTION (Q): spaces are trimmed or the value is rejected — never saved with hidden spaces |
| G4 | Special characters | `' " < > ; % & \` | value is rejected or saved as plain text; the screen does not break; **no system error page** |
| G5 | Paste | paste a valid and an invalid value | same result as typing it |
| G6 | Server-side check | the same invalid value reaching the server another way (API, import, edited request — see the security checklist S5) | ASSUMPTION (Q): the server rejects it too |
| G7 | Error message | any invalid value | a message is shown near the field or at the top; the tester can correct the value and continue without losing the other entries |

## 2. Extra classes by field kind

| Kind | Classes to add | Typical inputs |
|---|---|---|
| **Amount / number** | A1 zero · A2 negative · A3 letters · A4 more decimals than the currency allows · A5 smallest unit (0.01) · A6 very large value (beyond 15 digits) · A7 thousand separators / leading zeros · A8 each document limit at **min−1 / min / max / max+1** and each comparison at **below / equal / above** | `0`, `-1`, `abc`, `10.123`, `0.01`, `9999999999999999`, `1,000.00`, `0001000` |
| **Free text** (name, remarks) | T1 max length − 1 / max / max + 1 · T2 one character · T3 digits only · T4 non-English characters | `qa-` + n characters |
| **Account / reference number** | N1 wrong length · N2 letters · N3 a number that does not exist · N4 a real account of the **wrong type** · N5 an account in each status (active, dormant, frozen / blocked, closed, under lien) · N6 another customer's or another branch's account | `<a non-DAD account>`, `<a closed DAD account>` |
| **Dropdown / list** | L1 nothing selected · L2 what the list contains (only the right records, right customer, right status) · L3 empty list (no record exists) · L4 a value typed that is not in the list · L5 list order and the text shown per item | `<a customer with no DAD account>` |
| **Option / checkbox / radio** | O1 default state when the screen opens · O2 each option chosen · O3 switch back and forth before saving (only the last choice is saved) · O4 fields shown / hidden / enabled per option | — |
| **Dependent field** (required only when another is filled) | D1 condition true + field empty · D2 condition false + field empty · D3 condition changed after the field was filled | BTB amount entered → DAD required |
| **Auto-loaded / read-only field** | R1 the right value loads · R2 the field cannot be edited · R3 the value is still right after reload and after authorisation | DAD loaded from FP-4101 |
| **Date** | E1 past / today / future · E2 invalid date (31/02) · E3 wrong format · E4 holiday / non-working day (only when the document mentions value dates) | — |
| **Currency** | C1 same currency as the account · C2 a different currency · C3 a currency with 0 or 3 decimals | — |

## 3. Cross-field validation

| # | Check | Example |
|---|---|---|
| X1 | Two fields that must differ | source DAD = destination DAD |
| X2 | Two fields that must match | payment currency vs account currency |
| X3 | A comparison between fields | credit amount vs BTB entitlement (below / equal / above) |
| X4 | An amount against a balance | transfer amount > available balance |
| X5 | A value changed after a dependent value was set | BTB amount cleared after a DAD was linked |

## 4. How the plan turns this into scenarios

- **One validation scenario per field** = all its invalid classes as data
  rows (category `validation`, technique `equivalence + boundary`). A field
  with a document limit or comparison also gets its `boundary` scenario.
- Only the classes that **apply to the field kind**. A dropdown has no
  "letters" row; a read-only field has no "max length" row.
- Each row's "What should happen" comes from the document; otherwise
  `ASSUMPTION — verify (Q-nnn)`. **Group the missing formats into one Q**
  with a lettered part per field (min, max, decimals, mandatory, characters).
- Never invent a number: a `max length` or `max amount` row the document
  does not give is written as "the longest value the field allows (Q-nnn)",
  not as a made-up number.
- Priority: field of a P0 control (amount compared, account checked) → P1;
  any other field → P2. G4 special characters on a money screen → P1.
