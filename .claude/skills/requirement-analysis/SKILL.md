---
name: requirement-analysis
description: Turn a requirement document (SRS, BRD, FRD, technical scope, change request) into a testable baseline — modules, roles, screens (SCR-), requirements (REQ-) and business rules (BR-) each cited, an acceptance-criteria map, a testability review of every statement, the scenarios a 15-year tester would ask about, and the questions to send (Q-). Domain-neutral, with optional domain packs. Use for /srs:analyze or when judging whether a requirement document can be tested.
---

# Requirement Analysis (Stage 1)

**Goal:** before anyone writes a test case, know exactly what is testable,
what is missing, and what to ask — every item traceable to a sentence in
the document.

**Input:** `projects/<project>/extracted/` (read with the `srs-reading` skill),
`project.md`, and — on a re-run — the existing `analysis/` files.
**Output:** `analysis/requirements.md` from
[templates/requirements-template.md](templates/requirements-template.md) and
`analysis/questions.md` from [templates/questions-template.md](templates/questions-template.md),
both `> Status: DRAFT`. Then `python scripts/check_requirements.py <project>` must PASS.

## Steps (in order)

1. **Read everything** (srs-reading §2). Open every picture. Fill the
   Documents table and a **Glossary** of every abbreviation a junior QA
   would not know (FP = fast path, BTB, DAD…) — meaning from the document, or
   `Q-` if it never says.
2. **Roles.** Who uses each function (maker, checker/authoriser, admin,
   customer, another system). A role the document implies but never names
   (e.g. "at the authorization stage" implies an authoriser) is listed with
   source = that sentence, and its rights become a `Q-` if unstated.
3. **Modules.** Group by the document's own structure (one module per
   work package / feature / screen family). Slug = `snake_case`.
4. **Screens and interfaces (`SCR-`).** Every screen, fast path, report, API
   or batch job the document names. Change = `new` · `changed` ·
   `existing, impacted` (named but not changed — needs regression). List the
   fields the document names, in its words.
4b. **Field inventory.** One row per field / control the change adds,
   changes or makes conditional (also fields shown in the pictures of a
   changed screen, and fields that load automatically). Columns: Screen ·
   Field (as in the document) · **Kind** (`amount` · `text` · `account` ·
   `list` · `option` · `dependent` · `auto-loaded` · `date` · `currency`) ·
   Mandatory · Format / limits · Source · Q. Mandatory and Format say what
   the document says, or `Not stated`. All `Not stated` formats go into
   **one** `Q-` with a lettered part per field (min, max, decimals,
   mandatory, allowed characters). Kinds and classes:
   [../test-strategy/references/field-validation-checklist.md](../test-strategy/references/field-validation-checklist.md).
5. **Requirements (`REQ-`) and rules (`BR-`).**
   - One `REQ-` per testable capability: "The system shall <do X> when <Y>."
     Keep the document's words; add nothing.
   - One `BR-` per checkable rule under it, with a **Kind**: `validation`,
     `limit`, `permission`, `state`, `calculation`, `display`, `audit`,
     `integration`, `data`, `process`.
   - A statement that covers two screens (e.g. "in FP-4101 and FP-4102") is
     ONE rule that names both screens — the plan multiplies it, not you.
   - **REQ vs BR:** the REQ is the capability. Add a BR only for a separate
     checkable condition (a block, a limit, a comparison, a state, who may do
     it). A REQ with nothing more to check needs no BR — never restate it.
   - **A REQ/BR Source is always a DOC- section.** A `Q-` goes in the Q column, never as the source.
   - **Testability** for each: `Testable` · `Partly — <gap>` · `Not testable — <gap>`,
     using [references/testability-checklist.md](references/testability-checklist.md).
     `<gap>` = the main thing missing, one of: `message` · `field` · `limit` ·
     `trigger` · `role` · `state` · `screen` · `scope` · `data`.
     (`Partly — message`: logic clear, only the wording missing — a very
     different risk from `Partly — field`.) Anything but `Testable` names its `Q-`. Several gaps → name the one that blocks the
     tester most; the others go in the Q text.
6. **Acceptance criteria map.** Every acceptance criterion the document
   lists → the REQ/BR that carry it. A criterion no REQ/BR carries means you
   missed a requirement — add it. A criterion that is a **project condition,
   not system behaviour** ("X is confirmed before implementation") is mapped
   as `Process — not system behaviour (Q-nnn)` — never an invented REQ.
7. **Testability findings.** One row per problem found in step 5 or 6.
8. **Missed scenarios.** Walk
   [references/missed-scenarios.md](references/missed-scenarios.md) — and the
   domain pack that fits (e.g. [references/domain-banking.md](references/domain-banking.md)
   for banking / trade finance / payments). Each item the document does not
   settle and that matters for THIS change is a row tagged `[MISSING]`,
   `[UNCLEAR]` or `[CONFLICT]` (quote both sides) with its `Q-`. Skip items
   that do not apply — say nothing about them.
   **Never skip these three groups** — each needs at least one row per
   module, or one line saying why it does not apply:
   - **Negative** — invalid input, wrong record, wrong state, cancel /
     reject / amend after the change, double submit.
   - **Field validation** — every field in the inventory (step 4b).
   - **Security** — walk [../test-strategy/references/security-checklist.md](../test-strategy/references/security-checklist.md)
     (role access, maker–checker, data scope, server-side enforcement,
     input handling, error messages, session, audit integrity).
9. **Out of scope.** Copy the document's own out-of-scope list (cited).
   Anything else you judge out of scope is a `Q-`, not a decision.
10. **Questions.** One `Q-` per **decision a person must make**, in `questions.md`.
    Group items of one kind into one Q with lettered parts (all undefined
    abbreviations; all missing message texts). Set **Blocking** = `Yes` when a
    case for a **core rule** — the main path of a new or changed function, or a rule that blocks or limits a transaction (priorities do not exist yet; `/srs:plan` sets them) cannot get a concrete expected result without the answer.
    Rows stay in ID order (IDs are permanent); the summary lists the Blocking
    ones first. **Raised by** = `analyze` · `explore` · `plan` · `cases` ·
    `review` · `change`. Plain words — the reader may be a business analyst.
11. **Summary** at the top: counts, testability by gap, the top 5 risks, and
    "Can test cases be written now?":

    | Answer | When |
    |---|---|
    | **Yes** | every rule is Testable, or only `Partly — message` |
    | **Yes, with assumptions** | the tester knows what to type and where; some expected results rest on named open Q- |
    | **No — blocked by Q-…** | for a core rule the tester cannot tell which field, screen or action to use (`field`/`screen`/`trigger` gaps). Cases can still be written with `allow-draft`; each such case carries the Q- in its Note |

## Re-running and subsets

- Re-run with feedback → revise in place, keep IDs, "Changed in this
  revision" list. IDs continue from the highest in the file.
- `module:<slug>` → analyse only that module's sections; leave the rest.
- Approved analysis + a new document version → stop; that is `/srs:change`.

## Rules

- Never invent a requirement, limit, message, role or default. Domain
  knowledge produces **questions**, never answers.
- Never "fix" the document. A contradiction is `[CONFLICT]` + `Q-`.
- If the mode is SRS + URL, do NOT open the app here — that is `/srs:explore`.
- Record the document's version/date in the Documents table and in
  `project.md`; none stated → `Not stated — Q-nnn`.
- In chat show only: counts, top 5 gaps, the blocking questions, and:
  "Ready for review. Approve with `/srs:approve analysis`. Next: `/srs:plan`"
  (SRS + URL: "Next: `/srs:explore`, then `/srs:plan`").
