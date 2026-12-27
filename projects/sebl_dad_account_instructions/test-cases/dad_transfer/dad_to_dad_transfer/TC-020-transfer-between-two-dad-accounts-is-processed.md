---
id: TC-020
title: Transfer between two DAD accounts is processed
module: dad_transfer
operation: dad_to_dad_transfer
screen: [SCR-006]
layer: UI
type: positive
priority: P0
user: maker
requirements: [REQ-009, BR-013]
scenarios: [SC-020]
status: draft
---

# TC-020: Transfer between two DAD accounts is processed

Priority: High (P0) · Type: Positive · Screen: SCR-006 new DAD-to-DAD transfer path · Requirement: REQ-009, BR-013

**Preconditions**
- [ ] You can log in as the user who enters transfers (`APP_USER` in `.env`, or ask your lead).
- [ ] Two DAD accounts exist; the source has a balance above the transfer amount (module README, "Data to prepare").
- [ ] Your lead has told you how to open the new transfer path (module README, "How to open each screen").

**Test data**
- Source DAD account = `<a DAD account with a balance>`
- Destination DAD account = `<a second DAD account>`
- Transfer amount = `<a small amount below the source balance>`

**Steps**
1. Log in.
2. Open the new DAD-to-DAD transfer path.
3. Check that the screen offers source DAD account, destination DAD account and transfer amount. Write down the labels you see.
4. Write down the balance of both accounts if the screen shows it.
5. Fill source DAD account, destination DAD account and transfer amount with the test data.
6. Save the transfer. Write down any reference and message.
7. Cleanup: a processed transfer cannot be undone by you. Write its reference in your run notes and tell your lead.

**Expected result**
The screen offers source DAD account, destination DAD account and transfer amount, and the transfer is processed with no account-type error.

**Note**
- ASSUMPTION — verify (Q-008): the fast path, the roles, and what "process the transfer" shows (balances, reference) are not stated.
- ASSUMPTION — verify (Q-020): amount limits, balance check and currency rules are not stated.
