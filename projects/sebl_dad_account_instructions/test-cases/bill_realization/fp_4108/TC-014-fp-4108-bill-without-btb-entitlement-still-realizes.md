---
id: TC-014
title: FP-4108 bill whose transaction has no BTB entitlement still realizes
module: bill_realization
operation: fp_4108
screen: [SCR-003]
layer: UI
type: regression
priority: P1
user: maker
requirements: [REQ-006]
scenarios: [SC-014]
status: draft
---

# TC-014: FP-4108 bill whose transaction has no BTB entitlement still realizes

Priority: High (P1) · Type: Regression · Screen: SCR-003 FP-4108 · Requirement: REQ-006

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`) and as a second user who can authorize (ask your lead).
- [ ] A bill exists for FP-4108 on a transaction with no BTB entitlement amount (module README, "Data to prepare").
- [ ] You know how to open **FP-4108** (module README).

**Test data**
- Bill = `<a bill on a transaction with no BTB entitlement amount>`
- "credit amount" = `<the bill amount your lead gives>`
- **BTB LC %**, **BTB LC Amount(Ccy)**, **BTB LC Amount(Lcy)**, **FC Account for BTB Payment** = `<the values your lead gives for a pre-change realization>`

**Steps**
1. Log in as the maker user.
2. Open **FP-4108** and load the bill.
3. Type the "credit amount". Fill **BTB LC %**, **BTB LC Amount(Ccy)**, **BTB LC Amount(Lcy)** and **FC Account for BTB Payment** with the test data (in the "Margin of Bill BTB" part of the screen).
4. Save the realization. Write down the reference and any message.
5. Log out. Log in as the authorizer and authorize it.
6. Open the realization again. Read the four fields from step 3.
7. Cleanup: an authorized realization cannot be undone by you. Write its reference in your run notes.

**Expected result**
The bill is realized with no BTB entitlement error, and **BTB LC %**, **BTB LC Amount(Ccy)**, **BTB LC Amount(Lcy)** and **FC Account for BTB Payment** are shown with the values you entered.

**Note**
- ASSUMPTION — verify (Q-022): the document does not say how FP-4108 treats a bill with no BTB entitlement (or one created before the change).
- ASSUMPTION — verify (Q-014): whether FP-4108 needs authorization is not stated.
- ASSUMPTION — verify (Q-026): this checks only the fields on the old screenshot.
