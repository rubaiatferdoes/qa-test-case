---
id: TC-019
title: The existing Foreign Currency Account fields still work on a payment from the linked DAD
module: payment_processing
operation: fp_4068
screen: [SCR-005]
layer: UI
type: regression
priority: P1
user: maker
requirements: [REQ-008]
scenarios: [SC-019]
status: draft
---

# TC-019: The existing Foreign Currency Account fields still work on a payment from the linked DAD

Priority: High (P1) · Type: Regression · Screen: SCR-005 FP-4068 · Requirement: REQ-008

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`, or ask your lead).
- [ ] An authorized FP-4101 transaction exists with a linked DAD account, ready for payment in FP-4068 (module README, "Data to prepare").
- [ ] You know how to open **FP-4068** (module README).

**Test data**
- Transaction = `<an FP-4101 transaction with a linked DAD, ready for payment>`
- **FC Account No**, **Payment RateType**, **Payment Currency**, **Payment Exchange Rate**, **Payment Amount Ccy** = `<the values your lead gives for a pre-change payment>`

**Steps**
1. Log in as the maker user.
2. Open **FP-4068** and load the payment for the transaction, with the linked DAD as source account.
3. In the "Foreign Currency Account" part, fill **FC Account No**, **Payment RateType**, **Payment Currency**, **Payment Exchange Rate** and **Payment Amount Ccy** with the test data. Write down **Balance**.
4. Save the payment. Write down the reference.
5. Open the saved payment again. Read the six fields of the "Foreign Currency Account" part.
6. Cleanup: do not authorize the payment unless your lead asks. Give its reference to your lead.

**Expected result**
**FC Account No**, **Balance**, **Payment RateType**, **Payment Currency**, **Payment Exchange Rate** and **Payment Amount Ccy** are shown, and the saved payment keeps the values you entered (and the **Balance** you wrote down).

**Note**
- ASSUMPTION — verify (Q-026): this checks only the fields on the old screenshot.
- ASSUMPTION — verify (Q-022): behaviour for transactions created before the change is not stated; use a transaction created after it.
