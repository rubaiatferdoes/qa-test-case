---
name: live-app-observation
description: Walk the live application READ-ONLY (log in, navigate, open screens and dropdowns, read — never save, submit, authorise or delete) to confirm what the approved requirement analysis says about each screen — names, labels, fields, options, messages — and record every difference as Confirmed / Conflict / Undocumented / Not observed. Use for /srs:explore in SRS + URL mode.
---

# Live App Observation (Stage 1b, SRS + URL only)

**Goal:** make the test cases use the real screen names and labels, and find
where the build and the document disagree — without changing anything in
the application.

**Input:** approved `analysis/requirements.md` (its `SCR-` rows are the walk
list), `.env` (`APP_URL`, `APP_USER`, `APP_PASSWORD`, login selectors).
**Output:** `observation/walks/*.walk.json` + `*.result.json`,
`observation/screens/*.png`, and `observation/app-vs-srs.md` from
[templates/app-vs-srs-template.md](templates/app-vs-srs-template.md), `> Status: DRAFT`.

## 1. Read-only, always (CLAUDE.md §3)

- Use ONLY `node tools/observe/observe.mjs --project <p> --walk <name>`.
  Never drive the browser any other way, never call the app with curl.
- Allowed: log in, `goto`, click menus and links, `fill` a search or
  fast-path box to navigate, `check` a checkbox/radio, `select` a dropdown
  option, `press` Enter/Tab, `capture`.
- Never: save, submit, authorise, approve, reject, post, transfer, delete,
  upload. The tool refuses action words and blocks writes; **a refusal is a
  result, not an obstacle** — record the screen as `NOT REACHED — needs a write`.
  Never rephrase a step to get around a guard.
- If navigation itself needs a write (the tool reports blocked requests
  and the next screen never opens), stop and ask the user. Only the user may
  set `OBSERVE_BLOCK_WRITES=false` (the click guard stays on).
- Dialogs are dismissed (Cancel), never accepted.

## 2. Walk

1. One walk per screen (`SCR-`): log in → reach the screen → `capture` →
   toggle each new control the document describes (checkbox, option) →
   `capture` again. Keep walks short; name them `scr-001-fp-4101`.
2. Read `*.result.json`: per capture the frames, fields (label, type,
   required, maxlength, readonly, options), headings, on-screen messages,
   and every blocked request. Open each screenshot.
3. Typing a value to see a **client-side** message (e.g. leaving a field)
   is allowed — it writes nothing. A server-side rule cannot be observed
   read-only: write `Not observable read-only`.

## 3. Compare and record (`OBS-` per fact)

| What the document says | What the app shows | Verdict |
|---|---|---|
| X | X | **Confirmed** — use the app's exact label in test cases |
| X | Y | **Conflict** — `Q-` (and a suspected bug if the app looks wrong). Never pick a side |
| nothing | Y | **Undocumented** — note it; `Q-` only if it affects this change |
| X | not there / not reachable read-only | **Not observed** — say why (not deployed? needs a write?) |

## 4. Rules

- Observations never become expected results. They feed labels, navigation
  steps, and questions.
- Never copy real customer data seen on screen into any file; never keep a
  screenshot of a customer record — capture empty forms only.
- Never write the URL into any document; the tool records paths only.
- End: counts per verdict, the conflicts, `NOT REACHED` screens, and
  "Ready for review. After approval run `/srs:plan`."
