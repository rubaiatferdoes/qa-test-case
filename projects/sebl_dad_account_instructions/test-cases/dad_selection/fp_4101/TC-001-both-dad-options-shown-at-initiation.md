---
id: TC-001
title: Both DAD options are shown at transaction initiation
module: dad_selection
operation: fp_4101
screen: [SCR-001, SCR-002]
layer: UI
type: positive
priority: P0
user: maker
requirements: [REQ-001, BR-001]
scenarios: [SC-001]
status: draft
---

# TC-001: Both DAD options are shown at transaction initiation

Priority: High (P0) · Type: Positive · Screen: SCR-001 FP-4101, repeat on SCR-002 FP-4102 · Requirement: REQ-001, BR-001

**Preconditions**
- [ ] You can log in as the maker user (`APP_USER` in `.env`, or ask your lead).
- [ ] The customer has at least 2 DAD accounts, so the dropdown has something to show (module README, "Data to prepare").
- [ ] You know how to open **FP-4101** and **FP-4102** (module README, "How to open each screen").

**Test data**
- Customer = `<a customer with at least 2 DAD accounts>`

**Steps**
1. Log in as the maker user.
2. Open **FP-4101** and start a new transaction for the customer.
3. Find the DAD choice. Write down the exact labels you see.
4. Choose **Use Existing DAD Account**.
5. Check whether the "Dropdown for existing DAD" appears. Open it and look at the list.
6. Close the screen without saving.
7. Repeat steps 2–6 on **FP-4102**.
8. Cleanup: nothing to undo — no transaction was saved.

**Expected result**
On FP-4101 and on FP-4102, the options **Create New DAD Account** and **Use Existing DAD Account** are shown, and choosing **Use Existing DAD Account** opens the "Dropdown for existing DAD".

**Note**
- ASSUMPTION — verify (Q-003): the text says two options; the picture note says "Check box for open existing dad dropdown". It may be one check box. Write down what the build shows.
- ASSUMPTION — verify (Q-001): labels are as in the document — confirm on the build.
