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

WEEKS = {1: "week_1_python_basics", 2: "week_1_python_basics",
         3: "week_2_pandas_and_charts", 4: "week_2_pandas_and_charts",
         5: "week_3_project_and_presentation", 6: "week_3_project_and_presentation"}
# Notebook names exactly as the slides say them.
NOTEBOOKS = {1: "s1_variables_lists_if_else", 2: "s2_loops_functions", 3: "s3_cleaning_groupby_abc",
             4: "s4_merge_charts_sql_plan", 5: "s5_project_charts_github", 6: "s6_final_presentation"}
COURSE_HOME = ["course_outline.pdf", "course_home.docx", "setup_guide.pdf", "glossary.pdf", "case_hunt_template.pdf",
               "reflection_template.pdf", "project_plan.pdf", "presentation_guide.pdf", "presentation_scoring.pdf",
               "intro_sql.pdf", "sql_playground.pdf", "intro_powerbi.pdf", "github_guide.pdf",
               "presentation_template.pptx"]
FORBIDDEN = ("solution", "teacher", "answer", "exit_ticket", "deck.pptx", "fact_check", ".xlsx", ".zip", ".md")

README = """# Python for Supply Chain

Notebooks, slides and handouts for the course. A new week appears here before it starts.

## Start here

Open `course_home/setup_guide.pdf` and set up your laptop once. It takes about 30 minutes.

## What is in each folder

| Folder | What it holds |
|---|---|
| `course_home/` | Course outline, setup guide, glossary, templates and guides |
| `data/` | The lesson data file and its description |
| `work/` | Your own files from Session 3 on. They stay on your laptop |
| `week_1_...` to `week_3_...` | One folder per session: notebook, slides (PDF), handout, recall questions |

## Get the new files each week

1. Open GitHub Desktop and choose this repository.
2. Click **Fetch origin**. If the button then says **Pull origin**, click it.
3. The new week folder is now on your laptop. Open the folder in VS Code.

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
    for name in ("online_retail_ii_lesson.csv", "data_description.pdf"):
        shutil.copy(ROOT / "data" / name, data)
    (out / "work").mkdir()
    (out / "work" / ".gitkeep").touch()

    released = sorted(WEEKS[n] for n in WEEKS if int(WEEKS[n][5]) <= a.week)
    for session in sorted((ROOT / "sessions").iterdir()):
        n = int(session.name[1:3])
        if WEEKS[n] not in released:
            continue
        dst = out / WEEKS[n] / session.name
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copy(session / "student.ipynb", dst / f"{NOTEBOOKS[n]}.ipynb")
        for name in ("deck.pdf", "handout.pdf", "recall.pdf"):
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
