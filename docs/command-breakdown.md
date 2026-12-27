# Command Breakdown

> Every `/srs:` command: what it is for, what it needs, what it does, what it
> writes, and what you do next. Type the commands in Claude Code, opened in
> `E:\qa-test-case`. The framework stops at **manual test cases**.

## 1. The flow at a glance

```
 document(s) (.docx .doc .pdf)          (optional) APP_URL in .env
        │                                        │
        ▼                                        │
 /srs:setup ──► /srs:analyze ──► ★ approve analysis
                                    │
                                    ├──(SRS + URL only)──► /srs:explore ──► ★ approve observation
                                    ▼                                          │
                                 /srs:plan ◄───────────────────────────────────┘
                                    │
                                    ▼
                              ★ approve plan
                                    │
                                    ▼
                                 /srs:cases ──► /srs:review ──► ★ approve TC-…
                                                                    │
                                                        DONE: manual test cases

 Later: answers to questions or a new document version ──► /srs:change
 Whole chain in one go ──► /srs:run (stops at every ★)
```

★ = **you** approve with `/srs:approve`. No agent ever approves for you.

| # | Command | Who does the work | Main output | Gate after it |
|---|---|---|---|---|
| 0 | `/srs:setup` | the session + scripts | `project.md`, `extracted/` | — |
| 1 | `/srs:analyze` | `requirement-analyst` agent | `analysis/requirements.md`, `analysis/questions.md` | ★ `/srs:approve analysis` |
| 1b | `/srs:explore` | `app-observer` agent (SRS + URL only) | `observation/app-vs-srs.md` | ★ `/srs:approve observation` |
| 2 | `/srs:plan` | `test-planner` agent | `plan/test-plan.md`, `plan/coverage-matrix.md/.json` | ★ `/srs:approve plan` |
| 3 | `/srs:cases` | `test-case-writer` agent | `test-cases/<module>/<operation>/TC-*.md` | — |
| 4 | `/srs:review` | `test-case-reviewer` agent | corrected cases, `reviews/` | ★ `/srs:approve TC-…` |
| — | `/srs:approve` | the session (your approval) | status lines changed | — |
| — | `/srs:change` | the session (change-impact skill) | only the affected items | re-approve what it lists |
| — | `/srs:run` | the session as orchestrator | everything above | stops at each ★ |

All paths below are inside `projects/<project>/`.

---

## 2. `/srs:setup` — start a project

| | |
|---|---|
| **Purpose** | Create the project folder, copy the documents in, turn them into readable text, decide the mode |
| **When** | First, once per document set (one SRS / change request = one project) |
| **Arguments** | `project:<snake_case>` (required) · `name:"<human name>"` · `file:"<path>"` (repeat for several files) |
| **Needs** | Python. For `.doc`: Microsoft Word or LibreOffice. For `.pdf`: `pip install pdfplumber pypdf` |
| **Runs** | `scripts/new_project.py`, `scripts/extract_docs.py`, `scripts/check_env.py` |
| **Writes** | `project.md` (mode, DOC- list, stage table) · `inputs/` (copies of your files) · `extracted/<NN>_<file>.txt` · `extracted/<NN>_media/` (pictures) · `extracted/manifest.json` |
| **Next** | `/srs:analyze` |

**What it does, step by step**
1. Creates `projects/<project>/` with all its sub-folders.
2. Copies each file into `inputs/` without changing it. A file with the same name is **not** overwritten; give a new version a new name.
3. Gives each document a permanent `DOC-` number.
4. Extracts every document to text:
   - headings come out as `# 2.1 …`, bullets as `- …`, tables as `[Table N]`
   - pictures are marked where they sit (`[image: image1.png]`)
   - text boxes drawn on screenshots come out as `[callout: …]`
   - a picture the document reuses is flagged `SAME picture as …`
   - old `.doc` / `.rtf` / `.odt` files are converted through Word or LibreOffice first
5. Decides the mode:

   | Condition | Mode |
   |---|---|
   | `APP_URL` empty | SRS only |
   | `APP_URL` set, allowed and reachable, environment name not "prod" | SRS + URL |
   | `APP_URL` set but unreachable, not allowed, or "prod" | SRS only, with the reason |

6. Runs the readiness check and shows a short table.

**Examples**
```
/srs:setup project:sebl_dad_account_instructions file:"C:\Users\me\Downloads\Technical_Scope.docx"
/srs:setup project:loan_cr_12 name:"Loan CR-12" file:"D:\docs\CR12.doc" file:"D:\docs\CR12_annex.pdf"
```

