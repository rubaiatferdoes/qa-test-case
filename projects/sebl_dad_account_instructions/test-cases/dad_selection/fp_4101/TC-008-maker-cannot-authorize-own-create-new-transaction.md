---
id: TC-008
title: The maker cannot authorize their own create-new transaction; a second user can
module: dad_selection
operation: fp_4101
screen: [SCR-001]
layer: UI
type: permission
priority: P1
user: maker
requirements: [REQ-004]
scenarios: [SC-008]
status: draft
---

# TC-008: The maker cannot authorize their own create-new transaction; a second user can

Priority: High (P1) · Type: Permission · Screen: SCR-001 FP-4101 · Requirement: REQ-004

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`) and as a second user who can authorize (ask your lead).
- [ ] You know how to see the customer's DAD accounts (see TC-005 preconditions, or ask your lead).
- [ ] You know how to open **FP-4101** (module README).

**Test data**
- Customer = `<a customer with at least 2 DAD accounts>`
- "BTB entitlement amount" = `<any amount above zero>`

**Steps**
1. Log in as the maker user.
2. Open **FP-4101** and start a new transaction for the customer. Fill the other required fields with the dummy values.
3. In the "BTB entitlement amount" field, type the amount.
4. Choose **Create New DAD Account** and save. Write down the reference.
5. Still as the maker, try to authorize the same transaction. Write down what happens.
6. Log out. Log in as the second user and authorize the transaction.
7. Check the customer's DAD accounts and the DAD account linked to the transaction.
8. Cleanup: an authorized transaction and a new account cannot be undone by you. Write both references in your run notes and tell your lead.

**Expected result**
The maker cannot authorize their own transaction; the second user can, and after that a new DAD account exists and is linked to the transaction.

**Note**
- ASSUMPTION — verify (Q-014): the document does not say the maker may not authorize; this is the usual maker-checker rule.
- ASSUMPTION — verify (Q-014): not repeated on FP-4102, although the coverage matrix lists it there — who authorizes FP-4102 is still open.
