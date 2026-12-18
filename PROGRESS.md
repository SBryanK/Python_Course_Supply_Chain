# Progress

Where each part of the course stands, and where its materials are. Update the status column when something changes.

Status: `built` = made and checked, `released` = pushed to her GitHub repository, `taught` = class done, `dropped` = not used.

**Course ended Fri 18 Dec 2026.** Restructured the same day: Week 1 Python basics (S1, S2, taught), Week 2 SQL (S3, S4), Week 3 NumPy and pandas (S5, S6). The last class covers the first part of S3, then S5; the rest is self-study. No final project.

## Course-wide

| Part | Status | Materials |
|---|---|---|
| Data | built | `data/online_retail_ii_lesson.csv`, `data/online_retail_ii_lesson.db` (SQLite, `orders` 4,894 + `order_lines` 105,335, from `tools/1_data/build_sqlite.py`), `data/data_description.pdf`, `data/EXPLORATION.md` |
| Course home | built, released | `course_home/`: outline, course home, setup guide, glossary, intro_sql, sql_playground, intro_powerbi (`build_course_docs.py`; guide sources in `tools/4_handouts_and_docs/guides/`). Project guides and the presentation template are no longer released |
| Supply chain formulas | built, in her repo folder (not pushed yet) | `course_home/supply_chain_formulas.pdf` (2 pages) from `tools/4_handouts_and_docs/final/supply_chain_formulas.md`. Safety stock, reorder point, EOQ and more, worked on product 22423; the code block was run and its numbers checked |
| Top 10 SQL deck | built, in her repo folder (not pushed yet) | `sessions/s03_sql_basics/deck.pdf` (15 slides, reference deck, every output run on the `.db`) from `tools/3_slides/s03_sql_deck.py`. `check_decks.py` flags only the missing "Now in VS Code" slide, which does not apply |
| Course report | released (pushed 18 Dec); local only here (.gitignore, public repo) | `course_home/course_report.pdf` (2 pages) from `tools/4_handouts_and_docs/final/course_report.md` |
| Certificate | released (pushed 18 Dec); local only here (.gitignore, public repo) | `course_home/certificate.pdf` from `tools/4_handouts_and_docs/final/certificate.html` |
| Laptop setup | done | `course_home/setup_guide.pdf`: GitHub account, GitHub Desktop, Python 3.12, VS Code with the Python and Jupyter extensions, libraries |

## Sessions

S1 and S2 folders in `sessions/` have `student.ipynb`, `deck.pptx`, `deck.pdf`, `handout.pdf` and `recall.pdf`. S3 to S6 have `student.ipynb` and `handout.pdf` only (no slides; handout sources in `tools/4_handouts_and_docs/final/handout_s0N.md`). In her repository each notebook is renamed, for example `s3_sql_basics.ipynb`. Teacher card for the last class: `teacher_only/sessions/s05_numpy_pandas_basics/teacher_card.md`.

| # | Session | Date | Folder (build key) | Status | Week folder in her repo |
|---|---|---|---|---|---|
| 1 | Variables, Data Types, Lists, Dicts and If-Else | Mon 23 Nov | `sessions/s01_variables_lists_if_else/` (s01) | taught | week_1_python_basics |
| 2 | Loops and Functions | Thu 26 Nov | `sessions/s02_loops_and_functions/` (s02) | taught | week_1_python_basics |
| 3 | SQL Basics | Fri 18 Dec, first part; rest self-study | `sessions/s03_sql_basics/` (s03_sql) | released | week_2_sql |
| 4 | SQL Groups and Joins | self-study | `sessions/s04_sql_groups_joins/` (s04_sql) | released | week_2_sql |
| 5 | NumPy and pandas Basics | Fri 18 Dec | `sessions/s05_numpy_pandas_basics/` (s05_final) | released | week_3_numpy_and_pandas |
| 6 | Cleaning, ABC Analysis and Charts | self-study | `sessions/s06_cleaning_abc_charts/` (s06_pandas) | released | week_3_numpy_and_pandas |
| - | Old S3 cleaning/ABC, old S4 merge/charts/SQL/plan | - | `sessions/s03_cleaning_groupby_abc/`, `sessions/s04_merge_charts_sql_project_plan/` | dropped (content moved into S6) | removed from her repo 18 Dec |
| - | Project work, Final presentation | - | `sessions/s05_project_work_charts_github/`, `sessions/s06_final_presentation/` | dropped (no final project) | never released |

