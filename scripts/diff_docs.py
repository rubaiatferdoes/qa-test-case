#!/usr/bin/env python3
"""Compare two extracted documents section by section — the input to /srs:change.

Usage: python scripts/diff_docs.py <old extract .txt> <new extract .txt>

A section is the text under one Markdown heading ('# 2.1 …'). Prints, per section:
  ADDED · REMOVED · CHANGED (with the changed lines, - old / + new) — unchanged sections are counted only.
Pictures are compared by their [image: …] / [callout: …] lines, so a replaced screenshot shows up.
"""
import difflib
import re
import sys
from pathlib import Path


def sections(path):
    out, cur, buf = {}, "(before first heading)", []
    for line in Path(path).read_text(encoding="utf-8").splitlines()[2:]:  # skip the '# file (DOC-)' line
        if re.match(r"#{1,6} ", line):
            out[cur] = buf
            cur, buf = line.lstrip("# ").strip(), []
        elif line.strip():
            buf.append(line.strip())
    out[cur] = buf
    return {k: v for k, v in out.items() if v or k != "(before first heading)"}


def key(h):
    """'2.1 DAD Account Selection' and '2.1 DAD account selection / creation' pair by their number."""
    m = re.match(r"([\d.]+)\s", h)
    return m.group(1) if m else h.lower()


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    old, new = sections(sys.argv[1]), sections(sys.argv[2])
    ok, nk = {key(h): h for h in old}, {key(h): h for h in new}
    same = 0
    for k in list(dict.fromkeys(list(ok) + list(nk))):
        if k not in nk:
            print(f"\nREMOVED  § {ok[k]}")
        elif k not in ok:
            print(f"\nADDED    § {nk[k]}")
            for line in new[nk[k]]:
                print(f"  + {line}")
        else:
            a, b = old[ok[k]], new[nk[k]]
            title = nk[k] if ok[k] == nk[k] else f"{ok[k]}  →  {nk[k]}"
            if a == b and ok[k] == nk[k]:
                same += 1
                continue
            print(f"\nCHANGED  § {title}")
            for d in difflib.unified_diff(a, b, lineterm="", n=0):
                if d.startswith(("---", "+++", "@@")):
                    continue
                print(f"  {d[0]} {d[1:]}")
    print(f"\n{same} section(s) unchanged.")


if __name__ == "__main__":
    main()
