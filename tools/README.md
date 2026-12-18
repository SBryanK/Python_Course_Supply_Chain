# Tools

The scripts that build the course. Nothing here goes to Michella. One folder per part of the build, in the order you run them.

| Folder | What it builds | Main script |
|---|---|---|
| `1_data/` | The lesson CSV from the raw xlsx, a check of 155 numbers, and the SQLite file for Week 2 | `build_slice.py`, `fact_check.py`, `build_sqlite.py` |
| `2_notebooks/` | `student.ipynb` per session and `teacher_only/.../solution.ipynb` | `build.py` |
| `3_slides/` | `deck.pptx` and `deck.pdf` per session, and the presentation template | `s01_deck.py` ... `s10_deck.py`, `check_decks.py` |
| `4_handouts_and_docs/` | Handouts, recall, exit tickets, teacher cards, course outline, course home, answer key; end-of-course report, certificate and the S3 to S6 handouts (`final/`) | `build_materials.py`, `build_course_docs.py`, `build_final_docs.py` |
| `5_learner_repo/` | The learner-only GitHub repository folder, one week at a time | `assemble_repo.py` |

## Set up once

Keep the venv outside the repo so the folder stays clean:

```bash
uv venv ~/.venvs/python-course --python 3.12
uv pip install --python ~/.venvs/python-course -r tools/requirements.txt
source ~/.venvs/python-course/bin/activate
```

Run every script from the repo root, for example `python tools/2_notebooks/build.py s04`.

## Notes per part

- **1_data.** The raw file must be restored first (`data/raw/README.md`). Run `convert_sheets.py`, then `build_slice.py`, then `fact_check.py`. It must end with `155/155 checks passed, 0 failed`. The CSV conversions in `data/work/` are temporary and can be deleted after. `build_sqlite.py` turns the lesson CSV into `data/online_retail_ii_lesson.db` (tables `orders` and `order_lines`) and checks the row counts.
- **2_notebooks.** `sessions_sNN.py` holds the cells for one session (since 18 Dec the released ones are `s01`, `s02`, `s03_sql`, `s04_sql`, `s05_final`, `s06_pandas`). `build.py` writes the student and solution notebooks and runs both. `test_env.py` runs every saved notebook again in the current Python.
- **3_slides.** Read `RUNBOOK.txt` before you build or render. `deckkit.py` has the shared slide types, and `deck_data.json` has the real numbers for the charts. `ppt_maker/` is a patched copy of the ppt-maker skill. `s03_sql_deck.py` builds the Top 10 SQL reference deck into `sessions/s03_sql_basics/`.
- **4_handouts_and_docs.** The learner guides are Markdown in `guides/` and become PDFs in `course_home/` through `mdpdf.py` (also used for the recall sheets and the data description). The text lives in `content_a.py` (S1 to S5) and `content_b.py` (S6 to S10). The exercise tables in the handouts and `ANSWER_KEY.md` come from the notebooks through `exercises.py`.
- **4_handouts_and_docs/final.** `build_final_docs.py` turns `final/course_report.md` into `course_home/course_report.pdf`, `final/handout_s03.md` ... `handout_s06.md` into `sessions/<folder>/handout.pdf`, `final/supply_chain_formulas.md` into `course_home/supply_chain_formulas.pdf`, and `final/certificate.html` into `course_home/certificate.pdf` with headless Chrome. `--preview DIR` also saves a PNG of the certificate.
- **5_learner_repo.** `assemble_repo.py --week N` builds `~/Documents/GitHub/python-for-supply-chain` with weeks 1 to N: course home, data, `work/`, and one folder per session with the notebook (renamed to the name on its slide), deck PDF, handout and recall PDF. It stops if a teacher, raw or Markdown file slips in. Then commit and push from that folder.
