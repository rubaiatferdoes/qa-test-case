---
name: manual-test-case
description: Write manual test cases (UI and API) from the approved coverage matrix — one Markdown file per TC-, one expected result per case, written so a junior QA can run it without asking — with module indexes and an overall index holding the requirement traceability matrix. Use for /srs:cases or whenever manual test cases are written or revised.
---

# Manual Test Cases (Stage 3)

**Goal:** every active scenario in the approved coverage matrix becomes a
case a junior QA can run on the test environment without asking anyone,
and that still makes sense to the business analyst who reads it.

**Input (approved):** `plan/coverage-matrix.json`, `plan/test-plan.md`,
`analysis/requirements.md`, `analysis/questions.md`, and in SRS + URL mode
`observation/app-vs-srs.md` (for exact labels and navigation).
**Output:**

```
test-cases/
├── README.md                    overall index + RTM   — templates/overall-index-template.md
└── <module-slug>/                one folder per module (slug from the analysis)
    ├── README.md                module index: how to open each screen, roles, data to prepare
    │                                                  — templates/module-index-template.md
    └── <operation>/             one folder per operation: the screen / fast path / API / path
        │                        the case runs on, snake_case (fp_4108, dad_to_dad_transfer)
        └── TC-007-bill-realization-credit-equal-to-entitlement.md
                                 one case — templates/tc-ui-template.md or tc-api-template.md
```

