"""Build assets/cv.pdf from _cv/cv.html with headless Microsoft Edge (or Chrome).

The publication and presentation lists are filled in from _data/publications.yml
(the same file the Publications tab uses), so a new paper only has to be added there.

Usage:  python _cv/build.py [output.pdf]
"""
import html
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_cv" / "cv.html"
DATA = ROOT / "_data" / "publications.yml"
OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "assets" / "cv.pdf"

CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]

# category in publications.yml -> CV section label
SECTIONS = [
    ("PUBLICATIONS", ("journal", "preprint")),
    ("PRESENTATIONS", ("conference",)),
]


def find_browser():
    for c in CANDIDATES:
        if os.path.exists(c):
            return c
    for name in ("msedge", "google-chrome", "chromium", "chrome"):
        p = shutil.which(name)
        if p:
            return p
    sys.exit("No Edge/Chrome found to print the PDF.")


def short_name(full):
    """'Minseok Moon' -> 'M. Moon'."""
    parts = full.split()
    return " ".join([p[0] + "." for p in parts[:-1]] + [parts[-1]])


def render_item(pub):
    equal = set(pub.get("equal") or [])
    names = []
    for i, author in enumerate(pub["authors"]):
        name = html.escape(short_name(author))
        if i == pub.get("me"):
            name = f'<span class="me">{name}</span>'
        if i in equal:
            name += "*"
        names.append(name)
    title = html.escape(pub["title"])
    if pub.get("event"):  # talk or poster: full event name, place, dates, type
        where = ", ".join(html.escape(str(pub[k])) for k in ("location", "dates") if pub.get(k))
        kind = f' ({html.escape(pub["type"])})' if pub.get("type") else ""
        return f'    <li>{", ".join(names)}, &ldquo;{title},&rdquo; <i>{html.escape(pub["event"])}</i>, {where}{kind}.</li>'
    venue = html.escape(pub["venue"])
    return f'    <li>{", ".join(names)}, &ldquo;{title},&rdquo; <i>{venue}</i>.</li>'


def render_sections(pubs):
    pubs = sorted(pubs, key=lambda p: str(p.get("date", "")), reverse=True)
    out = []
    for label, cats in SECTIONS:
        items = [p for p in pubs if p.get("category") in cats]
        if not items:
            continue
        out.append(f'  <div class="section"><div class="label">{label}</div><div class="rule"></div></div>\n')
        out.append('  <ul class="pub">')
        out.extend(render_item(p) for p in items)
        out.append("  </ul>")
        if any(p.get("equal") for p in items):
            out.append('  <div class="note">* Equal contribution</div>')
        out.append('\n  <div class="section-gap"></div>\n')
    return "\n".join(out)


def keep_sections_whole(page):
    """Wrap each section (label + its entries) in a block that is never split across
    pages: a section that does not fit moves to the next page as a whole."""
    marker = '<div class="section">'
    head, *parts = page.split(marker)
    if not parts:
        return page
    last = parts[-1]
    end = last.rindex("</div>\n</body>")  # closing tag of .page
    parts[-1], tail = last[:end], last[end:]
    blocks = "".join(f'<div class="block">{marker}{p}</div>\n' for p in parts)
    return head + blocks + tail


def main():
    pubs = yaml.safe_load(DATA.read_text(encoding="utf-8")) or []
    page = SRC.read_text(encoding="utf-8").replace("<!-- @publications -->", render_sections(pubs))
    page = keep_sections_whole(page)

    # Print from a temporary copy next to the source so relative paths keep working.
    with tempfile.NamedTemporaryFile("w", suffix=".html", dir=SRC.parent, delete=False, encoding="utf-8") as f:
        f.write(page)
        tmp = Path(f.name)
    try:
        subprocess.run([
            find_browser(), "--headless", "--disable-gpu", "--no-pdf-header-footer",
            f"--print-to-pdf={OUT}", tmp.as_uri(),
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        tmp.unlink()
    print("wrote", OUT)


if __name__ == "__main__":
    main()
