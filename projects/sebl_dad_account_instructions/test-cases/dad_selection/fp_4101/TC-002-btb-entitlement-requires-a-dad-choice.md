---
id: TC-002
title: With a BTB entitlement amount, the user proceeds only after a DAD choice
module: dad_selection
operation: fp_4101
screen: [SCR-001, SCR-002]
layer: UI
type: decision
priority: P0
user: maker
requirements: [REQ-002, BR-002]
scenarios: [SC-002]
status: draft
---

# TC-002: With a BTB entitlement amount, the user proceeds only after a DAD choice

Priority: High (P0) · Type: Decision · Screen: SCR-001 FP-4101, repeat on SCR-002 FP-4102 · Requirement: REQ-002, BR-002

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`, or ask your lead).
- [ ] You have the customer and dummy values for a new transaction (module README, "Data to prepare").
- [ ] You know how to open **FP-4101** and **FP-4102** (module README).

**Test data**
- Customer = `<a customer with at least 2 DAD accounts>`
- "BTB entitlement amount" = `<any amount above zero>` — the same in every row.

| # | DAD choice | What should happen |
|---|---|---|
| 1 | None — leave the DAD choice untouched | You cannot proceed. An error message is shown |
| 2 | **Use Existing DAD Account**, then one DAD account picked from the "Dropdown for existing DAD" | You can proceed |
| 3 | **Create New DAD Account** | You can proceed |

**Steps**
1. Log in as the maker user.
2. Open **FP-4101** and start a new transaction for the customer. Fill the other required fields with the dummy values.
3. In the "BTB entitlement amount" field, type the amount.
4. Set the DAD choice as row 1 says.
5. Try to proceed: save the transaction. Do **not** authorize it.
6. Write down what happens, and any message text word for word.
7. Repeat steps 2–6 for rows 2 and 3.
8. Repeat steps 2–7 on **FP-4102**.
9. Cleanup: rows 2 and 3 may have saved a transaction. Do not authorize it. Give its reference to your lead to delete or reject.

**Expected result**
On FP-4101 and on FP-4102, each row shows what its "What should happen" column says: with no DAD choice you cannot proceed and an error message is shown; with an existing DAD linked or **Create New DAD Account** chosen you can proceed.

**Note**
- ASSUMPTION — verify (Q-002): which screen field is the "BTB entitlement amount" is not stated.
- ASSUMPTION — verify (Q-004): the document says "before the user can proceed" but not which action is stopped (leaving the field, save, or authorize). Save is assumed.
- ASSUMPTION — verify (Q-006): the message text (part a) is not given.
