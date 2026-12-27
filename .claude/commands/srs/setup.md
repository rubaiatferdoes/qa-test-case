---
description: 'Step 0 — create or refresh a project from requirement documents (.docx .doc .pdf …): copy them in, extract cited text and pictures (DOC-), decide the mode (SRS only / SRS + URL), check readiness'
argument-hint: 'project:<snake_case> [name:"<human name>"] [file:"<path>" …]'
---

Set up the project: $ARGUMENTS

Do this in this session (no agent):

1. Resolve `project:` (snake_case; ask once if missing — suggest one from the document name) and every `file:"…"`.
2. Run `python scripts/new_project.py --slug <project> [--name "<name>"] <files…>`.
   - A file reported unreadable → tell the user exactly which, and why (e.g. "old .doc and no Word/LibreOffice — save it as .docx"). Stop.
   - "Not copied (same name …)" → a new version needs a new file name; for an approved project that is `/srs:change`.
3. Run `python scripts/check_env.py`. SRS only does not need the app settings — WARN rows are fine. In SRS + URL a FAIL row must be fixed before `/srs:explore`.
4. Open `projects/<project>/extracted/manifest.json` and list per DOC: file, pictures, callouts, warnings (a scanned PDF, a picture reused as "new UI").
5. Reply in a short table: project, mode (and why), documents, readiness, and "Next: `/srs:analyze project:<project>`".

Never print a URL, user name or password. Never edit the files in `inputs/`.
