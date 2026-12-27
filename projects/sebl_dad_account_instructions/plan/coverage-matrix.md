# Coverage Matrix — SEBL Individual DAD A/C Related Instructions

> Status: DRAFT — not human-approved (allow-draft) · same content as `coverage-matrix.json` (scripts read the JSON)

Module = the module of the operation the scenario runs on. Repeat on = same steps on that screen, kept as one case.

## 1. Summary by module

| Module | Requirements / rules | Scenarios | P0 | P1 | P2 | P3 | Not covered |
|---|---|---|---|---|---|---|---|
| `dad_selection` | REQ-001, REQ-002, REQ-003, REQ-004, BR-001, BR-002, BR-003, BR-004, BR-005 | 10 | 4 | 5 | 1 | 0 | 0 |
| `bill_realization` | REQ-005, REQ-006, REQ-007, BR-006, BR-007, BR-008, BR-009 | 5 | 2 | 3 | 0 | 0 | 0 |
| `payment_processing` | REQ-005, REQ-008, BR-006, BR-010, BR-011 | 4 | 2 | 2 | 0 | 0 | 0 |
| `dad_transfer` | REQ-009, BR-012, BR-013 | 2 | 2 | 0 | 0 | 0 | 0 |
| `audit` | REQ-010, BR-014 | 1 | 0 | 1 | 0 | 0 | 0 |
| `fp_4111` | — (REQ-011 deprecated) | 0 | 0 | 0 | 0 | 0 | 1 |

## 2. Scenarios

