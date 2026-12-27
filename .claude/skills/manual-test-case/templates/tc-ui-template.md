---
id: TC-007
title: Bill realization accepts a credit amount equal to the BTB entitlement
module: bill_realization
operation: fp_4108
screen: [SCR-003]
layer: UI
type: boundary
priority: P0
user: maker
requirements: [REQ-005, BR-008]
scenarios: [SC-012]
status: draft
---

# TC-007: Bill realization accepts a credit amount equal to the BTB entitlement

Priority: High (P0) · Type: Boundary · Screen: SCR-003 FP-4108 · Requirement: REQ-005, BR-008

<!-- Plain words only. A junior QA must run this without asking anyone.
     ONE expected result for the whole case. Several inputs → rows of the Test data table. -->

**Preconditions**
- [ ] You can log in as a **maker** user (ask your lead for the login; it is `APP_USER` in `.env`).
- [ ] An export bill exists whose BTB entitlement amount is known, and it is linked to a DAD account.
      How to find one: see "Data to prepare" in this module's README.
- [ ] You know how to open **FP-4108** (see "How to open each screen" in this module's README).

**Test data**

| # | Credit amount | What should happen |
|---|---|---|
| 1 | entitlement − 0.01 | Blocked, an error message is shown |
| 2 | equal to the entitlement | Accepted — you can continue |
| 3 | entitlement + 0.01 | Accepted — you can continue |

**Steps**
1. Log in as the maker user.
2. Open **FP-4108** and load the bill from the preconditions.
3. Note the **BTB entitlement** amount shown for the bill.
4. In **Credit Amount**, type the amount for row 1 of the test data.
5. Try to continue (move to the next field or press the screen's proceed button — do **not** authorise).
6. Write down what happens.
7. Repeat steps 4–6 for rows 2 and 3.
8. Cleanup: close the screen without saving. Nothing to undo.

**Expected result**
Each row shows what its "What should happen" column says: below the entitlement is blocked with an error message; equal and above are accepted.

**Note**
- ASSUMPTION — verify (Q-004): the exact error message text is not given in the document.
