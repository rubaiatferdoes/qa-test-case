# Test Cases — Payment processing

> Based on `plan/coverage-matrix.md` (Status: DRAFT — not human-approved, allow-draft) · test environment only · dummy data only · SRS only: every label is as in the document — confirm on the build

## Glossary

| Term | Meaning |
|---|---|
| Linked DAD | The DAD account linked to the FP-4101 transaction being paid |
| Source account | The account the payment is taken from |
| FC | Not defined in the document (Q-025); the screen part is called "Foreign Currency Account" |
| DAD, BTB, FP, maker | See `../dad_selection/README.md` |

## Roles and logins

| Role | What it does in these cases | Login |
|---|---|---|
| Maker | Enters the payment | `APP_USER` in `.env`, or ask your lead |

## How to open each screen

| Screen | How to open it | Note |
|---|---|---|
| SCR-005 FP-4068 | Type `4068` in the fast path box and press Enter | ASSUMPTION — verify on the build. Screen name not given (Q-025) |

## Data to prepare

| What | How many | How to get or find it |
|---|---|---|
| Authorized FP-4101 transaction with a linked DAD that has a balance, ready for payment | 1 per run of TC-017, TC-018, TC-019 | `../dad_selection` TC-003 steps, authorized; ask your lead to make it payable |
| Authorized FP-4101 transactions ready for payment: one linked to an existing DAD, one with a DAD made by **Create New DAD Account** | 2 | TC-003 and TC-005 steps |
| A non-DAD account and an unlinked DAD account of the same customer | 1 each | Ask your lead (what counts as DAD: Q-009) |

## Test cases — by operation

### `fp_4068` — FP-4068

| TC | Title | Type | Priority | Requirements | Blocked by | Status |
|---|---|---|---|---|---|---|
| TC-016 | The DAD linked in FP-4101 loads in FP-4068 | integration | P1 | REQ-005, BR-006 | Q-007, Q-013 | draft |
| TC-017 | Payment with the linked DAD as source account is processed | positive | P0 | REQ-008, BR-010 | Q-007 | draft |
| TC-018 | Payment from a non-DAD or an unlinked DAD source account is blocked | negative | P0 | REQ-008, BR-011 | Q-007, Q-009 | draft |
| TC-019 | The existing Foreign Currency Account fields still work on a payment from the linked DAD | regression | P1 | REQ-008 | — | draft |

"Blocked by" lists only the Blocking = Yes questions; the others are in each case's Note.
