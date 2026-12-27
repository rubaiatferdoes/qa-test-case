---
name: test-strategy
description: Decide what will be tested, how deep, in what order and what will not — a one-page test plan (scope matrix, approach, entry/exit criteria, risks) and a coverage matrix that turns every approved requirement and business rule into SC- scenarios, each with its technique, layer, expected outcome, source and risk-based priority. Works with documents only, or documents plus live-app observations. Use for /srs:plan or whenever test scope or coverage must be decided.
---

# Test Strategy (Stage 2)

**Think like a test lead, not a transcriber.** The analysis says what
exists; you decide what we test, how deep, in what order, and what we do not
test — and you defend each choice in one line.

**Input (approved):** `analysis/requirements.md`, `analysis/questions.md`,
and in SRS + URL mode `observation/app-vs-srs.md`.
**Output** (`> Status: DRAFT`):
- `plan/test-plan.md` — [templates/test-plan-template.md](templates/test-plan-template.md), **one page**
- `plan/coverage-matrix.md` + `plan/coverage-matrix.json` — same content
  ([templates/coverage-matrix-template.md](templates/coverage-matrix-template.md))

## 1. Scope matrix — module × test type

Columns: Functional (UI) · Negative / boundary · Field validation ·
Role & authorisation · Security · Audit · Regression of impacted screens ·
API (only when the document describes an API) · Non-functional. Each cell
**In / Out / Later** with a one-line reason. "Out" and "Later" always say why.
Negative, Field validation and Security are **In** for every module that
has a screen or field — "Out" there needs a reason a lead would accept
(e.g. "no input on this screen"), never "not in the document".

- Mode SRS only → every UI case is written from the document; screen labels
  are "as in the document — confirm on the build". Say so under Risks.
- Mode SRS + URL → a `Conflict` observation is never covered by an expected
  result until its `Q-` is answered; the scenario still exists, marked blocked.
- A screen marked `existing, impacted` gets **regression** scenarios: what
  must still work unchanged.

## 2. Coverage matrix — requirement → scenarios

For every in-scope `REQ-`/`BR-` choose the technique by **kind**
([references/technique-guide.md](references/technique-guide.md)) and write the
fewest scenarios that cover it:

| Rule kind | Default technique | Typical scenarios |
|---|---|---|
| validation / limit | Equivalence classes + boundary values | valid class; each invalid class; min-1/min/max/max+1; **equal to the limit** |
| calculation / comparison (≥, ≤) | Boundary values | below, equal, above (3 rows of one scenario) |
| state / process | State transition | each allowed move; each blocked move; reject/return path |
| several conditions together | Decision table | one scenario per meaningful rule column |
| permission | Role matrix | allowed role; role without the right; maker = checker |
| display | Checklist | control shown / hidden / enabled per condition |
| audit | Checklist | one per action, fields captured, record cannot be edited |
| integration / data | Consistency | same data on every screen that shows it; downstream reader |

- **A rule that applies to several screens** (`Screens` column) gets one
  scenario per screen when the screens differ; one scenario with a
  "screens to repeat on" row when the steps are identical.
- Every scenario names its **operation** (the screen / fast path / API /
  path it runs on, `snake_case`) — it becomes the test case folder. A
  scenario spanning operations takes the one where its result is checked.
  Its **module** is the module that owns that operation (so a BR of
  `dad_selection` checked on FP-4108 is filed under `bill_realization/fp_4108`).
- Same steps on another screen → list it in `repeat_on`; different steps →
  a separate scenario. Open questions go in `questions`, not in the status.
- The plan may raise a `Q-` that blocks a **scope** decision; its Blocking
  value still follows the analysis rule (often `No`).
- **One scenario = one thing to prove.** Several inputs of the same class
  stay in one scenario (the case becomes data-driven).
### 2a. Mandatory coverage — negative, field validation, security

The REQ/BR walk above covers what the document says. These three add what
a 15-year tester would test anyway. Each scenario traces to the REQ/BR
that introduces the field, screen or action, and names its `Q-` when the
document does not settle the expected result (`ASSUMPTION — verify`).

| Coverage | Source | Scenarios |
|---|---|---|
| **Field validation** | the analysis **Field inventory** + [references/field-validation-checklist.md](references/field-validation-checklist.md) | ≥1 `validation` scenario **per field**, its rows = the classes that apply to the field's kind (G1–G7 + kind classes). Cross-field checks (X1–X5) are separate scenarios. A field with a limit or comparison also gets its `boundary` scenario |
| **Negative** | every BR of kind validation / limit / state / permission + the analysis "Missed scenarios — Negative" rows | ≥1 `negative` scenario per block rule for **each** distinct way to break it (wrong type, wrong status, wrong customer, wrong order); reject / cancel / amend paths; double submit |
| **Security** | [references/security-checklist.md](references/security-checklist.md) S1–S12 | the rows that apply, per module: S1 per screen, S2 per authorised action, S3 per lookup, S5 per money block rule, S6–S8 once per module |
| **Missed scenarios** | analysis §10 | every row becomes a scenario (or a `not_covered` line with a reason) |

Never drop one of these because the document is silent — that is exactly
when it is written with `ASSUMPTION — verify (Q-nnn)`. Deep security
testing (penetration, scanners) is Out of scope, stated once in the plan.

- A rule that cannot be covered (Not testable, blocked by Q-, out of scope)
  goes into `not_covered` with `decision` (Out / Later / Blocked) and reason.
- **API scenarios** only when the document describes an API (method, path,
  fields). Expected status codes only from the document; otherwise `Q-`.
  Never expect a 5xx.

## 3. Priority — risk-based

`Risk = business impact × likelihood of defect`.

| Priority | When |
|---|---|
| P0 | Core happy path of a new/changed function; a control that stops money or data going wrong (block / limit rules) |
| P1 | Negative path of a P0 control; permissions; server-side enforcement and data scope of a money / account rule; validation of a field a P0 control reads; audit of financial actions; regression of a directly impacted screen |
| P2 | Other field validations, boundaries, display rules, consistency; input handling, session, error-message checks |
| P3 | Cosmetic, rare edge cases |

New code and rules that block a transaction are high likelihood. A rule
with an open `Q-` is high risk — say so.

## 4. The rest of the plan (one page)

Approach per layer · test environment and data needs (in plain words, no
URLs) · entry criteria (analysis approved, environment has the build, test
data available) · exit criteria (all P0/P1 executed and passed, zero open
critical/high defects, every in-scope REQ/BR traced to ≥1 case, open Q- list
accepted by the lead) · risks and open questions (link `Q-`, never restate).

## 5. Self-check

- [ ] Every in-scope REQ/BR has ≥1 scenario or is in `not_covered` with a reason
- [ ] Every acceptance criterion is reachable through its REQ/BR
- [ ] Every `existing, impacted` screen has a regression scenario
- [ ] Every block/limit rule has a below / equal / above scenario
- [ ] Every role named has an allowed and a not-allowed scenario (or a Q-)
- [ ] Every field in the Field inventory has a `validation` scenario with the classes of its kind
- [ ] Every block rule has a `negative` scenario per way to break it
- [ ] Security checklist walked: every applicable S-row has a scenario, per module
- [ ] Every analysis "Missed scenarios" row is a scenario or in `not_covered`
- [ ] No scenario expects a 5xx; no expected result rests on an observation alone
- [ ] JSON and Markdown say the same thing; `python scripts/check_traceability.py` shows no REQ/BR gap
      (scenario → test case gaps are expected until `/srs:cases`)

Finish: scope counts, scenarios by priority and technique, items not
covered, and "Ready for review. After approval run `/srs:cases`."
