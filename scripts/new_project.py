#!/usr/bin/env python3
"""Create (or refresh) a project folder for one requirement document set, and extract its documents.

Usage:
  python scripts/new_project.py --slug <snake_case> [--name "<human name>"] [<file> ...]

- Creates projects/<slug>/ with every stage folder (CLAUDE.md §7).
- Copies the given files into projects/<slug>/inputs/ (never moves or edits them; an existing
  file with the same name is NOT overwritten — rename the new version, e.g. *_v2.docx).
- Extracts every file in inputs/ into extracted/ (scripts/extract_docs.py). DOC- ids are stable:
  a file keeps the id it got first (stored in extracted/manifest.json); a new file gets the next one.
- Writes project.md on first run; on later runs refreshes only its Documents table and Mode line.
Prints a short summary. Exit 1 if a document could not be read.
"""
import argparse
import json
import re
import shutil
import sys
import urllib.request
import ssl
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from qa_common import PROJECTS, load_env, allowed_hosts, host_of, rel  # noqa: E402
from extract_docs import extract_file, write_manifest  # noqa: E402

FOLDERS = ["inputs", "extracted", "analysis", "observation/screens", "observation/walks",
           "plan", "test-cases", "reviews"]
STAGES = [("setup", "extracted/"), ("analyze", "analysis/requirements.md"),
          ("explore", "observation/app-vs-srs.md"), ("plan", "plan/test-plan.md"),
          ("cases", "test-cases/README.md"), ("review", "reviews/test-case-review.md")]


def detect_mode(env):
    url = env.get("APP_URL", "").strip()
    if not url:
        return "SRS only", "APP_URL is empty"
    if "prod" in env.get("APP_ENV_NAME", "").lower():
        return "SRS only", "APP_ENV_NAME contains 'prod' — refused (CLAUDE.md §3)"
    if host_of(url) not in allowed_hosts(env):
        return "SRS only", "APP_URL host is not allow-listed"
    try:
        ctx = ssl.create_default_context()
        if env.get("APP_IGNORE_HTTPS_ERRORS", "true").lower() == "true":
            ctx.check_hostname, ctx.verify_mode = False, ssl.CERT_NONE
        req = urllib.request.Request(url, method="GET", headers={"User-Agent": "qa-test-case-setup"})
        with urllib.request.urlopen(req, timeout=15, context=ctx) as r:
            return "SRS + URL", f"APP_URL reachable (HTTP {r.status})"
    except Exception as e:
        code = getattr(e, "code", None)
        if code and code < 500:
            return "SRS + URL", f"APP_URL reachable (HTTP {code})"
        return "SRS only", f"APP_URL not reachable ({e.__class__.__name__}) — fix it and re-run setup for SRS + URL"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", required=True)
    ap.add_argument("--name", default="")
    ap.add_argument("files", nargs="*")
    a = ap.parse_args()
    if not re.fullmatch(r"[a-z0-9]+(?:_[a-z0-9]+)*", a.slug):
        sys.exit("slug must be snake_case, e.g. sebl_dad_account_instructions")
    proj = PROJECTS / a.slug
    for f in FOLDERS:
        (proj / f).mkdir(parents=True, exist_ok=True)

    skipped = []
    for f in a.files:
        src = Path(f)
        if not src.is_file():
            sys.exit(f"not a file: {f}")
        dst = proj / "inputs" / src.name
        if dst.exists():
            skipped.append(src.name)
            continue
        shutil.copy2(src, dst)

    out = proj / "extracted"
    old = {}
    mpath = out / "manifest.json"
    if mpath.exists():
        old = {d["file"]: d["n"] for d in json.loads(mpath.read_text(encoding="utf-8"))["documents"]}
    nxt = max(old.values(), default=0) + 1
    docs = []
    for f in sorted(p for p in (proj / "inputs").iterdir() if p.is_file() and not p.name.startswith(("~$", "."))):
        n = old.get(f.name)
        if n is None:
            n, nxt = nxt, nxt + 1
        docs.append(extract_file(f, n, out))
    docs.sort(key=lambda d: d["n"])
    manifest = write_manifest(out, docs)

    env = load_env()
    mode, why = detect_mode(env)
    pm = proj / "project.md"
    kept = {}  # Version / date cells written by /srs:analyze survive a refresh
    if pm.exists():
        for line in pm.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and re.fullmatch(r"DOC-\d{3}", cells[0]) and "not read yet" not in cells[3]:
                kept[cells[0]] = cells[3]
    doc_rows = "\n".join(
        f"| {d['doc_id']} | `inputs/{d['file']}` | {d['type']} | "
        f"{kept.get(d['doc_id'], 'ASSUMPTION — verify (version/date not read yet)')} | "
        + (f"`extracted/{d['text_file']}`" if d.get("text_file") else "—")
        + f" | {d.get('error') or d.get('warning') or d.get('converted') or ''} |"
        for d in docs)
    docs_block = ("## Documents\n\n| DOC | File | Type | Version / date | Extract | Note |\n|---|---|---|---|---|---|\n"
                  + doc_rows + "\n")
    mode_block = f"## Mode\n\n**{mode}** — {why}. (Checked {date.today().isoformat()} by `/srs:setup`.)\n"
    if not pm.exists():
        stages = "\n".join(f"| {s} | {'done' if s == 'setup' else 'not started'} | `{o}` | "
                           f"{date.today().isoformat() if s == 'setup' else ''} |" for s, o in STAGES)
        pm.write_text(
            f"# Project: {a.name or a.slug}\n\n> slug: `{a.slug}` · created {date.today().isoformat()}\n\n"
            f"{mode_block}\n{docs_block}\n"
            "## Stages\n\n| Stage | Status | Output | Updated |\n|---|---|---|---|\n" + stages + "\n",
            encoding="utf-8")
    else:
        t = pm.read_text(encoding="utf-8")
        t = re.sub(r"## Mode\n.*?(?=\n## )", mode_block, t, flags=re.S)
        t = re.sub(r"## Documents\n.*?(?=\n## )", docs_block, t, flags=re.S)
        pm.write_text(t, encoding="utf-8")

    print(f"Project: {rel(proj)}")
    print(f"Mode:    {mode} — {why}")
    for d in docs:
        state = d.get("error") or d.get("warning") or "ok"
        print(f"  {d['doc_id']}  {d['file']}  [{state}]  images: {len(d.get('images', []))}"
              f"{', callouts: ' + str(d['callouts']) if d.get('callouts') else ''}")
    if skipped:
        print("Not copied (same name already in inputs/ — rename the new version): " + ", ".join(skipped))
    return 1 if manifest["unreadable"] else 0


if __name__ == "__main__":
    sys.exit(main())
