---
id: TC-021
title: Transfer is not processed when the source or destination is not a DAD account
module: dad_transfer
operation: dad_to_dad_transfer
screen: [SCR-006]
layer: UI
type: decision
priority: P0
user: maker
requirements: [REQ-009, BR-012]
scenarios: [SC-021]
status: draft
---

# TC-021: Transfer is not processed when the source or destination is not a DAD account

Priority: High (P0) · Type: Decision · Screen: SCR-006 new DAD-to-DAD transfer path · Requirement: REQ-009, BR-012

**Preconditions**
- [ ] You can log in as the user who enters transfers (`APP_USER` in `.env`, or ask your lead).
- [ ] Two DAD accounts and two non-DAD accounts exist, each with a balance (module README, "Data to prepare").
- [ ] Your lead has told you how to open the new transfer path (module README).

**Test data**
- Transfer amount = `<a small amount below every source balance>`

| # | Source account | Destination account | What should happen |
|---|---|---|---|
| 1 | `<a non-DAD account>` | `<a DAD account>` | Not processed. An error message is shown |
| 2 | `<a DAD account>` | `<a non-DAD account>` | Not processed. An error message is shown |
| 3 | `<a non-DAD account>` | `<a second non-DAD account>` | Not processed. An error message is shown |

**Steps**
1. Log in.
2. Open the new DAD-to-DAD transfer path.
3. Fill source DAD account and destination DAD account with row 1, and the transfer amount.
4. Try to proceed: save the transfer.
5. Write down what happens, and any message text word for word.
6. Close without saving. Repeat steps 2–5 for rows 2 and 3.
7. Cleanup: nothing to undo if every row was blocked. If a transfer was processed, that is a bug; give its reference to your lead.

**Expected result**
Each row shows what its "What should happen" column says: the transfer is not processed and an error message is shown.

**Note**
- ASSUMPTION — verify (Q-008): the fast path and the action that is blocked are not stated.
- ASSUMPTION — verify (Q-009): what makes an account a DAD account is not stated — ask your lead which accounts to use. The account fields may not even offer a non-DAD account; if so, write that down.
- ASSUMPTION — verify (Q-006): the message text (part d) is not given.
