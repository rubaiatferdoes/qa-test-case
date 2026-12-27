---
id: TC-006
title: A rejected create-new transaction creates no DAD account
module: dad_selection
operation: fp_4101
screen: [SCR-001, SCR-002]
layer: UI
type: state
priority: P1
user: maker
requirements: [BR-004]
scenarios: [SC-006]
status: draft
---

# TC-006: A rejected create-new transaction creates no DAD account

Priority: High (P1) · Type: State · Screen: SCR-001 FP-4101, repeat on SCR-002 FP-4102 · Requirement: BR-004

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`) and as a second user who can authorize (ask your lead).
- [ ] You know how to see the customer's DAD accounts (see TC-005 preconditions, or ask your lead).
- [ ] You know how to open **FP-4101** and **FP-4102** (module README).

**Test data**
- Customer = `<a customer with at least 2 DAD accounts>`
- "BTB entitlement amount" = `<any amount above zero>`

**Steps**
1. Log in as the maker user. Write down the customer's DAD accounts (count and numbers).
2. Open **FP-4101** and start a new transaction for the customer. Fill the other required fields with the dummy values.
3. In the "BTB entitlement amount" field, type the amount.
4. Choose **Create New DAD Account**.
5. Save the transaction. Write down its reference.
6. Log out. Log in as the authorizer, open the transaction and reject it (do not authorize).
7. Check the customer's DAD accounts again.
8. Repeat steps 1–7 on **FP-4102**.
9. Cleanup: nothing to undo — the transaction was rejected. Write its reference in your run notes.

**Expected result**
On FP-4101 and on FP-4102, after the rejection the customer's DAD accounts are the same as in step 1 — no new DAD account is created.

**Note**
- ASSUMPTION — verify (Q-010): the document does not say what happens on reject or return.
- ASSUMPTION — verify (Q-014): who authorizes, and the name of the reject action, are not stated.
