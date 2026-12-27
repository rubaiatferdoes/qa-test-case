---
id: TC-003
title: An existing DAD chosen from the dropdown is linked to the transaction
module: dad_selection
operation: fp_4101
screen: [SCR-001, SCR-002]
layer: UI
type: positive
priority: P0
user: maker
requirements: [REQ-003, BR-003]
scenarios: [SC-003]
status: draft
---

# TC-003: An existing DAD chosen from the dropdown is linked to the transaction

Priority: High (P0) · Type: Positive · Screen: SCR-001 FP-4101, repeat on SCR-002 FP-4102 · Requirement: REQ-003, BR-003

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`, or ask your lead).
- [ ] The customer has at least 2 DAD accounts (module README, "Data to prepare").
- [ ] You know how to open **FP-4101** and **FP-4102** (module README).

**Test data**
- Customer = `<a customer with at least 2 DAD accounts>`
- "BTB entitlement amount" = `<any amount above zero>`
- DAD account = `<the second DAD account in the dropdown>` — not the first, so a default value cannot pass for your choice.

**Steps**
1. Log in as the maker user.
2. Open **FP-4101** and start a new transaction for the customer. Fill the other required fields with the dummy values.
3. In the "BTB entitlement amount" field, type the amount.
4. Choose **Use Existing DAD Account**.
5. In the "Dropdown for existing DAD", pick the DAD account from the test data. Write down its account number.
6. Save the transaction. Do **not** authorize it. Write down its reference.
7. Close the screen, then open the saved transaction again in **FP-4101** by its reference.
8. Look at the DAD account shown on the transaction.
9. Repeat steps 2–8 on **FP-4102**.
10. Cleanup: do not authorize the saved transactions. Give their references to your lead to delete or reject.

**Expected result**
On FP-4101 and on FP-4102, the reopened transaction shows the DAD account number you picked as its linked DAD account.

**Note**
- ASSUMPTION — verify (Q-015): which DAD accounts the dropdown lists (same customer, branch, currency, active only) is not stated.
- ASSUMPTION — verify (Q-001): labels are as in the document — confirm on the build.
