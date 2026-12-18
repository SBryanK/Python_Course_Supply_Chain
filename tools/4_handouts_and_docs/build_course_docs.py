"""Build course_outline.docx/.pdf, course_home.docx, ANSWER_KEY.md, teacher_guide.md, data/README.md.

Run:  python tools/4_handouts_and_docs/build_course_docs.py
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from build_materials import FONT, para, heading, table, run_font, set_cell_borders  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from content_a import ALL_A  # noqa: E402
from mdpdf import md_to_pdf  # noqa: E402

sys.path.insert(0, str(ROOT / "tools" / "5_learner_repo"))
from assemble_repo import RELEASE  # noqa: E402
from content_b import ALL_B  # noqa: E402

import exercises  # noqa: E402
ALL = exercises.apply(ALL_A + ALL_B)
CITE = ("Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. "
        "https://doi.org/10.24432/C5CG6D. Licence: CC BY 4.0.")


def new_doc(margin=2.0):
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21.0), Cm(29.7)
    s.left_margin = s.right_margin = Cm(margin)
    s.top_margin = s.bottom_margin = Cm(1.8)
    doc.styles["Normal"].font.name = FONT
    doc.styles["Normal"].font.size = Pt(10)
    return doc


def to_pdf(doc, out_docx, out_pdf=None):
    doc.save(out_docx)
    if out_pdf:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, str(out_docx)],
                           check=True, capture_output=True, env={"PATH": "/opt/homebrew/bin:/usr/bin:/bin", "HOME": tmp})
            shutil.copy(Path(tmp) / (Path(out_docx).stem + ".pdf"), out_pdf)


# One row per lesson: number, date, title, topics, question, extra lines
LESSONS = [
    ("1", "23 November 2026 (class)", "Variables, Data Types, Lists, Dicts and If-Else",
     ["print, variables, numbers, text, rounding and f-strings", "Reading an error message from the last line",
      "Lists, counting from 0, and len, sum, min, max", "Dictionaries (a product card), comparisons and if / elif / else"],
     "What is one order line worth, and which order lines are big?",
     ["Prepare: set up your laptop with the setup guide (GitHub account, GitHub Desktop, Python, VS Code)."]),
    ("2", "26 November 2026 (class)", "Loops and Functions",
     ["for loops", "Functions and return", "Looping over real order lines", "Reading a traceback from the bottom"],
     "Can one rule label every order line?", []),
    ("3", "18 December 2026 (class, first part)", "SQL Basics",
     ["A database with two tables: orders and order_lines", "SELECT, FROM, LIMIT, COUNT and a new column with AS",
      "WHERE, text in quotes, LIKE for cancelled orders, ORDER BY", "SUM, AVG, MIN, MAX and COUNT(DISTINCT)"],
     "What is in our order system, and which order lines are the biggest?",
     ["Finish the rest at home."]),
    ("4", "Self-study", "SQL Groups and Joins",
     ["GROUP BY: one row per country or product", "HAVING: filter the groups", "JOIN: link order_lines to orders",
      "Revenue by country and by month"],
     "Which countries and months bring the most revenue?", []),
    ("5", "18 December 2026 (class)", "NumPy and pandas Basics",
     ["NumPy arrays: one calculation on many numbers", "Masks and np.where instead of a loop",
      "pandas: load the CSV, head, shape, info, filter and new columns", "groupby, and comparing a pandas answer with SQL"],
     "Can we do the whole column at once?", []),
    ("6", "Self-study", "Cleaning, ABC Analysis and Charts",
     ["The cleaning log and saving sales_clean.csv", "groupby, running total and ABC analysis",
      "merge, and checking row counts before and after", "Bar and line charts with a title that says the finding"],
     "Which products bring most of the money, and how do we show it?", []),
]
WEEK_OF = {"1": "1", "2": "1", "3": "2", "4": "2", "5": "3", "6": "3"}
TIME_LINE = "20:00 to 21:00 WIB (21:00 to 22:00 SGT)"
READING = [
    "Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. Licence: CC BY 4.0.",
    "Python 3.12, VS Code and GitHub Desktop, the free tools we use (see setup_guide in course_home).",
    "sqlbolt.com and sql-practice.com, free SQL practice (Week 2).",
    "Handouts and glossary in your course folder (course_home and each session folder).",
    "course_report in course_home: what to learn next, with free courses.",
]
GUIDES = ["setup_guide", "glossary", "intro_sql", "sql_playground", "intro_powerbi"]


def _cell_lines(cell, lines, size=9):
    """Fill one table cell with several paragraphs. A line is (text, bold, bullet)."""
    first = True
    for text, bold, bullet in lines:
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.line_spacing = 1.0
        if bullet:
            p.paragraph_format.left_indent = Cm(0.45)
            p.paragraph_format.first_line_indent = Cm(-0.35)
            text = "\u2022  " + text
        run_font(p.add_run(text), size, bold=bold)


def _schedule_table(doc):
    widths = [2.0, 3.8, 11.2]
    t = doc.add_table(rows=1 + len(LESSONS), cols=3)
    t.autofit = False
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    t._tbl.tblPr.append(layout)
    for j, w in enumerate(widths):
        t.columns[j].width = Cm(w)
    for j, head in enumerate(["Lesson/ Week", "Date", "Session"]):
        c = t.cell(0, j)
        c.width = Cm(widths[j])
        set_cell_borders(c)
        _cell_lines(c, [(head, True, False)])
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    for i, (no, date, title, topics, question, extra) in enumerate(LESSONS, 1):
        cells = [t.cell(i, j) for j in range(3)]
        for j, c in enumerate(cells):
            c.width = Cm(widths[j])
            set_cell_borders(c)
        _cell_lines(cells[0], [(f"{no} / W{WEEK_OF[no]}", False, False)])
        cells[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        _cell_lines(cells[1], [(date, False, False)] + ([(TIME_LINE, False, False)] if "class" in date else []))
        body = [(title, True, False)] + [(x, False, True) for x in topics] + [("Question: " + question, False, False)]
        body += [(x, False, False) for x in extra]
        _cell_lines(cells[2], body)
        # keep one lesson on one page
        trPr = t.rows[i]._tr.get_or_add_trPr()
        cant = OxmlElement("w:cantSplit")
        trPr.append(cant)
    return t


def _heading(doc, text):
    heading(doc, text)
    doc.paragraphs[-1].paragraph_format.keep_with_next = True


def outline():
    doc = new_doc()
    para(doc, "Course Outline", size=16, bold=True, after=6).alignment = WD_ALIGN_PARAGRAPH.CENTER
    head = [("Course Title", "Python for Supply Chain"),
            ("Class Date", "From 23/11/2026 To 18/12/2026"),
            ("Class Time", "20:00 to 21:00 WIB (21:00 to 22:00 SGT)"),
            ("Mode", "Online, one to one, 3 weeks, 6 session notebooks (3 in class, 3 self-study), VS Code on your laptop"),
            ("Level", "Beginner. No coding experience needed.")]
    for k, v in head:
        p = para(doc, after=1)
        run_font(p.add_run(k), 10, bold=True)
        run_font(p.add_run("\t: " + v), 10)
        p.paragraph_format.tab_stops.add_tab_stop(Cm(3.2))
    _heading(doc, "Overview")
    para(doc, "Excel is great, until a file is too big, the steps repeat every week, or you need to show exactly what you did. "
              "Python helps with all three. This course gives you just enough Python to be useful in supply chain work.",
         size=10, after=4)
    para(doc, "You start from zero and work with real sales data from a UK online gift shop. Week 1 is Python basics. "
              "Week 2 is SQL: you ask a database questions. Week 3 is NumPy and pandas: you clean the data, find which "
              "products matter and show it in clear charts. Each session has one business question, and you type the code yourself.",
         size=10, after=4)
    _heading(doc, "Course Objectives")
    for i, o in enumerate(["Read and fix common Python and SQL errors.",
                           "Ask a database questions with SELECT, WHERE, GROUP BY and JOIN.",
                           "Calculate on a whole column at once with NumPy and pandas.",
                           "Load, check and clean a real CSV file, and sort products with ABC analysis.",
                           "Make clear charts with a title that says the finding."], 1):
        p = para(doc, f"{i}. {o}", size=10, after=1)
        p.paragraph_format.left_indent = Cm(0.8)
    _heading(doc, "Assessment")
    para(doc, "This course is not graded and has no final project. Each notebook has exercises with the expected answer, "
              "so you can check your own work. A certificate of completion is in course_home.", size=10, after=4)
    _heading(doc, "Schedule and Outline")
    _schedule_table(doc)
    _heading(doc, "General Guide & Reading")
    for i, r in enumerate(READING, 1):
        p = para(doc, f"{i}. {r}", size=9.5, after=2)
        p.paragraph_format.left_indent = Cm(0.8)
        p.paragraph_format.first_line_indent = Cm(-0.5)
    para(doc, "How to use the course:", size=9.5, bold=True, before=3, after=1)
    for line in ["Course home: one page with the schedule and where your files are. Open it first.",
                 "Everything is in your GitHub repository. To get the newest files, open GitHub Desktop and click Fetch origin, then Pull origin.",
                 "Open each notebook in VS Code and run the cells from the top, in order. The files you make are saved in the work folder.",
                 "Stuck? Read the last line of the error first, then compare with the handout and the expected answer."]:
        p = para(doc, "\u2022  " + line, size=9.5, after=1)
        p.paragraph_format.left_indent = Cm(0.8)
        p.paragraph_format.first_line_indent = Cm(-0.4)
    _heading(doc, "Academic Honesty")
    para(doc, "Your work must show your own understanding. Credit every source, and credit the dataset in every project you share.", size=9.5, after=3)
    para(doc, "If you copy a line of code from a book or a website, say where it came from. Be clear about which work is yours.", size=9.5)
    return doc


def course_home():
    doc = new_doc(1.8)
    para(doc, "Python for Supply Chain: course home", size=16, bold=True, after=2)
    para(doc, "Open this page first. Everything is in your GitHub repository python-for-supply-chain. Each week, open GitHub Desktop, click Fetch origin, then Pull origin.", size=10, after=4)
    heading(doc, "Schedule (20:00 to 21:00 WIB, 21:00 to 22:00 SGT)")
    rows = [["#", "Date", "Topic", "Folder"]]
    folders = {}
    for folder, (week, week_folder, notebook) in RELEASE.items():
        folders[folder[1:3].lstrip("0")] = f"{week_folder}/{folder}"
    for no, date, title, *_ in LESSONS:
        rows.append([no, date, title, folders[no]])
    table(doc, rows, [0.9, 3.6, 5.2, 7.3], size=9)
    heading(doc, "How to work through a notebook")
    para(doc, "Open the notebook from its week folder in VS Code and run the cells from the top, in order. Type the code yourself. "
              "Each exercise shows the expected answer, so you can check your work. The handout in the same folder is a one-page summary.", size=9.5)
    heading(doc, "What to do now")
    para(doc, "Finish Sessions 3 to 6 in order (Week 2, then Week 3). Then read course_report for the next steps and free courses. "
              "Then try supply_chain_formulas. Optional: intro_powerbi and sql_playground.", size=9.5)
    heading(doc, "Your own files")
    para(doc, "In Session 6 you save your clean table in the work folder of the repository: sales_clean.csv.", size=9.5)
    heading(doc, "Data credit")
    para(doc, CITE, size=9)
    return doc


def md_files():
    # Answer key
    L = ["# Answer key (teacher only)", "", "Every number comes from running the notebooks on `data/online_retail_ii_lesson.csv`. All money is in pounds.", "",
         "## Key numbers", "",
         "| What | Value |", "|---|---|",
         "| Raw rows / clean rows | 105,335 / 101,458 |",
         "| Cleaning log | 105,335 -> 104,360 -> 102,471 -> 102,257 -> 101,933 -> 101,459 -> 101,458 |",
         "| Clean shape | (101458, 10) |", "| Clean revenue | 1,876,534.04 |",
         "| Products / class A / B / C | 3,066 / 671 / 794 / 1,601 |",
         "| Class A in words | 21.9% of products bring 80.0% of revenue (79.98%) |",
         "| Top product | 22423 REGENCY CAKESTAND 3 TIER, 51,504.85 |",
         "| UK revenue by month (cold test) | Dec 705,166.72, Jan 468,651.61, Feb 417,876.17 |",
         "| Top 5 outside the UK | Netherlands 58,182.55, EIRE 43,426.19, Germany 37,365.63, France 32,392.39, Australia 24,678.48 |",
         "| Germany rows (clean) | (1514, 10) |", "| Merge check | 3,066 -> 3,107 -> 3,066 (41 extra rows, 40 codes with two names) |",
         "| Best day | 2010-12-07, 81,454.99 |", "| Trading days | 68 |", "", "## Exercises by session", "",
         "Read from the notebooks. For Predict and Fix it tasks, the answer is the output in `solution.ipynb`.", ""]
    for S in ALL:
        L.append(f"### Session {S['no']}: {S['title']}")
        for task, ans in S["exercises"]:
            L.append(f"- {task}: {ans}")
        L.append("")
    (ROOT / "teacher_only" / "ANSWER_KEY.md").write_text("\n".join(L))

    # Teacher guide
    G = """# Panduan guru (Bahasa Indonesia)

