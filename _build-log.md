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
| 2026-12-14 | 1.1 redo s1: clip C1 t11-measuring (11 steps, 2:35, §2) + lab Watch screen + lecture page; Quarto cites in note/lab | clip+lecture | Claude Opus 5.5 | 4d03247 | Sonnet (tier 1, 0e3ce11) + Claude Opus 5.5 (tier 2, 89812f2) | T1: lab tables cut at 390 px (05dfc48, kept). T2: money-table glosses not in Mankiw p. 86, reworded; deflator ratio vs ×100 mapping added; clip-coverage overclaim reworded; clip step 4 re-voiced (π₁ = 4/100 is right, 2:44); §2 split into 3 reveal steps; deflator/GDP and M1/M2 glosses. Open: second §2 clip (ask user) |
| 2026-12-14 | 1.1 §2 basics pass: Chugh Basics boxes (note), +5 lab screens (lesson 1 split, 42 screens), clip C1 steps 6–7 re-voiced (2:39) | note+lab+clip | Claude Opus 5.5 | 4d03247 | Sonnet (tier 1, 0e3ce11) + Claude Opus 5.5 (tier 2, 89812f2) | T1: lab tables cut at 390 px (05dfc48, kept). T2: money-table glosses not in Mankiw p. 86, reworded; deflator ratio vs ×100 mapping added; clip-coverage overclaim reworded; clip step 4 re-voiced (π₁ = 4/100 is right, 2:44); §2 split into 3 reveal steps; deflator/GDP and M1/M2 glosses. Open: second §2 clip (ask user) |
| 2026-12-14 | 1.1 §2 Mankiw pass (CPI vs deflator box, chain-weighting, lab screen g1-cpi, 43 screens); removed topics 1.2–1.10 to start from scratch | note+lab | Claude Opus 5.5 | 4d03247 | Sonnet (tier 1, 0e3ce11) + Claude Opus 5.5 (tier 2, 89812f2) | T1: lab tables cut at 390 px (05dfc48, kept). T2: money-table glosses not in Mankiw p. 86, reworded; deflator ratio vs ×100 mapping added; clip-coverage overclaim reworded; clip step 4 re-voiced (π₁ = 4/100 is right, 2:44); §2 split into 3 reveal steps; deflator/GDP and M1/M2 glosses. Open: second §2 clip (ask user) |
| 2026-12-14 | 1.1 clip C1b t11-real-nominal (11 steps, 2:50, §2.3) + lab Watch g1-watch2 (44 screens) + lecture entry | clip | Claude Opus 5.5 | c35fb51 | Sonnet (tier 1, d9f9210) + Opus 5.5 (tier 2, f99178f, cc2a422) | R7 fixed: +3% label struck through by the pointer box (clip re-rendered); R8 fixed: Watch question's right option gave the answer away (now a numeric task); R9 rejected (fresh clip numbers are deliberate). Tier 2 also checked: clipped.mjs 390/1280 nothing cut; audio −17.1 LUFS, true peak −1.4 dBFS, only quiet stretch 91–95 s = the 3-s countdown. From Tier 2 R3 (user: yes) |
| 2026-12-14 | 1.1 redo s2: note §3 Logs (3 steps, slider figure), clip C2 t11-logs (12 steps, 3:19), lab lesson 3 (9 screens, 48 total), lecture clip 3 | note+lab+clip | Claude Opus 5.5 | cdec92a | Sonnet (tier 1, 947a802, 01da6ae) + Claude Opus 5.5 (tier 2, 0cbe076) | T1: lab g2-approx feedback said gap ≤ 0.1 at 1–5% but 5% gives 0.12 (947a802, kept). T2: R11 fixed (g2-trap right label named the answer, now bare numbers); R12 fixed (recap called 10% + 2% = 12% exact); R10 rejected (screen must stand alone, hints catch the traps); R13 rejected (3.1 is the shortest §3 step). Lab walker 1280/390, full/showme, dot/comma: 0 failed |
| 2026-12-14 | 1.1 redo s3: note §4–5 MV = PY (6 steps), clip C3 t11-quantity (12 steps, 3:26, replaces mv-growth), lab lessons 4–5 (+5 screens, 53 total), lecture clip 4 | note+lab+clip | Claude Opus 5.5 | dc6b6c8 | Sonnet (tier 1, f88b7d1) + Claude Opus 5.5 (tier 2, b8f3289, 799a321, cc93e1d) | T1: no provable defects, no fixes. Checks all pass (note 86, lab 369/369/365, links 716, clips, clipped 53 screens x2). Open for tier 2: R14 (6.575 vs shown P 1.0680, tol), R15 (clip table rule cut at left frame edge), R16 (baker/miller gloss under Mankiw cite; $ to € switch) T2: R14 fixed (log table shows P1 = 1.06796; g4-logs explain wrongly said 100 ln 1.0680 = 6.575, new hint for 6.579; b8f3289); R16 fixed (baker/miller marked as the site's picture, $ → € said; 799a321); R15 fixed (clip table off the left edge, re-rendered 3:26, poster 10 s; cc93e1d). Re-checked: note 0 failed, lab 1280/390 full/showme dot/comma 0 failed, video 12 clips, links 655, clipped 53×2, audio peak −1.3 dB. |
| 2026-12-14 | 1.1 redo s4: note §6 Correlation by hand (3 steps, rectangles figure), clip C4 t11-correlation (13 steps, 3:39), lab lesson 6 (13 screens, 65 total; MW → lesson 7, filtering → 8), lecture clip 5 | note+lab+clip | Claude Opus 5.5 | fa39256 | — | — |

Pushed (532ac38, the 20 WIP commits squashed into 6, review commits kept) and published the 1.1 rebuild of §2–5 (note, lab, lecture page, clips C1–C3); topics 1.2–1.10 and the toolkit pages removed.
