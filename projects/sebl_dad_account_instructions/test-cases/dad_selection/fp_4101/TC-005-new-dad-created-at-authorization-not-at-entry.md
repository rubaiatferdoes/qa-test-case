---
id: TC-005
title: With Create New DAD Account, the DAD is created at authorization, not at entry
module: dad_selection
operation: fp_4101
screen: [SCR-001, SCR-002]
layer: UI
type: state
priority: P0
user: maker
requirements: [REQ-004, BR-004]
scenarios: [SC-005]
status: draft
---

# TC-005: With Create New DAD Account, the DAD is created at authorization, not at entry

Priority: High (P0) · Type: State · Screen: SCR-001 FP-4101, repeat on SCR-002 FP-4102 · Requirement: REQ-004, BR-004

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`) and as a second user who can authorize (ask your lead — no `.env` variable names it).
- [ ] You know how to see the customer's DAD accounts: open the "Dropdown for existing DAD" on a new transaction for the same customer, or ask your lead.
- [ ] You know how to open **FP-4101** and **FP-4102** (module README).

**Test data**
- Customer = `<a customer with at least 2 DAD accounts>`
- "BTB entitlement amount" = `<any amount above zero>`

**Steps**
1. Log in as the maker user. Write down the customer's DAD accounts (count and numbers).
2. Open **FP-4101** and start a new transaction for the customer. Fill the other required fields with the dummy values.
3. In the "BTB entitlement amount" field, type the amount.
4. Choose **Create New DAD Account**.
5. Save the transaction. Do **not** authorize it. Write down its reference.
6. Check the customer's DAD accounts again. Write down the count.
7. Log out. Log in as the authorizer and authorize the transaction from step 5.
8. Check the customer's DAD accounts again. Open the transaction and look at its linked DAD account.
9. Repeat steps 1–8 on **FP-4102**.
10. Cleanup: an authorized transaction and a new account cannot be undone by you. Write both references in your run notes and tell your lead.

**Expected result**
On FP-4101 and on FP-4102: after step 5 the customer has no new DAD account; after authorization the customer has one new DAD account and it is the DAD account linked to the transaction.

**Note**
- ASSUMPTION — verify (Q-010): where the tester sees the new account number after authorization is not stated.
- ASSUMPTION — verify (Q-014): who authorizes FP-4101 and FP-4102 is not stated.
