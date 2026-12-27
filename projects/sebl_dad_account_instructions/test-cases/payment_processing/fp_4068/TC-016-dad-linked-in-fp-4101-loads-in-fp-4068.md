---
id: TC-016
title: The DAD linked in FP-4101 loads in FP-4068
module: payment_processing
operation: fp_4068
screen: [SCR-005]
layer: UI
type: integration
priority: P1
user: maker
requirements: [REQ-005, BR-006]
scenarios: [SC-016]
status: draft
---

# TC-016: The DAD linked in FP-4101 loads in FP-4068

Priority: High (P1) · Type: Integration · Screen: SCR-005 FP-4068 · Requirement: REQ-005, BR-006

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`, or ask your lead).
- [ ] Two authorized FP-4101 transactions exist that can be paid in FP-4068: one linked to an existing DAD, one whose DAD was made by **Create New DAD Account** (module README, "Data to prepare").
- [ ] You know how to open **FP-4101** and **FP-4068** (module README).

**Test data**

| # | Transaction | What should happen |
|---|---|---|
| 1 | `<an FP-4101 transaction linked to an existing DAD>` | That DAD account loads in FP-4068 |
| 2 | `<an FP-4101 transaction whose DAD was created by Create New DAD Account>` | The newly created DAD account loads in FP-4068 |

**Steps**
1. Log in as the maker user.
2. Open the FP-4101 transaction of row 1. Write down its linked DAD account number.
3. Open **FP-4068** and load the payment for that transaction.
4. Find the place marked in the document as "DAD entry from 4101 will load here". Write down the account number shown.
5. Close without saving.
6. Repeat steps 2–5 for row 2.
7. Cleanup: nothing to undo — nothing was saved.

**Expected result**
Each row shows what its "What should happen" column says: FP-4068 shows the same DAD account number as the FP-4101 transaction.

**Note**
- ASSUMPTION — verify (Q-013): which FP-4068 field the DAD loads into is not stated; the callout arrow is lost.
- ASSUMPTION — verify (Q-007): which transaction is "the relevant transaction" in FP-4068 is not stated.