**If something goes wrong**

| Message | Do |
|---|---|
| `unreadable — no Word or LibreOffice found` | Open the file in Word, save it as `.docx`, run setup again |
| `almost no text — probably a scanned PDF` | Fine. The analyst reads the page pictures. Better: ask for a text copy |
| `Not copied (same name already in inputs/)` | Rename the new version (e.g. `_v2.docx`). On an approved project, use `/srs:change` |

---

## 3. `/srs:analyze` — requirement analysis

| | |
|---|---|
| **Purpose** | Turn the document into a testable baseline, and find what is missing **before** anyone writes a case |
| **When** | After setup. Again with feedback to revise a draft |
| **Arguments** | `project:<slug>` · `module:<slug>` (one module only) · any feedback text |
| **Needs** | `extracted/` from setup |
| **Agent** | `requirement-analyst` (skills: `srs-reading`, `requirement-analysis`) |
| **Writes** | `analysis/requirements.md` · `analysis/questions.md` · `project.md` (version/date, stage row) |
| **Check** | `python scripts/check_requirements.py <project>` must say PASS |
| **Gate** | You read both files, then `/srs:approve analysis` |
| **Next** | `/srs:plan`, or `/srs:explore` first in SRS + URL mode |

**What it does, step by step**
1. Reads every extract and opens every picture.
2. Writes a **glossary** of every abbreviation (FP, BTB, DAD…). A term the document never defines becomes a question.
3. Lists the **roles** (maker, authoriser, system…). It never invents their rights.
4. Lists the **modules**, one per work package or feature.
5. Lists the **screens** (`SCR-`): each fast path, screen, API or report, with its fields in the document's words. Each is marked new · changed · existing, impacted · unknown.
6. Writes the **requirements** (`REQ-`: "The system shall …") and **business rules** (`BR-`, with a Kind such as validation, limit, state…). Each one:
   - cites its source, e.g. `DOC-001 §2.2 #3` (3rd bullet of section 2.2)
   - gets a **testability** verdict: `Testable`, `Partly — <gap>` or `Not testable — <gap>`, where the gap is message · field · limit · trigger · role · state · screen · scope · data
7. Maps every **acceptance criterion** to the REQ/BR that carry it. A project condition, not system behaviour, is mapped as `Process — not system behaviour (Q-…)`.
8. Lists the **testability findings** (vague words, missing limits, missing messages, contradictions, missing screens).
9. Walks the **missed-scenario checklists** (generic, plus the banking pack when it fits) and adds what a 15-year tester would ask.
10. Copies the document's own **out-of-scope** list.
11. Writes **questions** (`Q-`), one per decision a person must make:
    - Blocking = Yes when a core rule cannot get a concrete expected result without the answer
    - rows stay in ID order
12. Writes a **summary**: counts, testability by gap, top 5 risks, and "Can test cases be written now?" (Yes / Yes, with assumptions / No — blocked by Q-…).

**Read before approving**
- The Summary, and the questions marked Blocking = Yes.
- **Contradictions** (`[CONFLICT]`): the document says two different things.
- Anything you know is wrong. Re-run with feedback:
  `/srs:analyze "BR-009 applies to FP-4112 only"`

---

## 4. `/srs:explore` — read-only look at the live app (SRS + URL only)

| | |
|---|---|
| **Purpose** | Use the real screen names and labels in the cases, and find where the build and the document disagree, **without changing anything** |
| **When** | After the analysis is approved, only when `project.md` says SRS + URL |
| **Arguments** | `project:<slug>` · `SCR-…` or `screen:"FP-4108"` (some screens only) · `allow-draft` |
| **Needs** | `.env`: `APP_URL`, `APP_USER`, `APP_PASSWORD` (login selectors optional). `tools/observe` installed (`npm ci`, `npx playwright install chromium`) |
| **Agent** | `app-observer` (skill: `live-app-observation`) |
| **Tool** | `node tools/observe/observe.mjs --project <p> --walk <name>` — the only way the agent may touch the app |
| **Writes** | `observation/walks/*.walk.json` + `*.result.json` · `observation/screens/*.png` · `observation/app-vs-srs.md` · new `Q-` rows |
| **Gate** | `/srs:approve observation` |
| **Next** | `/srs:plan` |

