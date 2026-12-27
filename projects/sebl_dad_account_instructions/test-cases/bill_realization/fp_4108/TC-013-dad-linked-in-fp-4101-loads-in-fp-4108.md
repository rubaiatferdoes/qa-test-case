---
id: TC-013
title: The DAD linked in FP-4101 loads in FP-4108
module: bill_realization
operation: fp_4108
screen: [SCR-003]
layer: UI
type: integration
priority: P1
user: maker
requirements: [REQ-005, BR-006]
scenarios: [SC-013]
status: draft
---

# TC-013: The DAD linked in FP-4101 loads in FP-4108

Priority: High (P1) · Type: Integration · Screen: SCR-003 FP-4108 · Requirement: REQ-005, BR-006

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`, or ask your lead).
- [ ] Two authorized FP-4101 transactions exist, each with a bill for FP-4108: one linked to an existing DAD, one whose DAD was made by **Create New DAD Account** (module README, "Data to prepare").
- [ ] You know how to open **FP-4101** and **FP-4108** (module README).

**Test data**

| # | Bill | What should happen |
|---|---|---|
| 1 | `<a bill on an FP-4101 transaction linked to an existing DAD>` | That DAD account number shows in FP-4108 |
| 2 | `<a bill on an FP-4101 transaction whose DAD was created by Create New DAD Account>` | The newly created DAD account number shows in FP-4108 |

**Steps**
1. Log in as the maker user.
2. Open the FP-4101 transaction of row 1. Write down its linked DAD account number.
3. Open **FP-4108** and load the bill of row 1.
4. Find the place marked in the document as "DAD will load here here". Write down the account number shown.
5. Close without saving.
6. Repeat steps 2–5 for row 2.
7. Cleanup: nothing to undo — nothing was saved.

**Expected result**
Each row shows what its "What should happen" column says: FP-4108 shows the same DAD account number as the FP-4101 transaction.

**Note**
- ASSUMPTION — verify (Q-013): which FP-4108 field the DAD loads into is not stated; the callout arrow is lost.
- ASSUMPTION — verify (Q-001): labels are as in the document — confirm on the build.
