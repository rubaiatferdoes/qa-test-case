#!/usr/bin/env python3
"""Reset a project's generated output so a stage (and everything after it) can run again.

Usage:
  python scripts/reset_project.py <project> [--from <stage>] [--yes] [--force-approved]
  python scripts/reset_project.py <project> --delete-project [--yes] [--force-approved]
  python scripts/reset_project.py --all [--from <stage>] [--yes] [--force-approved]
  python scripts/reset_project.py --list

Stages (each also resets every later one):
  setup    extracted/ + analysis/ + observation/ + plan/ + test-cases/ + reviews/  (inputs/ are KEPT)
  analyze  analysis/ + observation/ + plan/ + test-cases/ + reviews/                (default)
  explore  observation/ — and the Q- rows it raised
  plan     plan/ + test-cases/ + reviews/ — and the Q- rows plan/cases/review raised
  cases    test-cases/ + reviews/          — and the Q- rows cases/review raised
  review   reviews/ only. Cases the reviewer corrected in place stay as they are (status 'reviewed'
           is set back to 'draft' so they are reviewed again)

Safety:
  - DRY RUN unless --yes: prints exactly what would be removed, removes nothing.
  - Works only inside projects/<project>/. Never touches .claude/, scripts/, tools/, docs/ or .env.
  - inputs/ (the customer's documents) are kept unless --delete-project.
  - Refuses when anything it would remove is APPROVED, unless --force-approved.
  - project.md's Stages table is set back to 'not started' for every reset stage.
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from qa_common import PROJECTS, rel  # noqa: E402

ORDER = ["setup", "analyze", "explore", "plan", "cases", "review"]
FOLDERS = {  # what each stage owns
    "setup": ["extracted"],
    "analyze": ["analysis"],
    "explore": ["observation"],
    "plan": ["plan"],
    "cases": ["test-cases"],
    "review": ["reviews"],
}
KEEP_EMPTY = ["inputs", "extracted", "analysis", "observation/screens", "observation/walks",
              "plan", "test-cases", "reviews"]
APPROVED = re.compile(r"(?im)^>\s*Status:\s*APPROVED|^status:\s*approved\s*$|\"status\"\s*:\s*\"approved\"")


def stages_from(stage):
    """The stage plus every later one. 'explore' is a side branch: it resets only itself."""
    if stage == "explore":
        return ["explore"]
    return ORDER[ORDER.index(stage):]


def files_under(p):
    return [p] if p.is_file() else [f for f in p.rglob("*") if f.is_file()]


def approved_in(paths):
    hits = []
    for p in paths:
        for f in files_under(p):
            if f.suffix.lower() in (".md", ".json"):
                try:
                    if APPROVED.search(f.read_text(encoding="utf-8")):
                        hits.append(f)
                except UnicodeDecodeError:
                    pass
    return hits


def plan_reset(proj, stage, delete_project):
    """Return (paths to remove, question rows to drop, cases to set back to draft, stages to mark)."""
    if delete_project:
        return [proj], [], [], []
    stages = stages_from(stage)
    remove = []
    for s in stages:
        for folder in FOLDERS[s]:
            p = proj / folder
            if p.exists() and files_under(p):
                remove.append(p)
    # Q- rows raised by later stages live in analysis/questions.md — drop only those
    drop_q = []
    qfile = proj / "analysis" / "questions.md"
    if "analyze" not in stages and qfile.exists():
        raisers = {s for s in stages}
        for line in qfile.read_text(encoding="utf-8").splitlines():
            cells = [c.strip().lower() for c in line.strip().strip("|").split("|")]
            if cells and re.fullmatch(r"q-\d{3,}", cells[0]) and any(c in raisers for c in cells[1:]):
                drop_q.append(line)
    # review only: corrected cases go back to draft so they are reviewed again
    redraft = []
    if stages == ["review"]:
        for f in (proj / "test-cases").rglob("TC-*.md"):
            if re.search(r"(?m)^status:\s*reviewed\s*$", f.read_text(encoding="utf-8")):
                redraft.append(f)
    return remove, drop_q, redraft, stages


def apply(proj, remove, drop_q, redraft, stages):
    for p in remove:
        if p.is_dir():
            shutil.rmtree(p)
        else:
            p.unlink()
    if not proj.exists():
        return
    for k in KEEP_EMPTY:
        (proj / k).mkdir(parents=True, exist_ok=True)
    if drop_q:
        q = proj / "analysis" / "questions.md"
        kept = [l for l in q.read_text(encoding="utf-8").splitlines() if l not in set(drop_q)]
        q.write_text("\n".join(kept) + "\n", encoding="utf-8")
    for f in redraft:
        t = f.read_text(encoding="utf-8")
        f.write_text(re.sub(r"(?m)^status:\s*reviewed\s*$", "status: draft", t, count=1), encoding="utf-8")
    pm = proj / "project.md"
    if pm.exists() and stages:
        lines = []
        for line in pm.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 4 and cells[0] in stages:
                status = "reset — run /srs:setup again" if cells[0] == "setup" else "not started"
                line = f"| {cells[0]} | {status} | {cells[2]} |  |"
            lines.append(line)
        pm.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Reset a project's generated output (dry run unless --yes).")
    ap.add_argument("project", nargs="?", help="project slug (folder name under projects/)")
    ap.add_argument("--all", action="store_true", help="every project")
    ap.add_argument("--list", action="store_true", help="list projects and their stage status")
    ap.add_argument("--from", dest="stage", choices=ORDER, default="analyze",
                    help="reset this stage and every later one (default: analyze)")
    ap.add_argument("--delete-project", action="store_true", help="remove the whole project folder, inputs included")
    ap.add_argument("--force-approved", action="store_true", help="also remove APPROVED work")
    ap.add_argument("--yes", action="store_true", help="really do it (default is a dry run)")
    a = ap.parse_args()

    projects = sorted(d for d in PROJECTS.iterdir() if d.is_dir()) if PROJECTS.exists() else []
    if a.list:
        for d in projects:
            pm = d / "project.md"
            st = re.findall(r"(?m)^\|\s*(setup|analyze|explore|plan|cases|review)\s*\|\s*([^|]+)\|", pm.read_text(encoding="utf-8")) if pm.exists() else []
            print(f"{d.name}: " + (" · ".join(f"{s}={v.strip()}" for s, v in st) or "(no project.md)"))
        return 0
    if a.all == bool(a.project):
        ap.error("name ONE project, or use --all")
    if a.all and a.delete_project:
        ap.error("--delete-project works on one named project only")
    targets = projects if a.all else [PROJECTS / a.project]
    for t in targets:
        if not t.resolve().is_relative_to(PROJECTS.resolve()) or t.resolve() == PROJECTS.resolve():
            sys.exit(f"refused: {t} is not a project folder under projects/")
        if not t.is_dir():
            sys.exit(f"no such project: {rel(t)} (see --list)")

    blocked = False
    for proj in targets:
        remove, drop_q, redraft, stages = plan_reset(proj, a.stage, a.delete_project)
        what = "DELETE WHOLE PROJECT (inputs included)" if a.delete_project else f"reset from '{a.stage}' ({', '.join(stages)})"
        print(f"\n{rel(proj)} — {what}")
        if not remove and not drop_q and not redraft:
            print("  nothing to reset")
            continue
        for p in remove:
            print(f"  remove  {rel(p)}{'/' if p.is_dir() else ''}  ({len(files_under(p))} files)")
        if drop_q:
            print(f"  drop    {len(drop_q)} question row(s) raised by {', '.join(stages)} from analysis/questions.md")
        for f in redraft:
            print(f"  redraft {rel(f)}  (reviewed → draft)")
        hits = approved_in(remove)
        if hits and not a.force_approved:
            blocked = True
            print(f"  REFUSED: {len(hits)} APPROVED file(s) would be lost, e.g. {rel(hits[0])}")
            print("           use /srs:change for updates, or add --force-approved if you really mean it")
            continue
        if a.yes:
            apply(proj, remove, drop_q, redraft, stages)
            print("  done")
    if not a.yes:
        print("\nDRY RUN — nothing was removed. Add --yes to do it.")
    elif not blocked:
        print("\nNext: " + ("/srs:setup" if a.delete_project or a.stage == "setup" else f"/srs:{a.stage}"))
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main())
