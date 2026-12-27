---
name: change-impact
description: Handle a new version of a requirement document, or answers to open questions, after the analysis, plan or cases were approved — diff the versions section by section, trace each change to the REQ/BR, SC and TC it touches, propose targeted edits, and (after the user agrees) update only those, keeping every ID. Use for /srs:change.
---

# Change Impact

**Goal:** a new document version or a batch of answers changes only what it
must. Nothing is regenerated from scratch; no ID is renumbered.

## Inputs

| Trigger | What to do first |
|---|---|
| A new document version (`file:"<path>"`) | Save it in `inputs/` under a **new name** (e.g. `*_v2.docx`), run `python scripts/new_project.py --slug <project>` to extract it as a new DOC-, then `python scripts/diff_docs.py extracted/<old>.txt extracted/<new>.txt` |
| Answers to `Q-` (pasted or in `analysis/questions.md`) | Record each answer (who, date) in `questions.md`, Status = Answered |

## Steps

1. **List the changes**: one row per changed section / answered Q-.
2. **Trace** each to the items it touches: REQ/BR (`requirements.md`) →
   SC (`coverage-matrix.json`) → TC (front matter `requirements:` / `scenarios:`).
   `python scripts/check_traceability.py <project>` gives the chain.
3. **Propose** an impact table and STOP for the user's go-ahead:

   | Change | Source | REQ/BR | SC | TC | Proposed edit |
   |---|---|---|---|---|---|
   | Credit must be ≥ entitlement **+ charges** | DOC-002 §2.2 #3 | BR-008 (changed) | SC-012 | TC-007 | new rows; expected result reworded |

4. **After the go-ahead**, edit only those items:
   - changed rule → edit in place, add a "Changed in this revision" line, status back to `draft`
   - new rule → next free ID
   - removed rule → `deprecated` with the reason (never deleted), and its SC/TC `deprecated`
   - an answered Q- → remove the ASSUMPTION from every case that cited it, rewrite the expected result
5. Re-run the checks (`check_requirements`, `check_test_cases`,
   `check_traceability --write`) and list what now needs re-approval.

## Rules

- Approved items change only through this skill, and go back to `draft` until re-approved.
- The old document version stays in `inputs/` and `extracted/`; cite the new DOC- from now on.
- If more than about half of the sections changed, say so and propose a fresh baseline instead.
