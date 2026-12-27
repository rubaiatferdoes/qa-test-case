# Commands

Step-by-step detail of every command: [docs/command-breakdown.md](docs/command-breakdown.md).

`/srs:…` → type in Claude Code, in this folder. `python …` / `node …` → a terminal in this folder.

## Run in this order

| # | Command | Does | You then |
|---|---|---|---|
| 0 | `/srs:setup project:<name> file:"<path>"` | Creates `projects/<name>/`, extracts the document(s), and decides the mode | — |
| 1 | `/srs:analyze` | Requirements, rules, screens, testability, questions | Read `analysis/`, then `/srs:approve analysis` |
| 1b | `/srs:explore` | **URL mode only.** Read-only walk of the app | Read `observation/app-vs-srs.md`, then `/srs:approve observation` |
| 2 | `/srs:plan` | Test plan + coverage matrix | Read `plan/`, then `/srs:approve plan` |
| 3 | `/srs:cases` | Manual test cases + traceability | — |
| 4 | `/srs:review` | Reviews and fixes the cases | Read `reviews/test-case-review.md`, then `/srs:approve TC-001..TC-nnn` |
| ↻ | `/srs:change file:"<v2 path>"` or paste answers | Updates only what changed | Re-approve what it lists |
| ▶ | `/srs:run project:<name> file:"<path>"` | All of the above, stopping at each approval | — |

## Useful extras (any command)

| Add | Meaning |
|---|---|
| `project:<name>` | Which project (not needed when there is only one) |
| `allow-draft` | Continue without approval (output says **not human-approved**) |
| `module:<slug>` · `SCR-003` · `REQ-004` · `BR-010..BR-014` · `TC-014` · `P0` · `layer:API` | Work on part only |
| any text after the arguments | Feedback for a re-run: the draft is revised in place and IDs are kept |

## Terminal

| Command | Does |
|---|---|
| `python scripts/check_env.py` | Is everything ready? (READY / NOT READY, and the mode) |
| `python scripts/check_requirements.py <project>` | Checks the analysis (citations, IDs, questions) |
| `python scripts/check_test_cases.py <project>` | Checks the cases (sections, IDs, vague words, no URLs or passwords) |
| `python scripts/check_traceability.py <project> --write` | Requirement → scenario → case matrix, with every gap |
| `python scripts/diff_docs.py <old.txt> <new.txt>` | What changed between two document versions |
| `node tools/observe/selftest.mjs` | Proves the read-only guards work |
| `python scripts/reset_project.py --list` | Every project and the status of each stage |
| `python scripts/reset_project.py <project> --from plan` | Shows what a reset from `plan` would remove (dry run). Add `--yes` to do it |

## Starting a stage again (reset)

`python scripts/reset_project.py <project> --from <stage> [--yes]` removes that stage's output **and every later stage's**, so it can run fresh.
It is a **dry run** until you add `--yes`.

| `--from` | Removes | Keeps |
|---|---|---|
| `setup` | extracted text, analysis, observation, plan, cases, reviews | your documents in `inputs/` |
| `analyze` (default) | analysis, observation, plan, cases, reviews | documents + extracted text |
| `explore` | observation, and the questions it raised | everything else |
| `plan` | plan, cases, reviews, and the questions they raised | analysis |
| `cases` | cases, reviews, and the questions they raised | analysis, plan |
| `review` | review reports; reviewed cases go back to `draft` | the cases themselves |

| Option | Meaning |
|---|---|
| `--all` | Every project (instead of one name) |
| `--delete-project` | Remove the whole project folder, documents included |
| `--force-approved` | Also remove APPROVED work. Without it the reset refuses. To update approved work, use `/srs:change` instead |
