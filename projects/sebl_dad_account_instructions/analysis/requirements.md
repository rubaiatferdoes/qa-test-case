# Requirement Analysis — SEBL Individual DAD A/C Related Instructions

> Status: DRAFT

| Analysed on | By | Documents | Mode |
|---|---|---|---|
| 2026-11-25 | requirement-analyst | DOC-001 | SRS only |

## 1. Summary

- 10 requirements (REQ, + REQ-011 deprecated) · 14 business rules (BR) · 7 screens (SCR) · 25 open questions (Q), 11 of them Blocking
- Testability: 0 Testable · 24 Partly (field 8 · screen 6 · data 6 · state 2 · scope 1 · trigger 1) · 0 Not testable
- **Can test cases be written now?** No — blocked by Q-001, Q-002, Q-003, Q-005, Q-007, Q-008 (the tester cannot tell which field, screen or action to use for the core rules BR-001, BR-002, BR-008, BR-009, BR-011, BR-012).
- Top risks (max 5, one line each):
  1. No "after change" screen is shown — every "NEW UI" picture is the old picture (Q-001).
  2. The field called "BTB entitlement amount" and the "credit amount" are not named on any screen (Q-002, Q-005).
  3. No error message text is given for any block (Q-006).
  4. The new DAD-to-DAD transfer path has no screen, no roles and no accounting result defined (Q-008).
  5. A DAD created "at authorization" — nothing says what happens on reject or failure (Q-010).

## 2. Documents read

| DOC | File | Version / date | What it covers | Note |
|---|---|---|---|---|
| DOC-001 | `inputs/Technical_Scope_SEBL_DAD_Account_Instructions.docx` | Not stated — Q-024 | Technical scope of the SEBL CR: DAD selection/creation, bill realization check, payment source check, DAD-to-DAD transfer, audit | 3 pictures used 8 times; every "NEW UI" picture is the same as its "Existing UI"; FP-4102 "Existing UI" reuses the FP-4101 picture |

## 3. Glossary

| Term | Meaning | Source |
|---|---|---|
| FP | Fast path, e.g. FP-4101. The screen name of each FP is not given | DOC-001 §2.6 Table 2 header; Q-025 |
| DAD | "Deferred/Designated Account" — which of the two is meant is not stated | DOC-001 §1 #1; Q-009 |
| BTB | Back-to-Back | DOC-001 §1 #1 |
| BTB entitlement amount | Not defined; which screen field it is is not stated | DOC-001 §2.1 #2; Q-002 |
| CR | Change Request | DOC-001 §1 #1 |
| SEBL | Southeast Bank PLC, the customer | DOC-001 Table 1 |
| BankUltimus | The product changed (Trade Finance Module) | DOC-001 Table 1 |
| Bill realization | Not defined | DOC-001 §2.2; Q-025 |
| PSF, ERQ, PC, FOB, FC, Ccy, Lcy | Abbreviations on the screenshots — not defined | DOC-001 §4 image1, image2, image3; Q-025 |
| GL, MIS | Used in the out-of-scope list — not defined | DOC-001 §3 #3, #4; Q-025 |

## 4. User roles

| Role | Can do | Must not do | Source |
|---|---|---|---|
| User (maker) | Chooses "Create New DAD Account" / "Use Existing DAD Account", enters the credit amount, selects the payment source account | Not stated (Q-014) | DOC-001 §2.1 #1, §2.2 #2, §2.3 #1 |
| Authoriser (implied) | Authorises the FP-4101 / FP-4102 transaction; the new DAD is created at that stage. Other rights not stated (Q-014) | Not stated (Q-014) | DOC-001 §2.1 #4 "at the authorization stage" |
| System (BankUltimus) | Creates the DAD account automatically; writes audit records | Not stated | DOC-001 §2.1 #4, §2.5 #1 |

## 5. Modules

| Module | Slug | Screens | Requirements |
|---|---|---|---|
| DAD account selection / creation | `dad_selection` | SCR-001, SCR-002 | REQ-001..REQ-005 |
| Bill realization | `bill_realization` | SCR-003, SCR-004 | REQ-006, REQ-007 |
| Payment processing | `payment_processing` | SCR-005 | REQ-008 |
| DAD-to-DAD transfer | `dad_transfer` | SCR-006 | REQ-009 |
| Audit and logging | `audit` | No screen named (Q-012) | REQ-010 |
| FP-4111 (unconfirmed) | `fp_4111` | SCR-007 | None — REQ-011 deprecated; waits for Q-017 |

