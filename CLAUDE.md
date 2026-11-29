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
- Break each lecture into several section pages when it's long. Aim for one concept per page.
- Build one lecture at a time and let the user review it before starting the next.

## Tech stack
- Quarto website (`quarto` at /usr/local/bin) in `site/`, separate from the source material.
- Interactivity: **Observable JS (`{ojs}` cells)** only. Use sliders, live Plot charts, and reveal-on-click
  answers. No Pyodide or Shiny; the site must be fully static.
- Math: LaTeX via MathJax. Use callouts for definitions, intuition, "common mistake", and exam tips.
- Manim (Community Edition) is installed in `.venv` (Python 3.12, via uv), with LaTeX from TinyTeX (`~/Library/TinyTeX`) and ffmpeg from brew.
  Use it only where motion really helps (shock propagation, IRFs, geometry). Scenes go in `manim/partN.py`, and you render them with
  `manim/render.sh manim/partN.py Scene1 Scene2`, which builds 720p MP4s and copies them to `site/media/`. Embed with `{{< video ../../media/X.mp4 >}}`.
  Check a frame after rendering (`ffmpeg -sseof -0.5 -i X.mp4 -frames:v 1 out.png`) for overlapping labels.

## Site mechanics (site/)
- `js/interact.html` (included on every page) powers the components below. `js/helpers.js` holds the OJS simulation helpers
  (rng, randn, corr, ols, olsFull, irf2, simulate). Import it with a relative path, e.g. `import {irf2} from "../../js/helpers.js"`.
- Components (Quarto fenced divs):
  - `::::: {.step}` … `:::::` wraps each page section. Steps are revealed one by one with "Continue →". Adding `?all` to the URL shows everything.
  - `::: {.mcq answer="2"}` holds a question, a bullet list of options and an optional `::: {.explain}`. `data-kind="Predict"` changes the label.
  - `::: {.numq answer="7" tol="0.05"}` is a numeric-answer question with `.explain`.
  - `.hook`, `.widget` (wraps OJS cells), `.takeaways` and `.examlink` are styled boxes. Model answers go in `callout-tip collapse="true"`.
- OJS plots use a fixed `width: 640`. Simulated data must be labelled as simulated: never present invented numbers as real data.
- Lesson files live in `site/sergio/NN-topic/NN-name.qmd`. Add each new page to the sidebar in `_quarto.yml`, plus the glossary, the formula sheet and the index roadmap.
- Verify: `quarto render` should give no warnings. Then serve `_site` (`python3 -m http.server 8765`) and screenshot with headless Chrome
  (`--headless=new --virtual-time-budget=15000 --screenshot=… "…page.html?all"`) to check the widgets.

## Deployment
- GitHub Pages via `quarto publish gh-pages --no-prompt` from `site/` (pushes the rendered site to the `gh-pages` branch).
- The repo is public, so `books/`, `sergio/` and `vivaldo/` (copyrighted PDFs, course materials) are gitignored and must never be committed.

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
- Run `quarto render` (or `quarto preview`) in `site/` after changes and fix any errors before reporting done.
