#!/usr/bin/env python3
"""Mechanical check of a project's requirement analysis.

Usage: python scripts/check_requirements.py [project]

Reads analysis/requirements.md and analysis/questions.md (formats: the requirement-analysis
skill's templates). Errors (exit 1):
  - an ID used as a row id twice                 - a REQ/BR/SCR without a DOC- source
  - a BR pointing at an unknown REQ              - Testability not Testable / Partly / Not testable
  - Partly / Not testable without a Q-           - a Q- referenced but missing from questions.md
  - an acceptance criterion mapped to nothing / to unknown ids ('Process — not system behaviour (Q-…)' is allowed)
  - a Screens / Related / Where cell naming a REQ/BR/SCR that does not exist (ranges SCR-001..SCR-006 allowed)
  - a cited DOC-nnn §<number> whose heading number is not in that document's extract
  - a testability-finding row without a Q-
Warnings: a document never cited; an open Q- referenced nowhere; questions.md without a Blocking column;
  template leftovers ('…', '<n>', 'YYYY-MM-DD').
"""
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from qa_common import resolve_project, parse_tables, rows_with_id, ids_in, rel, expand_range  # noqa: E402
import json  # noqa: E402

TESTABILITY = {"testable", "partly", "not testable"}
KINDS = {"validation", "limit", "permission", "state", "calculation", "display", "audit", "integration", "data", "process"}


