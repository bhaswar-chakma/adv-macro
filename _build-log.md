# Build log

One row per piece built (note, lab, clip). "Reviewed by" and "Issues found" are filled in by a later, separate review
(`_review-checklist.md`); the build's own double-check doesn't count.

## Sérgio · Part 1: Empirical evidence

| Date | Piece | Format | Built by | Commit | Reviewed by | Issues found in review |
|---|---|---|---|---|---|---|
| 2026-11-29 | 1.1–1.10 (10 pages) + toolkit (3) + glossary + formulas | note | Claude Opus 5.5 | see git log | — | — |
| 2026-11-29 | VarShock, ShockMixing (720p, before the clip rules) | clip | Claude Opus 5.5 | see git log | — | replaced by the Full HD versions below |
| 2026-11-29 | Labs 1.1–1.9 (108 screens) | lab | Claude Opus 5.5 | 9710c7d | — | — |
| 2026-11-29 | var-shock, shock-mixing (Full HD, step captions, posters) | clip | Claude Opus 5.5 | 9710c7d | — | — |
| 2026-11-30 | 1.3 depth pilot: note (12 steps) + lab (36 screens) | note+lab | Claude Opus 5.5 | bbc13e6 | — | rewrite under the new rules |
| 2026-11-30 | 1.1 depth rewrite: note (12 steps) + lab (34 screens) | note+lab | Claude Opus 5.5 | bc31970 | — | rollout #1 |
| 2026-11-30 | 1.2 depth rewrite: note (14 steps) + lab (38 screens) | note+lab | Claude Opus 5.5 | 734af6d | — | rollout #2 |

Pushed (bbc13e6, the WIP commits squashed) and published the 1.3 depth pilot (note + lab).

Pushed (bc31970, the WIP commits squashed) and published the 1.1 depth rewrite (note + lab).
| 2026-11-30 | 1.1 narrated clip mv-growth (7 steps, 55 s) + lab Watch screen | clip | Claude Opus 5.5 | 734af6d | — | audio trial |
| 2026-12-14 | 1.1 redo s1: clip C1 t11-measuring (11 steps, 2:35, §2) + lab Watch screen + lecture page; Quarto cites in note/lab | clip+lecture | Claude Opus 5.5 | 4edd70b | — | first clip under the synced rules |
| 2026-12-14 | 1.1 §2 basics pass: Chugh Basics boxes (note), +5 lab screens (lesson 1 split, 42 screens), clip C1 steps 6–7 re-voiced (2:39) | note+lab+clip | Claude Opus 5.5 | 9d10bd3 | — | new basics-first rule |
| 2026-12-14 | 1.1 §2 Mankiw pass (CPI vs deflator box, chain-weighting, lab screen g1-cpi, 43 screens); removed topics 1.2–1.10 to start from scratch | note+lab | Claude Opus 5.5 | ffb2c04 | — | user: start from scratch |
