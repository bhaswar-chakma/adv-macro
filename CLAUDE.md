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
- **The slides are not self-contained.** For the detailed explanations, use the relevant book chapters (mainly Walsh; Chugh and
  Mankiw for intuition and basics) and only those chapters. Cite them (book, chapter, page).
- **Basics first, from Chugh** (rule, 2026-12-14): before a section uses a basic economics idea the learner may not know (GDP, real vs
  nominal, price index, deflation/disinflation, what money is, percent vs percentage points, interest rates, …), explain it right there in
  a short "Basics" block: plain words, a tiny worked table, then the formal version, cited to Chugh and/or Mankiw (chapter, page) where they cover it.
  The lab gets matching screens (each with a task) and clips name the idea on screen when they use it. Audit every built section for
  terms used before they are explained.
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
    `mankiw-macro-12.pdf` (added 2026-12-14; despite the file name it is the **8th edition**, Worth 2013; printed page = PDF − 40):
    intermediate level, use it when necessary, especially for Basics boxes (data and measurement ch. 2, money ch. 4, inflation ch. 5,
    fluctuations/AD–AS ch. 10–14), alongside Chugh. Cite as `@mankiw2013`.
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
- **Review:** "review <piece>" / "review next" follows `_review-checklist.md`. **Two tiers** (2026-12-14): Sonnet reviews first and fixes only what it
  can prove (recomputed number, PDF mismatch, failing check, plain typo); everything else goes to `_review-log.md`. Then the main model
  (Opus 5.5 or later) resolves every open log entry and spot-checks Sonnet's `Review:` commits. Tier 2 always runs in a session that did not build the piece. **Both tiers run automatically after every build** (2026-12-14; procedure in
  `_review-checklist.md` item 6): Tier 1 as a Sonnet subagent, then Tier 2 in a fresh session (one click on its card:
  the app won't start a session from a subagent's report), then one combined report. **Push:** "push" follows `_push-checklist.md` (push + publish).

## Rules from tidylearning (synced 2026-12-14)
- **Ask when unclear:** if the request or what the user wants is unclear, don't guess; ask.
- **Workflow for a topic:** one instruction ("next topic", "do X") covers everything. The plan lists, in build order: note (source of
  truth), lab built from it, each clip (which note sections it covers, where it goes), lecture page. One OK → build all, double-check
  each piece. "only the note" / "lab for X" builds just that.
- **One mini topic per session** (rule, 2026-12-14): a session builds only one mini topic (one mini section of a note, or a group of
  short ones: its note section, lab screens, clip and lecture-page entry), then stops for review. The plan for a topic still lists
  all its mini topics; `BUILD.md` tracks which are done, and the next session picks up the next one.
- **Lecture pages:** topics with narrated clips get `lecture/NN-topic.qmd` (see `_manim-rules.md`). Study order lecture → lab → note.
- **Check everything, leave nothing unchecked:** click every link, move every slider/button through its range, view every figure at
  390 and 1280 px, compare every replicated number with the source. Only what truly can't be checked may be reported unchecked, with the reason.
- **References:** cite with Quarto citations from `site/references.bib` (`[@walsh2017, ch. 8, p. 330]`); every note that cites ends
  with `## References` + `::: {#refs}` / `:::`. Never mention a book in plain text without a cite. **Verify before citing:** read the
  page in the PDF first (check the printed page number, see `_gotchas.md` Book PDFs); if it can't be checked, write "unverified".
  Pages built before 2026-12-14 use plain-text cites; convert them when they are next rewritten.
- **Math vs economics:** when an abstract example stands for an economic problem, add a "read it as …" sentence and a
  `| Math | Economics |` table mapping each symbol to its meaning.
- **Practice solutions** are full step-by-step, collapsed (`callout-tip collapse="true"`, "Solution (open after answering)").
- **Wording:** in prose say "table" / "small table of values", never "dataframe".
- **Figures:** number every figure with a caption (`//| label: fig-…`, `//| fig-cap:` in `{ojs}`) and refer to it as `@fig-…`,
  never "the figure below". Number important equations.
