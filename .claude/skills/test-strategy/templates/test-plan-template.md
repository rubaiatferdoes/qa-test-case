# Test Plan — <project name>

> Status: DRAFT

| Prepared | By | Based on | Mode |
|---|---|---|---|
| YYYY-MM-DD | test-planner | analysis/requirements.md (APPROVED — …) | SRS only / SRS + URL |

## 1. What we test and why

<2–3 sentences: the change in plain words, and what would hurt most if it were wrong.>

## 2. Scope matrix

| Module | Functional (UI) | Negative / boundary | Field validation | Role & authorisation | Security | Audit | Regression | API | Non-functional | Priority | Why |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `dad_selection` | In | In | In (4 fields) | In | In (S1–S3, S5–S8) | In | In (FP-4101 old flow) | Out — no API in the document | Out — not in the document | P0 | Blocks the whole DAD flow if wrong |

## 3. Out of scope

| Item | Reason |
|---|---|
| BTB entitlement calculation | Document §3 — only its use is tested |
| Penetration testing, security scanners, load | Needs a specialist team and tools — functional security checks (security checklist) are in scope |

## 4. Approach

| Layer | How | Source of expected results |
|---|---|---|
| UI (manual) | One case per scenario, run on the test environment | the documents + answered Q- |

## 5. Test environment and data

- Environment: <name> (URL in `.env`, never in this file)
- Users: <roles needed — maker, authoriser…>
- Data the team must prepare: <in plain words, with how many>

## 6. Entry and exit criteria

| Entry | Exit |
|---|---|
| Analysis and this plan approved | All P0 and P1 cases run and passed |
| Build with the change deployed | No open critical / high defect |
| Test data from §5 available | Every in-scope REQ/BR traced to ≥1 passed case |

## 7. Risks and open questions

| Risk | Effect on testing | Q |
|---|---|---|

## 8. Coverage at a glance

<n> scenarios: P0 <n> · P1 <n> · P2 <n> · P3 <n> — by technique: … — not covered: <n> (see coverage matrix).

## Changed in this revision

- (first draft)
