# Test Cases — Bill realization

> Based on `plan/coverage-matrix.md` (Status: DRAFT — not human-approved, allow-draft) · test environment only · dummy data only · SRS only: every label is as in the document — confirm on the build

## Glossary

| Term | Meaning |
|---|---|
| Bill realization | The document's term; not defined (Q-025) |
| BTB entitlement amount | The document's term; which value it is, is not stated (Q-002) |
| Credit amount | The amount the user enters at realization; which field it is, is not stated (Q-005) |
| DAD, BTB, FP, maker, authorizer | See `../dad_selection/README.md` |

## Roles and logins

| Role | What it does in these cases | Login |
|---|---|---|
| Maker | Enters the realization | `APP_USER` in `.env`, or ask your lead |
| Authorizer | Authorizes the realization (TC-014, TC-015) | A second user — ask your lead (Q-014) |

## How to open each screen

| Screen | How to open it | Note |
|---|---|---|
| SCR-003 FP-4108 | Type `4108` in the fast path box and press Enter | ASSUMPTION — verify on the build. Screen name not given (Q-025) |
| SCR-004 FP-4112 | Type `4112` in the fast path box and press Enter | ASSUMPTION — verify on the build. No picture in the document (Q-001) |

## Data to prepare

| What | How many | How to get or find it |
|---|---|---|
| Authorized FP-4101 transaction with a known BTB entitlement amount and a linked DAD, with a bill for FP-4108 | 1 per run of TC-011 | Enter one with TC-003 steps, have it authorized, then ask your lead to lodge a bill |
| The same for FP-4112 | 1 per run of TC-012 | As above |
| Authorized FP-4101 transactions with a bill for FP-4108: one linked to an existing DAD, one with a DAD made by **Create New DAD Account** | 2 | TC-003 and TC-005 steps, then a bill from your lead |
| Bill on a transaction with no BTB entitlement amount, for FP-4108 and for FP-4112 | 1 each | TC-009 / TC-010 steps, then a bill from your lead |

## Test cases — by operation

### `fp_4108` — FP-4108

| TC | Title | Type | Priority | Requirements | Blocked by | Status |
|---|---|---|---|---|---|---|
| TC-011 | FP-4108 blocks a credit amount below the BTB entitlement and accepts equal or above | boundary | P0 | REQ-006, REQ-007, BR-007, BR-008, BR-009 | Q-002, Q-005 | draft |
| TC-013 | The DAD linked in FP-4101 loads in FP-4108 | integration | P1 | REQ-005, BR-006 | Q-001, Q-013 | draft |
| TC-014 | FP-4108 bill whose transaction has no BTB entitlement still realizes | regression | P1 | REQ-006 | — | draft |

### `fp_4112` — FP-4112

| TC | Title | Type | Priority | Requirements | Blocked by | Status |
|---|---|---|---|---|---|---|
| TC-012 | FP-4112 blocks a credit amount below the BTB entitlement and accepts equal or above | boundary | P0 | REQ-006, REQ-007, BR-007, BR-008, BR-009 | Q-001, Q-002, Q-005 | draft |
| TC-015 | FP-4112 bill whose transaction has no BTB entitlement still realizes | regression | P1 | REQ-006 | Q-001 | draft |

"Blocked by" lists only the Blocking = Yes questions; the others are in each case's Note.
