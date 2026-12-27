#!/usr/bin/env python3
"""Turn every requirement document into plain text an analyst can read and cite.

Usage:
  python scripts/extract_docs.py <file or folder> [...] --out <dir>

Per input file it writes <out>/<NN>_<name>.txt, saves embedded images to <out>/<NN>_media/,
and writes <out>/manifest.json (no document text in it). It prints the manifest.

What the text looks like — every line can be cited as `<file> §<where>`:
  .docx (and .doc/.rtf/.odt, converted first)  headings as '# 2.1 Title' (level kept), list items as '- ',
        tables as '[Table N]' + Markdown rows, images IN PLACE as '[image: image1.png]',
        text boxes / callouts drawn on a picture as '[callout: …]' (never glued into the paragraph),
        an image used again as '[image: image1.png — SAME picture as the one after "<line>"]'
  .pdf  '=== page N ===' before each page (pdfplumber or pypdf); images saved when pypdf can
  .xlsx '[Sheet!A3] value | [Sheet!B3] value' per non-empty row (openpyxl)
  .csv  'row N:' per row   ·   .md .txt  raw   ·   .png .jpg … listed under images
Old .doc, .rtf, .odt are converted to .docx first with Microsoft Word (Windows) or LibreOffice;
if neither exists the file is reported 'unreadable — save it as .docx'.
Token and password values are masked. Never writes next to the inputs. Standard library, plus
openpyxl / pdfplumber / pypdf when installed.
"""
import argparse
import csv
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
from qa_common import mask  # noqa: E402

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
V = "{urn:schemas-microsoft-com:vml}"
REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".emf", ".wmf"}
TEXT_EXT = {".md", ".txt", ".json", ".xml", ".yaml", ".yml"}
CONVERT_EXT = {".doc", ".rtf", ".odt", ".docm", ".dot", ".dotx"}


