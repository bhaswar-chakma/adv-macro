# Review log

Suspicions from Tier 1 reviews (Sonnet) that were **not** fixed because they could not be proven. Tier 2 (the main model) resolves
each one. Rules: `_review-checklist.md`, "Two-tier review". Not part of the website (leading `_`).

Entry format (newest at the bottom):

```
### R<n> · <date> · <piece> · status: open | fixed (<commit>) | rejected | ask user
- Where: <file>:<line> (or screen gate / clip step)
- Suspicion: <what may be wrong>
- Evidence: <what was checked, what it showed>
- Confidence: low | medium | high
- Suggested fix: <text>
- Tier 2: <who, date, decision and reason>
```


### R1 · 2026-12-14 · 1.1 §2 · status: fixed (89812f2)
- Where: site/sergio/01-evidence/01-money-inflation.qmd, "Basics: what money is" table (rows "small time deposits", "retail money market funds")
- Suspicion: two descriptions are not in any of the cited books: "in the US, under $100,000" and "household funds holding very safe short-term securities; quick to cash".
- Evidence: Mankiw ch. 4 p. 86 (Table 4-1) lists "retail money market mutual fund balances, saving deposits ..., and small time deposits" with no size limit or description; Walsh p. 13 only lists the five components; Chugh ch. 15 p. 217 is about the three roles only. The $100,000 threshold and the "household / safe securities" gloss are true Fed definitions but come from outside the cited sources, and the table sits under a cite to Mankiw Table 4-1.
- Confidence: medium
- Suggested fix: cite a source for the glosses (Federal Reserve H.6 definitions) or reword to what Mankiw p. 86 says (money market funds let investors write checks, with restrictions; savings can be moved easily into checking).
- Tier 2: Opus 5.5, 2026-12-14: confirmed. Mankiw p. 86 (PDF 126) gives no $100,000 limit and no "household / safe securities" gloss. Reworded the table to what Mankiw p. 86 says (checks or debit card; savings easy to move into checking; money market funds allow checks, with limits), dropped the $100,000, kept "fixed term" as a plain definition of the term, and the cite now says "Table 4-1 and text" and maps "demand deposits" → checking deposits.

### R2 · 2026-12-14 · 1.1 §2 · status: fixed (89812f2)
- Where: note "Basics: GDP, real versus nominal" and "Basics: CPI or GDP deflator?"; formulas.qmd "Growth rate / inflation" line; glossary rows for CPI and GDP deflator
- Suspicion: notation mapping to the book is not stated. The note defines GDP deflator = nominal/real × 100, CPI = basket cost / base-year cost × 100 and "nominal GDP = real GDP × deflator / 100", citing Mankiw ch. 2 pp. 25, 32-33. Mankiw writes the deflator and the CPI as plain ratios (no ×100; his example deflator is 2, then 2.1), so his "Nominal GDP = Real GDP × GDP Deflator" has no "/100".
- Evidence: pdftotext of Mankiw printed pp. 25, 26, 32 (formulas shown without ×100). CLAUDE.md requires an explicit mapping when a book's notation differs.
- Confidence: medium
- Suggested fix: one sentence in the GDP box: "Mankiw writes the deflator as a ratio (1.04); the slides' index form multiplies by 100 (104)." Same style as the existing Chugh π remark.
- Tier 2: Opus 5.5, 2026-12-14: confirmed (Mankiw p. 25, PDF 65: deflator = nominal/real, Nominal = Real × Deflator; p. 26 example deflator 2 → 2.1). Added the mapping sentence after the formula in the GDP box. formulas.qmd/glossary state the index form only and cite no book ratio, so left as is.

### R3 · 2026-12-14 · 1.1 §2 · status: fixed (89812f2) + ask user
- Where: lab lesson 2, screen g1-watch ("A narrated clip (2:39) runs through lessons 1 and 2"); note text before @fig-measuring ("walks through the core of this section ... percentage points, M1 versus M2, real output, and annualising"); lecture page description
- Suspicion: the clip does not cover most of lesson 2. Clip steps: price index, change column, wrong base, rule, percentage points (one line), μ and g, M1/M2, annualising. It does not teach deflation/disinflation, nominal versus real GDP (real output gets one phrase in step 7), CPI versus GDP deflator, or percent versus percentage points as a 25%-style rate rise. The lab sentence "runs through lessons 1 and 2" overstates it. It also covers none of the Basics boxes' real-vs-nominal table.
- Evidence: manim/MeasuringInflation.txt steps 1-11 and frames at 12, 40, 66, 78, 94, 112, 128, 142 s.
- Confidence: high that the wording overclaims; the fix (reword vs add a clip) is a judgment call.
- Suggested fix: reword to "a narrated clip on the core of lessons 1 and 2" or list what it covers; decide separately whether a second clip should cover deflation/disinflation, real vs nominal and CPI vs deflator (rule "one full-explanation clip per mini section").
- Tier 2: Opus 5.5, 2026-12-14: confirmed the overclaim. Reworded the lab Watch screen ("covers the core of lessons 1 and 2 (growth rates, the wrong-base slip, M1 versus M2, annual rates)") and the note's lead-in (says which Basics boxes the clip does not cover). The lecture-page list was already accurate. Whether a second clip (C1b) should cover deflation/disinflation, real vs nominal GDP and CPI vs deflator under the "one full-explanation clip per mini section" rule is new content: ask user.

### R4 · 2026-12-14 · 1.1 §2 · status: fixed (89812f2)
- Where: clip C1 step 4 (frame at ~50 s) and its transcript
- Suspicion: the "common slip" shows both π1 = 4/100 and π2 = 5.2/100 as wrong ("divide both changes by the first year's level"). For π1 the base 100 is correct (year 0 is last year's level), so the learner sees a correct line marked as part of the slip; only the π2 line gets the cross. A careful viewer may be confused about whether 4% is right.
- Evidence: frame at 66 s shows π1 = 4/100 × 100 = 4% kept unchanged and π2 corrected; the cross appears on the second line only, but the narration says "both".
- Confidence: medium
- Suggested fix: narrate "For year one this happens to work, since last year is the base year. In year two it fails" (needs a re-render, so Tier 2 / user decision).
- Tier 2: Opus 5.5, 2026-12-14: confirmed (narration said "both" while π₁ = 4/100 is right). New step-4 line and caption: "divide every change by the first year's level … In year one that happens to work, because year zero is last year. In year two it gives five point two percent"; π₁ gets a green ✓ on "work", the pointer moves to π₂ on "two", the ✗ stays on π₂. Clip re-rendered, narrated, remuxed; transcript updated in MeasuringInflation.txt, note, lab and lecture fallbacks.

### R5 · 2026-12-14 · 1.1 §2 · status: fixed (89812f2)
- Where: note section 2 as one `.step` (lines ~45-227)
- Suspicion: cognitive load. Section 2 is a single reveal step containing five "Basics" boxes, four tables, two numq questions, the clip and the annualising paragraph, revealed at once with one "Continue". It is the longest step of the page (the other sections are shorter) and mixes five separate ideas (money, price index, deflation/pp, real vs nominal, CPI vs deflator).
- Evidence: line count of the section (about 180 lines versus roughly 45-115 for the other steps); the page's own rule is "one concept per page" and step-reveal is meant to pace the learner.
- Confidence: medium
- Suggested fix: split into steps 2a-2c (money / prices and inflation / real output and annual rates) or move each Basics box into its own `.step`. Pedagogy judgment, Tier 2.
- Tier 2: Opus 5.5, 2026-12-14: agreed; one Continue revealed five Basics boxes at once. Split §2 into three reveal steps under the same #measuring heading: 2.1 Money, 2.2 Prices and inflation, 2.3 Real output and annual rates (clip at the end). No content added; note checker's step count 12 → 14.

### R6 · 2026-12-14 · 1.1 §2 · status: fixed (89812f2)
- Where: note, "Prices" paragraph before @eq-inflation; lab screen g1-m2
- Suspicion: terms used before they are defined. "GDP deflator" is named in the Prices paragraph and is only defined several boxes later (the paragraph does add a forward pointer, "see the real versus nominal box below", so this is minor); it also says the deflator is "built from GDP itself" before GDP is introduced. Also the lab's g1-m2 screen says "checking deposits" and "savings" with no gloss (the note has the table).
- Evidence: reading order in the .qmd (the Prices paragraph names the deflator at line 101; the GDP box that defines it starts at line 165).
- Confidence: low
- Suggested fix: in the Prices paragraph say "the GDP deflator (defined below)" or move the GDP/deflator boxes before @eq-inflation.
- Tier 2: Opus 5.5, 2026-12-14: Prices paragraph now says the deflator is built "from GDP, the value of everything the country produces (both are defined in section 2.3)". Lab g1-m2 now glosses checking deposits (pay by check or debit card) and savings accounts (earn interest, easy to move into checking, so only M2 counts them). Moving the GDP boxes before @eq-inflation rejected: the deflator is not needed until 2.3.

### R7 · 2026-12-14 · 1.1 clip C1b (RealVsNominal) · status: fixed (f99178f)
- Where: clip step 7 (frames at 98, 104, 108 s)
- Suspicion: the green pointer box around the year-1 and year-2 price boxes runs through the "+3%" rate label below the arrow, so the label looks struck through while the voice says "still rising, just more slowly".
- Evidence: frames at 98 s, 104 s and 108 s (same overlap in all three); `self.point(VGroup(boxes[1], boxes[2]))` boxes only the two price boxes but the label sits under their lower edge. `_manim-rules.md` asks to check that labels don't overlap.
- Confidence: high that it overlaps; cosmetic.
- Suggested fix: box only the two price boxes with a smaller buff, or move the rate labels lower (re-render needed).
- Tier 2: Opus 5.5, 2026-12-14: confirmed on the frame at 104 s (box edge through "+3%"). Rate labels now sit 0.75 below the arrows (was 0.35), clear of the pointer box; re-rendered, narrated, remuxed. Frames at 98, 104, 120 s show no overlap. Timing and narration unchanged (170.96 s, still 2:50), so transcripts and durations on the three pages stand.

### R8 · 2026-12-14 · 1.1 clip C1b lab Watch screen g1-watch2 · status: fixed (cc2a422)
- Where: site/sergio/01-evidence/lab/01-money-inflation.qmd, screen g1-watch2
- Suspicion: the screen states "20 bikes at €200 become 21 bikes at €220, nominal GDP 4000 → 4620" above the clip, so the task ("how much is real growth?") can be answered by counting bikes without watching. Also, per `_lab-rules.md` the screen should teach real GDP and the deflator before asking; it leaves that to the clip (real GDP = bikes × year-0 price appears only in the hint and "Show me").
- Evidence: reading the screen; hints use only numbers shown. Same pattern as g1-watch, so the rule may be read as satisfied by the Watch-screen convention.
- Confidence: low
- Suggested fix: either keep the bike numbers out of the intro and ask about a figure the clip states (e.g. the deflator in year 1, 110), or add one sentence defining real GDP above the video.
- Tier 2: Opus 5.5, 2026-12-14: partly confirmed. Real GDP is already taught on the lab screen "Real versus nominal output" (g1-real), so the "teach first" part holds; the real give-away was the right option's label ("About 5%: the bikes went 20 → 21"). Replaced the choice with a numberBox (real growth g in %, answer 5) with hints for 15.5 (nominal), 10 (prices) and 1 (extra bike), and restated on screen that real GDP values each year's bikes at the year-0 price, per the stand-alone rule. Keeping the bike numbers above the clip is required by that rule, so the task can be done without the clip; the clip shows the same computation.

### R9 · 2026-12-14 · 1.1 clip C1b · status: rejected
- Where: clip (bikes, €200 → €220), note §2.3 box (pizzas, 100 → 103, price 10 → 10.40), lab Watch screen
- Suspicion: the same idea (nominal vs real growth, deflator) is shown with a different cast in the note (pizzas) and the clip (bikes), and price paths differ too (note 10, 8, 5, −2%; clip 6, 3, 1, −2%). A beginner meets three sets of numbers for one idea. `_manim-rules.md` rule 4 says to keep the same small cast across a part's clips. The clip docstring says the difference is deliberate ("fresh numbers").
- Evidence: `manim/t11.py` RealVsNominal docstring; note §2.2 and §2.3 tables.
- Confidence: low (judgment call; C1 also uses fresh numbers).
- Suggested fix: decide whether fresh numbers per clip is the intended policy; if not, re-cast the clip on the note's pizza table.
- Tier 2: Opus 5.5, 2026-12-14: `_manim-rules.md` rule 4 (same cast) is about a part's clips among themselves; C1 has no goods cast (a price index only), so C1b's bikes break no shared cast. Fresh numbers in clips are deliberate across 1.1 (C1 docstring) so a clip never gives away a note or lab answer, which is a rule ("never gives away a later question's answer"). The note and lab use the same pizzas, so within the written pieces the cast is consistent.

### R10 · 2026-12-14 · 1.1 §3 lab g2-watch · status: rejected
- Where: site/sergio/01-evidence/lab/01-money-inflation.qmd, screen g2-watch (intro text above the clip)
- Suspicion: the screen states "the price grew 5.83 and the quantity 3.92" in log points, so the task ("by how many log points did nominal GDP grow?") is solved by adding the two numbers on the screen (5.83 + 3.92 = 9.75) without watching the clip; the hint says exactly that. Same pattern as R8.
- Evidence: reading the screen and its hints (all use only the screen's numbers).
- Confidence: low
- Suggested fix: keep only the percent figures in the intro and let the clip supply the log points (ask for the log change of price or quantity, or of nominal GDP).
- Tier 2: Opus 5.5, 2026-12-14: rejected. `_lab-rules.md` (every screen stands on its own) requires the numbers the task needs on the screen, as decided for R8; the clip explains them. The task still tests the point: the screen also shows 10.24% and +6%/+4%, and the hints catch 10.24, 10 and 24 (adding percent, or multiplying). Dropping the log points would force the learner to compute 100 ln(551.2/500) with no calculator.

### R11 · 2026-12-14 · 1.1 §3 lab g2-trap · status: fixed (0cbe076)
- Where: lab screen g2-trap
- Suspicion: the screen lists "ln 5 = 1.609" among its given values and then asks "What is ln(2 + 3)?", so the right option can be picked by matching 5 and 1.609 without understanding the point (no rule for a sum).
- Evidence: reading the screen; option 1 text is "ln 5 = 1.609", identical to the value line above the question.
- Confidence: low
- Suggested fix: drop ln 5 from the values line (the options carry the numbers), or ask for the number as a numberBox.
- Tier 2: Opus 5.5, 2026-12-14: confirmed. The right label "ln 5 = 1.609" named the answer. Options are now bare numbers (1.609, 1.792, 0.762), so the learner must decide whether ln(2 + 3) is ln 5 or ln 2 + ln 3; the values line stays (the screen must stand alone). Each wrong option's feedback now names what it is (ln 2 + ln 3, ln 2 × ln 3). Recomputed: ln 5 = 1.6094, ln 6 = 1.7918, ln 2 × ln 3 = 0.7615.

### R12 · 2026-12-14 · 1.1 §3 lab recap · status: fixed (0cbe076)
- Where: lab recap of lesson 3, bullet "Growth of a product ≈ sum of growths: 10% + 2% = 12% (exact in log points)"
- Suspicion: the example is in percent (and is approximate: 1.10 × 1.02 = 1.122, so 12.2%), while the parenthesis "exact in log points" can be read as saying 10% + 2% = 12% is exact. Log points are not the same as percent.
- Evidence: g2-sum feedback itself says "Exactly: 1.10 × 1.02 = 1.122, so 12.2%".
- Confidence: medium
- Suggested fix: "≈ sum of growths: 10% + 2% ≈ 12% (in log points the sum is exact)".
- Tier 2: Opus 5.5, 2026-12-14: confirmed (1.10 × 1.02 = 1.122). Recap now reads "10% + 2% ≈ 12% (exactly 12.2%; in log points the sum is exact)".

### R13 · 2026-12-14 · 1.1 §3.1 note · status: rejected
- Where: site/sergio/01-evidence/01-money-inflation.qmd, step 3.1 (about 60 lines)
- Suspicion: cognitive load. One reveal step holds what a log is, a table, three rules, a proof of rule I, a common-mistake box, a check and a numq. For a beginner it may be too much for one "Continue" step; splitting at "The three rules" would match the lab (g2-what / g2-prod split).
- Evidence: line count of step 3.1 vs 3.2 and 3.3, and the lab's 3-screen split of the same material.
- Confidence: low
- Suggested fix: split into 3.1 (definition and table) and a new step for the rules, proof and common mistake; renumber 3.2/3.3 and the "Fact" labels.
- Tier 2: Opus 5.5, 2026-12-14: rejected; the premise does not hold. Step 3 (intro + 3.1) is about 75 lines; steps 3.2 and 3.3 are about 105 and 100. 3.1 is the shortest of the three, and its "check" is one line. The lab splits it into 3 screens because a lab screen carries one task each, not because the note step is too long.

### R14 · 2026-12-14 · 1.1 §5.1 note table and lab g4-logs · status: fixed (b8f3289)
- Where: note §5.1 "Minimal example" table (P row: 1.0680, 6.575); lab screen g4-logs (table shows P 1 → 1.0680, answer 6.575, tol 0.002)
- Suspicion: the table shows P1 = 1.0680, but 100·ln(1.0680) = 6.579, not 6.575. 6.575 is 100·ln(550/515) (P1 unrounded = 1.067961). A learner who checks the shown P gets 6.579, which g4-logs rejects (|6.579 − 6.575| = 0.004 > tol 0.002) with no hint aimed at it. The ok line says "exactly 100 × ln(550/515)", a ratio the screen never shows.
- Evidence: Python: 100·ln(1.0680) = 6.5788; 100·ln(550/515) = 6.5751; 100·ln(1.1) − 100·ln(515/500) = 9.5310 − 2.9559 = 6.5751.
- Confidence: medium
- Suggested fix: show P1 as 1.06796 (or note "1.0680 rounded; 550/515") in the table and the lab, or raise tol to 0.005 and add a hint for 6.579.
- Tier 2: Opus 5.5, 2026-12-14: confirmed, and worse than logged: g4-logs' explain said "exactly 100 × ln(1.0680)", which is false (6.5788). Recomputed: 550/515 = 1.067961, 100 ln(550/515) = 6.5751. The log-point table (note §5.1, lab g4-logs) now shows P1 = 1.06796 with a note that the rounded 1.0680 of 4.3 gives 6.579; the explain now says 100 × ln(550/515) = 100 × ln(1.06796); g4-logs gains a hint for 6.579. Tol stays 0.002 (the task asks for three decimals). §4.3 keeps 1.0680 (π = 6.8% is unaffected).

### R15 · 2026-12-14 · 1.1 clip C3 t11-quantity, steps 1–9 · status: fixed (cc93e1d)
- Where: clip, bread table at 25 s, 100 s (frames checked)
- Suspicion: the table's header rule is cut by the left edge of the frame: the table is 10.3 units wide, centred at x = −2, so it spans −7.15 to 3.15 while the frame half-width is 7.11. The "year 0" label sits very close to the edge.
- Evidence: full-resolution crop of the frame at 100 s: the rule runs to pixel 0. Widths in `manim/t11.py` QuantityGrowth: [2.3, 1.3, 1.0, 1.4, 1.7, 1.2, 1.4] = 10.3.
- Confidence: low
- Suggested fix: move the table to LEFT * 1.6 or trim the first column to 2.0, re-render.
- Tier 2: Opus 5.5, 2026-12-14: confirmed on the frame at 100 s (rule from x = 0 px). First column 2.3 → 2.0 and table centre LEFT·2.0 → LEFT·1.8, so it spans −6.8 to 3.2 (frame ±7.11; rules card starts at 3.37). Clip re-rendered (narration cache unchanged, same timings), frames checked.

### R16 · 2026-12-14 · 1.1 §4.1 note · status: fixed (799a321)
- Where: site/sergio/01-evidence/01-money-inflation.qmd, §4.1 "A story first"
- Suspicion: (a) the sentence "The same notes are used again: the baker is paid, spends the notes at the miller's, the miller spends them on bread" sits under the cite to Mankiw ch. 5 p. 103 but is not in Mankiw (he only says each dollar changes hands 3 times); (b) the story is in dollars (Mankiw), the next table and the clip are in euros, with no sentence saying the switch is deliberate.
- Evidence: pdftotext of Mankiw printed p. 103: only "for $30 of transactions per year to take place with $10 of money, each dollar must change hands 3 times per year."
- Confidence: low
- Suggested fix: mark the baker/miller line as the site's own illustration (or drop it), and add "from here on in euros" before the euro table.
- Tier 2: Opus 5.5, 2026-12-14: confirmed (a) and (b). Mankiw printed p. 103 (PDF p. 143) has only the bread numbers and "change hands 3 times". The baker/miller picture is kept (it helps a beginner) but marked as the site's illustration, not Mankiw's; the table note now says the note uses euros from here on, the course's currency.

### R17 · 2026-12-14 · 1.1 §6.2 note and lab g5-cov · status: fixed (d5f6ec3)
- Where: note §6.2 bullet "Dividing by N − 1 … is the usual convention for data from a sample [@verbeek2017, ch. 2, p. 10]"; lab g5-cov (same cite); note §6.3 "How to read ρ" cite pp. 461–462
- Suspicion: Verbeek p. 10 only says that dividing numerator and denominator of (2.16) by N − 1 gives "the sample covariance" and "sample variance"; it does not state the convention or give the sample-covariance formula. Appendix B.4 (p. 461) defines cov and ρ as expectations (population), not with 1/(N − 1). On p. 462 the only line statement is "perfectly correlated (ρ = 1) if Y = aX"; the "ρ = −1 on a falling line, ρ = 0 no linear relation" wording is the site's own.
- Evidence: pdftotext of PDF pp. 24, 475, 476 (printed 10, 461, 462).
- Confidence: medium
- Suggested fix: cite p. 10 as "calls the N − 1 version the sample covariance", mark the sample formula and the ρ = −1/0 reading as the site's own, or cite Verbeek p. 461 for ρ ∈ [−1, 1] and scale-invariance only.
- Tier 2: Opus 5.5, 2026-12-15: confirmed on pdftotext of PDF pp. 24, 474–476 (printed 10, 460–462). B.3–B.4 define variance, cov and ρ for random variables (expectations); p. 10 only names the N − 1 version "sample covariance". Note §6 intro now says Verbeek's definitions are for random variables and the page uses the sample versions (ch. 2, p. 10); eq-cov and the variance box say "sample version of"; the N − 1 bullet now reads "what Verbeek calls the sample covariance" (no "usual convention" claim under the cite); "How to read ρ" cites per claim: [−1, 1] and rescaling p. 461, ρ = 1 case p. 462, ρ = 0 via "a measure of linear dependence" p. 461; ρ = −1 marked "by the same logic". Lab g5-cov reworded the same way.

### R18 · 2026-12-14 · 1.1 §6.1 note · status: fixed (02b94af)
- Where: note §6.1 "Step 1: draw it … (@fig-corr-rect, below)" and the Step 2 quadrant text
- Suspicion: the scatter figure sits in step 6.3, two reveal steps after 6.1, so a learner following "Continue" reads "draw it … below" and the scatter plot with the average lines is not on screen until 6.3. The 6.1 check question and Step 2 (averages and quadrants) rely on a picture not yet revealed.
- Evidence: reading order of the .step blocks; the {ojs} figure is inside 6.3.
- Confidence: low
- Suggested fix: say "(@fig-corr-rect, in 6.3)" or move the figure to 6.1.
- Tier 2: Opus 5.5, 2026-12-15: confirmed (the figure is in the 6.3 step). Moving it to 6.1 would show ρ and the sliders before ρ is taught, so instead 6.1 says "@fig-corr-rect in 6.3 draws it; for now, sketch the five dots on paper" and 6.2 says "in 6.3 shades them". The 6.1 quadrant question works from the deviations alone.

### R19 · 2026-12-14 · 1.1 clip C4 t11-correlation, step 13 · status: fixed (6802fcd)
- Where: clip step 13 (frames at 211–217 s) and manim/CorrelationByHand.txt step 13
- Suspicion: the closing card says "from −1 to 1, and only straight lines count", but the narration does not say it and the clip teaches only "no straight-line pattern" at step 10; the U-shape point is in note/lab only. On-screen text then says more than the voice.
- Evidence: frames at 211, 214, 217 s; narration text of step 13.
- Confidence: low
- Suggested fix: drop "and only straight lines count" from the card, or add it to the narration.
- Tier 2: Opus 5.5, 2026-12-15: confirmed: step 10 narration says "no straight-line pattern" but never the general claim. Card now reads "and read it on a scale from −1 to 1.", which step 10 says aloud. Re-rendered (narration cache unchanged, 3:39), poster kept at 70 s (matched the old poster), frames 212–218 s checked.

### R20 · 2026-12-16 · 1.1 clip C5 t11-cross-country, step 7 (frame at 120 s) · status: fixed (7390705)
- Where: manim/t11.py scene CrossCountry, step 7 scatter (axis label "inflation π (%)") and the gold box on country 6's table row
- Suspicion: the rotated y-axis label sits on top of the y tick labels (10, 20, …) and the gold row box reaches into the plot's left edge, so label, ticks and box touch.
- Evidence: frame at 120 s (1920 × 1080 extract): label centred at about x = 565 of 960, tick labels at about x = 590, box right edge at about x = 585.
- Confidence: medium
- Suggested fix: move the y label further left or shorten the table box; re-render step 7 only.
- Tier 2: Opus 5.5, 2026-12-16: confirmed, and wider than logged: the cause is `self.point(five)` / `self.point(six)` boxing the full 8-column table rows (columns 4–8 still empty), so the gold box ran across the y label and the tick labels at 112 s as well as 120 s. The label itself clears the ticks (about 20 px gap). Fix: box only the three visible columns (`five3`, `six3`). Re-rendered, narrated, remuxed (poster 90 s); frames 112/120 s clean, 240.0 s, −17.0 LUFS, peak −1.3 dB.

### R21 · 2026-12-16 · 1.1 lab lesson 7, screen g5-mw · status: fixed (bed25cb)
- Where: site/sergio/01-evidence/lab/01-money-inflation.qmd, screen g5-mw ("McCandless and Weber (1995)")
- Suspicion: the screen asks "what correlation did they find?" before it states the result anywhere, so it is a guess at a fact, not a task on what the screen teaches (rule: teach before asking). Its wrong-answer hint for "close to zero" also points to "lesson 8", which the learner has not reached.
- Evidence: reading the screen text (30-year averages, 110 countries, no number) and the choice hints.
- Confidence: low
- Suggested fix: make it a Predict (anyUnlocks) with the answer in `.after`, or state 0.92–0.96 on the screen and ask what it supports; drop the "lesson 8" pointer from the hint.
- Tier 2: Opus 5.5, 2026-12-16: confirmed (_lab-rules "teach it before asking it": the screen never states the number; lesson 1's 0.92–0.96 mention is 6 lessons back and not restated). Made it a Predict (`anyUnlocks`), result and its meaning in `.after`, hints no longer point to lesson 8. Lab walker 4 configs 0 failed.

### R22 · 2026-12-17 · 1.1 clip C6 t11-filtering, step 10 (frame at 160 s) · status: rejected
- Where: manim/t11.py scene Filtering step 10; manim/Filtering.txt line 10
- Suspicion: the voice says "real growth, three, one, five, averages to three", but at 160 s only the Δln V average (0, boxed) is on screen. The g̃ = 3 appears only as the symbol in the card (π̃ = μ̃ + 0 − g̃), not as a number, so the spoken 3 has nothing to point at (rules: spoken numbers = numbers on screen; highlight what the voice names; derived variables go in the table).
- Evidence: frame at 160 s: table columns t, μ, π, Δln V, g, μ̃, π̃; avg row under Δln V only; no avg under g. A frame later in the step was not extracted.
- Confidence: low
- Suggested fix: add "3" under the g column's avg row and box it (with the 3, 1, 5 as inputs) when the voice says "averages to three".
- Tier 2: Opus 5.5, 2026-12-18: rejected; the premise does not hold. The 160 s frame is before the voice reaches "Real". manim/t11.py Filtering step 10 fades in "3" in the avg row under g at "Real" and boxes it with gc2[:3] (3, 1, 5) as inputs; frame at 165 s shows avg row 0 (Δln V) and 3 (g, gold box) with 3, 1, 5 boxed.

### R23 · 2026-12-17 · 1.1 note 8.1 (one reveal step) · status: fixed (a716305)
- Where: site/sergio/01-evidence/01-money-inflation.qmd, steps for 8 intro + 8.1 (lines ~1553-1672)
- Suspicion: cognitive load in one step: two callouts (short/long run basics, annual-rate recall), a numq, the US figures paragraph, a Predict mcq, a 7-row identity table with three bullet explanations, and a common-mistake box, all behind one Continue (same pattern as R5 for section 2).
- Evidence: step length about 120 lines, versus 8.2 (about 145 lines, but one idea) and 8.3.
- Confidence: low
- Suggested fix: split 8.1 into "8.1 the US picture and the annual rate" and "8.1b why the quarterly link is weak (seven quarters)".
- Tier 2: Opus 5.5, 2026-12-18: confirmed (same pattern as R5): one Continue revealed two Basics/Recall boxes, a numq, the US figures, a Predict and the seven-quarter table with its mistake box, i.e. two ideas (how the US data are measured; why the quarterly link is weak). Split into two reveal steps: 8.1 One country, quarter by quarter (up to the Predict) and new 8.2 Seven quarters by hand {#seven-quarters}; moving average → 8.3, HP filter → 8.4; the three "seven quarters of 8.1" references now say 8.2 (no other page refers to these numbers). No content added. Note checker step count 26 → 27; 163 ok, 0 failed; clipped 0 at 390/1280; links 0 bad.

### R24 · 2026-12-17 · 1.1 note 8.1 Predict mcq · status: fixed (a716305)
- Where: note §8.1, mcq "Across countries ρ is 0.92 to 0.96. For the US quarter by quarter it is 0.21. What is the best explanation?"
- Suspicion: option 3 ("Quarterly prices are not measured at all") is a throwaway distractor, so the question is easy to answer by elimination and does not test the idea (velocity and real growth swing). Option 1 ("MV = PY fails in the short run") is the real misconception and is handled well in the explanation.
- Evidence: reading the options; the lab's g8-short screen has three plausible options for comparison.
- Confidence: low
- Suggested fix: replace option 3 with a plausible misreading, e.g. "Money growth is measured badly in the US".
- Tier 2: Opus 5.5, 2026-12-18: confirmed. Option 3 now "Quarterly US money growth is measured badly, so the 0.21 is measurement error" (a real alternative reading), and the explain answers it from the page itself: the next step's seven quarters are measured exactly and still give ρ = 0.19. Key unchanged (2); note checker walks every option.

### R25 · 2026-12-18 · 1.1 note 9.1 (one reveal step) · status: fixed (9814e14)
- Where: site/sergio/01-evidence/01-money-inflation.qmd, step "9.1 A second summary number: the regression slope" (lines ~1921-2080)
- Suspicion: cognitive load in one step: a Basics box, a three-slope SSE table, a numq, the full two-step least-squares derivation with three numbered equations, a second table, a numq, slope versus correlation, a Math/Economics table and a common-mistake box, all behind one Continue (same pattern as R5, R23). Two ideas: what the best line is (table + SSE) and how the formula is derived and read.
- Evidence: step length about 160 lines, the longest in section 9-10; 9.2 to 10.2 are 50-120 lines each.
- Confidence: low
- Suggested fix: split after the first numq: "9.1 Fitting a line by trial" and "9.1b The slope formula and what it says".
- Tier 2: Opus 5.5, 2026-12-18: confirmed (same pattern as R5, R23): one Continue revealed the Basics box, the SSE table and numq, then the whole least-squares derivation, the sums table, a second numq, slope versus correlation, the Math/Economics table and the mistake box: two ideas. Split into two reveal steps: 9.1 keeps the trial lines up to the first numq (#slope); new 9.2 Why 0.85 is best: the slope formula {#slope-formula} holds the derivation onward. Sargent–Surico → 9.3, two central banks → 9.4; the in-page references (sections 9.1–9.2, 9.3, 9.4 ×4) and "the table" → "9.1's table" (×3) updated. No other page refers to these numbers (glossary, lecture and lab link #policy/#slope only). No content added. Note checker step pin 30 → 31.

### R26 · 2026-12-18 · 1.1 note 9.1, "Try three lines by hand" · status: fixed (9814e14)
- Where: note 9.1, sentence "Every line we try passes through the point of averages (6, 4) (the next step shows why the best line must)"
- Suspicion: the reason (eq. ols-intercept, "Step 1, the intercept") is in the same reveal step, further down, not in "the next step"; a reader may wait for the next Continue. Also the table asserts that lines through (6, 4) are the only ones tried before the learner knows why, which the derivation then justifies.
- Evidence: the 9.1 step closes at the common-mistake box; the derivation sits inside it.
- Confidence: low
- Suggested fix: "(the derivation below shows why the best line must)".
- Tier 2: Opus 5.5, 2026-12-18: confirmed: the derivation sat in the same reveal step. After the R25 split it is the next step, and the sentence now names it: "(step 9.2 shows why the best line must)"; likewise "as the derivation in step 9.2 shows". Lines through (6, 4) before the proof is fine: the sentence flags it as a promise kept in 9.2.

### R27 · 2026-12-18 · 1.1 lab lesson 9, screen g9-stories · status: fixed (9814e14)
- Where: site/sergio/01-evidence/lab/01-money-inflation.qmd, screen g9-stories ("Does money cause inflation?")
- Suspicion: the task sorts statements into "A: money drives prices" / "B: money follows the economy", but stories A and B are only set out on the previous screen (g9-two); this screen defines exogenous/endogenous but not the stories (rule: every screen stands on its own). The sorting also gives away what g9-two's answer line already stated.
- Evidence: reading both screens; g9-stories text has no statement of A and B.
- Confidence: low
- Suggested fix: add one line restating the two stories (A: government prints money, μ first; B: wages and oil push π, bank supplies the money) on g9-stories.
- Tier 2: Opus 5.5, 2026-12-18: confirmed: g9-stories names the categories but not the stories, so it leans on g9-two (rule: every screen stands on its own). Added two lines restating bank A's table and stories A and B. That does make the first two items easy; they are warm-ups, and the screen's real test (exogenous → A, endogenous → B) is unchanged. Also fixed the success message "Both stories fit a 0.95 correlation": no 0.95 appears in lesson 9 (bank A's table has correlation 1, slope 1), now "Both stories fit bank A's table (correlation 1, slope 1)".

### R28 · 2026-12-18 · 1.1 note 9.2 Predict mcq · status: fixed (9814e14)
- Where: note 9.2, Basics box "the central bank and monetary policy" followed by the Predict mcq ("After 1984 ... most likely reason?")
- Suspicion: the Basics box right above states the answer (a bank that targets an interest rate supplies the money people want, so money grows without pushing prices; the table row "raises rates whenever inflation rises | follows money demand | stays stable"), so the Predict is answered by the box, not by reasoning (rule: predict sits above the answer it reveals).
- Evidence: reading order in the 9.2 step: Basics, finding table, Predict; option 2 repeats the box's wording.
- Confidence: low
- Suggested fix: move the Predict above the Basics box, or drop the "side effect" bullet and the table from the box and keep them for 9.3.
- Tier 2: Opus 5.5, 2026-12-18: confirmed: the box's "side effect" bullet and its table row ("raises rates whenever inflation rises | follows money demand | stays stable") state option 2 almost word for word. Kept the three bullets the Predict needs (what a central bank is, the rate instrument, "when inflation heats up" the rate rises) and moved the side-effect paragraph and the table, unchanged, below the Predict as "How policy can do this"; the box's cite drops Walsh (it moved with the table). 9.4's "section 9.2's Basics" now says "section 9.3". The lab's g9-ss is a recall question after g9-cb teaches the idea, not a Predict, so it stays.

### R29 · 2026-12-18 · 1.1 clip C7 t11-policy, step 10 (frame at 185 s) · status: fixed (9814e14)
- Where: manim/t11.py scene Policy step 10; frame at 185 s
- Suspicion: the grey label "the bank accommodates" sits directly under the gold box around "⇒ μ = π + 3" with almost no gap (box edge touches the label's top).
- Evidence: 1920 x 1080 frame at 185 s, crop around the Story B line: box bottom edge and the label's cap height are a few pixels apart; no overlap.
- Confidence: low
- Suggested fix: move the label down by about 0.1 or shorten the box; re-render step 10 only.
- Tier 2: Opus 5.5, 2026-12-18: confirmed, and worse than logged: at full resolution the box's bottom stroke covers the tops of "bank" and "accommodates" (crop at 185 s). Label buff 0.12 → 0.3 in manim/t11.py Policy step 10; "both: ρ = 1" and the Walsh quote in step 11 sit below it and moved down with it (frame at 206 s: no overlap, inside the frame). Re-rendered, narrated, remuxed (poster 11 s, step 1, unchanged): same audio files, cue times within 0.05 s, 225.6 s, peak −1.39 dB, the same 1-s gaps (step changes and the 3-s countdown) as the old clip.

### R30 · 2026-12-18 · 1.2 note 2.4, sticky-price model · status: fixed
- Where: site/sergio/01-evidence/02-money-output.qmd, 2.4 "The realistic short run" paragraph and eq-sticky-derive
- Suspicion: Mankiw's sticky firms set p = EP only because he assumes they expect output at its natural level (ch. 14, p. 400: "assume that these firms expect output to be at its natural level"); the note drops that assumption and says only "set their prices ... at the price level they expect", so the step from "set a(EY - EY) term" to p = EP is not shown.
- Evidence: Mankiw PDF 440 (printed 400) states the assumption; the note's text and the clip (step 5) omit it.
- Confidence: low
- Suggested fix: add one clause ("they expect output at its natural level, so their output term is zero").
- Tier 2: Opus 5.5, 2026-12-18. Confirmed: Mankiw PDF 440 (printed p. 400) assumes sticky firms expect output at its natural level, so a(EY − EȲ) = 0 and p = EP. Note 2.4 now states the assumption with the cite; lab g2-derive intro gets the same clause. Clip step 5 left as is (compressed but not wrong). Commit: 0e60e4b.

### R31 · 2026-12-18 · 1.2 lab g1-predict, option messages · status: rejected
- Where: site/sergio/01-evidence/lab/02-money-output.qmd, g1-predict (option 2 message)
- Suspicion: the wrong-answer message for "Output rises 5% for good" says "Output does rise at first", which reveals the content of the correct option before the learner has chosen it.
- Evidence: reading the message; the correct option says output rises at first and returns later.
- Confidence: low
- Suggested fix: reword to "Think about what sets output in the long run: money, or capital, labour and technology?"
- Tier 2: Opus 5.5, 2026-12-18. g1-predict is a prediction screen ({anyUnlocks: true}, _lab-rules.md l. 26): the message only shows after the learner has committed, and its job is the reveal. Same pattern as 1.1 lesson 1 predict ("In the data, more money growth goes with more inflation"). No change.

### R32 · 2026-12-18 · 1.2 note 2.1, "The name x_t is the one Walsh uses for the gap later in the book" · status: fixed
- Where: site/sergio/01-evidence/02-money-output.qmd line 78
- Suspicion: claim about Walsh's notation is uncited (no chapter/page) and was not verified in this review; the CLAUDE.md rule says never mention a book without a cite.
- Evidence: no [@walsh2017, ...] on that sentence; Walsh ch. 1 (the part read for 1.2) does not use x_t.
- Confidence: medium
- Suggested fix: cite the chapter and page where Walsh defines x_t, or drop the sentence.
- Tier 2: Opus 5.5, 2026-12-18. Verified: Walsh ch. 8 defines the output gap x_t = ŷ_t − ŷ_t^f (relative to flexible-price output, as in the note) in eq. 8.31, PDF 357 = printed p. 331. Sentence now cites [@walsh2017, ch. 8, p. 331, eq. 8.31] and says "in the New Keynesian model" instead of "later in the book". Commit: 0e60e4b.

### R33 · 2026-12-18 · 1.2 clip C2 t12-phillips, step 9 · status: fixed
- Where: manim/t12.py scene Phillips step 9; frame at 135 s
- Suspicion: the orange "7" label sits against the left edge of the gold box around the dot, and the shifted line passes through both the label and the box, so the "7" is partly struck through by the box stroke and line.
- Evidence: 1920 x 1080 frame at 135 s, crop around the dot: the "7" touches the box's left stroke and the line crosses the box and the dot's left side.
- Confidence: low
- Suggested fix: move the "7" label up and left of the box (e.g. above the box) or drop the box and keep the label; re-render step 9 only.
- Tier 2: Opus 5.5, 2026-12-18. Confirmed at 135 s: the "7" touched the box and the line crossed it; also the "with oil shock" label covered the y tick 4. Fix: "7" above the box, "with oil shock" above the upper line near its right end, "no boom: 5" above-left of its dot (both clear of the pointer box); step 9 frames at 133, 135, 136.3 s checked. Re-rendered (audio cached, timing unchanged, 3:13; poster unchanged, it is from before step 9). Commit: e375196.

### R34 · 2026-12-18 · 1.2 note 3.3, Okun's law in gaps (eq-okun-gap, step 4) · status: fixed
- Where: site/sergio/01-evidence/02-money-output.qmd, the paragraph after eq-okun-gap ("Line by line", point 4)
- Suspicion: the step from Δx_t = −2Δ(u_t − uⁿ) to x_t = −2(u_t − uⁿ) rests on the two levels being zero together (and on every period's changes being in ratio −2), which is asserted in one long sentence; a beginner may not see why equal changes imply equal levels (it needs the starting point, i.e. a level at which both are zero).
- Evidence: reading the derivation as a beginner; Mankiw ch. 10 p. 289 only says natural output goes with the natural rate of unemployment, not the levels relation. All numbers in the table recompute (3.5 → 3, 5 → 0, 6.5 → −3).
- Confidence: low
- Suggested fix: split point 4 in two: "both are zero when output is natural" and "so adding up the changes from that point, x_t = −2(u_t − uⁿ)", or add a one-line numeric example.
- Tier 2: Opus 5.5, 2026-12-18. Agreed: equal-ratio changes imply the level relation only from a common zero, and the sentence hid that. Point 4 is now two bullets (common starting point, cited to Mankiw ch. 10 p. 289, re-checked in the PDF: natural output is where unemployment is at its natural rate; then summing the changes), with an illustrative example 0.5 + 1 = 1.5 → −1 − 2 = −3 = −2 × 1.5. Lab and clip do not use the compressed wording. Commit: bf38fcc.

### R35 · 2026-12-18 · 1.2 lab lesson 4, g4-points (ok message) → g4-vertical · status: fixed
- Where: site/sergio/01-evidence/lab/02-money-output.qmd, g4-points `ok` ("Plot gap against inflation and these points form a vertical line")
- Suspicion: the message shown after g4-points says the points form a vertical line, and the very next screen (g4-vertical) asks what the long-run curve looks like; its correct answer (a vertical line at x = 0) is given away one screen early.
- Evidence: read both screens in order; the g4-points ok text and the g4-vertical task/answer say the same thing.
- Confidence: medium
- Suggested fix: end the g4-points message after "changes nothing real." and leave the plot picture to g4-vertical.
- Tier 2: Sonnet 5.5 in a fresh session (run as tier 2 on request), 2026-12-18. Agreed: the ok text gave away g4-vertical's answer. Sentence about the vertical line removed. Commit: 308b60c.

### R36 · 2026-12-18 · 1.2 lab lesson 4, g4-slide (ok message and readout) → g4-as · status: fixed
- Where: site/sergio/01-evidence/lab/02-money-output.qmd, g4-slide `ok` ("only inflation moved, output growth stayed at 3") and its slider readout ("output growth Δy = g = 3")
- Suspicion: g4-as asks "In the long run, what happens to output growth Δy?" when money growth rises; the previous screen's success message states the answer ("output growth stayed at 3") and the screen's own screen text says AS is vertical at g.
- Evidence: read the two screens in order; the numbers (μ 5 → 9, π 2 → 6, Δy = 3) are all correct (recomputed), the issue is only the order of reveal.
- Confidence: medium
- Suggested fix: drop "output growth stayed at 3" from the g4-slide ok text (keep "AD shifted up along the vertical AS"), or make g4-as ask something not already stated (e.g. inflation after μ rises 5 → 9 with a different g).
- Tier 2: Agreed: the ok text and the slider readout both stated Δy = 3, which g4-as asks. Both now say only that AD shifted up along the vertical AS and π rose to 6. Commit: 308b60c.

### R37 · 2026-12-18 · 1.2 lab lesson 4, screens g4-closed, g4-vertical, g4-history (stand-alone rule) · status: fixed
- Where: site/sergio/01-evidence/lab/02-money-output.qmd: g4-closed ("Check it on lesson 4's table", the table is on the g4-table screen); g4-vertical ("Each economy of the last screen is a point with x = 0", the three economies are not on this screen); g4-history task ("Using this lesson's table", no table on the screen)
- Suspicion: `_lab-rules.md` / checklist: every screen shows the table, formula and numbers its task needs. These three point to an earlier screen instead of showing the numbers (g4-closed does restate π₀ = 1, λx = 2, so it is the mildest; "lesson 4's table" is also a slip for "the last screens' table").
- Evidence: read the three screens; g4-vertical and g4-history need the earlier table to be answered with confidence.
- Confidence: medium
- Suggested fix: g4-vertical: add the three points inline (π = 3, 7, 11, each x = 0); g4-history: restate the 4.1 table in one line (2 → 4 → 6 → 8 → 10) or the rule π_t = π_{t−1} + λx_t with λx = 2; g4-closed: "the table above" → "the last screen's table (3, 5, 7)".
- Tier 2: Agreed on g4-vertical (the three points, π = 3, 7, 11, now on the screen), g4-history (table 1, 3, 5, 7 with λx = 2 restated) and g4-closed ("the last screen's table (3, 5, 7)"; also fixes the "lesson 4's table" slip). Commit: 308b60c.

### R38 · 2026-12-18 · 1.2 note 4.2, slide 9 block (cognitive load, ordering) · status: rejected
- Where: site/sergio/01-evidence/02-money-output.qmd, 4.2 after @fig-lrpc ("The same idea in growth rates (slide 9)")
- Suspicion: 4.2 carries two pictures in different axes (gap vs π, then Δy vs π), with two sliders widgets, an extra equation, a table and two questions, in one reveal step; a beginner may lose the link between "x = 0" and "Δy = g".
- Evidence: reading as a beginner; all numbers recompute (π = 2, 5, 8 for μ = 5, 8, 11 at g = 3; 6 + 0 − 2 = 4). The link is stated in one sentence (x_t − x_{t−1} = Δy_t − g).
- Confidence: low
- Suggested fix: split 4.2 into 4.2 (gap picture) and 4.3 (slide 9 in growth rates), renumbering history to 4.4; or leave as is.
- Tier 2: Not a defect: 4.2 is one idea (x = 0 at any π, then the same in growth rates), the link is stated, each part has its own figure and question, and 4.3 has its own step. Splitting would add a page for a low-confidence taste call. Kept as is.

### R39 · 2026-12-19 · 1.2 note 5.3 table vs "Level versus growth" bullet (King and Watson) · status: fixed
- Where: site/sergio/01-evidence/02-money-output.qmd, 5.3: table row "Boschen and Mills; King and Watson | permanent monetary shocks did not contribute to permanent shifts in US GDP", and the bullet below it saying King and Watson's evidence is "consistent with an effect on output".
- Suspicion: the page attributes opposite findings to King and Watson. Walsh p. 7 says Boschen and Mills concluded no contribution, "a result consistent with the findings of King and Watson (1997)", and, a paragraph later, that King and Watson's postwar US evidence "is consistent with an effect of money growth on real output". The table row lumps both under "did not contribute"; the lab (g5-level) repeats only the second reading.
- Evidence: read Walsh ch. 1 p. 7 (PDF 33) against the table and the bullet; both quotes are in Walsh, so the page cites correctly but does not reconcile them.
- Confidence: medium
- Suggested fix: table row = Boschen and Mills only ("permanent monetary shocks made no contribution to permanent shifts in US GDP"); move King and Watson to the level-vs-growth bullet only, or add a half-sentence saying Walsh reports both readings.
- Tier 2: Confirmed against Walsh ch. 1 p. 7 (PDF 33): Boschen–Mills made no contribution, 'consistent with the findings of King and Watson'; later King–Watson's postwar evidence 'is consistent with an effect of money growth on real output'. Table row now Boschen and Mills only, with Walsh's remark; the level-vs-growth bullet says Walsh reports both readings.

### R40 · 2026-12-19 · 1.2 notation for the average of output growth: ḡ (note) vs ȳ (lab, clip) · status: fixed
- Where: note 5.2 (eq-two-shocks, formulas.qmd, glossary.qmd) use $\bar g$; lab screen g5-sum ("$\Delta y - \bar y$") and the clip step 5 note ("ȳ = 3") use ȳ.
- Suspicion: same quantity, two symbols across the topic's pieces. ȳ also clashes with the log of output y used in 1.1 and in the Okun/gap sections.
- Evidence: grep of the three files; no number is affected.
- Confidence: medium
- Suggested fix: use ḡ everywhere. The lab edit is trivial; the clip label needs a re-render of t12.py Evidence (same audio), so it was not done at tier 1.
- Tier 2: ḡ now in lab g5-sum and in clip step 5 note; t12-evidence re-rendered, re-narrated (same audio), remuxed (3:30.6), frame at 120 s checked, poster unchanged.

### R41 · 2026-12-19 · 1.2 note page intro, line 23 (reveal order of the Predict) · status: fixed
- Where: site/sergio/01-evidence/02-money-output.qmd line 23 (the opening summary of the page): "...and what the data say, and why a flat cloud of inflation and output growth hides a short-run link."
- Suspicion: the page summary states the answer of the 5.1 Predict (a shapeless cloud) before the learner meets the question. Checklist: every predict question sits above the answer it reveals.
- Evidence: read line 23, then 5.1 Predict ("What do you expect to see?", answer: shapeless cloud). The lab's g5-predict has no such leak.
- Confidence: low (the intro is outside the step reveal and the page may be meant to preview)
- Suggested fix: "...and what the data say about money, inflation and output growth."
- Tier 2: Intro no longer states the Predict's answer: now 'what the data say about money, inflation and output growth.'

### R42 · 2026-12-19 · 1.2 lab lesson 5, g5-sum (answer on screen) · status: rejected
- Where: site/sergio/01-evidence/lab/02-money-output.qmd, screen g5-sum: the text shows "Sum of products = 1 + 1 − 1 − 1" and the full product row, then the task asks for ρ.
- Suspicion: the sum is shown as an expression, so the one remaining step is "0 over anything is 0"; the screen teaches rather than tests the new idea (ρ = 0 despite demand quarters). Low load, fine as a consolidation screen.
- Evidence: reading the screen next to g5-prod; the numbers are right (products 1, 1, −1, −1, ρ = 0).
- Confidence: low
- Suggested fix: leave as is, or remove the "1 + 1 − 1 − 1" expression and let the learner add the table row.
- Tier 2: g5-sum is a consolidation screen right after g5-prod; ρ = 0 despite demand quarters is the idea of g5-rule, not this screen, and the task still needs the covariance/correlation step. Kept as is.

### R43 · 2026-12-19 · 1.2 clip C5 t12-fisher, step 11 narration says "slide twenty seven" · status: fixed
- Where: manim/Fisher.txt line 32, manim/t12.py:1133 (comment) and the clip's step 11; transcripts "(11) Slide 27" in note, lab g6-watch and lecture page.
- Suspicion: the liquidity/Fisher slide is slide 28 of lecture1_2_2025.pdf ("28 / 46"; slide 27 is Eichenbaum 1992). Tier 1 fixed every written cite in note, lab and glossary to 28, but the rendered clip (audio and the transcripts that mirror it) still says 27 and the clip was not to be re-rendered.
- Evidence: pdftotext of pages 27, 28 of the slides.
- Confidence: high
- Suggested fix: change "twenty seven" to "twenty eight" in Fisher.txt (and any on-screen "slide 27"), re-render and re-narrate t12-fisher, then change "Slide 27" to "Slide 28" in the three transcripts.
- Tier 2: verified on the PDF (slide 28 is the liquidity/Fisher slide, 27 is Eichenbaum). Fixed SAY, Fisher.txt and the t12.py comment; clip re-rendered and re-narrated (4:16, -17.0 LUFS, peak -1.3 dB, only silence is the predict countdown); frame at 235 s checked; transcripts in note, lab and lecture now say Slide 28. Commit: see Review: tier 2 for 1.2 s5.

### R44 · 2026-12-19 · 1.1 note section 6.1 table vs section 6 clip and 7.3 (inconsistent five-country π) · status: rejected
- Where: site/sergio/01-evidence/01-money-inflation.qmd 6.1 table (μ 2..10, π 1, 2, 4, 5, 8) against the C4 clip transcript and 7.3 (μ 1, 3, 5, 7, 9; π 1, 3, 2, 5, 9, ρ 0.9).
- Suspicion: topic 1.1 uses two different "five countries" (note 6.1-6.3 vs clip/7.3). The 1.2 note used the second one while pointing to 6.1; Tier 1 re-pointed the 1.2 link to 7.3, but the 1.1 inconsistency itself is outside this piece.
- Evidence: reading both tables; 1.1 note 6.3 gives Σ(π-π̄)² = 30, the clip 40.
- Confidence: medium
- Suggested fix: decide in a 1.1 review whether note and clip should share one table.
- Tier 2: not an inconsistency for the learner: the 1.1 note introduces the clip as "a new set of five countries" and 7.3 explicitly points back to the clip's countries (μ 1, 3, 5, 7, 9; π 1, 3, 2, 5, 9). The 6.1–6.3 table (Σ(π−π̄)² = 30) is a different worked example. The 1.2 link already points to 7.3.

### R45 · 2026-12-19 · 1.2 lab g6-psi, task vs test · status: fixed
- Where: site/sergio/01-evidence/lab/02-money-output.qmd, screen g6-psi.
- Suspicion: the task says "until the fitted slope is 1.5" but the gate tests the slider ψ = 1.5, and the readout shows ψ; with noise 0.5 the fitted slope differs slightly from ψ (about 1.5 + a small sampling term), so a learner reading the green line is not told it is the slider that must be 1.5.
- Evidence: ran the helpers with the lab's seed 21: fitted slope at ψ = 1.5 is near, not exactly, 1.5.
- Confidence: low
- Suggested fix: reword the task to "Set ψ to 1.5 and watch the green line follow it".
- Tier 2: task reworded to "Set ψ to 1.5 and watch the green line follow it", matching the gate.

### R46 · 2026-12-19 · 1.3 §2.3 note and lab g2-walsh, "a test on new data" · status: fixed
- Where: site/sergio/01-evidence/03-granger.qmd, 2.3 "The US since 1960" paragraph ("so it is a test on new data [@walsh2017, ch. 1, pp. 9–10]"); lab/03-granger.qmd screen g2-walsh ("a test on new data").
- Suspicion: the cite is placed after an interpretation Walsh does not state. Walsh p. 9 only says the sample "starts after the Friedman and Schwartz study ends"; calling it a test on new data is the builder's gloss.
- Evidence: pdftotext of Walsh printed pp. 9–10 (PDF 35–36): the only statement is "so this figure starts after the Friedman and Schwartz study ends"; nothing says "test". The gloss is reasonable, not false.
- Confidence: low
- Suggested fix: write "so it is out-of-sample for their study (our reading)" or move the cite to the factual half of the sentence.
- Tier 2: confirmed against Walsh p. 9 (PDF 35): the cite now sits on the fact ("starts after the Friedman and Schwartz study ends") and the gloss is marked as ours: "so (our reading) it checks their claim on data they never saw" (note, now §2.4; lab g2-walsh). Commit 115a82c.

### R47 · 2026-12-19 · 1.3 note §2.2 load · status: fixed
- Where: site/sergio/01-evidence/03-granger.qmd, step "2.2 Who leads whom" (about 130 lines).
- Suspicion: one reveal step carries the lead-lag formula, an 10-row table with three lag columns, the product table, the pooled variable-lag table, two numq, a warning, and the widget with two figures. High cognitive load for a beginner in one "Continue" step; the pooled-episode table (episodes A and B) could be its own step "2.2b Long and variable lags".
- Evidence: reading the page at 1280 px (step 2.2 is the longest of the three steps); all numbers in it recomputed and correct (Python: sums 0/8/12, pooled 8/20/20/8 over 24, widget values 0.99/0.55/0.71/0.64/0.65).
- Confidence: low
- Suggested fix: split step 2.2 at "Long and variable lags" (the lab already separates them on screen g2-variable), or leave it, since the lab carries the pacing.
- Tier 2: agreed, one Continue step carried two ideas. Split at "Long and variable lags": new step 2.3 (#variable-lags: pooled table, numq ρ₃, widget with the spread slider), Friedman–Schwartz renumbered 2.4 (anchor #friedman-schwartz kept). In-page refs (2.3/2.4, pooled example link), lecture page links and checker STEPS 5 → 6 updated. Clip transcript has no section numbers; unchanged. Commit d7a7fda.

### R48 · 2026-12-19 · 1.3 note step 3.1 load · status: fixed (f165026)
- Where: site/sergio/01-evidence/03-granger.qmd, step "3.1 Where money comes from" (about 110 lines).
- Suspicion: one reveal step carries a four-part Basics callout (100% reserves, a lending bank with a balance sheet, the chain table, the geometric-series derivation), a numq, the full multiplier derivation (M/B), the "who sets each number" table and the Math/Economics table. For a beginner this is two ideas (banks create money; the multiplier formula) in one "Continue".
- Evidence: reading the step at 1280 px; all numbers in it recomputed and correct (800, 640, 512, 409.6, 1/0.2 = 5, (0.8+1)/(0.8+0.1) = 2, 1.41/0.62 = 2.27).
- Confidence: low
- Suggested fix: split at "The money supply in three numbers" (new step 3.2, rename the rest), as was done for 2.2/2.3, or leave it since the lab already paces it over 4 screens.
- Tier 2: Opus 5.5, 2026-12-19: agreed, two ideas in one Continue (banks create money; the multiplier and who controls it). Split at "The money supply in three numbers": new step 3.2 "The money multiplier: who controls money?" (#multiplier), inside/outside money, rate target, lend ahead and King–Plosser renumbered 3.3–3.6 (anchors kept). Intro roadmap, in-page refs, figure sentence (3.1–3.6), lecture page links, glossary multiplier link (#multiplier) and checker STEPS 12 → 13 updated. Lab has no section numbers; unchanged. Commit f165026.

### R49 · 2026-12-19 · 1.3 note 3.5 and lab g3-kp, King and Plosser's "test" · status: fixed (644e38e)
- Where: note 3.5 first paragraph ("In story A the central bank moves money, through the base: outside money should track output. In story B banks move money ... inside money should track output") and lab screen g3-kp (cite `[@king1984]`, no page).
- Suspicion: Walsh ch. 1 pp. 10-11 only says King and Plosser "showed that inside money ... is more highly correlated with output ... than is outside money" and interpreted it as endogenous banking-sector response. The framing as a test with two predictions (story A: base tracks output) is the builder's reading, and it is cited only to King and Plosser (1984) with no page, which was not opened.
- Evidence: pdftotext of Walsh printed pp. 10-11 (PDF 36-37): no statement of the two predictions.
- Confidence: low
- Suggested fix: mark the two predictions as "our reading of their idea" and cite Walsh p. 10-11 for the finding in the lab screen, or say "unverified" for the King-Plosser cite.
- Tier 2: Opus 5.5, 2026-12-19: confirmed against Walsh printed pp. 10–11 (PDF 36–37): only the comparison and the finding are stated. Note 3.6 now cites Walsh pp. 10–11 for the comparison and marks the two predictions "(our reading, not Walsh's words)"; lab g3-kp cites Walsh pp. 10–11 instead of the unopened @king1984 and marks "Why the split helps (our reading)". @king1984 stays in the note as the work Walsh names. Commit 644e38e.

### R50 · 2026-12-19 · 1.3 note 3.5 "Not the last word", unmarked gloss after the Coleman cite · status: fixed (4825519)
- Where: site/sergio/01-evidence/03-granger.qmd, "Banks that respond to the economy tend to follow it, so story B needs banks that see booms coming."
- Suspicion: this sentence follows the Walsh p. 11 cite and reads as Walsh's, but Walsh states only Coleman's result (M2 leads output; his model makes money correlate more with lagged output). The inference is the builder's.
- Evidence: Walsh printed p. 11 (PDF 37).
- Confidence: low
- Suggested fix: begin it with "Our reading:" (as was done for R46).
- Tier 2: Opus 5.5, 2026-12-19: confirmed, Walsh p. 11 (PDF 37) gives only Coleman's result. Sentence now begins "Our reading:". Lab g3-found and clip step 12 paraphrase Coleman's result ("money follows output" ≈ Walsh's "more highly correlated with lagged output"), no added inference; unchanged. Commit 4825519.

### R51 · 2026-12-19 · 1.3 clip C2 t13-reverse step 7 layout · status: fixed (7e2799c)
- Where: step 7 (Channel 1, rate target) at about 135 s; table starts about 8 px from the left edge of a 960 px preview frame (about 17 px at Full HD).
- Suspicion: the three-column table is left of the safe margin used by the other steps (step 11's table starts at about 30 px); nothing is cut, but it looks off-centre against the caption.
- Evidence: frame at 135 s viewed (table, card and caption all fully visible).
- Confidence: low
- Suggested fix: shift the table right in t13.py, re-render; only if the user cares (cosmetic).
- Tier 2: Opus 5.5, 2026-12-19: confirmed at 135 s (rule line ~15 px from the left edge; group off-centre). Table centre −3.6 → −3.0, card 3.9 → 4.0 in t13.py; re-rendered, narrated (cached audio), remuxed: margins now ~96 px left, ~85 px right, duration 4:14 (254.6 s), poster (step 10) unchanged. Commit 7e2799c.

### R52 · 2026-12-19 · 1.3 lab lesson 4 vs note §4.3 · status: fixed (0eb936a)
- Where: lab g4-normal/g4-solve/g4-sseu (world 1) vs note 4.3 Example 1
- Suspicion: the lab's world 1 (output copies money one quarter later, values ±4, so a₁ = 1, b₁ = 0, SSE 26.67 → 0) differs from the note's Example 1 (two quarters later, ±2, a₁ = b₁ = 0.67, SSE 6.67 → 1.33) and from the clip. Only g4-watch says the clip uses the note's numbers; the lab says "as in lesson 2" without flagging that the note differs.
- Evidence: recomputed both in Python: lab 48/48/32/32/48 → a₁ 1, b₁ 0, SSE 0; note 12/12/0/8/8 → 0.67/0.67/1.33. Both internally correct.
- Confidence: low
- Suggested fix: either align the lab world 1 with the note's example, or add one sentence on the first lab screen saying the lab uses its own scaled numbers.
- Tier 2: Opus 5.5, 2026-12-19: agreed only on flagging. The lab keeps its own numbers (lab rule) and "as in lesson 2" is right inside the lab (lesson 2's world is the one-quarter lag, ±4); lessons 2–3 already flag where the clip differs. Lesson 4's Watch screen said only "the note's numbers"; it now adds that in the clip money drives output two quarters later, not one as in this lab's world 1 (without giving away the 1.33 task). Recomputed both worlds: lab 32/48 → 0.67, SSE 26.67 → 0; note 8/12, a = b = 0.67, SSE 6.67 → 1.33. Commit 0eb936a.

### R53 · 2026-12-19 · 1.3 note §4.3 step load · status: fixed (f75b065)
- Where: site/sergio/01-evidence/03-granger.qmd, step 4.3
- Suspicion: one reveal step holds a Basics box on partial derivatives, four derivation steps, the SSE shortcut, Example 1 with two tables, a numq and a Math/Economics table; heavy for one "Continue".
- Evidence: reading end to end (about 190 source lines vs ~80 for 4.2).
- Confidence: low
- Suggested fix: split into 4.3 (derivation) and a new step for Example 1, renumbering 4.4 and the lecture/lab pointers.
- Tier 2: Opus 5.5, 2026-12-19: agreed, two ideas in one Continue (the method; then a worked world). Split after the SSE shortcut check: 4.3 keeps Basics, steps 1–4 and the SSE shortcut, ending with a one-line recipe; new step 4.4 "Example 1: when money drives output" (#money-drives) holds the tables, numq and Math/Economics table; holding-fixed becomes 4.5 (anchor kept). Intro roadmap (five steps), Predict explain (4.5), "Sections 4.3–4.4 fit both", clip caption range 4.1–4.5, lecture links, t13.py docstring and checker STEPS 18 → 19 updated. Lab has no section numbers; clip unchanged. Commit f75b065.

### R54 · 2026-12-20 · 1.3 note §5.1 widget fig-a-hat-dist vs text · status: fixed (98b57e4)
- Where: site/sergio/01-evidence/03-granger.qmd, §5.1 widget (`testSim(3, 0, adN, 1, 400)`) and fig-a-hat-dist caption
- Suspicion: the widget's regression includes a constant (K = 1 + 2p = 3, so n − K = 5 at n = 8), while the text and tables of §5.1–5.3 use K = 2 (no constant, n − K = 6) and the t-tails figure uses 6 degrees of freedom. The caption does say "regression of output on a constant, ...", but a reader may expect the widget's n = 8 case to be example 3's regression.
- Evidence: helpers.js `testSim` (`const K = 1 + 2 * p`); recomputed spreads at n = 8, 20, 40, 160: 0.56, 0.22, 0.13, 0.06 (seed 3), all match the claims in the text (0.33 "common" at n = 8: 53% of histories; almost never at 160: 0%).
- Confidence: low
- Suggested fix: add half a sentence after the widget ("the simulation also fits a constant, so it has one degree of freedom fewer than our hand example"), or leave as is.
- Tier 2 (Opus 5.5): fixed. Also a risk that readers compare the widget's spread (0.56 at n = 8) with 5.2's se 0.27; added after the widget: the simulated economy is not example 3 (own noise, a constant, 5 d.f. vs 6), read it for the pattern as n grows.

### R55 · 2026-12-20 · 1.3 note step 5.5 load · status: fixed (98b57e4)
- Where: site/sergio/01-evidence/03-granger.qmd, step 5.5 "The F-test" (lines about 1816-1926)
- Suspicion: one "Continue" holds the F formula and term table, the worked table, F = t², why test jointly, size and power with a three-control widget, the slide 46 / chi-squared paragraph, a Math/Economics table, a numq and the clip; heavy next to 5.1–5.4.
- Evidence: reading end to end (about 110 source lines against about 50 for 5.4).
- Confidence: low
- Suggested fix: split after "Why test jointly?" into 5.5 (F-test, F = t², joint) and 5.6 "Size and power" (widget, slide 46 in practice, numq, clip); update roadmap sentence, lecture links and checker STEPS.
- Tier 2 (Opus 5.5): fixed as suggested, except the slide 46 / chi-squared paragraph and the numq stay in 5.5 (they are about the F-test); 5.6 Size and power {#size-power} holds the size/power text, widget fig-f-sim, its Math/Economics rows and the clip. Roadmap (six steps), Section 5 in brief (size/power bullet), lecture link, glossary anchor, checker STEPS 26 updated.

### R56 · 2026-12-20 · 1.3 lab lesson 6, screen g6-same · status: fixed (1ef685f)
- Where: site/sergio/01-evidence/lab/03-granger.qmd, screen `g6-same` ("The same F")
- Suspicion: the screen does not stand on its own and gives its answer away. It shows no table or equation (it points to "last screen" and "lesson 4"), and its text states "this table gave b̂₁ = 0, â₁ = 1 and SSE 26.67 → 0" before asking "what is money's coefficient â₁?" (answer 1), so the task is a copy of the sentence above it (`_lab-rules.md`: show the inputs on the screen; no screen gives away its own answer).
- Evidence: reading the screen against `_lab-rules.md`; the hint "Same table, same regression: lesson 4's â₁" is the only thing the answer needs. Numbers themselves are right (world 1: S_m = 48, S_mm = 48 → â₁ = 1).
- Confidence: medium
- Suggested fix: show the 8-row table of story A/B again on this screen, drop "â₁ = 1 and SSE 26.67 → 0" from the intro (keep "lesson 4 fitted this table") and ask for â₁ (or for the F-test verdict) so the learner has to carry the result across.
- Tier 2: Opus 5.5, 2026-12-20: agreed. g6-same now shows the 8-row table and lesson 4's normal equations (32 = 48b₁ + 32a₁, 48 = 32b₁ + 48a₁), no longer states â₁ = 1; the task asks for â₁ with the hint to try b₁ = 0, hints and Show me rewritten on the screen's numbers. Lab walk 706/702 checks, 0 failed.

### R57 · 2026-12-20 · 1.3 note §6.1 second mcq · status: fixed (fe64a2a)
- Where: site/sergio/01-evidence/03-granger.qmd, 6.1, mcq after the Math/Economics table ("what would happen to F ... if the economists knew the story?")
- Suspicion: the question is not a prediction: the table right above it already lists story B's F = 24 (and SSE 6.67 → 1.33), so the answer is on the screen. The real predict-first moment for this idea is only in the clip (step 4) and the section's opening mcq.
- Evidence: the table "story A | story B" gives F = 24 for both; the mcq key (2) is the same number. Checklist: every predict question sits above the answer it reveals.
- Confidence: medium
- Suggested fix: move the mcq above the story A/B table (reveal the table after it), or turn it into a "what does this tell you" question that is not answered by a number in the table.
- Tier 2: Opus 5.5, 2026-12-20: agreed. The story B F question is now a Predict mcq placed before the sentence 'The Granger regression only sees the numbers' and the story A/B table; the old mcq at the end of 6.1 is removed (mcq key order unchanged).

### R58 · 2026-12-20 · 1.3 note §6.3 vs Walsh p. 13 · status: fixed (baaa031)
- Where: site/sergio/01-evidence/03-granger.qmd, 6.3 first paragraph and Example 5; lab screen g6-thermo; glossary "Thermostat problem"; clip step 11
- Suspicion: Walsh's thermostat example (ch. 1, p. 13) is about **nominal income** yⁿ in the St. Louis equation (1.1), not about real output and the Granger regression (1.2). The note says "a regression of output on money would not reveal ..." and cites p. 13 without saying so. The mechanism (policy responds to the error term, so m and u correlate) is Walsh's; the use with (1.2) is the builder's extension.
- Evidence: pdftotext Walsh PDF 39 (printed p. 13): "y^n would simply reflect the random control errors ... m and y^n might be completely uncorrelated, and a regression of y^n on m would not reveal that money actually played an important role"; the paragraph is about equation (1.1).
- Confidence: medium
- Suggested fix: add "Walsh makes the point for nominal income in the St. Louis equation (1.1); it applies equally to (1.2)" (one sentence, note and glossary), and keep the cite.
- Tier 2: Opus 5.5, 2026-12-20: confirmed in Walsh PDF p. 39 (printed p. 13): the example concerns nominal income in eq. (1.1). Added one sentence to note 6.4 (nominal income = price level × real output, his eq. 1.1; same argument for @eq-granger), a clause on lab g6-thermo and the glossary entry. Cite kept. Note: commit baaa031 also picked up the R60 step opening and the R59 transcript lines (shared keyword); revert R58–R60 together if ever needed.

### R59 · 2026-12-20 · 1.3 clip C5 step 3 · status: fixed (13bd329, transcripts in baaa031)
- Where: manim/t13.py scene Caution, step 3 (frame at about 41 s, 1.3 c5.3), caption under the cards "shift time by 2: t → t + 2"
- Suspicion: story B is m_t = y_{t+2}; to see it as y_t = m_{t-2} one replaces t by t − 2 (the lab and note say "replace t by t − 1"). "t → t + 2" reads as the opposite direction. During the morph, the story B card also shows "y_t = m_{t−2}" under the title "output is the cause", and a tall highlight box spans both cards and overlaps the story B title text.
- Evidence: frames at 41 s and 43.5 s of site/media/t13-caution.mp4 (box edge crosses "King–Plosser"); algebra: m_{t-2} = y_{(t-2)+2} = y_t.
- Confidence: low (the arrow may be read as "move the label by 2"; the box overlap is cosmetic)
- Suggested fix: caption "replace t by t − 2" and keep the box on the equation only; both need a re-render (Tier 2 decides if worth it).
- Tier 2: Opus 5.5, 2026-12-20: agreed, 't → t + 2' is the wrong direction for getting y_t = m_{t−2} from m_t = y_{t+2}. Caption now 'replace t by t − 2: m_{t−2} = y_t'; the pointer boxes only the morphed equation (no box across both cards or the King–Plosser title). Narration unchanged ('shift time by two' as speech is fine), so audio reused; re-rendered, narrated, remuxed, poster at 56 s; 3:21. Transcripts in note, lab and lecture updated. Frames at 38–43.5 s viewed; video check 0 failed.

### R60 · 2026-12-20 · 1.3 note step 6.2 load · status: fixed (39cea34, step opening in baaa031)
- Where: site/sergio/01-evidence/03-granger.qmd, step 6.2 {#third-variable}
- Suspicion: one "Continue" holds the Sims paragraph, the Basics on money demand, the model and its 8-row table, own-past drop-out, the no-rate test, the two-regressor formula and sums, "hold the rate fixed", the omitted-variable Basics, a Math/Economics table, a numq, the widget with a long caption and an mcq (about 150 source lines against about 60 for 6.1 and 6.3). Same pattern as R53/R55.
- Evidence: reading end to end; line counts of the three sub-steps.
- Confidence: low
- Suggested fix: split after the "Step 1" test into 6.2 (model and the false alarm) and 6.3 "Adding the rate" (step 2, omitted variable, widget), renumbering the thermostat 6.4 and updating roadmap, lecture links, glossary anchors and the checker's STEPS.
- Tier 2: Opus 5.5, 2026-12-20: agreed (same pattern as R53/R55). 6.2 keeps Sims, Basics money demand, example 4, the table, own-past drop-out, Step 1 (F = 12) and the ρ numq; new 6.3 'Adding the rate: money's coefficient falls to 0' {#adding-rate} opens with a recap of example 4 and holds Step 2, hold-fixed, omitted-variable Basics, Math/Economics table, widget and its mcq; thermostat becomes 6.4. Updated intro roadmap, Predict explain, common mistake, two-errors table, clip caption range, §7 references, Mermaid nodes, exam link, practice solution, lecture links, t13.py docstring, checker STEPS 32 → 33.

### R61 · 2026-12-20 · 1.3 note fig-caution-sim mcq explanation · status: fixed (60d3201)
- Where: site/sergio/01-evidence/03-granger.qmd, mcq after @fig-caution-sim, explanation "in A and B the share stays the same"
- Suspicion: "stays the same" is slightly too strong: in the widget with the default seed and n = 40, world A is 95% without the rate and 93% with it, B 100% and 100%.
- Evidence: `cautionSim(11, n, 200)` run in node: n = 20: A 66.5 → 64.0, B 93.0 → 91.0; n = 40: A 95 → 93, B 100 → 100; n = 80, 160: 100 → 100.
- Confidence: low
- Suggested fix: "stays about the same".
- Tier 2: Opus 5.5, 2026-12-20: confirmed with cautionSim(11, n, 200): A 66.5 → 64.0 (n 20), 95 → 93 (n 40); B 93 → 91, 100 → 100. Now 'stays about the same (at most 2–3 points lower)'.

### R62 · 2026-12-20 · 1.4 note step 2.2 load · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, step 2.2 {#rule}
- Suspicion: one "Continue" holds the rule equation, a notation warning, the term table, the anticipated/surprise split, the Basics Taylor rule, the 5-row table with its walk-through, a numq, an mcq and the Math/Economics table (about 110 source lines against about 60 for 2.1 and 2.3's first half). Same pattern as R48/R53/R55/R60.
- Evidence: reading end to end; line counts of the four sub-steps.
- Confidence: low
- Suggested fix: split after @eq-surprise (2.2 the rule and the split) and move the Taylor rule Basics and the table to 2.3 "A small table"; renumber 2.3/2.4 and update roadmap, lecture links, glossary anchors and the checker's STEPS.
- Tier 2: fixed (068e7d6). Agreed: one Continue held two jobs (define the rule, then compute with it). Split as suggested: 2.2 rule + split + Math/Economics table; new 2.3 "A small table: computing the split" {#rule-table} with the Taylor Basics, table, numq, mcq; old 2.3/2.4 → 2.4/2.5 (anchors #wages, #lucas kept). Updated §1 explain, §2 intro, "section 2.3" refs, clip caption 2.1–2.5, lecture links, glossary Taylor anchor, checker STEPS 7. Note check 0 failed, links 0 bad.

### R63 · 2026-12-20 · 1.4 clip C1 steps 6 and 11 (frames at 100 s and 190 s) · status: fixed
- Where: manim/t14.py scene Surprise, step 6 ("rules" panel) and step 11 (Lucas supply equation)
- Suspicion: the orange highlight box overlaps the text it should frame. Step 6: the box around "MPL = W/P" sits flush on the next line, and its lower edge touches the superscript e of "W = 10 × Pe". Step 11: the box around "(P − EP)" cuts through the α next to it.
- Evidence: frames at 100 s (1.4 c1.6) and 190 s (1.4 c1.11) of site/media/t14-surprise.mp4.
- Confidence: low (cosmetic; every symbol is still legible)
- Suggested fix: more padding and a small gap between the two lines of the rules panel; start the step 11 box after α. Needs a re-render (Tier 2 decides if worth it).
- Tier 2: fixed (a471d59). Both overlaps confirmed on frames (box covered the W and Pᵉ; box cut α). Rules card line gap 0.15 → 0.4, thin space after α, pointer buff 0.08 on both; re-rendered, narrated, remuxed (poster 135 s, 3:54 unchanged); new frames at 100 s and 190 s clear; video check 0 failed.

### R64 · 2026-12-20 · 1.4 note step 3.3 load · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, step 3.3 "Output under the rule" (about lines 708-812)
- Suspicion: one reveal step carries too much: the substitution derivation (8 aligned lines), the 5-row rule table with a long-way check, the no-rule comparison table, a numq on variances and the simulation widget with its follow-up paragraph.
- Evidence: counted on the page; every number in it recomputes correctly (34/5 = 6.8, 82/5 = 16.4, floor 10/5 = 2, numq 2), so this is load, not correctness. Compare R62 (step 2.2 split for the same reason).
- Confidence: medium
- Suggested fix: split into 3.3 output under the rule (derivation + rule table) and 3.4 compare and try other rules (no-rule table, numq, widget); renumber 3.4 to 3.5 and update the lecture-page links, checker STEPS, roadmap and in-brief pointers.
- Tier 2: fixed (05bab92). Agreed, same pattern as R62: one Continue did two jobs (derive output under the rule, then compare rules). Split as suggested: 3.3 derivation + rule table + 6.8; new 3.4 "Compare: no rule, the floor, other rules" {#compare-rules} restates the estimates, news and 6.8, then the held-money table, floor, numq, widget; 3.4 → 3.5 (#no-theory kept). Updated §3 roadmap, Predict explain (3.1–3.4 / 3.5), clip caption 3.1–3.5, lecture links, checker STEPS 13. No glossary anchor pointed at #output-rule. Note 0 failed, links 0 bad.

### R65 · 2026-12-20 · 1.4 note step 3.1 sentence about E[e²] · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, after @eq-aim-zero ("... the bottom row of the "average" column minus k²")
- Suspicion: the phrase is hard to follow. The table's first row is k = 0 (average 1 = E[e²] directly); "bottom row minus k²" works only as 5 − 4 = 1 for k = 2 and sends the beginner to the wrong row.
- Evidence: recomputed: k = 0 gives 1; k = 1 gives 2 − 1 = 1; k = 2 gives 5 − 4 = 1.
- Confidence: medium
- Suggested fix: "with e = ±1 it is 1: each row's average minus its k² gives 1 (top row: 1 − 0; bottom row: 5 − 4)".
- Tier 2: fixed (05bab92). Confirmed: pointing at the bottom row only is misleading. Now "with e = ±1 it is 1, and every row of the table agrees (its average minus its k²: 1 − 0, 2 − 1, 5 − 4)".

### R66 · 2026-12-20 · 1.4 lab g2-watch · status: fixed
- Where: site/sergio/01-evidence/lab/04-lucas.qmd, screen g2-watch
- Suspicion: the task (average squared miss of money held at 2) can be answered by reading the number 16.4 off the clip's own caption and step 11, so it tests attention, not understanding; the lab rules ask that a screen stand on its own and a clip screen's task is recall only.
- Evidence: clip step 11 caption "Money held at 2 scores 16.4"; the note computes it in 3.3. The hints already walk through 0, −3, 1, 6, 6.
- Confidence: low
- Suggested fix: ask for a variation not shown in the clip, e.g. money held at 1 (misses z + 2z₋₁ + 0: recompute) or the floor with c₁ = 2; or accept as a recall check.
- Tier 2: fixed (86dc72b). Confirmed, and worse than a readback: no earlier lesson-2 screen shows the held-money formula, so the screen did not stand on its own. Now the screen states the clip's 2 + zₜ + 2zₜ₋₁ → 16.4 and asks for money held at 1: 1 + zₜ + 2zₜ₋₁ = −1, −4, 0, 5, 5 → 67/5 = 13.4 (note the constant is 2 × 1 − 1 = 1, not 0 as the suggestion had). Hints for 16.4, 67, 12.4 (constant left out), 6.8. Lab 1280 full dot 271, 390 showme comma 267 checks 0 failed.

### R67 · 2026-12-20 · 1.4 note step 4.2 load · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, step 4.2 "Write world L in terms of money" (#substitute)
- Suspicion: one reveal step carries too much: the 15-line aligned substitution (eq. 1.6) with its line-by-line gloss, the coefficient map table, the "why each coefficient looks the way it does" list, the observational-equivalence definition callout, a numq (c₂ = 3) and the Math | Economics table. Same pattern as R62 and R64.
- Evidence: counted on the page; every number recomputes (c₂ = 0 − 2 × (−1) = 2, a₁ = −1, numq 1 + 2 = 3). Load, not correctness.
- Confidence: medium
- Suggested fix: split after the map table: 4.2 substitute and read off the map; new step "Why the coefficients look like that" with the list, the definition, the numq and the table. Renumber 4.3-4.5, update the lecture-page links, the checker STEPS, roadmap and in-brief pointers.
- Tier 2: fixed (ebabf2e). Agreed, same pattern as R62/R64: one Continue did two jobs (derive and read off the map, then explain it). The definition stays in 4.2, right after "exactly the same form" (and the glossary anchor #substitute still lands on it); new 4.3 "Why the coefficients look like that" {#why-map} restates the map and numbers, then the reasons list, numq c₂ 3 and Math | Economics. Old 4.3–4.5 → 4.4–4.6 (anchors kept); §4 roadmap, "(section 4.4)" in 4.5, lecture links, checker STEPS 19 → 21.

### R68 · 2026-12-20 · 1.4 note step 4.5 load · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, step 4.5 "The exam question" (#exam-proof)
- Suspicion: one step holds the proof (eq. exam-proof), the four-quarter table with the slope by hand, the general slope formula with its covariance and variance justification, a numq, the exam tip and the clip with its transcript.
- Evidence: counted on the page; the numbers recompute (sum m·y = 8, sum m² = 8, slope 1; 2 × 1/(3 + 1) = 0.5; cov(A, v) = 0 in the table, sum A·v = 1 − 1 − 1 + 1 = 0).
- Confidence: low
- Suggested fix: optional split into 4.5 the proof and table, and 4.6 the general slope formula, numq and exam tip (clip stays at the end).
- Tier 2: fixed (ebabf2e). Agreed: the proof with its table and the general slope formula are two steps of reasoning. 4.6 keeps the proof and the four-quarter table (slope 8/8 = 1); new 4.7 "How big is the slope?" {#slope-general} opens with why the slope is 1 and not d₀ = 2, then eq-exam-slope, numq 0.5, exam tip and the clip (caption now 4.1–4.7). Note 0 failed (21 steps), links 0 bad.

### R69 · 2026-12-20 · 1.4 lab g3-watch repeats g3-a1 · status: fixed
- Where: site/sergio/01-evidence/lab/04-lucas.qmd, screen g3-watch (and g3-a1)
- Suspicion: the watch task (a₁ = −d₀π₁ with π₁ = 0.8, d₀ = 2) is the same one-step computation as g3-a1 (a₁ = −d₀π₁, d₀ = 3, π₁ = 0.5), only with other numbers, so it tests recall of a formula the learner just practised, not the clip's content (the pause question c₂ is in the clip at step 7).
- Evidence: compared the two screens; both recompute (−3 × 0.5 = −1.5, −2 × 0.8 = −1.6).
- Confidence: low
- Suggested fix: ask for the clip's own idea instead, e.g. what the regression's c₂ becomes if the rule's π₂ changes from −1 to −2 (c₂ = 0 − 2 × (−2) = 4), or accept as a light check.
- Tier 2: fixed (b29d90e). Agreed: a₁ = −d₀π₁ was already practised on g3-a1. Rather than the suggested c₂ variant (which would repeat g3-c2 the same way), the screen now uses the clip's own exam table (step 12), restated on screen (A, v, m; d₀ = 2 → 8/8 = 1), and asks for the slope by hand with the lesson's d₀ = 3: y − y₀ = 3, −3, 3, −3, products 12, squares 8 → 1.5 (= 3 × 1/(1 + 1)). Hints for 1 (clip's d₀), 12 (no division), 3 (d₀). Lab 1280 full dot 402 and 390 showme comma 398 checks 0 failed; clipped 54 0.

### R70 · 2026-12-21 · 1.4 note step 5.4 load · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, step 5.4 "Checking for a structural break" (#structural-break)
- Suspicion: one reveal step carries too much: the Basics box (structural break, split-sample check, Chow test, eq-chow), the eight-quarter fit with two tables, SSE_R / SSE_U / F, the critical value and p-value, a numq, an mcq, the simulation widget and its follow-up paragraph. Same pattern as R62, R64, R67.
- Evidence: counted on the page; every number recomputes (36, 4, F 16, critical 6.94, p 0.012, numq 8, widget values 4.06 / 0.78 / 696 / 3.12 / 0.67 / 0.64 / 2.09 / 6.04 / 0.65 / 0.2). Load, not correctness.
- Confidence: medium
- Suggested fix: split after the F = 16 paragraph: 5.4 the Chow test by hand; new step "Reading a break" with the numq, the mcq and the widget; renumber 5.5 to 5.6 and update lecture links, checker STEPS, roadmap, in-brief pointers.
- Tier 2: fixed (ffcd9be). Agreed, same pattern as R62/R64/R67: one Continue did two jobs (run the Chow test by hand, then practise and read it). Split as suggested: 5.4 keeps the Basics box, the two tables and F = 16 > 6.94; new 5.5 "Reading a break" {#reading-break} restates the formula and the 36/4/16 result, then numq 8, mcq and the pcRegimeSim widget; 5.5 → 5.6 (#structural kept, glossary anchors unchanged). Updated §5 roadmap, clip caption 5.1–5.6, lecture links, checker STEPS 27 → 28. Note 144 ok 0 failed, lecture 0, links 927 0 bad.

### R71 · 2026-12-21 · 1.4 clip C4 step 12 (frame at 238 s) · status: fixed
- Where: manim/t14.py scene Lucas, step 12 (π − πᵉ view)
- Suspicion: after the shift, regime A's dots land exactly under regime B's, so only orange dots show and the viewer cannot see that both regimes moved onto the line (the caption says A moves down 2, B down 6).
- Evidence: frame at 238 s of site/media/t14-lucas.mp4 shows three orange dots on the line, no blue ones.
- Confidence: low (cosmetic; the numbers are the same in both regimes by design)
- Suggested fix: draw regime A's dots larger or ring them, or offset slightly; needs a re-render (Tier 2 decides if worth it).
- Tier 2: fixed (ffcd9be). Confirmed on the frame: only orange dots, so the caption's "both land on one line" could not be seen. A one-line change (regime B's dots scale to 0.55 as they move down), so worth the re-render: regime A now shows as blue rings round orange centres. Re-rendered, narrated, remuxed (poster 56 s, 260.05 s = 4:20 unchanged); frame at 238 s viewed; video check 0 failed.

### R72 · 2026-12-23 · 1.4 §6 the pre-Volcker estimate of 5 · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, §6 Predict ('Before that, a typical estimate from past data said ... about 5%') and its explain; §6.3 'Compare with the 5 that past data suggested'; takeaways 'against a predicted 5'; lab g5-volcker/g5-watch; clip C5 step 1 'Past estimates said each point costs five percent' and step 13
- Suspicion: The book does not say that the estimates made before Volcker were 5. The predict explain also adds that the old estimate 'was made while people expected high inflation to go on', and clip step 13 ('how belief makes a disinflation cheaper (Volcker: 2.8, not 5)') states as fact what Mankiw gives as one possible explanation.
- Evidence: Mankiw p. 414: 'Although estimates of the sacrifice ratio vary substantially, a typical estimate is about 5' (not dated; footnote studies are Okun 1978, Gordon and King 1982). p. 417: 2.8 'is smaller than the estimates made before Volcker was appointed'; 'One explanation is that Volcker's tough stand was credible enough'.
- Confidence: medium
- Suggested fix: Say that a typical textbook estimate is about 5 and that Volcker's cost was below the estimates made before his appointment; drop or soften 'made while people expected high inflation to go on' and the clip's closing line (needs a re-render).
- Tier 2: fixed (ec687eb). Agreed. Mankiw p. 414 gives 'a typical estimate is about 5' with no date; p. 417 says only that 2.8 is below the estimates made before Volcker, and offers credibility as 'one explanation'. Note Predict, explain, 6.3, 6.5, takeaways, topic summary, lab g5-volcker, lecture blurb and clip steps 1, 8, 10, 13 now say 'typical estimate'. What such estimates assume (adaptive expectations) is now cited to p. 527, which states it, and the 'unreliable' quote is attributed to advocates of rational expectations, as in the book. Clip re-rendered (249.3 s = 4:09, -17.2 LUFS, peak -1.3 dB), frames of all 13 steps viewed, transcripts and lengths updated in note, lab, lecture.

### R73 · 2026-12-23 · 1.4 note step 6.5 load · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, step 6.5 (#credibility)
- Suspicion: One reveal step carries Mankiw's two conditions, the credibility dial, a derivation, a table, the widget, the Lucas reading, a numq, three kinds of real-world evidence and a common-mistake box. Same pattern as R62, R64, R67, R70. Step 6.7 (table, reading, policy irrelevance, verdict table, two mcq, the clip) is also heavy.
- Evidence: Counted on the page; every number recomputes. Load, not correctness.
- Confidence: medium
- Suggested fix: Split 6.5 after the numq: a new step 'Real disinflations' (Volcker, hyperinflations, Ball, warning box); renumber and update lecture links, checker STEPS and the roadmap.
- Tier 2: fixed (ec687eb). Agreed. New 6.6 Real disinflations {#real-disinflations} (Volcker, hyperinflations, Ball, Walsh's caution, common mistake). The studies step was also split: 6.8 What the studies found (table, reading, Cover mcq) and 6.9 What it means for policy {#policy-matters} (policy irrelevance, sticky prices, verdict table, Mishkin mcq, clip); Barro's test is 6.7. Old anchors kept; roadmap, pointers, lecture links, clip docstring, glossary (policy irrelevance) and checker (STEPS 41, mcq order) updated. Also fixed: 'the last finding' pointed at wage flexibility, now 'the finding about speed'.

### R74 · 2026-12-23 · 1.4 §6 figures at 390 px · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, @fig-us-phillips and @fig-disinflation (also the lab charts g5-usyears, g5-credslider)
- Suspicion: On a phone the 600 px chart scales to about half size, so year labels, axis ticks and the legend words are barely readable.
- Evidence: Screenshots at 390 px: tick and dot labels about 5 px high. Nothing is cut or overlapping; older figures of the same width likely behave the same.
- Confidence: low
- Suggested fix: Set the Plot width from the container (width: Math.min(600, width)) here, or accept it site-wide.
- Tier 2: fixed (ec687eb). Fixed for the two note figures: width from the container, between 300 and 600 px, so text is full size at 390 px (viewed; desktop unchanged at 600). The first version, without the lower limit, gave a negative svg width while the page loads (caught by the lecture check). Lab charts left as they are: the readout under each gives the numbers. Older figures of topics 1.1-1.4 keep the fixed width: site-wide change, a separate job.

### R75 · 2026-12-23 · 1.4 §6.1 slider ends on a different number · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, step 6.1, readout above @fig-us-phillips
- Suspicion: The text says the correlation from 1970 is +0.54 (over 1970–1981), but a learner who drags the slider to its end (1985) reads −0.01 and may think the claim is wrong. The window ending in 1981 is not motivated.
- Evidence: Recomputed from helpers.usPhillips: 1960–69 −0.877; 1970–81 +0.536; 1970–85 −0.015.
- Confidence: medium
- Suggested fix: Add one sentence: stop the slider at 1981; from 1982 the Volcker disinflation (6.3) pulls inflation down while unemployment is high, which restores a negative slope.
- Tier 2: fixed (ec687eb). Agreed; recomputed 1970-81 +0.536, 1970-82 +0.317, 1970-83 +0.049, 1970-85 -0.015. 6.1 now says to stop at 1981 and why the later years pull the correlation back to about 0.

### R76 · 2026-12-23 · 1.4 §6.5 terms · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, §6.5 bullet list ('Four hyperinflations', 'OECD countries')
- Suspicion: 'Hyperinflation' and 'OECD' are used without a reminder on this page.
- Evidence: grep: hyperinflation appears before only as a parenthesis in 1.1 §3 ('50% and up', monthly not stated); OECD appears in 1.2 without a definition.
- Confidence: low
- Suggested fix: Add a short gloss at first use here.
- Tier 2: fixed (ec687eb). Fixed in 6.6: hyperinflation = above 50% per month (Mankiw ch. 5, p. 121, checked); OECD = a group of mostly rich market economies.

### R77 · 2026-12-23 · 1.4 lab g5-watch does not need the clip · status: fixed
- Where: site/sergio/01-evidence/lab/04-lucas.qmd, screen g5-watch
- Suspicion: The task is 5 × 6.7 − 19.0 with all three numbers on the screen, so it checks arithmetic rather than the clip (same pattern as R66, R69). It also repeats g5-volcker's numbers.
- Evidence: Screen read; 33.5 − 19.0 = 14.5.
- Confidence: low
- Suggested fix: Ask for something the clip adds, e.g. the ratio when people half believe the plan (8 → 2, λ = 2/3: 0.75).
- Tier 2: fixed (ec687eb). Agreed. The task is now a new case of the clip's credibility table: one third believed, expected 6, gap -6, ratio 1 (hints 1.5, 0.75, 0.5, 6).

### R78 · 2026-12-23 · 1.4 lab g5-studies uses βA without saying what it is · status: fixed
- Where: site/sergio/01-evidence/lab/04-lucas.qmd, screen g5-studies, feedback text ('In our notation βA = 0')
- Suspicion: The screen does not define βA; it relies on g5-barroa, two screens earlier (lab rule: every screen stands on its own). Only visible after answering.
- Evidence: Screen source read.
- Confidence: low
- Suggested fix: Write 'βA, the effect of anticipated money, is 0'.
- Tier 2: fixed (ec687eb). Fixed as suggested, in both the Barro and Mishkin feedback.

### R79 · 2026-12-23 · 1.4 'topic 1.5 (being built)' · status: fixed
- Where: site/sergio/01-evidence/04-lucas.qmd, last line of step 'Topic 1.4 in one view'
- Suspicion: Nothing of 1.5 exists yet, so 'being built' is not accurate; index.qmd says '1.5 next'.
- Evidence: No 05-*.qmd in site/sergio/01-evidence/.
- Confidence: low
- Suggested fix: Write 'Next: topic 1.5, vector autoregressions'.
- Tier 2: fixed (ec687eb). Fixed: 'Next: topic 1.5, vector autoregressions'.

### R80 · 2026-12-24 · 1.5 s1: serial independence is missing from the lab and clip · status: fixed
- Where: note §2.5 (#serial) vs lab/05-var.qmd and manim/System.txt
- Suspicion: Slide 19's term 'serially independent innovation' (surprises say nothing about the next one) is taught only in the note. Lab rule: a lab covers every section of its note; the lecture page says the clip explains §2.5.
- Evidence: grep 'serial' in lab/05-var.qmd and System.txt: no hits. The lab has habit/surprise and identification screens (g1-split, g1-mix) but none on serial independence.
- Confidence: medium
- Suggested fix: Add a short lab screen (and, if the clip is re-rendered for another reason, one sentence in step 8) on serial independence; or narrow the lecture page's section list.
- Tier 2: fixed (9d21c61). Agreed: slide 19's own term belongs in the lab and the clip. New lab screen g1-serial (after g1-high): errors of two VARs over nine quarters, A always flips sign, B is followed by +1 twice and −1 twice after either sign; recap amended. Clip step 10 now says and shows 'One surprise says nothing about the next: serially independent (slide 19)', so the lecture page's link to §2.5 holds. Note §2.5 adds that eight quarters are too few to check it in our table.

### R81 · 2026-12-24 · 1.5 lab g1-watch is a readback · status: fixed
- Where: lab/05-var.qmd, screen g1-watch
- Suspicion: The task asks for the two-ahead forecast (−0.4) that the clip shows in step 7 and that note §2.3 also works out, so it reads back a number (same pattern as R66, R69, R77).
- Evidence: Clip frame at 1:35 shows 0.5 × 0 − 0.5 × 0.8 = −0.4 and the table.
- Confidence: low
- Suggested fix: Ask for a new case of the clip's system, e.g. two ahead from (output −2, rate 2): one ahead (−2, 1.6), two ahead −1.8.
- Tier 2: fixed (9d21c61). Agreed. The Watch task is now two quarters ahead from the end of the clip's table (output −2, rate 2): quarter 9 is −2 and 1.6, quarter 10 is −1 − 0.8 = −1.8. Hints for −2, −0.2, −1, −0.8.

### R82 · 2026-12-24 · 1.5 lab g1-uy hint uses a number not on the screen · status: fixed
- Where: lab/05-var.qmd, screen g1-uy, hint for −1.5
- Suspicion: The hint says '0.5 − 2', but last quarter's output 2 is not shown on this screen (lab rule: every screen stands on its own; hints use the screen's numbers).
- Evidence: Screen source and screenshot: only the forecast 0.8 and actual 0.5 are shown.
- Confidence: low
- Suggested fix: Add 'last quarter output was 2' to the screen text.
- Tier 2: fixed (9d21c61). Agreed. The screen now states that last quarter's output was 2.

### R83 · 2026-12-24 · 1.5 lab: raw underscores u_yt, u_xt, SSE_R on screen · status: fixed
- Where: lab/05-var.qmd, screens g1-signs, g1-fwd, g1-fwdx, g1-ux, g1-uy, g1-high, g1-mix, g1-gr, g1-f, g1-react, g1-watch
- Suspicion: Plain-text equations show literal 'u_yt', 'u_xt', 'SSE_R', 'SSE_U', while the same symbols are typeset on other screens. Earlier labs use the same plain-text style, so this was not treated as a slip to fix.
- Evidence: Screenshots at 390 and 1280 px.
- Confidence: low
- Suggested fix: Use $u_{yt}$ in prose and <sub> in hint strings.
- Tier 2: fixed (9d21c61). Agreed for this lab: u and SSE subscripts are typeset (pandoc ~ ~ in prose, <sub> in strings); no raw underscore left on screen (only in the video fallback text). Labs 1.3 and 1.4 still have a few plain SSE_R / SSE_U; outside this piece, left as they are.

### R84 · 2026-12-24 · 1.5 clip steps 11 and 12: some numbers appear without their source · status: fixed
- Where: manim/t15.py, steps 11–12 (t ≈ 2:40–3:25)
- Suspicion: a₁ = 4/8, b₁ = 0/8 and b₂ = 16/20 appear with no table or caption showing where 4, 8, 0, 16 come from. In step 12 the '/6' in F (n − K = 8 − 2) is never said or shown, and 'SSE 7.2' is unexplained (manim rules: recall before reuse, never a bare result).
- Evidence: Frames at 3:03 and 3:24; narration in System.txt.
- Confidence: low
- Suggested fix: If re-rendered: add a line 'n − K = 8 − 2 = 6' and short labels on the sums.
- Tier 2: fixed (9d21c61). Agreed; clip re-rendered (3:39 → 3:54). Step 11: a₁, b₁, b₂ each shown as sum of products over sum of squares, voice 'the other three follow the same recipe'. Step 12: n − K = 8 − 2 = 6 shown, said and boxed with F = 30; '7.2 both times' shown and said as the rate's squared surprises. Transcripts updated in note, lab and lecture page.

### R85 · 2026-12-24 · 1.5 lab g1-react can be solved without reading the F-test · status: fixed
- Where: lab/05-var.qmd, screen g1-react
- Suspicion: The task is 'move the slider to the bank that ignores output' and the slider is labelled b₁, so b₁ = 0 is the answer on sight. F at b₁ = 0 and 0.1 is also identical (0.5), so the test itself does not separate them.
- Evidence: varSim(3, b, 100): F = 0.5, 0.5, 5.0, 15.6 for b₁ = 0, 0.1, 0.2, 0.3; crit 3.94.
- Confidence: low
- Suggested fix: Ask for something read from F, e.g. the smallest reaction at which output helps predict the rate (0.2).
- Tier 2: fixed (9d21c61). Agreed. The task is now the weakest reaction at which the test says output helps predict the rate: b₁ = 0.2 (F 5.0 > 3.94); at 0.1 and at 0 F is 0.5, and the feedback says a small F can hide a weak reaction (power). F values re-run from varSim.

### R86 · 2026-12-24 · 1.5 s2 clip t15-matrix: payoff has no "Now you can …" line · status: fixed (b6094c1)
- Where: manim/t15.py, MatrixForm step 15 (frame at 243 s)
- Suspicion: `_manim-rules.md` rule 8 asks for a final on-screen "Now you can …" line that answers the opening puzzle, plus one line on what comes next. Step 15 shows the decoded line, three labels and only the "Next: …" line.
- Evidence: frames at 229.5 s and 243.3 s; `grep -n 'Now you' manim/t15.py` finds it in class System only (clip C1 has it).
- Confidence: high (rule deviation; needs a re-render, so not fixed in Tier 1)
- Suggested fix: add e.g. "Now you can read slide 19's line." above "Next: …", with the same words in the voice, MatrixForm.txt and the three transcripts.
- Tier 2: Opus 5.6, 2026-12-24: fixed (b6094c1). Agreed. Step 15 now shows "Now you can read slide 19's line: two equations, any number of lags." above "Next: …", and the voice says it; script and three transcripts updated, clip re-rendered (4:10).

### R87 · 2026-12-24 · 1.5 s2 note §3.6 and lab g2-count: "80 observations" with 4 lags · status: fixed (b6094c1)
- Where: note 05-var.qmd §3.6 "Why it matters"; lab/05-var.qmd, g2-count `ok` message
- Suspicion: with 80 quarters of data and 4 lags the first 4 quarters have no complete past, so each equation is estimated on 76 observations (it is 80 only if there are data from before the sample). Topic §2.4 itself counts 8 observations from quarters 0–8.
- Evidence: 80 − 4 = 76; `lagSim` also keeps extra earlier quarters so that T rows remain.
- Confidence: low (a common rounding, but a beginner may count rows)
- Suggested fix: "about 80 quarters" / "80 observations (plus 4 earlier quarters for the lags)", or "76 usable observations".
- Tier 2: Opus 5.6, 2026-12-24: fixed (b6094c1). Agreed: with p = 4 the first four quarters only serve as lags. Note (now §3.7) and lab g2-count say 76 observations, and §3.8 says that T counts the quarters to fit, the same ones for every p.

### R88 · 2026-12-24 · 1.5 s2 clip t15-matrix: small labels · status: fixed (b6094c1)
- Where: manim/t15.py, MatrixForm: T(…, 22, …) labels (step 2 prices, step 5 "output's past / the rate's past", step 13 "equations / constant", step 14 footnote); slide tag 24
- Suspicion: `_manim-rules.md` asks for text of at least 26 px at 1280 wide so it reads on phones; these labels look clearly smaller, and at 390 px (video 339 px wide) they are hard to read.
- Evidence: frames viewed at 960 wide: the step 5 column labels and step 14 footnote are about half the caption's height. Pixel size not measured against the rule.
- Confidence: low (earlier clips may use the same sizes)
- Suggested fix: raise to 26–28 at the next re-render (with R86).
- Tier 2: Opus 5.6, 2026-12-24: fixed (b6094c1). Measured: size 22 has an em of 27.5 px at 1280 wide, so the 26 px rule was met, but the capitals are only about 20 px. All labels of size 22 and 24 in MatrixForm raised to 28; frames of all 15 steps show no overlap.

### R89 · 2026-12-24 · 1.5 s3 note §4.3 (hump needs persistence) · status: fixed (53215c8)
- Where: site/sergio/01-evidence/05-var.qmd, "A hump needs persistence on both sides" and the text under its table; takeaway "The hump"; lab g3-hump and recap
- Suspicion: "With both, new drag arrives before the old damage has healed" reads as if momentum on both sides is enough. It is not: with a₁ = 0.5 and a small b₂ there is no hump.
- Evidence: a₁ = 0.5, b₂ = 0.3: y = −0.5, −0.40 (first hit worst). With one surprise, y₂ < y₁ needs a₁ + b₂ > 1 (a₂ < 0, b₁ = 0). The lab slider (a₁ = 0.6) shows no hump for b₂ = 0.1–0.3.
- Confidence: medium
- Suggested fix: "With enough of both (here a₁ + b₂ above 1) …".
- Tier 2: Opus 5.6, 2026-12-24: fixed (53215c8). Agreed: y₁ = a₂ and y₂ = a₂(a₁ + b₂), so with a₂ < 0 and b₁ = 0 quarter 2 is lower only if a₁ + b₂ > 1. §4.3 now derives this in two lines (ours 1.3; b₂ = 0.3 gives −0.5, −0.4); takeaway, lab g3-hump and recap say 'enough of both'.

### R90 · 2026-12-24 · 1.5 s3 note §4.8 (no-feedback check) · status: fixed (53215c8)
- Where: note §4.8, "cancel v w (when neither is 0)" then "Check with no feedback"
- Suspicion: the equation is derived assuming v and w are both non-zero, then used for b₁ = 0, where the root r = a₁ belongs to the path with w = 0.
- Evidence: b₁ = 0, r = a₁: (r − b₂)w = 0 gives w = 0 when a₁ ≠ b₂.
- Confidence: low
- Suggested fix: one sentence: if w = 0 the two lines still give r = a₁ directly.
- Tier 2: Opus 5.6, 2026-12-24: fixed (53215c8). Agreed: a gap in the argument. §4.8 now says that w = 0 forces r = a₁ and b₁ = 0, and v = 0 forces r = b₂ and a₂ = 0, so both sides of the equation are 0 and it still holds.

### R91 · 2026-12-24 · 1.5 s3 note §4.8 ("strong feedback") · status: fixed (53215c8)
- Where: note §4.8, "With strong feedback no ordinary number solves" (and lab g3-stable "Strong feedback makes waves")
- Suspicion: waves start at a very weak reaction, not a strong one, so the word can mislead next to "a bank that reacts a bit steadies output".
- Evidence: left side minimum is −0.0225, right side −0.5 b₁, so there are no real roots once b₁ > 0.045. The lab's slider already has complex roots at b₁ = 0.25.
- Confidence: low
- Suggested fix: "Beyond a small reaction (b₁ above 0.045) …".
- Tier 2: Opus 5.6, 2026-12-24: fixed (53215c8). Agreed: waves start above b₁ = 0.045 (left side never below −0.0225). §4.8 was also overloaded, so it is split: 4.8 roots, new 4.9 'When feedback makes waves' (threshold, R as the root of the product of the roots, Chiang pp. 572–575 re-read, new numq b₁ = 0.9 → 0.92); the widget is now 4.10. Lab g3-stable: 'With feedback the response can move in waves'.

### R92 · 2026-12-24 · 1.5 s3 clip t15-irf step 10 (matrix) · status: fixed (53215c8)
- Where: manim/t15.py ImpulseResponse step 10
- Suspicion: the label "quarter 2: output, rate" sits over the whole A₀² matrix, and the step ends with the top row boxed. Only the right column is quarter 2 of the rate surprise.
- Evidence: frame at 151.9 s: label above both columns, box round (0.25, −0.65).
- Confidence: low
- Suggested fix: put the label over the right column only; needs a re-render.
- Tier 2: Opus 5.6, 2026-12-24: fixed (53215c8). Agreed. The label is now 'quarter 2', over the right column only; clip re-rendered, still 3:54.

### R93 · 2026-12-24 · 1.5 s3 clip t15-irf step 8 (column order) · status: fixed (53215c8)
- Where: manim/t15.py ImpulseResponse step 8 table
- Suspicion: columns are h, x, y, while every other table of the clip and note is h, y, x.
- Evidence: frames at 127 s against 112.8 s and 174.6 s.
- Confidence: low
- Suggested fix: use h, y, x at the next re-render.
- Tier 2: Opus 5.6, 2026-12-24: fixed (53215c8). Agreed. The step 8 table is now h, y, x; clip re-rendered.

### R94 · 2026-12-24 · 1.5 s3 lab g3-hump (tie at b₂ = 0.4) · status: fixed (53215c8)
- Where: lab/05-var.qmd, screen g3-hump
- Suspicion: at b₂ = 0.4 quarters 1 and 2 are equally low (−0.4), but the readout and ring name only quarter 1.
- Evidence: y = −0.4, then 0.6 × (−0.4) − 0.4 × 0.4 = −0.4.
- Confidence: low
- Suggested fix: say "quarters 1 and 2" for a tie, or accept it.
- Tier 2: Opus 5.6, 2026-12-24: fixed (53215c8). Agreed. A tie now reads 'quarters 1 and 2' and both points get a ring; checked at every slider value.

### R95 · 2026-12-24 · 1.5 s3 lab g3-cancel (x′ not defined) · status: fixed (53215c8)
- Where: lab/05-var.qmd, screen g3-cancel
- Suspicion: the screen defines y and y′ but uses x′ without saying it is the rate without the surprise.
- Evidence: screen text; the note says "with a prime for the rerun".
- Confidence: low
- Suggested fix: "Write output and the rate without the surprise with a prime (y′, x′)".
- Tier 2: Opus 5.6, 2026-12-24: fixed (53215c8). Agreed. The screen now defines y, x (with the surprise) and y′, x′ (without it).

### R96 · 2026-12-24 · 1.5 s3 lab g3-turn ("turn in quarter 3") · status: fixed (53215c8)
- Where: lab/05-var.qmd, screen g3-turn
- Suspicion: "Why does output turn in quarter 3?" can read as "the bottom is quarter 3"; the bottom is quarter 2 (g3-q3 says so).
- Evidence: y = −0.4, −0.44, −0.364.
- Confidence: low
- Suggested fix: "Why does output rise from quarter 2 to quarter 3?"
- Tier 2: Opus 5.6, 2026-12-24: fixed (53215c8). Agreed. The task is now 'Output falls until quarter 2. Why does it rise in quarter 3?'

### R97 · 2026-12-24 · 1.5 s3 lecture page (4.9 "in the lab") · status: fixed (53215c8)
- Where: lecture/05-var.qmd, section 3 intro, "(… and 4.9, build your own VAR, are only in the note and the lab.)"
- Suspicion: the lab has no build-your-own screen; it has one-slider screens (g3-hump: b₂, g3-stable: b₁).
- Evidence: lesson 3 screen list in lab/05-var.qmd.
- Confidence: low
- Suggested fix: "4.9 is only in the note; the lab has two sliders of its own".
- Tier 2: Opus 5.6, 2026-12-24: fixed (53215c8). Agreed. The lecture page says 4.4, 4.8 and 4.9 are in the note and the lab, and 4.10 (build your own VAR) only in the note.

### R98 · 2026-12-24 · 1.5 s3 note §4 Predict (option wording) · status: fixed (53215c8)
- Where: note §4, first mcq, option 3
- Suspicion: only the right option carries an explanation-like clause ("Quarter 2 or later, although the rate is already falling"), which gives a hint.
- Evidence: the three options' wording.
- Confidence: low
- Suggested fix: give all three a matching clause, or none.
- Tier 2: Opus 5.6, 2026-12-24: fixed (53215c8). Agreed. The options are now bare: quarter 0, quarter 1, quarter 2 or later.

### R99 · 2026-12-24 · 1.5 s4 clip t15-surprises step 3 (cues fire early) · status: fixed (bdedc56)
- Where: manim/t15.py, class PastSurprises, step 3 loop `("One", 1, 1) … ("one", 3, 4)`
- Suspicion: two products appear before the voice says them. "One" (#1) matches "that last one half" at 39.0 s, already past, so the product of u4 shows right after "weights" (about 53 s) instead of at "One" (54.6 s). "one" (#3) matches "minus one" (55.5 s), so the product of u1 shows before "one half" (56.4 s). This is the `until` trap in `_gotchas.md` (1.5 s4).
- Evidence: listed every cue with its word time from `manim/_build/audio/*.words.json`; only step 3 is wrong. Frame at 53.8 s already shows the u4 product.
- Confidence: high (timing); the visible effect is small (about 1.6 s and 0.4 s)
- Suggested fix: cue ("One", 2) for the first and ("one", 4) for the last (check the counts), then re-render, remux and recheck the frames.
- Tier 2: Opus 5.6, 2026-12-24: fixed (bdedc56). Confirmed from the cue times. Cues are now "One" #2 and "one" #4; every cue of the clip listed again with its neighbouring words: none early or late. Re-rendered (4:32).

### R100 · 2026-12-24 · 1.5 s4 lab g4-geom gives away g4-inverse's answer · status: fixed (bdedc56)
- Where: lab/05-var.qmd, screen g4-geom ("the weights are 1, 0.6, 0.36, 0.216, …"), two screens before g4-inverse, which asks for the weight on L³
- Suspicion: the answer 0.216 is printed on an earlier screen (checklist: no screen gives away a later answer).
- Evidence: screen texts; g4-inverse target 0.216.
- Confidence: high
- Suggested fix: end the list in g4-geom at 0.36 ("1, 0.6, 0.36, …"), or have g4-inverse ask for L⁴ (0.1296) with new hints.
- Tier 2: Opus 5.6, 2026-12-24: fixed (bdedc56). Agreed. The list in g4-geom stops at 0.36 and says each weight is 0.6 times the one before.

### R101 · 2026-12-24 · 1.5 s4 clip step 10 (rounded parts do not add to −2) · status: fixed (bdedc56)
- Where: clip caption and card, step 10: "−2.156 − 0.383 + 0.538 = −2"
- Suspicion: the numbers on screen add to −2.001. The note says "the parts add up exactly before rounding"; the clip and its transcript do not.
- Evidence: unrounded −2.15559 − 0.38281 + 0.53841 = −2.
- Confidence: low (cosmetic)
- Suggested fix: add "(rounded)" to the card, only if the clip is re-rendered anyway (R99).
- Tier 2: Opus 5.6, 2026-12-24: fixed (bdedc56). Agreed. The card says "parts rounded". Also: −0.383 and +0.538 appeared without their inputs (clip rule: highlight inputs with totals); the card now shows −0.008 − 0.125 + 0.25 − 0.5 and −0.008 + 0.546.

### R102 · 2026-12-24 · 1.5 s4 clip step 11 (−0.25 not recalled) · status: fixed (bdedc56)
- Where: clip step 11, "−0.65 = −0.25 − 0.5 × 0.8"
- Suspicion: −0.25 (the weight without rate momentum, step 7) comes back without a word on screen or in the voice saying what it is (`_manim-rules.md`, recall before reuse).
- Evidence: frame at 220 s; the narration of step 11 never names −0.25.
- Confidence: medium
- Suggested fix: a small label under −0.25 ("rate back at once").
- Tier 2: Opus 5.6, 2026-12-24: fixed (bdedc56). Agreed. Step 11 now says and labels what −0.25 is (Walsh's weight, no memory in the rate) and that −0.5 × 0.8 is the expected rate.

### R103 · 2026-12-24 · 1.5 s4 lab g4-watch (formula not explained on the screen) · status: fixed (bdedc56)
- Where: lab/05-var.qmd, screen g4-watch
- Suspicion: "0.5 × (−0.5) − 0.5 × 0.3" uses the note economy's numbers (0.6 and −0.4 everywhere else in the lesson) without saying which 0.5 is which, so the screen does not stand on its own. The task can also be done by substitution without watching.
- Evidence: screen text; `_lab-rules.md`, "Every lab screen stands on its own".
- Confidence: medium
- Suggested fix: "output keeps 0.5 of its past, the rate takes 0.5 off output: 0.5 × (−0.5) − 0.5 × b₂".
- Tier 2: Opus 5.6, 2026-12-24: fixed (bdedc56). Agreed. The screen now says what each 0.5 is and splits the weight into old damage and new drag before asking for 10%.

### R104 · 2026-12-24 · 1.5 s4 note §6.3 (symbols not all defined) · status: fixed (bdedc56)
- Where: 05-var.qmd, §6.3, the gloss "(Topic 1.4's letters: …)"
- Suspicion: y₀, a₁, c₁, c₂ and u are not defined on this page; a₁ here (effect of last quarter's money) also differs from the VAR's a₁ used just above.
- Evidence: the gloss names only m, z, a₀, π₁, π₂, v.
- Confidence: low
- Suggested fix: add them to the gloss and say a₁ is not the VAR's a₁.
- Tier 2: Opus 5.6, 2026-12-24: fixed (bdedc56). Agreed. The gloss is now a table of all letters, with a warning that this a₁ is not the VAR's a₁ and π is not inflation. With it the step was too long, so it is split: 6.3 derivation, 6.4 the giveaway.

### R105 · 2026-12-24 · 1.5 s4 note §6.4 ("no link" between the two surprises) · status: fixed (bdedc56)
- Where: 05-var.qmd, §6.4, "A first sign to look for" (0.6 − 0.6 + 0.2 − 0.2 = 0, "No link in this made-up table")
- Suspicion: the sum of raw products is 0, but the sample means of the surprises are not (u_y −0.125, u_x 0.5), so around the sample averages (how topic 1.1 computes a correlation) the covariance is 0.0625 and the correlation about 0.23.
- Evidence: recomputed from the eight quarters.
- Confidence: low (with the true means known to be zero, the raw products are a fair estimate)
- Suggested fix: add "(taking the true average of a surprise, zero, as known)".
- Tier 2: Opus 5.6, 2026-12-24: fixed (bdedc56). Agreed. The correlation around the sample means is indeed 0.23. The text now says that a surprise is zero on average in the long run, so the products are what counts.

### R106 · 2026-12-24 · 1.6 s1 clip step 9 (cue fires early) · status: fixed (35d0eaf)
- Where: manim/t16.py, step 9, `for w, occ, r in (("zero", 1, 1), ("one", 2, 2), ("two", 3, 4))`; site/media/t16-mixture.mp4, about 147–149 s
- Suspicion: ("one", 2) is the "one" of "The surprise is one again", said before the cue is reached, so `until` returns at once. The box on quarter 2's shock follows the box on quarter 1's at once, while the voice still says "zero" (`_gotchas.md`, 1.5 s4).
- Evidence: dry run of the scene with `until` logged: "one"#2 was 4.84 s in the past; every other cue of the clip is on time (worst −0.21 s). The line has "one" three times: "minus one", "is one again", "zero, one, and two".
- Confidence: high
- Suggested fix: ("one", 3, 2), re-render step 9.
- Tier 2: Opus 5.6, 2026-12-25: fixed (35d0eaf). Confirmed from the word times ("is one again" at 144.1 s, the right "one" at 149.3 s in the old clip). Cue is now ("one", 3); every cue of the new clip was listed with its neighbouring words, the latest is 0.24 s late.

### R107 · 2026-12-24 · 1.6 s1 clip step 13 (numbers without their source) · status: fixed (35d0eaf)
- Where: clip step 13 (206–228 s)
- Suspicion: the two output paths (0, −0.5, −0.65 and −0.5, −0.75, −0.775) appear with no equation, rate path or sum on screen. The VAR (y = 0.5y₋₁ − 0.5x₋₁, x = 0.8x₋₁) is never shown in this clip, so the viewer cannot see where any number comes from ("recall before reuse", "highlight the inputs with the result", `_manim-rules.md`; same kind as R84).
- Evidence: frames of step 13; manim/t16.py computes the paths from the matrix A and draws only the values.
- Confidence: high
- Suggested fix: a card with the two VAR equations and θ, and the sum for quarters 1 and 2 (0.5 × (−0.5) − 0.5 × 1; 0.5 × (−0.75) − 0.5 × 0.8), boxed with each result.
- Tier 2: Opus 5.6, 2026-12-25: fixed (35d0eaf). Agreed. Step 13 now shows the VAR of topic 1.5 as a card, the rate path 1, 0.8, 0.64, and both sums, boxed with their results; the voice says them. Step 11 had the same gap (it jumped to the solved formula): it now shows both lines of the mix and the substituted line. Re-rendered, 4:21; script, transcripts and lengths updated.

### R108 · 2026-12-24 · 1.6 s1 note §2.5 (policy shock not derived) · status: fixed (35d0eaf)
- Where: 06-identification.qmd, §2.5, Steps 1–3
- Suspicion: the steps derive e_y in full; the policy shock, which is what the topic is after, gets only "The same steps with the roles swapped give the policy shock". CLAUDE.md: "Never skip algebra steps in derivations". The lab (g1-steps) orders the e_x steps, but with another substitution (solve the first line for e_y) than the note.
- Evidence: page text.
- Confidence: high
- Suggested fix: write the three steps for e_x (as in g1-steps), and give e_y as the "same way" result.
- Tier 2: Opus 5.6, 2026-12-25: fixed (35d0eaf). Agreed. §2.5 derives e_x in full (same substitution as g1-steps), then e_y. As the step grew, the inverse matrix is now its own reveal step ("Undoing the mix with a matrix", no renumbering; note 12 steps) and the numeric check comes before it.

### R109 · 2026-12-24 · 1.6 s1 lab g1-predict and g1-same (answer given away) · status: fixed (35d0eaf)
- Where: lab/06-identification.qmd, g1-predict feedback ("behind three +1s there will be decisions of 0, 1 and 2"); g1-same
- Suspicion: the first screen's feedback states the answer of g1-same (checklist: no screen or hint gives away a later answer). g1-same also only asks to read the e_x column of a table, so it practises nothing.
- Evidence: screen texts. The note's Predict explanation gives the same three numbers, but has no later question on them.
- Confidence: medium
- Suggested fix: take the numbers out of the g1-predict feedback; make g1-same hide e_x and ask for it (from u_x − e_y in rows A, B, D).
- Tier 2: Opus 5.6, 2026-12-25: fixed (35d0eaf). Agreed. The numbers are out of all three g1-predict messages. g1-same hides e_x and asks for it from u_x and e_y; g1-hidden, which showed the same e_x column one screen earlier, now shows quarter C only.

### R110 · 2026-12-24 · 1.6 s1 lab g1-inverse (the screen does the task) · status: fixed (35d0eaf)
- Where: lab/06-identification.qmd, g1-inverse
- Suspicion: the screen prints the whole sum "1 × 1 + 0.25 × 1" just above "Type this sum", so the learner does not have to pick the row and column, which is the point. B⁻¹ and B are also shown one under the other with B second, and no words say which row and column to take beyond the printed sum.
- Evidence: screen at 390 and 1280 px.
- Confidence: medium
- Suggested fix: ask for the top left entry of B⁻¹B "before dividing by 1.25" and move the sum into the hint; or ask for another entry.
- Tier 2: Opus 5.6, 2026-12-25: fixed (35d0eaf). Agreed. The screen shows B⁻¹B as one product, works the top left entry as the example and asks for the bottom right one (1.25), with hints for the sign slip and the wrong column.

### R111 · 2026-12-24 · 1.6 s1 lab g1-same (columns not named) · status: fixed (35d0eaf)
- Where: lab/06-identification.qmd, g1-same
- Suspicion: the screen shows the table with e_y, e_x, u_y, u_x without saying which is which; only the previous screen does (`_lab-rules.md`, every screen stands on its own).
- Evidence: screen text: "The full table, u_x = 1 e_y + e_x".
- Confidence: medium
- Suggested fix: repeat g1-hidden's one-line gloss of the four columns.
- Tier 2: Opus 5.6, 2026-12-25: fixed (35d0eaf). Agreed. The gloss of the four columns is on the screen.

### R112 · 2026-12-24 · 1.6 s1 note §2.8 (output-shock weights asserted) · status: fixed (35d0eaf)
- Where: 06-identification.qmd, §2.8, "(The output shocks collect in the same way, with weights 1 and then a₁ⁱ(a₁ + a₂φ).)"
- Suspicion: one skipped step for the beginner: it is not said that age 1 has a₁ from the first sum and a₂φ from the second.
- Evidence: page text; the formula itself agrees with Walsh eq. 1.11 (p. 18).
- Confidence: low
- Suggested fix: add "(age 1: a₁ from the first sum, a₂φ from the second)".
- Tier 2: Opus 5.6, 2026-12-25: fixed (35d0eaf). Agreed. The two parts of age 1 (a₁ and a₂φ) are named, with the reason for each.

### R113 · 2026-12-24 · 1.6 s1 index ("section 2 of 5") · status: fixed (35d0eaf)
- Where: index.qmd, topic table, "1.6 Identification (section 2 of 5 so far)"
- Suspicion: the BUILD.md plan has §1–§6 for this note (§6 is the exam link and summary), so "of 5" may not match the page when it is finished.
- Evidence: BUILD.md, "BUILD: 1.6 Identification", items 1–4.
- Confidence: low
- Suggested fix: "(1 of 4 parts so far)" or "(sections 1–2 so far)".
- Tier 2: Opus 5.6, 2026-12-25: fixed (35d0eaf). Agreed, the plan has six sections. Now "(sections 1–2 so far)".

### R114 · 2026-12-25 · 1.6 s2 lab g2-sigma (the screen states its own answer) · status: fixed (3051d2d)
- Where: site/sergio/01-evidence/lab/06-identification.qmd, screen gate g2-sigma
- Suspicion: the task asks how many separate numbers such a matrix holds, but the first sentence says "The three numbers of the last screens ... are stored in" it.
- Evidence: screen text read; the answer 3 is printed above the box (cf. R110).
- Confidence: medium
- Suggested fix: name the entries without counting them, or ask about a larger case (e.g. which cells of the matrix must be equal).
- Tier 2: Opus 5.6, 2026-12-25: fixed (3051d2d). Agreed. The screen no longer counts or explains the repeat; it says what each off-diagonal cell averages and asks how many different numbers the four cells can hold. The reason (same product) is in the feedback.

### R115 · 2026-12-25 · 1.6 s2 lab g2-diag (the screen answers its own question) · status: fixed (3051d2d)
- Where: lab, gate g2-diag
- Suspicion: the screen says the shocks are independent, displays Σₑ with zeros off the diagonal and defines "diagonal", then asks which matrix is really the diagonal one.
- Evidence: screen text read; no thought is needed to pick Σₑ.
- Confidence: medium
- Suggested fix: ask before showing Σₑ with its zeros (give independence, let the learner type the off-diagonal entry, then meet the name), or ask what slide 22's claim would imply for the data (2, 5, 1).
- Tier 2: Opus 5.6, 2026-12-25: fixed (3051d2d). Agreed. The screen teaches Σₑ and the word diagonal, then asks what slide 22's claim would mean for the surprises (covariance 0, but ours is 1). Slide 21's sentence moved to the feedback.

### R116 · 2026-12-25 · 1.6 s2 lab g2-cross (independence not restated) · status: fixed (3051d2d)
- Where: lab, gate g2-cross
- Suspicion: the middle term averages to 0 only because the two shocks are independent; the screen does not say so (it was on g2-diag). `_lab-rules.md`: every screen shows what its task needs.
- Evidence: screen text and the 390 px screenshot: "independent" appears only in the feedback.
- Confidence: medium
- Suggested fix: add "(the two shocks are independent: their covariance is 0)" before the task, or ask which fact about the shocks removes the term.
- Tier 2: Opus 5.6, 2026-12-25: fixed (3051d2d). Agreed. Independence, with both averages 0, is stated before the task; the learner still has to link it to the product.

### R117 · 2026-12-25 · 1.6 s2 lab (no screen derives Σᵤ = BΣₑB′) · status: fixed (3051d2d)
- Where: lab lesson 2, gates g2-transpose and g2-bsb; note §3.5
- Suspicion: the note derives the one-line formula (E[uu′], reverse-order rule, five lines); the lab only uses it. `_lab-rules.md`: a lab covers every worked result of its note.
- Evidence: the lab has no u u′ and no E[...] anywhere.
- Confidence: medium
- Suggested fix: one screen: u = Be, so uu′ = B e e′ B′ (order the lines), then average. This is new content, so Tier 1 did not add it.
- Tier 2: Opus 5.6, 2026-12-25: fixed (3051d2d). Agreed, the lab rules ask for every worked result. New screen g2-line (order the four steps from uu′ to BΣₑB′); g2-bsb now uses lesson 1's economy, so it follows from g2-transpose and no longer shows Ben's 4.5 before g2-ben asks for it.

### R118 · 2026-12-25 · 1.6 s2 lab recap ("in the next build") · status: fixed (3051d2d)
- Where: lab, lesson 2 recap, last bullet
- Suspicion: "Next lesson (in the next build)" is developer wording shown to the learner; the note says "(Not on the site yet.)".
- Evidence: screen text read and 390 px screenshot.
- Confidence: high
- Suggested fix: "Next lesson (not on the site yet): φ = 0 or θ = 0?"
- Tier 2: Opus 5.6, 2026-12-25: fixed (3051d2d). Agreed. Now "(not on the site yet)".

### R119 · 2026-12-25 · 1.6 s2 clip step 6 (two equations appear without their algebra) · status: fixed (3051d2d)
- Where: manim/t16.py class Counting, step 6
- Suspicion: step 5 derives V{u_y} line by line; V{u_x} and the covariance then just fade in ("Do the same for ..."). The covariance has two cross terms and a mixed product, which a beginner may not see; the manim rules ask for equations that morph, not new lines appearing.
- Evidence: frames of step 6 viewed; only FadeIn of the two rows.
- Confidence: low
- Suggested fix: show the product (e_y + θe_x)(φe_y + e_x) once before the covariance row.
- Tier 2: Opus 5.6, 2026-12-25: fixed (3051d2d). Agreed. Step 6 now squares u_x and multiplies the two surprises out on screen, with the mixed products going to 0; script, transcripts and length (4:24) updated.

### R120 · 2026-12-25 · 1.6 s3 clip step 3 ("one quarter" label crosses the y axis) · status: fixed (edbc44a)
- Where: manim/t16.py, class Ordering, step 3 (`lt` brace and its label "one quarter")
- Suspicion: the label is centred on a one-quarter brace that is narrower than the text, so the y axis line runs through the word "one".
- Evidence: frame at about 61 s (end of step 3); the label starts left of the axis. The clip checks do not test overlaps. Not fixed by Tier 1: cosmetic, needs a re-render.
- Confidence: high
- Suggested fix: align the label's left edge to the brace and shift it right of the axis; re-render, remux, new poster not needed.
- Tier 2: Opus 5.6, 2026-12-25: fixed (edbc44a). Agreed. The label now starts right of the axis (left edge at the brace). Clip re-rendered, 5:08.

### R121 · 2026-12-25 · 1.6 s3 "inside lag" reduced to the time to decide · status: fixed (edbc44a)
- Where: note §4.6 Basics box and table, clip step 10, lab g3-lags and g3-period ("The bank can decide within a day"), glossary "Inside lag, outside lag"
- Suspicion: Mankiw's inside lag includes the time to recognise that a shock has occurred, not only to decide. "Less than a day" is only the decision and implementation; with data published late the bank's answer within a period is less certain than "within a quarter the bank can answer" suggests.
- Evidence: Mankiw ch. 18 p. 523: the lag "arises because it takes time for policymakers first to recognize that a shock has occurred and then to put appropriate policies into effect"; the same page: a central bank "can decide on and implement a policy change in less than a day". The note's definition ("between a shock and the policy action") is right and its monthly row mentions late figures, but the recognition part is not stated.
- Confidence: medium
- Suggested fix: one sentence in the Basics box: the inside lag also includes noticing the shock (data arrive weeks later), which is why monthly data make φ = 0 arguable.
- Tier 2: Opus 5.6, 2026-12-25: fixed (edbc44a). Agreed (Mankiw p. 523 re-read: first recognise the shock, then put policies into effect). The note's Basics box, the clip (step 10, voice and screen: "notice the shock, then decide in less than a day"; "the bank can probably answer"), lab g3-lags and g3-period and the glossary now include noticing the shock. The conclusion is unchanged: phi = 0 is doubtful with quarterly data, arguable with monthly data.

### R122 · 2026-12-25 · 1.6 s3 lab lesson 3 leaves out parts of note §4 · status: fixed (edbc44a)
- Where: lab lesson 3; note §4.2 and §4.4
- Suspicion: `_lab-rules.md` asks a lab to cover every section's methods and worked results. Lesson 3 never says "recursive" or "Cholesky", does not mention that software scales a shock to one standard deviation (note §4.4), and never solves for a shock variance from the three equations (§4.2 step 3, V{eₓ} = V{uₓ} − cov²/V{u_y}; numq 3.2). It gets V{eₓ} only from four leftovers.
- Evidence: grep of the lab for "Cholesky", "recursive", "standard deviation": no hit; screens g3-slope to g3-ann read.
- Confidence: medium
- Suggested fix: name "recursive VAR (Cholesky)" and the one-standard-deviation scaling on g3-order; one screen or a second box for the variance formula. New content, so Tier 1 did not add it.
- Tier 2: Opus 5.6, 2026-12-25: fixed (edbc44a). Agreed, the lab rules ask for full coverage. g3-order names the recursive VAR and the Cholesky decomposition; new screen g3-vexform solves for V{e_x} (3 - 0.25 = 2.75); new screen g3-sd scales to one standard deviation (-0.4 x 2.12 = -0.85). Lesson 3 has 27 screens, the lab 83.

### R123 · 2026-12-25 · 1.6 s3 note Mermaid flow (fig-which-restriction) is hard to read · status: fixed (edbc44a)
- Where: note §4.6, fig-which-restriction
- Suspicion: at 390 px the chart is shrunk until its text is a few pixels high; in dark mode the arrows are very faint.
- Evidence: figshots at 390 and 1280 px, dark. Probably the same for other Mermaid charts on the site (not checked here).
- Confidence: medium (390 px), low (arrows)
- Suggested fix: shorter node texts and fewer levels side by side, or let the chart scroll sideways on phones; arrow colour from the theme.
- Tier 2: Opus 5.6, 2026-12-25: fixed (edbc44a). Agreed. Flow rewritten with short node texts, boxes instead of diamonds and tighter spacing: at 390 px it is readable without scrolling. Site-wide dark-mode fix in styles.css (arrows #9aa0ab, dark background behind yes/no). The other Mermaid chart (1.3, fig-granger-read) had the same problem: it now scrolls sideways on phones.

### R124 · 2026-12-25 · 1.6 s3 clip step 12 reuses numbers without saying what they are · status: fixed (edbc44a)
- Where: manim/t16.py, class Ordering, step 12
- Suspicion: the step fades out the one-quarter equations, then uses × 4 (V{e_y}) with no label on screen or in the voice, and the response 0.25 with no sum shown. `_manim-rules.md` "Recall before reuse" (user rule, 2026-12-16). The 3 is named by the voice ("variance of policy shocks, three") but not on screen.
- Evidence: frame at the end of step 12 and the SAY line: "Output's own shocks work the same way, and add four point two five."
- Confidence: medium
- Suggested fix: a small "from before" card (V{e_y} = 4, V{eₓ} = 3, φ = 0.5) and the sum 0.5 × 1 − 0.5 × 0.5 = 0.25 next to the table.
- Tier 2: Opus 5.6, 2026-12-25: fixed (edbc44a). Agreed. Step 12 shows a "from before (Ben)" card (V{e_x} = 3, V{e_y} = 4, phi = 0.5, the output equation), which also serves as the legend, and works out 0.5 x 1 - 0.5 x 0.5 = 0.25 in the voice and on screen. Step 7 no longer starts with an empty screen.

### R125 · 2026-12-25 · 1.6 s4 lab g4-uhlig prints the answers above its own task · status: fixed (e141e95)
- Where: site/sergio/01-evidence/lab/06-identification.qmd, gate g4-uhlig
- Suspicion: the screen's text states all of Uhlig's restrictions ("the interest rate does not fall, prices do not rise, and nonborrowed reserves ... do not rise", "left output free") and then asks the learner to sort each variable by exactly that. The task is copying.
- Evidence: source and screenshot at 390 px (all three restrictions directly above the sort buttons).
- Confidence: high (that it gives the answer away); the best rewrite is a judgment call
- Suggested fix: ask first ("which way does a tightening push each of these, and which should he leave free?"), giving only what a tightening is and what nonborrowed reserves are; keep the restrictions for the feedback.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. The screen now explains what a tightening does (the bank sells bonds, banks pay with reserves they own, people spend less) and asks what to assume about each variable. Uhlig's own restrictions, with the Walsh cite, appear in the feedback. Hints rewritten to match.

### R126 · 2026-12-25 · 1.6 s4 clip step 8 uses B without ever saying what it is · status: fixed (e141e95)
- Where: manim/t16.py, class SignsBayes, steps 7–8
- Suspicion: the screen defines "A: the bank tightened" but never "B: output fell", yet shows Pr(A|B) and Pr(A ∩ B)/Pr(B). The voice does not name B or explain the bar or ∩ either. A beginner has to guess (CLAUDE.md: every symbol defined at first use).
- Evidence: frames of steps 7–8; the SAY lines for steps 7 and 8.
- Confidence: high
- Suggested fix: add "B: output fell" under the "A: ..." line (or to the yellow legend: "B, output fell: 35"), and "| = given, ∩ = and" by the formula card; re-render.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. Voice and legend name A and B, the voice explains the bar and points at it, Pr(A|B) appears only when it is named, and the theorem's card explains | (given) and the intersection sign (and). Clip re-rendered, 4:40.

### R127 · 2026-12-25 · 1.6 s4 clip steps 2 and 4 use the VAR without showing it · status: fixed (e141e95)
- Where: manim/t16.py, class SignsBayes, step 2 (y1 = 0.5θ − 0.5 × 1) and step 4 (paths to 6 quarters)
- Suspicion: the output equation y_t = 0.5 y_{t−1} − 0.5 x_{t−1} and the rate equation x_t = 0.8 x_{t−1} are never on screen or in the voice, so the two 0.5s and the paths come from nowhere (`_manim-rules.md`, recall before reuse).
- Evidence: frames of steps 2–4; only the theta formula has a "clip 2's data" card.
- Confidence: medium
- Suggested fix: a small "from before" card with the two VAR equations next to y1 = ... in step 2; re-render.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. Step 2 shows a card with both VAR equations and the voice derives 0.5 theta - 0.5 from the output equation; step 4 brings the card back before the paths are drawn. Clip re-rendered, 4:40.

### R128 · 2026-12-25 · 1.7 s1 · status: fixed (e141e95)
- Where: site/sergio/01-evidence/lab/07-var-evidence.qmd:42 (screen g1-setup), before g1-low
- Suspicion: The screen gives away the answer of a later question: its sort item "Output is lower in quarter 5" (marked found) names the quarter that g1-low, two screens later, asks the learner to find with the slider.
- Evidence: Read both screens; slide31.gdp has its minimum at quarter 5, and g1-low unlocks only at q === 5. Checklist Pass A step 5: no screen gives away a later question's answer.
- Confidence: high
- Suggested fix: Use a quarter that is not the answer, e.g. "Output is lower one year after the shock" (quarter 4).
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. The sort items now say 'one year after' and 'three years after the shock', so the low in quarter 5 stays for g1-low to find.

### R129 · 2026-12-25 · 1.7 s1 · status: fixed (e141e95)
- Where: manim/t17.py step 9 (clip t17-findings, c1.9); note §2.4 hand table
- Suspicion: The band table in the clip (quarter 2: -0.65, se 0.11; quarter 12: -0.11, se 0.08) carries no "illustrative" or "simulated" label on screen, and the next step shows real slide 31 data. Also, the "estimates" in the clip and in note §2.4 are the true responses of the simulated economy itself, so estimate and truth look like the same thing.
- Evidence: Viewed frames of step 9: title, caption, table, formula, number line; no label. Step 8 has "80 quarters each, simulated". Text fallback and note say illustrative. Recomputed: truth at quarters 2 and 12 is -0.650 and -0.114; simulated sd 0.111 and 0.079.
- Confidence: medium
- Suggested fix: Add a small "illustrative: our simulated economy" line to step 9 (re-render); say once that the estimate is taken to be equal to the truth for the example, or use one history's estimates.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. Step 9 now says and shows 'our own economy, 80 quarters (simulated, not US data)', and explains the standard error and the 95%. The note says that the estimates are set equal to the true responses for the example. Clip re-rendered, 4:33.

### R130 · 2026-12-25 · 1.7 s1 · status: fixed (e141e95)
- Where: lecture/07-var-evidence.qmd section 1; note "Section 2 in brief"
- Suspicion: Both list what the clip leaves out (2.3 and 2.6) and present 2.2 "Four charts" as covered, but the clip never shows the fourth chart, money (M2).
- Evidence: manim/t17.py S31 has only rate, gdp, prices; no frame or narration line mentions M2.
- Confidence: medium
- Suggested fix: Say that M2 is only in the note, or add it to the clip.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. Note brief and lecture entry now say that M2 (and, in the note, the bootstrap) is not in the clip.

### R131 · 2026-12-25 · 1.7 s1 · status: fixed (e141e95)
- Where: lab/07-var-evidence.qmd lesson 1
- Suspicion: The lab leaves out parts of the note: M2's response (the fourth chart, 2.2), the bootstrap and lopsided bands (2.4, 2.5), and that other studies find a smaller or larger share than 21% and 38% (2.7). The recap states the shares without "in one study".
- Evidence: Searched the 20 screens: no M2, no bootstrap, no Leeper-Sims-Zha or Romer-Romer. _lab-rules.md: a lab covers every section of its note (each idea and worked result).
- Confidence: medium
- Suggested fix: Add the money row to the g1-prices table, a sentence on the bootstrap in g1-gdpband, and "in one study; others find less, one finds more" to g1-share and the recap.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. Two new lab screens, g1-money (M2) and g1-boot (the bootstrap in order), other studies' shares in g1-share, recap extended; 22 screens.

### R132 · 2026-12-25 · 1.7 s1 · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd:48 (§2.1 table and "The restriction in words"); lab g1-setup
- Suspicion: The table lists GDP, GDP deflator and M2 as the other variables. These are the three other charts on the slide; the study's VAR may hold more (commodity prices, reserves), which matters for the price puzzle in §4. Separately, the slide's text restricts only output; that prices are held at 0 is inferred from the chart.
- Evidence: Slide 31 (image): four panels, text "Output does not react to money and interest rate in t". Walsh ch. 1 pp. 20-23 gives no variable list for Christiano et al. (1999), so this could not be checked.
- Confidence: low
- Suggested fix: Say "other variables shown on the slide" and that the slide's figure holds prices at 0 too.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. 'Other variables shown', plus a line that the slide does not say whether the VAR holds more; the slide's sentence is about output, its chart shows prices starting at 0 (slide 31 reread).

### R133 · 2026-12-25 · 1.7 s1 · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd:354 (§2.6)
- Suspicion: "Would another choice tell another story? Sims ran the same VAR for five countries" reads as the same VAR as slide 31, but the table just below shows a different one (monthly data, other variables, other restriction).
- Evidence: Walsh p. 20: separate VARs for each country with a common specification.
- Confidence: low
- Suggested fix: "Sims ran one common VAR specification on each of five countries".
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. Now: one VAR of his own, estimated separately for each of five countries (Walsh p. 20 reread).

### R134 · 2026-12-25 · 1.7 s1 · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd:364 (§2.6 note under the table)
- Suspicion: "An exchange rate" and "commodity prices" are not explained (basics-first rule). Commodity prices get a Basics block only in session 3.
- Evidence: Searched the note and glossary for a definition before this point in the topic: none in 1.7.
- Confidence: low
- Suggested fix: Add a few words of definition to the small note.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. Exchange rate and commodity prices are defined in the small note.

### R135 · 2026-12-25 · 1.7 s1 · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd:399 (§2.7)
- Suspicion: "Our own economy: 0% after one quarter, 15% after two, 42% after four" is Ben's story of topic 1.6 §4, but §2.4 just used "our own economy from topic 1.5", and the sentence does not say which story or link to it.
- Evidence: 06-identification.qmd §4.7-4.9: 0, 15, 32, 42% for Ben (Ann starts at 25%).
- Confidence: low
- Suggested fix: "You saw the same in Ben's story (1.6, section 4.7)" with a link.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. Names Ben's story and links to 1.6, section 4.9.

### R136 · 2026-12-25 · 1.7 s2 note · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd:476 (heading 3.1, above the Predict question)
- Suspicion: The heading "3.1 Money jumps, and the rate goes up" reveals the answer of the Predict question right below it (rate rises and output falls).
- Evidence: The heading and the question are in the same reveal step; _review-checklist.md Pass A: every predict question sits above the answer it reveals. The heading is also in the table of contents, and the lecture page lists it (section 2 links).
- Confidence: high
- Suggested fix: Neutral heading, e.g. "3.1 A jump in money" (anchor #m1-shock unchanged), and the same title in the lecture page link.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. 3.1 is now "A jump in money" (anchor kept), in the lecture link too.

### R137 · 2026-12-25 · 1.7 s2 lab · status: fixed (e141e95)
- Where: lab screen g2-volcker
- Suspicion: The screen asks why the rate ended lower but does not say that inflation came down (11.3% to about 3%); that fact appears only in the right option ("inflation and expected inflation had come down"), which also gives it away, and in the feedback.
- Evidence: _lab-rules.md: every screen shows what its task needs and teaches before asking. Screen text read at 390 and 1280 px: only the T-bill table.
- Confidence: medium
- Suggested fix: State the inflation figures (Mankiw ch. 11, p. 320) on the screen and shorten the right option to "The Fisher effect".
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. The screen states the inflation figures (Mankiw p. 320 reread) and names the two effects; the options are only "The liquidity effect" / "The Fisher effect".

### R138 · 2026-12-25 · 1.7 s2 lab · status: fixed (e141e95)
- Where: lab screens g2-wins and g2-rule
- Suspicion: Neither screen stands quite alone: g2-wins asks to compare "the liquidity effect" with "the Fisher effect" without saying that they are the change in r and the change in πe (that is on g2-path); g2-rule uses the variances V_d and V_s without saying what a variance is (g2-noise, just before, speaks of the standard deviation).
- Evidence: _lab-rules.md, rule 2026-11-22. Screens viewed.
- Confidence: low
- Suggested fix: One sentence on each: liquidity effect = fall in r, Fisher effect = rise in πe; variance = standard deviation squared (here V_d = 5 means typical size about 2.2).
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. g2-wins defines the two effects as the changes in r and πᵉ; g2-rule defines the variance (typical size 3 → variance 9).

### R139 · 2026-12-25 · 1.7 s2 note · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd §3.2, first "Your turn" (supply 104)
- Suspicion: The answer (2%) can be read off the last row of the money demand table right above, so no calculation is needed; the explanation says so itself.
- Evidence: Table rows 5, 4, 3, 2 with 98, 100, 102, 104.
- Confidence: low
- Suggested fix: Ask for a supply not in the table, e.g. 106 (i = 1), and update NUMQ in checks/part1-07-var-evidence-note.mjs.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. Now a supply of 106 → i = 1, not in the table; checker key updated.

### R140 · 2026-12-25 · 1.7 s2 note + lecture · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd "Section 3 in brief" and lecture page, section 2 intro
- Suspicion: Both say that the clips leave out only the general formula (3.5). Clip t17-liquidity also leaves out the three reasons for care in 3.7 (and Gordon and Leeper in 3.1).
- Evidence: manim/Liquidity.txt: step 12 covers the rate target only, step 13 is the payoff; no mention of 1979-82, 2008-15, the choice of measure or the rate not being pure. CLAUDE.md: lecture pages name what a clip leaves out (same kind of fix as in 1.6 s3).
- Confidence: medium
- Suggested fix: Add "and the three reasons for care (3.7)" to both sentences.
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed for the reasons for care: named in the note's brief and on the lecture page. Gordon and Leeper is a one-line aside, not listed.

### R141 · 2026-12-25 · 1.7 s2 note + lab · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd §3.7 warning 1
- Suspicion: "A VAR that looks only at the rate then sees no policy at all" (2008-15) is stronger than the source: Walsh only says the target stayed at 25 basis points while the Fed used other instruments. Lab g2-care repeats it in its feedback ("The rate then shows no policy at all").
- Evidence: Walsh ch. 1, p. 22 (PDF 48) reread. The claim is an inference; the actual funds rate still moved a little inside the target range.
- Confidence: low
- Suggested fix: "… sees almost none of what the Fed did."
- Tier 2: Opus 5.6, 2026-12-25: fixed (e141e95). Agreed. Walsh p. 22 only says the target was fixed while other instruments were used. Note and lab now say the rate "misses almost all of what the Fed did".

### R142 · 2026-12-25 · 1.7 s3 note + lab · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd §3.7 warning 3 ("after a rate rise, *prices* go up (section 4)"), above the §4.1 Predict; site/sergio/01-evidence/lab/07-var-evidence.qmd lesson 2 recap ("Then lesson 3, the price puzzle") and the lesson title above g3-predict
- Suspicion: The answer to both Predict questions (prices rise) is given away just before they are asked.
- Evidence: _review-checklist.md Pass A: every predict question sits above the answer it reveals. The 3.7 sentence says the answer outright; the name 'price puzzle' only hints at it.
- Confidence: medium (note), low (lab)
- Suggested fix: 3.7: end with 'That is where the next puzzle comes from (section 4).' without saying which way prices go.
- Tier 2: Opus 5.6, 2026-12-25: 3.7 now only says to look at what prices do; the lab lesson 2 recap likewise. The clip t17-liquidity gave it away too (last line, just above the Predict): now 'What do prices do?', re-rendered, 5:02. The names 'price puzzle' (section, lesson title) stay: it is the slide's term and does not say which way.


### R143 · 2026-12-25 · 1.7 s3 note + clip · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd §4.1 and §4.6 'What happened in real data?' against §2.6 (line about 374); clip step 9 'Sims added commodity prices and an exchange rate'
- Suspicion: §2.6 says Sims's specification *also included* an exchange rate and commodity prices; §4 then says all five countries show the puzzle and that it got smaller 'when Sims added' those two. A beginner reads this as a contradiction (was the puzzle there with them in or without them?).
- Evidence: Walsh ch. 1 p. 20 (common specification includes both) and p. 21 ('tend to become smaller but do not in all cases disappear when a commodity price index and a nominal exchange rate are included') both reread: the site follows the book, which does not explain the two versions.
- Confidence: medium
- Suggested fix: One sentence in 4.6, e.g. that Walsh compares versions without and with the two variables (the headline results of 2.6 are with them). Check what Walsh supports; do not claim more about Sims 1992 than the book says.
- Tier 2: Opus 5.6, 2026-12-25: Walsh p. 21 reread: the positive response in all five countries is set against results 'when' the two variables 'are included'. Note 4.1 and 4.6, clip step 9 and transcripts now say without / with. The index table and the text claim nothing more about Sims.


### R144 · 2026-12-25 · 1.7 s3 note + clip · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd §4.6 'they did not disappear in all five countries'; clip step 9 on screen 'smaller, but not gone in all five countries', narration and transcripts (note, lab, lecture) step 9
- Suspicion: Reads as 'it disappeared in none of the five'. The source says only that it does not disappear in every case.
- Evidence: Walsh p. 21: 'do not in all cases disappear'. Lab g3-tell already says it unambiguously ('does not disappear in every country'). Not fixed here: the clip needs a re-render.
- Confidence: medium
- Suggested fix: '... did not disappear in every country' in the note; same wording on the clip card and narration.
- Tier 2: Opus 5.6, 2026-12-25: 'in some countries it is still there' in note, lab g3-tell, clip card, voice and transcripts ('not in every country' can be misread the same way).


### R145 · 2026-12-25 · 1.7 s3 clip · status: fixed (e141e95)
- Where: manim/t17.py PricePuzzle steps 7 and 9
- Suspicion: Step 9 shows the rate's number +0.17 with no sums behind it (the note derives 256/1536); step 7 shows 16/20 = 0.8 with no label saying it is the slope of z on i.
- Evidence: Frames of every step viewed (stepframes, 48 frames). Earlier reviews had clips show their algebra (e.g. R107, R119).
- Confidence: medium (step 9), low (step 7)
- Suggested fix: Step 9: add the line 256/1536 = +0.17 (or the five sums). Step 7: prefix 'slope of z on i ='.
- Tier 2: Opus 5.6, 2026-12-25: Step 7: 'slope of z on i ='. Step 9: the five sums over eight quarters, the formula and 256/1536 = +0.17, with a new voice line; its columns, headed 'noise', show index readings and are now headed 'index'. Clip 4:56.


### R146 · 2026-12-25 · 1.7 s3 lab · status: fixed (e141e95)
- Where: site/sergio/01-evidence/lab/07-var-evidence.qmd screen g3-react (also g3-newsize)
- Suspicion: g3-react asks for the price change but shows only p = z − 0.4z (the old bank), not p = z − 0.4 × i; only the hint has the needed form. g3-newsize's plot depends on i = z + e and p = z − 0.4i, neither on the screen.
- Evidence: _lab-rules.md: every screen shows the formula its task needs. Screens viewed at 390 and 1280 px.
- Confidence: medium (g3-react), low (g3-newsize)
- Suggested fix: Add 'p = z − 0.4 × i' to g3-react (and one line with both equations on g3-newsize).
- Tier 2: Opus 5.6, 2026-12-25: Both equations now on g3-react and g3-newsize.


### R147 · 2026-12-25 · 1.7 s3 note + lab · status: fixed (e141e95)
- Where: fig-price-cloud (note §4.4) and the g3-newsize slider plot
- Suspicion: The fixed axis limits cut off some simulated quarters while the text says 120 are shown.
- Evidence: Computed from helpers.pricePuzzle: note widget (seed 11, x ±9) hides 2 dots at k = 1.75 and 6 at k = 2; lab plot (seed 7, x ±8) hides 2 at news size 3.
- Confidence: high (fact), low (matters)
- Suggested fix: Widen x to ±11 (note; extend the two lines to match) and ±10 (lab).
- Tier 2: Opus 5.6, 2026-12-25: Recomputed: largest |i| is 10.28 (note, k = 2) and 9.2 (lab, news 3). Axes now ±11 and ±10; the checker asks for all 120 dots.


### R148 · 2026-12-25 · 1.7 s3 note + lecture · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd 'Section 4 in brief' and the lecture page, section 4 intro
- Suspicion: Both say the general formula of 4.4 (and the brief: the bakery of 4.7) is 'in the note and the lab'. The lab has only the k = 1 form, Vz/(Vz + Ve) − 0.4 (g3-share), and a €200 firm, not the bakery.
- Evidence: Lab lesson 3 read screen by screen.
- Confidence: medium
- Suggested fix: '... are only in the note (the lab has the k = 1 form of the formula and its own firm).'
- Tier 2: Opus 5.6, 2026-12-25: Note brief and lecture page now say what is only in the note and what is also in the lab.


### R149 · 2026-12-25 · 1.7 s3 note · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd §4.4
- Suspicion: One reveal step carries a derivation, the slope formula, a slider, three special cases, a colour reading and a question; earlier parts split steps of this size (R91, R136-R141 round).
- Evidence: Read as a beginner at 390 px: about three screens of dense content before Continue.
- Confidence: low
- Suggested fix: Split with an unnumbered step before the widget.
- Tier 2: Opus 5.6, 2026-12-25: Split before the widget (unnumbered step 'From a bank that sleeps to one that wins'), with the V_z = 1 question moved above it. 4.6 had the same size: split too ('How good must the index be?'), its question moved up.


### R150 · 2026-12-25 · 1.7 s3 note · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd §4.8 'Hanson' and references.bib hanson2004
- Suspicion: Author name differs from the book: Walsh prints 'Hansen, M. S. 2004' (text and reference list); the site has 'Hanson, Michael S.'. Probably a misprint in Walsh (BUILD.md says so), but it cannot be checked against the course books.
- Evidence: Walsh reference list reread (pdftotext): 'Hansen, M. S. 2004'. The article itself is not in books/: unverified.
- Confidence: low
- Suggested fix: Keep 'Hanson' and add 'Walsh prints Hansen' once, or check the journal record.
- Tier 2: Opus 5.6, 2026-12-25: Checked outside the books: IDEAS/RePEc and EconBiz list Michael S. Hanson, JME 51(7), 1385–1413. The site's name is right; the note now says that Walsh prints 'Hansen'.


### R151 · 2026-12-25 · 1.7 s4 note §7 · status: fixed (e141e95)
- Where: site/sergio/01-evidence/07-var-evidence.qmd, practice solution, item 6 ("A central bank that follows a good rule would also have a share near zero")
- Suspicion: Wrong, and the opposite of §6.2. A share near zero needs small shocks relative to what is left of the news; a better rule shrinks the news part and *raises* the share.
- Evidence: ruleShare (recomputed): with the same shocks c = 0, 1, 2 give 9%, 29%, 100%. A perfect rule with any non-zero shock gives 100%. The share is zero only with no shocks, however good or bad the rule. The page's own MCQ in 6.2 says the best rule has the highest share.
- Confidence: high
- Suggested fix: "3% is the share of policy shocks. It says nothing about the rule: a bank that rarely surprises has a small share unless its rule removes almost all other movement, and a bank that never surprises has none, however good or bad its rule."
- Tier 2: Opus 5.6, 2026-12-25: Confirmed (shares 9, 29, 100% recomputed). Item 6 now says that the share of shocks says nothing about the rule, with a link to section 6.2.


### R152 · 2026-12-25 · 1.7 s4 note §6, lab lesson 4, clip t17-rules · status: fixed (e141e95)
- Where: note 6.1 ("its share ... is 0%. For all three banks") and the sentence under fig-rule-share ("the share is 0% for every rule, up to the perfect one"); lab g4-varsays and recap; clip step 6 (and both transcripts)
- Suspicion: For the perfect bank (c = 2, e = 0) output's variance is 0, so the share of shocks is 0/0, not 0%. §5.5 of the same page teaches that 0/0 has no value. The widget disagrees with the sentence below it: at c = 2 with shocks 0 it prints "none: nothing left to explain".
- Evidence: ruleShare(2, 0) returns share NaN; ruleShare(0, 0) and ruleShare(1, 0) return 0. Slide 33 itself only says e_x = 0, so "unimportant". The point of the section (the VAR attributes nothing to policy) holds; "0%" for the third bank does not.
- Confidence: medium (fact high; how much it matters is judgment)
- Suggested fix: At least make the sentence under the figure match the widget ("0% for every rule short of the perfect one; there nothing is left to explain"). Then either word the three-bank claim as "the VAR puts nothing down to policy shocks" or add that for c = 2 there is no variance to share out.
- Tier 2: Opus 5.6, 2026-12-25: Confirmed for the note (6.1, the sentence under fig-rule-share), the formula sheet and clip step 6: with c = 2 and e = 0 it is 0/0. All now say so, as do the three transcripts; the clip was re-rendered (3:34). Lab g4-varsays was right and stays: its bank c = 2 keeps a variance of 0.2, so 0/0.2 = 0%. Lab recap now says 'gets no credit'.


### R153 · 2026-12-25 · 1.7 s4 note §5.2, lab g4-cure, takeaways, glossary · status: fixed (e141e95)
- Where: note 5.2 "Two ways out. Both take the trend away" (straight after the Basics box, which says wandering series do the same harm), "Say what you did ... a time trend"; fig-var-checklist box "Growth rates, or a trend"; lab g4-cure item "Subtract a trend line ... helps: only the cycles are left"; glossary "Detrending"
- Suspicion: Subtracting a trend line does not protect against wandering (stochastic-trend) series, only against a steady trend. Also a *fitted* trend line does not leave exactly the cycles.
- Evidence: Recomputed on the page's own wanderPair, seeds 1-1000: levels |ρ| > 0.5 in 407 pairs, after removing a fitted linear trend still 183, changes 0. In the 8-quarter example a fitted line leaves y residuals 0.33, 0.52, -1.29, ... (ρ with m's residuals is still 0). Verbeek 9.2 names lagged values or first differences as the cures, not a time trend (pp. 352-353).
- Confidence: high (fact), medium (wording)
- Suggested fix: Say that a trend line works for a steady trend only; for a wandering series use changes or own lags.
- Tier 2: Opus 5.6, 2026-12-25: Confirmed (407 / 183 / 0 of 1,000 pairs recomputed; Verbeek pp. 352-353 reread). A trend line is now offered for steady growth only, in 5.2, the checklist, takeaways, exam solution, glossary, lab g4-cure and recap. The 183 is in the note. The slide 13 sentence now says only what the slide says.


### R154 · 2026-12-25 · 1.7 s4 lab lesson 4 · status: fixed (e141e95)
- Where: screen g4-forms (before g4-reduce1)
- Suspicion: The screen gives away the next question's answer: its VAR equation shows 1.1 y(t-1), and g4-reduce1 asks for exactly that coefficient. Its ok message even says "There is the 1.1 of the last screen".
- Evidence: Lab source read in order. _review-checklist.md: no screen gives away a later question's answer.
- Confidence: high
- Suggested fix: Write the reduced-form example with letters (a, b, c) or other numbers on g4-forms, or ask g4-reduce1 for a different rule; adjust the ok message.
- Tier 2: Opus 5.6, 2026-12-25: Confirmed. g4-forms now shows a, b, c in place of 1.1, 2.4, -0.4; the next two screens name a and b.


### R155 · 2026-12-25 · 1.7 s4 note §5.7 · status: fixed (e141e95)
- Where: fig-var-checklist, box 4 "Is one period shorter than the delay you assume?"
- Suspicion: Circular or unclear. With θ = 0 the delay one *assumes* is exactly one period. What matters (5.3) is whether output's *true* delay is at least one period.
- Evidence: Read against 5.3 and the MCQ under "What a false zero does".
- Confidence: medium
- Suggested fix: "4. Is one period short enough that output cannot react within it?"
- Tier 2: Opus 5.6, 2026-12-25: Confirmed. Box 4 now asks 'Is one period too short for output to react within it?'


### R156 · 2026-12-25 · 1.7 s4 note §5.2 and §6.4 · status: fixed (e141e95)
- Where: reveal steps 5.2 and 6.4
- Suspicion: Each step is very long for one reveal (5.2: table, two correlations, Basics, two ways out, second table, sum, numq; 6.4: Basics, three equations, symbol table, two-line substitution, coefficient table, three bullets, numq). Earlier parts split steps of this size (R149).
- Evidence: Read as a beginner.
- Confidence: low
- Suggested fix: Split with unnumbered steps, e.g. 5.2 before "Two ways out", 6.4 before "So put the first two lines into it".
- Tier 2: Opus 5.6, 2026-12-25: Agreed. Both split by an unnumbered step: 'Two ways out' and 'The rule moves into the past'. 55 steps in all.


### R157 · 2026-12-25 · 1.7 s4 lab g4-predict · status: fixed (e141e95)
- Where: lab screen "Predict: phones and coffee"
- Suspicion: States real-world facts (mobile phones in Japan, the price of a coffee in Lisbon "year after year", 1995-2010) with no source and no "illustrative" label.
- Evidence: No source in the course books or slides: unverified.
- Confidence: low
- Suggested fix: Make the two series openly invented ("suppose ...").
- Tier 2: Opus 5.6, 2026-12-25: Agreed. The two series are now openly invented, without place names or years.


### R158 · 2026-12-25 · 1.8 s1 clip t18-dsge step 1, step 7 · status: fixed (e141e95)
- Where: clip puzzle ("The bank does it anyway, everybody believes it, and the slump never comes"); note hook and lab are phrased as open questions.
- Suspicion: An invented outcome is told as something that happened; "illustrative numbers" only appears from step 2. It also sits uneasily with note 2.5 "In history, disinflations did cost output".
- Evidence: Frames of step 1 show a "what happened: no slump" card with no label; no source for such an episode in the slides or books cited.
- Confidence: medium
- Suggested fix: "Suppose ... " in the voice and an "imagined" label on the step-1 chart (needs a re-render).
- Tier 2: Opus 5.6, 2026-12-25: Agreed for step 1: the voice now says 'Imagine a central bank' and the chart is labelled 'an imagined story'; transcripts too. Step 7 stays: its numbers are worked out on screen and the clip labels them illustrative. No clash with note 2.5, whose warning box says when disinflation is free.


### R159 · 2026-12-25 · 1.8 s1 note §2.2 and §2.7, lab g1-general, g1-letters, clip step 10 · status: fixed (e141e95)
- Where: "+5, not only +2" given as the example of general equilibrium (also inside the 1960s model).
- Suspicion: The toy model is a Keynesian income multiplier with no supply side or market clearing; calling its solution "general equilibrium" may mislead. The note's own definition (all markets in equilibrium) is not what the example shows.
- Evidence: Chugh p. 151 defines GE as all markets simultaneously in equilibrium; p. 166 says the Keynesian frameworks built in wages and prices that may not clear markets. Mankiw p. 460 glosses GE as "everything depends on everything else", which the example does fit.
- Confidence: medium
- Suggested fix: Say it is the "everything depends on everything" half of GE, and that a DSGE model adds supply and market clearing.
- Tier 2: Opus 5.6, 2026-12-25: Confirmed. Chugh p. 151 and Mankiw p. 460 reread. The Basics box now says the tiny model shows only 'everything depends on everything else' and has no prices or wages that clear markets; table row 'in part'; lab g1-general feedback and clip step 10 changed to match.


### R160 · 2026-12-25 · 1.8 s1 note §2.4 · status: fixed (e141e95)
- Where: "'It was estimated. It worked for decades!' That is true"
- Suspicion: Unsupported as a claim about the expectations formula.
- Evidence: Chugh p. 167 says the macroeconometric frameworks seemed to work in the 1950s and 1960s; it says nothing about E pi = phi pi(-1).
- Confidence: low
- Suggested fix: "That has something to it: the models seemed to work in the 1950s and 1960s (Chugh p. 167)."
- Tier 2: Opus 5.6, 2026-12-25: Confirmed. The claim is now about the models of the time, cited to Chugh p. 167, not about the expectations formula.


### R161 · 2026-12-25 · 1.8 s1 clip step 2 · status: fixed (e141e95)
- Where: voice "Real models had hundreds of them."
- Suspicion: Overstates the source; the card on screen says "up to several hundred".
- Evidence: Chugh p. 165: "just a few to several dozen to several hundred".
- Confidence: low
- Suggested fix: "Real models had up to hundreds of them."
- Tier 2: Opus 5.6, 2026-12-25: Confirmed. The voice says 'up to several hundred', as on the card and in Chugh p. 165.


### R162 · 2026-12-25 · 1.8 s1 lab lesson 1 · status: fixed (e141e95)
- Where: recap ("rational expectations"); only the feedback of g1-letters names it.
- Suspicion: The term is never explained on a lab screen (lab rule: every screen stands on its own, terms defined where used).
- Evidence: grep of the lab: "rational" appears in the g1-letters ok message and the recap only.
- Confidence: low
- Suggested fix: One sentence on g1-letters or g1-which defining it.
- Tier 2: Opus 5.6, 2026-12-25: Confirmed. g1-letters defines rational expectations on the screen before the task.


### R163 · 2026-12-25 · 1.8 s1 lab g1-sticky · status: fixed (e141e95)
- Where: "that share of the 6% goes into output, the rest into prices"
- Suspicion: The screen hands over the answer rule (75% of 6 = 4.5) and does not show the two lines (p + x = 6, p = lambda x) it rests on.
- Evidence: Screen read at 390 and 1280 px; the formulas are only in the small note under the chart, partly.
- Confidence: low
- Suggested fix: Show the two lines and lambda = (1 - s)/s, and let the learner find s from them.
- Tier 2: Opus 5.6, 2026-12-25: Confirmed. The screen now shows p + x = 6 and p = λx with λ = (1 − s)/s, solves for x with s = 0.5 as the example, and the readout shows λ. The learner finds s = 75%.


### R164 · 2026-12-25 · 1.8 s1 note §2.5 table (also §2.7) at 390 px · status: fixed (e141e95)
- Where: table header "who forms E pi_t" / column "E pi_t"
- Suspicion: "E" and "pi_t" break onto two lines, so the header reads as two symbols.
- Evidence: 390 px screenshot.
- Confidence: low
- Suggested fix: Shorter headers ("who", "expected") or a non-breaking form.
- Tier 2: Opus 5.6, 2026-12-25: Confirmed. 2.5 headers are now who, expected, actual, gap (symbols in the small note); the 2.7 cell is in words. Looked at 390 px.


### R165 · 2026-12-25 · 1.8 s1 note §2.5 and §2.6 · status: fixed (e141e95)
- Where: reveal steps 2.5 and 2.6
- Suspicion: Very long for one reveal (2.5: two sums, equation, table, critique, widget, question, warning; 2.6: firm, table, derivation, two questions). Earlier reviews split steps of this size (R149, R156).
- Evidence: Read as a beginner at 390 px.
- Confidence: low
- Suggested fix: Unnumbered steps before "Move the slider" and before "It is the same equation as before".
- Tier 2: Opus 5.6, 2026-12-25: Agreed. Two unnumbered steps: 'Is the old model ever right?' (after 2.5) and 'What have we gained?' (after 2.6). 13 steps in all.

### R166 · 2026-12-25 · 1.8 s2 lab lesson 2 · status: fixed (e141e95)
- Where: lab/08-structural-models.qmd, screen g2-boxes (also g2-a2)
- Suspicion: The screen writes E Yₜ₊₁, uₜ and vₜ but explains none of E, u or v; E πₜ₊₁ is only explained one screen later. 'i.i.d.' (note 3.1 Basics) has no lab screen.
- Evidence: Read all 25 lesson-2 screens: g2-boxes defines Y, X and i only; _lab-rules.md wants every new symbol defined where it first appears.
- Confidence: medium
- Suggested fix: One line on g2-boxes: E = what people expect (best forecast), u and v = shocks nobody can foresee (average 0, say i.i.d.).
- Tier 2: Opus 5.6, 2026-12-26: Agreed. g2-boxes now says what E, u and v mean (drawn afresh each time, 0 on average: i.i.d.) and that the A's and B are numbers about people, the C's about the bank.

### R167 · 2026-12-25 · 1.8 s2 lab lesson 2 · status: fixed (e141e95)
- Where: screens g2-solvem and g2-c2
- Suspicion: '0.8 M = β M − 1' appears without saying that 0.8 M is expected inflation (r next year = 0.8 r, so E π = M × 0.8 r). The learner has to remember an earlier screen.
- Evidence: Screen text read at 390 and 1280 px; neither restates rₜ₊₁ = 0.8 rₜ.
- Confidence: low
- Suggested fix: Add 'people expect M × 0.8 r (r fades to 0.8 of itself)' before the equation on both screens.
- Tier 2: Opus 5.6, 2026-12-26: Agreed. g2-solvem and g2-c2 say that 0.8 of r is left next year, so people expect M × 0.8 r; g2-solvem also shows the line before dividing by r. Same gap closed in clip step 5.

### R168 · 2026-12-25 · 1.8 s2 note 3.5 · status: fixed (e141e95)
- Where: note §3.5, story steps 1–3
- Suspicion: The story ('at the old interest rate borrowing is now too cheap, spending pushes prices up') reads like a sticky-price story, while 3.2 assumes free prices and a real rate the bank cannot change. It is told without a source.
- Evidence: Compared 3.2 (assumption) with 3.5 and the 3.6 warning; Walsh p. 27 gives no such story.
- Confidence: low
- Suggested fix: Say it is a loose picture, or tell it through the Fisher equation only (lenders ask for r plus expected inflation).
- Tier 2: Opus 5.6, 2026-12-26: Partly. The story is consistent with free prices (the rate must cover the new real rate plus expected inflation), but it read like a sequence in time. 3.5 now says it is a chain of reasons, all at once; step 3 states where inflation settles.

### R169 · 2026-12-25 · 1.8 s2 note §3 · status: fixed (e141e95)
- Where: note §3.1 (B), §3.3 (M)
- Suspicion: M was money in topics 1.1–1.5 and B the matrix of u = Be in 1.6; here they mean other things and the note does not say so (it does for φ in section 2.3).
- Evidence: grep of the notes 01–06; no 'not money' / 'not the B of 1.6' sentence in §3.
- Confidence: low
- Suggested fix: One bracket in 3.1 and 3.3: 'this B / M has nothing to do with …'.
- Tier 2: Opus 5.6, 2026-12-26: Agreed. Brackets in 3.1 (B is not the B of 1.6; C₁, C₂ are not consumption of 2.1) and 3.3 (M is not money); also in lab g2-findm, clip step 4 and the glossary row.

### R170 · 2026-12-25 · 1.8 s2 note 3.9 and 3.7 · status: fixed (e141e95)
- Where: reveal steps 3.9 (and 3.7)
- Suspicion: 3.9 is very long for one reveal (table, two cases, Mankiw's story, quote, widget, question); earlier reviews split steps of this size (R165).
- Evidence: Read at 390 px: about three screens of a phone for one step.
- Confidence: low
- Suggested fix: Unnumbered step before 'The same line from another side'.
- Tier 2: Opus 5.6, 2026-12-26: Agreed for both. New unnumbered steps 'The general solution with our numbers' (after 3.7) and 'The same line from another side' (after 3.9, whose widget now sits with the table it belongs to). 15 steps in §3, 28 in all.

### R171 · 2026-12-25 · 1.8 s2 clip and 390 px tables · status: fixed (e141e95)
- Where: clip t18-two-rules steps 5, 11, 12; note §3.2 and §3.10 tables
- Suspicion: Some grey labels are small (T size 24: 'divide by r', the plot axis labels; 22: the Mankiw source line) against the 26 px rule in _manim-rules.md (compare R88). At 390 px '1 + 1.5 × 3 = 5.5' (3.2 Basics table) breaks over three lines and the header 'β = 1 + θ_π' (3.10) over two.
- Evidence: Frames at 960 px; manim/t18.py sizes; 390 px dark sheets. Nothing is cut (checkers pass).
- Confidence: low
- Suggested fix: Sizes 26+ in the scene at the next re-render; shorter cell ('5.5' with the sum in the text) and header ('β').
- Tier 2: Opus 5.6, 2026-12-26: Agreed. Clip labels at 26, clip re-rendered; the 3.2 table cell is 5.5 with the sum in the text; the 3.10 header is β with the formula in the note under the table.

### R172 · 2026-12-26 · 1.8 s3 lab lesson 3, "And forwards again" · status: fixed (e141e95)
- Where: site/sergio/01-evidence/lab/08-structural-models.qmd, screen gate="g3-forward"
- Suspicion: The screen does not stand on its own (_lab-rules.md): it shows M = 1/(β − g) but says neither what M nor β is (only the previous screen does), and its g has no "share of the real rate left each year" gloss.
- Evidence: Screen text read and viewed at 390 px dark.
- Confidence: medium
- Suggested fix: Repeat the one-line gloss from the screen before (M: inflation per point of the real rate; β: the bank's reaction; g: the share of the real rate left each year).
- Tier 2: Opus 5.6, 2026-12-26: Agreed. The screen now says what g, M and β are.

### R173 · 2026-12-26 · 1.8 s3 §4.7, clip step 10, lecture transcript · status: fixed (e141e95)
- Where: note §4.7 (#same-path); clip t18-estimate step 10
- Suspicion: The "share" is of two different things: the note's formula and table say share of spending bought on credit, the sentence under the table says "half of the people react strongly", and the clip says "share of the people × their reaction" and never mentions credit.
- Evidence: Note source; clip frames of step 10. The arithmetic holds under either reading.
- Confidence: low
- Suggested fix: One reading everywhere, e.g. "half of spending reacts twice as strongly" in the note, and the same in the clip at its next re-render.
- Tier 2: Opus 5.6, 2026-12-26: Agreed. One meaning everywhere, the share of spending on credit: note 4.7, clip step 10 (voice and labels, re-rendered), three transcripts, one choice in lab g3-silent.

### R174 · 2026-12-26 · 1.8 s3 note 4.1 question · status: fixed (e141e95)
- Found by: Tier 2 (Opus 5.6)
- Suspicion: Same numbers as exam practice (a) in section 5 (β 1.1, M 2 → g 0.6), so it gives that answer away.
- Evidence: Both questions read side by side.
- Fix: 4.1 now asks for β 1.2, M 2 → g 0.7.

### R175 · 2026-12-26 · 1.8 s3 lab g3-product · status: fixed (e141e95)
- Found by: Tier 2 (Opus 5.6)
- Suspicion: Uses σ in the likelihood formula; σ is only defined four screens later (g3-precise).
- Evidence: Lab source, screen order.
- Fix: σ glossed on the screen itself.

### R176 · 2026-12-26 · 1.8 s3 note 4.8 · status: fixed (e141e95)
- Found by: Tier 2 (Opus 5.6)
- Suspicion: One reveal held two topics: the comparison of the methods and the test of a new rule.
- Evidence: Read at 390 px.
- Fix: New unnumbered step "Finish the recipe: test a new bank"; 43 steps in all.

### R177 · 2026-12-26 · 1.9 s1 lab lesson 1 · status: fixed (8c6f8f8)
- Where: site/sergio/01-evidence/lab/09-event-studies.qmd, gate g1-known
- Suspicion: "If half of it is known, only half of each move is news" is not what the simulation or note 2.5 says: it is half of the variance of the bank's moves; a single move is not split half and half.
- Evidence: meetingSim draws expected and surprise as uncorrelated series with variances in the ratio known : (1 − known); note eq. attenuation uses V_u/(V_e + V_u).
- Confidence: medium
- Suggested fix: Say: if half of the variation in the bank's moves is foreseen, only half of it is news, and the slope is halved.
- Tier 2: Opus 5.6, 2026-12-26: fixed. The slider is a share of variance. Lab screen, its rule and note 2.5's slider sentence now say so, and the lab says why: the known part moves the dots left and right, not up and down.

### R178 · 2026-12-26 · 1.9 s1 note brief · status: fixed (8c6f8f8)
- Where: site/sergio/01-evidence/09-event-studies.qmd, Section 2 in brief, fourth bullet
- Suspicion: The bullet puts the formula β V_u/(V_e + V_u) next to "In our five meetings 0.09 instead of 0.4", as if the formula gave 0.09.
- Evidence: Recomputed: V_u = 150, V_e = 350, so the formula gives 0.4 × 0.3 = 0.12; 0.09 comes from cov(e, u) = −75 (note 2.5 says this in small print only).
- Confidence: medium
- Suggested fix: Drop the five-meetings sentence from that bullet or say that there the two parts are correlated, so 0.09 is not the formula's value.
- Tier 2: Opus 5.6, 2026-12-26: fixed. Recomputed: V_u 150, V_e 350, formula 0.12, table 0.09, cov(e, u) = −75. The bullet no longer puts 0.09 next to the formula; the small print in 2.5 gives 0.12 against 0.09.

### R179 · 2026-12-26 · 1.9 s1 lab lesson 1 · status: fixed (8c6f8f8)
- Where: site/sergio/01-evidence/lab/09-event-studies.qmd, gate g1-roll
- Suspicion: The screen says "On average about 3% a year" for rolling over and then asks what happens to a bond paying 2%, so the right option ("pays about 3%") is nearly given. Also "People sell it" assumes they already hold it (the note says nobody would buy it).
- Evidence: Screen text and options read at 390 and 1280 px.
- Confidence: low
- Suggested fix: Leave the average for the learner to work out; word the option as "Nobody buys it, its price falls until it pays about 3%".
- Tier 2: Opus 5.6, 2026-12-26: fixed. The average is no longer on the screen, the right option is now “Nobody wants it, so its price falls and its rate rises”, and 3% appears only in the feedback. The screen now teaches that a lower price means a higher rate before asking.

### R180 · 2026-12-26 · 1.9 s1 note hook · status: fixed (8c6f8f8)
- Where: site/sergio/01-evidence/09-event-studies.qmd hook and §1
- Suspicion: The hook says yields jump "within the hour", while the page's tables and clip use the change over the day of the meeting; the short window is the event study of section 3, not built yet.
- Evidence: Note §2.4 small print: "change of the bond yield on the day of the meeting".
- Confidence: low
- Suggested fix: "jump the same day".
- Tier 2: Opus 5.6, 2026-12-26: fixed. Hook now says “the same day”; “that afternoon” in 2.7 is “that day”.

### R181 · 2026-12-26 · 1.9 s1 note futures · status: fixed (8c6f8f8)
- Where: site/sergio/01-evidence/09-event-studies.qmd §2.3 Basics: futures
- Suspicion: The futures rate is presented as the forecast of the rate "for the time after the meeting". Real federal funds futures settle on the average rate of a month, and Kuttner (2001) rescales the change for the day of the month. The page does not say it simplifies.
- Evidence: From general knowledge of Kuttner's method; not checkable in the course books (Walsh p. 28 gives no detail) or slide 38. Unverified.
- Confidence: low
- Suggested fix: Add "(simplified)" and one sentence, or leave it.
- Tier 2: Opus 5.6, 2026-12-26: fixed. Checked by web search (Kuttner NY Fed staff report 99 and papers that use his method): the contract settles on the month's average rate and the change is scaled for the days affected. Not in the course books. One small-print sentence added under the Basics box; the example stays.

### R182 · 2026-12-26 · 1.9 s1 clip t19-surprise · status: fixed (8c6f8f8)
- Where: clip steps 5 and 7 (manim/t19.py)
- Suspicion: 150/1750 and 300/750 appear without the products and squares behind them, although the lecture comes before the lab and note.
- Evidence: Frames of both steps; `_manim-rules.md`, "Highlight the inputs with the result".
- Confidence: high
- Suggested fix: Show the sums.
- Tier 2: Opus 5.6, 2026-12-26: found and fixed. Both sums are on screen and in the three transcripts; narration unchanged.

### R183 · 2026-12-26 · 1.9 s2 clip t19-window · status: fixed (8c6f8f8)
- Where: clip steps 1–3 and 8 (manim/t19.py class Window, manim/Window.txt); transcripts in note §3, lab g2-watch, lecture clip 2
- Suspicion: The clip's one announcement has two sizes. Step 1 says the bank raises its rate by 0.4 points, and the chart keeps the label "surprise: +0.4 points" while step 2 reads 500 → 490 (−2%) off that day. Step 3 asks "Was all of that the bank?" and splits the same −2% with a surprise of 0.2 points (−1) plus a jobs report (−1). Step 8 returns to 0.4 ("Month one is our puzzle. The rise cost two percent"), where all of the −2% is the bank's. A learner cannot tell whether the surprise was 0.2 or 0.4.
- Evidence: Frames of steps 1, 2, 3 and 8; narration paragraphs 1–3 and 8. The note keeps the two apart (its predict has no size; 3.2 is a separate "Say α = −5" example; 3.4 month 1 is 0.4).
- Confidence: high (the two numbers), medium (how much it confuses)
- Suggested fix: Make step 3 clearly another day ("Take another meeting, with a surprise of 0.2") and drop "Was all of that the bank?", or keep 0.4 throughout.
- Tier 2: Opus 5.6, 2026-12-26: fixed. Step 3 is now "a different meeting" with its own line on screen (surprise +0.2 points, share prices −2%); 0.4 stays the puzzle of steps 1, 2 and 8. Voice, script and three transcripts changed.

### R184 · 2026-12-26 · 1.9 s2 note §3.4, month 1 · status: fixed (8c6f8f8)
- Where: site/sergio/01-evidence/09-event-studies.qmd §3.4, "Month 1 is the story from the beginning of this section"
- Suspicion: "the good news is also one reason why the bank raised its rate". In month 1 share prices do not change (a = 0), so in the bank's equation x = e + 0.2a the answer is 0 and the whole 0.4 is the bank's own move. The sentence holds only against the reduced form, x = (e + 0.2u)/2 = 0.2 + 0.2 (without the good news shares would have fallen and the bank would have cut back its rise). The page does not say this, and a beginner will read the structural equation.
- Evidence: Table in §3.4 (month 1: e 0.4, u 2, x 0.4, a 0) and both equations. Lab g2-month tells the mirror case (month 2) through the equation.
- Confidence: medium
- Suggested fix: "Without the good news shares would have fallen, and the bank would then have raised its rate by less (0.2, not 0.4)."
- Tier 2: Opus 5.6, 2026-12-26: fixed. In month 1 share prices end unchanged, so the bank answers nothing and x = e = 0.4; the text now says so and shows the answer in month 2, where it really happens (0.4 taken back). The same error stood in the explanation of the month-4 question ("half of it is the bank's answer", but a = 0): fixed too.

### R185 · 2026-12-26 · 1.9 s2 clip t19-window transcript, step 12 · status: fixed (8c6f8f8)
- Where: transcript in note §3 (#fig-t19-window), lab g2-watch and lecture clip 2
- Suspicion: Step 12 of the transcript leaves out the clip's answer to its own puzzle, which is both on screen and spoken: "a month: other news, and the bank answers / a day: little other news, no time to answer". The text fallback jumps to "Now you can check any event study".
- Evidence: manim/Window.txt paragraph 12 and the frames of step 12 against the three transcripts.
- Confidence: high
- Suggested fix: Start step 12 with "Why couldn't we see the rise? A month is long enough for other news, and for the bank to answer; in a day there is little other news and no time to answer."
- Tier 2: Opus 5.6, 2026-12-26: fixed. Step 12 of the three transcripts now gives the answer to the puzzle.

### R186 · 2026-12-26 · 1.9 s2 lab lesson 2, symbols · status: fixed (8c6f8f8)
- Where: site/sergio/01-evidence/lab/09-event-studies.qmd, gates g2-monthslope, g2-dayslope, g2-notime
- Suspicion: These screens do not stand on their own (_lab-rules.md). g2-monthslope uses x and a ("The researcher sees only x and a") without saying what they are; g2-dayslope uses x, a, e and u the same way; g2-notime speaks of x responding to a without saying that a is the change of share prices. The meanings are given only on g2-month.
- Evidence: Screens read at 390 px (dark).
- Confidence: medium
- Suggested fix: One small line on each: "x: change of the bank's rate (points); a: change of share prices (%); e: the bank's own move; u: other news".
- Tier 2: Opus 5.6, 2026-12-26: fixed. x, a, e and u are explained on g2-monthslope, g2-dayslope and g2-notime; g2-dayslope also restates the slope rule.

### R187 · 2026-12-26 · 1.9 s2 note §3.6 · status: fixed (8c6f8f8)
- Where: note §3.6
- Suspicion: "Bottom: the variance of the bank's moves" is not exact: V_e + k²V_u is that variance times (1 + 5k)², because the common bottoms were cancelled. The derivation also skipped the steps for a, x and (e + ku)².
- Evidence: algebra redone; frames and page read.
- Confidence: high
- Suggested fix: see decision.
- Tier 2: Opus 5.6, 2026-12-26: found and fixed: reworded (what makes the rate move; always positive, so the top decides the sign) and all algebra lines added.

### R188 · 2026-12-26 · 1.9 s2 clip t19-window, steps 3 and 5 · status: fixed (8c6f8f8)
- Where: clip t19-window, steps 3 and 5
- Suspicion: 0.5 × (−2) appeared with no source for 0.5 and −2, and the band used √days without saying why.
- Evidence: algebra redone; frames and page read.
- Confidence: high
- Suggested fix: see decision.
- Tier 2: Opus 5.6, 2026-12-26: found and fixed: step 3 says two units, half a percent each; step 5 shows "100 meetings, surprises ±0.1 points: standard error √days". Clip 4:19.

### R189 · 2026-12-26 · 1.9 s2 site/formulas.qmd, 1.9 · status: fixed (8c6f8f8)
- Where: site/formulas.qmd, 1.9
- Suspicion: The formula sheet gave the slope only for the illustrative −5.
- Evidence: algebra redone; frames and page read.
- Confidence: high
- Suggested fix: see decision.
- Tier 2: Opus 5.6, 2026-12-26: found and fixed: now in general form with α; V_e and V_u defined.

### R190 · 2026-12-26 · 1.9 s3 note §4.8, clip t19-ecb step 11 · status: fixed (8c6f8f8)
- Where: site/sergio/01-evidence/09-event-studies.qmd, 4.8 (opening paragraph and "It mixes news with old stories"); clip step 11 ("Later ones are mostly old stories"); lab gate g3-mix title
- Suspicion: the text reads the six "other" announcements as expected ones ("old stories"). Some were new measures: the group holds the 3-year loans of 8 Dec 2011 and the re-activation of the securities markets programme of 8 Aug 2011.
- Evidence: Moessner Table 1 (p. 484) and p. 486: "other" means every announcement that was not the first of an asset purchase programme. The paper does not say that they were expected.
- Confidence: medium
- Suggested fix: say that the first announcements of a purchase programme are the ones most likely to be surprises, and that the other six mix follow-ups with other measures.
- Tier 2: Opus 5.6, 2026-12-26: fixed; confirmed. Moessner p. 486 uses first announcements "to better capture the surprise components"; the study does not measure what was expected, and the six others include the three-year loans and the re-started securities markets programme. Note 4.8, its takeaway and the topic summary, lab (g3-mix title, g3-first, g3-limits, recap), clip steps 11–12, script and three transcripts now say "most likely to be news" and "follow-ups and long loans"; the note adds that "first" is only a stand-in for "surprise".

### R191 · 2026-12-26 · 1.9 s3 note §4, lab gates g3-predict and lesson 3, clip step 1 · status: fixed (8c6f8f8)
- Where: "buy bonds, with money that it creates" (note 4 and 4.1, lab, clip step 1 "new money")
- Suspicion: the ECB offset (sterilised) the money created by the securities markets programme, and announced the same for outright monetary transactions, so "with newly created money" may be wrong for 4 of the 10 days.
- Evidence: general knowledge only; neither the slides nor Moessner says it, and no course book page was checked.
- Confidence: medium
- Suggested fix: check a source; if confirmed, soften or add one sentence.
- Tier 2: Opus 5.6, 2026-12-26: fixed; confirmed for the government bond programmes. Lane (2012, p. 60, in `sergio/Texts to analyse/`): the liquidity created is "canceled out through offsetting sterilization operations". Web search agrees: ECB Annual Report 2010 (securities markets programme fully sterilised) and ECB press release of 6 Sept 2012 (outright monetary transactions to be fully sterilised). For the covered bonds of 2009 no source says that the money was taken back. So "with newly created money" stays in clip step 1, which is about 2009; the note's new step "Ten days" explains sterilisation with a cite to Lane, and lab g3-predict now says that a central bank can pay with money that it creates.

### R192 · 2026-12-26 · 1.9 s3 note §4.7 and brief, clip step 9, lab g3-stars · status: fixed (8c6f8f8)
- Where: note "Read one number aloud" ("In the five days around an announcement"), brief ("in five days"); clip column "after 5 days" and "After five days"
- Suspicion: the window is from day t − 1 to day t + 4: the event day and the four days after. "Around" and "after five days" suggest other windows.
- Evidence: Moessner p. 485; the note's own small print under the table states t + 4 and t − 1.
- Confidence: low
- Suggested fix: "over the five days that start with the announcement"; clip column "5-day window".
- Tier 2: Opus 5.6, 2026-12-26: fixed; confirmed (Moessner p. 485: y(t + 4) − y(t − 1)). Note 4.7, lab g3-stars, clip step 9 (caption, column "5-day window", voice) and the transcripts now say that the window is the announcement day and the four after it.

### R193 · 2026-12-26 · 1.9 s3 lab gate g3-nostar · status: fixed (8c6f8f8)
- Where: lab/09-event-studies.qmd, screen "No star"
- Suspicion: the screen uses |t| = 2.2/se without saying what t is (lab rule: terms are defined on the screen).
- Evidence: screen read at 390 and 1280 px; t was last taught in topic 1.3.
- Confidence: low
- Suggested fix: "t = estimate divided by its standard error".
- Tier 2: Opus 5.6, 2026-12-26: fixed; confirmed. The screen now says that t is the estimate divided by its standard error and that one star needs |t| above 1.64.

### R194 · 2026-12-26 · 1.9 s3 note §4.8, lab g3-first, clip step 11 · status: fixed (8c6f8f8)
- Where: note and clip (4 × 5.05 + 6 × 0.22)/10 = 2.15; lab g3-first (4 × 5.0 + 6 × 0.2)/10 = 2.1
- Suspicion: two results for the same sum, and the note and clip use 5.05 and 0.22 although their tables show 5.0 and 0.2.
- Evidence: recomputed: 2.152 and 2.12; both right for their inputs. Table 3 has 5.049 and 0.222.
- Confidence: low
- Suggested fix: say "unrounded" beside 5.05 and 0.22, or use the same inputs in all three.
- Tier 2: Opus 5.6, 2026-12-26: fixed; confirmed. All three use 5.05 and 0.22 (2.15) and say that these are the numbers before rounding to one decimal.

### R195 · 2026-12-26 · 1.9 s3 glossary "Asset purchases" · status: fixed (8c6f8f8)
- Where: site/glossary.qmd
- Suspicion: the cite "Mankiw ch. 4, p. 96" closes a definition that includes "when its short rate is close to zero"; that page does not say this.
- Evidence: pdftotext of PDF page 136 (printed 96): long-term bonds bought to keep prices up and long rates down; nothing about a zero short rate.
- Confidence: low
- Suggested fix: move the cite after "yields down", or cite a page on the lower bound.
- Tier 2: Opus 5.6, 2026-12-26: fixed; confirmed. Mankiw p. 96 stays for the purchases and low yields; Mankiw ch. 12, p. 350 (PDF text read: rate cut to 0–0.25 percent, then quantitative easing) added for the short rate close to zero, in the glossary and in note 4.1.

### R196 · 2026-12-26 · 1.9 s3 note §4 opening · status: fixed (8c6f8f8)
- Where: site/sergio/01-evidence/09-event-studies.qmd, "A newspaper writes: ..."
- Suspicion: an invented quotation from an unnamed newspaper is not marked as imagined (compare R158).
- Evidence: no source given; the section is otherwise on real data.
- Confidence: low
- Suggested fix: "Imagine a newspaper that writes".
- Tier 2: Opus 5.6, 2026-12-26: fixed; confirmed. "Imagine a newspaper that writes".

### R197 · 2026-12-26 · 1.9 s3 note §5, practice solution (b) · status: fixed (8c6f8f8)
- Where: "(A smaller part would remain for shares whose profits come sooner.)"
- Suspicion: a beginner cannot tell what "a smaller part would remain" means. The intended point seems to be that shares with earlier profits gain less.
- Evidence: page read.
- Confidence: medium
- Suggested fix: "Shares whose profits come sooner would gain less."
- Tier 2: Opus 5.6, 2026-12-26: fixed; confirmed. "Shares whose profits come sooner would gain less."

### R198 · 2026-12-26 · 1.9 s3 note §4.8, five-day window · status: fixed (8c6f8f8)
- Where: note §4.8, five-day window
- Suspicion: The verdict "5 basis points are still only 0.05 points" left out the largest numbers of the study, and the small print named only one of two significant negative numbers of the others.
- Evidence: Moessner Table 3: five-day window, first 10.927*** at two years; others −6.130** (one year) and −4.765** (two years).
- Confidence: high
- Suggested fix: see decision.
- Tier 2: Opus 5.6, 2026-12-26: found and fixed: the small print now gives 10.9*** and −4.8** at two years, and the verdict says that even 10.9 is only 0.11 points.

### R199 · 2026-12-26 · 1.9 s3 clip t19-ecb, step 4 · status: fixed (8c6f8f8)
- Where: clip t19-ecb, step 4
- Suspicion: Δπᵉ enters the equation without a word on screen for what it is; α and β have one.
- Evidence: Frames of step 4.
- Confidence: high
- Suggested fix: see decision.
- Tier 2: Opus 5.6, 2026-12-26: found and fixed: label "change of expected inflation" above it.

### R200 · 2026-12-27 · 1.10 s1 lab gates g1-prices, g1-gapone, g1-yeartwo, g1-overshoot · status: fixed (8c6f8f8)
- Where: site/sergio/01-evidence/lab/10-summary-exercises.qmd
- Suspicion: screens do not stand on their own. g1-gapone and g1-yeartwo show "+ 4" and "inflation now = (last inflation + last gap + 4)/2" without saying what the 4 is (the money growth left after normal output growth) or the units; g1-prices calls λ "its number" without saying what it measures.
- Evidence: 390 px screenshots of the screens; _lab-rules.md "Every lab screen stands on its own" (terms and symbols defined where used).
- Confidence: medium
- Suggested fix: one line per screen: "4: the % more spending a year that new money brings on top of normal growth"; "λ: how strongly a boom pushes prices up".
- Tier 2: Opus 5.6, 2026-12-27: fixed: g1-yearone, -gapone, -yeartwo, -overshoot, -believed and -half say what the 4 is (7 of money growth minus 3 of normal output growth, in %); g1-prices says what λ measures and that note and clip use 2/3; g1-yearone restates both rules.

### R201 · 2026-12-27 · 1.10 s1 note §2.9, statement 1 "and not output" · status: fixed (8c6f8f8)
- Where: note 10, §2.9
- Suspicion: the Taylor quote is cut before its object. Under "and not output" the note writes that Walsh sums up the consensus with "no long-run trade-off"; Taylor's sentence is about "no long-run trade-off between the rate of inflation and the rate of unemployment", not output.
- Evidence: walsh.pdf printed p. 7 (pdftotext). Walsh introduces it as the consensus on inflation and "real growth, and other measures of real economic activity such as unemployment".
- Confidence: medium
- Suggested fix: quote it whole, "no long-run trade-off between the rate of inflation and the rate of unemployment".
- Tier 2: Opus 5.6, 2026-12-27: fixed: quoted whole (p. 7 reread), plus one sentence that unemployment stands for output (Okun's law, link to 1.2 §2.2).

### R202 · 2026-12-27 · 1.10 s1 note §2.7, "Real data say that announced policy moves output, too" · status: fixed (8c6f8f8)
- Where: note 10, §2.7, paragraph after the table of c
- Suspicion: stated as settled; topic 1.4 §6.8 shows a mixed record (Barro: only the unanticipated part; Mishkin: anticipated money matters too).
- Evidence: 04-lucas.qmd #evidence-studies; Walsh ch. 5, p. 199 as quoted there.
- Confidence: low
- Suggested fix: "Later studies (Mishkin) find that announced policy moves output, too".
- Tier 2: Opus 5.6, 2026-12-27: fixed: now "the evidence is mixed": Barro only the unexpected part, Mishkin the announced part, too; agrees with 1.4 §6.8.

### R203 · 2026-12-27 · 1.10 s1 lab gate g1-order (and g1-overshoot) · status: fixed (8c6f8f8)
- Where: lab 10, "Who comes first?"
- Suspicion: the table has the highest gap, 1, in both years 1 and 2, so "output at its highest" has no single year; the feedback says year 1, while the clip and note (other numbers) say output peaks in year 2. A learner may mix the two.
- Evidence: storyPath(4, 0, n, 1): gap 1, 1, 0.5, 0 in years 1–4.
- Confidence: low
- Suggested fix: say in the screen or the feedback "1 in years 1 and 2; first reached in year 1".
- Tier 2: Opus 5.6, 2026-12-27: fixed: feedback says the gap of 1 is reached in year 1 and year 2 is just as high; Show me says "first in year 1", "first in year 3"; g1-overshoot lists 4.5, 4.5, 4.25.

### R204 · 2026-12-27 · 1.10 s1 note fig-tools (Mermaid) · status: fixed (8c6f8f8)
- Where: note 10, §2.10
- Suspicion: the text says "stop at the first yes", but box 5 is not a question: any "no" at box 4 lands on "a new policy rule: structural model", also for a question that is none of the five.
- Evidence: the Mermaid source; screenshot at 390 and 1280 px.
- Confidence: low
- Suggested fix: add "otherwise" to the edge, or make box 5 a question with its answer box.
- Tier 2: Opus 5.6, 2026-12-27: fixed: box 5 is now a question with its own answer box (Structural model); text adds that five times "no" means none of these five.

### R205 · 2026-12-27 · 1.10 s1 clip t110-story, steps 7 and 8 · status: fixed (8c6f8f8)
- Where: clip t110-story, steps 7 and 8
- Suspicion: 4.64 and 5.65 appeared without their sum; only the gap's sum was shown (rule: highlight the inputs with the result).
- Evidence: 3.20 + 2/3 × 2.16 = 4.64 and 4.64 + 2/3 × 1.51 = 5.65
- Confidence: high
- Suggested fix: see decision.
- Tier 2: Opus 5.6, 2026-12-27: found and fixed: both sums on screen under rule 2 with their inputs boxed, one spoken sentence each, transcripts updated. Year 4 has no such sum: with two decimals 5.65 + 2/3 × 0.52 gives 6.00, not 5.99.

### R206 · 2026-12-27 · 1.10 s1 clip t110-story, step 9 · status: fixed (8c6f8f8)
- Where: clip t110-story, step 9
- Suspicion: "Ben" stood at year 12 of the axis, but Ben writes after 30 years.
- Evidence: frame of step 9
- Confidence: high
- Suggested fix: see decision.
- Tier 2: Opus 5.6, 2026-12-27: found and fixed: label is now "Ben: year 30 →".

### R207 · 2026-12-27 · 1.10 s1 note §2.11 · status: fixed (8c6f8f8)
- Where: note §2.11
- Suspicion: "Its three equations answer the three questions of the table" was not true: no equation answers how people form expectations, and the Taylor rule answered a question the table did not ask.
- Evidence: table against the list below it
- Confidence: high
- Suggested fix: see decision.
- Tier 2: Opus 5.6, 2026-12-27: found and fixed: rational expectations answer the first question (link to 1.4 §2.1), the equations the other two; third row now asks how a bank sets its rate and how that moves spending; constant velocity (all new money is spent) named as an assumption, as in lab g1-theory.

### R208 · 2026-12-27 · 1.10 s1 note §2.4, §2.6, §2.8 · status: fixed (8c6f8f8)
- Where: note §2.4, §2.6, §2.8
- Suspicion: each step held two ideas.
- Evidence: read as a beginner
- Confidence: high
- Suggested fix: see decision.
- Tier 2: Opus 5.6, 2026-12-27: found and fixed: split by unnumbered steps: A shortcut for every year; What the boom costs; Real data are much harder. 18 steps; links to the total of the boom point to the new step.

### R209 · 2026-12-27 · 1.10 s2 note §3.6 table, fig-chow-power, lab g2-weak / g2-power · status: fixed (8c6f8f8)
- Where: `10-summary-exercises.qmd` §3.6 (table and its small note), fig-chow-power caption; lab `g2-weak` table; `site/js/helpers.js` chowPower comment
- Suspicion: the power numbers for large breaks are too high for the economy the text describes ("errors and money growth have the same spread", money random). The small note says a simulation "gives the same picture (18 for 0.6)", which is true at 0.6 but not at the top of the table; the helper comment says "checked against 20,000 simulated samples per case".
- Evidence: 200,000 samples per case (NumPy, standard normal money and errors, Chow F with K = 3). 9 old and 24 new: 0.6 → 18.0, 1.2 → 58.4 (table 62), 2.0 → 93.2 (table 98). 9 old and 16 new, 1.5 → 67.8 (lab table 74). Rescaling money to variance exactly 1 in each period gives 17.8, 60.1, 97.3 and 71.8, so the formula is close to the case "money has exactly this spread in every sample", not to random money. 18 (note, clip), 16 and "about a third" at 60 old (lab) hold in both designs.
- Confidence: medium
- Suggested fix: say that the calculation treats money's spread in each period as fixed (and that random money gives somewhat lower numbers for large breaks), or correct the helper comment and use simulated values in the two tables.
- Tier 2: Simulated again (60,000 samples per case, K = 3 with m and its lag): random money 0.05/0.18/0.59/0.93 at breaks 0/0.6/1.2/2.0, fixed spread 0.60 and 0.97; lab 1.5: 0.68 random, 0.72 fixed. The numbers stay, because they are exact for the case the page now names (money has the same spread in both periods). The small note under the table gives the lower values for random money (59 and 93), and the fig-chow-power caption, the lab note and the helper comment name the assumption.

### R210 · 2026-12-27 · 1.10 s2 clip t110-break, step 12 · status: fixed (8c6f8f8)
- Where: clip t110-break, step 12 ("A break is also information")
- Suspicion: the step brings in "−2 × π₁" without saying what the 2 is (the effect of a surprise, d₀) or what "number in the bank's rule" means (money this year = π₁ × last year's money + …). A viewer who has just followed an effect of 1.0 and 0.4 cannot connect the 2, and "only surprises matter" is not explained on screen.
- Evidence: `manim/t110.py` class Break, SAY[11]; frame at 4:12–4:22. Neither d₀ nor the rule appears in the clip; the lecture page plays the clip before the lab and note.
- Confidence: medium
- Suggested fix: one on-screen line with the rule and "a surprise of 1 point raises output growth by 2 points".
- Tier 2: Step 12 rebuilt: the rule (money = π₁ × last year's money + surprise) and "output growth = 2 × surprise = 2 × money − 2π₁ × last year's money" are on screen and spoken before the table. Clip re-rendered, transcripts updated.

### R211 · 2026-12-27 · 1.10 s2 note §3.10, clip step 12 · status: fixed (8c6f8f8)
- Where: `10-summary-exercises.qmd` §3.2 point 3 against §3.10
- Suspicion: §3.2 says that after 1999 no central bank chooses the amount of money in Portugal, so m is not a policy variable for Portugal as before. §3.10 then treats 1999 as a change of π₁ from 0.5 to 0.9 in a money rule ("the rule changes, as in 1999"), after which the regression on Portugal's money is read in the same way. The warning at the end only says "it was not only π₁".
- Evidence: text of the two sections; the clip (steps 2 and 12) has the same pairing.
- Confidence: low
- Suggested fix: call §3.10 an imagined change of rule, or say that after 1999 there is no Portuguese money rule, so the comparison would need another instrument or the euro area.
- Tier 2: §3.10 now imagines a country with its own central bank, and says that Portugal in 1999 is a harder case because no rule for Portugal's own money is left; columns old rule / new rule; the clip says the same.

### R212 · 2026-12-27 · 1.10 s2 note §3.2, lab g2-union, clip step 2 · status: fixed (8c6f8f8)
- Where: note §3.2 table ("before 1999: Portugal's central bank decides … for Portugal"), clip box "looks at Portugal", lab g2-union / g2-essay
- Suspicion: 1990–1998 is presented as one regime with an independent national policy. The escudo joined the ERM in 1992 (from memory, no source in `books/` checked), so policy was tied to other currencies for most of those years, and a break may have come before 1999. The build log notes that this was left out for lack of a verified primary source. The note only says that people may have adapted before 1999 (§3.7).
- Evidence: Mankiw ch. 13 p. 379 supports the euro-area side only; nothing cited says that Portugal's central bank looked only at Portugal in 1990–1998.
- Confidence: medium (on the history), low (that the page must change)
- Suggested fix: ask the user, or add one hedged sentence that the exchange rate was already tied to other European currencies in part of the 1990s, with a verified source.
- Tier 2: Primary source found and read: European Monetary Institute, Convergence Report (March 1998), p. 217: in the ERM since 6 April 1992, monetary policy "within the context of the ERM" from spring 1992. New paragraph in §3.2, one clause each in §3.7 and in the model answer; emi1998 in references.bib. Clip box now "decides for Portugal". The lab statements stay: they are true of a country with its own currency.

### R213 · 2026-12-27 · 1.10 s2 lab g2-breakeven · status: fixed (8c6f8f8)
- Where: lab lesson 2, screen `g2-breakeven`
- Suspicion: the screen does not stand on its own: its readout computes "bias: 0.36 × size" and the screen never says that 0.36 is the share of old years, 9/25.
- Evidence: screen text and 390 px picture; the share is explained two to four screens earlier (g2-bias).
- Confidence: low
- Suggested fix: "bias = share of old years (9/25 = 0.36) × size of the break" in the screen text.
- Tier 2: The screen now gives the share 9/25 = 0.36, the standard errors 0.25 and 0.2 and the formula of the typical miss.

### R214 · 2026-12-27 · 1.10 s2 note §3.4, clip step 5 · status: rejected
- Where: note §3.4 table (se of the start in 1990 = 1/√33)
- Suspicion: in the mixed sample the break itself is part of the regression's error, so the estimate from 1990 is a little noisier than 1/√33. The text does not name this simplification.
- Evidence: with money variance 1, error variance 1 and a break of 0.6 in 9 of 33 years, the residual variance is about 1 + (9/33)(24/33)(0.6²) = 1.07: se 0.180 instead of 0.174, typical miss 0.244 instead of 0.239 (approximation). The conclusion (0.20 wins) is unchanged.
- Confidence: low
- Suggested fix: one line in the small note, or leave it.
- Tier 2: Under the assumption of the text (money has the same spread in both periods) the standard error is exactly 1/√33: the break moves only the average. Simulated, 300,000 samples: se 0.1740, typical miss 0.2387. With random money both choices get noisier (0.254 against 0.219) and 1999 still wins. The text now says "the same spread in both periods".

### R215 · 2026-12-27 · 1.10 s2 note §3.10, lecture page · status: fixed (8c6f8f8)
- Where: heading "How the first exercise helps the second"
- Suspicion: slide 44's second exercise is the one on forward guidance; §3.10 is about the third.
- Evidence: slide 44; the opening of section 3 says so itself.
- Confidence: high
- Tier 2: found in Tier 2. Heading and lecture page now "How a break can help with the other exercise".

### R216 · 2026-12-27 · 1.10 s2 note §3.1, §3.5; lab g2-signif · status: fixed (8c6f8f8)
- Where: table of symbols (β "extra output growth from 1 point more money growth"); "what one observation costs in pure luck"; "mₜ is significant"
- Suspicion: the first reads as cause, although the next paragraph says that the equation only describes; the second is hard to understand; the third is not explained on its screen.
- Evidence: text of the page; `_lab-rules.md` (every screen stands on its own)
- Confidence: medium
- Tier 2: found in Tier 2. All three reworded.

### R217 · 2026-12-27 · 1.10 s2 note §3.3, §3.4, §3.10 · status: fixed (8c6f8f8)
- Where: three reveal steps with two ideas each
- Suspicion: cognitive load: toy table and Portugal's bias; standard error and typical miss; two rules and the full model answer.
- Evidence: read as a beginner
- Confidence: medium
- Tier 2: found in Tier 2. Each split by an unnumbered step (The same for Portugal: the bias; Both errors in one number; The answer to the third exercise), 39 steps in the note.

### R218 · 2026-12-27 · 1.10 s3 note §4.4, §4 brief, solution to slide 45; lab g3-horizons; clip C3 step 4 · status: fixed (8c6f8f8)
- Where: "But say the second half, too: the 69 years together cover several decades, and a flat line over such a time is what the long-run theory expects"; "Not as the short-run Phillips curve suggests, but in line with the long-run theory"
- Suspicion: the dots are single years. A long span of yearly data is not a test of a long-run claim, which is about averages over long horizons (one dot per long period or per country, as in 1.1 §7 McCandless–Weber). A flat line through 69 yearly dots is then not evidence for the long run.
- Evidence: §4.4 says itself "The dots are single years ... A year is short, so the first answer is the natural one"; topic 1.1 §7–8 use long averages or filtering for long-run relations.
- Confidence: medium
- Suggested fix: say that the long-run theory is about averages over many years (for example one dot per decade), so this graph does not test it; at most it does not contradict it.
- Tier 2: Right. A flat line through yearly dots does not contradict the long-run theory, but does not test it. Note §4.4 says so in a new unnumbered step (And the long run?), and explains why a vertical long-run curve appears as a flat least-squares line; table, solution, brief, lab g3-horizons and the lab recap changed to match. Clip step 4 stays: it only states what each theory expects, and says that the dots are single years.

### R219 · 2026-12-27 · 1.10 s3 note "Which of the two is it in Portugal?" · status: fixed (8c6f8f8)
- Where: "In the simple world of reason 1 both vary equally. Something moved inflation a lot, without moving growth as much. Changes in expected inflation do just that ... So reason 2 probably plays a part."
- Suspicion: equal spreads are an assumption of the toy model (each shock moves growth and inflation by the same number of points). Supply shocks, or demand shocks, that move inflation more than growth give the same ratio of 2.3 without any change in expectations. The spread ratio alone does not point to reason 2.
- Evidence: the condition under @eq-shock-slope ("each moves growth and inflation by the same number of points"); slope/ρ = 0.0617/0.0265 = 2.33 recomputed.
- Confidence: medium
- Suggested fix: state that the hint holds only if shocks move both variables by similar amounts, or rest the hint on the two groups of dots alone.
- Tier 2: Right. The note now names both candidates (expected inflation; shocks that move prices more than output), says that the ratio cannot tell them apart and that equal moves were an assumption, and calls reason 2 a good guess, no more. The solution now makes lower growth a condition for the flat line, as §4.6 shows.

### R220 · 2026-12-27 · 1.10 s3 clip t110-cloud step 10 (manim/t110.py class Cloud) · status: fixed (8c6f8f8)
- Where: lines "flat needs both: more expected inflation, less growth" (and the struck quote "expected inflation jumped, so the slope is gone")
- Suspicion: the text is smaller than the rule's 26 px at 1280 and crowds "illustrative numbers" just below it.
- Evidence: rendered text width 8.43 units scaled to 5.9, so size 26 becomes about 18; the quote 8.19 scaled to 6.3, size 27 becomes about 21 (measured with kit.T). Frame at 195.7–222.8 s. `_manim-rules.md` "Text at least 26 px at 1280 wide".
- Confidence: high
- Suggested fix: break each line in two at full size and move "illustrative numbers" if needed; re-render.
- Tier 2: Both lines broken in two at full size (26 and 27), the lines above moved up, “illustrative numbers” moved down. Clip re-rendered, 4:34.

### R221 · 2026-12-27 · 1.10 s3 lab g3-foursum ("Reason 1: supply shocks") · status: fixed (8c6f8f8)
- Where: lab lesson 3
- Suspicion: the screen does not say what a demand shock and a supply shock are, or why supply shocks move growth and inflation in opposite directions, although its title is "supply shocks". The explanation comes only on the next screen (g3-shockslope).
- Evidence: screen text read at 390 and 1280 px; `_lab-rules.md` "teach it before asking it", "every screen stands on its own".
- Confidence: medium
- Suggested fix: one sentence on the screen: a demand shock moves growth and inflation the same way; a supply shock, such as dearer oil, raises inflation and lowers growth.
- Tier 2: The screen now says what a demand and a supply shock are, and why each moves growth and inflation the way it does.

### R222 · 2026-12-27 · 1.10 s3 lab g3-horizons · status: fixed (8c6f8f8)
- Where: items "This theory fits a flat line." and "This theory is the natural one for dots that are single years."
- Suspicion: "This theory" has no referent: the items are shown as separate statements (the first two are about sticky prices and about long-run growth), so a beginner cannot know which theory is meant and can only guess short or long run.
- Evidence: screen read at 390 and 1280 px; the note's table in §4.4 words the same points per horizon.
- Confidence: high
- Suggested fix: "The theory that expects a flat line." / "The one to hold against dots that are single years."
- Tier 2: Both items reworded, the two theories are named on the screen, and the hints fit the new wording.

### R223 · 2026-12-27 · 1.10 s3 lab g3-meaning, g3-tfrom · status: fixed (8c6f8f8)
- Where: "The test for Portugal", "Could the slope be luck?"
- Suspicion: "95% interval" and "t" are used without a few words on what they are (the range of slopes the data still allow; the slope divided by its typical error).
- Evidence: screen text; `_lab-rules.md` "any new term or symbol is defined on the screen"; both come from topic 1.3, not restated here.
- Confidence: medium
- Suggested fix: add the two glosses.
- Tier 2: Both glosses added (t: slope divided by its standard error, the typical size of its luck; 95% interval: the slopes that the data do not reject at the 5% level), and the slope 0.0617 is on the screen.

### R224 · 2026-12-27 · 1.10 s3 note fig-portugal caption · status: fixed (8c6f8f8)
- Where: "Two years lie above the top edge."
- Suspicion: read under the site's own chart, whose axis goes to 26 with free room, "the top edge" seems to mean this chart's; it means the graph on slide 45.
- Evidence: @fig-portugal at 390 and 1280 px; y domain −2 to 26, highest dot 24.2.
- Confidence: low
- Suggested fix: "Two years lie above the top edge of the slide's graph and are not shown here."
- Tier 2: Caption reworded: two of the 69 years lie outside the slide's graph, so they are missing here, too.

### R225 · 2026-12-27 · 1.10 s3 clip t110-cloud step 3 · status: fixed (8c6f8f8)
- Where: "you can compute t. It is zero point two two"
- Suspicion: t is used without saying what it is; the lecture page plays the clip first.
- Evidence: `manim/t110.py` class Cloud, SAY[2]; frames of step 3
- Confidence: medium
- Tier 2: found in Tier 2. "t = slope / typical error" is on screen and spoken; the box on 0.22 now also marks its formula. Transcripts updated.

### R226 · 2026-12-27 · 1.10 s3 note §5.4 · status: fixed (8c6f8f8)
- Where: "consumption does not help to predict income. The link goes one way."
- Suspicion: p = 0.187 means "no evidence of help", not "no help"; §5.5 warns against exactly this wording.
- Evidence: table in §5.4; §5.5, last row of its table
- Confidence: high
- Tier 2: found in Tier 2. Now "there is no evidence that consumption helps to predict income. The test finds a link in one direction only."

### R227 · 2026-12-27 · 2.1 s1 lab lesson 1 · status: fixed (922f1cc)
- Where: site/sergio/02-new-keynesian/lab/01-price-setters.qmd (26 screens) against note §2
- Suspicion: the lab does not cover every part of the note: the best price with calculus (slope = 0; the lab only has a slider climb), the price-tag studies of 2.7 (Bils–Klenow, Nakamura–Steinsson, differences between goods) and Blinder's 30%, and the cost of Calvo's shortcut in 2.10 (fixed chance fails if inflation changes; Lucas critique).
- Evidence: screen by screen reading; `_lab-rules.md` "A lab covers every section of its note".
- Confidence: medium
- Suggested fix: add screens (new content, so not done in Tier 1).
- Tier 2: Four lab screens added: g1-slope (gain against loss per euro, 30 = 30 at €4), g1-tags (Bils–Klenow, Nakamura–Steinsson with and without sales), g1-reasons (Blinder 30% and 60.6%), g1-limit (fixed chance fails if inflation changes, Lucas critique); recap extended. Lab now 30 screens. Lecture page updated: calculus is now in the lab too.

### R228 · 2026-12-27 · 2.1 s1 lab g1-predict · status: fixed (922f1cc)
- Where: lab "Predict first": "A heatwave comes and the queue doubles."
- Suspicion: the lesson's hot day later is demand q = 90 − 10p, so 30 cones become 50 (up two thirds), not double.
- Evidence: screens g1-predict, g1-busy.
- Confidence: medium
- Suggested fix: "the queue gets much longer".
- Tier 2: "the queue gets much longer".

### R229 · 2026-12-27 · 2.1 s1 clip t21-price-setters steps 4, 10, 11 · status: fixed (922f1cc)
- Where: manim/t21.py, class Setters
- Suspicion: step 4 asks "does money matter now?" but never says that money rises (only "everything in euros rises by ten percent"), so "Money is neutral" has no money in the story. Steps 10–11 use "output gap = 10 − price level" without saying why (p + x = m from topic 1.2 is in the note, not on screen or in the voice).
- Evidence: SAY[3], SAY[9]; frames at 75 s and 178 s; `_manim-rules.md` "Recall before reuse" and "Named rules on screen".
- Confidence: medium
- Suggested fix: at step 4 say "money rises by ten percent, and in the end everything in euros does"; at step 10 add "extra money goes into prices or into output" with p + x = 10 on screen.
- Tier 2: Step 4 now says and shows that there is 10% more money and that in the end everything in euros rises by 10%. Step 10 says and shows prices + output gap = 10, then output gap = 10 − prices.

### R230 · 2026-12-27 · 2.1 s1 clip step 11 · status: fixed (922f1cc)
- Where: the chain "¾ × 4.2 = 3.2" (and its transcript "three point two")
- Suspicion: from the rounded number shown, ¾ × 4.2 = 3.15; the 3.2 comes from the unrounded 4.219 (exact 3.164). Not wrong to one decimal if 3.15 is rounded up, but the viewer may stumble.
- Evidence: recomputed: 10 × 0.75^4 = 3.1641; note table says 3.16.
- Confidence: low
- Suggested fix: show two decimals in the chain (7.5, 5.63, 4.22, 3.16), as in the note.
- Tier 2: Two decimals on screen and in the voice (7.5, 5.63, 4.22, 3.16), as in the note. Step 11 also says why only a quarter of the distance disappears: some winners have already changed before.

### R231 · 2026-12-27 · 2.1 s1 note §2.9 table #staggered · status: fixed (922f1cc)
- Where: note 2.9, Fischer / Taylor / Calvo
- Suspicion: the timing differs without being said. Under Fischer nobody can react in quarter 1 (x = 10), under Taylor and Calvo a quarter of firms already react in quarter 1 (x = 7.5), so the beginner may read Fischer's first quarter as a property of contracts when part of it is the timing convention.
- Evidence: note text "all prices for quarter 1 were set before the news" against "After quarter 1 a quarter of all prices stand at +10"; Walsh ch. 7 pp. 277–278 (one-period wage rigidity).
- Confidence: low
- Suggested fix: one sentence saying that in Taylor's and Calvo's case the news arrives before the quarter-1 changes.
- Tier 2: Paragraph after the table: read down the columns, not across the first row; the timing of the news is a choice, and longer contracts make Fischer's effect last longer (slide 4: prices are set for several periods).

### R232 · 2026-12-27 · 2.1 s1 clip t21-price-setters step 8 · status: fixed (922f1cc)
- Where: "With a new menu, it sells fifty cups"
- Suspicion: the 50 and 60 cups had no source on screen: the busy day's demand was never shown.
- Evidence: `manim/t21.py`, step 8; `_manim-rules.md` "Never show a bare result".
- Confidence: high
- Tier 2: found in Tier 2. "busy day: cups = 140 − 20 × price" is on screen and spoken. Transcripts updated; clip now 4:13.

### R233 · 2026-12-27 · 2.1 s2 note 3.4, 3.8, 3.10 · status: fixed (922f1cc)
- Where: site/sergio/02-new-keynesian/01-price-setters.qmd, "The slope of $\frac12\sqrt{C_1}$ is $\frac12 \times \frac{1}{2\sqrt{C_1}}$" (3.4 step 2), the powers in 3.8 step 2, the derivative in 3.10
- Suspicion: the rule for the slope of a root or a power (x^n has slope n x^(n-1), so √x has slope 1/(2√x)) is used three times and never stated; the learner knows only basic calculus and the project says each tool is explained where first needed. The clip and lab avoid the derivative, so only the note has the gap.
- Evidence: grep of site/sergio for "power rule", "chain rule", "slope of √" finds no statement of it (only the product rule in 2.1 §2). The chain rule is explained in half a sentence ("2 times the bracket, times the slope of the inside").
- Confidence: medium
- Suggested fix: a two-line Basics note before 3.4 step 2 (power rule with √ as the case n = ½, then the chain rule, one numeric check).
- Tier 2: Opus 5.6, 2026-12-28: confirmed (the chain rule was only used in passing in 1.1 and 1.3). New unnumbered step before 3.4, 'Two rules for slopes': power rule and chain rule (Chiang ch. 7, pp. 149, 161, read in the PDF), a table checking both with a step of 0.01, one box; 3.4, 3.8 and 3.10 link to it; glossary row.

### R234 · 2026-12-27 · 2.1 s2 lab lesson 2 · status: fixed (922f1cc)
- Where: site/sergio/02-new-keynesian/lab/01-price-setters.qmd, lesson 2 against note §3
- Suspicion: the lab does not cover every part of the note: the second meaning of θ with numbers (C₁/C₂ = (p₁/p₂)^−θ: 4 times with θ = 2, 32 times with θ = 5; note 3.10), the misprint in proof 14.1 (3.8), and that slide 12 writes θ > 0 while the model needs θ > 1 (the lab says only "above 1"). The total basket C as a shifter (3.11, busy day C = 60) appears only as the fixed C of g2-demand.
- Evidence: screen-by-screen reading of all 23 screens (also pictured at 390 and 1280 px); `_lab-rules.md` "A lab covers every section of its note". Same kind of gap as R227.
- Confidence: medium
- Suggested fix: add screens for the ratio and the misprint (new content, so not done in Tier 1).
- Tier 2: Opus 5.6, 2026-12-28: confirmed. Three new lab screens: g2-ratio (θ = 3 → 27 cups per slice), g2-misprint (test both powers: 3 against ⅓), g2-busy (C 30 → 45, 180 cones); g2-theta now says that slide 12 asks for θ > 0 but the model needs θ > 1. Lesson 2 has 26 screens, the lab 56.

### R235 · 2026-12-27 · 2.1 s2 lab g2-solve, g2-demand · status: fixed (922f1cc)
- Where: lab screens "Solve for the cups" and "The demand curve of the model"
- Suspicion: screens do not stand alone. g2-solve orders four lines written with p, which is not defined on the screen ("price of a cup" was the previous screen; here only "Start with the condition from the last screen"); C and ψ are not restated either. g2-demand asks for (½)^−2 while a negative power is explained only in the ok text of g2-solve and in the hint.
- Evidence: screenshots; `_lab-rules.md` "Every lab screen stands on its own".
- Confidence: medium
- Suggested fix: add one line on g2-solve ("p: price of a cup, C: basket, ψ: value of a unit of basket") and "a power of −2 means one over the square" on g2-demand.
- Tier 2: Opus 5.6, 2026-12-28: confirmed. g2-solve states the condition, p, C, ψ and the power −2; g2-demand explains the power −2 with (⅓)⁻² = 9.

### R236 · 2026-12-27 · 2.1 s2 lab g2-theta · status: fixed (922f1cc)
- Where: lab screen "How alike are the goods?"
- Suspicion: the text asks "How large is the basket with 8 cups and no cake?" and the task then asks to sort pairs of goods: two questions on one screen, and the table answers the first with no link to the sorting.
- Evidence: screenshot at 390 px.
- Confidence: low
- Suggested fix: turn the question into a statement ("The table shows the basket with 8 cups and no cake; high θ: almost as good as 4 and 4"), then the sorting task.
- Tier 2: Opus 5.6, 2026-12-28: confirmed. The question is now a statement that says how to read the table; one task, the sorting.

### R237 · 2026-12-27 · 2.1 s2 note §3 symbols · status: fixed (922f1cc)
- Where: note 3.3 (λ), 3.6 (θ)
- Suspicion: λ was the slope of the Phillips curve in topic 1.2 and θ a reaction coefficient in topics 1.5–1.6; here they are the Lagrange multiplier and the elasticity. The page does not say so. BUILD.md ("Traps found in the sources") lists these reuses under "tell the learner on the page".
- Evidence: grep of the note: no mention of the earlier meanings.
- Confidence: medium
- Suggested fix: one sentence each at first use.
- Tier 2: Opus 5.6, 2026-12-28: confirmed. One sentence each at first use: λ was the Phillips slope in 1.2, θ the effect of a rate shock on output in 1.6.

### R238 · 2026-12-27 · 2.1 s2 clip t21-basket step 11 · status: fixed (922f1cc)
- Where: manim/t21.py class Basket, SAY[10] and the table at about 195-215 s
- Suspicion: "Our café charges four, like everybody else, and sells forty cups" uses P = 4 and C = 40 without naming either; the card then shows (5/4)^−θ × 40, so the 40 is never identified as the total basket C (step 12 only says "the total basket"). C = 9 of the coffee example was just on screen, so the learner may mix them (`_manim-rules.md` "Recall before reuse", "Named rules on screen").
- Evidence: frames at 195, 205, 215 s; transcript steps 10-11.
- Confidence: low
- Suggested fix: add "price level P = 4, total basket C = 40" to the step 11 card and voice (re-render).
- Tier 2: Opus 5.6, 2026-12-28: confirmed. Step 11 opens with a card 'P = 4, C = 40', named by the voice before the café's price. Transcripts updated; clip now 4:04.

### R239 · 2026-12-27 · 2.1 s2 note 3.10, cognitive load · status: fixed (922f1cc)
- Where: note 3.8 and 3.10 reveal steps
- Suspicion: 3.10 holds two ideas behind one Continue (price elasticity: Basics box, straight-line table, constant elasticity derivation; and elasticity of substitution with the ratio equation and a numq). 3.8 is a six-step proof plus a misprint box and a numq. Same pattern as R5, R23, R25.
- Evidence: step lengths in the source.
- Confidence: low
- Suggested fix: split 3.10 before "θ also says how two goods replace each other".
- Tier 2: Opus 5.6, 2026-12-28: confirmed for 3.10, 3.8 and also 3.4. Each split by an unnumbered step: The rule fixes ψ (3.4), The price level, from the rule (3.8), θ also says how two goods replace each other (3.10, with its own box, answer 8). The note has 34 steps.

### R240 · 2026-12-27 · 2.1 s2 note 3.10, cite for elasticity of substitution · status: fixed (922f1cc)
- Where: note 3.10, "That is the second meaning, the elasticity of substitution [@chiang2005, ch. 12, p. 396]"
- Suspicion: Chiang p. 396 defines the elasticity of substitution between two inputs of a firm (least-cost input ratio against the price ratio), not between two consumer goods. The definition has the same form, but the page does not say the source speaks of inputs.
- Evidence: pdftotext of Chiang p. 396 ("least-cost input combination b*/a* for producing the same given output").
- Confidence: low
- Suggested fix: add "(Chiang defines it for two inputs; the formula is the same)".
- Tier 2: Opus 5.6, 2026-12-28: confirmed (Chiang p. 396 speaks of the least-cost input combination). The page now says that Chiang defines it for the two inputs of a firm and that the idea is the same for goods.

### R241 · 2026-12-27 · 2.1 s2 note 3.4 → 3.8, amounts of goods · status: fixed (922f1cc)
- Where: note 3.1-3.6 use C₁, C₂ (capital) for amounts of goods; 3.7 onwards use c_j, as on the slides (slide 13 also writes C_i).
- Suspicion: the change of letter case and of index is not announced; a beginner may think c_j and C_j differ from C₁.
- Evidence: reading; slide 12 writes C_jt inside the basket and c_jt for demand, slide 13 C_i and c_i.
- Confidence: low
- Suggested fix: one sentence in 3.7: "c_j is what C₁ and C₂ were: the amount of good j".
- Tier 2: Opus 5.6, 2026-12-28: confirmed. 3.7 says that c_j is what C₁ and C₂ were, that C without a number is the basket, and that the slides also write C_jt or C_i.

### R242 · 2026-12-28 · 2.1 s2 note 3.4, lab g2-foc, clip step 7 · status: fixed (922f1cc)
- Where: "what it adds to the basket, √(C/C₁)" in the note, the lab ("one more cup adds 2/3") and the clip
- Suspicion: false by a factor of 2. One more cup adds ½√(C/C₁) to the basket and ½ × 3 to spending per good. The ½ had been cancelled before the sentence was read.
- Evidence: from 16 and 4, a tiny extra amount of coffee raises the basket by 0.375 per cup, not 0.75; 4 × 0.375 = 1.50 = ½ × 3. The lab's Lagrangian also used the whole bill, with which ψ would be 6, not 3.
- Confidence: high
- Tier 2: found in Tier 2. All three now read the equation with the ½ on both sides, then cancel it. The note checks it with 1.50 = 1.50; the lab's Lagrangian uses the bill per good; recap and takeaways say "per good".

### R243 · 2026-12-28 · 2.1 s2 lab g2-tiny · status: fixed (922f1cc)
- Where: table P = 4.44, 4.08, 4.01
- Suspicion: numbers with no source on the screen.
- Evidence: `_lab-rules.md` "Every lab screen stands on its own".
- Confidence: medium
- Tier 2: found in Tier 2. The rule (1/P is the average of 1/price) and the sum for two shops (0.225 → 4.44) are on the screen.

### R244 · 2026-12-28 · 2.1 s2 clip t21-basket steps 7–8 · status: fixed (922f1cc)
- Where: the legend "C₁ cups, C₂ glasses, ψ psi"
- Suspicion: it was meant to stay during the algebra, but vanished after step 6.
- Evidence: frames at 119–145 s; the group was faded in piece by piece, so `clear_but(ln)` did not recognise it.
- Confidence: high
- Tier 2: found in Tier 2. The whole group is added to the scene; the legend stays through step 8.

### R245 · 2026-12-28 · 2.1 s3 lab g3-foc · status: fixed (922f1cc)
- Where: lab lesson 3, screen g3-foc, third item of the sort
- Suspicion: the item "The larger of the two at €4.50, where a higher price pays" uses numbers that are not on the screen (5.76 and 7.68 are two screens back) and no θ is given; only the wrong-answer hint shows them.
- Evidence: screenshot of the screen; `_lab-rules.md` "Every lab screen stands on its own".
- Confidence: medium
- Suggested fix: put "θ = 3; at €4.50: 5.76 lost, 7.68 saved" on the screen, or drop the item.
- Tier 2: the screen now defines θ, φ and Y and gives the stand's numbers at €4.50 (5.76 lost, 7.68 saved).

### R246 · 2026-12-28 · 2.1 s3 lab g3-steps · status: fixed (922f1cc)
- Where: lab lesson 3, screen g3-steps
- Suspicion: the screen is only the task and five formula lines: θ, φ, Y and p/P are not restated, and nothing is taught before the task.
- Evidence: screenshot at 390 px; `_lab-rules.md` "Teach it before asking it".
- Confidence: low
- Suggested fix: two lines saying what the symbols are and that demand is already inside the profit.
- Tier 2: two short paragraphs added: what p/P, φ, Y and θ are, and the route from profit to price.

### R247 · 2026-12-28 · 2.1 s3 lab g3-moves · status: fixed (922f1cc)
- Where: lab lesson 3, screen g3-moves, "Ten new pizza stands open, and θ rises"
- Suspicion: in the model θ is a parameter of households' preferences over a fixed set of goods (slide 12); nothing taught so far says that more firms raise θ.
- Evidence: note 3.6-3.10 and 4.5 (θ = how easily goods replace each other); no mention of the number of firms.
- Confidence: low
- Suggested fix: "Customers come to see all pizzas as much alike: θ rises."
- Tier 2: agreed: θ is about customers' preferences (slide 12), not the number of firms. Now "Customers now find all pizzas much alike: θ rises".

### R248 · 2026-12-28 · 2.1 s3 note 4.1, cite for "same for all firms" · status: fixed (922f1cc)
- Where: note 4.1, "It is the same for all firms, as slide 7 says: they all make their goods in the same way."
- Suspicion: slide 7 says only "equal for all firms". The reason (same production technology) is not on it; the colon makes it read as the slide's.
- Evidence: slide 7 image; Walsh ch. 8, p. 324 gives the reason ("they all have the same production technology").
- Confidence: medium
- Suggested fix: "as slide 7 says. The reason: they all use the same technology [Walsh p. 324]."
- Tier 2: agreed. Slide 7 is cited for "equal for all firms", Walsh ch. 8, p. 324 (read in the PDF) for the reason, the same technology.

### R249 · 2026-12-28 · 2.1 s3 note 4.6 and lab g3-one, "exactly 1%" · status: fixed (922f1cc)
- Where: note 4.6 "each 1% on the price loses exactly 1% of the customers"; lab g3-one "Now 1% on the price loses exactly 1% of the customers"
- Suspicion: with sales 160/p a price 1% higher loses 1 - 1/1.01 = 0.99%. What is exact is the elasticity (1) and the constant revenue.
- Evidence: recomputed; sections 3.10 and 4.3 say "about θ%".
- Confidence: low
- Suggested fix: "loses 1% of the customers (the elasticity is exactly 1), so revenue stays the same".
- Tier 2: agreed. Note: "the elasticity is exactly 1: what a higher price adds on each cup, it loses in cups". Lab: "at twice the price, half as many", which is exact.

### R250 · 2026-12-28 · 2.1 s3 clip t21-markup step 11, glyph of phi · status: fixed (922f1cc)
- Where: manim/t21.py class Markup, step 11 (the legend `bn` and the line `w3`), about 225-252 s
- Suspicion: the two plain-text labels draw phi as ϕ, while the equations on the same frame draw φ. A beginner may take them for two symbols.
- Evidence: frame at 252 s.
- Confidence: medium
- Suggested fix: use MathTex \varphi in both labels and re-render.
- Tier 2: legend and last line now use the same φ as the equations; clip rendered again.

### R251 · 2026-12-28 · 2.1 s3 lab lesson 3, eight more screens · status: fixed (922f1cc)
- Where: lab lesson 3, eight more screens
- Suspicion: g3-powers, g3-balance, g3-findth, g3-one, g3-festival, g3-moves, g3-all, g3-chase used φ, θ, C or the rule p/P = μφ without saying what they are.
- Evidence: `_lab-rules.md`, every screen stands on its own.
- Confidence: high
- Tier 2: found in Tier 2. The meaning or the rule is now on each of these screens.

### R252 · 2026-12-28 · 2.1 s3 clip t21-markup steps 4–6 · status: fixed (922f1cc)
- Where: clip t21-markup steps 4–6
- Suspicion: revenue 213.3 and cost 142.2 appeared without the cups they come from.
- Evidence: step frames; `_manim-rules.md`, recall before reuse and inputs with the result.
- Confidence: high
- Tier 2: found in Tier 2. The table has a cups column; price and cups are boxed with revenue, cups with cost. Transcripts updated (note, lab, lecture).

### R253 · 2026-12-28 · 2.1 s3 clip t21-markup step 8 · status: fixed (922f1cc)
- Where: clip t21-markup step 8
- Suspicion: 2/1 × 2 and 2/4 without saying that θ = 2, MC = 2 and P = 4.
- Evidence: step frames.
- Confidence: high
- Tier 2: found in Tier 2. "café, θ = 2, MC = 2" and "price level P = 4" are on screen.

### R254 · 2026-12-28 · 2.1 s3 note 4.1 · status: fixed (922f1cc)
- Where: note 4.1
- Suspicion: one reveal step held the café table, slide 7's equation, a symbol table, two assumptions and a question.
- Evidence: read as a beginner.
- Confidence: medium
- Tier 2: found in Tier 2. Split: new unnumbered step Real marginal cost; 4.2 now points to the table by section, glossary link moved.

### R255 · 2026-12-28 · 2.1 s3 note 4.8 · status: fixed (922f1cc)
- Where: note 4.8
- Suspicion: the result φ = 1/μ and the story of φ = 0.6 were one long step.
- Evidence: read as a beginner.
- Confidence: medium
- Tier 2: found in Tier 2. Split: new unnumbered step What if every firm wants to be dearer?; the question on θ = 5 follows the result it uses.

### R256 · 2026-12-28 · 2.2 s1 note 2.5, lab gate c1-data · status: fixed (tier 2, 922f1cc)
- Where: note 2.5, lab gate c1-data
- Suspicion: a median duration is read as an average life. Under Calvo the two differ (that is the point of 2.4), so the implied ω is biased down, and the conclusion 'our 0.75 is close to the data, the slides' 0.8 is stickier' may not hold.
- Evidence: Walsh p. 302 reports medians (4.3 and about 10 months). With a monthly Calvo chance the median m gives a monthly keep chance 0.5^(1/m): quarterly ω = 0.5^(3/m) = 0.62 (4.3 months) and 0.81 (10 months), against 0.45 and 0.73 on the page. The note says 'This is a rough reading' but not in which direction. (The median of a study across goods is also not the median life of one Calvo price, so no single reading is exact.)
- Confidence: medium
- Suggested fix: either say that reading a median as an average gives too low an ω (about 0.8 the other way, close to slide 37), or use an invented average life for the calculation and quote the medians only as background.
- Tier 2: partly right. The median is taken over goods, each with its own average duration (Walsh p. 302, n. 29: individual price durations weighted by the good's expenditure share), so 4.3 months is the average life of the middle good and 0.45 / 0.73 stand; the log's 0.62 / 0.81 would need a median over single prices. But the note left the learner with exactly this doubt. Note 2.5 now asks and answers it, and gives the other reading (0.81) as a check; the lab says 'for the good in the middle'. For Nakamura and Steinsson the same reading is an assumption, and the note says so.

### R257 · 2026-12-28 · 2.2 s1 clip t22-lottery step 9 · status: fixed (tier 2, 922f1cc)
- Where: clip t22-lottery step 9
- Suspicion: the heading 'winners: one new price' sits directly over the four cafés with the old prices €3, €4, €4, €5, so it reads as if those four are winners; 'losers: many old prices' sits over the table.
- Evidence: frames of step 9 (manim/t22.py, wn at x = -3.7 above the cup row C).
- Confidence: medium
- Suggested fix: put both labels together above the table or beside one example café, or drop them once the four cafés appear.
- Tier 2: confirmed on the frames. The two labels now stand alone and leave before the four cafés appear; the table shows its sums (13/3, 12/3, 11/3).

### R258 · 2026-12-28 · 2.2 s1 clip t22-lottery step 11 · status: fixed (tier 2, 922f1cc)
- Where: clip t22-lottery step 11
- Suspicion: '10%' appears in '1/4 × 10%' and in the voice without saying that it is 4.40 against 4.00; the clip never says 10% before this step (recall before reuse).
- Evidence: Lottery.txt steps 10 and 11: 'the beans get dearer, and the winners print four forty' has no percentage.
- Confidence: medium
- Suggested fix: say 'four forty is ten percent above four' and show it next to the sum (needs a re-render).
- Tier 2: confirmed. Step 10 now says that a cup costs 10% more to make, so new menus are 10% dearer; step 11 shows '€4 → €4.40 is +10%' and says it. Clip now 4:34, cues audited, no late cue.

### R259 · 2026-12-28 · 2.2 s1 lab gates c1-gap, c1-gapproof, c1-ages · status: fixed (tier 2, 922f1cc)
- Where: lab gates c1-gap, c1-gapproof, c1-ages
- Suspicion: screens use ω (c1-gapproof also p(t) and p*) without saying on the screen what they are: every screen stands on its own.
- Evidence: screen text in lab/02-calvo-nkpc.qmd and the 390 px pictures: c1-gap defines p and p* only; c1-gapproof starts from the formula; c1-ages gives ω^i and 1 − ω without the meaning of ω.
- Confidence: medium
- Suggested fix: one line on each: ω = chance that a firm must keep its price; p = price level and p* = new price, in percent.
- Tier 2: confirmed, and found on more screens. ω (and p, p*, P(t−1) where used) now defined on c1-power, c1-mean, c1-typical, c1-level2, c1-town, c1-infl, c1-gap, c1-gapproof, c1-theta, c1-ages.

### R260 · 2026-12-28 · 2.2 s1 note intro, before the 2.3 Predict · status: fixed (tier 2, 922f1cc)
- Where: note intro, before the 2.3 Predict
- Suspicion: 'What you'll learn so far' states that the average life is 1/(1 − ω), which answers the Predict of 2.3 (one chance in four: 3, 4 or 8?).
- Evidence: 02-calvo-nkpc.qmd, paragraph above section 1.
- Confidence: low
- Suggested fix: write 'why the average has a simple formula'.
- Tier 2: confirmed. The intro no longer gives the formula.

### R261 · 2026-12-28 · 2.2 s1 note 2.8, sentence under the table · status: fixed (tier 2, 922f1cc)
- Where: note 2.8, sentence under the table
- Suspicion: 'in the end all prices are 10% higher in every row, except that with ω = 0 it happens on the first day' is hard to read: ω = 0 is not an exception to the 10%, only to the delay.
- Evidence: read as a beginner.
- Confidence: low
- Suggested fix: 'in every row all prices end 10% higher; with ω = 0 that happens at once.'
- Tier 2: confirmed. Reworded: in every row all prices end 10% higher; with ω = 0 at once, with a larger ω later.

### R262 · 2026-12-29 · 2.2 s1 note 2.8 (The gap that drives inflation) and 2.9 · status: fixed (tier 2, 922f1cc)
- Where: note 2.8 (The gap that drives inflation) and 2.9
- Suspicion: 'From here on, small letters are logs', but 2.9 and the takeaways use p*ₜ in euros again: one symbol, two meanings.
- Evidence: read as a beginner, compared with the rest of the page.
- Confidence: high
- Tier 2: found in Tier 2. The log notation now holds in that step only; 2.9 says that prices are in euros again; the takeaway says 'in logs'.

### R263 · 2026-12-29 · 2.2 s1 note 2.7, lab gate c1-watch · status: fixed (tier 2, 922f1cc)
- Where: note 2.7, lab gate c1-watch
- Suspicion: 'The beans become 10% dearer' was said to raise marginal cost by 10%. Beans are only one part of the cost of a cup (topic 2.1: beans, milk, work).
- Evidence: read as a beginner, compared with the rest of the page.
- Confidence: high
- Tier 2: found in Tier 2. Now 'a cup costs 10% more to make' in note, lab and clip.

### R264 · 2026-12-29 · 2.2 s1 lab gate c1-mean · status: fixed (tier 2, 922f1cc)
- Where: lab gate c1-mean
- Suspicion: 'For one price list, the sum is …' refers to a sum of the screen before.
- Evidence: read as a beginner, compared with the rest of the page.
- Confidence: high
- Tier 2: found in Tier 2. The screen now says what is added up.

### R265 · 2026-12-29 · 2.2 s2 note 3.10 (table of quarters 2, 1, 0) · status: fixed (tier 2, 181f582)
- Where: site/sergio/02-new-keynesian/02-calvo-nkpc.qmd, small note under the backward table in 3.10
- Suspicion: "Start in the last row of time, quarter 2, and go back" is confusing: quarter 2 is the FIRST row of the table.
- Evidence: the table rows are 2, 1, 0 from top to bottom.
- Confidence: medium
- Suggested fix: "Start in the top row, the latest quarter (2), and work down to today."
- Tier 2: Agreed. Now 'Start in the top row, the latest quarter (2), and work down to today.'

### R266 · 2026-12-29 · 2.2 s2 lab gate c2-loop (and c2-ahead) · status: fixed (tier 2, 181f582)
- Where: lab lesson 2, "Does it fit together?"
- Suspicion: c2-ahead asks for the percent above today's WISH; c2-loop then says winners "printed 6% above today's level". The step "wish = price level" (marginal cost at its normal level) is not on the screen; it is explained only two screens later (c2-hat). The note states the condition ("if the wish equals the price level").
- Evidence: read screen by screen (_lab-rules.md: every screen stands on its own).
- Confidence: medium
- Suggested fix: add to c2-loop: "Real marginal cost is at its normal level, so today's wish equals today's price level."
- Tier 2: Agreed. c2-loop now says that real marginal cost is at its normal level, so today's wish equals today's price level and the gap is 6%. The same reason was added to note 3.8 (it only said 'if') and to the formula sheet.

### R267 · 2026-12-29 · 2.2 s2 note 3.4, lab gate c2-beta (Basics: discount factor) · status: fixed (tier 2, 181f582)
- Where: Basics box in note 3.4; lab screen "Basics: money later is worth less"
- Suspicion: Chugh p. 124 defines β as a discount on UTILITY (impatience). The note and lab apply it at once to euros of profit (EUR 100 later counts as EUR 95) and cite Chugh there, without saying that this is a different step (a firm's discount factor comes from households' utility, or from an interest rate).
- Evidence: pdftotext of chugh.pdf p. 124: "utility further out in the future is not as valuable". Both quoted phrases match. Note 3.5 later explains the link to households for Δ.
- Confidence: low
- Suggested fix: one sentence: "Chugh says this for utility; a firm owned by households counts later profits the same way (3.5)."
- Tier 2: Agreed. Walsh p. 324, note 9 gives the link: firms are owned by households, so they discount as households do. One sentence with that cite in note 3.4 and in lab c2-beta.

### R268 · 2026-12-29 · 2.2 s2 clip t22-reset, steps 7 and 10 · status: fixed (tier 2, 181f582)
- Where: clip c2.7 (weights 1/4 and 3/4) and c2.10 (graph of the rising wish)
- Suspicion: (a) The weights 1/4 and 3/4 appear without the sum that gives them (1 of 4 counted quarters, or 1 - 0.75), though the "recall before reuse" rule asks for it; the voice says only "today has a weight of one quarter". (b) In c2.10 the red dashed line (today's wish) has no label and the price axis has no name.
- Evidence: frames at 133-147 s and 206-220 s.
- Confidence: low
- Suggested fix: add "1 of 4 = 1/4, 3 of 4 = 3/4" above the sums; label the dashed line "today's wish" (needs a re-render).
- Tier 2: Agreed. Step 7 shows 'chances: today 1 + later 3 = 4' before 1/4 and 3/4 appear; step 10 has an axis name, the label 'today's wish' (the line now stays) and +3% on the axis. Clip now 4:41.

### R269 · 2026-12-29 · 2.2 s2 clip t22-reset, steps 7, 8, 11; note 3.11 · status: fixed (tier 2, 181f582)
- Where: voice of the clip; first bullets of note 3.11
- Suspicion: 'A weight of one quarter', 'three quarters of six': in this story a quarter is also a period of three months.
- Evidence: read the script as a beginner.
- Confidence: high
- Tier 2: found in Tier 2. The voice now says 'one fourth' and 'three fourths'; the note says 26% (1 − 0.7425).

### R270 · 2026-12-29 · 2.2 s2 clip t22-reset, step 6 · status: fixed (tier 2, 181f582)
- Where: table of expected profits
- Suspicion: 200 and 233 appeared without the sums behind them (rule: highlight inputs with totals).
- Evidence: recomputed: 80 + 3 × 40 = 200; 74 + 3 × 53 = 233 (exact 232.7).
- Confidence: high
- Tier 2: found in Tier 2. The table shows both sums and the voice reads them.

### R271 · 2026-12-29 · 2.2 s2 note 3.7, 3.9, 3.10 · status: fixed (tier 2, 181f582)
- Where: widget text; 'the wish in logs'; long steps
- Suspicion: 'How long matters more than how high' is not shown by the widget (the height never changes). 'In normal times, when all prices are flexible' mixes two ideas. 3.9 and 3.10 each held two ideas in one step.
- Evidence: read as a beginner; moved the widget.
- Confidence: high
- Tier 2: found in Tier 2. Reworded; 3.9 and 3.10 each split by an unnumbered step (The average in logs; Check it with Ana: work backwards), 39 steps on the page.

### R272 · 2026-12-29 · 2.2 s2 lab lesson 2, seven screens · status: fixed (tier 2, 181f582)
- Where: gates c2-shares, c2-omega, c2-temp, c2-news, c2-ahead, c2-loop, c2-slide
- Suspicion: 'Wish', ω or Σ used without saying what they are (rule: every screen stands on its own).
- Evidence: read screen by screen.
- Confidence: high
- Tier 2: found in Tier 2. Each screen now defines them in a few words.

### R273 · 2026-12-29 · 2.2 s3 note §4 (Walsh cites), formula sheet · status: fixed (tier 2, 181f582)
- Where: site/sergio/02-new-keynesian/02-calvo-nkpc.qmd, 4.3, 4.6, 4.8, 4.9 and "Why marginal cost, and not output?"
- Suspicion: the notation mapping to Walsh is missing, and it can mislead. Walsh's kappa (eq. 8.23, p. 328) is the slides' k-tilde. The note later says the slides write kappa for a DIFFERENT slope, the one on the output gap (slide 31: kappa = gamma × k-tilde). A reader who opens Walsh p. 328 reads "a rise in w reduces kappa" about what the page calls k-tilde.
- Evidence: pdftotext of walsh.pdf p. 328 (kappa = (1 − w)(1 − beta w)/w); slide 31 image; no "Walsh writes kappa" sentence on the page. CLAUDE.md: state the mapping when a book's notation differs.
- Confidence: high
- Suggested fix: after @eq-ktilde: "Walsh calls this number kappa (his eq. 8.23). The slides keep kappa for the slope on the output gap (slide 31), so we write k-tilde."
- Tier 2: Agreed (Walsh eq. 8.23, pp. 327-328; slide 31). A short 'warning about letters' after the formula in 4.3; the mapping also in the formula sheet and the glossary. 4.8 now also says that slide 41 writes x_t for marginal cost, while slide 31 uses x_t for the output gap.

### R274 · 2026-12-29 · 2.2 s3 lab lesson 3: c3-lead, c3-reasons, c3-walk, c3-expect, c3-order, c3-check · status: fixed (tier 2, 181f582)
- Where: site/sergio/02-new-keynesian/lab/02-calvo-nkpc.qmd
- Suspicion: screens do not stand on their own. "lead" is defined on c3-avg only and then used without its meaning (new price minus price level) on c3-lead, c3-expect and c3-order. "Wish" is not explained on c3-reasons and c3-check. c3-walk and c3-order give "ω = 0.8" without saying that ω is the chance to keep the price.
- Evidence: read screen by screen (_lab-rules.md). Same kind as R272.
- Confidence: medium
- Suggested fix: a few words on each screen ("lead: new price minus price level", "wish: the best price for this quarter alone", "ω: chance to keep the price").
- Tier 2: Agreed. All six screens now define lead, wish or ω where they use them; c3-reasons also shows why wish minus price level = extra cost. Same kind of fix on c3-two and c3-proof (ω, β, k-tilde).

### R275 · 2026-12-29 · 2.2 s3 note 4.6 (solved forward) · status: fixed (tier 2, 181f582)
- Where: "The same curve, one quarter later: E_t π_{t+1} = β E_t π_{t+2} + k-tilde E_t φ_{t+1}"
- Suspicion: a step is skipped. One quarter later the curve has E_{t+1} on the right; turning it into E_t uses that today's forecast of tomorrow's forecast is today's forecast (law of iterated expectations). It is not said, and a search of site/sergio found no place that teaches it.
- Evidence: grep for "iterated", "forecast of ... forecast" in site/sergio: no hit. CLAUDE.md: never skip algebra steps.
- Confidence: medium
- Suggested fix: one sentence with an example: "take today's forecast of both sides; today's best guess of tomorrow's guess about quarter t+2 is today's guess about t+2."
- Tier 2: Agreed. 4.6 now writes next quarter's curve with E_{t+1}, takes today's forecast of both sides, and explains the law of iterated expectations with an example.

### R276 · 2026-12-29 · 2.2 s3 clip t22-nkpc, step 9 · status: fixed (tier 2, 181f582)
- Where: sums "0 + 1 = 1", "1 + 1 = 2", "2 + 1 = 3", "3 + 1 = 4"
- Suspicion: the "1" that each quarter adds is never written as 1/12 × 12 = 1 on this screen; it has to be computed from the formula in the corner and the "cost +12%" label.
- Evidence: frames at 166-190 s.
- Confidence: low
- Suggested fix: one line "1/12 × 12 = 1 from each dear quarter" (needs a re-render).
- Tier 2: Agreed. Step 9 now shows and says 1/12 × 12 = 1, 'added by each quarter of high costs', before the sums. Clip now 4:38.

### R277 · 2026-12-29 · 2.2 s3 clip t22-nkpc, steps 3 and 10 · status: fixed (tier 2, 181f582)
- Where: step 3 (from the winners' rule to the lead); step 10 (table rows "new curve", "old curve")
- Suspicion: (a) "today's wish" turned into "today's extra cost" without a reason, a skipped step. (b) The rows did not say that they show inflation.
- Evidence: frames at 45-63 s and 200-225 s.
- Tier 2: (a) New line on screen and in the voice: wish − average = today's extra cost (transcripts updated). (b) Rows now read "inflation, new" and "inflation, old".

### R278 · 2026-12-29 · 2.2 s3 note 4.4-4.6 and Predict, lab c3-read · status: fixed (tier 2, 181f582)
- Where: 4.6 "the last term fades out"; Predict explanation; 4.4, 4.5 "a quarter"; lab c3-read category for β
- Suspicion: (a) The last term fades because β^i shrinks, but the examples use β = 1. (b) The Predict points to 4.10 for the size of inflation; 4.7 already gives it. (c) "A quarter" as a fraction in a story that counts in quarters (as R269). (d) β was sorted under "impatience", but a higher β means more patience, as the later screens say.
- Evidence: read as a beginner; compared with 4.7, 4.9, c3-beta and c3-lucas.
- Tier 2: (a) both cases explained; (b) points to 4.7 and 4.10; (c) "one fourth", "one café in four"; (d) category "patience".

### R279 · 2026-12-29 · 2.3 s1 note 3.4 · status: fixed (181f582)
- Where: site/sergio/02-new-keynesian/03-household.qmd, "The same rule for everybody": "sessions 2 and 3 of this topic will do that"
- Suspicion: "sessions" is build vocabulary; the learner sees only "part 1 of 4" (index) and has no idea what a session is.
- Evidence: the only hit of "session N" in the site sources; BUILD.md uses s1-s4 for build sessions.
- Confidence: high
- Suggested fix: "the next parts of this topic will do that".
- Tier 2: "the next parts of this topic".

### R280 · 2026-12-29 · 2.3 s1 note 2.4 · status: fixed (181f582)
- Where: note 2.4, after @eq-mu: "It is equation (1) on slide 17"
- Suspicion: slide 17's equation (1) is C_t^(-σ) − λ_t = 0 (the first-order condition), not U'(C) = C^(-σ).
- Evidence: slide 17 page image. "The rule by calculus" quotes it correctly, with λ.
- Confidence: low
- Suggested fix: "It is the first term of equation (1) on slide 17".
- Tier 2: slide 17 checked: equation (1) is C_t^(-σ) − λ_t = 0. The note now says that equation (1) starts with C^(-σ).

### R281 · 2026-12-29 · 2.3 s1 lab coverage · status: fixed (181f582)
- Where: site/sergio/02-new-keynesian/lab/03-household.qmd
- Suspicion: the lab does not cover every section of the note (lab rule "Comprehensive"): no screen for "The rule by calculus, two ways" (budget put in; Lagrangian and what λ is, which slide 17 needs next), none for negative utility (2.5), and σ = 0 appears only in a table and a hint.
- Evidence: all 35 screens read; grep for Lagrang / chain rule in the lab finds nothing.
- Confidence: medium
- Suggested fix: add one or two screens on λ = marginal utility now (new content, so a small build).
- Tier 2: three screens added: h1-negative (a score below zero), h2-calculus (budget put in, chain rule), h2-lambda (Lagrangian, λ = 0.1 for Paul). σ = 0 is a column in the table of "What the dial does". Lab now 38 screens.

### R282 · 2026-12-29 · 2.3 s1 note 3.3 Predict · status: fixed (181f582)
- Where: note 3.3 Predict ("12 now and 7.5 later: move one basket to later?"), below the 3.2 table
- Suspicion: the table just above already shows that 10/10 scores higher than 12/7.5 and calls it the best plan, so there is nothing left to predict.
- Evidence: 3.2 table sums 4.097 (12, 7.5) and 4.145 (10, 10), and the sentence under it.
- Confidence: medium
- Suggested fix: move the Predict above the 3.2 table, or ask it about a plan and income not in that table.
- Tier 2: the Predict moved above the score table, to the top of 3.2, and no longer quotes numbers from below; 3.3 starts from the plan 12 / 7.5.

### R283 · 2026-12-29 · 2.3 s1 lab h1-power · status: fixed (181f582)
- Where: lab screens h1-sigma, then h1-power
- Suspicion: h1-sigma prints "with the slope U'(C) = C^(-σ)", and the next screen asks for the slope with σ = 3. The answer can be read off without the power rule.
- Evidence: both screens (390 px sheets).
- Confidence: medium
- Suggested fix: leave the slope off h1-sigma (show the table of values only) and let h1-power derive it.
- Tier 2: the two screens swapped: the learner derives the slope with the power rule first, then the general C^(-σ) is stated and used.

### R284 · 2026-12-29 · 2.3 s1 clip t23-household, step 10 · status: fixed (181f582)
- Where: clip 193-222 s
- Suspicion: the voice says "the interest rate rises to fifty percent", but 50% is not on screen (only 1.5); step 11 is the first to show "r = 50%". A muted viewer cannot tell what changed from the caption "A higher interest rate moves spending to later". Clip rule: spoken numbers = numbers on screen.
- Evidence: frames at 208 and 221.8 s.
- Confidence: medium
- Suggested fix: a small "r: 25% → 50%, β = 0.8" card at the start of step 10.
- Tier 2: card "β = 0.8, r: 25% → 50%" appears, boxed, when the voice names the interest rate.

### R285 · 2026-12-29 · 2.3 s1 clip t23-household, steps 7-8 · status: fixed (181f582)
- Where: the plan table, row "14 / 5"
- Suspicion: its cost and gain cells stay empty through steps 7-8 (the note gives 0.071 and 0.200), so the puzzle's "spend what you earn" answer is crossed out in step 12 without having been shown to fail with numbers.
- Evidence: frames at 132-170 s; note 3.3 table.
- Confidence: low
- Suggested fix: fill the two cells when step 8 sums up.
- Tier 2: step 7 now works out row 14 in voice and on screen (cost 1/14 = 0.071, gain 1/5 = 0.200), so "spend 14" fails with numbers.

### R286 · 2026-12-29 · 2.3 s1 lecture page · status: fixed (181f582)
- Where: lecture/03-household.qmd: "Note sections: 2.2 Utility to 3.9 ..."
- Suspicion: the clip does not explain the substitution and income effects (the main content of 3.9), nor σ = 1 as a limit (2.5); only 3.9's last part ("given tomorrow") is in step 11.
- Evidence: manim/Household.txt and t23.py SAY, all 12 steps.
- Confidence: low
- Suggested fix: add these two to the "Only in the note" sentence, or end the range at 3.6 and name "what the model uses".
- Tier 2: range now 2.2 to 3.6 plus "What the New Keynesian model uses"; σ = 1 and the two effects are listed as not in the clip. The proof is in the lab too since R281, so it moved to "Only in the note and the lab" (Tier 1's fix 181f582 was right when made).

### R287 · 2026-12-29 · 2.3 s1 note 3.9 · status: fixed (181f582)
- Where: note 3.9, the two effects
- Suspicion: the borrower's case (both effects cut spending today) is not stated in the section; it first appears in the practice solution (e). The lab (h2-effects) teaches it, so the note, the source of truth, has less than the lab.
- Evidence: note 3.9 text against lab h2-effects and practice (e); Mankiw ch. 16 leaves the borrower to a problem (p. 476).
- Confidence: low
- Suggested fix: one sentence after "For a saver the two pull C1 in different directions".
- Tier 2: one sentence on the borrower after the saver.

### R288 · 2026-12-29 · 2.3 s1 note 3.6 and lab h2-react · status: fixed (181f582)
- Where: note 3.6 "one percentage point more interest makes consumption grow by about 1/σ points more", its numq (σ = 0.5 → 2 points); lab h2-react "Growth reacts to the interest rate with 1/σ"
- Suspicion: this needs r small (ln(1 + r) ≈ r). The page's rates are 25-100% over ten years. The exact change of ln(C2/C1) per point is 1/(σ(1 + r)): 0.8/σ at r = 25%, 0.67/σ at 50%.
- Evidence: derivative of @eq-growth-log before the approximation; ln 1.5 = 0.405 against r = 0.5.
- Confidence: medium
- Suggested fix: say "when r is small, as over one quarter" next to the sentence and in the question.
- Tier 2: note 3.6 says that this needs a small r and points to the exact equation for Rita; the question says that rates are small; the lab says "works through 1/σ".

### R289 · 2026-12-29 · 2.3 s1 clip t23-household, steps 11-12 (and 4) · status: fixed (181f582)
- Where: step 11 "divided by one point two"; step 12 "ten now, and ten later"; step 4, the 1% box
- Suspicion: 1.2 comes from step 10 and is no longer on screen (rule "recall before reuse"). Step 12 returns to 10 and 10 without saying that the rate is 25% again. The box in step 4 almost touches the edge of the frame.
- Evidence: frames at 85, 226-262 s.
- Tier 2: step 11 shows β(1 + r) = 0.8 × 1.5 = 1.2 and the voice says "from before"; step 12 opens with "back at twenty-five percent interest" and shows r = 25%; box moved left. Clip now 4:33 (was 4:24), 93 cues, none late.

### R290 · 2026-12-29 · 2.3 s1 note 3.1, 3.6, 3.9 · status: fixed (181f582)
- Where: three long steps with two ideas each; also the small note under the table of "The three slopes"
- Suspicion: too much for one step. "The fractions below the line" are not fractions.
- Evidence: read as a beginner.
- Tier 2: split by unnumbered steps: The whole life in one line; The same rule in growth rates; What the New Keynesian model uses (28 steps). "The numbers below the line cancel again".

### R291 · 2026-12-29 · 2.3 s1 lab h2-gain, h2-decide, h2-find, h2-equal, h2-react, h2-today, h2-watch · status: fixed (181f582)
- Where: seven lab screens of lesson 2
- Suspicion: β, r or σ used without their meaning, 1.2 without 0.8 × 1.5, and the Watch question without its rule (each screen must stand on its own).
- Evidence: _lab-rules.md; each screen read alone.
- Tier 2: meanings, the product and the rule added on each screen.

### R292 · 2026-12-29 · 2.3 s2 note 4.4 · status: fixed (181f582)
- Where: site/sergio/02-new-keynesian/03-household.qmd, "His best plan we can find with section 3"
- Suspicion: the Euler equation of section 3 was derived for two periods. The note applies it to an endless plan without saying why it holds between any two neighbouring periods. "Savings back where they were" is then argued in words only.
- Evidence: read as a beginner; sections 3.3-3.5 speak of "now" and "later" only.
- Confidence: medium
- Suggested fix: one sentence: the move-one-basket test works for any two neighbouring periods, with all other periods held still.
- Tier 2: why it holds is now said: the one-basket test works for any two periods that follow each other, all others held still. Spending 11 (48.75, 47.19, …) and 9 (51.25, 52.81, …) show why the savings must come back to where they were.

### R293 · 2026-12-29 · 2.3 s2 clip t23-doors, steps 4, 10, 11 · status: fixed (181f582)
- Where: manim/t23.py class Doors
- Suspicion: step 4 writes β(1 + r) without β being named (the voice says "later utility counts 0.8"). Step 10 uses χ = 3.2 and N = 0.5 for the first time: the clip never said what χ is, or that Rita works half of her time (only wages €80 and "all her time 160"). Steps 10-11 reuse C = 10, price €10 and r = 25% without bringing them back ("recall before reuse"; r = 25% was only given for Hugo).
- Evidence: frames at 108, 262, 292 s; Doors.txt lines 2, 4, 10, 11.
- Confidence: medium
- Suggested fix: a small "from before" card in steps 10-11 (C = 10, P = €10, N = 0.5, i = 25%), and name β and χ.
- Tier 2: step 4 names β and r; step 10 opens with a card (C = 10, €10), says what χ and N are and works out 3.2 × 0.5 = 1.6; step 11 opens with a card (€10, 0.1, 25%, β = 0.8). Clip now 5:49.

### R294 · 2026-12-29 · 2.3 s2 note 4.2 term table at 390 px · status: fixed (181f582)
- Where: "Term by term" table under @eq-budget-real
- Suspicion: the formulas break inside the narrow column: "(1 + / i_{t-1}) B_{t-1}/P_t" and "16 × 0.5 = 8" on three lines.
- Evidence: screenshot checks/out-203-note-budget-real-390-light.png. Nothing is cut; the overflow checks pass.
- Confidence: medium (cosmetic)
- Suggested fix: shorter middle column, or keep each formula on one line.
- Tier 2: new column widths, the formula kept on one line, the two sums moved to the small note under the table.

### R295 · 2026-12-29 · 2.3 s2 lab h3-account · status: fixed (181f582)
- Where: lab/03-household.qmd, "In or out?"
- Suspicion: the screen says there are four kinds of income, but the list to sort has only three; old cash appears only in the success message.
- Evidence: the sortItems list (wages, bonds, profits come in).
- Confidence: low
- Suggested fix: add the item "cash he kept from last period".
- Tier 2: item "cash he kept from last period" added; the success message says that cash and bonds stand on both sides.

### R296 · 2026-12-29 · 2.3 s2 note 4.1 · status: fixed (181f582)
- Where: small note under the first table: "A period is ten years, as before, and all amounts are per month"
- Suspicion: confusing for a beginner: flows "per month", but cash and bonds are stocks, and the 25% interest is for ten years.
- Evidence: read as a beginner.
- Confidence: low
- Suggested fix: say "all amounts are in euros of a typical month; the 25% is the interest over one period of ten years", or drop the timing remark.
- Tier 2: the note now says that every amount is divided by the 120 months of the period, cash and bonds too, and that the 25% is for the whole period (2.3% a year).

### R297 · 2026-12-29 · 2.3 s2 clip t23-doors step 8 · status: fixed (181f582)
- Where: clip t23-doors step 8
- Suspicion: 9.005 fell from the sky.
- Evidence: own pass, frames.
- Tier 2: one fifth of 47.5 = 9.5, then 0.8 × 5 × ln 9.5 = 9.005; the gain today (+0.182) and the loss tomorrow (−0.205) are shown.

### R298 · 2026-12-29 · 2.3 s2 clip t23-doors steps 6, 11, 12 · status: fixed (181f582)
- Where: clip t23-doors steps 6, 11, 12
- Suspicion: the box in step 6 cut its labels; V₁ and the 0.002 of cash came without a name or a sum; step 12 shows σ and η, never given for Rita.
- Evidence: own pass, frames.
- Tier 2: box takes in the labels; V₁ = 0.0125 and 0.04/20 = 0.002 with a legend; "Rita has σ = 1 and η = 1".

### R299 · 2026-12-29 · 2.3 s2 note 4.4 and 4.9 · status: fixed (181f582)
- Where: note 4.4 and 4.9
- Suspicion: two long steps with two ideas each.
- Evidence: read as a beginner.
- Tier 2: split by unnumbered steps: What is this plan worth to him?; Bonds and money with Rita's numbers (48 reveal steps). Glossary and 4.11 link to them.

### R300 · 2026-12-29 · 2.3 s2 note fig-doors · status: fixed (181f582)
- Where: note fig-doors
- Suspicion: the dashed line ran through a value label.
- Evidence: screenshot.
- Tier 2: labels now stand at the foot of the bars, in white.

### R301 · 2026-12-29 · 2.3 s2 note 4.8, 4.10, fig-bellman · status: fixed (181f582)
- Where: note 4.8, 4.10, fig-bellman
- Suspicion: the numbers (1)–(4) were not said to be the slide's; the columns of the 4.10 table were too narrow; the curve was not named.
- Evidence: read as a beginner, 390 px.
- Tier 2: one sentence each, new column widths.

### R302 · 2026-12-29 · 2.3 s2 lab h3-focc, h3-focn, h3-match, h3-cash · status: fixed (181f582)
- Where: lab h3-focc, h3-focn, h3-match, h3-cash
- Suspicion: σ, χ, η and 0.05/M used without their meaning.
- Evidence: _lab-rules.md; each screen read alone.
- Tier 2: meanings added; h3-cash recalls 0.005 + 0.020 = 0.025.

### R303 · 2026-12-29 · 2.3 s2 lab h3-where · status: fixed (181f582)
- Where: lab h3-where
- Suspicion: the cite was glued to the task.
- Evidence: screenshot.
- Tier 2: blank line before the cite.

### R304 · 2026-12-29 · 2.3 s3 note 5.9 "The average of a product" · status: fixed (bab5a85)
- Where: site/sergio/02-new-keynesian/03-household.qmd, step {#euler-average}
- Suspicion: the step blames the whole gap on "the average of a product is not the product of the averages", but the slides' form also replaces the average of 1/P by 1 over the average P. In the table E[10/P] = 1.042 (not 1), so the gap 0.108 − 0.100 is two effects: 1/P averaging (0.104 − 0.100) and the product (0.108 − 0.104). "With the averages of the pieces" uses 10/10, which is not the average of the first piece.
- Evidence: recomputed in Python: average of 10/P = 1.0417, times 0.10 = 0.1042; true average 0.1083.
- Confidence: medium
- Suggested fix: name both steps, or say "the slides use P_t / E P_{t+1} times E C, which is not exactly the average of the product".
- Tier 2: confirmed (1.0417 × 0.10 = 0.1042, true 0.1083). The step now has a column for P/P tomorrow and names both parts of the gap: 1/P under the line, and the two pieces moving together.

### R305 · 2026-12-29 · 2.3 s3 lab h4-average · status: fixed (bab5a85)
- Where: site/sergio/02-new-keynesian/lab/03-household.qmd, screen h4-average
- Suspicion: "The exact equation has the average of 1/P tomorrow" is incomplete: it has the average of 1/P times C to the power −σ together, both tomorrow. The screen shows only half of the approximation that the note explains.
- Evidence: compared with @eq-euler in the note and the screen h4-order.
- Confidence: medium
- Suggested fix: say that tomorrow's consumption is taken as known here, so only 1/P is uncertain.
- Tier 2: the screen now says that the exact equation averages 1/P and marginal utility together, and takes consumption tomorrow as known to look at 1/P alone.

### R306 · 2026-12-29 · 2.3 s3 formula sheet and note 5.9, the two forms of the Euler equation · status: fixed (bab5a85)
- Where: site/formulas.qmd, "Euler equation (2.3, slides 20–21)"; note step {#euler-read}
- Suspicion: the two forms are joined by "or" (formula sheet) and "With it, the Euler equation is slide 21" (note 5.9) as if they were equal; they are equal only without uncertainty. The note says so one step later, the formula sheet and glossary not at all.
- Evidence: the note's own table in {#euler-average}.
- Confidence: low
- Suggested fix: add "approximately, under uncertainty" to the formula-sheet entry.
- Tier 2: formula sheet, glossary and 5.9 now say that the slides' form is exact when the future is known and otherwise an approximation.

### R307 · 2026-12-29 · 2.3 s3 clip t23-euler, step 5 · status: fixed (bab5a85)
- Where: manim/t23.py, class Euler, step 5
- Suspicion: a lone "0", then "0 × 0.2", floats below the equation with no left-hand side for several seconds; the learner cannot tell what it is.
- Evidence: frames at 55% and 80% of step 5 (checks/lib/stepframes.py).
- Confidence: low
- Suggested fix: show the whole number line's left side first, or put the 0 under its fraction.
- Tier 2: dV/dw = and the plus sign now stand first, and every number sits under its own term. The direct effect 0.1 is recalled from step 3.

### R308 · 2026-12-29 · 2.3 s3 clip t23-euler, step 10 · status: fixed (bab5a85)
- Where: manim/t23.py, class Euler, step 10
- Suspicion: the four labels sit at fixed, wide positions and not under their terms ("lost today" is well left of C_t); only the colour links them.
- Evidence: frames of step 10.
- Confidence: low
- Suggested fix: place each label under its term (next_to with DOWN), with short leader lines if they collide.
- Tier 2: the terms of the equation are spread so that each label stands under its term; the line from step 9 is recalled above, and E_tP_t+1 is written as on slide 21.

### R309 · 2026-12-29 · 2.3 s3 note 5.4, 5.8, 5.10 · status: fixed (bab5a85)
- Where: {#envelope-theorem}, {#euler-proof}, {#euler-today}
- Suspicion: two long steps; the slides' own path to the Euler equation stood in one dense small line. Slide 20 says it divides by λ_t = V₁(B_t−1, M_t−1)/…, but then V₁ does not cancel; its equation (10) needs λ_t from (4). "A fourth reason to spend more" had no first three.
- Evidence: slides 17–21 read as images; algebra redone.
- Tier 2: two unnumbered steps split off (The theorem in Hugo's numbers; Check it, and find it on the slides), each with a question, the slides' path in four lines, the slip named. Note now 69 steps.

### R310 · 2026-12-29 · 2.3 s3 lab h4-routes, h4-bad, h4-today, h4-rest · status: fixed (bab5a85)
- Where: lab lesson 4
- Suspicion: the direct effect 0.125 and the worth 5/37.5 came without a reason; β and r used without their meaning.
- Evidence: _lab-rules.md; each screen read alone.
- Tier 2: reasons and meanings added on the screens.

### R311 · 2026-12-29 · 2.3 s3 clip t23-euler, steps 2 and 11 · status: fixed (bab5a85)
- Where: manim/t23.py, class Euler
- Suspicion: w′ was never explained and not in the table (rule: derived variables go in the table); step 11 showed the solved equation without the line it comes from.
- Evidence: frames of steps 2 and 11.
- Tier 2: column w′ (50, 51.25, 51) with its meaning; 1/C today = β(1 + r) × 1/C tomorrow shown and solved. Clip now 5:23.

### R312 · 2026-12-29 · 2.3 s4 clip t23-work-cash, step 10 (note §6 clip) · status: fixed (bab5a85)
- Where: manim/t23.py, class WorkCash, step 10; note {#money-proof}
- Suspicion: the clip shows slide 23's money condition as a result, read in words, and never derives it, although slide 22 gets its proof in step 3. `_manim-rules.md` asks for a clip that explains every detail of its mini section; the course rule is never to skip algebra. The lecture learner meets the proof only in the note and lab (the lecture page now says so).
- Evidence: narration and frames of steps 9–11; note 6.8 has six algebra steps.
- Confidence: low
- Suggested fix: either a short proof step (cash today plus its worth tomorrow equals the bond's) or accept the omission and record it.
- Tier 2: the proof is now step 10 of the clip (bond λ/P, cash = help + worth tomorrow, divided by 1 + i, bracket simplified); step 11 turns it into slide 23. The lecture page no longer lists it as missing. Clip now 5:51.

### R313 · 2026-12-29 · 2.3 s4 lab h5-demand · status: fixed (bab5a85)
- Where: lab lesson 5, the `ok` text of h5-demand
- Suspicion: "In lesson 3 he went down to €5 ... There he also consumed less, 6.67". Lesson 3 (h3-cash) never states a consumption of 6.67; it only changes the worth of a euro in bonds to 0.030. The reader cannot check the sentence and may think he missed it.
- Evidence: grep of the lab: 6.67 first appears as a consumption in h4-today (lesson 4, for another question). The number itself is right (λ = 0.030 × 5 = 0.15, so C = 6.67).
- Confidence: medium
- Suggested fix: "There a basket was also worth more (0.15: he bought only 6.67)".
- Tier 2: confirmed: lesson 3 never states 6.67. The text now derives it from lesson 3's own number: 0.030 utils per euro, a basket of €5 worth 0.15, so 1/0.15 = 6.67 baskets.

### R314 · 2026-12-29 · 2.3 s4 note 6.5, labour widget, item 1 · status: fixed (bab5a85)
- Where: {#labour-widget}
- Suspicion: "move σ from 1 to 0 and then to 4 ... The orange one turns: rising, flat, falling". Following the instruction gives flat, rising, falling; the listed order is that of σ going from 0 to 4.
- Evidence: workHours: the no-savings exponent is (1 − σ)/(η + σ), zero at σ = 1.
- Confidence: low
- Suggested fix: "move σ from 0 to 4. ... rising, flat (at 1), falling."
- Tier 2: confirmed (exponent (1 − σ)/(η + σ)). Now "from 0 to 4: rising at first, flat at σ = 1, then falling".

### R315 · 2026-12-29 · 2.3 s4 clip t23-work-cash, poster · status: fixed (bab5a85)
- Where: site/media/t23-work-cash-poster.jpg (note 6 clip, lecture 4, lab h5-watch)
- Suspicion: the poster is a frame of step 5 that already shows the answer to the opening puzzle (N = 0.625, she works more). `_manim-rules.md`: a frame from before the answer shows.
- Evidence: poster as shown in the lab and note screenshots. The poster was left unchanged when tier 1 re-rendered the clip.
- Confidence: medium
- Suggested fix: take the poster from the end of step 1 (the two questions).
- Tier 2: confirmed. The poster is now a frame at 21.8 s, the two questions of step 1.

### R316 · 2026-12-30 · 2.3 s4 note 6.6 (boom) · status: fixed (bab5a85)
- Where: {#boom}, @eq-wage-percent
- Suspicion: the rule % W/P = η % N + σ % C came without a derivation (rule: never skip algebra).
- Evidence: note read as a beginner; the two facts it needs are in 2.6 and topic 1.1.
- Tier 2: three short points added: χ does not change, a power multiplies the percentage, percent changes of a product add.

### R317 · 2026-12-30 · 2.3 s4 lab h5-tina, h5-temporary, h5-moneyproof, h5-moneycheck, h5-demand, h5-rate, h5-role, h5-both · status: fixed (bab5a85)
- Where: lab lesson 5
- Suspicion: symbols used without their meaning on the screen (the 4 in 4 × N × C, σ, b, γ, χ, η), and Tina's case not recalled.
- Evidence: _lab-rules.md; each screen read alone.
- Tier 2: meanings and the reason for 4 × N × C added on the screens.

### R318 · 2026-12-30 · 2.3 s4 clip t23-work-cash, steps 3, 5, 8, 12 · status: fixed (bab5a85)
- Where: manim/t23.py, class WorkCash
- Suspicion: steps skipped on screen: from the condition to slide 22 in one jump; the cost 3.2 × N not recalled before 2/3.2; 3.2 × N × C without its reason; the solved money demand without the line it comes from, and 5 and 3.5 without their sums.
- Evidence: frames of the steps.
- Tier 2: each line added on screen and in the voice and transcripts.

### R319 · 2026-12-30 · 2.4 s1 clip t24-cost, step 9 · status: fixed (bab5a85)
- Where: manim/t24.py, class Cost, step 9 (the pause)
- Suspicion: the pause screen gives the answer away: the table already has an empty row exactly where N = 0.5 belongs, and the two curves visibly cross halfway between the ticks 0.4 and 0.6.
- Evidence: frames of step 9: rows 0.4 and 0.6 with a gap between them; 'people ask' crosses 'firms pay' in mid-chart.
- Confidence: medium
- Suggested fix: lay the table out with rows 0.4 and 0.6 adjacent and add the 0.5 row in step 10; end the curves short of the crossing (or draw only the two dots) until step 10.
- Tier 2: Step 9 now shows the rows 0.4 and 0.6 next to each other and only two dots; the row 0.5 and the curve come in step 10.

### R320 · 2026-12-30 · 2.4 s1 note widget fig-flex · status: fixed (bab5a85)
- Where: note 'Try it: a town with free prices' and its question (answer 0.481)
- Suspicion: the reader is never told which χ the widget uses, so the orange curve and the 0.481 cannot be rebuilt from eq. 6.
- Evidence: helpers.flexTown sets chi = 10/(0.5^e · 10^s), i.e. N = 0.5 and Y = 10 at Z = 20, μ = 2 (0.2 for σ = 2, η = 1). Caption, list and explanation do not say so; only the small note under the σ table in 3.6 does.
- Confidence: medium
- Suggested fix: say in the caption that χ is set so that the town starts at N = 0.5 at Z = 20, μ = 2 for every σ and η, and give χ = 0.2 in the explanation.
- Tier 2: The text above the widget says how χ is set; the explanation of 0.481 gives χ = 0.2 and checks it: 0.2 × 0.481 × 14.42² = 20.

### R321 · 2026-12-30 · 2.4 s1 note, symbols · status: fixed (bab5a85)
- Where: note 2.6 widget, 3.1, 3.2 and practice
- Suspicion: σ, η, χ, μ and θ are used without their meaning in words on this page (project rule: every symbol defined at first use on each page).
- Evidence: 3.2 reads 'σ = η = 1, and the weight of effort is χ = 2'; μ first appears in 3.1 step 2 as a formula; the practice gives θ = 5 and the step to μ = θ/(θ − 1) appears only as numbers in the solution.
- Confidence: medium
- Suggested fix: add a short 'recall' line in 3.1/3.2 for μ, σ, η, and in the practice for θ.
- Tier 2: μ defined in 3.1, σ, η, χ in 3.2, the asked wage in words in 3.3, θ in the practice, μ = θ/(θ − 1) written out in the solution.

### R322 · 2026-12-30 · 2.4 s1 lab m2-inout, m2-slide, m2-sigma · status: fixed (bab5a85)
- Where: lab lesson 2
- Suspicion: screens do not stand alone: symbols the task needs are not defined on them.
- Evidence: m2-inout shows Y² = Z²/(χ × μ) with no symbol explained; m2-slide explains N, C, χ, η, σ but not W/P, Z, μ (W/P and Z/μ are answer categories); m2-sigma says η = 1 without saying what η is.
- Confidence: medium
- Suggested fix: one line of meanings on each of the three screens (without giving away which item is which on m2-inout).
- Tier 2: One line of meanings on each of the three screens; also on m2-samephi and m2-exam.

### R323 · 2026-12-30 · 2.4 s1 clip t24-cost, step 6 · status: fixed (bab5a85)
- Where: manim/t24.py step 6 table
- Suspicion: the column W/Z is never explained on screen or in the voice (it is the cost of a cup in euros), and the step from W/Z to φ (divide by P) is not said.
- Evidence: the narration names only the φ values; frames show headers W, P, Z, W/Z, φ with φ_t = (W_t/P_t)/Z_t beside them.
- Confidence: low
- Suggested fix: header or caption 'W/Z: euros a cup' and one sentence 'divide by the price, four euros'.
- Tier 2: Step 6: a line under the table says what W/Z is and that dividing by P gives φ; the voice says it with the first row.

### R324 · 2026-12-30 · 2.4 s1 note and clip numbers · status: fixed (bab5a85)
- Where: note hook, 2.2, 2.3, 2.6; clip steps 1 and 6
- Suspicion: the opening puzzle says the better machine makes 20% more (10 → 12 cups), but note 2.2, 2.3 and 2.6 let the 'better machine' make 12.5 (25% more), while the clip uses 12 (1.67, 0.42 against the note's 1.60, 0.40). The clip is embedded in the note.
- Evidence: recomputed: all values are right for their own inputs.
- Confidence: low
- Suggested fix: say in the note that the café tries a different machine (12.5), or use one value.
- Tier 2: Kept 12.5 (round numbers, pinned answers); 2.2 says that it is another machine than the one in the opening question, and the note under the 2.6 table gives the clip's 1.67 and 0.42.

### R325 · 2026-12-30 · 2.4 s1 lab m1-foc · status: fixed (bab5a85)
- Where: lab lesson 1, ok message
- Suspicion: it calls the four lines 'the full answer to exam question 2(b)', while m2-exam says a full answer also has the problem and an interpretation.
- Evidence: lab text of m1-foc and m2-exam; the note's solution has problem, Lagrangian, condition, result, proof, interpretation.
- Confidence: low
- Suggested fix: 'This is the core of the answer to 2(b)'.
- Tier 2: Now 'the core of the answer'; a full answer also states the problem and explains the result.

### R326 · 2026-12-30 · 2.4 s1 note 2.7, lab m1-share · status: fixed (bab5a85)
- Where: note {#wage-share}; lab screen 'Another face of φ'
- Suspicion: 'That is how researchers measured φ' may overstate the match: in Walsh, marginal cost is proportional (not equal) to the labour share, under a Cobb-Douglas production function, and is used in percent deviations.
- Evidence: walsh.pdf p. 305 'Measuring Marginal Cost'.
- Confidence: low
- Suggested fix: add 'under a slightly more general production function the two move in proportion'.
- Tier 2: Walsh p. 305: with a Cobb-Douglas production function marginal cost is proportional to labour's share. Added in the note and in the lab feedback.

### R327 · 2026-12-30 · 2.4 s1 note 2.5, lab m1-foc · status: fixed (bab5a85)
- Where: note 2.5, lab m1-foc
- Suspicion: The first-order condition was explained as 'the bottom of the valley', but the Lagrangian is a straight line in N, and N does not appear in the condition. (found by tier 2)
- Tier 2: Reworded; new paragraph 'Where has N gone?': at a price of 0.6 a missing cup would pay for ever more hours, at 0.4 for none, only 0.5 balances.

### R328 · 2026-12-30 · 2.4 s1 note 3.6 · status: fixed (bab5a85)
- Where: note 3.6
- Suspicion: That work stays at 0.5 was only checked for Z = 24, which looks like luck. (found by tier 2)
- Tier 2: Added the reason: 2N × ZN = Z/2, Z cancels, N = 0.5 for every Z.

### R329 · 2026-12-30 · 2.4 s1 note 3.3 and 3.6 · status: fixed (bab5a85)
- Where: note 3.3 and 3.6
- Suspicion: Two long steps. (found by tier 2)
- Tier 2: Each split by an unnumbered step: The same on slide 25; Other wishes, other answers (24 steps).

### R330 · 2026-12-30 · 2.4 s1 clip step 7, lab m2-ask, m2-toofew · status: fixed (bab5a85)
- Where: clip step 7, lab m2-ask, m2-toofew
- Suspicion: The clip used the best relative price μφ without saying where it comes from; m2-ask gave 2.5 × N × C without the division by 1/C; the first sentence of m2-toofew mixed an hour with all of the time. (found by tier 2)
- Tier 2: Clip names topic 2.1 on screen and in the voice; the division is shown; the sentence rewritten.

### R331 · 2026-12-30 · 2.4 s2 lab m3-ratio, m3-ratioproof · status: fixed (bab5a85)
- Where: lab/04-marginal-cost.qmd, screens "Rule 2: ratios" and "Prove rule 2"
- Suspicion: the first screen shows the whole proof that the second one asks for ("Call the ratio Q = X/Y. Then X = Q × Y is a product, so x-hat = q-hat + y-hat. Solve for q-hat."), with the result just above it, so the click-the-order task is copying.
- Evidence: read both screens (source and 390/1280 px screenshots). _review-checklist.md: no screen gives away a later question's answer.
- Confidence: high
- Suggested fix: cut the "Why?" paragraph from m3-ratio and leave the reason to m3-ratioproof.
- Tier 2: The proof is gone from m3-ratio; it now gives a reason that does not solve the next screen (all wages and prices +4%: 4 − 4 = 0).

### R332 · 2026-12-30 · 2.4 s2 lab m3-line · status: fixed (bab5a85)
- Where: lab/04-marginal-cost.qmd, screen "A curve becomes a line"
- Suspicion: the screen does not stand on its own. It plots 1/C² and asks where "marginal utility is 20% above normal", but never says that C is consumption or that 1/C² is marginal utility (with σ = 2).
- Evidence: screen text and screenshot; the only link is on the screen before (C to the power −σ, σ = 2).
- Confidence: high
- Suggested fix: "C is consumption. With σ = 2, one more basket is worth C to the power −2, that is 1/C² (marginal utility)."
- Tier 2: Screen defines C, σ = 2 and 1/C² as marginal utility; the axis says so too.

### R333 · 2026-12-30 · 2.4 s2 lab m3-error · status: fixed (bab5a85)
- Where: lab/04-marginal-cost.qmd, screen "How fast does the error shrink?"
- Suspicion: the screen says "the error of the rule is this percentage times itself" before asking what happens to the error when the deviations are halved, so the table is not needed.
- Evidence: screen text; the same sentence comes again as the explanation.
- Confidence: medium
- Suggested fix: keep that sentence for the explanation; let the learner read the error column.
- Tier 2: The sentence is now only in the explanation; the screen says what rule and error mean.

### R334 · 2026-12-30 · 2.4 s2 note 4.1, 4.3 · status: fixed (bab5a85)
- Where: note {#hat} ("In a steady state nothing moves any more ... every variable keeps its value") and the hats of the nominal W and P in 4.3, exercise (b), lab m3-ratio and m3-phi
- Suspicion: a steady state for the nominal W and P needs zero average inflation, which the page does not say. With inflation, P and W grow in a steady state and have no fixed normal value.
- Evidence: Walsh p. 327 (PDF 353) linearises "around a steady state in which the inflation rate is zero"; topic 2.3 #euler-level says only that all real variables have stopped moving.
- Confidence: medium
- Suggested fix: one sentence in 4.1: the slides' steady state has zero inflation [Walsh ch. 8, p. 327], so W and P also have a normal level.
- Tier 2: Checked on Walsh p. 327. Note 4.1 has the zero-inflation steady state with the quote; one sentence in lab m3-ratio.

### R335 · 2026-12-30 · 2.4 s2 clip t24-hats steps 1 and 11 · status: fixed (bab5a85)
- Where: manim/t24.py, class Hats
- Suspicion: (a) Z, χ, N, C, μ, η, σ appear in step 1 without names on screen or in the voice; N and C are named ("work and consumption") only at the end of step 11 and in step 12. (b) Step 11 gives -0.66% and +1.33% from "the exact formula", which the clip never shows.
- Evidence: frames of every step (stepframes.py) and manim/Hats.txt; clip C1 and note 3.5 have the names and the formula.
- Confidence: low
- Suggested fix: a one-line key under the slide 25 equation in step 1; "the output formula of the first clip" or show Y = (Z^(1+η)/(χμ))^(1/(σ+η)) in step 11.
- Tier 2: (a) Step 1 names Z, N, C and the fixed numbers, on screen and in the voice. (b) New step 12 shows the exact formula and works out 1.02²^(1/3) = 1.0133 and 1.0133/1.02 = 0.9934. Now 13 steps, 5:43.

### R336 · 2026-12-30 · 2.4 s2 note 4.3, lab m3-ratio · status: fixed (bab5a85)
- Where: note 4.3, lab m3-ratio
- Suspicion: '5% more euros, but 3% of that is eaten up' says 3% of the 5%, which is not what is meant. (found by tier 2)
- Tier 2: Reworded: each basket costs 3% (lab: 4%) more euros, about 2% is left.

### R337 · 2026-12-30 · 2.4 s2 note 4.4 and 4.8 · status: fixed (bab5a85)
- Where: note 4.4 and 4.8
- Suspicion: Two long steps, each with two ideas. (found by tier 2)
- Tier 2: Each split by an unnumbered step: Why does it work for every exponent?; Check it in three towns (40 steps). 4.8 is now 'What does each term say?'.

### R338 · 2026-12-30 · 2.4 s2 clip step 6 · status: fixed (bab5a85)
- Where: clip step 6
- Suspicion: The line 'x-hat + x-hat = 2 x-hat' did not say what it is the hat of. (found by tier 2)
- Tier 2: The hat of X² now stands on the left.

### R339 · 2026-12-30 · 2.4 s3 lab lesson 4 · status: fixed (bab5a85)
- Where: screens m4-solve (σ, η, z, c, n), m4-sigma (η), m4-gap (σ, η), m4-slide (σ, η), m4-why (σ, η), m4-remove (σ, η), m4-phi (σ, η)
- Suspicion: these screens use symbols without saying on the screen what they mean, against "every lab screen stands on its own" (_lab-rules.md).
- Evidence: lab source and screenshots at 390 px dark; neighbouring screens (m4-formula, m4-push, m4-count) do define them.
- Confidence: high
- Suggested fix: one short bracket per screen, as on m4-formula: "(σ: how fast baskets lose their worth, η: how fast work gets harder)"; on m4-solve also z, n, c, y.
- Tier 2: One line of meanings on each of the seven screens; also on m4-survive (μ), m4-misprint, m4-gamma and m4-sticky.

### R340 · 2026-12-30 · 2.4 s3 clip t24-gap step 9 · status: fixed (bab5a85)
- Where: manim/t24.py, class Gap, `ms` ("slide, line 2: a misprint"); embed transcript step 9 (note, lecture, lab)
- Suspicion: the screen text stands beside our third line, which is correct, and the voice never says what the misprint is, so a viewer may think our line is wrong. The transcript gives "(The second line on the slide has a misprint.)" as part of the narration, but it is not spoken.
- Evidence: frames of step 9 (stepframes.py); manim/Gap.txt step 9 has no such sentence.
- Confidence: medium
- Suggested fix: show the printed line struck through, or say it in one sentence; or drop the label (the note and lab explain the misprint).
- Tier 2: The clip now shows the printed bracket (η + σ)(ŷ − ẑ) struck through, and the voice says what it should be. Checked on slide 30. Transcript step 9 matches.

### R341 · 2026-12-30 · 2.4 s3 clip t24-gap step 4 · status: fixed (bab5a85)
- Where: manim/t24.py, class Gap, step 4, cells K[1][3] and K[2][3] (work: 0 and −0.67%)
- Suspicion: the work column is highlighted without its inputs, and the rule work = output − machines (1.33 − 2) is not shown on this screen (clip rules: highlight the inputs with the result; bring back what a number comes from).
- Evidence: code (`self.point(K[2][3])` without inputs) and frames of step 4.
- Confidence: medium
- Suggested fix: a small line "work = output − machines" and inputs=(output cell, k4) on both cues.
- Tier 2: 'work = output − productivity' stands on the screen, the voice says both subtractions, and both cues box output and productivity.

### R342 · 2026-12-30 · 2.4 s3 note 5.9 quick check "The central bank sees that output has grown a lot" · status: fixed (bab5a85)
- Where: note {#read-gamma}, the last .mcq
- Suspicion: the right option speaks of growth ("only if output has grown by more than it would have with free prices"), but the gap, and so marginal cost, depends on the level of output against the yardstick: a gap can stay positive with no growth, and fast growth from a negative gap leaves it negative or small. "Expect inflation to rise" is also loose (a positive gap means inflation higher than otherwise).
- Evidence: the page's own x = y-hat − y-hat^f (5.6).
- Confidence: medium
- Suggested fix: option "Only if output is above what it would be with free prices".
- Tier 2: Now 'output is well above normal. Does this mean that firms want to raise their prices?', with the option 'Only if output is also above what it would be with free prices'.

### R343 · 2026-12-30 · 2.4 s3 note 5.2 · status: fixed (bab5a85)
- Where: note {#yf-proof}, "The slide gives it the number 8.18 of Walsh's book. In the fourth edition it is 8.24"
- Suspicion: that 8.18 is Walsh's number (in an earlier edition) is not checked; only the fourth edition is in books/.
- Evidence: slide 27 prints (8.18) with no source line; walsh.pdf p. 329 has the formula as (8.24).
- Confidence: low
- Suggested fix: "The slide numbers it 8.18; in the fourth edition of Walsh it is 8.24", or mark the attribution "unverified".
- Tier 2: Not verifiable: only the fourth edition is in books/, and sergio/Bibliography/NewKeynesianModel.pdf does not have it. Reworded: 'The slide numbers it 8.18. In the fourth edition of Walsh's book it is equation 8.24'.

### R344 · 2026-12-30 · 2.4 s3 note fig-gap-cost · status: fixed (bab5a85)
- Where: note {#gap-widget}, x domain [−22, 22]
- Suspicion: at the starting values the bars (2, 0, 2, 4) are very short, above all at 390 px, so the widget shows little.
- Evidence: screenshot at 390 px. The domain is needed only at the extreme slider settings (about ±21).
- Confidence: low
- Suggested fix: a narrower fixed domain (e.g. ±12) with clipping noted, or narrower slider ranges for σ and η.
- Tier 2: Output and productivity now run from 0 to 3, the axis from −13 to 16 instead of ±22, and every bar carries its value. All 441 settings checked.

### R345 · 2026-12-30 · 2.4 s3 clip t24-gap steps 2, 3 and 9 · status: fixed (bab5a85)
- Where: clip t24-gap steps 2, 3 and 9
- Suspicion: η and σ were never named, and two algebra lines were skipped in the voice or on screen (bring productivity to the left; multiply out on slide 30). (found by tier 2)
- Tier 2: Step 2 names both, on screen and in the voice; step 3 says the move; step 9 has the multiplied-out line with its inputs boxed. Now 5:13, 13 steps.

### R346 · 2026-12-30 · 2.4 s3 note 5.8 and 5.9 · status: fixed (bab5a85)
- Where: note 5.8 and 5.9
- Suspicion: Two long steps with several ideas each. (found by tier 2)
- Tier 2: Split by two unnumbered steps, each with a quick check: Check it with numbers, and find a misprint; From the gap to inflation (60 steps on the page).

### R347 · 2026-12-30 · 2.4 s3 lab m4-misprint, m4-remove, m4-chain · status: fixed (bab5a85)
- Where: lab m4-misprint, m4-remove, m4-chain
- Suspicion: m4-misprint relied on 'the line before', which is not on the screen; m4-remove needed the yardstick formula; m4-chain said inflation 'rises when' cost is above normal, but the Phillips curve is about its level. (found by tier 2)
- Tier 2: The first line of the slide and its sum are shown; the yardstick formula is given; 'the higher real marginal cost is, the higher is inflation'.

### R348 · 2026-12-30 · 2.5 s1 lab e1-two, e1-shift, e1-long · status: fixed (bab5a85)
- Where: site/sergio/02-new-keynesian/lab/05-three-equations.qmd, gates e1-two, e1-shift, e1-long
- Suspicion: screens do not stand alone (_lab-rules.md). e1-two asks which letter is "how much the next quarter counts" (β) without having said what β is (same for σ, η, k-tilde: it is a pure memory match). e1-shift and e1-long use β without saying what it is; e1-long also leaves κ unexplained.
- Evidence: read of the screen texts; labshots at 390 px show no definition on those screens.
- Confidence: medium
- Suggested fix: on e1-two give the four meanings in the screen text (or make it a task that uses them); add "β: weight of the next quarter" (and "κ: slope on the gap") to e1-shift and e1-long.
- Tier 2: e1-two gives the four meanings, and its task now uses them (which number is large in this country?). β, κ and the 0.1 are explained on e1-shift, e1-long, e1-sub, e1-slump, e1-forward, e1-sum and e1-disinf.

### R349 · 2026-12-30 · 2.5 s1 lab e1-missing · status: fixed (bab5a85)
- Where: lab gate e1-missing, success message "The next two lessons build the other two."
- Suspicion: the lab has only lesson 1; the IS curve and Taylor rule are not on the site. The note says so ("not on the site yet"), the lab does not.
- Evidence: the lab file has lesson="1" only; BUILD.md plans s2 (IS) and s3 (Taylor).
- Confidence: medium
- Suggested fix: "Later lessons, not on the site yet, build the other two."
- Tier 2: 'The other two get their own lessons, which are not on the site yet.'

### R350 · 2026-12-30 · 2.5 s1 note 2.9 · status: fixed (bab5a85)
- Where: note {#one-equation}, "a new policy rule changes E_tπ_{t+1} ... but not κ"
- Suspicion: stated without Walsh's own caveat. κ contains ω, and Walsh notes that the price-adjustment process is assumed, not derived, so it is not shown to be invariant to policy (a policy giving high inflation could make firms reprice more often).
- Evidence: walsh.pdf p. 332, footnote 19: "The process for price adjustment, however, has not been derived from the underlying structure of the economic environment." The lab screen e1-lucas does say "Prices stay as sticky as before"; the note has no such condition.
- Confidence: medium
- Suggested fix: add "as long as ω stays the same; the model assumes ω and does not explain it (Walsh ch. 8, p. 332, footnote 19)".
- Tier 2: Checked p. 332, footnote 19. The note now has 'One weak point': the model assumes ω, so the answer to Lucas holds as long as prices stay as sticky as before.

### R351 · 2026-12-30 · 2.5 s1 note 2.3 · status: fixed (bab5a85)
- Where: note {#kappa-size}, "But all agree on one thing: the curve is flat."
- Suspicion: "all agree" is not supported by the cited page, which only lists values used or estimated by a few studies (0.01 to 0.05, 0.075, 0.1, 0.05).
- Evidence: walsh.pdf p. 351.
- Confidence: low
- Suggested fix: "In all these studies the curve is flat."
- Tier 2: p. 351 lists a few values only: 'in all these studies the curve is flat'.

### R352 · 2026-12-30 · 2.5 s1 clip t25-kappa step 3 · status: fixed (bab5a85)
- Where: clip, about 66 s (manim/t25.py, step 3, cue "gap" 2, pt=d[7])
- Suspicion: the pointer box around x_t covers part of the κ to its left.
- Evidence: full-resolution frame at 66.3 s: the box's left edge runs through κ.
- Confidence: medium
- Suggested fix: smaller box padding there, or a little space between κ and x_t; re-render (manim, narrate.py, remux.py).
- Tier 2: A little space between κ and x, k-tilde and φ, k-tilde and the bracket (steps 2, 3, 8, 9). Frames checked.

### R353 · 2026-12-30 · 2.5 s1 clip t25-kappa length · status: rejected
- Where: whole clip (13 steps, 312 s)
- Suspicion: _manim-rules.md asks for 2–4 minutes and one idea per clip ("split rather than run long"); this clip has κ, its size, expectations, a future boom and disinflation.
- Evidence: ffprobe 311.9 s.
- Confidence: low
- Suggested fix: ask the user, or accept; a split (steps 1–8, 9–13) is a rebuild.
- Tier 2: One idea from start to end (one equation, its slope and its shift). Earlier reviewed clips are as long (t23-work-cash 5:51, t24-hats 5:43); a split would be a rebuild.

### R354 · 2026-12-30 · 2.5 s1 clip t25-kappa step 2 · status: fixed (bab5a85)
- Where: clip steps 2–3
- Suspicion: β and E_t appear and are spoken ("beta") but are never said to mean the weight of the next quarter and "expected"; σ, η and the gap get a line each. β's meaning is not given anywhere in the clip.
- Evidence: manim/Kappa.txt and frames of steps 2, 7, 10.
- Confidence: low
- Suggested fix: add "β: how much the next quarter counts" to the notes of step 2.
- Tier 2: Step 2 says and shows what β and k-tilde mean.

### R355 · 2026-12-30 · 2.5 s1 lab coverage · status: fixed (bab5a85)
- Where: lab lesson 1 against note §2 and the exam link
- Suspicion: _lab-rules.md asks a lab to cover every method and worked result of its note. No screen covers the estimates of κ in the data (2.3), the slopes of κ as a derivation (2.4), or the proof φ̂ = (σ + η)x of Exercises 2018 (e) (the lab takes it as given from 2.4).
- Evidence: the 23 screens read one by one.
- Confidence: low
- Suggested fix: decide whether 2.4's lab is enough for the proof; otherwise a short screen or two (new content).
- Tier 2: The lab rules ask for every method of the note. Three new screens: e1-proof (proof of Exercises 2018 (e)), e1-data (0.3 at an annual rate = 0.075), e1-slope (κ rises by one k-tilde). 26 screens.

### R356 · 2026-12-30 · 2.5 s1 note 2.1 symbol table · status: fixed (bab5a85)
- Where: note {#slide31}, table of symbols
- Suspicion: k̃ and γ, both in the formulas above the table, are not in it, and k̃ is nowhere said in words on this page (only by formula and a link to 2.2).
- Evidence: read of §2.1–2.4.
- Confidence: low
- Suggested fix: two rows: k̃ "how strongly real marginal cost moves inflation", γ = σ + η "percent of cost for each percent of gap".
- Tier 2: Two rows added: k-tilde and γ.

### R357 · 2026-12-30 · 2.5 s1 clip t25-kappa steps 6, 7 and 12 · status: fixed (bab5a85)
- Where: clip t25-kappa steps 6, 7 and 12
- Suspicion: Results appeared without their sums (1/4, 1/3, 0.208, 0.25, and why a gap of −6 takes away one point). (found by tier 2)
- Tier 2: The sums stand above the factors and are boxed with the result; step 12 shows 1/6 × (−6) = −1. Now 5:26.

### R358 · 2026-12-30 · 2.5 s1 note 2.6 and the answer to exercise (e) · status: fixed (bab5a85)
- Where: note 2.6 and the answer to exercise (e)
- Suspicion: A line of algebra was skipped: from the sum of costs to the sum of gaps, and collecting (σ + η)y − (1 + η)z. (found by tier 2)
- Tier 2: Both lines added.

### R359 · 2026-12-30 · 2.5 s1 note 2.7 · status: fixed (bab5a85)
- Where: note 2.7
- Suspicion: Walsh (p. 284) shows the free disinflation for a plan announced one period ahead; the note did not say so. (found by tier 2)
- Tier 2: Said in the text.

### R360 · 2026-12-30 · 2.5 s1 note 2.7 and 2.9 · status: fixed (bab5a85)
- Where: note 2.7 and 2.9
- Suspicion: Two long steps with two ideas each. (found by tier 2)
- Tier 2: Split by two unnumbered steps, each part with its own check: Too good to be true?; Is this just the old supply and demand? (17 steps on the page).

### R361 · 2026-12-31 · 2.5 s2 note §3 Predict · status: fixed (bab5a85)
- Where: site/sergio/02-new-keynesian/05-three-equations.qmd:17 (What you'll learn) and :1110 (heading "3.10 A promise works today"), against the Predict at :645
- Suspicion: the answer of the §3 Predict is given away before it is asked: the page intro says "why a promise of the central bank already works today", and the heading of 3.10 (also in the page's contents list) says "A promise works today".
- Evidence: read of the note; checklist Pass A 5 ("no screen ... gives away a later question's answer"); R136 changed a heading for the same reason.
- Confidence: medium
- Suggested fix: "why a promise of the central bank may matter already today" (or "what a promise ... does today"); heading "3.10 What does a promise do today?".
- Tier 2: The intro and heading 3.10 now ask ('What does a promise do today?'), the lecture page too. The same intro gave away the anticipated boom of 2.6; reworded.

### R362 · 2026-12-31 · 2.5 s2 lab, lesson 2 · status: fixed (bab5a85)
- Where: screens i1-logs, i1-output, i1-curve, i1-proof (lab/05-three-equations.qmd:623, 646, 767, 849)
- Suspicion: the screens use σ and/or β without saying what they are, so they do not stand on their own.
- Evidence: 390 px screenshots of all 26 screens: "Take logs" shows ln β and σ with only C, π defined; "From consumption to output" gives "σ = 1 and ln β = −1%" without words; "Shift the curve" has "(σ = 1, ...)"; the proof screen has (1/σ) only. Other screens of the lesson do define both.
- Confidence: medium
- Suggested fix: add "(σ: how fast baskets lose their worth; β: how much tomorrow counts)" where each is used.
- Tier 2: σ and β are explained on all four screens. i1-exam lacked the formula it asks about; added.

### R363 · 2026-12-31 · 2.5 s2 formula sheet · status: fixed (bab5a85)
- Where: site/formulas.qmd:327 ("IS curve solved forward")
- Suspicion: the sum holds only if the gap is expected to be zero in the far future; the note says so (3.10) and the lab says so, the formula sheet does not.
- Evidence: read of the three texts; Walsh p. 337 solves (8.37) forward.
- Confidence: low
- Suggested fix: add "if the gap is expected to be zero in the far future".
- Tier 2: Condition added.

### R364 · 2026-12-31 · 2.5 s2 note and lab Predict · status: fixed (bab5a85)
- Where: note :646 and lab screen i1-predict
- Suspicion: the Predict speaks of a lower real rate "next year", while the model is quarterly and the note's example, the clip's puzzle and the lab use quarters ("in two quarters", "quarter 2").
- Evidence: read of note, lab and clip transcript.
- Confidence: low
- Suggested fix: "in two quarters" in both.
- Tier 2: 'In two quarters' in both, as in the clip.

### R365 · 2026-12-31 · 2.5 s2 note, promise widget · status: fixed (bab5a85)
- Where: note :1197, "Is step 1 believable?"
- Suspicion: "step 1" means item 1 of the list above, but the page is built of reveal "steps" and the clip of "steps", so it can be read wrongly; the item is also a result ("a promise about quarter 6 works just as well").
- Evidence: read of the page.
- Confidence: low
- Suggested fix: "Is it believable that a promise about quarter 6 works as well as a cut now?"
- Tier 2: The question now says what it is about: 'Is it believable that a promise about quarter 6 works as well as a cut now?'

### R366 · 2026-12-31 · 2.5 s2 clip t25-is step 3 · status: fixed (bab5a85)
- Where: clip t25-is step 3
- Suspicion: The line with ln(1 + i) − ln(1 + π) was skipped: the small-rate line came at once, before the voice named the rule. (found by tier 2)
- Tier 2: The log line is shown first, then the rule turns it into the short line.

### R367 · 2026-12-31 · 2.5 s2 clip t25-is steps 4 and 7 · status: fixed (bab5a85)
- Where: clip t25-is steps 4 and 7
- Suspicion: 9.90, −2%, −1% and −0.5% appeared without their sums. (found by tier 2)
- Tier 2: 10 − 0.1 = 9.90; −2 × 1, −1 × 1, −½ × 1.

### R368 · 2026-12-31 · 2.5 s2 clip t25-is step 11 · status: fixed (bab5a85)
- Where: clip t25-is step 11
- Suspicion: Two lines skipped: from 0 = 0 − (1/σ)r + u to r = σu, and from u-hat to the short form. (found by tier 2)
- Tier 2: Both lines shown and spoken. The clip is now 5:35.

### R369 · 2026-12-31 · 2.5 s2 note 3.3 · status: fixed (bab5a85)
- Where: note 3.3
- Suspicion: One long step with two ideas: the normal rate, and the subtraction with the hat on a rate. (found by tier 2)
- Tier 2: Split by an unnumbered step, Take the normal line away; the first part has its own check (0.5%).

### R370 · 2026-12-31 · 2.5 s2 note 3.10, The rate that keeps the gap at zero, answer to exercise (c) · status: fixed (bab5a85)
- Where: note 3.10, The rate that keeps the gap at zero, answer to exercise (c)
- Suspicion: 3.10 held a derivation and an example, and the first substitution was not written out. The short form and the logs in exercise (c) also skipped a line. (found by tier 2)
- Tier 2: 3.10 split by an unnumbered step, A promise, worked backwards; the derivation has its own check (three banks). The missing lines are written out (37 steps on the page).

### R371 · 2026-12-31 · 2.5 s2 lab screens i1-strict and i1-sum · status: fixed (bab5a85)
- Where: lab screens i1-strict and i1-sum
- Suspicion: The short form and the sum of the rates came without a reason. (found by tier 2)
- Tier 2: One line of reasoning on each screen.

### R372 · 2026-12-31 · 2.5 s3 clip t25-rule step 4 · status: fixed (bab5a85)
- Where: manim/t25.py, `Closed`, step 4 (site/media/t25-rule.mp4, about 72 to 96 s)
- Suspicion: The three equations of slide 36 show σ, β, κ and E_t, and neither the screen nor the voice says what they mean in this clip. Step 5 then gives numbers for σ and κ without naming them; β never gets a word. The earlier finding R354 was of the same kind.
- Evidence: Narration of steps 4 and 5 and the frames of step 4.
- Confidence: medium
- Suggested fix: One small line under the equations (σ: how fast baskets lose their worth; β: discount factor; κ: inflation for each percent of gap; E_t: what people expect), spoken once.
- Tier 2: Definitions of σ, β, κ and E on screen and spoken in step 4 (four short lines under the equations). The clip is now 5:34.

### R373 · 2026-12-31 · 2.5 s3 lab symbols · status: fixed (bab5a85)
- Where: lab 05-three-equations, lesson 3, screens `t1-slope` and `t1-parts`
- Suspicion: `t1-slope` shows gap = u-hat − (1/σ) × (δ × inflation + v) without saying what u-hat, σ, δ and v are. `t1-parts` uses i-hat and δ without saying what they are. Lab rule: every screen stands on its own.
- Evidence: Lab source and the 390 px screenshots.
- Confidence: medium
- Suggested fix: Add one line of definitions to each screen, as on `t1-general`.
- Tier 2: One line of definitions on `t1-slope` and on `t1-parts`.

### R374 · 2026-12-31 · 2.5 s3 lab fingerprints wording · status: fixed (bab5a85)
- Where: lab 05-three-equations, screen `t1-who`
- Suspicion: 'prices rise slowly' stands for inflation below normal. Normal inflation in the model is zero, so a beginner can read it as prices still rising, or ask why slow rises count as a minus. 'Prices rise fast' has no number to compare with either.
- Evidence: Screen text against note 4.8, which says '0.5% below normal'.
- Confidence: low
- Suggested fix: 'inflation above normal' / 'inflation below normal'.
- Tier 2: All four reports on `t1-who` now say 'inflation above / below normal', the hints say high or low inflation, and the table says what + and − mean. `t1-policy` said 'the falling prices': now 'the low inflation'.

### R375 · 2026-12-31 · 2.5 s3 note table header on a phone · status: fixed (bab5a85)
- Where: note 05-three-equations, 4.3, table of δ, at 390 px
- Suspicion: The header î = δ × 1 breaks into four short lines (î, = δ, × 1) and is hard to read as one formula. No check reports it, since nothing is cut.
- Evidence: Screenshot of §4 at 390 px, dark.
- Confidence: low
- Suggested fix: Header 'rate', and put î = δ × 1 in the note under the table, as the tables rule of CLAUDE.md says.
- Tier 2: Header is now î alone; î = δ × 1 moved to the note under the table.

### R376 · 2026-12-31 · 2.5 s3 note rate column · status: fixed (bab5a85)
- Where: note 05-three-equations, 4.1, note under the table A to D
- Suspicion: 'The last column is the rate itself, 1 + î' writes the normal rate as a bare 1. A reader who knows 1 + i from the Fisher equation can take it for a gross rate; the column shows 1.00% to 2.00%.
- Evidence: Page text against the column.
- Confidence: low
- Suggested fix: 'the normal 1% plus î'.
- Tier 2: Now 'the normal 1% plus î'.

### R377 · 2026-12-31 · 2.5 s3 clip t25-rule steps 1 and 13, note Predict and 4.8, lab t1-ask · status: fixed (bab5a85)
- Where: clip t25-rule steps 1 and 13, note Predict and 4.8, lab t1-ask
- Suspicion: The newspaper says that the bank 'has caused' the slump, and this is called false in the town with the dear beans. But the piece itself shows that there the bank's answer is what lowers output (4.6: 'It is the bank's answer that brings the slump'). (found by tier 2)
- Tier 2: The question is now who *started* the slump, everywhere. 4.8 says that in both towns output falls because of the higher rate.

### R378 · 2026-12-31 · 2.5 s3 clip t25-rule step 12 · status: fixed (bab5a85)
- Where: clip t25-rule step 12
- Suspicion: The voice compares the brake with 'one and a quarter' and the table divides 3.75, but neither number is recalled on screen (rule: recall before reuse). (found by tier 2)
- Tier 2: A line 'before: x + ¼x = 1.25x', and in the shock column û = 3.75 and 1.5ε = 3.75.

### R379 · 2026-12-31 · 2.5 s3 note 4.11 · status: fixed (bab5a85)
- Where: note 4.11
- Suspicion: The formula with the reaction to the gap came without its algebra ('the steps are those of section 4.9' in small print), and the step also held the numbers and the trade-off. (found by tier 2)
- Tier 2: Both steps written out, with a check of its own (brake 1.375 with Taylor's 0.125); the numbers are now an unnumbered step, One problem or two?, with the sums of both new rows.

### R380 · 2026-12-31 · 2.5 s3 note 4.4 · status: fixed (bab5a85)
- Where: note 4.4
- Suspicion: One long step: three equations, two tables and three explanations. (found by tier 2)
- Tier 2: Split by an unnumbered step, What is new on slide 36?; the first part has its own check (which one is not an unknown).

### R381 · 2026-12-31 · 2.5 s3 note 4.12, third limit · status: fixed (bab5a85)
- Where: note 4.12, third limit
- Suspicion: 'The answer changes the model a little' is weaker than Walsh ch. 8, p. 333, footnote 23: with a rule on expected inflation, several solutions are possible again if the reaction is too strong. (found by tier 2)
- Tier 2: Says that now. The first limit also cites Mankiw ch. 15, p. 437 for cash at negative rates.

### R382 · 2026-12-31 · 2.5 s3 note, Try it: how far can the bank get? · status: fixed (bab5a85)
- Where: note, Try it: how far can the bank get?
- Suspicion: The text says that one rate can bring the gap and inflation to zero after a demand shock, but in the widget the dot never reaches the ring. (found by tier 2)
- Tier 2: Explains why (the rule waits until something has moved) and how a bank gets there (v = 3.75 at once, as in the question of 4.10).

### R383 · 2026-12-31 · 2.5 s3 note 4.10 · status: fixed (bab5a85)
- Where: note 4.10
- Suspicion: 'The bank raises its rate (by more than inflation, if δ > 1)' as the reason why the demand line falls: with expected inflation at zero it falls for every δ above 0. (found by tier 2)
- Tier 2: The real rate rises by just as much as the rate, because expected inflation is zero.

### R384 · 2026-12-31 · 2.5 s3 note 4.1 and 4.3, lab t1-unique · status: fixed (bab5a85)
- Where: note 4.1 and 4.3, lab t1-unique
- Suspicion: 'Anticipated part of policy' for an answer to today's inflation, which nobody knew yesterday; 'one calm answer' never said what calm means. (found by tier 2)
- Tier 2: 'What follows from the rule, and the surprise'; calm = inflation and the gap do not run away.

### R385 · 2026-12-31 · 2.5 s3 lab t1-general, t1-cross, t1-policy · status: fixed (bab5a85)
- Where: lab t1-general, t1-cross, t1-policy
- Suspicion: The brake formula, gap = (6 − v)/1.2 and the gap of −5 came without a reason on the screen. (found by tier 2)
- Tier 2: One line of algebra on each.

### R386 · 2026-12-31 · 2.6 s1 note widget fig-root-curve · status: fixed (bab5a85)
- Where: site/sergio/02-new-keynesian/06-one-or-many.qmd, fig-root-curve (x domain [0, 2.8], y domain [-0.7, 1.2])
- Suspicion: at the slider extremes part of the picture leaves the frame.
- Evidence: recomputed at kappa 0.5, sigma 0.5, beta 0.9: larger root 2.83 (dot right of 2.8); p(1) = -1.11 and the minimum about -1.48, both below -0.7, so the curve is cut.
- Confidence: high (numbers); how much it matters is a judgment.
- Suggested fix: x domain [0, 2.9], line drawn to 2.9, y domain [-1.6, 1.2].
- Tier 2: x to 2.9, y from -1.6 to 1.2, line drawn to 2.9; no dot or curve minimum is cut at any setting.

### R387 · 2026-12-31 · 2.6 s1 note 2.10 and 2.7 · status: fixed (bab5a85)
- Where: note "Any town: Walsh's matrix" (after "Multiply out"), and 2.7 Step 2
- Suspicion: a line of algebra is skipped in 2.10 (the rule is never to skip); 2.7 cancels x times pi without saying both are not zero.
- Evidence: 2.10 goes from the factored form to the quadratic without showing r^2 - (1 + k/(sb) + 1/b) r + (1 + k/(sb))/b - k/(sb^2) = 0, where the last two terms give 1/b.
- Confidence: medium
- Suggested fix: add the middle line; add "(x and pi are not zero)".
- Tier 2: 2.10 shows the set-up lines, the substitution and the multiplied-out line with the two terms that cancel; 2.7 says why neither x nor pi is zero.

### R388 · 2026-12-31 · 2.6 s1 clip t26-rumour steps 8 and 11 · status: fixed (bab5a85)
- Where: manim/t26.py steps 8 and 11
- Suspicion: some numbers appear without their sums.
- Evidence: frames: quarters 2 and 3 (7.64, -1.81, 10.72, -3.08) appear bare; step 11 goes from (r - 7/6)(r - 1) = 1/6 to r^2 - 13/6 r + 1 = 0 without the multiplied-out line, and to r = 2/3, 3/2 without the factorisation that note 2.7 shows.
- Confidence: medium
- Suggested fix: show the sums, as earlier clip reviews did (R307, R318).
- Tier 2: Step 8 shows the sums of quarters 2 and 3; step 11 the multiplied-out line, 1/6 taken over, and the product (r - 2/3)(r - 3/2) = 0. Clip now 5:28.

### R389 · 2026-12-31 · 2.6 s1 lab o1-proof, o1-slip · status: fixed (bab5a85)
- Where: lab screens "Why is one always below 1?" and "Check the proof file"
- Suspicion: the screens do not stand on their own. o1-proof does not say what p(r) is (the left side of the equation for the eigenvalues, here with slide 37's numbers); o1-slip uses p(1) and never shows p(r).
- Evidence: 390 px sheets; the previous screen with an r equation is about another town.
- Confidence: medium
- Suggested fix: one sentence on each screen.
- Tier 2: o1-proof gives the general equation, defines kappa, sigma, beta and p(r), and shows 1 + 0.105 + 1.010 = 2.115; o1-slip says what an eigenvalue is in terms of p(r) and shows p(r).

### R390 · 2026-12-31 · 2.6 s1 note §1 Predict · status: fixed (bab5a85)
- Where: note §1
- Suspicion: the question gives only expected inflation (2%), but the answer "people spend more, and prices rise today" also needs an assumption about the expected gap (with a low enough expected gap it fails).
- Evidence: eq. 1: x = x' + pi'; the question says nothing about x'.
- Confidence: low
- Suggested fix: add "and they expect nothing else to change".
- Tier 2: Question now adds 'and nobody expects a slump'.

### R391 · 2026-12-31 · 2.6 s1 note 2.10 "Slide 37's numbers" · status: fixed (bab5a85)
- Where: note 2.10 and fig-root-curve caption; formulas of the same topic
- Suspicion: kappa = 0.104 is written as one of slide 37's numbers, but the slide lists beta, sigma, eta, delta, omega; kappa follows from them (lab o1-year fixed by tier 1 in bab5a85).
- Evidence: page image of lecture3_nkm_2025.pdf slide 37; (1+1)(0.2)(1 - 0.792)/0.8 = 0.104.
- Confidence: medium
- Suggested fix: "slide 37's beta, sigma, eta and omega, which give kappa = 0.104".
- Tier 2: Note 2.10 lists the slide's beta, sigma, eta, omega, says they give kappa = 0.104 and links to 2.5; caption too. Formula sheet and glossary name no kappa for 2.6: no change there. Tier 1's bab5a85 holds (kept; the screen now also defines the symbols).

### R392 · 2026-12-31 · 2.6 s1 lecture page · status: fixed (bab5a85)
- Where: lecture/06-one-or-many.qmd, "Only in the note and the lab"
- Suspicion: the list leaves out "Wait: in Part 1 large roots were bad" (and the p(0) > 0 > p(1) argument after "any town"), which the clip does not cover either.
- Evidence: t26.py has no step on either.
- Confidence: low
- Suggested fix: add them to the list.
- Tier 2: Both added to the list, with links.

### R393 · 2026-12-31 · 2.6 s1 note intro · status: fixed (bab5a85)
- Where: note intro
- Suspicion: 'how a rumour can make itself true' and 'why there are then endlessly many answers' gave away both Predict questions. (found by tier 2)
- Tier 2: Reworded: 'what a rumour can do', 'how many answers the model then has'.

### R394 · 2026-12-31 · 2.6 s1 note 2.8 · status: fixed (bab5a85)
- Where: note 2.8
- Suspicion: The widget and the check used a = (x + 3 pi)/5 and b = (x - 2 pi)/5 without deriving them. (found by tier 2)
- Tier 2: New unnumbered step 'Find a and b for any start' with the algebra; new check in 2.8.

### R395 · 2026-12-31 · 2.6 s1 note 2.10, 'Always one inside', 2.12 · status: fixed (bab5a85)
- Where: note 2.10, 'Always one inside', 2.12
- Suspicion: Steps too long for one reveal (matrix + equation for r + slide 37; proof + widget + warning + question; table + limits). (found by tier 2)
- Tier 2: Split by unnumbered steps: 'The equation for r, and slide 37'; 'Try other towns'; 'What the result does not say'. Three new checks. 25 steps on the page.

### R396 · 2026-12-31 · 2.6 s1 note 2.5, 2.1 · status: fixed (bab5a85)
- Where: note 2.5, 2.1
- Suspicion: The runaway path (a boom with falling prices) came without a reason, one line of algebra was skipped, and the shocks were missing from the symbol table. (found by tier 2)
- Tier 2: Reason, line and table row added.

### R397 · 2026-12-31 · 2.6 s1 note fig-sunspot · status: fixed (bab5a85)
- Where: note fig-sunspot
- Suspicion: At size 1 about 1 history in 10 (28 of 300) left the frame of +-8, while the text gave the larger number. (found by tier 2)
- Tier 2: Frame +-12 (largest of 300 histories 11.4).

### R398 · 2026-12-31 · 2.6 s1 clip t26-rumour steps 2, 9, 12 · status: fixed (bab5a85)
- Where: clip t26-rumour steps 2, 9, 12
- Suspicion: sigma, kappa, beta and E were not named; the step from (2, 1) to (1.33, 0.67) had no sum; the counting rule was on screen but never spoken, without the reason why an eigenvalue above 1 fixes something. (found by tier 2)
- Tier 2: All added; three transcripts updated, identical.

### R399 · 2026-12-31 · 2.6 s1 lab o1-fwd, o1-run, o1-eigen, o1-year · status: fixed (bab5a85)
- Where: lab o1-fwd, o1-run, o1-eigen, o1-year
- Suspicion: Screens used rules or symbols that stood only on an earlier screen. (found by tier 2)
- Tier 2: Rule or meaning of the symbols added on each.

### R400 · 2026-12-31 · 2.6 s2 strong bank: "the boom grows every quarter" · status: fixed (bab5a85)
- Where: clip t26-principle step 7 (caption "above normal in every quarter: the boom has to grow", spoken "grow, and grow") and step 8; note 3.4, "Why the belief breaks down" (table and "tomorrow the same is true again … larger and larger rumours without end"), section 3 brief and exam full answer; lab o2-strongpath, o2-why ("the next one larger still, without end"), o2-see, lesson 2 recap; the three transcripts; manim/t26.py line 303
- Suspicion: the claim is false for this bank. At δ = 1.5 the roots are waves, so the real rate does not stay above normal and the boom does not grow every quarter. Only the swings grow. Only for 1 < δ < 25/24 is the growth steady.
- Evidence: recomputed. Café town from (2.4, 2.4): real rate 1.6, 1.67, 1.61, 1.41, 1.04, 0.48, −0.25, −1.14; gap peaks at 10.2 in quarter 6, then falls. Village (κ ¼) from (4, 4): real rate −2.10 in quarter 6, gap peaks at 17.9, then −8.5 in quarter 10. Note 3.4 says itself "Later the path turns round, into a slump", and the next step says the boom is larger every quarter without end.
- Confidence: high
- Suggested fix: say "larger and larger swings: a boom, then a deeper slump, without end", and drop "in every quarter" (clip caption: "above normal while the boom lasts"; needs a re-render). The step-by-step argument can stay for the first quarters if it says the path later turns. Not fixed in tier 1: it rewrites the argument and the clip.
- Tier 2: Opus 5.6, 2026-12-31: confirmed and corrected everywhere. Café town from (2.4, 2.4): gap 10.2 in quarter 6, −41.5 in quarter 19, 168 in quarter 31; village: 17.9 in quarter 6, −40.5 in quarter 12. Clip steps 7–8 rewritten (path drawn, 'wider and wider swings', now 5:18), three transcripts, note 3.4 (turning points), 'Why the belief breaks down' (why the real rate is above normal only while there is a boom with inflation), common mistake, exam answer, brief, topic table; lab o2-strongpath, o2-why, o2-see (its hint 'this bank never allows a real rate below normal' was false too), recap.

### R401 · 2026-12-31 · 2.6 s2 note "The guard dog" · status: fixed (bab5a85)
- Where: note, "That has two consequences, both noted by Walsh [ch. 8, p. 335]"
- Suspicion: the second consequence ("The rule must be believed … a bank that nobody expects to act on it is a bank with a small δ") is our inference more than Walsh's statement.
- Evidence: p. 335 says determinacy relies on assumptions about how the bank would respond out of equilibrium (Cochrane) and that estimated rules may not reveal it. It does not discuss a rule that is written down but not believed.
- Confidence: low
- Suggested fix: "Walsh notes the first; the second follows from it."
- Tier 2: Opus 5.6, 2026-12-31: confirmed. Walsh p. 335 says that δ cannot be identified and that determinacy rests on assumptions about the bank's response out of equilibrium (Cochrane); the point about belief is now marked as our own conclusion.

### R402 · 2026-12-31 · 2.6 s2 note 3.11 and lab o2-fed: the Fed's 0.86 and 1.72 · status: fixed (bab5a85)
- Where: note 3.11 ("as reported by Mankiw"); lab o2-fed
- Suspicion: a reader who opens Mankiw p. 459 does not find 0.86 or 1.72.
- Evidence: Mankiw p. 459 (PDF page read) reports θπ = −0.14 (1960–78) and 0.72 (after 1979). The page's numbers are 1 + θπ. Topic 1.8 explains this; 2.6 does not.
- Confidence: low
- Suggested fix: add "(Mankiw reports the reaction minus 1: −0.14 and 0.72)".
- Tier 2: Opus 5.6, 2026-12-31: confirmed (Mankiw p. 459: −0.14 and 0.72). The mapping (add 1) is now under the table in 3.11 and in the source line of lab o2-fed.

### R403 · 2026-12-31 · 2.6 s2 lab o2-turn · status: fixed (bab5a85)
- Where: lab lesson 2, screen "Turn the reaction up"
- Suspicion: the task says "both dots above the line", but in the wave region the blue line and dot lie exactly on the orange ones, so at the answer δ = 1.1 only one dot is seen.
- Evidence: screenshots of the screen; ruleRoots gives two equal sizes (1.129) at δ = 1.1, κ = ¼. The note's figure caption says the lines lie on top of each other; the lab screen does not.
- Confidence: medium
- Suggested fix: add "In waves both have the same size, so the blue dot hides the orange one."
- Tier 2: Opus 5.6, 2026-12-31: confirmed. The screen says that in waves the blue dot covers the orange one, and the task asks for both eigenvalues above the line.

### R404 · 2026-12-31 · 2.7 s1 note: intro and headings give the Predicts away · status: fixed (bab5a85)
- Where: site/sergio/02-new-keynesian/07-rate-rise.qmd, "What you'll learn" (line 17); headings "Why 1 and not 2.5, …" and "2.10 A strict bank with a low rate"
- Suspicion: "why the bank's rate moves much less than the shock" stands above the first Predict (answer: "By less than 2.5 points"). "Why a strict bank can have a low interest rate" and the 2.10 heading (in the table of contents) answer the widget question "What happened to the bank's rate" and the clip's pause.
- Evidence: read on the page; _review-checklist.md A5 ("every predict question sits above the answer it reveals", no hint gives away a later answer). Same kind of issue as R361.
- Confidence: high for the intro line, medium for the headings
- Suggested fix: neutral wording, e.g. "what the bank's rate does when it is stricter than its rule"; heading "2.10 A bank whose shock lasts longer".
- Tier 2: Opus 5.6, 2026-12-31: confirmed. The intro now says 'what the bank's own rule does to its rate' and 'how to tell whether a bank is really strict'; headings 'Two odd numbers in the chain' and '2.10 A bank that stays strict for longer' (anchors unchanged); the lecture page's summary no longer names the low rate.

### R405 · 2026-12-31 · 2.7 s1 lab: screens use symbols they do not define · status: fixed (bab5a85)
- Where: lab r1-solve (x, π), r1-rate (i), r1-sum and r1-lasting (σ; "real rate"), r1-formula (ρ, β, σ), r1-read (ρ, v), r1-calib (κ, D, v: the table lacks them), r1-long (π, x, i only through "rule i = 1.5π + v")
- Suspicion: _lab-rules.md asks that every screen stands on its own, with terms and symbols defined there.
- Evidence: source and screenshots at 390 px dark.
- Confidence: medium
- Suggested fix: add the meaning of each symbol in a few words on these screens.
- Tier 2: Opus 5.6, 2026-12-31: confirmed. Meaning of every symbol added on r1-news, r1-solve, r1-rate, r1-sum, r1-lasting, r1-formula, r1-read, r1-delta, r1-calib, r1-long, r1-border, r1-watch; r1-long now shows the IS line and the sum behind the gap of −4 (it said only 'one finds').

### R406 · 2026-12-31 · 2.7 s1 clip poster points at "less?" · status: fixed (bab5a85)
- Where: site/media/t27-travel-poster.jpg (used on note, lecture page, lab r1-watch)
- Suspicion: the poster is the pause frame with the gold pointer box on "less?", which reads as the marked answer.
- Evidence: the image; the pointer is on "less?" only because that word was just spoken.
- Confidence: medium
- Suggested fix: take the poster during the countdown (about 250 s), where nothing is boxed.
- Tier 2: Opus 5.6, 2026-12-31: confirmed. New poster, taken during the countdown: nothing is boxed.

### R407 · 2026-12-31 · 2.7 s1 clip steps 10 and 13: rule and symbol not on screen · status: fixed (bab5a85)
- Where: clip t27-travel step 10 ("Where do the 3% come from?") and step 13
- Suspicion: step 10 adds up the real rates and gets 3 but never shows the rule that the gap is minus that sum (with σ = 1); the narrator only says people "look at all the real rates to come". Step 13 lists ω 0.8 without saying what ω is, and no step names it.
- Evidence: frames every 5 s; manim/Travel.txt.
- Confidence: low to medium
- Suggested fix: a line "x = −(r today + all expected r)" in step 10; "ω: firms that keep their price" in step 13. Needs a re-render.
- Tier 2: Opus 5.6, 2026-12-31: confirmed. Step 10 shows and says the rule x = −(r₀ + r₁ + r₂ + …) with σ = 1 and that each rate is half of the one before; step 13 says what ω, η and ρ are. Three transcripts updated, identical.

### R408 · 2026-12-31 · 2.7 s1 clip step 4: one late pointer · status: fixed (bab5a85)
- Where: manim/t27.py step 4, cue("today")
- Suspicion: the pointer on "today" comes 0.33 s after its trigger time (the two animations before it take 0.9 s).
- Evidence: checks/lib/cueaudit.py dry run: 113 cues, 1 LATE (step 4, 0.33 s).
- Confidence: high (measured), very small effect
- Suggested fix: shorten the clear/transform at the start of step 4, together with any other re-render.
- Tier 2: Opus 5.6, 2026-12-31: confirmed. The first two animations of step 4 are shorter; the cue audit finds no late cue.

### R409 · 2026-12-31 · 2.7 s1 note 2.8 and "Read the formula" · status: fixed (bab5a85)
- Where: note 2.8 step 2; "Read the formula"
- Suspicion: collecting x and multiplying by σ was one jump; the bank's rate in letters came without saying what is put in; the step was too long for one reveal (table, two questions, two derivations). (found by tier 2)
- Tier 2: middle line added; the two rates are their own unnumbered step 'The two rates, in letters' with a new check (café town: 0.4 per point, so 1 for the shock of 2.5). 24 steps on the page.

### R410 · 2026-12-31 · 2.7 s2 clip and transcripts write the cost shock as e, the page writes ε · status: fixed (bab5a85)
- Where: manim/t27.py class Shocks (on-screen "e", "cost shock e, %"); manim/Shocks.txt line 2; transcript in the note (#clip-shocks), lab r2-watch and lecture page
- Suspicion: notation differs from the same pages. Note 3.1–3.11, lab r2-which/r2-who/r2-formula, glossary, formulas and slide 36 use $\varepsilon_t$; the clip and its transcript say "e" and no page gives the mapping (Walsh eq. 8.43 uses e).
- Evidence: frames every 5 s; grep of the transcript.
- Confidence: high (that they differ)
- Suggested fix: ε on screen and "epsilon" in the narration (re-render), or at least one sentence by the clip: "the clip writes e, as Walsh does, for ε". Not fixed in tier 1: needs a re-render or new wording.
- Tier 2: Opus 5.6, 2026-12-31: confirmed. The clip now shows and says epsilon in steps 2, 3, 4 and 7; the three transcripts and `manim/Shocks.txt` agree. Clip 5:35.

### R411 · 2026-12-31 · 2.7 s2 note 3.11 "adds up to 10% on prices" · status: fixed (bab5a85)
- Where: site/sergio/02-new-keynesian/07-rate-rise.qmd, "Why is the slump after the cost shock so huge?", first bullet
- Suspicion: a learner will read it as "prices end up 10% higher", but by 3.6's own rule (π₀/(1 − ρ)) prices end up 1.364/0.1 = 13.6% higher. 10 is only the sum of the cost shocks.
- Evidence: recomputed with D = 0.0733.
- Confidence: medium
- Suggested fix: "the pushes themselves add up to 10 points of inflation; with firms' expectations and the slump, prices end up about 13.6% higher".
- Tier 2: Opus 5.6, 2026-12-31: confirmed. The passage is now its own step 'Why is the slump so huge?': without a slump inflation today would be 1/(1 − βρ) = 9.2%; prices end up 13.6% higher; new check (shock of 0.2 → −1.64).

### R412 · 2026-12-31 · 2.7 s2 lab r2-slide40: symbols and "a real economy" · status: fixed (bab5a85)
- Where: lab lesson 2, screen r2-slide40
- Suspicion: "the numbers of a real economy" overstates a calibration (slide 37 says some values come from microeconomic evidence, others are choices). The small line lists β, η, ω, δ without saying on the screen what they are (lab screens should stand alone).
- Evidence: screenshot at 390 px; slide 37.
- Confidence: low to medium
- Suggested fix: "realistic numbers, as on slide 37", and a few words per symbol in the small line.
- Tier 2: Opus 5.6, 2026-12-31: confirmed. The screen says 'realistic numbers, chosen as on slide 37' and the small line names β, σ, η, ω and δ.

### R413 · 2026-12-31 · 2.7 s2 note: the intro gives the section 3 Predict away · status: fixed (bab5a85)
- Suspicion: 'What you'll learn' said that the same rise of the rate can go with a boom or a slump, which is the answer to the Predict of section 3, and that somebody 'makes' the slump (Predict of 3.4). (found by tier 2)
- Tier 2: Reworded without the answers.

### R414 · 2026-12-31 · 2.7 s2 note 3.1, 3.8, 3.9, 3.10: small gaps · status: fixed (bab5a85)
- Suspicion: 3.1 did not say that taste shocks also move free-price output in the full model (Walsh p. 340, n. 34). 3.8 was too long for one step. 3.9 stated the limit of −7.5% without a reason. 3.10 spoke of a 'first' and a 'second' town that do not match the two towns of the Predict, and gave the three sign pairs without naming the shocks. (found by tier 2)
- Tier 2: Remark and cite added; 'The real rate after both shocks' split off with a check; the limit follows from the Phillips curve with zero inflation; 3.10 names the shocks. 45 steps on the page.

### R415 · 2026-12-31 · 2.7 s2 clip steps 6, 9, 12, 13, 14 · status: fixed (bab5a85)
- Suspicion: Steps 6 and 9 used the summing rules without showing them. Step 12 called a halved boom 'solved' and did not show where −7π comes from. Step 13 did not name ω and η or say that the shock is very large. Step 14 left out that the rate is up. (found by tier 2)
- Tier 2: Rules, algebra and names on screen; 'a stronger answer helps with everything'; one new sentence in step 13.

### R416 · 2026-12-31 · 2.7 s3 lecture page: section intro gives the Predicts away · status: fixed (tier 2, bab5a85)
- Where: site/sergio/02-new-keynesian/lecture/07-rate-rise.qmd, "## 3. What if the bank sets the money?" (also the clip's step 1, which states the answer)
- Suspicion: the intro says "three strict banks, one with a rate that goes up, one with a rate that stays, and one with a rate that goes down". The note's Predict (section 4) and lab lesson 3 "Predict first" ask what the rate does, and study order is lecture first. R404 and R413 removed this kind of giveaway.
- Evidence: page text; the clip's puzzle also says "it does not move at all" (its design).
- Confidence: medium
- Suggested fix: "three strict banks, and what each one does to the interest rate"; decide whether clip step 1 should keep the answer open.
- Tier 2: The lecture intro says "what each of them does to the interest rate". The clip's step 1 leaves the rate open ("most people: it goes up. Is that right?"), answered in step 5; the poster is now the puzzle itself.

### R417 · 2026-12-31 · 2.7 s3 clip steps 9 and 11 · status: fixed (tier 2, bab5a85)
- Where: manim/t27.py scene Money; t27-money at about 3:14 and 3:45–4:03
- Suspicion: step 11 shows "cafés: −0.08 − 0.42 = −0.5", but −0.08 (next quarter's inflation) is never on screen or explained; "spending −3 = gap −2.5 and prices −0.5" appears without showing how it is found (clip rule "recall before reuse"). Step 9's voice says "the real rate is zero, plus one", which is hard to follow for 0 − (−1) = 1.
- Evidence: frames at 3:21 and 4:03; note 4.7 computes −0.08 = −0.58 − (−0.50); the clip does not.
- Confidence: medium
- Suggested fix: show "π′ = −0.08 (from next quarter's prices −0.58)" or drop the check line; say "zero minus minus one, that is one".
- Tier 2: Step 9 recalls the prices (−1.5, −2.5, −3.17, −3.61), shows 0 − (−1) = 1 and says it. Step 11 shows π′ = −0.58 − (−0.5) = −0.08 and the whole café line. The split was not derived anywhere, so note 4.7 has a new unnumbered step, "How do the 3% divide?" (see R420).

### R418 · 2026-12-31 · 2.7 s3 lab lesson 3: prime not defined on some screens · status: fixed (tier 2, bab5a85)
- Where: screens r3-cut, r3-back, r3-slow, r3-rumour
- Suspicion: n′ is used without saying on the screen that a prime means "expected for the next quarter" (defined on r3-two only). Lab rule: every screen stands on its own.
- Evidence: screen text; screenshots at 390 px.
- Confidence: medium
- Suggested fix: add "(n′: expected for the next quarter)" on the four screens.
- Tier 2: n′ defined on the four screens; also m, n, i on r3-wish and "last x = x/s" on r3-share.

### R419 · 2026-12-31 · 2.7 s3 note "Does money have a role?": "several studies found" · status: fixed (tier 2, bab5a85)
- Where: site/sergio/02-new-keynesian/07-rate-rise.qmd, step {#money-role-now}
- Suspicion: "Walsh reports that several studies found these effects to be 'quite small'". Walsh p. 338 says McCallum and Nelson (1999) and Woodford (2003a) *argued* that the effects are quite small; Ireland (2004) found little evidence of non-separable preferences.
- Evidence: rendered page of walsh.pdf (PDF p. 364, printed p. 338).
- Confidence: low to medium
- Suggested fix: "Walsh reports that these effects have been argued to be 'quite small', and that one estimate on US data found little sign of them".
- Tier 2: Confirmed on p. 338 (McCallum and Nelson, Woodford argued; Ireland estimated). Now: "several economists argued that these effects are 'quite small', and one study with US data found little evidence for them".

### R420 · 2026-12-31 · 2.7 s3 note 4.7: the split −2.5 / −0.5 without a derivation · status: fixed (tier 2, bab5a85)
- Suspicion: The table gave gap and prices, and only a check that uses the next row of the same table. (found by tier 2)
- Tier 2: New step "How do the 3% divide?" (a mix of ½ and ⅔: a = 1.5, b = −2) with one new check (18% → −5); the note now has 64 steps.

### R421 · 2026-12-31 · 2.7 s3 lab r3-tool: what scarce cash does · status: fixed (tier 2, bab5a85)
- Suspicion: "Scarce cash moves the rate, and that moves spending" is wrong for the example of the screen before it: a wish for cash that stays leaves the rate where it is. (found by tier 2)
- Tier 2: "A new wish for cash works like a cut of the money: people spend less to get the cash."

### R422 · 2026-12-31 · 2.7 s3 note 4.8 and 4.9 wording; clip steps 7 and 12 · status: fixed (tier 2, bab5a85)
- Suspicion: "If the money comes back soon, the rate rises": it rises whenever the money comes back. "Grow by a quarter each quarter" is ambiguous. The clip skipped the step to 6(1 − s)² = s, (1/3)² = 1/9 and 4 × 1.5 = 6. (found by tier 2)
- Tier 2: Reworded; the clip shows and says these steps (now 5:35).

### R423 · 2026-12-31 · 2.7 s4 lab lesson 4: four screens do not stand on their own · status: fixed (tier 2, 9a80387)
- Where: site/sergio/02-new-keynesian/lab/07-rate-rise.qmd, gates r4-proof, r4-asked, r4-constants, r4-sigma
- Suspicion: symbols are used without being said on the screen. r4-proof: C, N, χ, W/P, σ, η (only two conditions shown). r4-asked: χ, η, σ (values only). r4-constants: Z, N, C, η, σ, the hats. r4-sigma: ẑ and η are not defined, and the formula behind the two curves (ŷ = (1 + η)/(σ + η) × ẑ, n-hat = ŷ − ẑ) is not on the screen.
- Evidence: screen text and 390 px dark sheet of lesson 4; `_lab-rules.md` "Every lab screen stands on its own".
- Confidence: medium
- Suggested fix: one short line of meanings on each screen; put the two formulas on r4-sigma.
- Tier 2: All four screens (and r4-slopes, r4-order, r4-solve, r4-yf, r4-check, r4-errors, r4-map, r4-slide41) now say what their symbols mean; r4-sigma shows both formulas; r4-watch shows the two rules its task needs.

### R424 · 2026-12-31 · 2.7 s4 clip step 13: symbols of the Phillips curve not named · status: fixed (tier 2, 9a80387)
- Where: manim/t27.py scene Exam, step 13 (t27-exam, about 5:00); step 3 for U_t
- Suspicion: π_t = β E_t π_(t+1) + κ x_t appears with only the label "the Phillips curve"; π, β, E and κ are never named, on screen or by the voice, and φ-hat only as "marginal cost follows the gap". U_t in step 3 is called "utility" by the voice only.
- Evidence: frames of steps 3 and 13; SAY lines 3 and 13. The transcript says "expected π" but not that π is inflation.
- Confidence: low to medium
- Suggested fix: one small line under the curve: "π: inflation, β: weight of the next quarter, κ: how strongly inflation answers the gap" (needs a re-render).
- Tier 2: Step 13 names π, E, β and κ on screen, and the voice reads the curve; step 3 names U and W/P. Clip rendered again (5:46).

### R425 · 2026-12-31 · 2.7 s4 note "Part 2 in one view": "who stands behind each" is not shown · status: fixed (tier 2, 9a80387)
- Where: site/sergio/02-new-keynesian/07-rate-rise.qmd, step {#part-two-view}
- Suspicion: the lead-in says "The three equations (slide 36), and who stands behind each", but the display has no names; the table below is by topic, and the takeaway only says that two come from choices. (The lab screen r4-map and fig-part2-map do show it.)
- Evidence: page text.
- Confidence: medium
- Suggested fix: add "IS curve: households; Phillips curve: firms (and the wage households ask for); rule: the central bank", or drop the half sentence.
- Tier 2: The step now has a list, one line each: IS curve (households), Phillips curve (firms, and the wage households ask for), rule (central bank), with the letters and the three shocks.

### R426 · 2026-12-31 · 2.7 s4 note 5.8: the model answer does not explain every symbol it asks the reader to explain · status: fixed (tier 2, 9a80387)
- Where: step {#exam-sheet}, callout "Exam 2018, question 2: a full answer"
- Suspicion: right after it the note asks "Is every symbol explained that is not on the sheet, such as λ_t, μ and φ_t?". The callout never says what λ_t is (multiplier of the budget) and never calls μ the markup; only φ_t is explained.
- Evidence: callout text in the source.
- Confidence: medium
- Suggested fix: "with a multiplier λ_t (what one basket in the budget is worth)" in (a), "the markup μ" in (c).
- Tier 2: (a) says what λ is, (c) calls μ the markup, defines θ, the hat and f.

### R427 · 2026-12-31 · 2.7 s4 clip steps 5, 7 and 10: algebra only spoken, or skipped · status: fixed (tier 2, 9a80387)
- Suspicion: step 5 went from 0.5^(−2) to 4 without the way; step 7 used the 2/4 of step 5 without recalling it; step 10 jumped from η(ŷ − ẑ) + σŷ to (1 + η)ẑ = (σ + η)ŷ. (found by tier 2)
- Tier 2: 0.5^(−2) = 1/0.5² = 1/0.25 = 4 on screen; ½ = 2/4 = ½ in step 7, also spoken; the line ẑ + ηẑ = ηŷ + σŷ in step 10. manim/Exam.txt (the script) was missing: added.

### R428 · 2026-12-31 · 2.7 s4 note 5.3, 5.5, 5.10 and lab r4-pay, r4-phi: steps without a reason · status: fixed (tier 2, 9a80387)
- Suspicion: the two slopes in 5.3 appear without the rule; φ = 1/μ follows from "all prices are equal" only if one writes P = μPφ; in 5.10 the step to (σ + η)x skips the collecting, and the lab says "this gives". (found by tier 2)
- Tier 2: One sentence or line of algebra added at each place.

### R429 · 2026-12-31 · 3.1 §2.9 two roads: the model cannot produce the "wages react weakly" case · status: fixed (tier 2, 7e88df6)
- Where: site/sergio/03-cost-channel/01-borrowed-wages.qmd 2.9 (table row "wages react weakly", and "So could a rate rise make inflation go up? That depends on how strongly the real wage reacts ... η and σ decide it"); clip t31-loan step 12 ("Which one wins? That depends on how much the wage reacts"); lab gate w1-roads ("If it falls by less, the bank's rate rise makes production dearer")
- Suspicion: in the slides' own model the cost road never wins after a rate rise, so η and σ decide only by how much costs fall, not which road wins. The learner is led to expect both outcomes.
- Evidence: one-quarter rate shock with expectations fixed: x = −R/σ, φ-hat = R + (σ + η)x = −(η/σ)R < 0 for any η > 0 (Python: w-hat = −(σ + η)/σ per point, never above −1). BUILD.md's Part 3 plan, "Price puzzle" trap, says the same and needs a pass-through α > 1 + η/σ for a rise. Persistent shocks not re-derived here.
- Confidence: medium
- Suggested fix: say that the two examples are free assumptions, that in the plain model the demand road turns out the stronger one (topic 3.2 shows why and when that can change), or leave the teaser but drop "η and σ decide it"; the clip line would need a re-render.
- Tier 2: Confirmed, and for lasting shocks too. With v = ρv₋₁ + e the IS curve gives i = ρπ − σ(1 − ρ)x, so φ-hat = i + (σ + η)x = ρπ + (σρ + η)x and π(1 − βρ − kρ) = k(σρ + η)x. Checked in Python: φ-hat < 0 in all 12,000 parameter sets (σ 0.2–5, η 0.05–5, k 0.01–0.5, δ 1.01–3, ρ 0–0.99) and in all 89,943 quarters of 20,000 announced rate rises that fade. So η and σ decide how far costs fall, not which road wins. Note 2.9 now says that we chose the wage in the table, that the model picks the row and perhaps never picks one of them, and leaves the answer to 3.2; same in the lab (w1-roads), clip step 12 and the brief. The result is in BUILD.md for 3.2.

### R430 · 2026-12-31 · 3.1 lab w1-share: a one-day loan at the quarterly rate · status: fixed (tier 2, 7e88df6)
- Where: site/sergio/03-cost-channel/lab/01-borrowed-wages.qmd, gate w1-share
- Suspicion: "A restaurant pays €600 a day in wages and sells for €800 ... at R = 1.04". R is a gross rate for a quarter everywhere else, and w1-quarter (two screens earlier) teaches "one point per what?". The same question in note 2.8 says "€60,000 a quarter".
- Evidence: screen text against note 2.8 numq.
- Confidence: medium
- Suggested fix: say "a quarter" with larger amounts, for example €6,000 in wages and €8,000 in sales (same S = 0.75).
- Tier 2: Now a small restaurant with €15,000 in wages a quarter and €20,000 in sales, loan for the quarter; S and R named on the screen; hints with the new numbers.

### R431 · 2026-12-31 · 3.1 clip t31-loan steps 5 and 11: computed numbers without their sums · status: fixed (tier 2, 7e88df6)
- Where: manim/t31.py scene Loan, step 5 ("€1" for the bank), step 11 ("bank 0.025", "café 0.475")
- Suspicion: €1 = 21 − 20, 0.025 = 0.10/4 and 0.475 = 1 − 0.5 − 0.025 are boxed or spoken with no sum on screen and no box on the inputs ("highlight the inputs with the result", "never show a bare result").
- Evidence: frames of steps 5 and 11; note 2.8 has the table with these shares, the clip does not.
- Confidence: low to medium
- Suggested fix: "21 − 20 = 1" under the bank card; "0.10 / 4 = 0.025" and "1 − 0.5 − 0.025 = 0.475" under the bar (needs a re-render).
- Tier 2: Step 5 shows 21 − 20 = 1 with both inputs boxed and says it; step 11 shows 2/4 = 0.5, 0.10/4 = 0.025, 1 − 0.5 − 0.025 = 0.475 and says the numbers on screen; step 9 shows 5 − 5.25 = −0.25; step 8 names N (hours) and the bracket (ordered − made).

### R432 · 2026-12-31 · 3.1 §2.4 widget: a cost above the price breaks "the bar is the price of one cup" · status: fixed (tier 2, 7e88df6)
- Where: site/sergio/03-cost-channel/01-borrowed-wages.qmd, fig-loan-cup
- Suspicion: with slider values such as W = 30, A = 8, i = 20 a cup costs €4.50 (wage 3.75 + interest 0.75). The bar then runs past €4, the café's part disappears, and nothing says it loses 50 cents a cup.
- Evidence: 1.2 × 30/8 = 4.50; code draws blue from min(mc, 4) to 4.
- Confidence: low
- Suggested fix: add "if the cost is above €4, the café loses money on each cup" to the readout, or mark the price line at 4.
- Tier 2: The readout now says how much the café loses on each cup when the cost is above €4, and the text above says what the bar does then.

### R433 · 2026-12-31 · 3.1 §2.10: Mankiw's opportunity cost is measured by the real rate · status: fixed (tier 2, 7e88df6)
- Where: site/sergio/03-cost-channel/01-borrowed-wages.qmd 2.10, "What about a firm with its own savings?"
- Suspicion: the quoted passage (Mankiw ch. 17, p. 515) goes on to say that the real interest rate measures this cost (goods held in storage, sold later at later prices). Section 2.7 has just argued that the cost channel uses the nominal rate. A learner who looks it up may be confused.
- Evidence: PDF 555 (printed 515): "the real interest rate measures the opportunity cost of holding inventories". The quoted words themselves match.
- Confidence: low
- Suggested fix: one bracket: "(Mankiw's goods are sold later at later prices, so he uses the real rate; wages and sales of one quarter have the same prices, see 2.7.)"
- Tier 2: Checked on p. 515: Mankiw does use the real rate, for goods sold at later prices. One bracket added, with a link to 2.7.

### R434 · 2026-12-31 · 3.1 "What if the café forgets the loan?": "would hire nobody" · status: fixed (tier 2, 7e88df6)
- Where: note step {#too-low}; lab gate w1-forget; clip step 9
- Suspicion: the café has cups on order (y is given in the cost problem), so a beginner may ask why a café with an outdated number stops hiring. The statement is about φ as the price tag on a missing cup in the Lagrangian; the note says so briefly, the lab only calls φ "the worth of one more bouquet" and the screen on the Lagrangian comes just before it.
- Evidence: screen and step text.
- Confidence: low
- Suggested fix: one sentence: "This is a test of the multiplier: at a price of 0.5 per missing cup it would be cheaper to leave the cup missing than to make it."
- Tier 2: Note, lab and clip step 9 now recall that φ is the price of a missing cup: at 0.5 it is cheaper to leave the cup missing than to make it, but the cups are ordered, so 0.5 is the wrong price.

### R435 · 2026-12-31 · 3.1 clip step 13 and note 2.4: "the central bank can make a cup dearer" without "same wage" · status: fixed (tier 2, 7e88df6)
- Suspicion: the payoff answers yes without saying that the wage is held fixed, although step 12 has just shown that a rate rise also lowers the wage (and in the plain model by more, R429). (found by tier 2)
- Tier 2: Step 13 and the answer in note 2.4 now say that the wage stays the same. Glossary "Cost channel": a higher rate "by itself" pushes costs up.

### R436 · 2026-12-31 · 3.1 note 2.6 and 2.9: two ideas in one reveal step; lab w1-foc, w1-forget, w1-percent: symbols or inputs not on the screen · status: fixed (tier 2, 7e88df6)
- Suspicion: 2.6 goes from a two-row table to hats and R-hat in one step; 2.9 has the roads, two examples and a widget with a question. On the lab screens R, W/P, N, φ or the €6 wage are used without their meaning. (found by tier 2)
- Tier 2: New unnumbered steps "The same with hats" and "Try it: where do the two roads cancel?" (20 steps in all); the lab screens name their symbols and inputs.

### R437 · 2027-01-01 · 3.1 s2 headings give the Predicts away · status: fixed (tier 2, 1270afa)
- Where: note `## 3. Free prices again: now the rate moves output` (above the section's Predict, key "It falls"); lab lesson 2 title "Free prices, and a rate that matters" (above w2-predict); note step heading "Why does the town work more?" (answer to the 3.4 Predict, visible in the table of contents or with ?all)
- Suspicion: the reader learns the answer from the heading before guessing.
- Evidence: read against the Predict keys. Earlier tier 2 reviews changed headings of this kind (R136, R361, R404).
- Confidence: medium
- Suggested fix: neutral headings, e.g. "3. Free prices again: can the rate move output?", "Free prices, and borrowed wages", "After the Predict: the new balance".
- Tier 2: Confirmed. Note: "3. Free prices again: is the central bank still powerless?" and "The new balance, with a state"; lab lesson 2: "Free prices, and borrowed wages" (title and recap).

### R438 · 2027-01-01 · 3.1 s2 clip steps 8 and 9: N appears without its sum · status: fixed (tier 2, 1270afa)
- Where: site/media/t31-free.mp4 (manim/t31.py, class Free), steps 8 (state) and 9 (tastes)
- Suspicion: N = 0.625 and N = 0.55 appear with no sum on screen or in the voice; only the asking curve ("40N^2 x 0.64", "40N^2 / 1.21") and the pay line 10 are shown. Step 6 does show its check for 0.488.
- Evidence: frame sheet of all 13 steps; the transcript has the same gap. Numbers are right: 25.6 x 0.625^2 = 10, 40 x 0.55^2 / 1.21 = 10.
- Confidence: medium
- Suggested fix: add the check line, "25.6 x 0.625^2 = 10" and "40 x 0.3025 / 1.21 = 10" (and in the transcripts).
- Tier 2: Steps 8 and 9 show and say the check: 40 × 0.625² × 0.64 = 10 and 40 × 0.55²/1.21 = 10. Step 6 shows 0.488 × 0.488 = 0.238, step 11 shows ½ × (−1) = −0.5.

### R439 · 2027-01-01 · 3.1 s2 clip step 10: sigma and eta used before they are named · status: fixed (tier 2, 1270afa)
- Where: clip t31-free, step 10 (formula with chi N^eta / (xi C^-sigma)); sigma and eta are first named in step 11 ("how fast a basket loses its worth", "how fast work gets harder"), N, C and xi in earlier steps, chi only as "the weight of work" with no symbol
- Suspicion: a beginner watching sees two unexplained letters through the whole derivation.
- Evidence: frame sheet and SAY text.
- Confidence: low
- Suggested fix: move the line naming sigma and eta from step 11 to step 10.
- Tier 2: Step 10 now names η, σ and χ before the algebra, and shows the line that was skipped (the powers of output add up).

### R440 · 2027-01-01 · 3.1 s2 note 3.10 and lab: "output too small" holds only without the state · status: fixed (tier 2, 1270afa)
- Where: note 3.10 ("hours are left out that would be worth it for the town"; brief "Two wedges"); lab w2-wedge ("both make output too small") and the lesson 2 recap ("Markup and interest are two wedges, and both make output too small")
- Suspicion: the same section has just put the state into the model. The paper says that with the state, output without markup and interest (R = Phi = 1) is too HIGH, because households ignore that part of each extra basket goes to the government; the efficient level is gamma^(1/(sigma+eta)) times that output. So "too small" is true in the no-state table, but not in general.
- Evidence: Ravenna and Walsh, working paper pp. 8-9, eq. (12) and the sentence after it. With sigma = eta = 1, output is too small only if Phi x R > 1/gamma (2.1 > 1.56 at gamma = 0.64, so still true in the note's own numbers).
- Confidence: medium
- Suggested fix: add "without a state" (the lab recap and w2-wedge), or one sentence in 3.10 about the state pushing the other way.
- Tier 2: Checked in the paper, pp. 8–9, eq. (12): with a state, output without the two wedges is too high. Note 3.10 and the lab (w2-wedge, recap) now say "without a state". New unnumbered step "With a state, one force pushes the other way": γ 0.64 gives 17.68 without wedges, 14.14 best, 12.20 with both; too small as long as ΦR > 1/γ. The brief was right (it speaks about the real wage) and stays.

### R441 · 2027-01-01 · 3.1 s2 note 3.7 opening points at a hidden sentence · status: fixed (tier 2, 1270afa)
- Where: note 3.7, "The last remark is a hint: in percent, everything becomes simpler."
- Suspicion: the "last remark" (the rate takes the same percentage from a rich and a poor town) is inside the explanation of the number box in the previous step. A reader who has not answered it does not see any remark.
- Evidence: source and rendered page.
- Confidence: medium
- Suggested fix: "The rate took 2.4% from both towns. That is a hint: ..." or move the sentence into the running text.
- Tier 2: Confirmed. 3.7 now opens with the numbers themselves: 10 → 9.76 and 12.5 → 12.2, both 2.4% less.

### R442 · 2027-01-01 · 3.1 s2 lab w2-taste: the old N is not on the screen · status: fixed (tier 2, 1270afa)
- Where: lab lesson 2, screen w2-taste
- Suspicion: the feedback says "At the old N they ask for 15 / 1.21 = 12.40 ... N goes to 0.55, and output to 16.5", but the screen never says that the old N is 0.5, that it gave output 15 in this village, or where 0.55 comes from.
- Evidence: screen source and screenshot at 390 px (lab rule: every screen stands on its own).
- Confidence: low
- Suggested fix: add "Before, they worked N = 0.5 of their time" to the screen.
- Tier 2: The screen gives the old balance (N = 0.5, C = 15, they ask for 15), the feedback checks 0.55: 2 × 0.55 × 16.5/1.21 = 15. Same kind of check added for 0.625 in w2-poorer.

### R443 · 2027-01-01 · 3.1 s2 note 3.9 and clip step 12: a real wage of 5 cups next to a rate of 5% · status: fixed (tier 2, 1270afa)
- Suspicion: the table of 3.9 had W/P = 5 (a cup at €4) in a town with R = 1.05. With free prices the cup costs €4.20 there and the real wage is 4.76, as 3.2 shows. The clip had the same 5 cups, without saying which rate. (found by tier 2)
- Tier 2: Both now double €20 and €4.20 to €40 and €8.40: 4.76 cups before and after, rate 5%, output 9.76.

### R444 · 2027-01-01 · 3.1 s2 note 3.9: two ideas in one reveal step; formula sheet: equation (4) under a star · status: fixed (tier 2, 1270afa)
- Suspicion: 3.9 had the doubling of money and the lasting higher rate (Euler, Fisher, a second table) in one step. Formulas_2021 §2.1 has equation (4), but our sheet marked it as an extra. (found by tier 2)
- Tier 2: New unnumbered step "And another interest rate?" (40 steps in all). Equation (4) has its own line without a star. Tier 1's stars (4615385) are right: equation (1) is on the sheet, the level formula is not.

### R445 · 2027-01-01 · 3.1 s3 lab lesson 3: symbols not defined on the screen that uses them · status: fixed (tier 2, bcbd751)
- Where: lab screens w3-ann and w3-ben (σ, η given only as numbers, never said what they are), w3-clean (σ, η, R-hat), w3-twice (R-hat), w3-pc (π, k), w3-check (π, R-hat)
- Suspicion: `_lab-rules.md` / checklist: every screen stands on its own, terms and symbols defined there. Screens w3-terms and w3-proof do define their letters.
- Evidence: screen source and 390 px screenshots.
- Confidence: medium
- Suggested fix: one short line of names on each screen, as on w3-terms.
- Tier 2: Confirmed in the source. w3-ann, w3-ben, w3-twice, w3-clean, w3-pc and w3-check now name every letter; so do w3-proof, w3-shift, w3-shock, w3-joy, w3-gap and w3-count, which had the same gap. In w3-twice the sentence under the task gave the answer away; it now appears after the answer.

### R446 · 2027-01-01 · 3.1 s3 clip t31-curves: σ and η never named; natural rate +1 without its line · status: fixed (tier 2, bcbd751)
- Where: clip steps 4, 7, 8, 10 (σ, η on screen; narration says only "sigma plus eta"; the key of step 7 lists s, w, N, ξ, γ but not σ, η, A, C); step 11 ("r-hat-f = +1 point" follows the gap bar with no line saying that one point closes a gap of 1/σ = 1%)
- Suspicion: the same defect as R439 (clip t31-free); a beginner cannot tell why the rate is 1 and not something else.
- Evidence: frame sheets of the HD clip and the SAY text in manim/t31.py.
- Confidence: medium
- Suggested fix: name σ and η in step 4 or 7; in step 11 show "gap = rate above natural / σ" or say it.
- Tier 2: Confirmed. Step 4 names σ and η (2 = σ + η = 1 + 1), step 7 points at each when the voice says it and its key lists all letters, step 10 says "divided by sigma" and shows the name. Step 11 has the missing line: σ = 1, so one point on the real rate takes 1% off what people buy, 1 − 1 = 0. Clip now 6:37.

### R447 · 2027-01-01 · 3.1 s3 clip step 4: the pause asks "why one percent too much" with the numbers off screen · status: fixed (tier 2, bcbd751)
- Where: clip step 4 (pause): Y-hat = 3, A-hat = 2, R-hat = 1 are cleared; the only number is "Ben: yardstick at today's rate, +1", where "+1" means the rate and can be read as Ben's surplus
- Suspicion: a viewer who pauses has nothing to calculate with.
- Evidence: frames of step 4 (and the poster, which is this screen).
- Confidence: low
- Suggested fix: keep the three inputs on the pause screen; write "today's rate (R-hat = +1)".
- Tier 2: Confirmed. The pause keeps output 3, machines 2, gross rate 1 on screen; the labels say "the normal rate (rate 0)" and "today's rate (rate 1)". New poster.

### R448 · 2027-01-01 · 3.1 s3 lecture page: "Not in the clip ... the Euler equation with tastes" · status: fixed (tier 2, bcbd751)
- Where: lecture/01-borrowed-wages.qmd section 3
- Suspicion: clip step 10 says "Slide thirteen takes the Euler equation, and adds tastes and the state" and shows the result; only the derivation (4.7) is not in the clip.
- Evidence: transcript on the same page.
- Confidence: low
- Suggested fix: "the derivation from the Euler equation (4.7)".
- Tier 2: Confirmed: step 10 shows the equation, only the way to it is missing. The page now says "how the IS curve follows from the Euler equation".

### R449 · 2027-01-01 · 3.1 s3 note exam link: the second half of the exam question is about the divine coincidence · status: fixed (tier 2, bcbd751)
- Where: note, "Exam link and practice" of section 4: "(The second half asks what this means for policy. That is topic 3.3.)"
- Suspicion: the exercise says "and its implication for the divine coincidence"; the learner is not told this name, which the exam may use. Whether topic 3.3 should be the only place for it is a judgment call.
- Evidence: Exercises_2018, section 3, pdftotext.
- Confidence: low
- Suggested fix: quote the second half too.
- Tier 2: Quoted in full (Exercises 2018, section 3). The name was explained in topic 2.5, so the note recalls it in one sentence with a link and leaves the consequence to 3.3.

### R450 · 2027-01-01 · 3.1 s3 note "Which rate does each quarter need?": the result column of the table has no header · status: fixed (tier 2, bcbd751)
- Where: table "news today | Y-hat^f | r-hat^f | (empty)"; caption: "Third column: the sum of the brackets"
- Suspicion: the third column shows the unadded sum and the natural rate itself stands in an unnamed fourth column.
- Evidence: rendered page at 390 and 1280 px.
- Confidence: low
- Suggested fix: head the columns "brackets" and "r-hat^f".
- Tier 2: Confirmed. Columns are now "brackets" (three terms in the order of the equation, 2 − 1 + 0) and the natural rate.

### R451 · 2027-01-01 · 3.1 s3 note: steps that are too heavy, and a formula that is not on the page · status: fixed (tier 2, bcbd751)
- Suspicion: 4.3 uses equation (1) for Ann's and Ben's yardstick without showing it; 4.4, 4.5, 4.7 and 4.10 each have two ideas in one reveal step. (found by tier 2)
- Tier 2: 4.3 shows equation (1) with a link to 3.7. Four new unnumbered steps: Look at the bracket (4.4, after a check with the town: 2 × 3 − 4 = 2); Four quarters in our town (4.5); In percent from normal (4.7); Check an answer: a festival for one quarter (4.10). 63 steps in all.

### R452 · 2027-01-01 · 3.1 s3 note: three sentences that Part 2 contradicts · status: fixed (tier 2, bcbd751)
- Suspicion: 4.5 said that town B (gap 0, prices rise) "could not happen in Part 2", but a cost shock does it there. 4.9 said that only machines could move the natural rate in Part 2, but the festivals of 2.5 and 2.7 did. 4.9 also said that the last three lines do not depend on the bank, while slide 13 takes Y^f from equation (1), which has the rate in it. (found by tier 2)
- Tier 2: 4.5 adds "unless a cost shock hit the firms"; 4.9 says that the formula of Part 2 had only free-price output in it and that a festival was simply assumed; and that the yardstick is taken at the normal rate here, too.

### R453 · 2027-01-01 · 3.2 s1 note intro: the "What you'll learn" line stands above the Predict and points to its answer · status: fixed (tier 2, f508698)
- Where: site/sergio/03-cost-channel/02-two-roads.qmd, intro paragraph above section 1 ("why the demand road is the stronger one ...; why the bank ends up with a higher rate; why lower inflation costs more output with a cost channel")
- Suspicion: the Predict of section 1 asks in which town inflation falls more, and the hook asks which slump is deeper. The intro already says that the bank ends with a higher rate and that lower inflation costs more output with a cost channel. Earlier reviews treated this as giving the Predict away (2.7 s2).
- Evidence: read on the rendered page; the rule "every predict question sits above the answer it reveals".
- Confidence: medium
- Suggested fix: phrase the intro as questions.
- Tier 2: confirmed. The line now lists questions (which road is stronger, what the loans do to rate and output, what one point costs, whether a strict bank always makes loans dearer); none of the answers is in it.

### R454 · 2027-01-01 · 3.2 s1 clip t32-two-roads step 10: 3.33/0.28 = 12 on screen · status: fixed (tier 2, f508698)
- Where: manim/t32.py, step 10 (l10); narration "three point three three over zero point two eight is twelve"; the same sum in the transcripts (note, lab, lecture)
- Suspicion: with the rounded numbers shown, 3.33/0.28 = 11.9, not 12. The exact values (10/3 over 5/18) give 12, so the result is right but a learner who recomputes gets 11.9.
- Evidence: Python: 3.33/0.28 = 11.89; (10/3)/(5/18) = 12.
- Confidence: medium
- Suggested fix: show "≈ 12" or the fractions, or use the fixed-rate numbers of 2.6 (3/0.25 = 12).
- Tier 2: confirmed (3.33/0.28 = 11.89). Step 10 goes back to the fixed rate of 3, as note 2.6 does: a recall line (gap -3, inflation -0.5 and -0.25), then 3/0.5 = 6 and 3/0.25 = 12, both exact. Voice, script and the three transcripts follow.

### R455 · 2027-01-01 · 3.2 s1 lab screen r1-point: the households' line "gap = −2 × R + inflation" appears without its derivation · status: fixed (tier 2, f508698)
- Where: site/sergio/03-cost-channel/lab/02-two-roads.qmd, gate r1-point (also r1-half)
- Suspicion: the lab never shows how the half-left shock turns the households' line gap = −R into gap = −2R + inflation (the note derives it: IS curve with half expected, bring ½x to the left, times 2). "gap" and "R" are also not restated on r1-half and r1-point. Screens should stand alone and CLAUDE.md asks for no skipped steps.
- Evidence: all 23 screens read; r1-half derives only the firms' line.
- Confidence: medium
- Suggested fix: add the two lines of algebra on r1-point.
- Tier 2: confirmed. r1-point now derives the households' line from gap = ½ gap − (R − ½ inflation) and says what R is; r1-half restates R.

### R456 · 2027-01-01 · 3.2 s1 note 2.9: "In experiment 5" is hard to follow · status: fixed (tier 2, f508698)
- Where: note, section 2.9, first sentence
- Suspicion: "experiment 5" means item 5 of the numbered list under the widget of 2.8, but between the two stands the slide 37 table, and no "experiment" is named as such.
- Evidence: read of the rendered page.
- Confidence: low
- Suggested fix: "In task 5 of the widget above".
- Tier 2: confirmed. 2.9 now opens with "At ρ = 0.75 something odd happened in Figure 2"; the last widget task says to switch to inflation.

### R457 · 2027-01-01 · 3.2 s1 clip t32-two-roads step 5 opens on an empty screen · status: fixed (tier 2, f508698)
- Where: manim/t32.py step 5; about 96 to 99 s in the video
- Suspicion: after the screen is cleared, nothing but title and caption is shown for about 3 s ("Exactly half. Is that an accident?"); the first formula arrives at about 99.5 s.
- Evidence: frames at 97.5, 98.5, 99.5, 100.5 s.
- Confidence: low
- Suggested fix: keep the two results of step 4 until "follows".
- Tier 2: confirmed. Step 5 opens with "inflation: −0.5 in cash town, −0.25 in loan town" and keeps it until the formula arrives.

### R458 · 2027-01-01 · 3.2 s1 note 2.6 and clip step 10: slide 20 and the paper speak about optimal policy · status: fixed (tier 2, f508698)
- Where: note 2.6 ("Slide 20 has the same two fractions"); clip step 10 ("Slide twenty says the same")
- Suspicion: slide 20 is headed "Optimal discretion" and its fractions λ/(kη) and λ/(k(σ+η)) are coefficients of inflation variability under optimal policy; the paper's p. 17 sentence is about the same case. Here the ratio is for a one-quarter shock under a Taylor rule. The note says that λ comes in 3.3; the clip does not say that the slide is about another kind of policy.
- Evidence: slide 20 rendered from the PDF; working paper p. 17.
- Confidence: low
- Suggested fix: one half sentence ("slide 20, for the best policy, has the same fractions").
- Tier 2: confirmed on the slide image (title "Optimal discretion") and working paper p. 17. Note 2.6 says that slide and paper look at a bank that chooses its best policy; the clip says "about the best possible policy", the screen "slide 20, best policy".

### R459 · 2027-01-01 · 3.2 s1 clip steps 11 and 12: results without a sum, and a surprise without a size · status: fixed (tier 2, f508698)
- Suspicion: Step 11 showed 1, −1, 1.18, −0.88 and step 12 showed −0.75, −0.9, −2, −2.1 as bare results. Step 12 did not say that the surprise is 2.25 (a viewer takes the 2.5 of step 11, which gives −0.83 and −1). (found by tier 2)
- Tier 2: both steps check the bank's rule on screen, 1.5 × π + surprise = rate, for both towns; the voice points to the note for the solution; step 12 names 2.25.

### R460 · 2027-01-01 · 3.2 s1 clip: the two roads of the title are named only in the last step · status: fixed (tier 2, f508698)
- Suspicion: Caption 6 said "demand road" without an explanation; "cost road" came in step 13. (found by tier 2)
- Tier 2: step 4 names both under their numbers (−0.5 and 1/12 × 3) and the voice says what each is.

### R461 · 2027-01-01 · 3.2 s1 clip steps 2, 3, 7 and 9: small gaps in the algebra · status: fixed (tier 2, f508698)
- Suspicion: 1/6 had no source, x = −3 did not show x = −R-hat, the voice said "one times three: minus three", and π = −1/12 R-hat in step 9 came without its reason. (found by tier 2)
- Tier 2: κ = k(σ + η) = 1/6 in the key; x = −R-hat = −3; "minus one, times three"; "cost = −R-hat in loan town" in step 9. Clip now 6:11.

### R462 · 2027-01-01 · 3.2 s1 lab: demand road and cost road used before they are defined · status: fixed (tier 2, f508698)
- Suspicion: r1-net, r1-eta, r1-chain and r1-sign use the words; only the recap explained them. r1-solve used cost = −R without saying why. (found by tier 2)
- Tier 2: defined on r1-loan, cost road again on r1-sign; r1-solve says η = σ = 1.

### R463 · 2027-01-01 · 3.2 s1 note 2.9: Predict and solution in one reveal step, algebra shortened · status: fixed (tier 2, f508698)
- Suspicion: The solution stood open right under the Predict, and "times 4" was skipped. (found by tier 2)
- Tier 2: new unnumbered step "Solve the long surprise" (17 steps in all) that names the two moves.

### R464 · 2027-01-01 · 3.2 s1 note 2.9: why the slump is milder in loan town was not explained · status: fixed (tier 2, f508698)
- Suspicion: The table shows −2.7 against −3 with no reason. (found by tier 2)
- Tier 2: short paragraph with the real rate R-hat − ¾π: 0.75 against 0.675 (check: 0.75/0.25 = 3, 0.675/0.25 = 2.7).
