# Test Plan — SEBL Individual DAD A/C Related Instructions

> Status: DRAFT — not human-approved (allow-draft)

| Prepared | By | Based on | Mode |
|---|---|---|---|
| 2026-11-25 | test-planner | `analysis/requirements.md` (DRAFT — allow-draft), `analysis/questions.md` | SRS only |

## 1. What we test and why

The change ties a DAD (Deferred/Designated Account) to trade-finance transactions with a BTB (Back-to-Back) entitlement: choose or create the DAD in FP-4101 / FP-4102, block bill realization below the entitlement (FP-4108 / FP-4112), allow payment only from the linked DAD (FP-4068), and add a DAD-to-DAD transfer. What hurts most if wrong: money released below the entitlement, or paid from the wrong account.

## 2. Scope matrix

| Module | Functional (UI) | Negative / boundary | Role & authorisation | Audit | Regression | API | Non-functional | Priority | Why |
|---|---|---|---|---|---|---|---|---|---|
| `dad_selection` | In | In — decision table on the DAD rule, option switch | In — maker = checker at authorization (§2.1 #4 hook) | In — via `audit` | In — FP-4101, FP-4102 without BTB amount | Out — no API in the document | Out — §3 #8 | P0 | Gate for every later step |
| `bill_realization` | In | In — below / equal / above | Later — no role named (Q-014, Q-023) | In — via `audit` | In — FP-4108, FP-4112 | Out — no API in the document | Out — §3 #8 | P0 | Stops credit below entitlement |
| `payment_processing` | In | In — non-DAD and unlinked DAD | Later — no role named (Q-014, Q-023) | In — via `audit` | In — FP-4068 | Out — no API in the document | Out — §3 #8 | P0 | Stops payment from the wrong account |
| `dad_transfer` | In | In — account-type check; amount limits Later (Q-020) | Later — no roles stated (Q-008) | In — via `audit` | Out — new path, nothing to regress | Out — no API in the document | Out — §3 #8 | P0 | New money movement |
| `audit` | In — blocked (Q-012) | Out — no rule beyond the fields | Later — who may view (Q-012) | In — blocked (Q-012) | Out — no existing audit screen named | Out — no API in the document | Out — §3 #8 | P1 | Audit of financial actions |
| `fp_4111` | Out | Out | Out | Out | Out | Out | Out | — | Behaviour not specified (§3 #9, Q-017) |

## 3. Out of scope

| Item | Reason |
|---|---|
| Items 1–8 of DOC-001 §3 (entitlement calculation, DAD product setup, GL, MIS, bulk, external systems, wider workflow, performance) | Out of scope by the document |
| FP-4111 | DOC-001 §3 #9; REQ-011 deprecated (Q-017) |
| Linked DAD closed / frozen; link lifecycle; transfer edge cases; partial realization; overrides | Later — no rule in the document (Q-018, Q-019, Q-020, Q-021, Q-023); scenarios added once answered |

## 4. Approach

| Layer | How | Source of expected results |
|---|---|---|
| UI (manual) | One case per scenario; "Repeat on" screens run the same case on FP-4102. Boundary cases step by the currency's smallest unit (0.01) | DOC-001 + answered Q- |

Blocked rules keep `active` scenarios with their Q- listed; the case carries `ASSUMPTION — verify (Q-nnn)`. Only SC-022 (audit) is `blocked`: no place to view the records.

## 5. Test environment and data

- Environment: the BankUltimus test environment with the change deployed (URL in `.env`, never here).
- Users: one maker and one authorizer (two different users — Q-014).
- Data to prepare:
  - one customer with at least 2 existing DAD accounts, and 1 non-DAD account (which products count as DAD: Q-009);
  - FP-4101 transactions with a known BTB entitlement amount: 1 linked to an existing DAD, 1 with create-new, 1 with no entitlement;
  - an FP-4102 transaction with no entitlement;
  - bills for FP-4108 and FP-4112 on those transactions, and one on a transaction created before the change (Q-022).

## 6. Entry and exit criteria

| Entry | Exit |
|---|---|
| Analysis and this plan approved | All P0 and P1 cases run and passed |
| Build with the change deployed | No open critical / high defect |
| Test data from §5 available | Every in-scope REQ/BR traced to ≥1 passed case |
| Blocking Q- answered, or accepted as assumptions by the lead | Open Q- list accepted by the lead |

## 7. Risks and open questions

| Risk | Effect on testing | Q |
|---|---|---|
| SRS only: screen labels and navigation come from the document; every "NEW UI" picture is the old one | Every case must be confirmed on the build; steps may change | Q-001, Q-003 |
| Inputs are DRAFT (allow-draft) | Plan may change when the analysis is approved | — |
| Entitlement and credit fields not named; currency of comparison unknown | The boundary rows (P0) cannot be run until answered | Q-002, Q-005 |
| No message text for any block | Cases check "blocked + a message", not the wording | Q-006 |
| Transfer path, payment source and audit view undefined | P0 transfer / payment results and the audit scenario rest on assumptions | Q-007, Q-008, Q-012 |
| Regression depth limited to the old screenshots' fields | Existing behaviour outside those fields is not covered | Q-026 |

## 8. Coverage at a glance

22 scenarios: P0 10 · P1 11 · P2 1 · P3 0 — by technique: regression 5, equivalence 4, consistency 3, decision table 2, boundary 2, state transition 2, checklist 2, role matrix 1, error guessing 1 — 1 blocked (SC-022) — not covered: 1 (REQ-011, deprecated). See `coverage-matrix.md`.

## Changed in this revision

- (first draft)
