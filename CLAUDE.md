# Advanced Macro — Interactive Study Site

## Goal
Build a Quarto website that teaches this PhD "Topics in Advanced Macroeconomics" course (ISCTE-IUL)
interactively, in the style of brilliant.org: short steps, intuition first, the learner predicts or answers
before the reveal, and widgets they can play with.

## The learner
- A beginner taking an advanced (PhD-level) course. Knows **basic calculus only**.
- Explain everything else from scratch when it first appears: Lagrangians, dynamic optimisation / Euler
  equations, log-linearisation, difference equations, expectations operators, matrices, regressions, VARs.
- Prefer intuition → small worked example → general formula. Never skip algebra steps in derivations.
- **The slides are not self-contained.** For the detailed explanations, use the relevant book chapters (mainly Walsh, Chugh for
  intuition) and only those chapters. Cite them (book, chapter, page).
- **Math lives inside the topic,** never on separate refresher pages. Introduce each tool (Lagrangian, Euler equation,
  log-linearisation, …) in full detail at the point the topic first needs it, with worked examples (Chiang/Dowling for the math).
- **Depth over brevity:** the learner wants to learn in depth. Draw on the books as much as possible, but stay within the
  syllabus: no topics beyond what the slides cover.
- **Explain every equation:** say what it means in words, what each term does, and why it has that sign or shape.
- **Minimal dataframe approach:** where it applies, show the equation working on a tiny table (a few rows: inputs → each term
  → result), so the learner sees the numbers move before the general formula. Label invented numbers as illustrative or simulated.
- **Clips are narrated (Kokoro voice am_michael, chosen 2026-11-30) on a dark background, and also captioned:** every idea or step on screen needs its own
  on-screen text (step captions, see `_manim-rules.md`), plus the same steps in the text fallback.
- Keep chat replies short (see global prefs). The detail belongs in the site.

## Course structure
- Two modules, each worth 50% of the grade: **Sergio Lagoa** (`sergio/`, **do this one first**) and **Vivaldo** (`vivaldo/`, later).
- Sergio's syllabus (lecture1_2_2025.pdf):
  1. Empirical evidence on monetary policy (correlations, Friedman–Schwartz, Granger causality, Lucas critique, VARs, identification)
  2. The New Keynesian model, a review
  3. The NK model with the cost channel
  4. Financial frictions and other topics (unconventional monetary policy, growth, diff-in-diff)
- Sergio's grade: 20% for 4 small MATLAB/Stata works, 35% for a text analysis, 45% for the exam.

## Source material (read-only; never modify)
- `sergio/Powerpoints/`: the lecture slides. **These are the primary source.** Follow their order and notation.
- `sergio/Proofs/`: derivations (envelope theorem, IS curve, money demand). Use them for step-by-step derivation pages.
- `sergio/Exercises and Exam/`: the 2018 exam and exercises, plus `Formulas_2021.pdf`. Base the practice questions on these.
- `sergio/Powerpoints/solutions/`, `sergio/Bibliography/`, `sergio/Texts to analyse/`: supporting material.
- `books/`: fallback when the course material is thin.
  - macro: `walsh.pdf` (main reference; Walsh ch.1 = Lecture 1), `walsh-4e-errata.pdf`, `chugh.pdf` (gentler; good for intuition)
  - math: `chiang-4e.pdf` (+ solutions), `dowling-3e.pdf`. Use these for math refreshers.
  - econometrics: `hayashi.pdf`, `verbeek-5e.pdf`, `Hansen-Econometrics.pdf`
- Use `pdftotext` (at /opt/homebrew/bin) to read the PDFs. When you draw on a book, cite it (book, chapter, page).

## Scope decisions
- **Theory only.** Don't write MATLAB/Stata/Dynare tutorials. (The user does the software work on their own.)
  Computing in the browser to *illustrate* a concept, such as simulating IRFs in JS, is fine.
- Break each lecture into several section pages ("topics") when it's long. Aim for one concept per page.
- **Always make a clip wherever there is scope** (anything that moves: a series building up, a shock propagating, a line fitting, an algebra chain). Don't wait to be asked; include it in the plan. Topics 1.2, 1.4 and later still need theirs.
- Each topic gets a **note** and a **lab** (study order lab → note). See `_lab-rules.md`. Quizzes only when asked.
- Build one lecture part at a time and let the user review it before starting the next.

## Tech stack
- Quarto website (`quarto` at /usr/local/bin) in `site/`, separate from the source material.
- Interactivity: **Observable JS (`{ojs}` cells)** only. Use sliders, live Plot charts, and reveal-on-click
  answers. No Pyodide or Shiny; the site must be fully static.
- Math: LaTeX via MathJax. Use callouts for definitions, intuition, "common mistake", and exam tips.
- Manim (Community Edition) is in `.venv` (Python 3.12, via uv), with LaTeX from TinyTeX (`~/Library/TinyTeX`) and ffmpeg from brew.
  Rules (when to use it, Full HD, step captions, poster, embed, checks): `_manim-rules.md`.