## 6. Screens and interfaces

| SCR | Name (as in the document) | Module | Type | Change | Fields / controls named | Source |
|---|---|---|---|---|---|---|
| SCR-001 | FP-4101 | `dad_selection` | UI screen | changed | "Create New DAD Account", "Use Existing DAD Account", BTB entitlement amount; callouts "Check box for open existing dad dropdown", "Dropdown for existing DAD". Picture shows "If PSF and BTB Allow Then Please Click", "BTB Allow %", "BTB Amount Ccy" (old UI only) | DOC-001 §2.1 #1–#2, §4 image1, §4 callouts |
| SCR-002 | FP-4102 | `dad_selection` | UI screen | changed | Same as SCR-001 (same text, same callouts, same picture) | DOC-001 §2.1 #1, §4 image1 |
| SCR-003 | FP-4108 | `bill_realization` | UI screen | changed | BTB entitlement amount, credit amount, error message; callout "DAD will load here here". Picture "Margin of Bill BTB" shows "BTB LC %", "BTB LC Amount(Ccy)", "BTB LC Amount(Lcy)", "FC Account for BTB Payment" (old UI only) | DOC-001 §2.2, §4 image2, §4 callout |
| SCR-004 | FP-4112 | `bill_realization` | UI screen | changed | BTB entitlement amount, credit amount, error message. No picture | DOC-001 §2.2, §2.6 Table 2 row "FP-4112" |
| SCR-005 | FP-4068 | `payment_processing` | UI screen | changed | Source account for payment; callout "DAD entry from 4101 will load here". Picture "Foreign Currency Account" shows "FC Account No", "Balance", "Payment RateType", "Payment Currency", "Payment Exchange Rate", "Payment Amount Ccy" (old UI only) | DOC-001 §2.3, §4 image3, §4 callout |
| SCR-006 | New DAD-to-DAD transfer path (no FP number) | `dad_transfer` | UI screen | new | Source DAD account, destination DAD account, transfer amount | DOC-001 §2.4 #1–#2 |
| SCR-007 | FP-4111 | `fp_4111` | UI screen | unknown (Q-017) | None | DOC-001 §2.6 Table 2 row "FP-4111" |

Type: UI screen · API · batch job · report. Change: new · changed · existing, impacted · unknown (Q-nnn).

## 7. Requirements and business rules

### Module: DAD account selection / creation `[dad_selection]`

| REQ | Requirement | Source | Testability | Q |
|---|---|---|---|---|
| REQ-001 | The system shall let the user select either "Create New DAD Account" or "Use Existing DAD Account" during transaction initiation in FP-4101 and FP-4102. | DOC-001 §2.1 #1 | Partly — screen | Q-001, Q-003 |
| REQ-002 | When a BTB entitlement amount is entered, the system shall enforce DAD account selection or creation before the user can proceed. | DOC-001 §2.1 #2 | Partly — field | Q-002, Q-004 |
| REQ-003 | When "Use Existing DAD Account" is selected, the system shall allow the user to link an existing DAD account to the transaction. | DOC-001 §2.1 #3 | Partly — data | Q-015 |
| REQ-004 | When "Create New DAD Account" is selected, the system shall automatically create the DAD account at the authorization stage using the existing predefined DAD product configuration. | DOC-001 §2.1 #4 | Partly — state | Q-010, Q-011 |
| REQ-005 | The system shall maintain the DAD account association consistently for the related transaction processing paths. | DOC-001 §2.1 #5, §2.5 #3 | Partly — scope | Q-013 |

