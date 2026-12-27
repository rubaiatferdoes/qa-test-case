---
id: TC-017
title: Payment with the linked DAD as source account is processed
module: payment_processing
operation: fp_4068
screen: [SCR-005]
layer: UI
type: positive
priority: P0
user: maker
requirements: [REQ-008, BR-010]
scenarios: [SC-017]
status: draft
---

# TC-017: Payment with the linked DAD as source account is processed

Priority: High (P0) · Type: Positive · Screen: SCR-005 FP-4068 · Requirement: REQ-008, BR-010

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`, or ask your lead).
- [ ] An authorized FP-4101 transaction exists with a linked DAD account that has enough balance, ready for payment in FP-4068 (module README, "Data to prepare").
- [ ] You know how to open **FP-4068** (module README).

**Test data**
- Transaction = `<an FP-4101 transaction with a linked DAD, ready for payment>`
- Source account = the DAD account linked to that transaction.

**Steps**
1. Log in as the maker user.
2. Open **FP-4068** and load the payment for the transaction.
3. Set the source account for payment to the linked DAD account (if it is already loaded, leave it).
4. Fill the other required fields with the values your lead gives.
5. Save the payment. Write down the reference and any message.
6. Open the saved payment again. Read the source account.
7. Cleanup: do not authorize the payment unless your lead asks. Give its reference to your lead.

**Expected result**
The payment is saved with no source-account error, and the saved payment shows the linked DAD account as its source account.

**Note**
- ASSUMPTION — verify (Q-007): the document says the user selects the source account, but the picture note says the DAD "will load here" — confirm on the build.
- ASSUMPTION — verify (Q-014): whether FP-4068 needs authorization is not stated.
