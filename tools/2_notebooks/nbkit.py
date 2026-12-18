"""Notebook kit: build student.ipynb and solution.ipynb from one cell list.

A session file defines SESSION (dict) with:
  folder   session folder name under sessions/
  title    notebook title
  cells    list made with md(), code(), task(), blank()
  expect   strings that must appear in the executed solution output

Run:  python tools/2_notebooks/build.py [s01 s02 ...]
"""
import re

import nbformat as nbf

ROOT_MARK = "Python for Supply Chain"
# The notebooks sit in week_N/sNN_name/, two folders below the repository root.
DATA_FILE = "../../data/online_retail_ii_lesson.csv"
DB_FILE = "../../data/online_retail_ii_lesson.db"   # Week 2 (SQL), built by tools/1_data/build_sqlite.py
WORK_DIR = "../../work/"


def md(text):
    return {"kind": "md", "text": text.strip()}


def code(text, tag=None):
    """A cell that is the same for her and for the teacher."""
    return {"kind": "code", "student": text.strip(), "solution": text.strip(), "tag": tag}


LABELS = {"predict": "Predict", "fill": "Fill in", "fix": "Fix it", "write": "Write it", "case": "Case",
          "extra": "Extra"}


def task(kind, text, student, solution=None):
    """One rung of the exercise ladder: a labelled task, then its code cell.

    predict: the same code for both, she guesses first. fix: fails on purpose for her.
    fill, write, case, extra: her cell has blanks (____) and may fail until she fills them.
    """
    tag = {"predict": None, "fix": "error-on-purpose"}.get(kind, "exercise")
    sol = student if solution is None else solution
    full = md(f"**{LABELS[kind]}.** {text}")
    # She guesses first: her copy has no Expected line. The solution notebook and the answer key keep it.
    full["student_text"] = re.sub(r"\s*Expected:.*$", "", full["text"], flags=re.S).strip()
    return [full,
            {"kind": "code", "student": student.strip(), "solution": sol.strip(), "tag": tag}]


def flatten(cells):
    out = []
    for c in cells:
        if isinstance(c, list):
            out.extend(c)
        else:
            out.append(c)
    return out


def make(cells, which):
    nb = nbf.v4.new_notebook()
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    nb.metadata["language_info"] = {"name": "python"}
    out = []
    for i, c in enumerate(flatten(cells)):
        cell_id = f"{which[:3]}-{i:03d}"   # fixed ids, so a rebuild changes only what you changed
        if c["kind"] == "md":
            text = c.get("student_text", c["text"]) if which == "student" else c["text"]
            out.append(nbf.v4.new_markdown_cell(text, id=cell_id))
        else:
            cell = nbf.v4.new_code_cell(c[which], id=cell_id)
            if c.get("tag"):
                cell.metadata["tags"] = [c["tag"]]
            out.append(cell)
    nb.cells = out
    return nb


def blank(student, solution):
    """A code cell with no expected-answer text above it (used for the cold test)."""
    return {"kind": "code", "student": student.strip(), "solution": solution.strip(), "tag": None}
