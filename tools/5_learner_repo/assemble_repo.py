"""Make the learner-only GitHub repository folder from the build repository.

The repository holds only what she studies from: course home, data, her work folder and one folder per
week. It is a separate folder with its own git history, never this build repository. Weeks appear as they
are released, so run it again with a higher --week before each week starts.

Run:  python tools/5_learner_repo/assemble_repo.py [--week 1] [--out ~/Documents/GitHub/python-for-supply-chain]
Then, inside the output folder, commit and push (see PROGRESS.md).
"""
import argparse
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Build folder in sessions/ -> (week number, week folder, notebook name as the slides say it).
# Restructured on 18 Dec 2026: Week 2 is SQL, Week 3 is NumPy and pandas, no project. The old pandas sessions
# (s03_cleaning_groupby_abc, s04_merge_charts_sql_project_plan) and the project sessions are never released.
RELEASE = {
    "s01_variables_lists_if_else": (1, "week_1_python_basics", "s1_variables_lists_if_else"),
    "s02_loops_and_functions": (1, "week_1_python_basics", "s2_loops_functions"),
    "s03_sql_basics": (2, "week_2_sql", "s3_sql_basics"),
    "s04_sql_groups_joins": (2, "week_2_sql", "s4_sql_groups_joins"),
    "s05_numpy_pandas_basics": (3, "week_3_numpy_and_pandas", "s5_numpy_pandas_basics"),
    "s06_cleaning_abc_charts": (3, "week_3_numpy_and_pandas", "s6_cleaning_abc_charts"),
}
COURSE_HOME = ["course_outline.pdf", "course_home.docx", "setup_guide.pdf", "glossary.pdf",
               "intro_sql.pdf", "sql_playground.pdf", "intro_powerbi.pdf", "supply_chain_formulas.pdf",
               "course_report.pdf", "certificate.pdf"]
FORBIDDEN = ("solution", "teacher", "answer", "exit_ticket", "deck.pptx", "fact_check", ".xlsx", ".zip", ".md")

README = """# Python for Supply Chain

Notebooks and handouts for the course. The course ended on 18 December 2026, and everything is here.

## Start here

- New laptop? Open `course_home/setup_guide.pdf` and set it up once. It takes about 30 minutes.
- What next? Open `course_home/course_report.pdf`: what we covered, a plan for the next 8 weeks, and free courses.
- Your certificate is `course_home/certificate.pdf`.

## What is in each folder

| Folder | What it holds |
|---|---|
| `course_home/` | Course outline, setup guide, glossary, SQL guides, supply chain formulas, course report and certificate |
| `data/` | The lesson data as a CSV file (pandas) and a SQLite database (SQL), and their description |
| `work/` | Your own files from Session 6. They stay on your laptop |
| `week_1_python_basics/` | Sessions 1 and 2: Python basics, loops and functions |
| `week_2_sql/` | Sessions 3 and 4: SQL basics, then groups and joins |
| `week_3_numpy_and_pandas/` | Sessions 5 and 6: NumPy and pandas, then cleaning, ABC analysis and charts |

Each session folder has the notebook and a one-page handout. Sessions 1 and 2 also have slides (`deck.pdf`) and recall questions.
Work through Sessions 3 to 6 in order: each exercise shows the expected answer, so you can check yourself.

## Get the newest files

1. Open GitHub Desktop and choose this repository.
2. Click **Fetch origin**. If the button then says **Pull origin**, click it.
3. The new files are now on your laptop. Open the folder in VS Code.

## Run a notebook

1. In VS Code, open the notebook in its session folder.
2. Click **Select Kernel** at the top right and choose Python 3.12.
3. Click a code cell and press **Shift + Enter**. Run the cells from the top, in order.

## Data credit

Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository.
https://doi.org/10.24432/C5CG6D. Licence CC BY 4.0.
"""

GITIGNORE = ".DS_Store\n.ipynb_checkpoints/\n__pycache__/\nwork/*\n!work/.gitkeep\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--week", type=int, default=3, help="include weeks 1 to N")
    ap.add_argument("--out", default="~/Documents/GitHub/python-for-supply-chain")
    a = ap.parse_args()
    out = Path(a.out).expanduser()

    out.mkdir(parents=True, exist_ok=True)
    for item in out.iterdir():          # keep .git, replace everything else
        if item.name != ".git":
            shutil.rmtree(item) if item.is_dir() else item.unlink()

    home = out / "course_home"
    home.mkdir()
    for name in COURSE_HOME:
        shutil.copy(ROOT / "course_home" / name, home)
    data = out / "data"
    data.mkdir()
    for name in ("online_retail_ii_lesson.csv", "online_retail_ii_lesson.db", "data_description.pdf"):
        shutil.copy(ROOT / "data" / name, data)
    (out / "work").mkdir()
    (out / "work" / ".gitkeep").touch()

    for folder, (week, week_folder, notebook) in RELEASE.items():
        if week > a.week:
            continue
        session = ROOT / "sessions" / folder
        dst = out / week_folder / folder
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copy(session / "student.ipynb", dst / f"{notebook}.ipynb")
        for name in ("deck.pdf", "handout.pdf", "recall.pdf"):
            if (session / name).exists():      # Sessions 3 to 6 have a handout only
                shutil.copy(session / name, dst)

    (out / "README.md").write_text(README)
    (out / ".gitignore").write_text(GITIGNORE)

    bad = [p for p in out.rglob("*") if ".git" not in p.parts and p.is_file() and p.name != "README.md"
           and any(word in p.name.lower() for word in FORBIDDEN)]
    if bad:
        raise SystemExit(f"Teacher, raw or Markdown files found, stopping: {bad}")
    if not (out / ".git").exists():
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=out, check=True)
    files = [p for p in out.rglob("*") if p.is_file() and ".git" not in p.parts]
    print(f"Ready: {out} ({len(files)} files, weeks 1 to {a.week})")


if __name__ == "__main__":
    main()
