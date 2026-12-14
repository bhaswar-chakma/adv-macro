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


### R1 · 2026-12-14 · 1.1 §2 · status: fixed (623505c)
- Where: site/sergio/01-evidence/01-money-inflation.qmd, "Basics: what money is" table (rows "small time deposits", "retail money market funds")
- Suspicion: two descriptions are not in any of the cited books: "in the US, under $100,000" and "household funds holding very safe short-term securities; quick to cash".
- Evidence: Mankiw ch. 4 p. 86 (Table 4-1) lists "retail money market mutual fund balances, saving deposits ..., and small time deposits" with no size limit or description; Walsh p. 13 only lists the five components; Chugh ch. 15 p. 217 is about the three roles only. The $100,000 threshold and the "household / safe securities" gloss are true Fed definitions but come from outside the cited sources, and the table sits under a cite to Mankiw Table 4-1.
- Confidence: medium
- Suggested fix: cite a source for the glosses (Federal Reserve H.6 definitions) or reword to what Mankiw p. 86 says (money market funds let investors write checks, with restrictions; savings can be moved easily into checking).
- Tier 2: Opus 5.5, 2026-12-14: confirmed. Mankiw p. 86 (PDF 126) gives no $100,000 limit and no "household / safe securities" gloss. Reworded the table to what Mankiw p. 86 says (checks or debit card; savings easy to move into checking; money market funds allow checks, with limits), dropped the $100,000, kept "fixed term" as a plain definition of the term, and the cite now says "Table 4-1 and text" and maps "demand deposits" → checking deposits.

### R2 · 2026-12-14 · 1.1 §2 · status: fixed (623505c)
- Where: note "Basics: GDP, real versus nominal" and "Basics: CPI or GDP deflator?"; formulas.qmd "Growth rate / inflation" line; glossary rows for CPI and GDP deflator
- Suspicion: notation mapping to the book is not stated. The note defines GDP deflator = nominal/real × 100, CPI = basket cost / base-year cost × 100 and "nominal GDP = real GDP × deflator / 100", citing Mankiw ch. 2 pp. 25, 32-33. Mankiw writes the deflator and the CPI as plain ratios (no ×100; his example deflator is 2, then 2.1), so his "Nominal GDP = Real GDP × GDP Deflator" has no "/100".
- Evidence: pdftotext of Mankiw printed pp. 25, 26, 32 (formulas shown without ×100). CLAUDE.md requires an explicit mapping when a book's notation differs.
- Confidence: medium
- Suggested fix: one sentence in the GDP box: "Mankiw writes the deflator as a ratio (1.04); the slides' index form multiplies by 100 (104)." Same style as the existing Chugh π remark.
- Tier 2: Opus 5.5, 2026-12-14: confirmed (Mankiw p. 25, PDF 65: deflator = nominal/real, Nominal = Real × Deflator; p. 26 example deflator 2 → 2.1). Added the mapping sentence after the formula in the GDP box. formulas.qmd/glossary state the index form only and cite no book ratio, so left as is.

### R3 · 2026-12-14 · 1.1 §2 · status: fixed (623505c) + ask user
- Where: lab lesson 2, screen g1-watch ("A narrated clip (2:39) runs through lessons 1 and 2"); note text before @fig-measuring ("walks through the core of this section ... percentage points, M1 versus M2, real output, and annualising"); lecture page description
- Suspicion: the clip does not cover most of lesson 2. Clip steps: price index, change column, wrong base, rule, percentage points (one line), μ and g, M1/M2, annualising. It does not teach deflation/disinflation, nominal versus real GDP (real output gets one phrase in step 7), CPI versus GDP deflator, or percent versus percentage points as a 25%-style rate rise. The lab sentence "runs through lessons 1 and 2" overstates it. It also covers none of the Basics boxes' real-vs-nominal table.
- Evidence: manim/MeasuringInflation.txt steps 1-11 and frames at 12, 40, 66, 78, 94, 112, 128, 142 s.
- Confidence: high that the wording overclaims; the fix (reword vs add a clip) is a judgment call.
- Suggested fix: reword to "a narrated clip on the core of lessons 1 and 2" or list what it covers; decide separately whether a second clip should cover deflation/disinflation, real vs nominal and CPI vs deflator (rule "one full-explanation clip per mini section").
- Tier 2: Opus 5.5, 2026-12-14: confirmed the overclaim. Reworded the lab Watch screen ("covers the core of lessons 1 and 2 (growth rates, the wrong-base slip, M1 versus M2, annual rates)") and the note's lead-in (says which Basics boxes the clip does not cover). The lecture-page list was already accurate. Whether a second clip (C1b) should cover deflation/disinflation, real vs nominal GDP and CPI vs deflator under the "one full-explanation clip per mini section" rule is new content: ask user.

