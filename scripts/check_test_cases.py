#!/usr/bin/env python3
"""Mechanical check of a project's manual test cases — what a script can judge, before the reviewer.

Usage: python scripts/check_test_cases.py [project] [--out reviews/test-case-check.md]

Errors (exit 1):
  front matter    missing field · bad layer/type/priority/status · file name does not start with the id
                  · file not in test-cases/<module>/<operation>/ matching its front matter
                  · duplicate id · empty requirements · unknown REQ/BR/SCR/SC/Q id
  body            a required section missing (Preconditions, Test data, Steps, Expected result, Note)
                  · Steps not numbered · more than one "Expected result" section
                  · an expected 5xx · a URL, password or token written into the case
                  · vague wording ("works correctly", "as expected", "etc.", "appropriate", "properly")
                  · an "Actual result" or "Pass/Fail" field
  API cases       no HTTP method named in the Steps
Warnings: likely duplicates (same title), a case with no cleanup line, Q- open but case is approved.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from qa_common import resolve_project, read_front_matter, rows_with_id, ids_in, rel  # noqa: E402

REQUIRED = ["id", "title", "module", "operation", "layer", "type", "priority", "requirements", "scenarios", "status"]
LAYERS = {"UI", "API"}
TYPES = {"positive", "negative", "validation", "boundary", "state", "decision", "permission", "audit", "regression",
         "integration", "security", "data", "e2e"}
STATUSES = {"draft", "reviewed", "approved", "deprecated"}
SECTIONS = ["Preconditions", "Test data", "Steps", "Expected result", "Note"]
VAGUE = re.compile(r"(?i)\b(works? (?:correctly|properly|fine)|as expected|etc\.?|appropriate(?:ly)?|properly|"
                   r"should work|successfully handled)\b")
FIVEXX = re.compile(r"(?i)(?<!never )(?<!not )(?<!no )\b(5\d\d)\b(?!\s*(?:or any 5xx|\)))")
URL = re.compile(r"https?://", re.I)
SECRET = re.compile(r"(?i)(password|pwd|token|secret)\s*[=:]\s*(?!<)[^\s`<]{3,}|eyJ[A-Za-z0-9_-]{10,}")


def section_text(body, name):
    m = re.search(rf"(?ims)^\*\*{re.escape(name)}\*\*\s*\n(.*?)(?=^\*\*[A-Z][^*]+\*\*\s*$|\Z)", body)
    return m.group(1) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project", nargs="?")
    ap.add_argument("--out")
    a = ap.parse_args()
    proj = resolve_project(a.project)
    req_text = (proj / "analysis" / "requirements.md").read_text(encoding="utf-8") \
        if (proj / "analysis" / "requirements.md").exists() else ""
    q_text = (proj / "analysis" / "questions.md").read_text(encoding="utf-8") \
        if (proj / "analysis" / "questions.md").exists() else ""
    known = set(rows_with_id(req_text, "REQ")) | set(rows_with_id(req_text, "BR")) | set(rows_with_id(req_text, "SCR"))
    questions = rows_with_id(q_text, "Q")
    cov = proj / "plan" / "coverage-matrix.json"
    scenarios = {s["id"] for s in json.loads(cov.read_text(encoding="utf-8"))["scenarios"]} if cov.exists() else set()

    files = sorted((proj / "test-cases").rglob("TC-*.md"))
    errors, warns, ids, titles = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
    for f in files:
        fm, body = read_front_matter(f)
        tc = fm.get("id", f.stem[:6])
        ids[tc].append(rel(f))
        if fm.get("status") == "deprecated":
            continue
        E, Wn = errors[tc], warns[tc]
        for k in REQUIRED:
            if k not in fm or fm[k] in ("", []):
                if not (k == "scenarios" and not scenarios):
                    E.append(f"front matter: '{k}' missing or empty")
        rel_parts = f.relative_to(proj / "test-cases").parts
        if len(rel_parts) != 3:
            E.append("not in test-cases/<module>/<operation>/ — one folder per module, one per operation")
        else:
            if fm.get("module") and rel_parts[0] != fm["module"]:
                E.append(f"in folder '{rel_parts[0]}' but module is '{fm['module']}'")
            if fm.get("operation") and rel_parts[1] != fm["operation"]:
                E.append(f"in folder '{rel_parts[1]}' but operation is '{fm['operation']}'")
        if not f.name.startswith(tc + "-"):
            E.append(f"file name {f.name} does not start with {tc}-")
        if fm.get("layer") and fm["layer"] not in LAYERS:
            E.append(f"layer '{fm['layer']}' — use UI or API")
        if fm.get("type") and fm["type"] not in TYPES:
            E.append(f"type '{fm['type']}' — use one of {', '.join(sorted(TYPES))}")
        if fm.get("priority") and fm["priority"] not in {"P0", "P1", "P2", "P3"}:
            E.append(f"priority '{fm['priority']}' — use P0..P3")
        if fm.get("status") and fm["status"] not in STATUSES:
            E.append(f"status '{fm['status']}'")
        reqs = fm.get("requirements", []) if isinstance(fm.get("requirements"), list) else []
        if known:
            E += [f"requirements: unknown {r}" for r in reqs if re.match(r"(REQ|BR|SCR)-", r) and r not in known]
        scs = fm.get("scenarios", []) if isinstance(fm.get("scenarios"), list) else []
        if scenarios:
            E += [f"scenarios: unknown {s}" for s in scs if s not in scenarios]
        for q in ids_in(body, "Q") + [r for r in reqs if r.startswith("Q-")]:
            if questions and q not in questions:
                E.append(f"{q} not in analysis/questions.md")
            elif fm.get("status") == "approved" and questions.get(q, {}).get("status", "").lower().startswith("open"):
                Wn.append(f"approved but rests on open {q}")

        for s in SECTIONS:
            if section_text(body, s) is None:
                E.append(f"section **{s}** missing")
        if len(re.findall(r"(?im)^\*\*Expected result\*\*", body)) > 1:
            E.append("more than one **Expected result** — one per case (data rows carry 'What should happen')")
        steps = section_text(body, "Steps") or ""
        if steps and not re.search(r"(?m)^\s*1\.", steps):
            E.append("Steps are not a numbered list")
        if fm.get("layer") == "API" and not re.search(r"\b(GET|POST|PUT|PATCH|DELETE)\b", steps):
            E.append("API case: Steps name no HTTP method")
        if not re.search(r"(?i)clean ?up|nothing to (clean|delete|undo)", steps):
            Wn.append("no cleanup line in Steps (write 'Cleanup: nothing to undo' if none)")
        exp = (section_text(body, "Expected result") or "") + (section_text(body, "Test data") or "")
        for m in FIVEXX.finditer(exp):
            ctx = exp[max(0, m.start() - 25):m.end() + 5].lower()
            if "never" not in ctx and "not " not in ctx:
                E.append(f"expects a {m.group(1)} — a 5xx is always a bug")
        for m in VAGUE.finditer(body):
            E.append(f"vague wording: '{m.group(0)}'")
        if URL.search(body):
            E.append("a URL is written in the case — use <APP_URL>")
        if SECRET.search(body):
            E.append("a password/token value is written in the case — use <APP_PASSWORD> etc.")
        if re.search(r"(?i)\*\*actual result|pass\s*/\s*fail", body):
            E.append("has an Actual result / Pass-Fail field — run results do not live in the case")
        titles[re.sub(r"\W+", " ", fm.get("title", "").lower()).strip()].append(tc)

    for tc, where in ids.items():
        if len(where) > 1:
            errors[tc].append("duplicate id in " + ", ".join(where))
    for t, tcs in titles.items():
        if t and len(tcs) > 1:
            for tc in tcs:
                warns[tc].append("same title as " + ", ".join(x for x in tcs if x != tc))

    n_err = sum(len(v) for v in errors.values())
    n_warn = sum(len(v) for v in warns.values())
    lines = [f"# Test case check — {proj.name}", "",
             f"{len(files)} case files · {n_err} error(s) · {n_warn} warning(s)", "",
             "| Case | Level | Finding |", "|---|---|---|"]
    for tc in sorted(set(errors) | set(warns)):
        lines += [f"| {tc} | ERROR | {e} |" for e in errors[tc]]
        lines += [f"| {tc} | warn | {w} |" for w in warns[tc]]
    lines.append("")
    lines.append("PASS" if not n_err else "FAIL")
    out = "\n".join(lines)
    if a.out:
        p = proj / a.out if not Path(a.out).is_absolute() else Path(a.out)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(out + "\n", encoding="utf-8")
    print(out)
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())
