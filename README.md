# AAE 451 Lecture Notes

Lecture notes for AAE 451 Design, Build, Fly, Purdue University, built with
[Jupyter Book 2](https://jupyterbook.org) (MyST). One chapter per lecture, written for a
small electric uncrewed aircraft like the one the course request for proposal asks for. The
book carries no dates, no assignments and no design answers: a number on a page is a given
of the request for proposal, published data with its source, or an invented example value.

Status: Chapter 1, Introduction to aircraft design (three pages, eight figures, one quiz),
Chapter 2, Constraint analysis (three pages, ten figures, one quiz), Chapter 3, Weight
estimation (three pages, ten figures, one quiz), Chapter 4, Concept generation and
selection (four pages, 23 figures, one quiz), Chapter 5, Wing and tail design, stability
and control (five pages, 27 figures, one quiz), Chapter 6, Propulsion sizing (three pages,
22 figures, one quiz), Chapter 7, Avionics and electronics (three pages, 16 figures, one
quiz), Chapter 8, Structures (six pages, 34 figures, one quiz), Chapter 9, Aircraft
performance (five pages, 16 figures, one quiz), Chapter 10, Flight simulation (five pages,
13 figures, one quiz), and Chapter 11, Flight test data (four pages, 12 figures, one
quiz), are written and published.
Chapters follow the order of the
course, so Chapter 3 comes from Lecture 04 and Chapter 4 from Lecture 03. The site is published at
https://thiagopurdue.github.io/AAE451_Lecture_Notes/.

## Layout

| Path | Contents |
|---|---|
| `myst.yml` | Book configuration and table of contents |
| `notes/index.md`, `glossary.md`, `accessibility.md` | The About page, the glossary and the accessibility statement |
| `notes/chapter-N/` | One folder per chapter: its pages and a `figures/` folder |
| `notes/_parts/chapters.md` | The list of chapters and pages on the About page. Written by `make_chapters.py`; do not edit |
| `notes/_parts/sidebar-footer.md` | The line at the foot of the sidebar |
| `notes/_static/site.css`, `logo.svg`, `favicon.ico` | The site style and marks |
| `quickcheck/` | Self-contained HTML widgets shown in a page: the quizzes (`quiz-chapter-N.html`) and the opening animation of the About page (`intro-video.html`, written by hand, with `intro-video.mp4` and `intro-video-poster.png`, made by `scripts/videos/render.sh`; the video has controls, no sound and no autoplay, and the caption on `notes/index.md` is its text description) |
| `scripts/rfp.py` | The givens of the request for proposal, the only place they are typed |
| `scripts/make_chapters.py` | Reads the table of contents of `myst.yml` and the page titles, writes the chapter list |
| `scripts/figkit.py`, `scripts/make_figures.py` | The figure kit every chapter shares: Arial math, number formatting, the text, arrow and dimension helpers, the layout check every figure must pass, `save_figure` and the record of printed values |
| `scripts/diagrams.py` | Boxes, flow charts, matrices and the mission profile, on top of `figkit.py` |
| `scripts/chapter_N/` | The figure and value code of a chapter: `style.py` and one module per page. Every number printed on a page is stored or computed here and recorded in `values.json` |
| `scripts/make_chapter_figures.py` | Runs the page modules of one chapter or of all |
| `scripts/render_svg.py` | Renders figure SVGs to PNG through headless Chrome, as a browser shows them (`--gray` adds a grayscale copy) |
| `scripts/check_values.py`, `scripts/check_chains.py` | Stop when a recorded value is missing from its page, or when a printed calculation step does not reproduce from the digits printed before it |
| `scripts/make_quizzes.py`, `scripts/quizzes/chapter-N.json` | The quiz of each chapter, built from question data |
| `scripts/check_pages.py` | Stops on a date, an assignment, a dash, a figure with no alt text or a figure or table with no caption |
| `scripts/check_links.py` | Stops when an internal link of the built site opens nothing, including the video and poster of a framed page |
| `scripts/fix_theme_a11y.py` | Post-build fix for two theme labeling issues (WCAG 2.5.3) and the iframe titles of the quizzes and of the opening animation |
| `scripts/check_accessibility.mjs` | Runs the axe accessibility engine on the built site, in light and dark mode, at 1280 px and at 320 px, inside every quiz in four states, and once inside the player of the opening animation |
| `scripts/videos/` | The opening animation of the About page: `intro_video.py` (the Manim scene) and `render.sh` (renders it outside OneDrive, checks 450 frames, copies the video and its last frame to `quickcheck/`); see its `README.md` |
| `.github/workflows/deploy.yml` | Checks, builds and publishes the site to GitHub Pages on every push to `main` |

## Build and check

This folder is synced by OneDrive, which truncates files that are being written. Never build
here. The instructor's `build_check.sh` script (kept with the course files, outside this
repository) copies the book to a scratch folder outside OneDrive, runs the answer check
described under Publishing, checks the pages, the numbers and the quiz, builds, patches the
theme and runs the accessibility check. With absolute paths:

```bash
build_check.sh <this folder> ~/aae451_work [<screenshot folder>]
```

It needs Python 3, Node and Google Chrome. The scratch folder needs a `venv` with
`jupyter-book==2.1.7` and an `axe` folder with `axe-core` and `puppeteer-core`; the script
installs them on first use. On the instructor's computer `~/aae451_work/venv` and
`~/aae451_work/axe` are links to the ones of the AAE251 notes (`~/aae251_work/env`).

To redraw the figures of a chapter and recompute its numbers (needs `matplotlib` and
`numpy`; run it in a scratch copy, then copy the figures and `values.json` back):

```bash
python3 -B scripts/make_chapter_figures.py 1     # figures of Chapter 1, strict layout check, values.json
python3 -B scripts/check_values.py --strict      # values on their pages, calculation steps
python3 -B scripts/make_quizzes.py               # rebuild the quizzes from scripts/quizzes/
python3 -B scripts/make_chapters.py              # rewrite the chapter list of the About page
```

## Add a chapter or a page

Follow the instructor's `make-notes` procedure. In short: write `notes/chapter-N/<page>.md` with its
figures in `notes/chapter-N/figures/` and the chapter's quiz in
`scripts/quizzes/chapter-N.json`; add the page to the `toc` in `myst.yml`; run
`make_chapters.py` so the About page links to it; build and check.

## Publishing

The site is https://thiagopurdue.github.io/AAE451_Lecture_Notes/, built from the GitHub
repository `ThiagoPurdue/AAE451_Lecture_Notes`. GitHub Pages deploys from GitHub Actions on
every push to `main`. On the instructor's computer the git directory is kept outside
OneDrive (`~/GitRepos/AAE451_Lecture_Notes.git`, attached with
`git init --separate-git-dir`). The workflow does not publish the site when a page breaks a
rule of `check_pages.py`, a number fails `check_values.py`, the chapter list or a quiz is
out of date, an internal link is broken, or the accessibility check finds a WCAG 2.1 A or
AA violation.

The site is public. Nothing from graded course work or its solutions may ever be
copied into this folder. `build_check.sh` checks the pages, the quiz data and the chapter
code for such content on the instructor's computer before every build; the GitHub workflow
cannot run that check, so nothing is pushed that has not passed it locally.