def main():
    proj = resolve_project(sys.argv[1] if len(sys.argv) > 1 else None)
    req_md, q_md = proj / "analysis" / "requirements.md", proj / "analysis" / "questions.md"
    if not req_md.exists():
        sys.exit(f"missing {rel(req_md)} — run /srs:analyze")
    text = req_md.read_text(encoding="utf-8")
    qtext = q_md.read_text(encoding="utf-8") if q_md.exists() else ""
    errors, warns = [], []

    first_cells = Counter()
    for headers, rows in parse_tables(text):
        for r in rows:
            m = re.fullmatch(r"\**((?:REQ|BR|SCR)-\d{3,})\**", r.get(headers[0], "").strip())
            if m:
                first_cells[m.group(1)] += 1
    errors += [f"{i}: used as a row id {n} times" for i, n in first_cells.items() if n > 1]

    reqs, brs, scrs = rows_with_id(text, "REQ"), rows_with_id(text, "BR"), rows_with_id(text, "SCR")
    questions = rows_with_id(qtext, "Q")

    def check_row(i, r):
        src = r.get("source", "")
        if not re.search(r"DOC-\d{3}", src):
            errors.append(f"{i}: Source must cite a document (DOC-nnn §section) — a Q- belongs in the Q column; got '{src}'")
        t = re.split(r"\s+[—–-]\s+", r.get("testability", "").strip().lower().strip("*"))[0].strip()
        if "testability" in r:
            if t not in TESTABILITY:
                errors.append(f"{i}: Testability '{r.get('testability')}' — use Testable / Partly — <gap> / Not testable — <gap>")
            elif t != "testable" and not re.search(r"Q-\d{3}", r.get("q", "") + r.get("testability", "")):
                errors.append(f"{i}: {r.get('testability')} but no Q- in its Q column")

    for i, r in reqs.items():
        check_row(i, r)
    for i, r in brs.items():
        check_row(i, r)
        parents = ids_in(r.get("req", ""), "REQ")
        if not parents:
            errors.append(f"{i}: no parent REQ in its REQ column")
        errors += [f"{i}: parent {p} does not exist" for p in parents if p not in reqs]
        kind = r.get("kind", "").strip().lower()
        if "kind" in r and kind not in KINDS:
            warns.append(f"{i}: Kind '{r.get('kind')}' is not one of {', '.join(sorted(KINDS))}")
    for i, r in scrs.items():
        if not re.search(r"DOC-\d{3}", r.get("source", "")):
            errors.append(f"{i}: Source must cite a document")

    for q in ids_in(text, "Q"):
        if q not in questions:
            errors.append(f"{q}: referenced in requirements.md but not in questions.md")
    for q, r in questions.items():
        if r.get("status", "").lower().startswith("open") and q not in text:
            warns.append(f"{q}: open but not referenced in requirements.md (fine if it is about the plan)")

    known = set(reqs) | set(brs) | set(scrs)

    def refs(cell):
        out = []
        for tok in re.findall(r"(?:REQ|BR|SCR)-\d{3,}(?:\.\.(?:(?:REQ|BR|SCR)-)?\d{3,})?", cell):
            out += expand_range(tok)
        return out

    for headers, rows in parse_tables(text):
        if headers and headers[0] == "ac":
            for r in rows:
                cov = r.get("covered by", "")
                ids = ids_in(cov, "REQ") + ids_in(cov, "BR")
                if cov.strip().lower().startswith("process"):
                    if not re.search(r"Q-\d{3}", cov):
                        errors.append(f"{r.get('ac')}: 'Process — not system behaviour' needs its Q-")
                    continue
                if not ids:
                    errors.append(f"{r.get('ac')}: acceptance criterion is covered by no REQ/BR")
                errors += [f"{r.get('ac')}: covered by unknown {x}" for x in ids if x not in known]
        for r in rows:
            for col in ("screens", "related", "where", "covered by", "requirements", "screen"):
                for x in refs(r.get(col, "")):
                    if x not in known:
                        errors.append(f"{r.get(headers[0], '?')}: column '{col}' names unknown {x}")
        if headers[:2] == ["#", "where"]:
            for r in rows:
                if not re.search(r"Q-\d{3}", r.get("q", "")):
                    errors.append(f"testability finding #{r.get('#')}: no Q-")

    # every cited DOC-nnn §<number> must exist as a heading number in that extract
    man_p = proj / "extracted" / "manifest.json"
    if man_p.exists():
        heads = {}
        for d in json.loads(man_p.read_text(encoding="utf-8"))["documents"]:
            tf = proj / "extracted" / d.get("text_file", "")
            if d.get("text_file") and tf.exists():
                heads[d["doc_id"]] = set(re.findall(r"(?m)^#{1,6}\s+(\d+(?:\.\d+)*)", tf.read_text(encoding="utf-8")))
        for m in re.finditer(r"(DOC-\d{3})((?:[^|\n]*?§\s*\d+(?:\.\d+)*)+)", text):
            doc = m.group(1)
            if doc in heads and heads[doc]:
                for sec in re.findall(r"§\s*(\d+(?:\.\d+)*)", m.group(2)):
                    if sec not in heads[doc]:
                        errors.append(f"{doc} §{sec}: no such section number in the extract")
    if qtext and not any("blocking" in h for h, _ in [(" ".join(hs), r) for hs, r in parse_tables(qtext)]):
        warns.append("questions.md has no Blocking column (template)")
    for leftover in ("…", "<n>", "YYYY-MM-DD"):
        if leftover in text:
            warns.append(f"template leftover '{leftover}' still in requirements.md")

    man = proj / "extracted" / "manifest.json"
    if man.exists():
        for d in json.loads(man.read_text(encoding="utf-8"))["documents"]:
            if d["doc_id"] not in text:
                warns.append(f"{d['doc_id']} ({d['file']}): never cited")

    def act(d):
        return sum(1 for r in d.values() if "deprecated" not in " ".join(r.values()).lower())

    dep = len(reqs) + len(brs) + len(scrs) - act(reqs) - act(brs) - act(scrs)
    print(f"Project {proj.name}: {act(reqs)} REQ · {act(brs)} BR · {act(scrs)} SCR active"
          f"{f' ({dep} deprecated)' if dep else ''} · "
          f"{len(questions)} Q ({sum(1 for r in questions.values() if r.get('status','').lower().startswith('open'))} open)")
    for e in errors:
        print("ERROR  " + e)
    for w in warns:
        print("WARN   " + w)
    print("PASS" if not errors else f"FAIL — {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
