# Test Cases — DAD account selection / creation

> Based on `plan/coverage-matrix.md` (Status: DRAFT — not human-approved, allow-draft) · test environment only · dummy data only · SRS only: every label is as in the document — confirm on the build

## Glossary

| Term | Meaning |
|---|---|
| DAD | "Deferred/Designated Account" — the document does not say which (Q-009) |
| BTB | Back-to-Back (letter of credit) |
| FP | Fast path — a screen opened by its number, e.g. FP-4101 |
| BTB entitlement amount | The document's term; which screen field it is, is not stated (Q-002) |
| Maker / authorizer | The user who enters a transaction / a second user who authorizes it |

## Roles and logins

| Role | What it does in these cases | Login |
|---|---|---|
| Maker | Enters FP-4101 / FP-4102 transactions and makes the DAD choice | `APP_USER` in `.env`, or ask your lead |
| Authorizer | Authorizes or rejects the maker's transaction (TC-005..TC-010) | A second user — ask your lead; no `.env` variable names it (Q-014) |

## How to open each screen

| Screen | How to open it | Note |
|---|---|---|
| SCR-001 FP-4101 | Type `4101` in the fast path box and press Enter | ASSUMPTION — verify on the build. Screen name not given (Q-025) |
| SCR-002 FP-4102 | Type `4102` in the fast path box and press Enter | ASSUMPTION — verify on the build. Screen name not given (Q-025) |

## Data to prepare

| What | How many | How to get or find it |
|---|---|---|
| A customer with at least 2 DAD accounts | 1 | Ask your lead for a test customer; which products count as DAD is open (Q-009) |
| Dummy values for the other required fields of FP-4101 and FP-4102 | 1 set per screen | Ask your lead for the values used before the change |
| Settings of the predefined DAD product (TC-007) | 1 | Ask your lead or the product setup team |

## Test cases — by operation

### `fp_4101` — FP-4101 (repeat on FP-4102 where the case says so)

| TC | Title | Type | Priority | Requirements | Blocked by | Status |
|---|---|---|---|---|---|---|
| TC-001 | Both DAD options are shown at transaction initiation | positive | P0 | REQ-001, BR-001 | Q-001, Q-003 | draft |
| TC-002 | With a BTB entitlement amount, the user proceeds only after a DAD choice | decision | P0 | REQ-002, BR-002 | Q-002, Q-004 | draft |
| TC-003 | An existing DAD chosen from the dropdown is linked to the transaction | positive | P0 | REQ-003, BR-003 | Q-001 | draft |
| TC-004 | Switching from an existing DAD to create-new before saving keeps only the last choice | negative | P2 | BR-001, BR-003 | Q-003 | draft |
| TC-005 | With Create New DAD Account, the DAD is created at authorization, not at entry | state | P0 | REQ-004, BR-004 | Q-010 | draft |
| TC-006 | A rejected create-new transaction creates no DAD account | state | P1 | BR-004 | Q-010 | draft |
| TC-007 | The new DAD account carries the predefined DAD product configuration | data | P1 | BR-005 | Q-010 | draft |
| TC-008 | The maker cannot authorize their own create-new transaction; a second user can | permission | P1 | REQ-004 | — | draft |
| TC-009 | FP-4101 transaction with no BTB entitlement amount still saves and authorizes | regression | P1 | REQ-002 | Q-002 | draft |

### `fp_4102` — FP-4102

| TC | Title | Type | Priority | Requirements | Blocked by | Status |
|---|---|---|---|---|---|---|
| TC-010 | FP-4102 transaction with no BTB entitlement amount still saves and authorizes | regression | P1 | REQ-002 | Q-001 | draft |

"Blocked by" lists only the Blocking = Yes questions in each case's Note; the non-blocking ones are in the case.
