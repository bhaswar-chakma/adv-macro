# Gotchas

Traps found while building, grouped by tool. Most were inherited from the
tidylearning repo (dates in brackets are from there); add new ones here.

## adv-macro specific

- Running several CDP scripts in parallel (labshots, walkers) can crash or stall them: random-port collisions, or the
  unlock-all reload not finishing, so every screenshot shows screen 1. Run screenshot sets one at a time; walkers are OK
  four at a time, but re-run a single failure before believing it. (2026-11-29)
- `clipped.mjs` misses some wide display math (e.g. `\text{…}` inside `$…$` on one line); look at the 390 px dark contact sheets too. (2026-11-29)
- Root-only patterns in .gitignore: `sergio/` also matched `site/sergio/`, so lesson sources were silently untracked. Use `/sergio/`. (2026-11-29)
- OJS pages don't work from `file://` ("The OJS runtime does not work with
  file:// URLs"). View through `quarto preview --port 4322` or the live site. (2026-11-29)
- `quarto publish gh-pages` needs the remote `gh-pages` branch to exist first.
  Create it as an empty orphan branch once. (2026-11-29)
- TinyTeX's `tlmgr` must be self-updated (`tlmgr update --self`) before it
  installs packages. Manim needs `dvisvgm`, `standalone`, `preview` and the others. (2026-11-29)
- Manim's Python is `.venv` (3.12): Manim doesn't support the system Python 3.14. (2026-11-29)
- OJS imports from a note use relative paths (`../../js/helpers.js`); absolute
  `/js/…` breaks under the GitHub Pages subpath `/adv-macro/`. (2026-11-29)

## Quarto render and preview

- "withBinaryFile: does not exist" on one page: flaky; render that file again on its own and check each "Output created". (tl 12-04)
- A preview that dies can leave its server registered; a restart right away fails in `expandAutoSidebarItems`. Run
  `quarto preview` again: it prints "Terminating existing preview server" and then starts. (tl 12-01)
- Preview exits at start with "NotFound … stat '…_files'": a stray `.knit.md` was left; delete it and start again. (tl 12-03)

- `quarto render` while preview runs can race ("readLines cannot open
  the connection", "writefile … html.json", wrong page served, stray
  `<note>.knit.md` next to the note). Stop preview, render, test from
  `python3 -m http.server` in `_site`, restart preview; delete any stray
  `.knit.md`. (11-09, 11-10, 11-13)
- `pkill -f "quarto preview"` can leave the deno server holding port
  4321; kill the listener (`kill $(lsof -t -i :4321)`). (11-09)
- OJS helper code goes in a separate cell from the labelled figure, or
  Quarto adds "(b)" subcaptions. (11-09)
- Mermaid needs `%%| echo: false` when the page sets `echo: true`;
  `linkStyle` indices count arrows in source order. (11-09)
- pandoc turns `title=` on a div into an HTML title; use another
  attribute (`ltitle`). (11-19)
- Cross-page figure refs (`@fig-cloud` from another note) don't
  resolve; link to `note.qmd#fig-cloud`. (11-17)
- Strings inside OJS `html` templates don't get Quarto cross-refs
  (`@eq-…` stays literal). (11-17)

## Math (MathJax / pandoc)

- A closing `$` after a space ("= $ **0.2**") is not math; write
  "=$ **0.2**". (11-17)
- A combining hat (β̂) renders offset in headings/TOC with the site
  font; keep it out of headings (and Mermaid labels). (11-17)
- Use `\checkmark`, not ✓, inside `$$ … $$`. (11-13)
- A combining hat in plain text (f̂ in captions, OJS strings, labels)
  renders without the hat in the site font; write "f-hat" or use math
  (`$\hat f$`). Precomposed Ŷ is fine. (11-25)
- Two asterisks in an OJS `fig-cap` pair up as emphasis; write `f\\*`.
  (11-19)

## OJS and Observable Plot

- An OJS cell starting with an object literal (`x = {"a": 1}[k]`) fails
  to parse; wrap it in parentheses. (11-17)
- Inputs label column is 120px; widen with
  `input.style.setProperty("--label-width", "180px")`. (11-09)
- Plot shows a ⚠ icon if band-scale values are numeric strings; pass
  numbers. (11-10)
- Two Plot panels side by side must total about 650px or they stack;
  `curve: "monotone-y"` for a supply curve (catmull-rom bulges). (11-11)
- Plot drops some log-axis tick labels with `tickFormat: "d"`; pass a
  function. (11-13)
- Dark mode: Plot charts need `color: "var(--lab-ink)"`, and the
  background goes in `style: {background: "transparent"}`: a top-level
  `background: "transparent"` is ignored, so the chart stays a white box
  with light tick labels (found 11-27; the 2a note and older pages still
  have it). (11-19, 11-27)
