---
id: TC-004
title: Switching from an existing DAD to create-new before saving keeps only the last choice
module: dad_selection
operation: fp_4101
screen: [SCR-001]
layer: UI
type: negative
priority: P2
user: maker
requirements: [BR-001, BR-003]
scenarios: [SC-004]
status: draft
---

# TC-004: Switching from an existing DAD to create-new before saving keeps only the last choice

Priority: Medium (P2) · Type: Negative · Screen: SCR-001 FP-4101 · Requirement: BR-001, BR-003

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`, or ask your lead).
- [ ] The customer has at least 2 DAD accounts (module README, "Data to prepare").
- [ ] You know how to open **FP-4101** (module README).

**Test data**
- Customer = `<a customer with at least 2 DAD accounts>`
- "BTB entitlement amount" = `<any amount above zero>`
- DAD account picked first = `<any DAD account in the dropdown>`

**Steps**
1. Log in as the maker user.
2. Open **FP-4101** and start a new transaction for the customer. Fill the other required fields with the dummy values.
3. In the "BTB entitlement amount" field, type the amount.
4. Choose **Use Existing DAD Account** and pick the DAD account from the "Dropdown for existing DAD". Write down its number.
5. Now choose **Create New DAD Account**.
6. Save the transaction. Do **not** authorize it. Write down its reference.
7. Open the saved transaction again in **FP-4101** by its reference. Look at the DAD choice and the DAD account shown.
8. Cleanup: do not authorize the transaction. Give its reference to your lead to delete or reject.

**Expected result**
The reopened transaction shows **Create New DAD Account** as its choice, and the DAD account picked in step 4 is not linked to it.

**Note**
- ASSUMPTION — verify (Q-003): the document does not say whether the earlier choice is cleared when the user switches.
