#!/usr/bin/env python3
"""Readiness check — prints a READY / NOT READY table. Never prints a URL, user or password.

Usage: python scripts/check_env.py [--no-network]

SRS only needs: Python + the document readers. SRS + URL also needs: APP_URL allow-listed and
reachable, the login settings, Node.js and tools/observe installed (npm ci + playwright chromium).
"""
import argparse
import importlib.util
import shutil
import ssl
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from qa_common import ROOT, load_env, allowed_hosts, host_of  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-network", action="store_true")
    a = ap.parse_args()
    env = load_env()
    rows = []  # (check, ok/warn/fail, detail)

    rows.append(("Python 3.9+", "ok" if sys.version_info >= (3, 9) else "fail", sys.version.split()[0]))
    for mod, why in (("pdfplumber", "PDF text (or pypdf)"), ("pypdf", "PDF text/images"), ("openpyxl", "Excel annexes")):
        rows.append((f"python: {mod}", "ok" if importlib.util.find_spec(mod) else "warn",
                     why + ("" if importlib.util.find_spec(mod) else f" — pip install {mod}")))
    word = sys.platform == "win32"
    soffice = shutil.which("soffice") or Path(r"C:\Program Files\LibreOffice\program\soffice.exe").exists()
    rows.append(("old .doc/.rtf converter", "ok" if (word or soffice) else "warn",
                 "Microsoft Word (Windows) or LibreOffice" + ("" if (word or soffice) else " — none found; save .doc as .docx")))
    rows.append((".env file", "ok" if (ROOT / ".env").exists() else "warn",
                 "present" if (ROOT / ".env").exists() else "missing — copy .env.example (needed only for SRS + URL)"))

    url = env.get("APP_URL", "").strip()
    if not url:
        rows.append(("APP_URL", "warn", "empty → mode SRS only"))
    else:
        name = env.get("APP_ENV_NAME", "")
        rows.append(("APP_ENV_NAME not production", "fail" if "prod" in name.lower() else "ok", name or "(empty)"))
        hosts = allowed_hosts(env)
        rows.append(("APP_URL host allow-listed", "ok" if host_of(url) in hosts else "fail", f"{len(hosts)} host(s) on the list"))
        for k in ("APP_USER", "APP_PASSWORD"):
            rows.append((k, "ok" if env.get(k) else "fail", "set" if env.get(k) else "missing"))
        for k in ("APP_LOGIN_USER_SELECTOR", "APP_LOGIN_PASSWORD_SELECTOR", "APP_LOGIN_SUBMIT_SELECTOR"):
            rows.append((k, "ok" if env.get(k) else "warn", "set" if env.get(k) else "empty — the observer guesses common login fields"))
        if not a.no_network and host_of(url) in hosts:
            try:
                ctx = ssl.create_default_context()
                if env.get("APP_IGNORE_HTTPS_ERRORS", "true").lower() == "true":
                    ctx.check_hostname, ctx.verify_mode = False, ssl.CERT_NONE
                with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "qa-test-case"}),
                                            timeout=15, context=ctx) as r:
                    rows.append(("APP_URL reachable", "ok", f"HTTP {r.status}"))
            except Exception as e:
                code = getattr(e, "code", None)
                rows.append(("APP_URL reachable", "ok" if code and code < 500 else "fail",
                             f"HTTP {code}" if code else e.__class__.__name__))
        node = shutil.which("node")
        rows.append(("Node.js (for /srs:explore)", "ok" if node else "fail", "found" if node else "install Node 18+"))
        nm = ROOT / "tools" / "observe" / "node_modules" / "playwright"
        rows.append(("tools/observe installed", "ok" if nm.exists() else "fail",
                     "yes" if nm.exists() else "cd tools/observe && npm ci && npx playwright install chromium"))

    width = max(len(r[0]) for r in rows)
    mark = {"ok": "OK  ", "warn": "WARN", "fail": "FAIL"}
    print(f"{'Check'.ljust(width)}  Result  Detail")
    for c, s, d in rows:
        print(f"{c.ljust(width)}  {mark[s]}    {d}")
    failed = [r for r in rows if r[1] == "fail"]
    mode = "SRS + URL" if url else "SRS only"
    print(f"\n{'NOT READY' if failed else 'READY'} — mode {mode}" + (f" ({len(failed)} failing)" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