- OJS answer feedback lives in the enclosing `div.cell`. (11-17)
- `checks/lib/answers.mjs` reads the **last** feedback in a cell: give a
  multiple-choice question its own ```` ```{ojs} ```` block when a text box
  follows it, or the box's ✓ is credited to every option. (11-27)
- Answer boxes read "1,000" as 1.0 (one comma = decimal); keep answers
  below 1,000. (11-10)

## Labs

- `miniTable` scrolls sideways at 390 px when it has more than ~4 short
  columns or long headers, hiding the column the task needs. Keep headers
  short (explain them in a `<small>` line), split long rows into two
  tables, and break display math with `aligned`. The 2b lab walker checks
  every screen for cut tables and formulas. (11-27)

- A readout above a drag figure must keep one height, or put it below
  the figure (text length changes shift the points). (11-19)
- The in-app browser pane, when hidden, pauses all OJS cells (looks
  like a broken page); use headless Chrome for tests. (11-19)

## Manim

- 3-D: `focal_distance=80` makes the top view nearly orthographic.
  (11-19)
- Register an `always_redraw` readout with
  `add_fixed_in_frame_mobjects` once, outside its updater. (11-19)
- A glyph can land misplaced when a readout's digit count changes; keep
  the glyph count fixed. (11-21)
- **Kokoro 0.9.4: the voice goes to the call, not the constructor:** `KPipeline(lang_code="a")` then `pipe(text, voice="am_michael")`.
  Kokoro spells an ALL-CAPS word letter by letter when it is not in its dictionary (VAR, NK, IS): lower-case it or spell it
  phonetically in `SAY`, and check new words with `r.tokens[i].phonemes`. It reads a lone math letter `a` as "uh": write "ay". (tl 12-11)
- Cue words repeat ("Sum" vs "sum"): match case-insensitively and give the occurrence number. (tl 12-01)
- A `Text` table built from y = 0 downwards has its centre far below the frame: place it with `set_y`, not `shift`.
  `<video>` frames cannot be read back on `file://` (canvas tainted): extract frames with ffmpeg. (tl 12-01)
- Indexing a `Text` goes by glyph with spaces dropped: `Text("= 45 + 10 = 55")[-2:]` is "55". A filled card behind text needs
  `set_z_index(-1)`. A frame that grows: build one `RoundedRectangle` per size and `Transform` to it. Glyphs near x = 7 run off
  the frame (edge 7.1). (tl 12-01)
- `MarkupText` `<sub>` renders far too small; use unicode subscripts in `Text`, or `MathTex` (we have LaTeX). A manim run without
  `--media_dir` leaves a `media/` cache in the cwd: delete it. (tl 12-02)
- `Text` drops leading spaces; `Text` spaces digits unevenly at small sizes: draw at 2× and `.scale(0.5)`. (tl 12-04, 12-08)
- An `ImageMobject` cannot go in a `VGroup`: use `Group`. A `FadeOut` of `self.mobjects` needs `Group` (axes/trackers are not
  VMobjects). An empty `Text("")` has no position, so `move_to(cell)` lands at the origin. (tl 12-04, 12-11)

## Headless Chrome tests (CDP from plain Node, no puppeteer)

- A check with a fixed CDP port hangs when an old headless Chrome still holds it: use a random port (`9300 + random`). (tl 12-08)
- A `checks/lib/serve.mjs` left running from an earlier session may serve another folder on 4400 (all pages 404): start a fresh
  one on another port (4410) and pass it to the check. (tl 12-01)
  It can also serve an *old build* of the same page (2026-12-29: 26 screens instead of 51 on 4433): first `curl` a piece of new text from the port.
- Clear old logs before a rerun: leftovers from a stopped run look like results. (2026-12-29)

- Headless Chrome hangs on `file://` pages; test via an HTTP URL with a
  kill timer. (11-09)
- Hidden elements have empty `innerText`; use `textContent`. (11-10)
- Find an answer box's button by its "Check" text; wait ~100 ms after
  the input event before clicking. (11-10)
- After Continue the lab smooth-scrolls; wait ~800 ms before drags.
  Bootstrap sets `scroll-behavior: smooth`, so scroll with
  `behavior: 'instant'` before reading positions. (11-19)
- Stray Chrome processes from a crashed test keep their localStorage on
  reuse of the port; kill them. (11-19)
- No WebGL unless started with `--use-angle=swiftshader
  --enable-unsafe-swiftshader`. (11-19)
- In CDP screenshots, `clip` is in page coordinates (add `scrollY`).
  Screenshots show videos blank; grab frames via canvas. (11-18)