A case that spans several operations (e.g. link in FP-4101, check in FP-4068)
goes in the folder of the operation where it **ends** — where its expected
result is checked — inside the module that owns that operation (the
scenario's `module` / `operation`). A scenario's `repeat_on` screens become
extra rows of the same case ("Repeat steps 2–6 on FP-4102"). Every operation folder's cases are listed in the module
README, grouped by operation. The front matter carries `operation:` too.

The framework stops here: manual test cases are the final output.

## 1. One scenario → one case (usually)

- One case proves **one thing**. Several inputs of the same scenario
  (below / equal / above; three invalid values) stay in ONE case as rows of
  its **Test data** table, each with its own "What should happen".
- A scenario that must be repeated on several screens with identical steps
  stays one case with a "Repeat on" line; different steps → separate cases.
- Each case is **independent**: its preconditions say what must exist; it
  never relies on another case having run.
- File name `TC-<nnn>-<short-title-kebab>.md`. Numbers are per project,
  global across modules, never reused (next free number).

## 2. Front matter (exact — scripts read it)

```yaml
id: TC-007
title: Bill realization accepts a credit amount equal to the BTB entitlement
module: bill_realization
operation: fp_4108           # the folder the file is in
screen: [SCR-003, SCR-004]
layer: UI                    # UI | API
type: boundary               # positive | negative | validation | boundary | state | decision | permission | audit | regression | integration | security | data | e2e
priority: P0
user: maker                  # the role that runs it
requirements: [REQ-005, BR-008]
scenarios: [SC-012]
status: draft
```

## 3. The body — follow the template exactly

| Section | Rules |
|---|---|
| Line under the title | Priority (High P0/P1 · Medium P2 · Low P3) · Type · Screen · Requirement |
| **Preconditions** | Checklist: who logs in (role, from `.env` — never the value), what record must exist and **how to get one** in plain words, which screen to open (module README has the navigation) |
| **Test data** | Only the values this case sets. Placeholders for real records (`<a DAD account linked to the BTB LC>`). Typed names start with `qa-`. Data-driven → a table: # · input · What should happen |
| **Steps** | Numbered, one action per line, screen words in **bold** exactly as the document (or the app, SRS + URL) shows them. Last step: Cleanup (what to undo, or "nothing to undo — the transaction was not saved") |
| **Expected result** | **One** result for the whole case: what the tester sees at the end — message, field state, saved value, record created. Data-driven: "Each row shows what its 'What should happen' says." |
| **Note** | Only `ASSUMPTION — verify (Q-nnn): <one line>` items, or a one-line "why this result" when it looks surprising. Otherwise `none` |

**API cases** (only when the document describes an API): the step IS the
call — method, `<APP_URL>/path`, headers by name, the full body; how to get a
token in Preconditions; expected status code **with its name** and what the
body shows; never a 5xx.

**Practical rules**

| Situation | Write |
|---|---|
| The document never names the button / action (save, authorise, reject) | A plain verb, **not bold** ("save the realization"), plus the Note line with its Q- |
| A record the tester cannot undo (authorised transaction, created account) | Cleanup: "write the reference in your run notes and give it to your lead" — never ask the tester to reverse or delete it |
| A second role is needed (authoriser) | Preconditions: "a second user who can authorise (ask your lead)" |
| A `repeat_on` screen that does not fit (different steps) | Do not repeat; one Note line: "Not repeated on <screen> — <reason> (Q-nnn)" |
| Module README "Blocked by" | Only open Q- with Blocking = Yes |
| A Test data row whose values come from a question, not the document | Do not add it; the row belongs to the answer of that Q- |

## 3a. Validation, negative and security cases

| Type | How to write it |
|---|---|
| `validation` | One case per field. **Test data** table: one row per class from [field-validation-checklist.md](../test-strategy/references/field-validation-checklist.md) that the scenario lists — # · class (e.g. "G1 empty", "A2 negative") · value to type · What should happen. Steps: fill every **other** field with a valid value first, then for each row type the value, try to save, read the message, clear the field. A limit the document does not give → "the longest value the field allows (Q-nnn)", never a made-up number |
| `negative` | One case per way to break the rule (or rows, when the steps are identical). The Expected result says what is **not** done (not saved / not processed / no account created) **and** what the tester sees |
| `security` / `permission` | Follow [security-checklist.md](../test-strategy/references/security-checklist.md). Name the role to log in as and how it differs from the allowed one. S5 (edited request): Preconditions "a tester who can use the browser developer tools (ask your lead)"; steps name the request and the value to change in plain words. S6: only the harmless strings in the checklist |

Every one of these ends with the same last line in **Expected result**:
"No system error page, code 500 or technical text is shown."

## 4. Where expected results come from

| Situation | Expected result |
|---|---|
| The document states it | Copy it exactly (message text, field name, value) |
| A `Q-` was answered | Use the answer |
| The document states the rule but not the wording ("display an error") | "The transaction is blocked and an error message is shown" + Note `ASSUMPTION — verify (Q-nnn): exact message not specified` |
| The app shows it but the document does not (SRS + URL) | Never an expected result. Label only, or Note + Q- |
| Nothing settles it | Write the case, mark the open point in Note with its `Q-`. Never pick silently |
| A 5xx / crash | Never expected. "If you see a system error page or code 500, that is a bug — report it" |

## 5. Plain words (a junior reads it, a BA signs it)

- Never: "works correctly", "as expected", "properly", "appropriate", "etc.",
  selectors, framework jargon, file paths, section numbers of CLAUDE.md.
- Explain an abbreviation once per case or link the module README glossary.
- No URL, user name or password — `<APP_URL>`, "log in as the maker user
  (`APP_USER` in `.env`, or ask your lead)".
- No "Actual result" or "Pass/Fail" field — execution results live elsewhere.

## 6. Indexes

- Module `README.md`: how to open each screen, roles and logins needed,
  data to prepare, glossary for the module, and the case table.
- Overall `README.md`: counts by module / priority / type, open questions
  that block cases, and the RTM block between `<!-- RTM:START -->` and
  `<!-- RTM:END -->` — run `python scripts/check_traceability.py <project> --write` to fill it.

## 7. Self-check

- [ ] Every active scenario is listed by ≥1 case; every case lists its scenarios and requirements
- [ ] Each case has exactly one **Expected result** and it is concrete
- [ ] Every block/limit case has its below / equal / above rows
- [ ] Every `validation` scenario's case has one row per class it lists; every field in the Field inventory has a validation case
- [ ] Every module has `negative` and `security` cases (or the plan says why not)
- [ ] Every case says how to get the record it needs, and ends with Cleanup
- [ ] Open points are in Note with their `Q-`
- [ ] `python scripts/check_test_cases.py <project>` → PASS
- [ ] `python scripts/check_traceability.py <project> --write` → no gaps (or each explained)