## Prinsip
- **Dia yang mengetik. Selalu.** Kamu tidak mengetik untuk dia.
- **Tunggu 10 detik** dalam diam sebelum memberi petunjuk. Diam itu bagian dari belajar.
- **Puji prosesnya, spesifik.** Contoh: "Kamu baca baris error terakhir dulu, bagus." Bukan "pintar".
- Mulai dari kehidupan sehari-hari, lalu Excel, lalu kode. Ucapkan batas setiap analogi.
- Slide maksimal 10 menit per sesi. Sisanya coding langsung di VS Code.

## Tangga petunjuk
1. "Apa yang kamu harapkan dari baris ini?"
2. Tunjuk barisnya tanpa bicara.
3. Beri petunjuk konsep ("Ingat cara filter di Excel?").
4. Tunjukkan polanya, bukan jawabannya.
5. Kerjakan bersama, lalu dia mengerjakan yang serupa sendiri.

## Alur satu sesi (75 menit)
Blok 1: recall 5, warm-up kertas 5, 3 sampai 4 siklus (konsep lalu latihan) 25. Istirahat 5 (kamera dan layar mati). Blok 2: worksheet 22 (dia yang jalan, kamu hanya petunjuk), exit ticket 8 (tanpa bantuan), penutup 5 (PR, rencana recall, "satu hal yang masih belum jelas"). Slot 90 menit, sisanya cadangan. S4 direncanakan 80 menit. Selalu berhenti di 90.

