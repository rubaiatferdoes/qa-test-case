---
description: 'Run the whole workflow — setup, analyze, (explore), plan, cases, review — one agent at a time, checking each output, stopping at every approval gate unless allow-draft'
argument-hint: '[project:<slug>] [file:"<path>" …] [from:<stage>] [to:<stage>] [allow-draft] [subset]'
---

Run the workflow: $ARGUMENTS

Follow `.claude/skills/qa-orchestration/SKILL.md` in this session — you are
the orchestrator. Launch one stage agent at a time, check its output as the
skill's table says, update `project.md`, and stop at each approval gate
unless the arguments say `allow-draft`.

| Stage | Agent |
|---|---|
| setup | (this session: the `/srs:setup` steps) |
| analyze | `requirement-analyst` |
| explore | `app-observer` (SRS + URL only) |
| plan | `test-planner` |
| cases | `test-case-writer` |
| review | `test-case-reviewer` |

Never approve on the user's behalf, never run two stages at once, never do a
stage's work yourself. Close with the one-table summary.