### R4 · 2026-12-14 · 1.1 §2 · status: fixed (623505c)
- Where: clip C1 step 4 (frame at ~50 s) and its transcript
- Suspicion: the "common slip" shows both π1 = 4/100 and π2 = 5.2/100 as wrong ("divide both changes by the first year's level"). For π1 the base 100 is correct (year 0 is last year's level), so the learner sees a correct line marked as part of the slip; only the π2 line gets the cross. A careful viewer may be confused about whether 4% is right.
- Evidence: frame at 66 s shows π1 = 4/100 × 100 = 4% kept unchanged and π2 corrected; the cross appears on the second line only, but the narration says "both".
- Confidence: medium
- Suggested fix: narrate "For year one this happens to work, since last year is the base year. In year two it fails" (needs a re-render, so Tier 2 / user decision).
- Tier 2: Opus 5.5, 2026-12-14: confirmed (narration said "both" while π₁ = 4/100 is right). New step-4 line and caption: "divide every change by the first year's level … In year one that happens to work, because year zero is last year. In year two it gives five point two percent"; π₁ gets a green ✓ on "work", the pointer moves to π₂ on "two", the ✗ stays on π₂. Clip re-rendered, narrated, remuxed; transcript updated in MeasuringInflation.txt, note, lab and lecture fallbacks.

### R5 · 2026-12-14 · 1.1 §2 · status: fixed (623505c)
- Where: note section 2 as one `.step` (lines ~45-227)
- Suspicion: cognitive load. Section 2 is a single reveal step containing five "Basics" boxes, four tables, two numq questions, the clip and the annualising paragraph, revealed at once with one "Continue". It is the longest step of the page (the other sections are shorter) and mixes five separate ideas (money, price index, deflation/pp, real vs nominal, CPI vs deflator).
- Evidence: line count of the section (about 180 lines versus roughly 45-115 for the other steps); the page's own rule is "one concept per page" and step-reveal is meant to pace the learner.
- Confidence: medium
- Suggested fix: split into steps 2a-2c (money / prices and inflation / real output and annual rates) or move each Basics box into its own `.step`. Pedagogy judgment, Tier 2.
- Tier 2: Opus 5.5, 2026-12-14: agreed; one Continue revealed five Basics boxes at once. Split §2 into three reveal steps under the same #measuring heading: 2.1 Money, 2.2 Prices and inflation, 2.3 Real output and annual rates (clip at the end). No content added; note checker's step count 12 → 14.

### R6 · 2026-12-14 · 1.1 §2 · status: fixed (623505c)
- Where: note, "Prices" paragraph before @eq-inflation; lab screen g1-m2
- Suspicion: terms used before they are defined. "GDP deflator" is named in the Prices paragraph and is only defined several boxes later (the paragraph does add a forward pointer, "see the real versus nominal box below", so this is minor); it also says the deflator is "built from GDP itself" before GDP is introduced. Also the lab's g1-m2 screen says "checking deposits" and "savings" with no gloss (the note has the table).
- Evidence: reading order in the .qmd (the Prices paragraph names the deflator at line 101; the GDP box that defines it starts at line 165).
- Confidence: low
- Suggested fix: in the Prices paragraph say "the GDP deflator (defined below)" or move the GDP/deflator boxes before @eq-inflation.
- Tier 2: Opus 5.5, 2026-12-14: Prices paragraph now says the deflator is built "from GDP, the value of everything the country produces (both are defined in section 2.3)". Lab g1-m2 now glosses checking deposits (pay by check or debit card) and savings accounts (earn interest, easy to move into checking, so only M2 counts them). Moving the GDP boxes before @eq-inflation rejected: the deflator is not needed until 2.3.
