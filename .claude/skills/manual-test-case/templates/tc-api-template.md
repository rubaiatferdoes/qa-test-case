---
id: TC-030
title: Create transfer API rejects a destination account that is not a DAD account
module: dad_transfer
operation: post_transfers_api
screen: [SCR-007]
layer: API
type: negative
priority: P1
user: maker
requirements: [REQ-010, BR-019]
scenarios: [SC-041]
status: draft
---

# TC-030: Create transfer API rejects a destination account that is not a DAD account

Priority: High (P1) · Type: Negative · API: SCR-007 Create transfer · Requirement: REQ-010, BR-019

**Preconditions**
- [ ] You have a token for the maker user. How: see "How to get a token" in this module's README.
- [ ] You know one DAD account and one ordinary (non-DAD) account of the same customer (see "Data to prepare").
- [ ] Postman (or curl) is open.

**Test data**
- sourceAccount = `<a DAD account>`
- destinationAccount = `<a non-DAD account>`
- amount = `1.00`

**Steps**
1. Create a request: method **POST**, URL `<APP_URL>/api/transfers` (the base URL is `APP_URL` in `.env`).
2. Headers: `Authorization: Bearer <token>`, `Content-Type: application/json`.
3. Body:
   ```json
   { "sourceAccount": "<a DAD account>", "destinationAccount": "<a non-DAD account>", "amount": 1.00 }
   ```
4. Click **Send**. Look at the status code and the response body.
5. Cleanup: nothing to undo — the transfer must not have been created. If it was (status 201), report it as a bug and tell your lead; do not reverse it yourself.

**Expected result**
The request is refused with a client error (4xx) and the body says the destination must be a DAD account; no transfer is created. It is never a 500 or any 5xx.

**Note**
- ASSUMPTION — verify (Q-012): the document does not give the status code or the message text.