**What it does, step by step**
1. Takes the analysis's screen list as its walk list.
2. For each screen, writes a walk file (log in → reach the screen → capture → toggle the new controls → capture) and runs it.
3. Reads each capture: fields (label, type, required, max length, read-only, dropdown options), headings and messages on screen.
4. Compares each fact with the document and records an `OBS-` row with a verdict:

   | Verdict | Meaning |
   |---|---|
   | Confirmed | The app matches the document. Cases use the app's exact label |
   | Conflict | The app and the document differ. A `Q-` is raised; the agent never picks a side |
   | Undocumented | The app shows something the document does not mention |
   | Not observed | Not there, or not reachable without saving something (`NOT REACHED — needs a write`) |

**The read-only guards (the tool enforces them; they are not optional)**

| Guard | What it stops |
|---|---|
| Host allow-list | Any page or request outside `APP_URL`'s host, `localhost` and `ALLOWED_HOSTS`. Leaving the host ends the walk |
| Write-block | Every POST / PUT / PATCH / DELETE after login (`OBSERVE_BLOCK_WRITES=true`, the default) |
| Click guard | Clicking any button or link named Save, Submit, Authorise, Approve, Reject, Delete, Post, Transfer, Confirm, OK… |
| Dialogs | Always dismissed (Cancel), never accepted |
| Production | An `APP_ENV_NAME` containing "prod" is refused |

If an older app needs a POST just to open a screen, the agent stops and tells
you. Only **you** may set `OBSERVE_BLOCK_WRITES=false`; the click guard stays
on either way. Run `node tools/observe/selftest.mjs` at any time to prove the
guards still work.

---

## 5. `/srs:plan` — test plan and coverage

| | |
|---|---|
| **Purpose** | Decide what we test, how deep and in what order, and what we do not test, with a reason for each |
| **When** | After the analysis (and observation) is approved |
| **Arguments** | `project:<slug>` · `module:<slug>` · `allow-draft` · feedback |
| **Agent** | `test-planner` (skill: `test-strategy`) |
| **Writes** | `plan/test-plan.md` (one page) · `plan/coverage-matrix.md` and `.json` (same content) · `Q-` rows only for questions that block a scope decision |
| **Check** | `python scripts/check_traceability.py <project>`: no requirement may lack a scenario. "No test case" gaps are normal at this stage |
| **Gate** | `/srs:approve plan` |
| **Next** | `/srs:cases` |

**What it does, step by step**
1. **Scope matrix**, module × test type: Functional · Negative/boundary · Role & authorisation · Audit · Regression · API · Non-functional. Each cell is In / Out / Later, with a reason.
2. **Coverage matrix**. For every REQ/BR it picks the technique by rule kind and writes the fewest `SC-` scenarios that cover it:

   | Rule kind | Technique | Typical scenarios |
   |---|---|---|
   | validation / limit | equivalence + boundary | valid, each invalid class, min-1/min/max/max+1 |
   | comparison (≥, ≤) | boundary | below / **equal** / above |
   | state / process | state transition | allowed moves, blocked moves, reject path |
   | several conditions | decision table | one per meaningful combination |
   | permission | role matrix | allowed role, other role, maker = checker |
   | display / audit | checklist | shown / hidden; fields captured |
   | data across screens | consistency | the same data on every screen that shows it |

3. Every scenario names its **module** and **operation** (screen / fast path / path). Together they become the test case folder.
4. Same steps on another screen → `repeat_on`. Open questions → `questions`. Only a scenario whose steps cannot be written at all is `blocked`.
5. Sets **priority by risk** (business impact × chance of a defect):

   | Priority | When |
   |---|---|
   | P0 | Core path of new or changed work; rules that block money or data going wrong |
   | P1 | Negative path of a P0 rule, permissions, audit, regression of a changed screen |
   | P2 | Other validations, display, consistency |
   | P3 | Cosmetic, rare |

6. Writes **not covered** items with a decision (Out / Later / Blocked) and a reason.
7. Rest of the plan: approach, environment and data needs, entry/exit criteria, risks.

---

## 6. `/srs:cases` — write the manual test cases

| | |
|---|---|
| **Purpose** | Turn every active scenario into a case a junior QA can run without asking anyone |
| **When** | After the plan is approved |
| **Arguments** | `project:<slug>` · `module:<slug>` · `SC-…` · `P0` · `allow-draft` · feedback |
| **Agent** | `test-case-writer` (skills: `manual-test-case`, `test-strategy`) |
| **Writes** | `test-cases/<module>/<operation>/TC-*.md` · `test-cases/<module>/README.md` · `test-cases/README.md` (index + RTM) |
| **Checks** | `python scripts/check_test_cases.py <project>` · `python scripts/check_traceability.py <project> --write` |
| **Next** | `/srs:review` |

