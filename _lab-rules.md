# Lab rules

Adapted from tidylearning (2026-11-29). Read before building or reviewing a lab.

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
- **Every lab screen stands on its own:** it shows everything the task needs (the formula, the small table of values,
  earlier numbers restated: "earlier: θ = 0.5"), teaches the idea before asking, and defines each new symbol where it
  first appears. No screen is reading-only except the recap. Hints and "Show me" use the screen's own numbers and
  name the step that went wrong.
- Typed answers accept dot and comma decimals (`answer-box.js` `parseAnswer`). Keep answers below 1,000.
- Test with the headless-Chrome walker (`checks/lib/labwalk.mjs`, `cdp.mjs`): every gate, every hint, Show me,
  Back, tabs, Hide menu/Full screen, at 1280 and 390 px, light and dark. Look for cut tables and formulas with `clipped.mjs`.
  Screenshot every screen with `labshots.mjs`.
