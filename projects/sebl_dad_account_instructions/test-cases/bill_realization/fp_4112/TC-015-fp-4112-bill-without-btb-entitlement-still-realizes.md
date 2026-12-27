---
id: TC-015
title: FP-4112 bill whose transaction has no BTB entitlement still realizes
module: bill_realization
operation: fp_4112
screen: [SCR-004]
layer: UI
type: regression
priority: P1
user: maker
requirements: [REQ-006]
scenarios: [SC-015]
status: draft
---

# TC-015: FP-4112 bill whose transaction has no BTB entitlement still realizes

Priority: High (P1) · Type: Regression · Screen: SCR-004 FP-4112 · Requirement: REQ-006

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`) and as a second user who can authorize (ask your lead).
- [ ] A bill exists for FP-4112 on a transaction with no BTB entitlement amount (module README, "Data to prepare").
- [ ] You know how to open **FP-4112** (module README).

**Test data**
- Bill = `<a bill for FP-4112 on a transaction with no BTB entitlement amount>`
- "credit amount" = `<the bill amount your lead gives>`

**Steps**
1. Log in as the maker user.
2. Open **FP-4112** and load the bill.
3. Type the "credit amount" and fill the other required fields with the values your lead gives.
4. Save the realization. Write down the reference and any message.
5. Log out. Log in as the authorizer and authorize it.
6. Cleanup: an authorized realization cannot be undone by you. Write its reference in your run notes.

**Expected result**
The bill is realized and authorized, and no BTB entitlement error is shown at any step.

**Note**
- ASSUMPTION — verify (Q-022): the document does not say how FP-4112 treats a bill with no BTB entitlement.
- ASSUMPTION — verify (Q-001): the document has no FP-4112 picture, so its fields are not known.
- ASSUMPTION — verify (Q-026): no regression list exists for FP-4112.