| SC | Module | Operation | Requirements | Screen | Repeat on | Layer | Category | Technique | What to prove | Expected outcome | Source | Priority | Status | Questions |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SC-001 | `dad_selection` | `fp_4101` | REQ-001, BR-001 | SCR-001 | SCR-002 | UI | positive | checklist (display) | Both DAD options are offered at transaction initiation | "Create New DAD Account" and "Use Existing DAD Account" are shown; choosing "Use Existing DAD Account" opens the "Dropdown for existing DAD" | DOC-001 §2.1 #1, §2.7 #1, §4 callouts | P0 | active | Q-001, Q-003 |
| SC-002 | `dad_selection` | `fp_4101` | REQ-002, BR-002 | SCR-001 | SCR-002 | UI | decision | decision table | With a BTB entitlement amount entered, the user proceeds only after linking a DAD or choosing create-new. Rules: (1) no DAD choice; (2) existing DAD linked; (3) "Create New DAD Account" chosen | Rule 1: the user cannot proceed and an error message is shown (text: Q-006 a). Rules 2 and 3: the user can proceed | DOC-001 §2.1 #2, §2.6 Table 2, §2.7 #2 | P0 | active | Q-002, Q-004, Q-006 |
| SC-003 | `dad_selection` | `fp_4101` | REQ-003, BR-003 | SCR-001 | SCR-002 | UI | positive | equivalence (valid class) | An existing DAD chosen from the dropdown is linked to the transaction | The chosen DAD account is saved as the transaction's linked DAD | DOC-001 §2.1 #3, §4 callout "Dropdown for existing DAD" | P0 | active | Q-001, Q-015 |
| SC-004 | `dad_selection` | `fp_4101` | BR-001, BR-003 | SCR-001 | — | UI | negative | error guessing | Switch the DAD choice before saving: use existing → pick a DAD → switch to create-new → save | ASSUMPTION — verify (Q-003): only the last choice is saved; the DAD picked first is not linked | DOC-001 §2.1 #1, #3 | P2 | active | Q-003 |
| SC-005 | `dad_selection` | `fp_4101` | REQ-004, BR-004 | SCR-001 | SCR-002 | UI | state | state transition | With "Create New DAD Account", the DAD is created at authorization, not at entry | After entry: no new DAD account exists for the transaction. After authorization: a new DAD account exists and is linked to it | DOC-001 §2.1 #4, §2.7 #3 | P0 | active | Q-010, Q-014 |
| SC-006 | `dad_selection` | `fp_4101` | BR-004 | SCR-001 | SCR-002 | UI | state | state transition (reject path) | The authorizer rejects a create-new transaction | ASSUMPTION — verify (Q-010): no DAD account is created | DOC-001 §2.1 #4 | P1 | active | Q-010, Q-014 |
| SC-007 | `dad_selection` | `fp_4101` | BR-005 | SCR-001 | SCR-002 | UI | data | consistency check | The new DAD account carries the predefined DAD product configuration | The new account's product settings equal the predefined DAD product's (settings to compare: Q-011) | DOC-001 §2.1 #4, §2.7 #3 | P1 | active | Q-011 |
| SC-008 | `dad_selection` | `fp_4101` | REQ-004 | SCR-001 | SCR-002 | UI | permission | role matrix (maker = checker) | The maker of a create-new transaction tries to authorize it; a second user then authorizes it | ASSUMPTION — verify (Q-014): the maker cannot authorize own transaction; the second user can, and the DAD is created | DOC-001 §2.1 #4 "at the authorization stage" | P1 | active | Q-014 |
| SC-009 | `dad_selection` | `fp_4101` | REQ-002 | SCR-001 | — | UI | regression | regression | A transaction with no BTB entitlement amount still saves and authorizes | Saved and authorized with no DAD error (ASSUMPTION — verify Q-016); "BTB Allow %", "BTB Amount Ccy" and "If PSF and BTB Allow Then Please Click" keep their values | DOC-001 §2.1 #2 "When a BTB entitlement amount is entered", §4 image1 | P1 | active | Q-016, Q-026 |
| SC-010 | `dad_selection` | `fp_4102` | REQ-002 | SCR-002 | — | UI | regression | regression | A transaction with no BTB entitlement amount still saves and authorizes | Saved and authorized with no DAD error (ASSUMPTION — verify Q-016); the fields of the old FP-4102 screen keep their values (fields: Q-001) | DOC-001 §2.1 #2, §4 "4102 - Existing UI" | P1 | active | Q-001, Q-016, Q-026 |
| SC-011 | `bill_realization` | `fp_4108` | REQ-006, REQ-007, BR-007, BR-008, BR-009 | SCR-003 | — | UI | boundary | boundary values | Credit amount against the BTB entitlement of the associated transaction: entitlement − 0.01 / equal / + 0.01 | Below: blocked, error message shown (text: Q-006 b). Equal: accepted. Above: accepted | DOC-001 §2.2 #1–#4, §2.6 Table 2, §2.7 #4–#5 | P0 | active | Q-002, Q-005, Q-006 |
| SC-012 | `bill_realization` | `fp_4112` | REQ-006, REQ-007, BR-007, BR-008, BR-009 | SCR-004 | — | UI | boundary | boundary values | Credit amount against the BTB entitlement of the associated transaction: entitlement − 0.01 / equal / + 0.01 | Below: blocked, error message shown (text: Q-006 b). Equal: accepted. Above: accepted | DOC-001 §2.2 #1–#4, §2.6 Table 2, §2.7 #4–#5 | P0 | active | Q-001, Q-002, Q-005, Q-006 |
| SC-013 | `bill_realization` | `fp_4108` | REQ-005, BR-006 | SCR-003 | — | UI | integration | consistency check | The DAD linked in FP-4101 loads in FP-4108. Data: DAD linked as existing; DAD created by create-new | The FP-4101 transaction's DAD account number shows where the callout "DAD will load here" points (field: Q-013) | DOC-001 §2.1 #5, §2.7 #9, §4 callout "DAD will load here here" | P1 | active | Q-001, Q-013 |
| SC-014 | `bill_realization` | `fp_4108` | REQ-006 | SCR-003 | — | UI | regression | regression | A bill whose transaction has no BTB entitlement still realizes | Realized with no entitlement error (ASSUMPTION — verify Q-022); "BTB LC %", "BTB LC Amount(Ccy)", "BTB LC Amount(Lcy)" and "FC Account for BTB Payment" still show and keep their values | DOC-001 §2.2, §4 image2 | P1 | active | Q-022, Q-026 |
| SC-015 | `bill_realization` | `fp_4112` | REQ-006 | SCR-004 | — | UI | regression | regression | A bill whose transaction has no BTB entitlement still realizes | Realized with no entitlement error (ASSUMPTION — verify Q-022) | DOC-001 §2.2, §2.6 Table 2 | P1 | active | Q-001, Q-022, Q-026 |
| SC-016 | `payment_processing` | `fp_4068` | REQ-005, BR-006 | SCR-005 | — | UI | integration | consistency check | The DAD linked in FP-4101 loads in FP-4068. Data: DAD linked as existing; DAD created by create-new | The FP-4101 transaction's DAD account loads where the callout "DAD entry from 4101 will load here" points (field: Q-013) | DOC-001 §2.1 #5, §2.7 #9, §4 callout "DAD entry from 4101 will load here" | P1 | active | Q-007, Q-013 |
| SC-017 | `payment_processing` | `fp_4068` | REQ-008, BR-010 | SCR-005 | — | UI | positive | equivalence (valid class) | Payment with the linked DAD as source account | The payment is processed from the linked DAD account | DOC-001 §2.3 #1–#2, §2.6 Table 2, §2.7 #6 | P0 | active | Q-007 |
| SC-018 | `payment_processing` | `fp_4068` | REQ-008, BR-011 | SCR-005 | — | UI | negative | equivalence (invalid classes) | Payment with a wrong source account. Classes: (a) a non-DAD account; (b) a DAD account not linked to this transaction | Each class: processing is blocked and an error message is shown (text: Q-006 c) | DOC-001 §2.3 #3, §2.7 #6 | P0 | active | Q-006, Q-007, Q-009 |
| SC-019 | `payment_processing` | `fp_4068` | REQ-008 | SCR-005 | — | UI | regression | regression | The existing "Foreign Currency Account" fields still work on a payment from the linked DAD | "FC Account No", "Balance", "Payment RateType", "Payment Currency", "Payment Exchange Rate" and "Payment Amount Ccy" still show and keep their values | DOC-001 §2.3, §4 image3 | P1 | active | Q-022, Q-026 |
| SC-020 | `dad_transfer` | `dad_to_dad_transfer` | REQ-009, BR-013 | SCR-006 | — | UI | positive | equivalence (valid class) | Transfer between two DAD accounts, using the fields source DAD account, destination DAD account and transfer amount | The three fields are offered and the transfer is processed (what the tester sees — balances, reference: Q-008) | DOC-001 §2.4 #1, #2, #4 | P0 | active | Q-008, Q-020 |
| SC-021 | `dad_transfer` | `dad_to_dad_transfer` | REQ-009, BR-012 | SCR-006 | — | UI | decision | decision table | Account-type check. Rules: (1) source non-DAD, destination DAD; (2) source DAD, destination non-DAD; (3) both non-DAD | Each rule: the transfer is not processed and an error message is shown (text: Q-006 d) | DOC-001 §2.4 #3, §2.6 Table 2, §2.7 #7 | P0 | active | Q-006, Q-008, Q-009 |
| SC-022 | `audit` | `audit_log` | REQ-010, BR-014 | SCR-001..SCR-006 | — | UI | audit | checklist (audit) | One audit record per action: DAD creation, DAD selection, transfer, bill realization, payment | Each record holds User ID, date and time, action performed and account details | DOC-001 §2.5 #1–#2, §2.7 #8 | P1 | blocked (Q-012) | Q-012 |

Status `active` with Questions: write the case; the expected result carries `ASSUMPTION — verify (Q-nnn)`. `blocked`: even the steps cannot be written.

## 3. Not covered

| Requirement | Decision | Reason |
|---|---|---|
| REQ-011 | Out | Deprecated in the analysis — a project condition, not system behaviour (Q-017) |

## Changed in this revision

- (first draft)
