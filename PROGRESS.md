# Progress

Where each part of the course stands, and where its materials are. Update the status column when something changes.

Status: `built` = made and checked, `released` = pushed to her GitHub repository, `taught` = class done.

## Course-wide

| Part | Status | Materials |
|---|---|---|
| Data | built | `data/online_retail_ii_lesson.csv`, `data/data_description.pdf`, `data/EXPLORATION.md` |
| Course home | built | `course_home/` (outline, course home, setup guide, glossary, guides, templates; PDF except `course_home.docx` and the template) |
| Presentation template | built | `course_home/presentation_template.pptx` |
| Laptop setup | to do | `course_home/setup_guide.pdf`: GitHub account, GitHub Desktop, Python 3.12, VS Code with the Python and Jupyter extensions, libraries |

## Sessions

Each folder in `sessions/` has `student.ipynb`, `deck.pptx`, `deck.pdf`, `handout.pdf` and `recall.pdf`. In her repository each notebook is renamed to the name on its slide, for example `s1_variables_data_types.ipynb`.

| # | Session | Date | Folder | Status | Week folder in her repo |
|---|---|---|---|---|---|
| 1 | Variables, Data Types, Lists, Dicts and If-Else | Mon 23 Nov | `sessions/s01_variables_lists_if_else/` | released | week_1_python_basics |
| 2 | Loops and Functions | Thu 26 Nov | `sessions/s02_loops_and_functions/` | released | week_1_python_basics |
| 3 | Cleaning Data, Groupby and ABC Analysis | Mon 30 Nov | `sessions/s03_cleaning_groupby_abc/` | released | week_2_pandas_and_charts |
| 4 | Merging Tables, Charts, SQL, Power BI and Project Plan | Thu 3 Dec | `sessions/s04_merge_charts_sql_project_plan/` | released | week_2_pandas_and_charts |
| 5 | Project Work, Checks, Final Charts, GitHub and Reflection | Mon 7 Dec | `sessions/s05_project_work_charts_github/` | built | week_3_project_and_presentation |
| 6 | Final Presentation | Thu 10 Dec | `sessions/s06_final_presentation/` | built | week_3_project_and_presentation |

## GitHub delivery (learner repo)

She gets everything through a private repository, https://github.com/SBryanK/python-for-supply-chain, with GitHub Desktop, and runs the notebooks in VS Code on her laptop. There is no Google Drive and no Colab. The repo is a separate folder, `~/Documents/GitHub/python-for-supply-chain`, with its own history. `python tools/5_learner_repo/assemble_repo.py --week N` rebuilds it with weeks 1 to N; it copies only learner files and stops if a teacher, raw or Markdown file slips in. Release one week at a time: run it with the next N, commit, push. She clicks Fetch origin, then Pull origin.

Current state: weeks 1 and 2 (S1 to S4) released; week 2 pushed 3 Dec as commit 40a5919. Next: release week 3 (S5, S6) before Mon 7 Dec.

**Warning:** `assemble_repo.py` deletes everything in the learner repo except `.git`, so it erases her edited notebooks and her own files. Since she started editing (24 Nov), do not run it on the real folder. Run it with `--out` to a scratch folder, `diff -rq` against the learner repo, and copy only the new week folder in. Then `git add` that folder only, commit and push.

## Where else to look

- `PLAN.md`: the build spec for every session. The section "Changes of 21 Nov 2026" at the top overrides the text below it.
- `tools/README.md`: the build scripts, one folder per part.
- `teacher_only/` (local, not in git): solutions, teacher cards, exit tickets, answer key, teaching tracker, next steps.

## Checks last run (21 Nov 2026)

- Notebooks 10/10 pass `build.py` and 20/20 (student and solution) pass `test_env.py`. The 10 solutions also run clean inside the learner-repo layout with the relative paths `../../data/` and `../../work/`.
- Decks 11/11 pass `check_decks.py` with 0 audit warnings. Handouts are 1 or 2 pages. `ruff` is clean over `tools/`.
- Student notebooks and handouts carry no expected answers; the solutions, the answer key and the teacher cards do.
- `fact_check.py` ended with `155/155 checks passed, 0 failed` on 18 Nov. It needs `data/work/` rebuilt from `data/raw/` (`convert_sheets.py`) to run again.

## Open (owner's call or action)

- The build repo on GitHub is public and holds answer numbers (`PLAN.md`, `data/EXPLORATION.md`). Make it private or move the numbers into `teacher_only/`.
- `README.md` (owner-maintained) still describes the old plan and says the CSV "will be committed when Phase 2 builds it".
- Nothing has been run in VS Code on her Windows laptop yet. Do a test run in the first session: kernel choice, relative paths, `py -m pip install`.
- A 60-minute slot (20:00 to 21:00 WIB) is shorter than the 75 minutes the sessions were planned for. Decide what to cut, using the cut order in `PLAN.md` section 13.
- Log S1 and S2 in `teacher_only/TEACHING_TRACKER.md`.
