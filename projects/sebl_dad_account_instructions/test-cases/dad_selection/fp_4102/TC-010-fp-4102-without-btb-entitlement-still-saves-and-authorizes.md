---
id: TC-010
title: FP-4102 transaction with no BTB entitlement amount still saves and authorizes
module: dad_selection
operation: fp_4102
screen: [SCR-002]
layer: UI
type: regression
priority: P1
user: maker
requirements: [REQ-002]
scenarios: [SC-010]
status: draft
---

# TC-010: FP-4102 transaction with no BTB entitlement amount still saves and authorizes

Priority: High (P1) · Type: Regression · Screen: SCR-002 FP-4102 · Requirement: REQ-002

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`) and as a second user who can authorize (ask your lead).
- [ ] You have the dummy values for an FP-4102 transaction as it was entered before the change (module README, "Data to prepare").
- [ ] You know how to open **FP-4102** (module README).

**Test data**
- Customer = `<a customer with at least 2 DAD accounts>`
- "BTB entitlement amount" = left blank.
- Every other field = `<the values your lead gives for a pre-change FP-4102 transaction>`

**Steps**
1. Log in as the maker user.
2. Open **FP-4102** and start a new transaction for the customer. Fill the fields with the test data. Leave the "BTB entitlement amount" blank. Do not make any DAD choice.
3. Write down every field and the value you entered.
4. Save the transaction. Write down the reference and any message.
5. Log out. Log in as the authorizer and authorize the transaction.
6. Open the transaction again. Compare every field with your list from step 3.
7. Cleanup: an authorized transaction cannot be undone by you. Write its reference in your run notes.

**Expected result**
The transaction saves and is authorized with no DAD error, and every field you filled shows the value you entered.

**Note**
- ASSUMPTION — verify (Q-016): the document does not say whether the DAD choice is needed when no BTB entitlement amount is entered.
- ASSUMPTION — verify (Q-001): the document has no FP-4102 picture of its own, so its fields are not known.
- ASSUMPTION — verify (Q-026): no regression list exists for FP-4102.
