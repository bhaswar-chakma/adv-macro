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