| BR | Rule | REQ | Kind | Screens | Source | Testability | Q |
|---|---|---|---|---|---|---|---|
| BR-001 | Both options are shown at transaction initiation. Text says two options; the callout says a check box that opens a dropdown | REQ-001 | display | SCR-001, SCR-002 | DOC-001 §2.1 #1, §4 callout "Check box for open existing dad dropdown" | Partly — screen | Q-001, Q-003 |
| BR-002 | BTB entitlement amount entered + no DAD linked and create-new not chosen → the user cannot proceed | REQ-002 | validation | SCR-001, SCR-002 | DOC-001 §2.1 #2, §2.6 Table 2 rows "FP-4101", "FP-4102" | Partly — field | Q-002, Q-004, Q-006 |
| BR-003 | "Use Existing DAD Account" opens a dropdown of existing DAD accounts; the chosen one is linked to the transaction | REQ-003 | data | SCR-001, SCR-002 | DOC-001 §2.1 #3, §4 callout "Dropdown for existing DAD" | Partly — data | Q-015 |
| BR-004 | With "Create New DAD Account", the DAD account is created at authorization, not at entry | REQ-004 | state | SCR-001, SCR-002 | DOC-001 §2.1 #4 | Partly — state | Q-010 |
| BR-005 | The created DAD account uses the predefined DAD product configuration | REQ-004 | data | SCR-001, SCR-002 | DOC-001 §2.1 #4 | Partly — data | Q-011 |
| BR-006 | The DAD linked in FP-4101 loads into FP-4068 and into FP-4108 | REQ-005 | data | SCR-001, SCR-003, SCR-005 | DOC-001 §4 callouts "DAD entry from 4101 will load here", "DAD will load here here" | Partly — field | Q-013 |

### Module: Bill realization `[bill_realization]`

| REQ | Requirement | Source | Testability | Q |
|---|---|---|---|---|
| REQ-006 | The system shall retrieve/check the associated BTB entitlement amount during bill realization in FP-4108 and FP-4112. | DOC-001 §2.2 #1 | Partly — field | Q-002, Q-013 |
| REQ-007 | The system shall validate the user-entered credit amount against the associated BTB entitlement. | DOC-001 §2.2 #2 | Partly — field | Q-005 |

| BR | Rule | REQ | Kind | Screens | Source | Testability | Q |
|---|---|---|---|---|---|---|---|
| BR-007 | The BTB entitlement amount of the associated transaction is retrieved during bill realization | REQ-006 | data | SCR-003, SCR-004 | DOC-001 §2.2 #1 | Partly — field | Q-002 |
| BR-008 | Credit amount equal to or greater than the BTB entitlement amount → processing is allowed | REQ-007 | validation | SCR-003, SCR-004 | DOC-001 §2.2 #3, §2.6 Table 2 rows "FP-4108", "FP-4112" | Partly — field | Q-005 |
| BR-009 | Credit amount less than the BTB entitlement → transaction blocked with an error message ("The exact wording of the message is not specified") | REQ-007 | validation | SCR-003, SCR-004 | DOC-001 §2.2 #4 | Partly — field | Q-005, Q-006 |

### Module: Payment processing `[payment_processing]`

| REQ | Requirement | Source | Testability | Q |
|---|---|---|---|---|
| REQ-008 | The system shall validate the source account selected for payment processing in FP-4068. | DOC-001 §2.3 #1 | Partly — data | Q-007 |

| BR | Rule | REQ | Kind | Screens | Source | Testability | Q |
|---|---|---|---|---|---|---|---|
| BR-010 | Payment is permitted only from the DAD account linked to the relevant transaction | REQ-008 | validation | SCR-005 | DOC-001 §2.3 #2, §2.6 Table 2 row "FP-4068" | Partly — data | Q-007 |
| BR-011 | Source account is not the linked DAD (a non-DAD or an unlinked account) → processing is blocked | REQ-008 | validation | SCR-005 | DOC-001 §2.3 #3, §2.7 #6 | Partly — trigger | Q-007, Q-009, Q-006 |

### Module: DAD-to-DAD transfer `[dad_transfer]`

| REQ | Requirement | Source | Testability | Q |
|---|---|---|---|---|
| REQ-009 | The system shall provide a new transaction path to transfer funds from one DAD account to another, with source DAD account, destination DAD account and transfer amount. | DOC-001 §2.4 #1, #2 | Partly — screen | Q-008 |

| BR | Rule | REQ | Kind | Screens | Source | Testability | Q |
|---|---|---|---|---|---|---|---|
| BR-012 | Both source and destination must be DAD accounts; otherwise the transfer is not processed | REQ-009 | validation | SCR-006 | DOC-001 §2.4 #3, §2.6 Table 2 row "New path" | Partly — screen | Q-008, Q-009, Q-006 |
| BR-013 | The transfer is processed when the DAD account-type check passes. "Other transfer validations and accounting behavior are not defined" | REQ-009 | process | SCR-006 | DOC-001 §2.4 #4 | Partly — data | Q-008, Q-020 |

### Module: Audit and logging `[audit]`

