# Coverage Matrix — <project name>

> Status: DRAFT · same content as `coverage-matrix.json` (scripts read the JSON)

## 1. Summary by module

| Module | Requirements / rules | Scenarios | P0 | P1 | P2 | P3 | Not covered |
|---|---|---|---|---|---|---|---|

## 2. Scenarios

| SC | Module | Operation | Requirements | Screen | Layer | Category | Technique | What to prove | Expected outcome | Source | Priority | Repeat on | Questions | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SC-001 | `dad_selection` | `fp_4101` | REQ-001, BR-001 | SCR-001 | UI | positive | equivalence (valid class) | Both DAD options are offered | Options "Create New DAD Account" and "Use Existing DAD Account" are shown | DOC-001 §2.1 #1 | P0 | SCR-002 | Q-001 | active |

| SC-030 | `dad_transfer` | `dad_to_dad_transfer` | REQ-009 | SCR-006 | UI | validation | equivalence + boundary (field checklist: amount) | "transfer amount" field validation: empty, 0, −1, letters, 3 decimals, 0.01, very large, `' " < >` | Each invalid row: not processed, message shown (ASSUMPTION — verify Q-030 c); 0.01: accepted | DOC-001 §2.4 #2 | P1 | — | Q-030 | active |
| SC-040 | `dad_transfer` | `dad_to_dad_transfer` | REQ-009, BR-012 | SCR-006 | UI | security | server-side enforcement (S5) | A non-DAD destination sent by editing the request | Server rejects it; no transfer is made (ASSUMPTION — verify Q-031) | DOC-001 §2.4 #3 | P1 | — | Q-031 | active |

Category: positive · negative · validation · boundary · state · decision · permission · audit · regression · integration · security · data.
Every module with a screen has `negative`, `validation` and `security` scenarios (test-strategy §2a).
Status: active · blocked (only when even the steps cannot be written — the Q- goes in Questions) · deprecated.
Repeat on: other screens where the SAME steps apply (the case runs them as extra rows). Different steps → a separate scenario.
Module = the module that owns the scenario's **operation** (screen) — it is the test-case folder.

## 3. Not covered

| Requirement | Decision | Reason |
|---|---|---|
| BR-020 | Blocked | FP-4111 behaviour not defined (Q-007) |

## JSON shape (`coverage-matrix.json`)

```json
{
  "status": "draft",
  "generated": "YYYY-MM-DD",
  "scenarios": [
    {"id": "SC-001", "module": "dad_selection", "operation": "fp_4101", "requirements": ["REQ-001", "BR-001"], "screen": "SCR-001",
     "layer": "UI", "category": "positive", "technique": "equivalence (valid class)",
     "description": "Both DAD options are offered",
     "expected": "Options 'Create New DAD Account' and 'Use Existing DAD Account' are shown",
     "source": "DOC-001 §2.1 #1", "priority": "P0", "repeat_on": ["SCR-002"], "questions": ["Q-001"], "status": "active"}
  ],
  "not_covered": [
    {"id": "BR-020", "decision": "Blocked", "reason": "FP-4111 behaviour not defined (Q-007)"}
  ]
}
```
