---
name: test-case-review
description: Review manual test cases before a person approves them — mechanical check first, then 12 judgement checks (right expected result from the document, boundaries complete, one expected result, independent, runnable by a junior, plain words, no duplicates, right role, traceability) — correct the drafts in place, log every finding as REV-, and give a PASS / PASS WITH CHANGES / FAIL verdict. Use for /srs:review.
---

# Test Case Review (Stage 4)

**Goal:** no wrong, duplicated, vague or unrunnable case reaches a person
for approval. Fix what the documents settle; name what only a person can decide.

**Input:** `test-cases/**/TC-*.md` (`status: draft`, or `reviewed` on a
re-review), `analysis/`, `plan/`, `observation/` (SRS + URL).
**Output:** corrected cases (`status: reviewed`), `reviews/test-case-review.md`,
`reviews/test-case-check.md`, `reviews/traceability.md`.

## 1. Mechanical check first

```
python scripts/check_test_cases.py <project> --out reviews/test-case-check.md
python scripts/check_traceability.py <project> --write
```

Every error is a finding below.

## 2. Then judge what a script cannot

| # | Check | How |
|---|---|---|
| R1 | **Expected result matches the source** | Compare with the cited REQ/BR text and its DOC section. Wording, values, equality edges (≥ vs >) exact |
| R2 | **Nothing invented** | Every message, limit, label and role in the case is in the document, an answered Q-, or marked ASSUMPTION + Q- |
| R3 | **Boundaries and validation complete** | below / equal / above for each comparison; min-1/min/max/max+1 for each limit the scenario names; every field in the analysis Field inventory has a `validation` case with the classes of its kind ([field-validation-checklist.md](../test-strategy/references/field-validation-checklist.md)); every block rule has a `negative` case per way to break it; every module has the `security` cases the [security-checklist.md](../test-strategy/references/security-checklist.md) applies. A gap → write the missing case (and its SC- in the coverage matrix, raised by `review`) |
| R4 | **One expected result** | One concrete end state; data-driven rows each have "What should happen" |
| R5 | **Independent** | Preconditions say what must exist and how to get it; no reliance on another case or run order |
| R6 | **Runnable by a junior** | Role to log in as, how to open the screen (module README), exact field names, the value to type, what to look at. Reread it as a first-week QA |
| R7 | **Right role** | Permission cases use the role without the right; authorisation cases use a different user from the maker |
| R8 | **Not a duplicate** | Same screen, input and result as another case → merge (keep the older id; the other `deprecated`) |
| R9 | **Covers its scenarios** | Each listed SC- is really exercised by a step or a data row |
| R10 | **Read-only safe for the tester** | Cleanup says what to undo; no step asks the tester to change data they did not create |
| R11 | **Plain words** | No jargon, no selectors, no "works correctly / as expected"; abbreviations explained or linked |
| R12 | **Front matter matches the body** | screen, layer, type, user, requirements, scenarios all true to the body |

## 3. Correct, don't just comment

| Finding | Action |
|---|---|
| Wrong value the document settles | Fix it; REV- with the citation |
| Missing boundary row, precondition, cleanup, navigation | Add it; REV- |
| Duplicate | Merge into the older case, mark the other `deprecated`; REV- |
| Scenario not covered | Write the missing case (next free TC-); REV- |
| Expectation nothing settles | Do not choose. ASSUMPTION + Q- in Note; REV- `needs decision` |
| Approved case is wrong | Never edit it. REV- `needs decision` + the proposed replacement |

A corrected case gets `status: reviewed` once it has no open finding; a
case with an open `needs decision` stays `draft`. Add a line at the end of
the case: `Change log: YYYY-MM-DD · REV-nnn · <what>`.

## 4. The review file

```markdown
# Test Case Review — <project>
> Reviewed YYYY-MM-DD · <n> cases · Verdict: PASS WITH CHANGES

| REV | Case | Check | Finding | Action | Status |
|---|---|---|---|---|---|
| REV-001 | TC-007 | R3 | no "equal to entitlement" row | row added (DOC-001 §2.2 #3 "equal to or greater") | fixed |
```

Then: coverage after review (from `reviews/traceability.md`), cases by
status, and the questions a person must answer before approving.

## 5. Verdict

| Verdict | When |
|---|---|
| PASS | no findings |
| PASS WITH CHANGES | all findings fixed; `needs decision` items do not block the rest |
| FAIL | a scenario cannot be covered, or the mechanical check still fails after correction |

End: "Ready for approval: `/srs:approve TC-001..TC-040` (or say 'approve …')."
