---
name: qa-orchestration
description: How /srs:run drives the whole workflow in the user's session — setup, analyze, (explore), plan, cases, review — one stage agent at a time, checking each stage's output before the next, stopping at every approval gate unless allow-draft, and resuming from any stage. Read by /srs:run.
---

# Orchestration

`/srs:run` runs in the user's session (a subagent cannot start other
agents). The orchestrator launches one stage agent at a time with the Agent
tool and checks its result; it never does a stage's work itself.

## Arguments

| Argument | Meaning |
|---|---|
| `project:<slug>` | Which project (default: the only one) |
| `file:"<path>"` (repeatable) + `name:"<text>"` | New project: the documents to start from |
| `from:<stage>` · `to:<stage>` | `setup` · `analyze` · `explore` · `plan` · `cases` · `review`. Default: whole chain |
| `allow-draft` | Do not stop at gates; every output then says **not human-approved** |
| a subset (CLAUDE.md §6) | Passed to every stage |

## Stages and checks

| Stage | Agent / action | Check before going on | Gate |
|---|---|---|---|
| setup | the session runs `python scripts/new_project.py …` then `python scripts/check_env.py` | manifest has no unreadable file (else stop and say which to re-save) | — |
| analyze | `requirement-analyst` | `python scripts/check_requirements.py <p>` PASS | ★1 approve `analysis/requirements.md` |
| explore | `app-observer` — **only when project.md says SRS + URL** | `observation/app-vs-srs.md` exists | part of ★1 |
| plan | `test-planner` | `coverage-matrix.json` valid; `check_traceability.py` shows no REQ/BR gap | ★2 approve plan + coverage |
| cases | `test-case-writer` | `check_test_cases.py` has only review-level errors | — |
| review | `test-case-reviewer` | verdict not FAIL | ★3 a person approves the cases |

At a gate (no `allow-draft`): stop, show the stage's short summary and the
exact next action, e.g. "Read `analysis/requirements.md` and
`analysis/questions.md`. Approve with `/srs:approve analysis`, then
`/srs:run from:plan`."

## Rules

- Never approve on the user's behalf. Never run two stages at once. Never
  skip a failed stage silently.
- After each stage, update the Stages table in `project.md` (status, date).
- Close with one table: stage · result · key numbers (DOC, REQ, BR, Q open,
  SC, TC by priority, REV) · next action.
