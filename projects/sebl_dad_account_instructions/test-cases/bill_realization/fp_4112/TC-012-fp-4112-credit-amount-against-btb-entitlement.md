---
id: TC-012
title: FP-4112 blocks a credit amount below the BTB entitlement and accepts equal or above
module: bill_realization
operation: fp_4112
screen: [SCR-004]
layer: UI
type: boundary
priority: P0
user: maker
requirements: [REQ-006, REQ-007, BR-007, BR-008, BR-009]
scenarios: [SC-012]
status: draft
---

# TC-012: FP-4112 blocks a credit amount below the BTB entitlement and accepts equal or above

Priority: High (P0) · Type: Boundary · Screen: SCR-004 FP-4112 · Requirement: REQ-006, REQ-007, BR-007, BR-008, BR-009

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`, or ask your lead).
- [ ] A bill exists for FP-4112 on an authorized FP-4101 transaction with a known BTB entitlement amount and a linked DAD account (module README, "Data to prepare").
- [ ] You know how to open **FP-4112** (module README).

**Test data**
- Bill = `<a bill for FP-4112 on a transaction with a BTB entitlement amount and a linked DAD>`
- E = the BTB entitlement amount of that transaction.

| # | "credit amount" | What should happen |
|---|---|---|
| 1 | E − 0.01 | Blocked. An error message is shown |
| 2 | E (equal) | Accepted — processing can continue |
| 3 | E + 0.01 | Accepted — processing can continue |

**Steps**
1. Log in as the maker user.
2. Open **FP-4112** and load the bill.
3. Write down the BTB entitlement amount E (from the screen if shown, otherwise from the transaction).
4. In the "credit amount" field, type the amount for row 1.
5. Try to proceed: save the realization. Do **not** authorize it.
6. Write down what happens, and any message text word for word.
7. Close without saving if you can; reload the bill. Repeat steps 4–6 for rows 2 and 3.
8. Cleanup: for rows 2 and 3, do not authorize the saved realization. Give its reference to your lead to delete or reject.

**Expected result**
Each row shows what its "What should happen" column says: a credit amount below the BTB entitlement is blocked with an error message; equal and above are accepted.

**Note**
- ASSUMPTION — verify (Q-001): the document has no FP-4112 picture; every label here is from the text — confirm on the build.
- ASSUMPTION — verify (Q-002): which value is the "BTB entitlement amount" is not stated.
- ASSUMPTION — verify (Q-005): which field is the "credit amount", and the currency of the comparison, are not stated.
- ASSUMPTION — verify (Q-006): the message text (part b) is not given.
