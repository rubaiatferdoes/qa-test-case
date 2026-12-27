---
description: 'Step 2 — Test Planner agent — one-page test plan (scope matrix, approach, entry/exit, risks) and the coverage matrix (REQ/BR → SC- scenarios, technique, priority)'
argument-hint: '[project:<slug>] [module:<slug>] [allow-draft] [feedback…]'
---

Launch the `test-planner` agent for: $ARGUMENTS

Inputs must be approved (`analysis/requirements.md`; in SRS + URL mode also
`observation/app-vs-srs.md`) unless the arguments say `allow-draft` — then
the plan says **not human-approved**.

Afterwards run `python scripts/check_traceability.py <project>` and show
the REQ/BR gaps (there must be none; scenario → case gaps are expected now).

End with the agent's summary and "Review `plan/test-plan.md` and
`plan/coverage-matrix.md`. Approve with `/srs:approve plan`. Next: `/srs:cases`."
