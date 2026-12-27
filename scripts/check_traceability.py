#!/usr/bin/env python3
"""Requirement Traceability Matrix (RTM): REQ/BR → SC → TC, with every gap.

Usage: python scripts/check_traceability.py [project] [--write]

Reads analysis/requirements.md, plan/coverage-matrix.json and test-cases/**/TC-*.md.
Gaps (exit 1):
  - an active REQ/BR not covered by any scenario and not listed in the matrix's not_covered (with a reason)
  - an active scenario with no test case
  - a test case listing no scenario, or a scenario/requirement that does not exist
With --write: writes reviews/traceability.md and replaces the block between
<!-- RTM:START --> and <!-- RTM:END --> in test-cases/README.md (if the markers are there).
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from qa_common import resolve_project, read_front_matter, rows_with_id  # noqa: E402


def num(i):
    return (i.split("-")[0], int(i.split("-")[1]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project", nargs="?")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    proj = resolve_project(a.project)
    req_text = (proj / "analysis" / "requirements.md").read_text(encoding="utf-8")
    reqs, brs = rows_with_id(req_text, "REQ"), rows_with_id(req_text, "BR")
    cov_p = proj / "plan" / "coverage-matrix.json"
    if not cov_p.exists():
        sys.exit("missing plan/coverage-matrix.json — run /srs:plan")
    cov = json.loads(cov_p.read_text(encoding="utf-8"))
    scen = {s["id"]: s for s in cov["scenarios"] if s.get("status", "active") != "deprecated"}
    not_cov = {n["id"]: n for n in cov.get("not_covered", [])}

    tcs = {}
    for f in sorted((proj / "test-cases").rglob("TC-*.md")):
        fm, _ = read_front_matter(f)
        if fm.get("status") != "deprecated" and fm.get("id"):
            tcs[fm["id"]] = fm

    gaps = []
    sc_by_req, tc_by_sc = defaultdict(list), defaultdict(list)
    for sid, s in scen.items():
        for r in s.get("requirements", []):
            sc_by_req[r].append(sid)
            if r not in reqs and r not in brs and r.startswith(("REQ-", "BR-")):
                gaps.append(f"{sid}: cites unknown {r}")
    for tid, fm in tcs.items():
        lst = fm.get("scenarios") if isinstance(fm.get("scenarios"), list) else []
        if not lst:
            gaps.append(f"{tid}: lists no scenario")
        for s in lst:
            if s not in scen:
                gaps.append(f"{tid}: scenario {s} does not exist (or is deprecated)")
            tc_by_sc[s].append(tid)

    def active(r):
        return "deprecated" not in " ".join(r.values()).lower()

    def order(i):  # each REQ, then its BRs
        if i.startswith("REQ-"):
            return (num(i)[1], 0, 0)
        parents = re.findall(r"REQ-(\d{3,})", brs[i].get("req", ""))
        return (int(parents[0]) if parents else 10**6, 1, num(i)[1])

    rows = []
    for rid in sorted([i for i, r in reqs.items() if active(r)] + [i for i, r in brs.items() if active(r)], key=order):
        sids = sorted(sc_by_req.get(rid, []), key=num)
        tids = sorted({t for s in sids for t in tc_by_sc.get(s, [])}, key=num)
        if rid in not_cov:
            state = f"Not covered — {not_cov[rid].get('decision', 'Out')}: {not_cov[rid].get('reason', '')}"
        elif not sids:
            state = "**GAP — no scenario**"
            gaps.append(f"{rid}: no scenario and not in not_covered")
        elif not tids and all(scen[x].get("status", "").startswith("blocked") for x in sids):
            qs = sorted({q for x in sids for q in scen[x].get("questions", [])})
            state = "Blocked" + (" — " + ", ".join(qs) if qs else "")
        elif not tids:
            state = "**GAP — no test case**"
        else:
            state = "Covered"
        parent = ""
        if rid.startswith("BR-"):
            parent = ", ".join(re.findall(r"REQ-\d{3,}", brs[rid].get("req", "")))
        rows.append((rid, parent, sids, tids, state))
    blocked = []  # a 'blocked' scenario without a case is a decision, not a gap
    for sid in sorted(scen, key=num):
        if not tc_by_sc.get(sid):
            if scen[sid].get("status", "").startswith("blocked"):
                qs = ", ".join(scen[sid].get("questions", [])) or "an open Q-"
                blocked.append(f"{sid}: blocked by {qs} — no case by decision")
            else:
                gaps.append(f"{sid}: no test case")

    covered = sum(1 for r in rows if r[4] == "Covered")
    table = ["| Requirement | Parent | Scenarios | Test cases | State |", "|---|---|---|---|---|"]
    table += [f"| {r} | {p} | {', '.join(s) or '—'} | {', '.join(t) or '—'} | {st} |" for r, p, s, t, st in rows]
    summary = (f"{len(rows)} requirements/rules · {covered} covered · "
               f"{sum(1 for r in rows if r[4].startswith('Not covered'))} not covered by decision · "
               f"{len(scen)} scenarios · {len(tcs)} test cases · {len(gaps)} gap(s)")
    out = "\n".join(table)
    print(summary)
    print(out)
    for g in gaps:
        print("GAP  " + g)
    for b in blocked:
        print("BLOCKED  " + b)
    if a.write:
        (proj / "reviews").mkdir(exist_ok=True)
        (proj / "reviews" / "traceability.md").write_text(
            f"# Traceability — {proj.name}\n\n> Generated by scripts/check_traceability.py — do not edit by hand\n\n"
            f"{summary}\n\n{out}\n\n"
            + ("## Gaps\n\n" + "\n".join(f"- {g}" for g in gaps) + "\n" if gaps else "No gaps.\n")
            + ("\n## Blocked by decision\n\n" + "\n".join(f"- {b}" for b in blocked) + "\n" if blocked else ""),
            encoding="utf-8")
        readme = proj / "test-cases" / "README.md"
        if readme.exists():
            t = readme.read_text(encoding="utf-8")
            if "<!-- RTM:START -->" in t and "<!-- RTM:END -->" in t:
                t = re.sub(r"<!-- RTM:START -->.*?<!-- RTM:END -->",
                           lambda _m: f"<!-- RTM:START -->\n{summary}\n\n{out}\n<!-- RTM:END -->", t, flags=re.S)
                readme.write_text(t, encoding="utf-8")
    return 1 if gaps else 0


if __name__ == "__main__":
    sys.exit(main())
