# Functional security checklist

What a manual functional tester checks on every change. Deep security
testing (penetration test, scanners, load attacks) is **out of scope** of
this framework — say so in the plan, do not write cases for it.

Every scenario here is **ASSUMPTION — verify (Q-nnn)** unless the document
states the rule. Domain knowledge asks; it never answers.

| # | Area | Scenario | Applies when | Category |
|---|---|---|---|---|
| S1 | **Access by role** | A user whose role lacks the right opens each new / changed screen | always — one row per screen | permission |
| S2 | **Maker–checker** | The maker tries to authorise their own transaction; a second user authorises | the document mentions authorisation or approval | permission |
| S3 | **Data scope** | The list / lookup shows only this customer's and this branch's records; another customer's or branch's record cannot be chosen or typed in | any account or record lookup | security |
| S4 | **Direct access** | Open the screen or the record by its number / link without going through the normal flow (an unauthorised transaction, another user's draft) | screens reached by a number (fast path) or a link | security |
| S5 | **Server-side enforcement** | A blocked value (wrong account, amount below a limit) sent by editing the request in the browser developer tools (F12 → Network) is still rejected by the server | every block / limit rule — P1 for money rules | security |
| S6 | **Input handling** | `' " < > ; --` and `<b>qa-</b>` in text and number fields: the value is rejected or shown as plain text; the page does not change layout; no system error | every free-text and number field (the field checklist G4) | security |
| S7 | **Error messages** | Invalid input and blocked actions show a business message — never a stack trace, SQL text, server path or code 500 | always | security |
| S8 | **Session** | After logout, or a session timeout mid-entry, save / back button / reopening the page does not save the transaction | always — once per module | security |
| S9 | **Double submit** | Clicking save / authorise twice quickly creates one record, not two | any action that creates a record or moves money | negative |
| S10 | **Concurrency** | Two users open the same record; both save | records several users can edit | negative |
| S11 | **Audit integrity** | Each audited action writes one record with who, when, what; an ordinary user cannot edit or delete it | the document mentions audit | audit |
| S12 | **Sensitive data shown** | Account numbers, balances: shown only to roles that need them; masked where the document says | screens that show balances or customer data | security |

## Rules for writing them

- **Read-only safety still applies** in SRS + URL observation. These are
  cases a tester runs on the test environment, not things an agent does.
- S5 needs browser developer tools: Preconditions say "a tester who can use
  the browser developer tools (ask your lead)". Steps say exactly which
  request and which value to change, in plain words.
- S6 uses only the harmless strings above — never real attack payloads,
  never scripts that call another host.
- Never expect a 5xx: "If you see a system error page, a code 500 or
  technical text, that is a bug — report it."
- Priority: S1, S2, S3, S5 on a money or account rule → P1; the rest → P2.
