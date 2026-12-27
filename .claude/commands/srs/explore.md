---
description: 'Step 1b (SRS + URL only) — App Observer agent — read-only walk of the live app (log in, browse, never save) to confirm screens, labels and messages against the analysis'
argument-hint: '[project:<slug>] [SCR-… | screen:"…"] [allow-draft]'
---

Launch the `app-observer` agent for: $ARGUMENTS

Before launching, check `projects/<project>/project.md`: the mode must be
**SRS + URL** (else say "SRS only — nothing to explore; next `/srs:plan`"),
and `analysis/requirements.md` must be approved (unless `allow-draft`).
Run `python scripts/check_env.py` first; any FAIL → stop and show the table.

Read-only is absolute: the agent may only use `tools/observe`. If it reports
that navigation needs a write, show that to the user — only the user may
set `OBSERVE_BLOCK_WRITES=false`.

End with the agent's summary and "Approve with `/srs:approve observation`. Next: `/srs:plan`."
