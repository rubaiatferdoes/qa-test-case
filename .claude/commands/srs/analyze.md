---
description: 'Step 1 — Requirement Analyst agent — REQ-/BR-/SCR- with citations, testability of every statement, missed scenarios a 15-year tester would ask, questions (Q-)'
argument-hint: '[project:<slug>] [module:<slug>] [feedback…]'
---

Launch the `requirement-analyst` agent for: $ARGUMENTS

Pass the project (default: the only project in `projects/`), any subset, and
any feedback (a re-run revises the draft in place and keeps every ID).
When it finishes, run `python scripts/check_requirements.py <project>` yourself and show the result.

Show the user only the agent's short summary and the blocking questions,
then: "Review `analysis/requirements.md` and `analysis/questions.md`.
Approve with `/srs:approve analysis`. Next: `/srs:plan`" — or, when
`project.md` says SRS + URL, "Next: `/srs:explore`, then `/srs:plan`".
