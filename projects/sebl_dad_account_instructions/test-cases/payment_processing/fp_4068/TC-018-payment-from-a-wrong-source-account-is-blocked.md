---
id: TC-018
title: Payment from a non-DAD or an unlinked DAD source account is blocked
module: payment_processing
operation: fp_4068
screen: [SCR-005]
layer: UI
type: negative
priority: P0
user: maker
requirements: [REQ-008, BR-011]
scenarios: [SC-018]
status: draft
---

# TC-018: Payment from a non-DAD or an unlinked DAD source account is blocked

Priority: High (P0) · Type: Negative · Screen: SCR-005 FP-4068 · Requirement: REQ-008, BR-011

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`, or ask your lead).
- [ ] An authorized FP-4101 transaction exists with a linked DAD, ready for payment in FP-4068 (module README, "Data to prepare").
- [ ] The same customer has one non-DAD account and one other DAD account that is not linked to this transaction.
- [ ] You know how to open **FP-4068** (module README).

**Test data**
- Transaction = `<an FP-4101 transaction with a linked DAD, ready for payment>`

| # | Source account | What should happen |
|---|---|---|
| 1 | `<a non-DAD account of the same customer>` | Blocked. An error message is shown |
| 2 | `<a DAD account of the same customer that is not linked to this transaction>` | Blocked. An error message is shown |

**Steps**
1. Log in as the maker user.
2. Open **FP-4068** and load the payment for the transaction.
3. Set the source account for payment to the account in row 1.
4. Fill the other required fields with the values your lead gives.
5. Try to proceed: save the payment.
6. Write down what happens, and any message text word for word.
7. Close without saving. Repeat steps 2–6 for row 2.
8. Cleanup: nothing to undo if both rows were blocked. If a payment was saved, do not authorize it — that is a bug; give its reference to your lead.

**Expected result**
Each row shows what its "What should happen" column says: the payment is not processed and an error message is shown.

**Note**
- ASSUMPTION — verify (Q-007): whether the user can change the loaded DAD, and at which action the block happens, are not stated.
- ASSUMPTION — verify (Q-009): what makes an account a DAD account is not stated — ask your lead which accounts to use.
- ASSUMPTION — verify (Q-006): the message text (part c) is not given.
