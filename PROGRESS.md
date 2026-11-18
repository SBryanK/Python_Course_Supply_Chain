# Progress

Where each part of the course stands, and where its materials are. Update the status column when something changes.

Status: `built` = made and checked, `uploaded` = in her Drive, `taught` = class done.

## Course-wide

| Part | Status | Materials | Upload by |
|---|---|---|---|
| Data | built | `data/online_retail_ii_lesson.csv`, `data/README.md`, `data/EXPLORATION.md` | 14 Nov |
| Course home | built | `course_home/` (outline, course home, glossary, guides, templates) | 14 Nov |
| Presentation template | built | `course_home/presentation_template.pptx` | 7 Dec |
| Tech check | to do | Colab link, `print("hello")`, Drive folder, screen share | 13 Nov |

## Sessions

Each folder in `sessions/` has `student.ipynb`, `deck.pptx`, `deck.pdf`, `handout.pdf` and `recall.md`.

| # | Session | Date | Folder | Status | Upload by | Drive folder |
|---|---|---|---|---|---|---|
| 1 | Hello, Python | Mon 16 Nov | `sessions/s01_hello_python/` | built | 15 Nov | week_1 |
| 2 | Shelves, cards and choices | Wed 18 Nov | `sessions/s02_shelves_cards_choices/` | built | 17 Nov | week_1 |
| 3 | Let the loop do the walking | Mon 23 Nov | `sessions/s03_let_loop_walk/` | built | 22 Nov | week_2 |
| 4 | Cleaning day | Thu 26 Nov | `sessions/s04_cleaning_day/` | built | 25 Nov | week_2 |
| 5 | Who are the star products? | Mon 30 Nov | `sessions/s05_star_products/` | built | 29 Nov | week_3 |
| 6 | Make the numbers talk | Thu 3 Dec | `sessions/s06_numbers_talk/` | built | 2 Dec | week_3 |
| 7 | New tools, your own question | Mon 7 Dec | `sessions/s07_new_tools/` | built | 6 Dec | week_4 |
| 8 | Detective work | Thu 10 Dec | `sessions/s08_detective_work/` | built | 9 Dec | week_4 |
| 9 | Polish and publish | Mon 14 Dec | `sessions/s09_polish_publish/` | built | 13 Dec | week_4 |
| 10 | Showtime | Thu 17 Dec | `sessions/s10_showtime/` | built | 16 Dec | week_4 |

## Drive upload

`python tools/5_drive/assemble_drive.py` makes `drive_package/Python for Supply Chain/` with only the learner files. Each notebook is renamed to the name on its slide, for example `s1_hello_python.ipynb`. Upload by the day before each session. Never upload `teacher_only/`, `tools/`, `data/raw/` or the `deck.pptx` files.

## Where else to look

- `PLAN.md`: the build spec for every session.
- `tools/README.md`: the build scripts, one folder per part.
- `teacher_only/` (local, not in git): solutions, teacher cards, exit tickets, answer key, teaching tracker, next steps.

## Checks last run (4 Nov 2026)

All 10 sessions are in the lecture style: decks with one visual anchor per slide, lean notebooks with an exercise ladder and Expected values. Handouts, answer key and teacher cards now read their exercise lists from the notebooks (`tools/4_handouts_and_docs/exercises.py`), so they always match. Notebooks 10/10 pass `build.py`, decks 11/11 pass `check_decks.py` with 0 audit warnings, handouts are 1 or 2 pages, the Drive package is refreshed.

## Audit 18 Nov 2026

Everything below was fixed the same day and re-checked:
- Notebooks 20/20 pass `test_env.py` (student and solution). `build.py` now gives fixed cell ids, so a rebuild is byte-identical, and a blank (`____`) counts as an exercise even if Colab strips the tags. S1 was rebuilt from source.
- Decks 11/11 pass `check_decks.py` with 0 warnings, and their content is unchanged after the lint clean-up.
- `fact_check.py` ends with `155/155 checks passed, 0 failed` (raw file sha256 matches; `data/work/` deleted again).
- Lint is clean (`ruff` E, F, W, B, UP, SIM over `tools/`, vendored `ppt_maker/` excluded). Dead helpers `bullets` and `text_h` removed from `deckkit.py`.
- `PLAN.md` now allows the copyright line (owner's name) in the deck footer and says `nbclient`, not `nbconvert`.
- The Drive package is rebuilt (55 files, no teacher files, identical to the notebooks in `sessions/`).

Still open (owner's call or action):
- Nothing is in Google Drive yet. Upload `drive_package/Python for Supply Chain/`, share it, and have her add a shortcut to My Drive (notebooks read `/content/drive/MyDrive/...`). Check that `work/` arrived.
- The GitHub repo is public and holds answer numbers (`PLAN.md`, `data/EXPLORATION.md`). Make it private or move the numbers into `teacher_only/`.
- `README.md` (owner-maintained) still says the CSV "will be committed when Phase 2 builds it".
- Log S1 and S2 in `teacher_only/TEACHING_TRACKER.md` and mark the tech check.
- Nothing has been opened in real Colab yet. Open S4 in Colab before Thu 26 Nov.