## Tanda kelebihan beban
Dua exit ticket berturut-turut di bawah 50%: pelankan dan buang bagian bonus.

## Urutan pemotongan (kalau dia tertinggal setelah S3)
1. Pengenalan SQL dan Power BI di S4 jadi halaman belajar mandiri.
2. Seaborn di S4 jadi PR, kurva 80% juga.

## Cold test (S3)
Dua puluh menit, catatan boleh, kamu diam. Pertanyaan: pendapatan per bulan untuk negara teratas. Nilai setelah kelas, 0 sampai 4: jalan, angka benar (selisih 0,01), nama jelas, satu kalimat arti. Jawaban ada di ANSWER_KEY.

## Kalau dia absen
Kirim notebook dan penjelasan solusi di hari yang sama. Recall dan warm-up sesi berikutnya (10 menit) jadi pengejaran. Kalau S3 terlewat, bangun tabel bersih bersama di layar.

## Sebelum S1
Cek 10 menit sebelum Sesi 1: akun GitHub, GitHub Desktop, Python 3.12, VS Code dengan ekstensi Python dan Jupyter sudah terpasang (lihat setup_guide). Dia clone repo, membuka notebook Sesi 1, memilih kernel, menjalankan `print("hello")`, dan tes share screen.
"""
    (ROOT / "teacher_only" / "teacher_guide.md").write_text(G)


    # Data README
    D = f"""# Lesson data

