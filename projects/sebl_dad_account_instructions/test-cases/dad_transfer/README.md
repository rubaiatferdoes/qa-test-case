# Test Cases — DAD-to-DAD transfer

> Based on `plan/coverage-matrix.md` (Status: DRAFT — not human-approved, allow-draft) · test environment only · dummy data only · SRS only: every label is as in the document — confirm on the build

## Glossary

| Term | Meaning |
|---|---|
| DAD-to-DAD transfer path | The new path to move funds from one DAD account to another; no fast path number is given (Q-008) |
| DAD, FP | See `../dad_selection/README.md` |

## Roles and logins

| Role | What it does in these cases | Login |
|---|---|---|
| User who enters transfers | Enters the transfer | `APP_USER` in `.env`, or ask your lead. Roles not stated (Q-008) |

## How to open each screen

| Screen | How to open it | Note |
|---|---|---|
| SCR-006 DAD-to-DAD transfer path | Ask your lead for the fast path number | Not in the document (Q-008) |

## Data to prepare

| What | How many | How to get or find it |
|---|---|---|
| DAD accounts with a balance | 2 | Ask your lead (what counts as DAD: Q-009) |
| Non-DAD accounts with a balance | 2 | Ask your lead |

## Test cases — by operation

### `dad_to_dad_transfer` — new DAD-to-DAD transfer path

| TC | Title | Type | Priority | Requirements | Blocked by | Status |
|---|---|---|---|---|---|---|
| TC-020 | Transfer between two DAD accounts is processed | positive | P0 | REQ-009, BR-013 | Q-008 | draft |
| TC-021 | Transfer is not processed when the source or destination is not a DAD account | decision | P0 | REQ-009, BR-012 | Q-008, Q-009 | draft |

"Blocked by" lists only the Blocking = Yes questions; the others are in each case's Note.
