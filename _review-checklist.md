# Review checklist

How to run an independent review of a built piece (note, lab, quiz or
clip). Not part of the website: Quarto skips files whose names start
with `_`.

## When this runs

The user says one of:

- **"review <piece>"** — full review (Pass A + Pass B) of that piece.
- **"review next"** — take the next piece still showing `—` in the
  "Reviewed by" column of `_build-log.md`, in the Order below.
- **"pedagogy review <piece>"** — Pass B only (read it as a beginner).

## Two-tier review (rule, 2026-12-14; overrides the "fix in the same pass" parts below)

1. **Tier 1, Sonnet (first reviewer):** run as a subagent with model `sonnet`. It runs Pass A and Pass B, but it may **fix only what it
   can prove**, with the proof written down:
   - a number it recomputed (Python) that disagrees with the page;
   - a quote or page cite that does not match the PDF text (`pdftotext`, printed page checked);
   - a broken link, or a `checks/` script that fails (proof: the check passes after the fix);
   - a plain typo or formatting slip with no change of meaning;
   - notation that contradicts the same page or the topic's other pieces.
   One commit per fix, message `Review: <what> (evidence: <how proven>)`, so any fix can be reverted alone. Never pedagogy rewrites,
   new content, or judgment calls.
2. **Everything else is logged, not fixed:** suspicions, doubts about a claim or a book reading, unclear steps, pedagogy, ordering,
   cognitive load, anything not provable. One entry per issue in `_review-log.md` (format in that file), status `open`.
3. **Tier 2, the main model (Opus 5.5 or a later, better model):** reads every `open` entry, checks it against the sources, and sets
   it to `fixed` (with commit), `rejected` (with reason) or `ask user`. It also spot-checks Tier 1's `Review:` commits (each fix's
   evidence still holds) and reverts any that are wrong. Tier 2 may fix pedagogy (rule 2026-11-21 applies to it).
4. **Recording:** the `_build-log.md` row gets "Reviewed by: Sonnet (tier 1, commit) + <main model> (tier 2, commit)" and a short
   "Issues found". Tier 1 and Tier 2 are separate commits.

5. **Independence of each tier** (rule, 2026-12-14):
   - Tier 1 runs as a subagent, which starts without the conversation. Its brief names only the piece and points to this checklist
     for scope and method; it does not list what to look for (that would steer it).
   - **Tier 2 runs in a session that did not build the piece** (a fresh session), so it judges each log entry on the files, the log
     and the sources alone, without the builder's reasoning. The building session never resolves its own piece's log.

6. **Automatic after every build** (rule, 2026-12-14): when a build (a mini topic, or any added piece such as a clip) passes its own
   checks and is committed, the building session, without asking, (a) launches Tier 1 as a background Sonnet subagent with a brief
   that names only the piece and points here; (b) when Tier 1 reports, verifies its commits landed and puts up Tier 2 as a fresh-session card
   (`start_session` "own_initiative", context "fresh", same checkout) with a brief naming the piece, Tier 1's commits and the open
   log entries. The app refuses to *start* a session on a turn triggered by a subagent's report, so Tier 2 needs one click on the
   card (or the user saying "start it"); everything else is automatic; (c) does not edit the piece's files while either tier runs;
   (d) when Tier 2 reports, checks its commits and gives the user one report: build, Tier 1 fixes, Tier 2 decisions, any `ask user`.
   The next mini topic starts only after this.

The user can also start it by hand with "review <piece>" / "review next". In a session that did not build the piece, the main model launches Tier 1,
waits for it, then does Tier 2. In the building session, only Tier 1 runs; Tier 2 is handed to a fresh session.

## Independence

A review is a *separate pass* from the build; the build's own
double-check does not count as a review. Prefer a model different from
the builder (the build log's "Built by" column), and record which model
reviewed. A review only verifies and fixes defects — it does not add
content or features. Anything bigger is a new build, proposed
separately.

## Order (for "review next")

Topic by topic (rule, 2026-11-20): finish every unreviewed piece of one
topic before moving to another topic. A topic is one note and everything
built for it: note, lab, quiz and clips (a clip belongs to the topic whose
lab and note embed it).

1. **Which topic:** first, a topic that is partly reviewed (finish it).
   Then the next topic with an unreviewed piece, in the order of
   `_build-log.md`: books in the order of its sections, topics within a
   book by their first row.
2. **Within the topic:** note → lab → quiz → clips (build order; the note
   is the source of truth, so it is checked first). Pieces already
   reviewed are skipped.
3. A row that covers several topics (e.g. clips for 3a and 3b) is split
   by topic: review its part with each topic, and fill the row once all
   parts are done.

## Pass A — correctness and coherence

Run it; fix objective defects in the same pass.

1. Find the piece's files and its `checks/` scripts. Reuse the scripts;
   do not rewrite them.
2. Recompute every number (text, tables, figures, solutions) against the
   source, in Python. Verify every quote and page cite against the PDF.
3. Run the kept `checks/` scripts at 1280 and 390 px, dot and comma
   decimals: 0 failed, 0 OJS / math / console errors.
4. Quizzes (decks are no longer built, 2026-11-22): test every answer box
   and choice key, the navigator (jump to any question, answered/right
   marks) and the score screen; skip if the topic has no quiz.
5. Coherence across the topic's lab, note and quiz:
   - same notation, terms and numbers (and the book's);
   - nothing used before it is taught; prerequisites linked;
   - no screen, clip or hint gives away a later question's answer;
   - **every predict question sits above the answer it reveals**;
   - lab recaps, note key takeaways and quiz agree;
   - "Next" / "Coming next" pointers and reading order are right.
6. Every link and cross-reference resolves. View every figure and every
   dense screen at desktop and phone width (and dark mode for labs).
7. Fix objective defects in the same pass, then re-run the check that
   found them to prove the fix. A fix is proven by a passing check, not
   by eye.

## Pass B — pedagogy and judgment

Read the piece end to end as the beginner the user is, and look for:

- **labs: every screen stands on its own** (`_lab-rules.md`, rule 2026-11-22):
  the screen shows the table, formula and earlier numbers its task
  needs; teaches the idea (terms and symbols defined there) before
  asking; ends with one task that says exactly what to do; hints use the
  screen's own numbers. Go screen by screen; fix any screen that relies
  on an earlier screen, a clip or the note, or has no task;
- steps that are unclear or skip a justification;
- any term or tool used before it is defined;
- cognitive load too high for one screen / slide / section;
- a clearer ordering, or a weak example that could be stronger.

Decide and fix them in the same pass (rule, 2026-11-21: the user put the
reviewer in charge of pedagogy). Re-run the checks the change touches,
list each change in the build log's "Issues found" cell, and say in the
report what was changed and why. Still don't add new content or
features: that is a new build, proposed separately.

## Recording and commits

- Fill the piece's row in `_build-log.md`: "Reviewed by" (model +
  commit) and "Issues found in review" (short, factual; "none" if none).
- Commit the review separately from any build, message starting
  `Review:`. Local `WIP:` checkpoints are allowed, never pushed.
- Do not push or publish unless the user asks.

## Report at the end

Say what was compared and fixed; what was checked, with what result and
how many checks; and anything that could not be checked, with the reason.

## Re-review

A review covers the version it ran on. If a piece is later changed
(rebuilt or edited), its old review no longer applies: re-review it and
update its `_build-log.md` row. Untouched pieces stay reviewed.