## Site mechanics (site/)
- **Never open pages via `file://`**: OJS refuses to run there. Use the preview server
  (`cd site && nohup quarto preview --port 4322 --no-browser > /dev/null 2>&1 &`, then http://localhost:4322)
  or the live site. Port 4322, because tidylearning uses 4321.
- Light/dark themes (`theme-light.scss`, `theme-dark.scss`). Note components are in `styles.css`, labs in `lab.css`. Plot charts must
  read well in both themes.
- **Labs**: `lab.js` + `lab.css` + `answer-box.js` (ported from tidylearning; reuse, don't copy). Rules in `_lab-rules.md`.
- **Notes**: `js/interact.html` (included on every page) powers the note components. `js/helpers.js` holds the OJS simulation helpers
  (rng, randn, corr, ols, olsFull, irf2, simulate). Import with a relative path, e.g. `import {irf2} from "../../js/helpers.js"`.
  - `::::: {.step}` … `:::::` wraps each section, revealed one by one with "Continue →". `?all` in the URL shows everything.
  - `::: {.mcq answer="2"}` holds a question, a bullet list of options and `::: {.explain}`. `data-kind="Predict"` changes the label.
  - `::: {.numq answer="7" tol="0.05"}` is a numeric answer (dot or comma decimals) with `.explain`.
  - `.hook`, `.widget` (wraps OJS cells), `.takeaways` and `.examlink` are styled boxes. Model answers go in `callout-tip collapse="true"`.
- `slider-value.html` shows slider values with dot decimals, whatever the browser's region (the user is in Portugal).
- Simulated data must be labelled as simulated: never present invented numbers as real data.
- Add each new page to the sidebar in `_quarto.yml`, plus the glossary, the formula sheet and the index roadmap.
- **Checks** (`checks/`, gitignored, reused): `checks/lib/serve.mjs` (Range server for `_site`), `cdp.mjs` (headless Chrome driver),
  `labwalk.mjs`, `labshots.mjs`, `clipped.mjs`, `figshots.mjs`, `links.mjs`, `frames.py`, `remux.py`. Per-page scripts are named
  `checks/<part>-<topic>-{lab,note,video}.mjs`. Known traps: `_gotchas.md` (read the sections a build touches; add new ones).

## How we work (adapted from tidylearning)
- Once the user approves a plan ("ok", "go", "build"), do everything the build needs without asking again: notes, labs, clips,
  render, checks, preview. Still ask before starting something unapproved.
- **Checkpoints:** at the start of a build, write the plan as a checklist in `BUILD.md` (gitignored) and tick it as you go.
  Make local `WIP:` commits after each milestone; never push them unasked. On "continue", read `BUILD.md`, `git status` and `git log`,
  then resume from the first unticked step.
- **Build log:** `_build-log.md` gets one row per piece built (date, piece, format, model, commit).
- **Always double-check before saying "done":** recompute every number; check quotes and cites against the PDFs; test every answer box
  (right and wrong, dot and comma) and every choice key. Expect 0 OJS/math/console errors in headless Chrome at 1280 and 390 px, light and dark.
  All links must resolve. Do a coherence check across the topic's note, lab and clip (same notation and numbers, nothing used before it's taught,
  no screen giving away a later answer, recaps and takeaways that agree, correct Next pointers). Report what was checked.
- **Open in the browser after building:** `open http://localhost:4322/<path>.html`.
- **Review:** "review <piece>" / "review next" follows `_review-checklist.md`. **Push:** "push" follows `_push-checklist.md` (push + publish).

## Page template (brilliant.org-style)
1. **Hook**: a real-world question or puzzle (e.g. "Does raising rates lower inflation right away?").
2. **Predict**: the learner guesses first (multiple choice or a slider), then sees the answer.
3. **Build up**: small steps, each with an intuition sentence, the math, and a widget.
4. **Check**: 2–4 quick questions with hidden answers and explanations.
5. **Exam link**: which exam/exercise question this maps to, plus a worked solution.
6. **Summary**: 3–5 key takeaways and the key equations.

## Conventions
- Use the slides' notation. If a book uses different notation, state the mapping explicitly.
- Every symbol gets defined at first use on each page, with a hover or a glossary link.
- Keep a site-wide glossary page and a formula sheet (based on `Formulas_2021.pdf`).
- Run `quarto render` in `site/` after changes and fix any errors before reporting done.

## Progress
- Done: Sérgio Part 1. Notes 1.1–1.10 + labs 1.1–1.9 (133 screens; walkers `checks/part1-lab.mjs`, all of them via `checks/part1-labs-all.sh`)
  + 2 Full HD clips (`manim/part1.py`), hub table on the home page. Ported the tidylearning lab system (2026-11-29).
- Depth rewrite under the new rules (books, math inside topics, small tables): pilot **1.3 done** (2026-11-30; note 12 steps, lab 36 screens,
  note checker `checks/part1-03-granger-note.mjs`). Rollout approved: **1.1 done** (2026-11-30; note 12 steps, lab 35 screens, narrated clip `mv-growth` (voice Kokoro am_michael), checker `checks/part1-01-money-note.mjs`),
  **1.2 done** (2026-11-30; note 14 steps, lab 38 screens, checker `checks/part1-02-phillips-note.mjs`; walker now handles `pickSet`). Next 1.4–1.10, then remove `toolkit/`.
- Next: Part 2 (New Keynesian model). Plan it as note + lab per topic, with a clip for every topic where motion can show the idea (see Scope decisions); read the NK slides, proofs and the 2018 exam Q2 first.