- On live pages don't await `Page.navigate`; print each result as it
  lands. (11-20)
- Quarto's cross-ref hover preview (`.tippy-content`) clones a figure;
  a mouse resting on a "Figure N" link then drags the dead copy. (11-21)

## Shell (zsh on macOS)

- No `timeout` command. (11-20)
- zsh does not word-split `$var`: use `while read`, or `${=a}`.
  (11-17, 11-19) A check run as `node x.mjs $a` gets one argument; the
  CDP error is "Invalid parameters in Emulation.setDeviceMetricsOverride
  {width: null}" (cdp.mjs now names the failing command). (11-25)

## Added 2026-11-30 (1.3 pilot)
- OJS `md\`…\`` does not render `$…$` math: the reader sees raw `$S_0$`. Use Unicode (S₀, N − K) in OJS strings.
- Lab strings (dataTable headers, choice labels, recaps) are plain text: `m_{t−1}`, `a_i` show raw. Use Unicode subscripts (mₜ₋₁, aᵢ)
  and write "β₁-hat", not β̂ (combining hat renders offset).
- `checks/lib/answers.mjs` only finds OJS answer boxes; notes use `.mcq`/`.numq` from interact.html. Use a per-note checker
  (pattern: `checks/part1-03-granger-note.mjs`).
- Display math and tables clip at 390 px without any overflow error; the per-note checker now flags them. Break long equations with
  `aligned`, keep tables ≤ 6 short columns, move `\text{…}` annotations out of the math.
- `quarto render <one page>` while preview runs can fail with "lstat … quarto-nav.js": stop preview, render, restart.

