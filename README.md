# qa-test-case

Give it a **requirement document** (SRS, BRD, FRD, technical scope, change
request — `.docx`, `.doc`, `.pdf`) and, if you have one, the **application
URL**. It gives you back:

1. **Requirement analysis**: every testable requirement and rule, each tied to the
   sentence it came from, what is unclear, and the questions to send.
2. **Test plan**: what we test, how deep, what we don't test and why, plus a
   coverage matrix.
3. **Manual test cases** a junior QA can run without asking, in one folder
   per module and one per operation (screen / fast path / API), and a
   traceability matrix that proves every requirement is covered.

It stops at manual test cases: there is no automation or execution stage.

Every step is a Claude Code command (`/srs:…`), and **you approve each
stage** before the next one starts. Every command and argument is listed in
[COMMANDS.md](COMMANDS.md); what each one does step by step is in [docs/command-breakdown.md](docs/command-breakdown.md). The rules all agents follow are in [CLAUDE.md](CLAUDE.md).

```
document(s) ─► /srs:setup ─► /srs:analyze ─► (/srs:explore) ─► /srs:plan ─► /srs:cases ─► /srs:review
                DOC-          REQ- BR- SCR- Q-   OBS- (URL only)   SC-          TC-           REV-
                              ★ you approve      ★ you approve     ★ you approve              ★ you approve
```

## 1. Two modes

| You give | Mode | What happens |
|---|---|---|
| Document only | **SRS only** | Everything comes from the document. Screen labels are "as in the document — confirm on the build" |
| Document + URL | **SRS + URL** | Same, plus a **read-only** walk of the app (log in and browse only, never save) to confirm screen names and labels and find where the build and the document disagree |

The document always decides the expected result. The app is only an observation.

## 2. Setup (once)

Needs: [Claude Code](https://claude.com/claude-code), Python 3.9+. For PDFs: `pip install pdfplumber pypdf`. For old `.doc` files: Microsoft Word or LibreOffice installed.
For SRS + URL only: Node.js 18+, plus:

```bash
cd tools/observe
npm ci            # or: npm install
npx playwright install chromium
node selftest.mjs # proves the read-only guards work, with no real app (expect SELFTEST PASS)
cd ../..
cp .env.example .env   # then fill in APP_URL, APP_USER, APP_PASSWORD
python scripts/check_env.py
```

## 3. A run, step by step

```
/srs:setup project:my_change file:"C:\path\to\SRS.docx"
/srs:analyze                      → read analysis/requirements.md + questions.md
/srs:approve analysis
/srs:explore                      (only with a URL)
/srs:plan                         → read plan/test-plan.md + coverage-matrix.md
/srs:approve plan
/srs:cases
/srs:review                       → read reviews/test-case-review.md
/srs:approve TC-001..TC-040
```

Or `/srs:run project:my_change file:"…"`, which stops at every approval.
Add `allow-draft` to run without stopping. The output then says **not human-approved**.

When the customer answers questions or sends version 2 of the document, use
`/srs:change`. It updates only what changed and keeps every ID.

## 4. What you get (per project)

```
projects/<project>/
├── project.md               mode, documents, stage status
├── inputs/                  the documents you gave (never edited)
├── extracted/               their text, with section markers, and their pictures
├── analysis/requirements.md the testable baseline       analysis/questions.md  questions to send
├── observation/             app vs document (URL mode only)
├── plan/                    test-plan.md · coverage-matrix.md/.json
├── test-cases/              README.md (index + traceability) · <module>/README.md · <module>/<operation>/TC-*.md
└── reviews/                 the review, the mechanical check, the traceability report
```

## 5. IDs — how everything links

`DOC-` document → `REQ-` requirement / `BR-` business rule (`SCR-` screen) →
`SC-` coverage scenario → `TC-` test case. Open points are `Q-`, review findings
`REV-`, app observations `OBS-`. Run `python scripts/check_traceability.py`
to see the full matrix and every gap.

## 6. Safety in one paragraph

The app is never changed: the walker only logs in and browses. It refuses to
click Save, Submit, Authorise, Delete and similar buttons, blocks every write
request after login, and dismisses dialogs. It only visits the app's own
host, and never runs against an environment named "prod". URLs, users and
passwords stay in `.env` (agents cannot read it) and never appear in any
output. Customer documents are never edited.

## 7. Framework layout

```
.claude/agents/      requirement-analyst · app-observer · test-planner · test-case-writer · test-case-reviewer
.claude/commands/srs setup · analyze · explore · plan · cases · review · approve · change · run
.claude/skills/      srs-reading · requirement-analysis · live-app-observation · test-strategy ·
                     manual-test-case · test-case-review · change-impact · qa-orchestration
scripts/             new_project · extract_docs · check_env · check_requirements · check_test_cases ·
                     check_traceability · diff_docs · reset_project  (Python, standard library)
tools/observe/       the read-only browser walker (Playwright) and its self-test
docs/                notes about the framework itself
```