# ---------- conversion of old formats ----------
def convert_to_docx(src, workdir):
    """Return a .docx path converted from src, or (None, reason)."""
    workdir.mkdir(parents=True, exist_ok=True)
    dst = workdir / (src.stem + ".docx")
    if sys.platform == "win32":
        ps = (
            "$ErrorActionPreference='Stop';"
            "$w=New-Object -ComObject Word.Application;$w.Visible=$false;$w.DisplayAlerts=0;"
            f"$d=$w.Documents.Open('{src.resolve()}',$false,$true);"  # read-only
            f"$d.SaveAs2('{dst.resolve()}',16);$d.Close($false);$w.Quit()"
        )
        try:
            subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                           capture_output=True, timeout=180, check=True)
            if dst.exists():
                return dst, "converted with Microsoft Word"
        except Exception:
            pass
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    for c in (r"C:\Program Files\LibreOffice\program\soffice.exe",
              r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"):
        if not soffice and Path(c).exists():
            soffice = c
    if soffice:
        try:
            subprocess.run([soffice, "--headless", "--convert-to", "docx", "--outdir", str(workdir), str(src)],
                           capture_output=True, timeout=180, check=True)
            if dst.exists():
                return dst, "converted with LibreOffice"
        except Exception:
            pass
    return None, "unreadable — no Word or LibreOffice found; open it in Word and save it as .docx"


# ---------- DOCX ----------
def heading_level(p, styles):
    ppr = p.find(W + "pPr")
    if ppr is None:
        return 0
    ol = ppr.find(W + "outlineLvl")
    if ol is not None and ol.get(W + "val", "").isdigit():
        return int(ol.get(W + "val")) + 1
    ps = ppr.find(W + "pStyle")
    if ps is None:
        return 0
    name = styles.get(ps.get(W + "val", ""), ps.get(W + "val", "")).lower()
    m = re.match(r"heading\s*(\d)", name) or re.match(r"(?:title)$", name)
    if m:
        return int(m.group(1)) if m.groups() and m.group(1) else 1
    return 0


def is_list_item(p, list_styles):
    """A bullet/numbered item: numbering on the paragraph, or inherited from its style (e.g. 'List Bullet')."""
    ppr = p.find(W + "pPr")
    if ppr is None:
        return False
    if ppr.find(W + "numPr") is not None:
        return True
    ps = ppr.find(W + "pStyle")
    return ps is not None and ps.get(W + "val", "") in list_styles


def walk_paragraph(p, rels, state):
    """Return (text, [image markers], [callouts]) for one paragraph, in document order.
    Skips mc:Fallback (a duplicate of mc:Choice) so callouts are not doubled."""
    parts, images, callouts = [], [], []

    def visit(el, in_textbox):
        tag = el.tag
        if tag == MC + "Fallback":
            return
        if tag in (W + "txbxContent", V + "textbox"):
            texts = []
            for t in el.iter(W + "t"):
                texts.append(t.text or "")
            txt = " ".join("".join(texts).split())
            if txt:
                callouts.append(txt)
            return
        if tag == W + "t" and not in_textbox:
            parts.append(el.text or "")
        elif tag == W + "tab" and not in_textbox:
            parts.append(" ")
        elif tag in (A + "blip",):
            rid = el.get(R + "embed") or el.get(R + "link")
            target = rels.get(rid, rid or "?")
            name = Path(target).name
            if name in state["seen_images"]:
                images.append(f'[image: {name} — SAME picture as the one after "{state["seen_images"][name]}"]')
            else:
                state["seen_images"][name] = state["last_text"]
                images.append(f"[image: {name}]")
        elif tag == V + "imagedata":
            rid = el.get(R + "id")
            name = Path(rels.get(rid, rid or "?")).name
            images.append(f"[image: {name}]")
        for ch in list(el):
            visit(ch, in_textbox)

    visit(p, False)
    return "".join(parts).strip(), images, callouts


def from_docx(path, entry, media_dir):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        doc = ET.fromstring(z.read("word/document.xml"))
        styles, list_styles = {}, set()
        if "word/styles.xml" in names:
            for s in ET.fromstring(z.read("word/styles.xml")).iter(W + "style"):
                n = s.find(W + "name")
                if n is not None:
                    styles[s.get(W + "styleId", "")] = n.get(W + "val", "")
                ppr = s.find(W + "pPr")
                if ppr is not None and ppr.find(W + "numPr") is not None:
                    list_styles.add(s.get(W + "styleId", ""))
        rels = {}
        if "word/_rels/document.xml.rels" in names:
            for r in ET.fromstring(z.read("word/_rels/document.xml.rels")).iter(REL + "Relationship"):
                rels[r.get("Id")] = r.get("Target", "")
        saved = []
        if media_dir:
            for n in names:
                if n.startswith("word/media/"):
                    media_dir.mkdir(parents=True, exist_ok=True)
                    out = media_dir / Path(n).name
                    out.write_bytes(z.read(n))
                    saved.append(str(out))
    state = {"heading": "(start)", "last_text": "(start)", "seen_images": {}}
    lines, tables, headings, callout_count = [], 0, 0, 0
    body = doc.find(W + "body")
    for el in list(body) if body is not None else []:
        if el.tag == W + "p":
            text, imgs, calls = walk_paragraph(el, rels, state)
            if text:  # an image inside a captioned paragraph belongs to that caption
                for m in imgs:
                    if "SAME picture" not in m:
                        state["seen_images"][m[len("[image: "):-1]] = text
            lvl = heading_level(el, styles) if text else 0
            if lvl:
                headings += 1
                state["heading"] = text
                lines.append("#" * min(lvl, 6) + " " + text)
            elif text:
                lines.append(("- " if is_list_item(el, list_styles) else "") + text)
            if text:
                state["last_text"] = text
            lines.extend(imgs)
            for c in calls:
                callout_count += 1
                lines.append(f"[callout: {c}]")
        elif el.tag == W + "tbl":
            tables += 1
            lines.append(f"[Table {tables}]")
            for r_i, tr in enumerate(el.iter(W + "tr")):
                cells = []
                for tc in tr.findall(W + "tc"):
                    cell_parts = []
                    for p in tc.iter(W + "p"):
                        t, imgs, calls = walk_paragraph(p, rels, state)
                        cell_parts += [t] + imgs + [f"[callout: {c}]" for c in calls]
                    cells.append(" ".join(x for x in cell_parts if x).replace("|", "/"))
                lines.append("| " + " | ".join(cells) + " |")
                if r_i == 0:
                    lines.append("|" + "---|" * len(cells))
            lines.append("")
    entry.update(text="\n".join(lines), headings=headings, tables=tables, callouts=callout_count,
                 images=saved, image_uses=len(re.findall(r"\[image: ", "\n".join(lines))))


# ---------- PDF ----------
def from_pdf(path, entry, media_dir):
    pages = []
    try:
        import pdfplumber
        with pdfplumber.open(path) as pdf:
            pages = [(p.extract_text() or "") for p in pdf.pages]
    except ImportError:
        try:
            from pypdf import PdfReader
            pages = [(p.extract_text() or "") for p in PdfReader(str(path)).pages]
        except ImportError:
            entry["error"] = "unreadable — install pdfplumber or pypdf (pip install pdfplumber)"
            return
    saved = []
    if media_dir:
        try:
            from pypdf import PdfReader
            for i, page in enumerate(PdfReader(str(path)).pages, 1):
                for j, img in enumerate(getattr(page, "images", []), 1):
                    media_dir.mkdir(parents=True, exist_ok=True)
                    out = media_dir / f"page{i}_img{j}{Path(img.name).suffix or '.png'}"
                    out.write_bytes(img.data)
                    saved.append(str(out))
        except Exception:
            pass
    entry.update(text="\n".join(f"=== page {i} ===\n{t}" for i, t in enumerate(pages, 1)),
                 pages=len(pages), images=saved)
    if sum(len(t.strip()) for t in pages) < 20 * max(1, len(pages)):
        entry["warning"] = "almost no text — probably a scanned PDF; read the page images or ask for a text copy"


# ---------- XLSX / CSV / text ----------
def from_xlsx(path, entry, media_dir):
    try:
        import openpyxl
    except ImportError:
        entry["error"] = "unreadable — install openpyxl (pip install openpyxl)"
        return
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    lines = []
    for ws in wb.worksheets:
        lines.append(f"=== sheet {ws.title} ===")
        for row in ws.iter_rows():
            cells = [f"[{ws.title}!{c.coordinate}] {str(c.value).strip()}" for c in row
                     if c.value is not None and str(c.value).strip() and hasattr(c, "coordinate")]
            if cells:
                lines.append(" | ".join(cells))
    entry.update(text="\n".join(lines), sheets=len(wb.worksheets), images=[])


def from_csv(path, entry, media_dir):
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
        rows = [f"row {i}: " + " | ".join(r) for i, r in enumerate(csv.reader(f), 1) if any(r)]
    entry.update(text="\n".join(rows), images=[])


def from_text(path, entry, media_dir):
    entry.update(text=Path(path).read_text(encoding="utf-8", errors="replace"), images=[])


READERS = {".docx": from_docx, ".pdf": from_pdf, ".xlsx": from_xlsx, ".xlsm": from_xlsx, ".csv": from_csv}


def collect(inputs):
    files = []
    for i in inputs:
        p = Path(i)
        if p.is_dir():
            files += sorted(f for f in p.rglob("*") if f.is_file() and not f.name.startswith(("~$", ".")))
        elif p.is_file():
            files.append(p)
        else:
            print(f"not found: {i}", file=sys.stderr)
    return files


def extract_file(f, n, out):
    """Extract one file as DOC-<n> into out/. Returns its manifest entry."""
    f, out = Path(f), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    ext = f.suffix.lower()
    entry = {"n": n, "doc_id": f"DOC-{n:03d}", "file": f.name, "type": ext.lstrip("."), "error": None}
    media = out / f"{n:02d}_media"
    src = f
    if ext in CONVERT_EXT:
        conv, how = convert_to_docx(f, out / "_converted")
        entry["converted"] = how
        if conv is None:
            entry["error"] = how
        else:
            src, ext = conv, ".docx"
    try:
        if entry["error"]:
            pass
        elif ext in READERS:
            READERS[ext](src, entry, media)
        elif ext in TEXT_EXT:
            from_text(src, entry, media)
        elif ext in IMAGE_EXT:
            media.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, media / src.name)
            entry.update(text=f"[image: {src.name}] (a picture — open it to read it)", images=[str(media / src.name)])
        else:
            entry["error"] = f"unreadable type {ext} — save it as .docx or .pdf"
    except Exception as e:  # a broken file must not stop the others
        entry["error"] = f"could not read: {e.__class__.__name__}: {e}"
    if entry.get("text") is not None:
        txt = out / f"{n:02d}_{re.sub(r'[^A-Za-z0-9._-]+', '_', f.name)}.txt"
        txt.write_text(f"# {f.name}  ({entry['doc_id']})\n\n" + mask(entry.pop("text")), encoding="utf-8")
        entry["text_file"] = txt.name
        entry["chars"] = txt.stat().st_size
    entry["images"] = [Path(i).relative_to(out).as_posix() if Path(i).is_relative_to(out) else i
                       for i in entry.get("images", [])]
    return entry


def write_manifest(out, docs):
    manifest = {"files": len(docs), "unreadable": [d["file"] for d in docs if d["error"]], "documents": docs}
    (Path(out) / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    docs = [extract_file(f, n, a.out) for n, f in enumerate(collect(a.inputs), 1)]
    manifest = write_manifest(a.out, docs)
    print(json.dumps(manifest, indent=2))
    return 1 if manifest["unreadable"] else 0


if __name__ == "__main__":
    sys.exit(main())
