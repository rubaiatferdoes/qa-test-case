"""Shared helpers for the qa-test-case scripts. Standard library only.

- load_env()          read .env (never printed)
- allowed_hosts()     the host allow-list (CLAUDE.md §3)
- resolve_project()   projects/<slug>/ from an argument, or the only project
- read_front_matter() the YAML-ish front matter of a Markdown file (flat keys, [a, b] lists)
- ids_in(text, prefix) every ID like REQ-001 in a text
- mask()              hide tokens and passwords in any output
"""
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
PROJECTS = ROOT / "projects"
ID_PREFIXES = ("DOC", "REQ", "BR", "SCR", "OBS", "SC", "TC", "REV", "Q")

try:  # Windows consoles default to cp1252; our documents are UTF-8
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass


def load_env(path=None):
    """Return .env as a dict, overlaid by real environment variables."""
    env = {}
    p = Path(path) if path else ROOT / ".env"
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            env[k.strip()] = v
    for k, v in os.environ.items():
        if k.startswith(("APP_", "ALLOWED_", "OBSERVE_", "QA_")):
            env[k] = v
    return env


def host_of(url):
    try:
        return (urlparse(url).hostname or "").lower()
    except ValueError:
        return ""


def allowed_hosts(env):
    hosts = {"localhost", "127.0.0.1", "::1"}
    for key in ("APP_URL", "APP_LOGIN_URL"):
        h = host_of(env.get(key, ""))
        if h:
            hosts.add(h)
    for h in env.get("ALLOWED_HOSTS", "").split(","):
        if h.strip():
            hosts.add(h.strip().lower())
    return hosts


def resolve_project(arg=None):
    """projects/<slug> for 'slug', 'project:slug' or a path; else the only project."""
    if arg:
        slug = arg.split(":", 1)[1] if arg.startswith("project:") else arg
        p = Path(slug)
        if not p.is_absolute():
            p = PROJECTS / slug if (PROJECTS / slug).exists() else ROOT / slug
        if not p.exists():
            sys.exit(f"Project not found: {arg}")
        return p.resolve()
    found = [d for d in PROJECTS.iterdir() if d.is_dir() and (d / "project.md").exists()] if PROJECTS.exists() else []
    if len(found) == 1:
        return found[0]
    if not found:
        sys.exit("No project yet. Run /srs:setup first.")
    sys.exit("Several projects exist; name one: " + ", ".join(d.name for d in found))


FM_RX = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)


def read_front_matter(path):
    """(dict, body). Values: str, or list for [a, b]. Missing front matter → ({}, text)."""
    text = Path(path).read_text(encoding="utf-8")
    m = FM_RX.match(text)
    if not m:
        return {}, text
    data = {}
    for line in m.group(1).splitlines():
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        k, v = line.split(":", 1)
        v = v.split(" #", 1)[0].strip()
        if v.startswith("[") and v.endswith("]"):
            data[k.strip()] = [x.strip().strip("\"'") for x in v[1:-1].split(",") if x.strip()]
        else:
            data[k.strip()] = v.strip("\"'")
    return data, text[m.end():]


def ids_in(text, prefix):
    return sorted(set(re.findall(rf"\b{prefix}-\d{{3,}}\b", text)), key=lambda s: int(s.split("-")[1]))


def expand_range(token):
    """'TC-010..TC-015' → [TC-010, …]; 'TC-014' → [TC-014]."""
    m = re.fullmatch(r"([A-Z]+)-(\d+)\.\.(?:[A-Z]+-)?(\d+)", token)
    if not m:
        return [token]
    p, a, b = m.group(1), int(m.group(2)), int(m.group(3))
    width = max(3, len(m.group(2)))
    return [f"{p}-{i:0{width}d}" for i in range(a, b + 1)]


SECRETS = [
    (re.compile(r'(?i)((?:password|passwd|pwd|secret|api[_-]?key|token)"?\s*[=:]\s*"?)([^\s"`|,;<]{3,})'),
     lambda m: m.group(1) + "<masked>"),
    (re.compile(r"eyJ[A-Za-z0-9_-]{6,}\.[A-Za-z0-9_-]{6,}(?:\.[A-Za-z0-9_-]+)?"),
     lambda m: m.group(0)[:3] + "...<masked>"),
    (re.compile(r"(?i)(bearer|basic)\s+[A-Za-z0-9._~+/=-]{8,}"), lambda m: m.group(1) + " <masked>"),
]


def mask(text):
    for rx, repl in SECRETS:
        text = rx.sub(repl, text)
    return text


def rel(p):
    try:
        return Path(p).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(p)


def parse_tables(text):
    """Every Markdown table in text as (headers, [row dict]). Header names are lower-cased."""
    tables, lines, i = [], text.splitlines(), 0
    while i < len(lines) - 1:
        a, b = lines[i].strip(), lines[i + 1].strip()
        if a.startswith("|") and re.fullmatch(r"\|?(\s*:?-{2,}:?\s*\|)+\s*:?-*:?\s*\|?", b):
            headers = [h.strip().lower() for h in a.strip("|").split("|")]
            rows, i = [], i + 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in split_row(lines[i].strip())]
                rows.append(dict(zip(headers, cells + [""] * (len(headers) - len(cells)))))
                i += 1
            tables.append((headers, rows))
        else:
            i += 1
    return tables


def split_row(line):
    r"""Split a table row on | but not on \| or | inside `code`."""
    line = line.strip().strip("|")
    cells, cur, code = [], "", False
    j = 0
    while j < len(line):
        ch = line[j]
        if ch == "\\" and j + 1 < len(line) and line[j + 1] == "|":
            cur += "|"
            j += 2
            continue
        if ch == "`":
            code = not code
        if ch == "|" and not code:
            cells.append(cur)
            cur = ""
        else:
            cur += ch
        j += 1
    cells.append(cur)
    return cells


def rows_with_id(text, prefix):
    """{id: row} for every table row whose first cell is a <prefix>-nnn id."""
    out = {}
    for headers, rows in parse_tables(text):
        for r in rows:
            first = r.get(headers[0], "")
            m = re.fullmatch(rf"\**({prefix}-\d{{3,}})\**", first.strip())
            if m:
                out[m.group(1)] = r
    return out
