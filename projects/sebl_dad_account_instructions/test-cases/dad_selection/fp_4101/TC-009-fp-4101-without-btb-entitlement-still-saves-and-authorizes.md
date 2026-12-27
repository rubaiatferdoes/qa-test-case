---
id: TC-009
title: FP-4101 transaction with no BTB entitlement amount still saves and authorizes
module: dad_selection
operation: fp_4101
screen: [SCR-001]
layer: UI
type: regression
priority: P1
user: maker
requirements: [REQ-002]
scenarios: [SC-009]
status: draft
---

# TC-009: FP-4101 transaction with no BTB entitlement amount still saves and authorizes

Priority: High (P1) · Type: Regression · Screen: SCR-001 FP-4101 · Requirement: REQ-002

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`) and as a second user who can authorize (ask your lead).
- [ ] You have the dummy values for an FP-4101 transaction as it was entered before the change (module README, "Data to prepare").
- [ ] You know how to open **FP-4101** (module README).

**Test data**
- Customer = `<a customer with at least 2 DAD accounts>`
- "BTB entitlement amount" = left blank.
- **If PSF and BTB Allow Then Please Click**, **BTB Allow %**, **BTB Amount Ccy** = `<the values your lead gives for a pre-change transaction>`

**Steps**
1. Log in as the maker user.
2. Open **FP-4101** and start a new transaction for the customer. Fill the required fields with the dummy values. Leave the "BTB entitlement amount" blank.
3. Fill **If PSF and BTB Allow Then Please Click**, **BTB Allow %** and **BTB Amount Ccy** with the test data. Do not make any DAD choice.
4. Save the transaction. Write down the reference and any message.
5. Log out. Log in as the authorizer and authorize the transaction.
6. Open the transaction again. Read the three fields from step 3.
7. Cleanup: an authorized transaction cannot be undone by you. Write its reference in your run notes.

**Expected result**
The transaction saves and is authorized with no DAD error, and **If PSF and BTB Allow Then Please Click**, **BTB Allow %** and **BTB Amount Ccy** show the values you entered.

**Note**
- ASSUMPTION — verify (Q-016): the document does not say whether the DAD choice is needed when no BTB entitlement amount is entered.
- ASSUMPTION — verify (Q-002): if "BTB entitlement amount" turns out to be **BTB Allow %** or **BTB Amount Ccy**, leave that field blank instead.
- ASSUMPTION — verify (Q-026): this checks only the fields on the old screenshot.
