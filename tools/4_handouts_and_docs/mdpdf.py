"""Turn a short Markdown text into a plain black-and-white PDF (through Word and LibreOffice).

Supports what the learner guides use: # and ## headings, paragraphs, numbered and bullet lists,
tables, fenced code blocks, and **bold**, *italic* and `code` inside a line.
"""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt

from build_materials import FONT, heading, para, run_font, table

INLINE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)")
NUMBERED = re.compile(r"^(\d+)\.\s+(.*)$")
SIZE = 10


def add_inline(p, text, size=SIZE):
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**"):
            run_font(p.add_run(part[2:-2]), size, bold=True)
        elif part.startswith("`"):
            run_font(p.add_run(part[1:-1]), size - 1, mono=True)
        elif part.startswith("*"):
            run_font(p.add_run(part[1:-1]), size, italic=True)
        else:
            run_font(p.add_run(part), size)


def _flush_table(doc, rows):
    if not rows:
        return
    cells = [[c.strip().replace("`", "") for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [r for r in cells if not all(set(c) <= set("-: ") for c in r)]   # drop the --- row
    width = 17.0 / len(cells[0])
    table(doc, cells, [width] * len(cells[0]), size=9)
    para(doc, "", size=4, after=2)


def md_to_pdf(text, out_pdf):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.0)
    sec.top_margin = sec.bottom_margin = Cm(1.8)
    doc.styles["Normal"].font.name = FONT
    doc.styles["Normal"].font.size = Pt(SIZE)

    in_code, rows = False, []
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            para(doc, line, size=9, mono=True, after=0)
            continue
        if line.startswith("|"):
            rows.append(line)
            continue
        _flush_table(doc, rows)
        rows = []
        if not line.strip() or line.strip() == "---":
            continue
        if line.startswith("# "):
            para(doc, line[2:], size=16, bold=True, after=4)
        elif line.startswith("## "):
            heading(doc, line[3:])
        elif line.startswith("### "):
            para(doc, line[4:], size=SIZE, bold=True, after=2, before=4)
        else:
            m = NUMBERED.match(line)
            if m or line.startswith("- "):
                label = f"{m.group(1)}." if m else "•"
                body = m.group(2) if m else line[2:]
                p = para(doc, after=2)
                p.paragraph_format.left_indent = Cm(0.8)
                p.paragraph_format.first_line_indent = Cm(-0.6)
                run_font(p.add_run(label + "  "), SIZE)
                add_inline(p, body)
            else:
                p = para(doc, after=4)
                add_inline(p, line)
    _flush_table(doc, rows)

    with tempfile.TemporaryDirectory() as tmp:
        docx = Path(tmp) / "doc.docx"
        doc.save(docx)
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, str(docx)],
                       check=True, capture_output=True, env={"PATH": "/opt/homebrew/bin:/usr/bin:/bin", "HOME": tmp})
        shutil.copy(Path(tmp) / "doc.pdf", out_pdf)
