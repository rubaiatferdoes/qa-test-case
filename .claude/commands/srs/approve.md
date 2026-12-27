---
description: 'Record YOUR approval of a stage output or of test cases — analysis · observation · plan · TC-… — so the next stage may use it'
argument-hint: 'analysis | observation | plan | TC-001..TC-020 … [project:<slug>] [by:"<name>"]'
---

Record the user's approval: $ARGUMENTS

This command is the user's own approval — run it only because the user
typed it, never on your own initiative.

1. Approver name: `by:"…"`, else `git config user.name`, else ask once.
2. Targets:

   | Target | File(s) | Change |
   |---|---|---|
   | `analysis` | `analysis/requirements.md` | `> Status: DRAFT` → `> Status: APPROVED — <name>, <today>` |
   | `observation` | `observation/app-vs-srs.md` | same |
   | `plan` | `plan/test-plan.md`, `plan/coverage-matrix.md`, `"status"` in `plan/coverage-matrix.json` | same / `"approved"` |
   | `TC-…` (ids, ranges) | each case file | `status: reviewed` → `status: approved` |

3. Refuse, and say why, when: the file is missing; a case is still `draft`
   (not reviewed — unless the user adds `skip-review`; then note it in the
   case's change log); `python scripts/check_requirements.py` fails for `analysis`.
4. Update the Stages table in `project.md` (status `approved`, date).
5. Reply: what was approved, by whom, and the next command.
