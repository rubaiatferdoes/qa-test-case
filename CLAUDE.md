# qa-test-case — Shared Rules

An agent-driven QA framework that turns a **requirement document** (SRS,
BRD, FRD, technical scope, change request — `.docx`, `.doc`, `.pdf`, …)
and, when there is one, the **application URL** into:

1. a requirement analysis (what is testable, what is missing, what to ask)
2. a test plan with the test scope and a coverage matrix
3. reviewed **manual test cases** a junior QA can run without asking

Every agent, skill and command relies on this file; none repeats it.
Nothing in `.claude/` or `scripts/` may name a specific customer, product,
host or person — those live only in `projects/` and `.env`.

## 1. Two modes

| Mode | Input | Where expected results come from |
|---|---|---|
| **SRS only** | the documents in `projects/<project>/inputs/`, read through their extracts | the documents. A gap is `ASSUMPTION — verify (Q-nnn)` |
| **SRS + URL** | the documents + `APP_URL` in `.env` | **still the documents**. The live app is an observation (`OBS-`) used to confirm screen names, labels and messages and to find conflicts |

The mode is decided by `/srs:setup`: `APP_URL` set and reachable → SRS + URL,
otherwise SRS only. It is written in `project.md`.

## 2. What counts as "correct"

| Source | Status |
|---|---|
| **The requirement documents** | The intended behaviour. Expected results come from here, cited `<file> §<section>` |
| **Answers to `Q-` questions** (recorded in `analysis/questions.md` with who answered and when) | Same weight as the documents |
| **The live application** (`OBS-`) | **Observation.** Never becomes an expected result on its own |
| **Domain knowledge** (a 15-year tester's experience) | Used to **ask** (missed scenarios, `Q-`), never to answer |

- Never invent a requirement, a limit, a message text or a role. Not written
  down → it is a gap and a `Q-`.
- Documents and app disagreeing is a **finding** (`Conflict`, a `Q-`, maybe a
  suspected bug) — never something an agent settles by picking one side.
- A case whose expected result rests on an unanswered `Q-` is still written,
  with `ASSUMPTION — verify (Q-nnn)` in its Note. It is never left out quietly.

## 3. Safety rules (never break these)

- **Read-only on the application. Always.** In SRS + URL mode an agent may
  **log in, navigate, open screens, open dropdowns and read**. It never
  saves, submits, authorises, approves, rejects, posts, transfers, deletes or
  uploads, and never fills a form and sends it. `tools/observe` enforces this
  (a click guard on action words, and a network write-block by default).
  A screen it cannot reach without a write is recorded `NOT REACHED — needs a write`.
- **Only allow-listed hosts.** `localhost`, `127.0.0.1`, `::1`, the host of
  `APP_URL` and any host in `ALLOWED_HOSTS`. A link to any other host ends the
  walk. Never production: an `APP_ENV_NAME` containing `prod` is refused.
- **Secrets come from `.env` only.** Never write a URL, user name, password or
  token into a document, case or report — write the variable name
  (`<APP_URL>`, `<APP_USER>`). Mask tokens (`eyJ...a1b2`).
- **Never edit the customer's documents** in `inputs/`. Work on the extract.
- **Test data in cases is dummy data**, with the `qa-` prefix where the
  tester types a name. Never real customer names, account numbers or IDs
  from the documents' screenshots — write `<an existing DAD account>`-style
  placeholders and say how to find one.

## 4. IDs (traceability chain)

| Prefix | Meaning | Created by |
|---|---|---|
| `DOC-001` | One source document (file + version/date) | `/srs:setup` |
| `REQ-001` | One testable requirement: "The system shall …" | `/srs:analyze` |
| `BR-001` | One business rule under a REQ: a validation, limit, permission, state or calculation | `/srs:analyze` |
| `SCR-001` | One screen / fast path / API named by the documents, with its fields | `/srs:analyze` |
| `OBS-001` | One observation from the live app | `/srs:explore` |
| `SC-001` | One coverage scenario (what to test, by which technique) | `/srs:plan` |
| `TC-001` | One manual test case | `/srs:cases` |
| `REV-001` | One review finding | `/srs:review` |
| `Q-001` | One open question | any agent (append only) |

The chain is `DOC- → REQ-/BR- → SC- → TC-`, checked by
`scripts/check_traceability.py`. IDs are **per project**, permanent, never
renumbered, never reused. A removed item is marked `deprecated`, never deleted.

## 5. Status and approval

Documents carry `> Status: DRAFT` → `> Status: APPROVED — <name>, YYYY-MM-DD`.
Test cases carry `status:` `draft` → `reviewed` (the reviewer passed it) →
`approved` (a person approved it) → `deprecated`.

| Gate | Before |
|---|---|
| ★1 `analysis/requirements.md` approved | `/srs:plan` (and `/srs:explore`) |
| ★2 `plan/test-plan.md` + `plan/coverage-matrix.md` approved | `/srs:cases` |
| ★3 cases `reviewed` → a person approves them | hand-over to execution |

- Draft input → stop and name the file, unless the arguments say
  `allow-draft` (the output then says **not human-approved**).
- **Never approve on the user's behalf.** "approve REQ…/the plan/TC-001..TC-020"
  from the user is the only approval.
- **Revising a draft:** re-run the command with the feedback; revise in
  place, keep the IDs, end with a short "Changed in this revision" list.
- **Approved is locked.** A new document version goes through `/srs:change`.

## 6. Working on a subset

| Select by | Example |
|---|---|
| Project | `project:sebl_dad_account_instructions` (default: the only project) |
| Module | `module:bill_realization` |
| Screen / fast path | `SCR-003` · `screen:"FP-4108"` |
| Requirement | `REQ-004` · `BR-010..BR-014` |
| Scenario / test case | `SC-014` · `TC-014 TC-020` · `TC-010..TC-015` |
| Priority · type · layer | `P0` · `type:negative` · `layer:API` |

Same kind = OR, different kinds = AND. Agents print the resolved ID list
first, then work only on those. Deprecated items are skipped.

## 7. Folder contract (who writes what)

```
qa-test-case/
├── CLAUDE.md · README.md · COMMANDS.md · .env.example
├── .claude/        agents, commands (/srs:*), skills          — the framework
├── scripts/        Python checks and the document extractor   — the framework
├── tools/observe/  read-only browser walker (Playwright)      — the framework
├── docs/           framework notes, recommendations           — humans
└── projects/<project>/                                         — one per SRS / change request
    ├── project.md            mode, documents (DOC-), stage status        /srs:setup, every stage
    ├── inputs/               the customer's files, never edited          humans (or setup file:)
    ├── extracted/            cited text + images of every input          /srs:setup
    ├── analysis/requirements.md · questions.md                           /srs:analyze (Q-: any agent)
    ├── observation/app-vs-srs.md · screens/ · walks/                     /srs:explore
    ├── plan/test-plan.md · coverage-matrix.md · coverage-matrix.json     /srs:plan
    ├── test-cases/README.md (index + RTM)                                 /srs:cases (reviewer corrects)
    │   └── <module>/README.md · <operation>/TC-*.md   one folder per module, one per operation inside it
    └── reviews/test-case-review.md · test-case-check.md · traceability.md /srs:review
```

**Test case folders.** `test-cases/<module>/<operation>/`. `<module>` = the module slug from the
analysis. `<operation>` = the screen, fast path, API or path the case is run on, `snake_case`
(`fp_4108`, `dad_to_dad_transfer`, `post_transfers_api`). A case that spans several operations is
filed under the operation where it **ends** (where its expected result is checked), inside the
module that owns that operation.

**The framework stops at manual test cases.** No automation, execution or reporting stage.

Generated output never goes into `.claude/`, `scripts/`, `tools/` or `docs/`.

## 8. Pipeline

```
/srs:setup    project folder, extract documents (DOC-), detect mode, readiness
/srs:analyze  REQ-/BR-/SCR-, testability, missed scenarios, Q-          ★1
/srs:explore  (SRS + URL only) read-only walk → OBS-, app-vs-srs         (part of ★1)
/srs:plan     test plan, scope matrix, coverage matrix (SC-)             ★2
/srs:cases    manual test cases (TC-), module indexes, RTM
/srs:review   mechanical check + 12-point review, fix in place (REV-)    ★3
/srs:change   a new document version → update only what it touches
/srs:run      the chain above, stopping at every ★ unless allow-draft
```

## 9. Writing style — for a junior QA

- Short sentences. Tables and checklists. One idea per line.
- Explain a term the first time ("BTB — Back-to-Back letter of credit").
- Name screens, fields and buttons **exactly** as the document (or the live
  app, labelled as such) shows them.
- State a fact once, where it belongs; elsewhere link its ID.
- Never "works correctly", "etc.", "as expected", "appropriate". Say what the
  tester will see.
- Unknowns: `ASSUMPTION — verify (Q-nnn)`. Never guess silently.
- Keep every document short. Before finishing, reread and cut what a junior
  would skim past.
