# Requirement Analysis — <project name>

> Status: DRAFT

| Analysed on | By | Documents | Mode |
|---|---|---|---|
| YYYY-MM-DD | requirement-analyst | DOC-001 … | SRS only / SRS + URL |

## 1. Summary

- <n> requirements (REQ) · <n> business rules (BR) · <n> screens (SCR) · <n> open questions (Q)
- Testability: <n> Testable · <n> Partly (message <n> · field <n> · …) · <n> Not testable
- **Can test cases be written now?** Yes / Yes, with assumptions (Q-…) / No — blocked by Q-…
- Top risks (max 5, one line each):
  1. …

## 2. Documents read

| DOC | File | Version / date | What it covers | Note |
|---|---|---|---|---|
| DOC-001 | `inputs/<file>` | v1.0, YYYY-MM-DD *or* ASSUMPTION — verify | | 3 pictures; "new UI" pictures reuse the old ones |

## 3. Glossary

| Term | Meaning | Source |
|---|---|---|
| FP | Fast path — a screen opened by its number | DOC-001 §2.1 *or* Q-00n |

## 4. User roles

| Role | Can do | Must not do | Source |
|---|---|---|---|
| Maker | Enters the transaction | Not stated (Q-00n) | DOC-001 §2.1 |

## 5. Modules

| Module | Slug | Screens | Requirements |
|---|---|---|---|
| DAD account selection / creation | `dad_selection` | SCR-001, SCR-002 | REQ-001..REQ-004 |

## 6. Screens and interfaces

| SCR | Name (as in the document) | Module | Type | Change | Fields / controls named | Source |
|---|---|---|---|---|---|---|
| SCR-001 | FP-4101 | `dad_selection` | UI screen | changed | "Create New DAD Account", "Use Existing DAD Account", BTB entitlement amount | DOC-001 §2.1, §4 image1 |

Type: UI screen · API · batch job · report. Change: new · changed · existing, impacted · unknown (Q-nnn).

### Field inventory

| Screen | Field (as in the document) | Kind | Mandatory | Format / limits | Source | Q |
|---|---|---|---|---|---|---|
| SCR-001 | BTB entitlement amount | amount | Not stated | Not stated | DOC-001 §2.1 #2 | Q-00n a |
| SCR-001 | "Dropdown for existing DAD" | list | Yes, when "Use Existing DAD Account" is chosen | — | DOC-001 §4 callout | Q-00n b |

Kind: amount · text · account · list · option · dependent · auto-loaded · date · currency.

## 7. Requirements and business rules

### Module: <name> `[slug]`

| REQ | Requirement | Source | Testability | Q |
|---|---|---|---|---|
| REQ-001 | The system shall … when … | DOC-001 §2.1 #1 | Testable | |

| BR | Rule | REQ | Kind | Screens | Source | Testability | Q |
|---|---|---|---|---|---|---|---|
| BR-001 | … | REQ-001 | validation | SCR-001, SCR-002 | DOC-001 §2.1 #2 | Partly — message | Q-002 |

Kind: validation · limit · permission · state · calculation · display · audit · integration · data · process.

## 8. Acceptance criteria map

| AC | Acceptance criterion (short, in the document's words) | Source | Covered by |
|---|---|---|---|
| AC-1 | Options to create or use an existing DAD account are shown | DOC-001 §2.7 #1 | REQ-001, BR-001 |
| AC-9 | Behaviour of X is confirmed before implementation | DOC-001 §2.7 #9 | Process — not system behaviour (Q-007) |

## 9. Testability findings

| # | Where | Problem | Kind | Q |
|---|---|---|---|---|
| 1 | BR-005 | Error message wording not given | Missing message | Q-004 |

Kind: Ambiguous word · Missing limit · Missing message · Undefined role · Undefined state · Missing screen · Contradiction · Untestable as written.

## 10. Missed scenarios

| Tag | Scenario a tester would check | Related | Q |
|---|---|---|---|
| [MISSING] | What happens when the linked DAD account is closed? | REQ-006 | Q-009 |

Group the rows under three headings that are never left empty —
**Negative**, **Field validation**, **Security** — then **Other**. A heading
that does not apply says why in one line.

## 11. Out of scope (as the documents say)

| Item | Source |
|---|---|

## 12. Assumptions

- ASSUMPTION — verify (Q-nnn): …

## Changed in this revision

- (first draft)
