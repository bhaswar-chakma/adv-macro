# Lab rules

Adapted from tidylearning (2026-11-29); synced with all its lab rules 2026-12-14. Read before building or reviewing a lab.

## Formats per topic

- Each lecture section ("topic", e.g. 1.6 Identification) gets a **note** (the reference page:
  full derivations, tables, cites, step-reveal sections, mcq/numq checks) and a **lab**
  (Brilliant-style, one screen at a time). Study order: **lab → note**.
- Note: `site/sergio/NN-part/NN-topic.qmd`. Lab: `site/sergio/NN-part/lab/NN-topic.qmd`
  (the `lab/` subfolder keeps it out of the sidebar; the note links to it at the top
  and the part's hub table lists both).
- Build order: note first (the source of truth: numbers, notation and cites checked against the slides/books),
  then the lab built from the verified note, then any clip.

## Lab pages

- **Comprehensive:** a lab covers every section of its note (each idea, method and worked result), not just
  the core. The lab plan lists the note's sections and the screens that cover each one.
- **Mechanics** (`site/lab.js`, `site/lab.css`, reused, never copied):
  - Front matter: `toc: false`, `code-copy: false`, `css: ../../../lab.css`, `execute: echo: false`.
  - First OJS cells: `import {initLab, choice, numberBox, unlock, labFrame, pointerData, showMe, feedback, sortItems, clickOrder, dataTable, pickSet} from "../../../lab.js"`,
    then `initLab(document.getElementById("lab"))`.
  - Wrap the screens in `::::::::: {#lab}`. Each screen is `:::: {.screen lesson="1" ltitle="…" gate="g1-x"}` with a `### Title`.
  - 1–3 sentences plus one task per screen, with the task line in `[…]{.task}`. Continue unlocks only when the task is done
    (`unlock(gate)`). Predictions unlock on any answer (`{anyUnlocks: true}`).
  - Tasks: drag on the figure itself (`labFrame` + `pointerData`), press-and-watch, `choice`, `numberBox`,
    `sortItems`, `clickOrder`, `pickSet`.
  - **Every wrong answer gets a hint aimed at that mistake.** "Show me" appears after two wrong tries (`explain`).
  - Text revealed only after success goes in `::: {.after}`. Each lesson ends with a recap screen (`.lab-recap` list).
  - Hide-menu and Full-screen buttons come with `lab.js`.
- **Every lab screen stands on its own** (tidylearning rule 2026-11-22). Each teaching screen does two things: (1) it shows
  everything the task needs, right there; (2) it asks the learner to do something with it. The learner never has to scroll back,
  remember an earlier screen or open the note.
  - **Show the inputs on the screen:** the small table of values (with the computed column if relevant), the formula or rule being
    used, and the numbers from earlier screens that this task builds on, restated ("earlier: θ = 0.5"). A clip, figure or
    "see lesson 2" never replaces this.
  - **Teach it before asking it:** the screen (or one earlier in the same lesson, restated here) explains the idea and why it holds;
    any new term or symbol is defined on the screen where it first appears, the symbol next to its meaning in words
    (Δln Mₜ, "the money growth rate").
  - **Then one task:** every teaching screen ends with one action in `[…]{.task}` (drag, click, choose, type, sort, watch-and-answer)
    that says exactly what to do or type. No screen is reading-only except the recap. Never "compute X, then compare with Y" when the
    box takes one number; the comparison goes in the feedback.
  - **Feedback stands on its own too:** hints and "Show me" use the numbers on the screen and name the step that went wrong.
- Figures in labs are still numbered, captioned and referenced; citations as in notes.
- Typed answers accept dot and comma decimals (`answer-box.js` `parseAnswer`). Keep answers below 1,000.
- Test with the headless-Chrome walker (`checks/lib/labwalk.mjs`, `cdp.mjs`): every gate, every hint, Show me,
  Back, tabs, Hide menu/Full screen, at 1280 and 390 px, light and dark. Look for cut tables and formulas with `clipped.mjs`.
  Screenshot every screen with `labshots.mjs`.