- **Tables:** short column headers; put the formula, in general form, in a small note under the table; the specific example in the sentence before.
- **Decision flows → Mermaid:** a decision flow (which method, which identification scheme, …) is a numbered `{mermaid}` flowchart.
- **Teach on the site, not in the terminal:** chat is for conversation; point to the page.
- **Review commits** start with `Review:`; record results in `_build-log.md` (Reviewed by / Issues found).
- **Rule files** (read the matching one before the task): `_lab-rules.md`, `_manim-rules.md`, `_review-checklist.md`,
  `_push-checklist.md`, `_gotchas.md`.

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
- **Starting from scratch (user, 2026-12-14):** topics 1.2–1.10, their labs, `toolkit/` and the clips var-shock / shock-mixing were deleted
  (still in git history before this commit; scenes VarShock/ShockMixing remain in `manim/part1.py` for reuse). Part 1 is rebuilt topic by
  topic, one mini topic per session, under the synced rules (basics first from Chugh/Mankiw, lecture → lab → note, narrated clips).
- **1.1 Money and inflation** (plan in `BUILD.md`): session 1 done (§2 Measuring, with Basics boxes from Chugh and Mankiw: money, price
  index, CPI vs deflator, deflation/disinflation, percentage points, real vs nominal GDP; clip C1 `t11-measuring`; lecture page;
  `manim/kit.py`; references.bib). Session 2 done (§3 Logs: 3 reveal steps, slider figure, clip C2 `t11-logs` 3:19, lab lesson 3 = 9 screens). Session 3 done (§4–5 MV = PY: 6 reveal steps with Mankiw ch. 5 bread story, money demand V = 1/k, building blocks, log derivation, Chugh steady state, Walsh 45° line; clip C3 `t11-quantity` 3:26 replaces `mv-growth`; lab 53 screens). Session 4 done (§6 Correlation by hand: 3 reveal steps 6.1 scatter/averages, 6.2 covariance, 6.3 correlation, rectangles figure; clip C4 `t11-correlation` 3:39; lab lesson 6 = 13 screens, 65 total). Session 5 done (§7 McCandless–Weber: 3 reveal steps 7.1 one dot per country/average growth, 7.2 result vs π = μ − g with Mankiw 0.79/0.61, 7.3 why so tight (six-country table, ρ 0.996) and low-money countries 0.50; clip C5 `t11-cross-country` 4:00; lab lesson 7 = 10 screens, 72 total). Session 6 done (§8 Filtering: 3 reveal steps 8.1 one country quarterly (Basics short/long run, annual rate with logs, Walsh 0.21, 7-quarter identity table), 8.2 moving average by hand (Chugh trend/cycle, ρ 0.19 → 1, filtered identity, flat-line test), 8.3 HP filter + Walsh 0.66, Lucas, Berentsen; clip C6 `t11-filtering` 3:53; lab lesson 8 = 15 screens, policy screens moved to lesson 9, 85 total). Session 7 done and reviewed (tiers 1 + 2, 2026-12-18) (§9–10 Policy and causality: 9.1 regression slope by hand (SSE table), 9.2 least-squares derivation (34/40 = 0.85 vs ρ 0.98), 9.3 Sargent–Surico + Basics central bank, 9.4 two central banks (slopes 1 and 0) + `policySim` widget, 10.1 exogenous/endogenous (Mankiw pizza), 10.2 two stories one table; clip C7 `t11-policy` 3:45; lab lesson 9 = 16 screens, 96 total). Topic 1.1 complete. **1.2 Money, output and the Phillips curve** (plan in `BUILD.md`, 5 sessions, slides 7–10 + Walsh pp. 4–8): session 1 done (§1 Predict, §2 output gap, Okun, sticky prices + AD from MV = PY, where 5% more money goes via Mankiw's sticky-price model p = Ep + λx, λ = (1−s)a/s, s = 0.6 → 3 + 2, path 3, 1.8, 1.08 → 0, π = λx; clip C1 `t12-short-run` 3:05; lab 20 screens; files `02-money-output.qmd`). λ (not φ) matches slide 16 and keeps φ for the VAR. Session 2 done (§3 Phillips curve: 3.1 derivation from SRAS (+ε, − p₋₁), 3.2 three forces (πᵉ 2, λ 2/3: boom 3 → 4, oil 3 → +3, puzzle 7) + widget, 3.3 Okun in gaps x = −2(u − uⁿ), b = 2λ; clip C2 `t12-phillips` 3:13; lab lesson 3, 37 screens). Session 3 done (§4 Why the long-run curve is vertical: 4.1 adaptive expectations π^e = π₋₁ (Basics difference equations, Chiang ch. 17), held gap 3 → π 4, 6, 8, 10, disinflation 8 → 2, 4.2 long run π^e = π → x = 0 at any π, slide 9 AD π = μ + ΔlnV − Δy / vertical AS (μ 5 → 8: π 2 → 5), 4.3 1960s menu, 1970s stagflation, Taylor; clip C3 `t12-vertical` 3:24; lab lesson 4 = 16 screens, 53 total). Session 4 done (§5 the evidence: 5.1 US cloud no slope (Walsh Fig 1.5, slide 10, M–W), 5.2 demand vs supply shocks π−3 = d+s, Δy−3 = d−s, four quarters ρ = 0, ρ = 2w − 1 (24/8 → 0.5) + widget, 5.3 mixed long-run studies, level vs growth, menu vs positive link; clip C4 `t12-evidence` 3:30; lab lesson 5, 66 screens). Session 5 done (§6 interest rates and inflation: 6.1 nominal/real + Fisher equation (exact and approximate, ex ante/post, μ 5 → 8: π 2 → 5, i 4 → 7), 6.2 data (five-country slope 0.9, Walsh Figs 1.3–1.4, Monnet–Weber 0.87) + widget, 6.3 liquidity vs Fisher; §7 exam link (Exercises 2018) + topic summary; clip C5 `t12-fisher` 4:16; lab lesson 6 = 17 screens, 83 total). Topic 1.2 complete and reviewed. **1.3 Timing and Granger causality** (plan in `BUILD.md`, 5 sessions, slides 11–13 + Walsh pp. 9–15): session 1 done (§1 Predict, §2 timing: 2.1 Basics business cycle/recession + time subscripts (Chiang ch. 17), lags as shifted columns, leading indicator; 2.2 lead–lag ρₖ = corr(yₜ, mₜ₋ₖ), table y = m lagged 2 → ρ 0, 0.67, 1, pooled variable lags 0.83, `leadLagSim` widget; 2.3 Friedman–Schwartz, Depression (−25%), long and variable lags (Mankiw ch. 18), Walsh Fig 1.7, after 1982; clip C1 `t13-timing` 3:41; lab 22 screens; files `03-granger.qmd`). Reviewed (tiers 1 + 2). Session 2 done and reviewed (tiers 1 + 2) (§3 reverse causality: 3.1 banks create money (Mankiw Firstbank, 1,000/0.2 = 5,000), 3.2 money multiplier (cr+1)/(cr+rr), 3.3 inside/outside money + 1929–33 (base +18%, money −28%), 3.4 rate target M = kY, 3.5 banks lend ahead m_t = y_{t+2} = same table, 3.6 King–Plosser split ρ 1/0/0.77 + `reverseSim` widget, Coleman; clip C2 `t13-reverse` 4:14; lab lesson 3, 38 screens). Session 3 done (§4 Granger regression: 4.1 own past AR(1) b 8/12 = 0.67, SSE 6.67; 4.2 Walsh eq. 1.2 term by term, restricted/unrestricted; 4.3 partial derivatives, normal equations S_y = b S_yy + a S_ym, S_m = b S_ym + a S_mm, example 1 money drives a = b = 0.67, SSE → 1.33; 4.4 example 2 m = y + u: ρ₁ 0.52, slope 0.4, a = 0, ceteris paribus, `grangerFit` widget; clip C3 `t13-granger` 3:37; lab lesson 4, 56 screens). Session 4 done (§5 testing: 5.1 luck, example 3 coin-flip money â 0.33, SSE −20%, Basics sampling distribution + widget; 5.2 Basics normal, s² = SSE_U/(n − K), se = s/√((1 − r²)S_mm): 0.136 / 0.272; 5.3 t-test 4.90 / 1.22, critical 2.45, CI; 5.4 p-value 0.003 / 0.27 + tails widget; 5.5 F-test 24 / 1.5 = t², joint, size/power widget (`testSim`), slide 46 J = 4; clip C4 `t13-ftest` 3:55; lab lesson 5, 22 screens (worlds 3–4: t 2 / 3, F 4 / 9), 78 total; reviewed tiers 1 + 2, size/power now 5.6). Session 5 done (§6 Granger ≠ causes: 6.1 story B = example 1 table, F = 24; 6.2 the rate as third variable, example 4 â 0.67 → 0, F = 12, Basics money demand + omitted variable, `cautionSim` widget; 6.3 thermostat â 0.2 vs 1, F = 1.5; §7 literature table + Mermaid reading flow; §8 exam link slide 46 + practice, topic summary; clip C5 `t13-caution` 3:21; lab lesson 6, 18 screens, 96 total). Topic 1.3 complete and reviewed (tiers 1 + 2, 2026-12-20; R56–R61 fixed, §6 now 6.1–6.4). **1.4 Anticipated policy and the Lucas critique** (plan in `BUILD.md`, 5 sessions, slides 14–18 + Walsh pp. 14–17; files `04-lucas.qmd`): session 1 done (§1 Predict, §2 anticipated or surprise: 2.1 Basics expected value + E_{t−1}/rational expectations, 2.2 rule m = π₁m₋₁ + π₂z₋₁ + v (π₁ 0.5, π₂ −1; π here is not inflation) + Basics Taylor rule, 2.3 Basics real wage/MPL, bakery Y = 16L − L², W = 10Pᵉ: surprise 39 → 48, anticipated 39, widget fig-wage-sim, 2.4 Lucas imperfect information Y = Ȳ + α(P − EP), 1.2 model Ep 5 → x 0, two banks same surprises; clip C1 `t14-surprise` 3:54; lab lesson 1, 20 screens). Reviewed (tiers 1 + 2; R62 split step 2.2, so §2 is now 2.1–2.5 with 2.3 a small table #rule-table; R63 clip boxes). Session 2 done (§3 a rule from a regression: 3.1 goal = average squared miss (Basics variance, k + e → aim at 0), 3.2 recipe from Walsh eq. 1.3 (a₀ 2, a₁ −1, c₁ 1, c₂ 2 → π₁ 0.5, π₂ −1 = §2.3 rule), 3.3 output under the rule y = y₀ + c₁z + u + a₀v (6.8), 3.4 compare (16.4 held money, floor 2) + `ruleSim` widget, 3.5 no theory needed? key assumption; clip C2 `t14-rule` 3:51; lab lesson 2, 16 screens, 36 total). Reviewed (tiers 1 + 2; R64 split step 3.3, R66 lab watch now money held at 1 → 13.4). Session 3 done (§4 two worlds, one regression: 4.1 world L eq. 1.5 (d₀ 2, d₁ 1, d₂ 0), 4.2 substitute v = m − π₁m₋₁ − π₂z₋₁ → eq. 1.6, map a₀ = d₀, a₁ = −d₀π₁, c₁ = d₁, c₂ = d₂ − d₀π₂ → 2, −1, 1, 2 = §3 estimates, observational equivalence; 4.3 five quarters K = L = 0, −3, 5, 0, 0 + `equivSim` widget (seed 8); 4.4 opposite advice (rule 6.8/6.8, money held at 2: K 16.4, L 2); 4.5 exam 2018 Q1(c) proof y = y₀ + d₀m − d₀Eₜ₋₁m + u, A/v table slope 8/8 = 1, d₀V{v}/(V{A} + V{v}); clip C3 `t14-equivalence` 4:02; lab lesson 3, 18 screens, 54 total). Reviewed (tiers 1 + 2; R67/R68 split steps, so §4 is now 4.1–4.7 with 4.3 why the map and 4.7 general slope; R69 lab watch now the exam slope by hand, d₀ 3 → 1.5). Session 4 done (§5 Lucas critique: 5.1 coefficients move with the rule (π₂ −1 → 0: c₂ 2 → 0; π₁ 0.9: a₁ −1.8), 5.2 old coefficients on the new rule (money 2, 0, 2, 0, 0; forecast 0, −7, 3, 2, 4 vs actual 0, −3, 5, 0, 0; miss 2z₋₁; 15.6 vs 6.8), 5.3 Phillips curve fixed core π̄ vs πᵉ (regimes 2/6, λ 2/3, miss 4), 5.4 Basics structural break + Chow F (36, 4 → 16 > 6.94) + `pcRegimeSim` widget, 5.5 structural parameters / micro-foundations; clip C4 `t14-lucas` 4:20; lab lesson 4, 19 screens, 73 total). Reviewed (tiers 1 + 2; R70 split step 5.4, so §5 is now 5.1–5.6 with 5.5 Reading a break; R71 clip step 12 dots). Session 5 done (§6 history and evidence: 6.1 US 1960–85 (Mankiw fig. 14-3; ρ −0.88, then +0.54 over 1970–81) + `usPhillips` widget, 6.2 stagflation 6 − 2 + 3 = 7, 6.3 sacrifice ratio, Volcker 19.0/6.7 ≈ 2.8 vs 5, 6.4 ratio 1/λ, 6.5 credibility (1 − c)/λ + `disinflation` widget, 6.6 Barro's test β_A/β_v, 6.7 Barro/Mishkin/Cover, policy irrelevance; §7 exam 2018 Q1 a–c + exercises 1–2, topic summary; clip C5 `t14-history` 4:04; lab lesson 5, 24 screens, 97 total). Reviewed (tiers 1 + 2; R72 typical estimate of 5 wording, clip now 4:09; R73 split steps, so §6 is now 6.1–6.9 with 6.6 real disinflations, 6.7 Barro's test, 6.8 studies, 6.9 policy; R77 lab watch now one third believed → ratio 1). Topic 1.4 complete. **1.5 The VAR** (plan in `BUILD.md`, 4 sessions, slides 19–20 + Walsh pp. 16–18, Verbeek ch. 9; files `05-var.qmd`): session 1 done (§1 Predict, §2 two equations, one system: 2.1 Basics policy rate/deviation from normal, both ways; 2.2 slide 20 term by term, y = 0.5y₋₁ − 0.5x₋₁ + u_y, x = 0y₋₁ + 0.8x₋₁ + u_x, constants 0.6/(1 − 0.8) = 3; 2.3 forward (1, 1) → (0, 0.8) → (−0.4, 0.64) → −0.52; 2.4 eight quarters, u = one-quarter-ahead forecast error; 2.5 serially independent, anticipated + surprise, u_x is not yet the policy shock (→ 1.6); 2.6 least squares equation by equation (−10/20, 4/8, 0/8, 16/20); 2.7 Granger both ways F 30 / 0 + `varSim` widget; clip C1 `t15-system` 3:54; lab lesson 1, 24 screens). Reviewed (tiers 1 + 2; R80 lab screen on serial independence, R81 lab watch now quarter 10 → −1.8, R84 clip shows its sums, R85 slider asks for the weakest reaction the F-test sees). Here a₁ = output's own past, b₁ = the bank's reaction (slide 20; differs from 1.3). Session 2 done (§3 the whole system in one line: 3.1 Basics vectors/matrices, row × column; 3.2 z = c + A₀z₋₁ + u; 3.3 lag operator, lag polynomials; 3.4 slide 19 A(L) = A₀ + A₁L + … (A₀ = lag one; illustrative A₁ = (0.2, −0.2; 0.1, 0)); 3.5 two lags with numbers, inside A(L); 3.6 books' I − A₀L; 3.7 k(1 + kp) coefficients; 3.8 lag length AIC/BIC; 3.9 when they disagree + `lagSim` widget; clip C2 `t15-matrix` 4:10; lab lesson 2, 25 screens, 49 total). Reviewed (tiers 1 + 2; R86 clip payoff line, R87 76 observations, R88 larger labels; steps 3.4 and 3.7 split, so §3 is now 3.1–3.9). Session 3 done (§4 impulse responses: 4.1 one surprise u_x0 = 1 → y 0, −0.5, −0.65, −0.645, x 1, 0.8, 0.64; 4.2 difference of two histories; 4.3 hump = recovery + drag; 4.4 reading, scaling, mirror; 4.5 powers z_h = A₀ʰz₀; 4.6 stable or explosive; 4.7 feedback b₁ 0.4 (x₂ 0.44, y₆ +0.08); 4.8 roots (r − a₁)(r − b₂) = a₂b₁, waves R = √(a₁b₂ − a₂b₁); 4.9 build your own VAR, `varIrf`; clip C3 `t15-irf` 3:54; lab lesson 3, 24 screens, 73 total). Reviewed (tiers 1 + 2; R89 hump needs a₁ + b₂ > 1, R91 split step 4.8, so §4 is now 4.1–4.10 with 4.9 When feedback makes waves and 4.10 the widget; R92/R93 clip steps 8 and 10). Session 4 done (§5 output as a sum of past surprises: 5.1 unroll y = 0.5y₋₁ + u, 5.2 Basics geometric series 1/(1 − θ), 5.3 (1 − θL)⁻¹ and the moving average form, 5.4 Walsh eq. 1.10 weights 0, a₂, a₁a₂, a₁²a₂, 5.5 weights = impulse response, 5.6 slump of quarter 8 = −2.156 (rate) − 0.383 (own) + 0.538 (start) + `varDecomp` widget; §6 what a VAR can and cannot tell: 6.1 can, 6.2 "only surprises matter"? the rule hides in the weights, 6.3 Walsh eq. 1.7, 6.4 is u_x a policy decision; §7 exam link Exercises 2018, topic summary; clip C4 `t15-surprises` 4:32; lab lesson 4, 24 screens, 97 total). Reviewed (tiers 1 + 2; R99–R102 clip steps 3, 10, 11, R104 split step 6.3, so §5 is now 5.1–5.7 with 5.7 Any quarter (the widget) and §6 is 6.1–6.5 with 6.4 The giveaway and 6.5 is u_x a policy decision). Topic 1.5 complete. **1.6 Identification** (plan in `BUILD.md`, 4 sessions, slides 21–26 + Walsh pp. 17–20; files `06-identification.qmd`): session 1 done (§1 Predict, §2 surprises are mixtures: 2.1 structural shocks (symptom and cause), 2.2 u_y = e_y + θe_x, u_x = φe_y + e_x, 2.3 four quarters φ 0.5, θ −0.5 (rate surprise 1, 1, 0, 1 hides policy shock 0, 1, −1, 2), 2.4 u = Be, 2.5 undo e_x = (u_x − φu_y)/(1 − θφ), B⁻¹, 2.6 u_x = e_x only if φ = 0, 2.7 correlation of the surprises + `mixSim` widget, 2.8 true response −0.5, −0.75, −0.775, Walsh eq. 1.11, 2.9 two mistakes: dates (φ), path (θ); clip C1 `t16-mixture` 4:21; lab lesson 1, 26 screens, economy φ 1, θ −0.25). Reviewed (tiers 1 + 2; R107 clip steps 11 and 13 show their algebra and sums, R108 §2.5 derives e_x in full, with the inverse matrix as its own unnumbered reveal step, R109 lab g1-same hides e_x). Session 2 done (§3 three numbers, four unknowns: 3.1–3.3 variances and covariance of the surprises, eight quarters → Σ_u (4, 2; 2, 4), Σ_e diagonal (slide 22 mixes the two up), 3.4 the three equations V{u_y} = V{e_y} + θ²V{e_x}, V{u_x} = φ²V{e_y} + V{e_x}, cov = φV{e_y} + θV{e_x}, 3.5 Basics transpose, Σ_u = BΣ_eB′, 3.6 count, 3 equations and 4 unknowns, not identified, 3.7 three stories that fit exactly (Ann φ 0, θ 0.5; Ben 0.5, 0; Carla 1, −1), 3.8 all stories θ = (2 − 4φ)/(4 − 2φ) + `storyFit` widget, 3.9 opposite advice, more data do not help; clip C2 `t16-counting` 4:24; lab lesson 2, 30 screens, 56 total; Σ_u (2, 1; 1, 5)). Reviewed (tiers 1 + 2; R117 new lab screen deriving Σ_u = BΣ_eB′, R119 clip step 6 shows its algebra, the number check of §3.5 is its own unnumbered step). Session 3 done (§4 one restriction from outside: 4.1 φ = 0 (Ann) or θ = 0 (Ben), 4.2 solving, 4.3 policy shock = regression leftover (slope 2/4; e_x 3, −1, −1, −1, …), 4.4 ordering / recursive VAR / Cholesky, 4.5 the order matters only if cov ≠ 0 + widget, 4.6 which to believe: inside and outside lag + Mermaid, 4.7–4.9 variance decomposition (policy share, Ben 0, 15, 32, 42%; Ann starts at 25%) + `fevd` widget; clip C3 `t16-ordering` 5:08; lab lesson 3, 27 screens, 83 total). Reviewed (tiers 1 + 2; R121 inside lag = notice, then decide; R122 new lab screens on V{e_x} and one standard deviation; R123 Mermaid readable on phones and in dark mode; R124 clip step 12 recalls its inputs). Next: 1.6 session 4 (see `BUILD.md`).
- Then 1.2–1.10 from scratch, then Part 2 (New Keynesian model; read the NK slides, proofs and the 2018 exam Q2 first).
