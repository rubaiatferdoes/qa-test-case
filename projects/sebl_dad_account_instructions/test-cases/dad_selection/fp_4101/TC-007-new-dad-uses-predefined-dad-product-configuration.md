---
id: TC-007
title: The new DAD account carries the predefined DAD product configuration
module: dad_selection
operation: fp_4101
screen: [SCR-001, SCR-002]
layer: UI
type: data
priority: P1
user: maker
requirements: [BR-005]
scenarios: [SC-007]
status: draft
---

# TC-007: The new DAD account carries the predefined DAD product configuration

Priority: High (P1) · Type: Data · Screen: SCR-001 FP-4101, repeat on SCR-002 FP-4102 · Requirement: BR-005

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`) and as a second user who can authorize (ask your lead).
- [ ] Your lead has given you the settings of the predefined DAD product (module README, "Data to prepare").
- [ ] You know how to open **FP-4101** and **FP-4102** (module README).

**Test data**
- Customer = `<a customer with at least 2 DAD accounts>`
- "BTB entitlement amount" = `<any amount above zero>`

| # | Setting of the new DAD account | What should happen |
|---|---|---|
| 1 | Product code | Same as the predefined DAD product |
| 2 | Currency | Same as the predefined DAD product |
| 3 | Branch | Same as the predefined DAD product |
| 4 | Status | Same as the predefined DAD product |

**Steps**
1. Log in as the maker user.
2. Open **FP-4101** and start a new transaction for the customer. Fill the other required fields with the dummy values.
3. In the "BTB entitlement amount" field, type the amount.
4. Choose **Create New DAD Account** and save. Write down the reference.
5. Log out. Log in as the authorizer and authorize the transaction.
6. Find the new DAD account linked to the transaction and open its details.
7. Compare each setting in the table with the predefined DAD product. Write down both values.
8. Repeat steps 1–7 on **FP-4102**.
9. Cleanup: an authorized transaction and a new account cannot be undone by you. Write both references in your run notes and tell your lead.

**Expected result**
On FP-4101 and on FP-4102, each row shows what its "What should happen" column says: every listed setting of the new DAD account equals the predefined DAD product's setting.

**Note**
- ASSUMPTION — verify (Q-011): the settings to compare are not listed in the document; the four rows are the ones Q-011 proposes.
- ASSUMPTION — verify (Q-010): where the new account number appears is not stated.