**Folder layout**
```
test-cases/
├── README.md                        counts, blocking questions, the traceability matrix (RTM)
└── <module>/                        e.g. bill_realization/
    ├── README.md                    glossary, logins, how to open each screen, data to prepare,
    │                                cases grouped by operation
    └── <operation>/                 e.g. fp_4108/
        └── TC-011-<short-title>.md
```
A case that touches several screens is filed under the screen where its result is checked.

**What every case contains**

| Part | What is in it |
|---|---|
| Front matter | id, title, module, operation, screen, layer (UI/API), type, priority, user (role), requirements, scenarios, status |
| Preconditions | Who logs in (never the password), what record must exist and how to find it, which screen to open |
| Test data | Only the values the case sets, as placeholders (`<a bill with a BTB entitlement>`). Several inputs → a table with a "What should happen" column |
| Steps | Numbered, one action each. Ends with Cleanup |
| Expected result | **One** concrete result for the whole case |
| Note | `ASSUMPTION — verify (Q-nnn): …` for every open point, or `none` |

API cases (only when the document describes an API) name the method,
`<APP_URL>/path`, the headers, the full body, how to get a token, and the
expected status code with its name. They never expect a 5xx.

---

## 7. `/srs:review` — review and fix the cases

| | |
|---|---|
| **Purpose** | No wrong, duplicated, vague or unrunnable case reaches you for approval |
| **When** | After `/srs:cases`, and after any re-run |
| **Arguments** | `project:<slug>` · `TC-…` · `module:<slug>` · feedback |
| **Agent** | `test-case-reviewer` (skills: `test-case-review`, `manual-test-case`) |
| **Writes** | Corrected cases (`status: reviewed`) · `reviews/test-case-review.md` (REV- log + verdict) · `reviews/test-case-check.md` · `reviews/traceability.md` |
| **Gate** | `/srs:approve TC-001..TC-nnn` |