| REQ | Requirement | Source | Testability | Q |
|---|---|---|---|---|
| REQ-010 | The system shall record DAD account creation, account selection, transfer, bill realization and payment actions. | DOC-001 §2.5 #1 | Partly — screen | Q-012 |

| BR | Rule | REQ | Kind | Screens | Source | Testability | Q |
|---|---|---|---|---|---|---|---|
| BR-014 | Each audit record holds User ID, date and time, action performed, and account details | REQ-010 | audit | SCR-001..SCR-006 | DOC-001 §2.5 #2 | Partly — screen | Q-012 |

### Module: FP-4111 (unconfirmed) `[fp_4111]`

| REQ | Requirement | Source | Testability | Q |
|---|---|---|---|---|
| REQ-011 | **DEPRECATED 2026-11-25** — was "The expected behavior of FP-4111 is confirmed before it is included". A project condition, not system behaviour: now AC-10 = Process. Do not plan or test | DOC-001 §2.6 Table 2 row "FP-4111", §3 #9 | Not testable — scope | Q-017 |

## 8. Acceptance criteria map

| AC | Acceptance criterion (short, in the document's words) | Source | Covered by |
|---|---|---|---|
| AC-1 | Options to create a new DAD account or use an existing one in FP-4101 and FP-4102 | DOC-001 §2.7 #1 | REQ-001, BR-001 |
| AC-2 | BTB entitlement entered → cannot proceed without linking a DAD or selecting create-new | DOC-001 §2.7 #2 | REQ-002, BR-002 |
| AC-3 | New DAD automatically created at authorization using the predefined product configuration | DOC-001 §2.7 #3 | REQ-004, BR-004, BR-005 |
| AC-4 | FP-4108 / FP-4112: credit amount equal to or greater than BTB entitlement is accepted | DOC-001 §2.7 #4 | REQ-007, BR-008 |
| AC-5 | Credit amount below BTB entitlement is blocked with an error message | DOC-001 §2.7 #5 | BR-009 |
| AC-6 | FP-4068: payment only from the linked DAD; non-DAD or unlinked source is blocked | DOC-001 §2.7 #6 | REQ-008, BR-010, BR-011 |
| AC-7 | Transfer path validates both accounts are DAD before processing | DOC-001 §2.7 #7 | REQ-009, BR-012 |
| AC-8 | Audit logs capture User ID, date/time, action, account details for the five actions | DOC-001 §2.7 #8 | REQ-010, BR-014 |
| AC-9 | DAD linkage and related data remain consistent across the specified fast paths | DOC-001 §2.7 #9 | REQ-005, BR-006 |
| AC-10 | FP-4111 behavior confirmed before implementation and final acceptance | DOC-001 §2.7 #10 | Process — not system behaviour (Q-017) |

## 9. Testability findings

| # | Where | Problem | Kind | Q |
|---|---|---|---|---|
| 1 | SCR-001..SCR-005 | Every "NEW UI (After Change)" picture is the old picture; FP-4102 and FP-4112 have no picture of their own | Missing screen | Q-001 |
| 2 | BR-001 | Text: "select either 'Create New DAD Account' or 'Use Existing DAD Account'"; callout: "Check box for open existing dad dropdown" | Contradiction | Q-003 |
| 3 | BR-002, BR-007 | "BTB entitlement amount" is not a label on any screen ("BTB Allow %", "BTB Amount Ccy", "BTB LC Amount(Ccy)" are shown) | Untestable as written | Q-002 |
| 4 | BR-002 | "before the user can proceed" — which action is blocked is not stated | Ambiguous word | Q-004 |
| 5 | BR-008, BR-009 | "credit amount" is not a label on FP-4108; currency of the comparison not stated | Missing limit | Q-005 |
| 6 | BR-002, BR-009, BR-011, BR-012 | No message text for any block; for BR-009 "The exact wording of the message is not specified" (self-declared) | Missing message | Q-006 |
| 7 | BR-010, BR-011 | "relevant transaction" undefined; the callout says the DAD "will load" but §2.3 #1 says the user selects it | Ambiguous word | Q-007 |
| 8 | REQ-009, BR-012, BR-013 | New path: no FP number, roles, or result of "process" ("require confirmation if needed", self-declared) | Missing screen | Q-008 |
| 9 | BR-011, BR-012 | What makes an account "a DAD account" (product code?) is not stated | Untestable as written | Q-009 |
| 10 | BR-004 | Created "at the authorization stage" — no reject / failure behaviour; where the new account number appears is not stated | Undefined state | Q-010 |
| 11 | BR-005 | "predefined DAD product configuration" — nothing a tester can compare against | Untestable as written | Q-011 |
| 12 | REQ-010, BR-014 | No screen or report to view audit records; "account details" not listed | Missing screen | Q-012 |
| 13 | REQ-005, BR-006 | "related transaction processing paths", "consistently" — which FPs not listed; callouts name only 4101 as the source; what the callouts point at is lost | Ambiguous word | Q-013 |
| 14 | SCR-007 | FP-4111 behaviour "not specified; confirmation required" (self-declared) | Untestable as written | Q-017 |

Kind: Ambiguous word · Missing limit · Missing message · Undefined role · Undefined state · Missing screen · Contradiction · Untestable as written.

## 10. Missed scenarios

| Tag | Scenario a tester would check | Related | Q |
|---|---|---|---|
| [UNCLEAR] | Who authorises each FP; may the maker authorise own transaction; what does the authoriser see of the DAD choice? | REQ-004 | Q-014 |
| [MISSING] | Which DAD accounts the "Dropdown for existing DAD" lists: same customer, branch, currency, status? | BR-003 | Q-015 |
| [MISSING] | No BTB entitlement amount entered (blank or zero): are the DAD options hidden, optional or still required? | BR-002 | Q-016 |
| [MISSING] | Linked DAD later closed, frozen, dormant or blocked: what do FP-4068 / FP-4108 do? | BR-006, BR-010 | Q-018 |
| [MISSING] | One DAD linked to several transactions; changing the link after authorization; amendment or reversal of the FP-4101/4102 transaction | REQ-003, REQ-004 | Q-019 |
| [MISSING] | Transfer: same source and destination, zero / negative / max amount, decimals, balance check, currency mismatch, another customer's DAD | BR-012, BR-013 | Q-020 |
| [MISSING] | Partial or multiple realizations of one bill: is each credit, or the total, compared with the entitlement? | BR-008 | Q-021 |
| [MISSING] | Transactions created before the change (no DAD linked): what do FP-4068 / FP-4108 do? | BR-006, BR-010 | Q-022 |
| [MISSING] | Can any role override the blocks in FP-4108 / FP-4112 / FP-4068, and is the override audited? | BR-009, BR-011 | Q-023 |

## 11. Out of scope (as the documents say)

| Item | Source |
|---|---|
| Changes to BTB entitlement calculation logic | DOC-001 §3 #1 |
| Modification of the predefined product configuration for DAD accounts | DOC-001 §3 #2 |
| Changes to GL posting or accounting rules | DOC-001 §3 #3 |
| Enhancements to MIS, regulatory, or other reporting | DOC-001 §3 #4 |
| Bulk DAD account creation or mass-update facility | DOC-001 §3 #5 |
| Integration with external or third-party systems | DOC-001 §3 #6 |
| Changes to the overall Trade Finance workflow beyond the specified paths | DOC-001 §3 #7 |
| Infrastructure, database, or performance-tuning changes | DOC-001 §3 #8 |
| Any additional behavior for FP-4111 until the business workflow is confirmed | DOC-001 §3 #9 |

## 12. Assumptions

- ASSUMPTION — verify (Q-024): DOC-001 has no version or date; analysed as received on 2026-11-25.
- ASSUMPTION — verify (Q-017): FP-4111 gets no test cases until its behaviour is confirmed (DOC-001 §3 #9).

## Changed in this revision

- Testability now names its gap (`Partly — field` etc.); the summary counts by gap.
- REQ-011 deprecated (a project condition, not system behaviour); AC-10 mapped as `Process — not system behaviour (Q-017)`; module `fp_4111` keeps SCR-007 only.
- SCR-007 Change → `unknown (Q-017)`.
- Roles: "Must not do" no longer states a domain assumption — `Not stated (Q-014)`.
- Verdict changed from "Yes, with assumptions" to "No — blocked by Q-001, Q-002, Q-003, Q-005, Q-007, Q-008" under the new step 11 table.
- All message gaps now point to Q-006 (grouped, lettered parts); BR-002, BR-011, BR-012 gained Q-006; finding #6 covers all four blocks.
- DOC-001 version → `Not stated — Q-024`; the `#n` note dropped (the extract now has bullet markers; every citation still points at the same line).
