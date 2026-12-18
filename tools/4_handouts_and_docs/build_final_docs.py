"""Build the end-of-course documents (18 Dec 2026).

  final/course_report.md   -> course_home/course_report.pdf   (through mdpdf: Word, then LibreOffice)
  final/handout_sNN.md     -> sessions/<folder>/handout.pdf for the new sessions 3 to 6 (see HANDOUTS)
  final/supply_chain_formulas.md -> course_home/supply_chain_formulas.pdf (through mdpdf)
  final/certificate.html   -> course_home/certificate.pdf     (headless Chrome, A4 landscape)

Run from the repo root:  python tools/4_handouts_and_docs/build_final_docs.py [--preview DIR]
--preview also writes a PNG of the certificate to DIR so you can look at it.
"""
import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FINAL = HERE / "final"
sys.path.insert(0, str(HERE))
from mdpdf import md_to_pdf

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BANNED = ["delve", "leverage", "seamless", "journey", "—"]
HANDOUTS = {"handout_s03.md": "s03_sql_basics", "handout_s04.md": "s04_sql_groups_joins",
            "handout_s05.md": "s05_numpy_pandas_basics", "handout_s06.md": "s06_cleaning_abc_charts"}


def check_style(path):
    text = path.read_text().lower()
    bad = [w for w in BANNED if w in text]
    if bad:
        raise SystemExit(f"{path.name}: remove {bad}")


def chrome(args):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", *args],
                   check=True, capture_output=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", help="folder for a PNG preview of the certificate")
    a = ap.parse_args()

    for name in ("course_report.md", "certificate.html", "supply_chain_formulas.md", *HANDOUTS):
        check_style(FINAL / name)

    report = ROOT / "course_home" / "course_report.pdf"
    md_to_pdf((FINAL / "course_report.md").read_text(), report)
    formulas = ROOT / "course_home" / "supply_chain_formulas.pdf"
    md_to_pdf((FINAL / "supply_chain_formulas.md").read_text(), formulas)
    handouts = []
    for name, folder in HANDOUTS.items():
        handout = ROOT / "sessions" / folder / "handout.pdf"
        handout.parent.mkdir(parents=True, exist_ok=True)
        md_to_pdf((FINAL / name).read_text(), handout)
        handouts.append(handout)

    cert_src = (FINAL / "certificate.html").as_uri()
    certificate = ROOT / "course_home" / "certificate.pdf"
    chrome(["--no-pdf-header-footer", f"--print-to-pdf={certificate}", cert_src])
    if a.preview:
        png = Path(a.preview).expanduser() / "certificate_preview.png"
        chrome(["--window-size=1123,794", f"--screenshot={png}", cert_src])
        print(f"Preview: {png}")
    for p in (report, formulas, *handouts, certificate):
        print(f"Wrote {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