## GitHub delivery (learner repo)

She gets everything through a private repository, https://github.com/SBryanK/python-for-supply-chain, with GitHub Desktop, and runs the notebooks in VS Code on her laptop. There is no Google Drive and no Colab. The repo is a separate folder, `~/Documents/GitHub/python-for-supply-chain`, with its own history. `python tools/5_learner_repo/assemble_repo.py --week N` rebuilds it with weeks 1 to N; it copies only learner files and stops if a teacher, raw or Markdown file slips in. Release one week at a time: run it with the next N, commit, push. She clicks Fetch origin, then Pull origin.

Current state (18 Dec): all three weeks pushed as commit 09014e4 (Week 2 SQL, Week 3 NumPy and pandas, course home, report, certificate, the `.db` file, Session 2 deck with the new "Next" slide). The old `week_2_pandas_and_charts/`, the project guides, `michel.py` and the `.code-workspace` file were removed. Her own edits to the S1 and S2 notebooks were kept. `assemble_repo.py` releases from the `RELEASE` table.

**Warning:** `assemble_repo.py` deletes everything in the learner repo except `.git`, so it erases her edited notebooks and her own files. Since she started editing (24 Nov), do not run it on the real folder. Run it with `--out` to a scratch folder, `diff -rq` against the learner repo, and copy only the new week folder in. Then `git add` that folder only, commit and push.

## Where else to look

- `PLAN.md`: the build spec for every session. The section "Changes of 21 Nov 2026" at the top overrides the text below it.
- `tools/README.md`: the build scripts, one folder per part.
- `teacher_only/` (local, not in git): solutions, teacher cards, exit tickets, answer key, teaching tracker, next steps.

## Checks last run (18 Dec 2026, restructure)

- `build.py`: s03_sql 36 cells, s04_sql 31, s05_final 40, s06_pandas 46, all ok (no unintended errors, all expected numbers present, style clean). All four solutions also run with 0 errors in her repo layout (`../../data/`, `../../work/`).
- Every SQL error message shown in the notebooks and handouts was checked against real sqlite3, pandas and NumPy output.
- Report (2 pages), handouts S3 to S6 (1 page each), outline (2 pages), guides (1 page each) and certificate (1 page) rendered and looked at. All 15 report links and sqlbolt.com / sql-practice.com return HTTP 200 (18 Dec).
- A text search of every document in her repo finds no stale references (project, presentation, old week folders, solutions).

## Checks run 21 Nov 2026

- Notebooks 10/10 pass `build.py` and 20/20 (student and solution) pass `test_env.py`. The 10 solutions also run clean inside the learner-repo layout with the relative paths `../../data/` and `../../work/`.
- Decks 11/11 pass `check_decks.py` with 0 audit warnings. Handouts are 1 or 2 pages. `ruff` is clean over `tools/`.
- Student notebooks and handouts carry no expected answers; the solutions, the answer key and the teacher cards do.
- `fact_check.py` ended with `155/155 checks passed, 0 failed` on 18 Nov. It needs `data/work/` rebuilt from `data/raw/` (`convert_sheets.py`) to run again.

## Open (owner's call or action)

- Both GitHub repos are PUBLIC (checked 18 Dec). Her certificate and report, with her name, are now public in `SBryanK/python-for-supply-chain`. Make the repo private if that is not wanted.
- The build repo on GitHub is public and holds answer numbers (`PLAN.md`, `data/EXPLORATION.md`). Make it private or move the numbers into `teacher_only/`.
- The 18 Dec changes in this build repo are not committed yet.
- `README.md` (owner-maintained) still describes the old plan and says the CSV "will be committed when Phase 2 builds it".
- Nothing has been run in VS Code on her Windows laptop yet. Do a test run in the first session: kernel choice, relative paths, `py -m pip install`.
- A 60-minute slot (20:00 to 21:00 WIB) is shorter than the 75 minutes the sessions were planned for. Decide what to cut, using the cut order in `PLAN.md` section 13.
- Log S1 and S2 in `teacher_only/TEACHING_TRACKER.md`.
- `ruff check tools/` reports 195 findings under the current global ruff config, all in files not touched on 18 Dec (decks, docs builders). The 18 Dec files are clean.