Two files hold the same raw rows. Neither is cleaned: cleaning is your work in Session 6.

- `online_retail_ii_lesson.csv`: one table, used with pandas in Week 3.
- `online_retail_ii_lesson.db`: a SQLite database, used with SQL in Week 2. It splits the rows into two tables: `orders` (4,894 rows: invoice, invoice_date, customer_id, country) and `order_lines` (105,335 rows: invoice, stock_code, description, quantity, price). For the 16 invoices with two timestamps, `orders` keeps the first one.

**Source.** {CITE} The file is an adaptation of the dataset and stays under CC BY 4.0.

**What it is.** Transactions from a UK online gift shop. Prices are in pounds.

**Slice rule.** Every row of the `Year 2010-2011` sheet with `InvoiceDate` from 2010-12-01 00:00 up to but not including 2011-03-01 00:00.

| Property | Value |
|---|---|
| Rows / columns | 105,335 / 8 |
| Dates | 2010-12-01 08:26 to 2011-02-28 17:04 |
| Size | about 9.3 MB |

| Column | Meaning |
|---|---|
| `Invoice` | Invoice number. Starts with C for a cancellation |
| `StockCode` | Product code |
| `Description` | Product name |
| `Quantity` | Units on the line. Negative for cancellations |
| `InvoiceDate` | Date and time |
| `Price` | Unit price in pounds |
| `Customer ID` | Customer number. Empty for many rows |
| `Country` | Country of the customer |
"""
    md_to_pdf(D, ROOT / "data" / "data_description.pdf")
    (ROOT / "data" / "README.md").unlink(missing_ok=True)


def guides():
    """The learner guides are written in Markdown (guides/*.md) and delivered as PDF in course_home/."""
    for name in GUIDES:
        md_to_pdf((HERE / "guides" / f"{name}.md").read_text(), ROOT / "course_home" / f"{name}.pdf")


if __name__ == "__main__":
    ch = ROOT / "course_home"
    to_pdf(outline(), ch / "course_outline.docx", ch / "course_outline.pdf")
    to_pdf(course_home(), ch / "course_home.docx")
    md_files()
    guides()
    print(subprocess.run(["pdfinfo", str(ch / "course_outline.pdf")], capture_output=True, text=True,
                         env={"PATH": "/opt/homebrew/bin:/usr/bin:/bin"}).stdout.split("Pages:")[1].split("\n")[0].strip(), "page(s) in outline")