## Reading check output (2026-12-14)
- `checks/lib/clipped.mjs` prints each cut screen on its own line *before* `done N errors M`; `errors` counts console errors only.
  Never judge it by `tail -1`: read the whole output (a build reported "nothing cut" while 3 lab tables were cut; Sonnet's review caught it).

## Book PDFs (from tidylearning)
- A book's page offset (printed page vs PDF page) need not be constant across chapters. The first line of a page extracted with
  `pdftotext -f N -l N -layout` shows the printed number: check it for every cite, never trust an offset. (tl 11-28)

## Added 2026-12-16 (1.1 s5)
- Lab gate names are global per lab: a new screen reusing an existing gate id (`g5-line` was already lesson 6's) makes the walker type into
  the wrong screen ("Cannot set properties of null"). Check `grep -o 'gate="[^"]*"' lab.qmd | sort | uniq -d` before walking.
- `checks/lib/labwalk.mjs` derives each hint's test value from `Math.abs(x - V) < tol` (or simple `x === / x < / x >` forms); a
  `x >= a && x <= b` hint throws "cannot derive hint value". Write range hints as `Math.abs(x - mid) < half`.
- With six clips on a page, Chrome's 6 connections per host stay busy streaming them, so the next page in the same tab hadn't loaded
  after 5 s (the video check found 0 lab videos). `part1-01-money-video.mjs` now goes to about:blank and waits for readyState complete.
- `quarto render <page>` while the preview server runs failed twice with NotFound on `site_libs/…`: just render again and check
  "Output created" and the new text in `_site`.

## Added 2026-12-18 (1.1 s7)
- With 8 clips on a page, the video check's 7th clip sometimes "played 0" (Chrome's 6 connections per host still held by tested clips).
  `part1-01-money-video.mjs` now empties each clip's `src` after testing it. Real pages are fine: `preload="metadata"`.
- A server left on 4410 by an earlier session makes `serve.mjs 4410` exit with EADDRINUSE; check what it serves (curl a new page) before using it.
- `quarto render` of the note while preview runs failed once with "readfile … .html NotFound": just render again.

## Added 2026-12-18 (1.2 s3)
- `checks/part1-lab.mjs` has a `SLIDER` map keyed by gate id (wrong values stay locked, right value unlocks): every new `sliderGate` needs an entry
  there, or the walker cannot pass that screen.
- Labels for rising lines in manim: `next_to(point, UP)` puts the label's right end over the line; use `UL` with a point a little right of the label
  (the line is then below the whole label). Check the lowest-quality frames (`-ql --fps 15`, ~1 min) for overlaps before the 1080p render; cue
  errors (`word not in line`) also show up there.
- `quarto render <lab page>` while preview runs failed once with NotFound on `site_libs/quarto-ojs/quarto-ojs.css`: render again.

## Added 2026-12-19 (1.3 s1)
- The note checkers' "cut" test (`scrollWidth > clientWidth` on `mjx-container[display]`) missed a wide fraction at 390 px that ran past
  the main column without overflowing its own box. `part1-03-granger-note.mjs` also compares each `mjx-math`'s right edge with `main`'s.
- Manim `Scene.remove()` (and the remover of `FadeOut`) on a submobject of a `VGroup` that is on screen splits the group
  (`restructure_mobjects`): later `tb.put(...)` into that group no longer shows. After such a removal, `self.add()` the new cells explicitly.
- Kokoro clip text: Helvetica Neue has no ₜ or ₖ glyphs (they render as boxes in `Text`); ₀–₉ are fine. Use `MathTex` or words ("m at t − 1").

## Added 2026-12-20 (1.3 s4)
- zsh does not word-split unquoted variables: `for cfg in "1280 full dot" …; do set -- $cfg` passes one argument, and the lab walker dies with
  "width: null". Write the four walker calls out (or use `${=cfg}`).
- Two check runs writing the same `checks/out-*.txt` (a background job still running plus a new one) interleave and give a false "3 FAILED"
  or a truncated log. Check `pgrep -fl part1-` before rerunning.
- Wide tables (5+ columns with formulas in headers) are cut at 390 px. Keep headers short (`ex.`, `fall`, `s²`) and put the formulas in the
  small note under the table; split a 7-column worked table into values + products.

## Added 2026-12-23 (1.4 s5)
- Plot `tickY` / `tickX` make the other axis a band scale: with a numeric `domain` the whole chart renders empty, with no error. Use `ruleY` with
  `x1`/`x2`. Widget checks must count visible marks (bars, dots), not just `svg path`: axes alone passed the old test.
- `checks/lib/cdp.mjs` now lets Chrome pick a free debug port, waits until the page is ready, and kills its Chrome when a script throws. The note
  checker takes a shard argument (`i/n`): run `0/5` … `4/5` in parallel. More than about 6 headless Chromes at once gives false failures.
- In a note's `{ojs}` cell `width` can be 0 for a moment while the page loads: `Math.min(600, width)` then gives "negative width" console errors, not on every
  load. Use `Math.max(300, Math.min(600, width))`. The lecture check caught it; the note check had passed.

## Added 2026-12-24 (1.5 s1)
- In mobile emulation Chrome widens `innerWidth` to fit overflowing content, so `scrollWidth > innerWidth` never fires on a phone. Compare with the
  width you set (390). index, glossary and formulas had overflowed unnoticed; they now carry a phone-only style block. `cdp.mjs` `launch` ignores
  width: call `page.viewport(w, h)`.
- zsh expands `?` in an unquoted URL (`05-var.html?all`): quote it.

## Added 2026-12-24 (1.5 s3)
- Every page loads Google Fonts: when that host times out, the lecture check reports "FAIL … console=2" (ERR_TIMED_OUT). Rerun before believing it.
- Note checker: test all five typed values of a `.numq` in one page load, right and wrong alternating (a stale verdict then fails). One reload per value took most of the run time.

## Added 2026-12-24 (1.5 s4)
- Clips: `until("word", n)` silently does nothing when the n-th match comes before the current time or is a different sentence ("four's" does not count
  as "four"). After a render, list each cue with its neighbouring words and time and look for cues that go backwards or sit in the wrong phrase; frames alone
  hardly show it.
- `np.arange` axis labels can print "5e-16" for 0: round before formatting.
- A numbered equation at 390 px has about 40 px less room than an unnumbered one: break it earlier.
- `checks/lib/links.mjs` hung for minutes on one outside host that never answered. It now gives up after 15 s (one retry, then "bad") and fetches 8 at a time.

## Added 2026-12-25 (1.6 s2)
- `checks/lib/cueaudit.py` dry-runs a clip in about 35 s and lists every cue with its neighbouring words and "LATE" if it is already past. Run it with the first draft frames.
- `checks/lib/par.mjs` runs a list of checks with at most 6 browsers at once (note shards, lab configs, lecture, clipped: about 2 minutes in all).
- Undefined TeX commands (`\phiV` after removing a thin space) show in red but are not `mjx-merror`, so the checkers pass: look at the page.
- A paragraph that starts with "(2) …" becomes a numbered list in pandoc. Start it with words.
- Lab choice labels are plain text for the walker too: `Σ<sub>e</sub>` in a label breaks the option lookup. Use Unicode (Σₑ, Σᵤ).

## Added 2026-12-25 (1.6 s3)
- `Inputs.radio` with array values and `value: [..]` leaves nothing ticked (arrays are compared by identity). Use string keys and look the numbers up.
- `checks/lib/serve.mjs` run from the repo root needs the folder: `node checks/lib/serve.mjs 4410 site/_site`.
- A one-off script that uses `cdp.mjs` must end with `await page.close(); process.exit(0)`, or it hangs until the command times out.
- `cueaudit.py` runs through manim, not python (see its header), and needs `AUD=`.
- Mermaid on phones: boxes `("…")` instead of diamonds, about 20 characters per line, and `%%{init: {"flowchart": {"nodeSpacing": 18, "padding": 9}}}%%` keep a chart readable at 390 px. Dark-mode arrows and yes/no labels are set in `styles.css`.

## Added 2026-12-25 (1.6 s4)
- Tables at 390 px: five columns fit only with short headers and row labels ("likel.", "post.", "var.", "prec."; explain them in the small note). Six do not fit.
- `checks/lib/sheet.mjs` takes pictures of one lab lesson, or of a note from a given heading to the end, in about 20 s.
- `|` inside math in a markdown table splits the cell: write `\mid`.

## Added 2026-12-25 (1.7 s1)
- **Manim chunks in parallel** (`-n a,b` in several processes, then one assembling run from the cache) cut a render to under a minute, but the chunks
  collide while writing the shared `texts/` and `Tex/` caches (ParseError, FileNotFoundError in chunk logs). Fill the caches with a draft first and copy them to
  the HD media folder. Judge success by the assembling run's exit code and the final duration, not by the chunk logs.
- **Display math at 390 px:** `\\text{…}` labels in front of a fraction overflow quickly. Put the words in the sentence before, only the sum in the equation.

## Added 2026-12-25 (1.7 s2)
- `quarto render` of one page can fail with `NotFound … site_libs/…` when the running preview renders the same page at that moment. Render again after a few
  seconds and look for `ERROR` in the output before starting checks: a check on a half-written `_site` fails (or crashes) for no real reason.
- `checks/part1-lab.mjs` takes a shard as its last argument (`… <base> i/n`): screens are split, earlier gates unlocked. Four walks × 3 shards of a 49-screen lab: 90 s.
- BSD `sed` has no `\b`: use `perl -pi -e`.
- `pickSet` gates with one correct row, or with all rows on one source line, are now handled by the lab walker.
- Equations at 390 px: one `=` per line in `aligned`, with `\\[4pt]` between lines that hold fractions. Lab tables: five columns only with one-word headers.
- A numbered equation (`{#eq-…}`) loses about 60 px to its number, so at 390 px a multi-line `aligned` that fits without a number sticks out with one. Put the sums in an unnumbered display and number only the result.
- `clipped.mjs` lists cut equations in a lab but not a table wider than its card: look at the 390 px sheet for tables. `par.mjs` output: read the whole `clip` log, not only its last line ("done … errors 0" also appears when something is cut).
- Manim: the pointer box (`self.point`) lies under filled shapes that are added after it (it shines through at 90% opacity and looks faint). Give the bars `set_z_index(-1)`. (2026-12-25)
- `sheet.mjs note` on a cold browser can shoot the page before MathJax and OJS have run (raw `\[ … \]`, empty widgets): run it again, not next to five other browsers. (2026-12-25)

## Added 2026-12-25 (1.8 s1 review)
- Mermaid inside a `.step` that is hidden with `display: none` draws "Syntax error" (it cannot measure text). `styles.css` lays such steps out unseen instead.
  Checks that open a note with `?all` cannot see this: also load a note with a chart without `?all`, click Continue to the chart and look for the chart.
  `node checks/lib/hidden-chart.mjs <base> <slug> <width>` does this.

## Added 2026-12-26 (1.8 s3)
- **`var(--lab-ink)` exists only in `lab.css`.** In a note chart it is undefined, so the line is not drawn at all (zero lines, the exact-posterior ticks).
  In notes use `stroke: "currentColor"` and `color: "var(--bs-body-color)"`. The notes 1.1–1.7 still have it on their zero lines.
- Manim charts: a frame is 14.2 units wide (±7.1). Keep axis labels right of −6.7 and text left of 6.7, and look at the frames for cut words.

## Added 2026-12-26 (1.9 s1)
- **`randn(u)` returns a generator, not a number.** Write `const draw = randn(rng(seed))` and call `draw()`; `() => randn(u)` fills the data with functions and every slope is NaN.
  Checkers miss it: `Math.abs(NaN - x) > 1e-9` is false, and a widget showing "NaN" equals the helper's "NaN". Test `Number.isFinite` first.
  `clipped.mjs` now reports NaN / undefined / Infinity on any lab screen.
- `cueaudit.py`: `AUD` is its **output** file. Pointing it at `manim/_build/audio/<Scene>.json` destroys the cue sheet (get it back with a draft render).
- At 390 px a numbered equation has room for about 26 characters: the number takes the rest. Break it with `aligned`. Five-column tables need short headers ("no.", "yield").

## Added 2026-12-26 (1.9 s2)
- Manim: `set_opacity` on an open path (a curve) also fills it. Use `set_stroke(opacity=…)` to dim a line.
- A 4-minute HD clip renders in one go in about 40 s once the draft has filled the cache. Do not split it into parallel chunks: they collide in the shared cache.
- A single frame can show a pointer box off its text: that is the fade between two boxes. Look at the frames around it before changing the scene.

## Added 2026-12-26 (1.9 s3)
- Stars in Markdown tables and lists (`3.0*`, `2.6**`) must be escaped (`3.0\*`), or they turn into italics and swallow text.
- No long `\text{…}` labels inside display math: at 390 px they overflow. Put the names in the sentence before and keep only the sums.
- `checks/lib/par.mjs` does not create its output folder: `mkdir -p` it first.
- Do not write he/she for the author of a study unless a source says so: write "the study".

## Added 2026-12-27 (1.10 s2)
- `checks/part1-lab.mjs` looks gates up by name in `SLIDER` first: a new gate of another kind must not reuse a name listed there (`g2-answer` did).
- Compare a displayed rounded number with a tolerance (0.005 + 1e-9), not as a string: ties such as 0.225 round differently in JS and in the checker.
- A pooled-sample example must take its standard error from the same story as its slope (here se = 1/√n fits the d₀ economy; 0.75/√n did not).
- `clipped.mjs` exits 0 even when it lists a cut table: read its log, do not count FAIL lines.
- A preview server that has run for a day can answer "Quarto Render Error" (empty message) for every page although `quarto render` works: restart it.
- A graph on a slide can be vector: `pdftocairo -svg` gives the coordinates of every dot, so real data can be read off it (say so in the caption).
- `quarto render` of the whole site while preview runs failed with a rename error and left `.html` files and `site_libs` next to the sources. Render in a copy instead: rsync `site/` (without `_site`) to the scratchpad, render and check there, then copy its `_site` back. 45 s, no race.
- Lab hint tests must be one simple `Math.abs(x − V) < tol`: the walker cannot derive a value from nested `Math.abs(Math.abs(x) − V)`.
- `checks/lib/cuestatic.py manim/tNN.py Scene` finds missing or out-of-order cue words in a second, before any render.

## Added 2026-12-28 (2.1 s2 review)
- Manim: a group whose parts were faded in one by one is not itself on screen, so `clear_but(group)` fades it out. `self.add(group)` after the last part.
- When a first-order condition is multiplied through (a ½ cancelled), read it in words before cancelling: "what one more cup adds" is only true with the ½.

## Added 2026-12-28 (2.1 s3)
- `cat > file` without a heredoc in a tool command waits for input for ever: the call hangs until its time limit.
- At 390 px a table with a formula column plus five number columns is cut: five columns in all, with one-word headers.
- An `aligned` equation whose last line is short but whose first line is long still sticks out when numbered: number only the last line, in a display of its own.
- Maths glyphs cut in half in a phone screenshot (φ, P, θ) can mean that the MathJax fonts were still loading: wait for `document.fonts.status === "loaded"` plus 3 s and shoot again before calling it a defect.

## Added 2026-12-28 (preview "Quarto Render Error" on every page)
- `quarto preview` re-renders each saved source by itself. If a scratch `_site` is copied into `site/_site` while it does so, that render can stop half-way
  (last log line `[1/2] glossary.qmd`), and from then on the server answers every page with "Quarto Render Error" (HTTP 200, about 750 bytes). Likely cause, seen
  twice; a save alone re-renders fine. Cure: restart the preview. After copying a build, test for the text "Quarto Render Error", not for the status code.

## Added 2026-12-28 (2.2 s1)
- `Inputs.button` got Bootstrap's dark grey background with dark text in the light theme (no console error; seen only on a screenshot). `styles.css` now styles
  `.widget form button`. Look at every new kind of control in light **and** dark.
- Clip: do not slice one `Text` at a comma to box its halves; the box pads over the neighbour glyph. Use two `Text`s with a gap (`arrange(RIGHT, buff=.7)`).
- A numbered display at 390 px holds about `P_t = (1−ω)(p* + ωp*₋₁`; break longer ones with `aligned`, second line starting under the right-hand side, not under the bracket.

## Added 2026-12-29 (2.2 s3)
- The note and the lab each have their **own** `import {…} from "../../js/helpers.js"`. A new helper added to the lab's import only leaves the note's widget dead:
  about 3 OJS errors per page, and every note, lecture and video check fails at once. When many checks fail together, look at the console errors first.

## Added 2026-12-29 (2.3 s1)
- A long formula with a sum at 390 px: start **every** line of `aligned` with `&` at the left edge and indent the next lines with `\quad`. Aligning them behind
  `\sum … \Bigg[` pushes them past the edge. About 26 characters fit next to an equation number.
- `checks/lib/par.mjs` crashes (ENOENT) if its log folder does not exist: `mkdir -p` it first.
- Loading several new pages at once in the preview can answer "Quarto Render Error" once: ask again after a few seconds before restarting anything.

## Added 2026-12-29 (2.3 s1 review)
- Saving several sources at once left the running preview on "Quarto Render Error" for every page. `touch` brought one page back for a moment, the others stayed broken: only a restart cures it. Test several pages, one after the other, before calling it cured.

## Added 2026-12-29 (2.3 s2)
- Plot `inset: 12` on `barY` also cuts 12 px off the top and the bottom: the bar floats above zero and misses its value. Use `insetLeft` / `insetRight`. Checkers that count bars pass;
  the note checker now compares drawn heights with the values.
- `$P = €10$` sets a gap between € and 10: close the math before the euro sign (`$P =$ €10`).
- `W.textContent` of a widget contains the OJS source too: test for a word with `innerText`.
- Widget checkers: after moving a slider wait until the widget's text or drawing changes, not a fixed 25 ms. Under load the reading was still the previous setting's (looks like a wrong formula).
- `clipped.mjs` counts lab screens: on a note it prints "done 0", which is no check. `links.mjs` takes `<port> <page> …`; anything else gives "0 links checked".

## Added 2026-12-29 (2.3 s2 review)
- Re-rendering a narrated clip has three steps: manim, `narrate.py`, `remux.py`. Without the middle one the clip is silent, and frames, length and cue audit all look right; only the video check (`"audio":0`) shows it.

## Added 2026-12-30 (2.4 s2)
- A `dataTable` that shows the same words as the `pickSet` under it takes the lab walker's clicks, and the walk fails there. Leave the table out.
- `checks/lib/sheet.mjs` can crash on a busy machine ("quartoToggleColorScheme is not a function"): the page was not ready. Run that job again alone.
- The page numbers its own equations, so "equation (12)" of a slide can clash with Equation 12 of the page. Write "equation (12) of the slides".

## Added 2026-12-30 (2.4 s3)
- Two `TransformFromCopy` into the same target in one `play` make the target vanish afterwards. Transform one joined slice into it instead.
- Plot ticks on a year axis print "1.0, 2.0" when `ticks` is a list: add `tickFormat: d => String(d)`.
- The poster time must be after the last box has settled; look at the poster itself, not only at the frame sheets.
- The note checker of a long page needs 12 shards, not 6 (6 took over two minutes).

## Added 2026-12-30 (2.5 s1)
- The text layer of `walsh.pdf` drops tildes: κ̃ (his name for the slides' k̃) and κ (slope on the output gap) both read "κ". Look at the page image (`pdftoppm`) before saying which letter he uses.
- `dataTable(columns, rows)` in `labkit.js` takes two arguments, not an object.
- Saving several pages at once again left the preview on "Quarto Render Error". `touch` on one source at a time (10 s apart) brings those pages back; the untouched ones need a restart.
- An underbrace over each factor of a product makes an equation too wide at 390 px. Put the numbers into a table column instead.

## Added 2026-12-31 (2.5 s2)
- **Disk space:** a copy of `site/` plus its `_site` is 2 GB. Copy with `cp -Rc` (APFS clone, almost no space), render only the changed pages in it, and delete the copy at the end. Full copies left in old session scratchpads filled the disk (ENOSPC stops every command).
- A one-column `pickSet` table does not wrap: rows of more than about 34 characters are cut at 390 px (only `clipped.mjs` sees it, the lab walker passes).
- A numbered equation with a fraction and a big sum is too wide at 390 px even below 26 characters: split it with `aligned`.
- Equations in a table cell break into four lines at 390 px. Put them on their own display lines.
- In a 15 fps draft the picture runs up to 2 s behind the cue times after 370 animations; judge the end of a step only in the 30 fps render.

## Added 2026-12-31 (2.5 s3)
- A numbered `aligned` whose second line is `&\quad − …` still sticks out by 3 px when the first line is `x_t &= …`. Start the first line with `&x_t = …`, as in 3.8.
- A six-column table fits at 390 px only inside `::: {.tight}` and with an empty first header ("A" to "D" explained below the table).
- The clip's file length (ffprobe) decides the time in the text: write the length only after the HD render.
- The full check list (12 note shards, 12 lab jobs, lecture, clipped, …) takes about 10 minutes with 6 browsers: start it with `run_in_background`.
- `checks/part1-lab.mjs` exits at once (exit 1, 0 s) if `PART=02-new-keynesian` is not exported in the shell that runs `par.mjs`: count the "checks, 0 failed" lines, not only the FAIL lines.
- In a widget, `querySelector("button")` is the hidden code button of a cell; pick an `Inputs.button` by its text.
- Lecture check: load the note once per width and theme and shoot every section from that load (`part2-06-one-or-many-lecture.mjs`); one load per section took 100 s.
- A pandoc cite with two places in one book is `[@key, ch. 8, p. 332 and ch. 2, p. 91]`; with a semicolon it prints as "[Walsh (2017), …]".

## Added 2026-12-31 (2.6 s2)
- A label that starts at x = 3.05 in a clip leaves only 4 units: 27 pt text of 22 characters touches the frame edge. Look at the right edge of the frame sheet, not only at overlaps.
- `ffmpeg … ebur128` prints a line every 0.1 s: use `ebur128=peak=true:framelog=quiet`, or pipe through `tail -12`.
- Numbered fraction with two terms on top (κ(δ_π − 1) + (1 − β)δ_x over σβ) is too wide at 390 px: write it as two fractions on two `aligned` lines.
- Before writing "it grows every quarter" about an unstable path, run it for 30 quarters: with complex roots (δ = 1.5) the first four rows only rise, then the path turns.
- OJS chart data: `{r, ...nkFade(…)}` silently replaces `r` (persistence on the axis) by the helper's `r` (real rate). Name the axis variable `rho`, spread first. Only the checker that reads the drawn line saw it, the number line was right. (2026-12-31)
- Clip: do not put `clear_but(E)` and `Transform(E, …)` into one `play`: nothing is removed and the old labels stay under the new ones. The cue audit does not see it, only the frames do.

## Added 2026-12-31 (2.7 s2)
- A numbered equation with two sums, or with one sum over a bracket of two terms, is too wide at 390 px. Use two `aligned` lines, or give the bracket its own letter. `\!` and `\tfrac` do not save enough.
- `quarto render` in `site/` can fail with NotFound (utime in `.quarto/_freeze`) while the preview is running: render in a scratch copy of the site and check there.

## Added 2026-12-31 (2.7 s3)
- `clickOrder` needs `items: [{label, why, hint}]` and a separate `order: [labels]`. Plain strings give buttons that say "undefined" and a gate that never opens; every later screen then fails too, so read the first FAIL line only.
- In zsh `for f in ${@:-a b c}` is one word, not three: run helper scripts with `bash`.
- A clip whose first step tells the puzzle's answer gives the Predict away: leave the answer open in step 1, and take the poster from its end.
- `sheet.mjs` shows a table that is 2 px too wide; `clipped.mjs` does not. Four columns with two-word headers are too wide for a lab card at 390 px.
- Two clips on one page can have the same length: find a transcript by its file name (`t27-money.mp4`), not by "Narrated clip (5:35)".

## Added 2026-12-31 (2.7 s4)
- After `TransformFromCopy` between two `MathTex` with different numbers of parts, manim puts empty parts into the target, so `eq[2]` then points at another part (the box sat on "="). Start the next step with a fresh copy of the equation.
- `grep -r --include=*.qmd` fails in zsh ("no matches found"): quote the pattern.
- `hidden-chart.mjs` works for Part 2 with `PART=02-new-keynesian` exported.

## Added 2026-12-31 (3.1 s1)
- A label placed beside a formula in a clip needs the formula's real half-width: `R(W/P)/A` at size 70 reaches ±2.7, so labels start at ±3.5.
- `sheet.mjs note` takes a CSS selector (`"#stage"`), not a bare id.
- The whole site renders in about 90 s in an APFS clone, so a sidebar change can be checked on every page.

## Added 2027-01-01 (3.1 s2)
- A bar chart with a fixed axis: compute the largest sum over all slider corners first (σ 0.5, η 0 gave 14 on a ±10 axis). A checker that compares bar *ratios* does not see bars that leave the frame: also check x and width against the svg.
- `\left[ … \right]` inline cannot break, so a long bracket sticks out of a takeaways box at 390 px, and the page-overflow check does not see it. Compare each `mjx-container` with its box, with folded answers opened.
- The exit code of the checkers is 0 even when something failed: read the last line of every log.

## Added 2027-01-01 (3.1 s3 review)
- In zsh `rm -f dir/*` with an empty folder is an error ("no matches found") that skips the rest of the line, so variables set after it stay empty and the checks run against nothing. Look at the job file before reading the results.

## Added 2027-01-01 (3.2 s1)
- A condition in words behind an equation, `\quad (\text{loan town only})`, pushes the whole page sideways at 390 px. Put the words under the term with `\underbrace`. A table with six columns overflows too: turn it round (parts as rows, towns as columns).