**What it does, step by step**
1. Runs both check scripts. Every error becomes a finding.
2. Checks each case by hand against its cited document section:

   | # | Check |
   |---|---|
   | R1 | Expected result matches the source, including ≥ vs > |
   | R2 | Nothing invented (message, limit, label, role) |
   | R3 | Boundary rows complete (below / equal / above) |
   | R4 | Exactly one concrete expected result |
   | R5 | Independent: says what must exist and how to get it |
   | R6 | A first-week QA can run it |
   | R7 | Right role (a different user authorises) |
   | R8 | Not a duplicate |
   | R9 | Really covers its listed scenarios |
   | R10 | Safe cleanup (never asks the tester to undo others' data) |
   | R11 | Plain words, no jargon |
   | R12 | Front matter matches the body |

3. **Fixes** what the document settles. Merges duplicates (the older ID stays; the other is deprecated). Writes missing cases. Logs a `REV-` row for each change.
4. Never chooses when nothing settles a point: it adds the `Q-` and marks it "needs decision".
5. Verdict: **PASS**, **PASS WITH CHANGES** or **FAIL**.

---

## 8. `/srs:approve` — your approval

| | |
|---|---|
| **Purpose** | Record that **you** checked and accepted a stage's output |
| **Arguments** | `analysis` · `observation` · `plan` · `TC-001..TC-020` (ids and ranges) · `project:<slug>` · `by:"<name>"` · `skip-review` |
| **Changes** | `> Status: DRAFT` → `> Status: APPROVED — <name>, <date>`; cases `reviewed` → `approved`; the `project.md` stage row |

It refuses when the file is missing, when a case was never reviewed (unless
you add `skip-review`, which is noted in the case), or when the analysis
check fails. An approved file is **locked**: later changes go through `/srs:change`.

---

## 9. `/srs:change` — answers or a new document version

| | |
|---|---|
| **Purpose** | Update only what a change touches; keep every ID |
| **When** | The customer answers questions, or sends version 2 of the document |
| **Arguments** | `project:<slug>` · `file:"<new version>"` · or paste the answers |
| **Runs** | `scripts/new_project.py` (extracts v2 as a new DOC-) · `scripts/diff_docs.py` (section-by-section diff) · `check_traceability.py` |

**What it does, step by step**
1. Records each answer in `questions.md` (who, date), or extracts the new version and diffs it against the old one.
2. Traces each change: section or answer → REQ/BR → SC → TC.
3. Shows an **impact table** and **stops for your go-ahead**.
4. After you agree, edits only those items:

   | Change | Result |
   |---|---|
   | Changed rule | Edited in place; goes back to draft |
   | New rule | Gets the next free ID |
   | Removed rule | Marked deprecated, never deleted |
   | Answered Q- | The ASSUMPTION line is removed from every case that cited it, and the expected result is rewritten |

5. Re-runs the checks and lists what needs your re-approval.

---

## 10. `/srs:run` — the whole chain

| | |
|---|---|
| **Purpose** | Run setup → analyze → (explore) → plan → cases → review in order |
| **Arguments** | `project:<slug>` · `file:"<path>"` · `from:<stage>` · `to:<stage>` · `allow-draft` · a subset |
| **Behaviour** | One agent at a time. Checks each stage's output before going on. **Stops at every ★** unless `allow-draft`. Updates `project.md`. Ends with one summary table |

```
/srs:run project:my_cr file:"D:\docs\CR.docx"         stops after analyze for your approval
/srs:run from:plan                                     continue after approving the analysis
/srs:run project:my_cr file:"…" allow-draft            no stops — everything marked not human-approved
```

---

## 11. Options that work with every command

| Option | Meaning |
|---|---|
| `project:<slug>` | Which project. Not needed when only one exists |
| `allow-draft` | Use unapproved input. The output says **not human-approved** |
| `module:<slug>` | Only that module |
| `SCR-003` · `screen:"FP-4108"` | Only that screen |
| `REQ-004` · `BR-010..BR-014` | Only those requirements / rules |
| `SC-014` · `TC-014 TC-020` · `TC-010..TC-015` | Only those scenarios / cases |
| `P0` · `type:negative` · `layer:API` | By priority, type or layer |
| free text after the arguments | Feedback for a re-run: revised in place, IDs kept |

Several of the same kind combine with OR (`TC-014 TC-020` = both). Different
kinds combine with AND (`module:bill_realization P0` = P0 cases of that module).

---

## 12. Terminal scripts (no Claude needed)

Run them from `E:\qa-test-case`.

| Script | Does | Typical use |
|---|---|---|
| `python scripts/check_env.py [--no-network]` | READY / NOT READY table and the mode. Never prints secrets | Before setup or explore |
| `python scripts/new_project.py --slug <p> [--name "…"] <files>` | Creates or refreshes a project and extracts its documents | Used by setup / change |
| `python scripts/extract_docs.py <files> --out <dir>` | Extracts documents anywhere (no project) | Look inside a document quickly |
| `python scripts/check_requirements.py <p>` | Citations, IDs, testability, questions, acceptance-criteria map, sections that really exist | After analyze |
| `python scripts/check_test_cases.py <p> [--out reviews/test-case-check.md]` | Front matter, folders, sections, one expected result, vague words, no URLs or passwords, no 5xx expected | After cases / review |
| `python scripts/check_traceability.py <p> [--write]` | REQ/BR → SC → TC matrix, gaps and blocked items. `--write` fills the RTM | After plan / cases / review |
| `python scripts/diff_docs.py <old.txt> <new.txt>` | Added / removed / changed sections between two versions | Inside `/srs:change` |
| `node tools/observe/selftest.mjs` | Proves the read-only guards work against a fake local app | After installing, or any time |
| `python scripts/reset_project.py <p> --from <stage> [--yes]` | Removes a stage's output and every later stage's, so it can run fresh. Dry run unless `--yes`; refuses approved work unless `--force-approved`; keeps `inputs/` unless `--delete-project`. `--list` shows every project's stages | To start a stage again, or clear a project |

---

## 13. IDs: how everything links

| ID | Meaning | Created by |
|---|---|---|
| `DOC-001` | A source document | setup |
| `REQ-001` | A testable requirement | analyze |
| `BR-001` | A business rule under a REQ | analyze |
| `SCR-001` | A screen / fast path / API | analyze |
| `OBS-001` | A fact seen in the live app | explore |
| `SC-001` | A coverage scenario | plan |
| `TC-001` | A manual test case | cases |
| `REV-001` | A review finding | review |
| `Q-001` | An open question | any stage |

`DOC → REQ/BR → SC → TC`. IDs are permanent: never renumbered, never reused.
A removed item is marked `deprecated`, never deleted.
