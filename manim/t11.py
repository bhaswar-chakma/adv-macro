"""Clips for topic 1.1 Money and inflation (redo under the synced rules, 2026-12-14). Kit: manim/kit.py.

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t11.py MeasuringInflation
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t11/1080p30/MeasuringInflation.mp4 \
      manim/_build/audio/MeasuringInflation.json manim/_build/t11-measuring-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t11-measuring-narrated.mp4 site/media/t11-measuring.mp4 \
      site/media/t11-measuring-poster.jpg 12

C1b RealVsNominal: same commands with RealVsNominal, t11-real-narrated.mp4, site/media/t11-real-nominal.mp4 (poster at 8 s).

C1 MeasuringInflation (note §2, lab lesson 1 Watch screen, lecture 1.1 clip 1). Illustrative numbers, chosen so they
don't give away the note's (200, 206, 216.3, 220.626) or the lab's (3%, 5%, 0.5% a quarter) answers.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401


class MeasuringInflation(Lesson):
    TITLE = "Measuring inflation"
    REF = "1.1 c1"
    STEPS = [
        "Puzzle: prices go 100 → 104 → 109.2. Did inflation speed up?",
        "A price index: the cost of a fixed basket, base year set to 100.",
        "Add a column for the change since last year: 4, then 5.2 points.",
        "A common slip: divide every change by the first year's 100.",
        "Fix: divide by last year's level. 5.2 / 104 = 5.0%.",
        "Answer: inflation rose from 4% to 5%, up one percentage point.",
        "Same formula: on money it gives μ; on real output (at fixed prices), g.",
        "Which money? M1 is narrow; M2 adds savings and time deposits.",
        "Pause: prices rise 1.5% in one quarter. The annual rate?",
        "Rule of thumb × 4: 6% a year. Exactly, 1.015⁴ − 1 = 6.14%.",
        "Now you can turn any series into a growth rate. Next: logs.",
    ]
    SAY = [
        "Here's a puzzle. A price index goes from one hundred, to one hundred and four, to one hundred and nine point two. "
        "Prices rose four points, then five point two points. Did inflation speed up? And by how much?",
        "First, what is this number? A price index is the cost of a fixed basket of goods, compared with a base year. "
        "Here the base year, year zero, is set to one hundred.",
        "Add a column for the change since last year. Year one: one hundred and four, minus one hundred, is four. "
        "Year two: one hundred and nine point two, minus one hundred and four, is five point two.",
        "Here's a common slip. Divide every change by the first year's level, one hundred. "
        "In year one that happens to work, because year zero is last year. "
        "In year two it gives five point two percent. It looks like inflation jumped by more than a point.",
        "But growth is measured from where prices started this year. Year two starts at one hundred and four. "
        "Five point two, divided by one hundred and four, is five percent. That's the rule: change over last year's level, times one hundred.",
        "So yes, inflation sped up, from four percent to five percent. That's up one percentage point, not one point two.",
        "The same formula works for any series. Apply it to the money stock, and you get money growth, called mew. "
        "Apply it to real output, the quantity of goods valued at fixed prices, and you get real growth, g.",
        "But which money? Central banks publish several measures. M one is narrow: currency, plus checking deposits. "
        "M two is broad. It adds savings accounts, small time deposits, and retail money market funds. "
        "The US numbers in this topic use M two.",
        "One more thing. US data are quarterly. Suppose prices rise one and a half percent in one quarter. "
        "What is that at an annual rate? Think for three seconds.",
        "Multiply by four: six percent a year. That's the rule of thumb. "
        "Exactly, growth compounds: one point oh one five, to the fourth, minus one, is six point one four percent.",
        "Now you can turn any price, money or output series into a growth rate, and put quarterly rates on a yearly scale. "
        "Next: logs, the tool that turns growth rates into simple sums.",
    ]

    def construct(self):
        self.begin()

        # ---- 1. puzzle: the table with t and P only ----
        tb = Table([["t", "P_t", "P_t - P_{t-1}", r"\pi_t\ (\%)"],
                    ["0", "100", "", ""],
                    ["1", "104", "", ""],
                    ["2", "109.2", "", ""]],
                   widths=[1.0, 1.8, 2.9, 2.0], row_h=0.8).move_to(LEFT * 2.6 + DOWN * 0.15)
        hidden = VGroup(tb.cells[0][2], tb.cells[0][3])
        hidden.set_opacity(0)
        self.play(*self.step(1), FadeIn(tb), run_time=1.0)
        self.until("hundred", 1); self.point(tb.cells[1][1])
        self.until("hundred", 2); self.point(tb.cells[2][1])
        self.until("nine"); self.point(tb.cells[3][1])
        self.until("Did"); self.unpoint()
        q = T("faster?", 34, WARM).move_to(RIGHT * 4.2 + UP * 0.4)
        self.play(FadeIn(q, scale=1.2), run_time=0.5)
        self.hold()

        # ---- 2. what an index is ----
        base = self.card("price index", VGroup(
            T("cost of a fixed basket", 26),
            T("relative to a base year", 26),
            M(r"P_0 = 100", size=40)).arrange(DOWN, aligned_edge=LEFT, buff=0.15))
        base.move_to(RIGHT * 4.3 + DOWN * 0.3)
        self.play(*self.step(2), FadeOut(q), run_time=0.5)
        self.until("basket"); self.play(FadeIn(base), run_time=0.6)
        self.until("zero"); self.point(VGroup(tb.cells[1][0], tb.cells[1][1]))
        self.hold()

        # ---- 3. derived column: the change ----
        self.play(*self.step(3), FadeOut(base), tb.cells[0][2].animate.set_opacity(1), run_time=0.6)
        self.unpoint()
        na1 = tb.make(1, 2, r"\text{NA}", SOFT)
        self.play(FadeIn(na1), run_time=0.3); tb.put(1, 2, na1)
        self.until("Year", 1); self.point(VGroup(tb.cells[1][1], tb.cells[2][1]))
        d1 = tb.make(2, 2, "4", WARM)
        self.until("four", 2); self.play(Write(d1), run_time=0.4); tb.put(2, 2, d1)
        self.until("Year", 2); self.point(VGroup(tb.cells[2][1], tb.cells[3][1]))
        d2 = tb.make(3, 2, "5.2", WARM)
        self.until("five"); self.play(Write(d2), run_time=0.4); tb.put(3, 2, d2)
        self.point(tb.column(2, [1, 2, 3]))
        self.hold()

        # ---- 4. wrong answer first: divide by 100 both times ----
        self.play(*self.step(4), run_time=0.3)
        self.unpoint()
        w1 = M(r"\pi_1", "=", r"\frac{4}{100}", r"\times 100", "=", r"4\%", size=44)
        w2 = M(r"\pi_2", "=", r"\frac{5.2}{100}", r"\times 100", "=", r"5.2\%", size=44)
        VGroup(w1, w2).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(RIGHT * 3.85 + UP * 0.35)
        self.until("Divide"); self.play(FadeIn(w1), FadeIn(w2), run_time=0.8)
        self.until("hundred"); self.point(VGroup(w1[2], w2[2]), color=BAD)
        self.until("work"); self.point(w1, color=OK)
        ok1 = T("✓", 44, OK).next_to(w1, RIGHT, buff=0.25)
        self.play(FadeIn(ok1, scale=1.4), run_time=0.3)
        self.until("two"); self.point(w2, color=BAD)
        self.until("jumped")
        cross = T("✗", 44, BAD).next_to(w2, RIGHT, buff=0.25)
        w2[5].set_color(BAD)
        self.play(FadeIn(cross, scale=1.4), run_time=0.4)
        self.hold()

        # ---- 5. fix: the base is last year's level; the rule card ----
        self.play(*self.step(5), run_time=0.3)
        self.unpoint()
        self.until("starts"); self.point(tb.cells[2][1])
        f2 = M(r"\pi_2", "=", r"\frac{5.2}{104}", r"\times 100", "=", r"5\%", size=44)
        f2.move_to(w2, aligned_edge=LEFT)
        f2[2].set_color(OK); f2[5].set_color(OK)
        self.until("divided")
        self.unpoint()
        self.play(FadeOut(cross), *[ReplacementTransform(w2[i], f2[i]) for i in range(6)], run_time=1.4)
        tick = T("✓", 44, OK).next_to(f2, RIGHT, buff=0.25)
        self.play(FadeIn(tick, scale=1.4), run_time=0.3)
        rule = self.card("growth rate (the rule)",
                         M(r"\pi_t = {P_t - P_{t-1} \over P_{t-1}} \times 100", size=42))
        rule.move_to(RIGHT * 3.85 + DOWN * 2.2)
        self.until("rule"); self.play(FadeIn(rule, shift=UP * 0.1), run_time=0.6)
        self.point(rule)
        self.hold()

        # ---- 6. answer the puzzle: fill the pi column ----
        self.play(*self.step(6), tb.cells[0][3].animate.set_opacity(1), run_time=0.5)
        na2 = tb.make(1, 3, r"\text{NA}", SOFT)
        p1 = tb.make(2, 3, "4.0", OK)
        p2 = tb.make(3, 3, "5.0", OK)
        self.unpoint()
        self.play(TransformFromCopy(w1[5], p1), TransformFromCopy(f2[5], p2), FadeIn(na2), run_time=1.0)
        for r, m in [(1, na2), (2, p1), (3, p2)]:
            tb.put(r, 3, m)
        self.until("four"); self.point(VGroup(p1, p2), color=OK)
        self.until("percentage")
        self.play(Indicate(p2, color=OK, scale_factor=1.25), run_time=0.7)
        self.hold()

        # ---- 7. same formula for money and output ----
        self.play(*self.step(7), *self.clear_but(rule), run_time=0.6)
        self.unpoint()
        rule.generate_target(); rule.target.move_to(RIGHT * 4.25 + UP * 1.2)
        self.play(MoveToTarget(rule), run_time=0.6)
        rows = VGroup(*[VGroup(M(a, size=54), M(r"\longrightarrow", size=54, color=SOFT), M(b, size=54, color=col),
                               T(w, 28, col)).arrange(RIGHT, buff=0.4)
                        for a, b, col, w in [("P_t", r"\pi_t", WARM, "inflation"),
                                             ("M_t", r"\mu_t", ACCENT, "money growth"),
                                             ("Y_t", "g_t", OK, "real growth")]])
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(LEFT * 3.0 + DOWN * 0.5)
        self.play(FadeIn(rows[0]), run_time=0.5)
        self.until("money", 1); self.play(FadeIn(rows[1], shift=RIGHT * 0.2), run_time=0.5); self.point(rows[1])
        self.until("output"); self.play(FadeIn(rows[2], shift=RIGHT * 0.2), run_time=0.5); self.point(rows[2])
        gloss = T("real output = quantities valued at fixed (base-year) prices", 26, SOFT)
        gloss.next_to(rows, DOWN, buff=0.5, aligned_edge=LEFT)
        self.until("fixed"); self.play(FadeIn(gloss, shift=UP * 0.1), run_time=0.5); self.point(gloss, color=OK)
        self.hold()

        # ---- 8. which money: the M1 / M2 stack ----
        self.play(*self.step(8), *self.clear_but(rule), run_time=0.5)
        self.unpoint()
        names = ["currency", "checking deposits", "savings accounts", "small time deposits", "retail money market funds"]
        cols = [ACCENT, ACCENT, OK, OK, OK]
        layers = VGroup(*[Rectangle(width=2.4, height=0.62, fill_color=c, fill_opacity=0.35, stroke_color=c, stroke_width=2)
                          for c in cols]).arrange(UP, buff=0.06).move_to(LEFT * 0.3 + DOWN * 1.4)
        labels = VGroup(*[T(n, 26).next_to(l, LEFT, buff=0.3) for n, l in zip(names, layers)])
        self.until("currency"); self.play(FadeIn(layers[0]), FadeIn(labels[0]), run_time=0.4); self.point(VGroup(layers[0], labels[0]))
        self.until("checking"); self.play(FadeIn(layers[1]), FadeIn(labels[1]), run_time=0.4); self.point(VGroup(layers[1], labels[1]))
        self.unpoint()
        b1 = self.brace(list(layers[:2]), RIGHT, ACCENT, M(r"\text{M1 (narrow)}", size=36, color=ACCENT))
        for k, w in [(2, "savings"), (3, "small"), (4, "retail")]:
            self.until(w); self.play(FadeIn(layers[k]), FadeIn(labels[k]), run_time=0.4); self.point(VGroup(layers[k], labels[k]))
        self.unpoint()
        b2 = Brace(layers, RIGHT, color=OK).shift(RIGHT * 2.6)
        t2 = M(r"\text{M2 (broad)}", size=36, color=OK).next_to(b2, RIGHT, buff=0.15)
        self.play(FadeIn(b2), FadeIn(t2), run_time=0.5)
        self.until("US"); self.point(t2, color=OK)
        self.hold()

        # ---- 9. pause and predict: a quarterly rate ----
        self.play(*self.step(9), *self.clear_but(rule), run_time=0.5)
        self.unpoint()
        qline = M(r"1.5\%", r"\ \text{in one quarter}", size=56).move_to(LEFT * 2.0 + UP * 0.5)
        ask = M(r"\text{annual rate}", "=", r"\ ?", size=56, color=WARM).next_to(qline, DOWN, buff=0.6)
        self.until("half"); self.play(FadeIn(qline), run_time=0.5)
        self.until("annual"); self.play(FadeIn(ask), run_time=0.4)
        self.hold(-0.4)
        self.countdown(3, where=RIGHT * 2.2 + DOWN * 0.1)

        # ---- 10. answer: x4, and the exact compounding ----
        a1 = M(r"\text{annual rate}", r"\approx", r"1.5 \times 4", "=", r"6\%", size=56).move_to(ask, aligned_edge=LEFT)
        a1[4].set_color(OK)
        self.play(*self.step(10), TransformMatchingTex(ask, a1), run_time=1.0)
        self.until("six", 1); self.point(a1[4], color=OK)
        a2 = M(r"\text{exactly: }", r"1.015^4 - 1", "=", r"6.14\%", size=50).next_to(a1, DOWN, buff=0.6, aligned_edge=LEFT)
        a2[3].set_color(WARM)
        self.until("Exactly"); self.unpoint(); self.play(FadeIn(a2[:2]), run_time=0.6)
        self.until("six", 2); self.play(FadeIn(a2[2:]), run_time=0.5); self.point(a2[3])
        self.hold()

        # ---- 11. payoff ----
        self.play(*self.step(11), *self.clear_but(rule), run_time=0.5)
        self.unpoint()
        pay = VGroup(T("Now you can turn any price, money or output", 34),
                     T("series into a growth rate, and annualise it.", 34)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        nxt = T("Next: logs turn growth rates into simple sums.", 30, SOFT)
        end = VGroup(pay, nxt).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        end.scale_to_fit_width(min(end.width, 8.6)).move_to(LEFT * 2.0 + DOWN * 0.9)
        self.play(FadeIn(pay, shift=UP * 0.1), run_time=0.6)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)


class RealVsNominal(Lesson):
    """C1b (note §2.3, lab lesson 2 Watch screen, lecture 1.1 clip 2). Illustrative numbers, fresh: bikes 20 → 21 at €200 → €220
    (note uses pizzas 100 → 103, lab 50 → 52); price path 6, 3, 1, −2% (note 10, 8, 5, −2; lab 6, 4, 2); phone and tractor
    (note: imported car and a machine; lab: imported cars)."""
    TITLE = "Real or nominal? Rising or falling?"
    REF = "1.1 c2"
    STEPS = [
        "Puzzle: nominal GDP rose from 4000 to 4620, up 15.5%. Did output?",
        "One-good economy: nominal GDP = bikes × this year's price.",
        "A common slip: read 15.5% as output growth.",
        "Real GDP: value this year's bikes at year-0 prices (200): +5%.",
        "Deflator = nominal / real × 100: 100 → 110, prices +10%.",
        "Check: real × prices = nominal. 1.05 × 1.10 = 1.155, the +15.5%.",
        "Pause: inflation falls from 6% to 3%. Are prices falling?",
        "No: 106 → 109.18, still rising. That's disinflation.",
        "Only a negative rate means falling prices: deflation (−2%).",
        "Two price indexes: the CPI and the GDP deflator.",
        "An imported phone gets dearer: CPI up, deflator unchanged.",
        "Now you can split nominal growth into real growth and inflation.",
    ]
    SAY = [
        "Here's a puzzle. A country's nominal GDP goes from four thousand euros to four thousand six hundred and twenty euros. "
        "That's up fifteen point five percent. So did the country produce fifteen point five percent more stuff?",
        "Let's make it tiny. The economy makes only bikes. Year zero: twenty bikes at two hundred euros each. "
        "Year one: twenty-one bikes at two hundred and twenty euros. Nominal GDP is bikes times this year's price.",
        "Here's the common slip. Read the fifteen point five percent as more output. "
        "But count the bikes: twenty to twenty-one. That's only five percent more bikes.",
        "Real GDP fixes this. Value this year's bikes at the year-zero price, two hundred euros. "
        "Twenty-one times two hundred is four thousand two hundred. Real GDP grew five percent.",
        "The rest is prices. The GDP deflator is nominal over real, times one hundred. "
        "Four thousand six hundred and twenty over four thousand two hundred is one hundred and ten. Prices rose ten percent.",
        "Now a check. Remember the puzzle: nominal GDP went from four thousand to four thousand six hundred and twenty, "
        "up fifteen point five percent. As a growth factor, new over old, that's one point one five five. "
        "Real GDP grew by a factor of one point oh five, and prices by one point one oh. "
        "Multiply them: one point oh five times one point one oh is one point one five five. The same number. "
        "So fifteen point five is five plus ten, plus half a point: the ten percent price rise on the five percent extra bikes.",
        "Now a path for the price level. It starts at one hundred. Inflation is six percent, then three percent. "
        "Inflation fell. So are prices falling? Think for three seconds.",
        "No. The price level went from one hundred and six to one hundred and nine point one eight. Still rising, just more slowly. "
        "Falling inflation with rising prices is called disinflation.",
        "Inflation then falls to one percent, still disinflation. Then it turns negative: minus two percent. "
        "Now the price level falls, to one hundred and eight point oh seven. That's deflation.",
        "Last, which price level? The CPI prices a fixed basket of what consumers buy, imports included. "
        "The GDP deflator covers everything produced in the country, and its basket changes with what is produced.",
        "So an imported phone gets ten percent dearer. Consumers buy it, so the CPI rises. "
        "It isn't produced here, so the deflator doesn't move. A tractor made here and sold to farms is the opposite: "
        "it moves the deflator, not the CPI.",
        "Now you can split nominal growth into real growth and inflation, and tell disinflation from deflation. "
        "Next: logs, which turn growth rates into simple sums.",
    ]

    def construct(self):
        self.begin()

        # ---- 1. puzzle ----
        nom = M(r"\text{nominal GDP: }", "4000", r"\rightarrow", "4620", r"\quad(+15.5\%)", size=50).move_to(UP * 0.6)
        ask = M(r"\text{output up } 15.5\%\ ?", size=50, color=WARM).next_to(nom, DOWN, buff=0.6)
        self.play(*self.step(1), run_time=0.4)
        self.until("four"); self.play(FadeIn(nom[:2]), run_time=0.5)
        self.until("six"); self.play(FadeIn(nom[2:4]), run_time=0.5)
        self.until("fifteen"); self.play(FadeIn(nom[4]), run_time=0.4); self.point(nom[4])
        self.until("produce"); self.unpoint(); self.play(FadeIn(ask), run_time=0.5)
        self.hold()

        # ---- 2. the table: bikes, price, nominal ----
        tb = Table([["t", r"\text{bikes}", r"\text{price}", r"\text{nominal}", r"\text{real}", r"\text{deflator}"],
                    ["0", "20", "200", "", "", ""],
                    ["1", "21", "220", "", "", ""]],
                   widths=[1.0, 1.7, 1.7, 2.1, 2.1, 2.1], row_h=0.8).move_to(UP * 0.95)
        for c in (3, 4, 5):
            tb.cells[0][c].set_opacity(0)
        unit = T("money in euros; illustrative numbers", 22, SOFT).next_to(tb, DOWN, buff=0.25)
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        self.play(FadeIn(tb), FadeIn(unit), run_time=0.7)
        self.until("Year", 1); self.point(VGroup(*tb.cells[1][1:3]))
        self.until("Year", 2); self.point(VGroup(*tb.cells[2][1:3]))
        self.until("Nominal")
        self.play(tb.cells[0][3].animate.set_opacity(1), run_time=0.3)
        calc = M(r"\text{nominal} = \text{bikes} \times \text{price}:\quad 20 \times 200 = 4000,\quad 21 \times 220 = 4620",
                 size=38).move_to(DOWN * 1.35)
        n0, n1 = tb.make(1, 3, "4000"), tb.make(2, 3, "4620")
        self.play(FadeIn(calc), FadeIn(n0), FadeIn(n1), run_time=0.6); tb.put(1, 3, n0); tb.put(2, 3, n1)
        self.point(tb.column(3, [1, 2]), inputs=[VGroup(*tb.cells[1][1:3], *tb.cells[2][1:3])])
        self.hold()

        # ---- 3. wrong answer first ----
        slip = M(r"\text{output growth} = 15.5\%", size=46, color=BAD)
        cross = T("✗", 44, BAD)
        bikes = M(r"\text{bikes: } 20 \rightarrow 21 = +5\%", size=46, color=OK)
        VGroup(slip, cross, bikes).arrange(RIGHT, buff=0.35).move_to(DOWN * 2.45)
        bikes.shift(RIGHT * 0.4)
        self.play(*self.step(3), run_time=0.3)
        self.unpoint()
        self.until("Read"); self.play(FadeIn(slip), run_time=0.5)
        self.until("count"); self.point(tb.column(1, [1, 2]))
        self.until("five"); self.play(FadeIn(cross, scale=1.4), FadeIn(bikes), run_time=0.5)
        self.hold()

        # ---- 4. real GDP ----
        self.play(*self.step(4), FadeOut(VGroup(slip, cross, bikes, calc)), tb.cells[0][4].animate.set_opacity(1), run_time=0.5)
        self.unpoint()
        self.until("year-zero"); self.point(tb.cells[1][2])
        rcalc = M(r"\text{real} = \text{bikes} \times 200:\quad 20 \times 200 = 4000,\quad 21 \times 200 = 4200",
                  size=38).move_to(DOWN * 1.35)
        r0, r1 = tb.make(1, 4, "4000"), tb.make(2, 4, "4200")
        self.until("Twenty-one"); self.play(FadeIn(rcalc), FadeIn(r0), FadeIn(r1), run_time=0.6); tb.put(1, 4, r0); tb.put(2, 4, r1)
        self.point(tb.column(4, [1, 2]), inputs=[tb.column(1, [1, 2]), tb.cells[1][2]])
        g = M(r"\text{real growth } g = \frac{4200 - 4000}{4000} \times 100 = 5\%", size=42, color=OK).move_to(DOWN * 2.6)
        self.until("grew"); self.play(FadeIn(g), run_time=0.6); self.point(g, color=OK, inputs=[tb.column(4, [1, 2])])
        self.hold()

        # ---- 5. the deflator ----
        self.play(*self.step(5), FadeOut(VGroup(g, rcalc)), tb.cells[0][5].animate.set_opacity(1), run_time=0.5)
        self.unpoint()
        d0, d1 = tb.make(1, 5, "100", WARM), tb.make(2, 5, "110", WARM)
        dq = M(r"\text{deflator} = \frac{\text{nominal}}{\text{real}} \times 100 = \frac{4620}{4200} \times 100 = 110",
               size=40).move_to(DOWN * 1.5)
        self.until("nominal"); self.play(FadeIn(dq), run_time=0.6)
        self.until("ten", 1); self.play(FadeIn(d0), FadeIn(d1), run_time=0.5); tb.put(1, 5, d0); tb.put(2, 5, d1)
        self.point(tb.column(5, [1, 2]), inputs=[VGroup(tb.column(3, [1, 2]), tb.column(4, [1, 2]))])
        self.hold()

        # ---- 6. check: growth factors multiply (recall the puzzle's 15.5%) ----
        self.play(*self.step(6), FadeOut(dq), run_time=0.4)
        self.unpoint()
        fa = M(r"\text{nominal: } \dfrac{4620}{4000}", "=", "1.155", r"\quad(+15.5\%)", size=40).move_to(DOWN * 1.3)
        fa[2].set_color(WARM)
        flab = T("growth factor = new / old", 24, SOFT).next_to(fa, RIGHT, buff=0.4)
        fb = M(r"\text{real} \times \text{prices: } 1.05 \times 1.10", "=", "1.155", size=40)
        fb[2].set_color(WARM)
        fb.next_to(fa, DOWN, buff=0.4).align_to(fa, LEFT)
        fc = M(r"15.5\% = 5\% + 10\%", "+", r"0.5\%", size=40).next_to(fb, DOWN, buff=0.45).align_to(fa, LEFT)
        fc[2].set_color(WARM)
        fcl = M(r"(0.10 \times 0.05)", size=32, color=SOFT).next_to(fc, RIGHT, buff=0.3)
        VGroup(fa, flab, fb, fc, fcl).shift(LEFT * (flab.width / 2 + 0.2))
        self.until("Remember"); self.point(tb.column(3, [1, 2]))
        self.until("fifteen"); self.play(FadeIn(fa[0]), FadeIn(fa[3]), run_time=0.5)
        self.until("factor", 1); self.play(FadeIn(flab), run_time=0.4)
        self.until("point", 1); self.play(FadeIn(fa[1:3]), run_time=0.4); self.point(fa[2], inputs=[tb.column(3, [1, 2])])
        self.until("Real"); self.point(tb.column(4, [1, 2]), color=OK)
        self.until("prices"); self.point(tb.column(5, [1, 2]))
        self.until("Multiply"); self.unpoint(); self.play(FadeIn(fb[0]), run_time=0.5)
        self.until("point", 5); self.play(FadeIn(fb[1:]), run_time=0.4)
        self.until("same"); self.point(VGroup(fa[2], fb[2]), color=OK)
        self.until("So"); self.unpoint(); self.play(FadeIn(fc[0]), run_time=0.5)
        self.until("half"); self.play(FadeIn(fc[1:]), run_time=0.4); self.point(fc[2], buff=0.06)
        self.until("on"); self.play(FadeIn(fcl), run_time=0.4)
        self.hold()

        # ---- 7. price path, pause and predict ----
        vals = ["100", "106", "109.18", "110.27", "108.07"]
        rates = [r"+6\%", r"+3\%", r"+1\%", r"-2\%"]
        boxes = VGroup(*[VGroup(RoundedRectangle(width=1.6, height=0.9, corner_radius=0.1, stroke_color=SOFT, stroke_width=2),
                                M(v, size=40)) for v in vals]).arrange(RIGHT, buff=1.15).move_to(UP * 0.35)
        for b in boxes:
            b[1].move_to(b[0])
        years = VGroup(*[T(f"year {k}", 22, SOFT).next_to(b, UP, buff=0.15) for k, b in enumerate(boxes)])
        arrows = VGroup(*[Arrow(boxes[k].get_right(), boxes[k + 1].get_left(), buff=0.08, color=SOFT, stroke_width=4,
                                max_tip_length_to_length_ratio=0.35) for k in range(4)])
        rlab = VGroup(*[M(r, size=34, color=(BAD if r.startswith("-") else ACCENT)).next_to(arrows[k], DOWN, buff=0.75)
                        for k, r in enumerate(rates)])
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        self.until("starts"); self.play(FadeIn(boxes[0]), FadeIn(years[0]), run_time=0.4); self.point(boxes[0])
        self.until("six"); self.play(GrowArrow(arrows[0]), FadeIn(rlab[0]), FadeIn(boxes[1]), FadeIn(years[1]), run_time=0.6)
        self.point(rlab[0])
        self.until("three"); self.play(GrowArrow(arrows[1]), FadeIn(rlab[1]), run_time=0.5); self.point(rlab[1])
        q = M(r"\text{inflation fell} \Rightarrow \text{prices fall?}", size=44, color=WARM).move_to(DOWN * 1.8)
        self.until("falling"); self.unpoint(); self.play(FadeIn(q), run_time=0.4)
        self.hold(-0.3)
        self.countdown(3, where=RIGHT * 5.4 + DOWN * 1.8)

        # ---- 8. disinflation ----
        self.play(*self.step(8), FadeOut(q), FadeIn(boxes[2]), FadeIn(years[2]), run_time=0.5)
        self.until("hundred", 1); self.point(boxes[2], color=OK, inputs=[boxes[1], rlab[1]])
        tag1 = T("disinflation: π falls, prices still rise", 30, ACCENT).move_to(DOWN * 1.8)
        self.until("disinflation"); self.play(FadeIn(tag1), run_time=0.5)
        self.hold()

        # ---- 9. deflation ----
        self.play(*self.step(9), GrowArrow(arrows[2]), FadeIn(rlab[2]), FadeIn(boxes[3]), FadeIn(years[3]), run_time=0.6)
        self.point(rlab[2])
        self.until("negative"); self.play(GrowArrow(arrows[3]), FadeIn(rlab[3]), run_time=0.5); self.point(rlab[3], color=BAD)
        self.until("falls", 2); self.play(FadeIn(boxes[4]), FadeIn(years[4]), run_time=0.4); self.point(boxes[4], color=BAD, inputs=[boxes[3], rlab[3]])
        tag2 = T("deflation: π < 0, prices fall", 30, BAD).next_to(tag1, DOWN, buff=0.3)
        self.until("deflation"); self.play(FadeIn(tag2), run_time=0.5)
        self.hold()

        # ---- 10. CPI vs deflator card ----
        cmp = Table([["", r"\text{CPI}", r"\text{GDP deflator}"],
                     [r"\text{covers}", r"\text{what consumers buy}", r"\text{all goods produced here}"],
                     [r"\text{imports}", r"\text{included}", r"\text{excluded}"],
                     [r"\text{basket}", r"\text{fixed}", r"\text{changes}"]],
                    widths=[1.8, 4.0, 4.4], row_h=0.75, size=32, head_size=34, head_color=INK).move_to(UP * 0.4 + LEFT * 1.0)
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        self.play(FadeIn(cmp.row(0)), FadeIn(cmp.rule), run_time=0.4)
        self.until("fixed"); self.play(FadeIn(cmp.row(1)[:2]), FadeIn(cmp.row(3)[:2]), run_time=0.4)
        self.until("imports"); self.play(FadeIn(cmp.row(2)[:2]), run_time=0.4); self.point(cmp.cells[2][1])
        self.until("everything"); self.play(FadeIn(cmp.cells[1][2]), FadeIn(cmp.cells[2][2]), FadeIn(cmp.cells[3][2]), run_time=0.5)
        self.point(cmp.cells[1][2])
        self.until("changes"); self.point(cmp.cells[3][2])
        self.hold()

        # ---- 11. phone and tractor ----
        self.play(*self.step(11), run_time=0.3)
        self.unpoint()
        phone = M(r"\text{imported phone } +10\%:\ \ \text{CPI}\uparrow,\ \text{deflator unchanged}", size=40).move_to(DOWN * 1.75)
        tractor = M(r"\text{tractor made here, sold to farms}:\ \ \text{deflator}\uparrow,\ \text{CPI unchanged}", size=40)
        tractor.next_to(phone, DOWN, buff=0.35)
        for m in (phone, tractor):
            m.scale_to_fit_width(min(m.width, 12.5))
        self.until("phone"); self.play(FadeIn(phone), run_time=0.5)
        self.until("CPI"); self.point(cmp.cells[2][1], color=OK)
        self.until("deflator"); self.point(cmp.cells[2][2], color=BAD)
        self.until("tractor"); self.unpoint(); self.play(FadeIn(tractor), run_time=0.5); self.point(tractor)
        self.hold()

        # ---- 11. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        pay = VGroup(T("Now you can split nominal growth into real growth", 34),
                     T("and inflation, and tell disinflation from deflation.", 34)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        nxt = T("Next: logs turn growth rates into simple sums.", 30, SOFT)
        end = VGroup(pay, nxt).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        end.scale_to_fit_width(min(end.width, 11)).move_to(DOWN * 0.4)
        self.play(FadeIn(pay, shift=UP * 0.1), run_time=0.6)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)


class LogsGrowth(Lesson):
    """C2 (note §3, lab lesson 3 Watch screen, lecture 1.1 clip 3). Illustrative numbers, fresh: price 10 → 10.60 (+6%),
    quantity 50 → 52 (+4%), nominal 500 → 551.2 (+10.24%); log rule example ln 3 + ln 7 = ln 21; series 100 → 104; 30% growth.
    Avoids the lab's answers (ln 6 = 1.792, ln 5 = 1.609, 200 → 206 = 2.96, 10 + 2 = 12, 5 − 3 = 2) and the note's (ln 4 = 1.386,
    1.98 log points, Mankiw's 5 + 3)."""
    TITLE = "Logs: growth rates become sums"
    REF = "1.1 c3"
    STEPS = [
        "Puzzle: price +6%, quantity +4%. How fast does nominal GDP grow?",
        "Tempting: multiply, 6 × 4 = 24%. Check: 551.2 / 500 is +10.24%.",
        "A natural log asks: what power of e ≈ 2.718 gives x?",
        "Rule: the log of a product is the sum of the logs.",
        "Careful: there is no rule for the log of a sum.",
        "The change in a log is about the growth rate: 3.92 vs 4%.",
        "Why: a difference of logs is ln(1 + r), and ln(1 + r) ≈ r.",
        "Pause: at 30% growth, is the log change still about 30?",
        "No: 26.24, 3.76 points short. Good only for small rates.",
        "In log points, the growth of a product is the sum of the growths.",
        "In percent it's only about: 10.24 ≈ 6 + 4. For a ratio, subtract.",
        "Now you can turn the growth of a product into a sum.",
    ]
    SAY = [
        "Here's a puzzle. A tiny economy sells one good. Its price rises six percent, from ten euros to ten sixty. "
        "The quantity rises four percent, from fifty to fifty-two. Nominal GDP is price times quantity. How fast does it grow?",
        "A tempting guess: it's a product, so multiply the growth rates. Six times four is twenty-four percent. "
        "Check it. Ten sixty times fifty-two is five hundred fifty-one point two. That's up ten point two four percent. "
        "Not twenty-four. Adding, six plus four, comes close. Why does adding work?",
        "The answer is logs. The natural log of x asks: to what power must I raise the number e, about two point seven one eight, "
        "to get x? So the log of one is zero, and the log of e is one.",
        "Powers add when you multiply: e squared times e cubed is e to the fifth. "
        "So the log of a product is the sum of the logs. Try it. The log of three plus the log of seven "
        "is one point oh nine nine plus one point nine four six. That's three point oh four five, the log of twenty-one.",
        "Careful: there is no rule for a sum. The log of three plus seven is the log of ten, two point three oh three. "
        "Not three point oh four five.",
        "Now growth. A series goes from one hundred to one hundred and four. That's four percent growth. "
        "Its log goes from four point six oh five two to four point six four four four. "
        "The change, times one hundred, is three point nine two log points. Almost exactly four.",
        "Why? A difference of logs is the log of a ratio. The ratio is one plus the growth rate, r. "
        "And when r is small, the log of one plus r is about r itself.",
        "So what happens at thirty percent growth? Is the log change still about thirty? Think for three seconds.",
        "No. One hundred times the log of one point three is twenty-six point two four. "
        "That's three point seven six points short. The approximation is great for a few percent, and poor for big rates.",
        "Back to the puzzle, in logs. The log of nominal GDP is the log of the price plus the log of the quantity. "
        "Take the change, and the changes add. Five point eight three plus three point nine two is nine point seven five, "
        "exactly the change in the log of nominal GDP.",
        "In percent the sum is only about right: ten point two four is about six plus four. "
        "And for a ratio, the logs subtract. Quantity is nominal GDP over price, "
        "so its log change is nine point seven five minus five point eight three: three point nine two.",
        "Now you can turn the growth of any product into a sum of growth rates. "
        "Next: the quantity equation, M V equals P Y, becomes an equation for inflation.",
    ]

    def puzzle_table(self):
        tb = Table([["", "t = 0", "t = 1", r"\text{growth}\,(\%)", r"100\,\Delta\ln"],
                    [r"\text{price } P", "10", "10.60", "", ""],
                    [r"\text{quantity } Y", "50", "52", "", ""],
                    [r"\text{nominal } PY", "500", "", "", ""]],
                   widths=[2.9, 1.7, 1.9, 2.3, 2.2], row_h=0.78, size=38, head_size=32)
        for c in (3, 4):
            tb.cells[0][c].set_opacity(0)
        return tb

    def construct(self):
        self.begin()

        # ---- rule card (fills in as each rule is taught), bottom right ----
        rl = [M(r"\ln(uv) = \ln u + \ln v", size=32),
              M(r"\Delta\ln x \approx r", size=32),
              M(r"\Delta\ln(XY) = \Delta\ln X + \Delta\ln Y", size=32)]
        rules = self.card("log rules", VGroup(*rl).arrange(DOWN, aligned_edge=LEFT, buff=0.16))
        rules.to_corner(DR, buff=0.5)
        for m in rl:
            m.set_opacity(0)

        # ---- 1. puzzle ----
        tb = self.puzzle_table().move_to(UP * 0.7)
        unit = T("price and nominal GDP in euros; illustrative numbers", 22, SOFT).next_to(tb, DOWN, buff=0.25)
        self.play(*self.step(1), FadeIn(tb), FadeIn(unit), run_time=0.8)
        self.until("six", 1); self.play(tb.cells[0][3].animate.set_opacity(1), run_time=0.3)
        g1 = tb.make(1, 3, "6", ACCENT)
        self.play(FadeIn(g1), run_time=0.3); tb.put(1, 3, g1); self.point(VGroup(*tb.cells[1][1:4]))
        g2 = tb.make(2, 3, "4", ACCENT)
        self.until("four"); self.play(FadeIn(g2), run_time=0.3); tb.put(2, 3, g2); self.point(VGroup(*tb.cells[2][1:4]))
        qm = tb.make(3, 3, "?", WARM)
        self.until("Nominal"); self.point(VGroup(*tb.cells[3][0:2]))
        self.until("grow"); self.play(FadeIn(qm, scale=1.3), run_time=0.4); tb.put(3, 3, qm); self.point(qm)
        self.hold()

        # ---- 2. wrong answer first ----
        self.play(*self.step(2), run_time=0.3)
        self.unpoint()
        slip = M(r"6 \times 4 = 24\%", size=44, color=BAD).move_to(DOWN * 2.0 + LEFT * 3.6)
        cross = T("✗", 44, BAD).next_to(slip, RIGHT, buff=0.3)
        self.until("Six"); self.play(FadeIn(slip), run_time=0.5)
        chk = M(r"10.60 \times 52 = 551.2", size=40).move_to(DOWN * 2.0 + RIGHT * 3.0)
        self.until("Ten"); self.play(FadeIn(chk), run_time=0.5)
        n1 = tb.make(3, 2, "551.2")
        self.play(FadeIn(n1), run_time=0.3); tb.put(3, 2, n1)
        gpy = tb.make(3, 3, "10.24", OK)
        self.until("up"); self.play(FadeOut(tb.cells[3][3]), FadeIn(gpy), run_time=0.4); tb.put(3, 3, gpy); self.point(gpy, color=OK)
        self.until("Not"); self.play(FadeIn(cross, scale=1.4), run_time=0.3)
        add = M(r"6 + 4 = 10 \approx 10.24", size=44, color=ACCENT).move_to(DOWN * 3.0)
        self.until("Adding"); self.play(FadeIn(add), run_time=0.5); self.point(add)
        self.hold()

        # ---- 3. what a log is ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        d = M(r"\ln x = a", r"\quad\Longleftrightarrow\quad", r"e^{a} = x", size=56).move_to(UP * 0.9)
        ee = M(r"e \approx 2.718", size=44, color=ACCENT).next_to(d, DOWN, buff=0.5)
        ex = VGroup(M(r"\ln 1 = 0 \quad (e^{0} = 1)", size=42), M(r"\ln e = 1 \quad (e^{1} = e)", size=42)
                    ).arrange(RIGHT, buff=1.2).next_to(ee, DOWN, buff=0.6)
        self.until("log"); self.play(FadeIn(d[0]), run_time=0.4)
        self.until("power"); self.play(FadeIn(d[1:]), run_time=0.5); self.point(d[2])
        self.until("about"); self.play(FadeIn(ee), run_time=0.4); self.point(ee)
        self.until("one", 2); self.play(FadeIn(ex[0]), run_time=0.4); self.point(ex[0])
        self.until("is", 3); self.play(FadeIn(ex[1]), run_time=0.4); self.point(ex[1])
        self.hold()

        # ---- 4. product rule (morph from powers) ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        pw = M(r"e^{2}", r"\cdot", r"e^{3}", "=", r"e^{5}", size=56).move_to(UP * 1.2 + LEFT * 2.2)
        self.until("Powers"); self.play(FadeIn(pw), run_time=0.5)
        self.until("fifth"); self.point(pw[4])
        r1 = M(r"\ln(uv)", "=", r"\ln u", "+", r"\ln v", size=56).move_to(pw)
        self.until("So"); self.unpoint(); self.play(TransformMatchingShapes(pw, r1), run_time=1.0)
        self.play(FadeIn(rules), rl[0].animate.set_opacity(1), run_time=0.6)
        self.point(rl[0])
        ex4 = M(r"\ln 3 + \ln 7", "=", "1.099 + 1.946", "=", "3.045", "=", r"\ln 21", size=44)
        ex4.move_to(UP * 0.1).to_edge(LEFT, buff=0.8)
        self.until("Try"); self.unpoint(); self.play(FadeIn(ex4[0]), run_time=0.4)
        self.until("one", 1); self.play(FadeIn(ex4[1:3]), run_time=0.5)
        self.until("That's"); self.play(FadeIn(ex4[3:5]), run_time=0.4); self.point(ex4[4])
        self.until("twenty-one"); self.play(FadeIn(ex4[5:]), run_time=0.4); self.point(ex4[6])
        self.hold()

        # ---- 5. no rule for a sum ----
        self.play(*self.step(5), run_time=0.3)
        self.unpoint()
        sm = M(r"\ln(3 + 7)", "=", r"\ln 10", "=", "2.303", r"\neq 3.045", size=44).next_to(ex4, DOWN, buff=0.6, aligned_edge=LEFT)
        sm[5].set_color(BAD)
        self.until("log"); self.play(FadeIn(sm[:3]), run_time=0.5)
        self.until("two"); self.play(FadeIn(sm[3:5]), run_time=0.4); self.point(sm[4], color=BAD)
        self.until("Not"); self.play(FadeIn(sm[5]), run_time=0.4); self.point(sm[5], color=BAD)
        self.hold()

        # ---- 6. log change ≈ growth ----
        self.play(*self.step(6), *self.clear_but(rules), run_time=0.5)
        t2 = Table([["t", "x", r"\ln x", r"100\,\Delta\ln x", r"\text{growth}\,(\%)"],
                    ["0", "100", "4.6052", r"\text{NA}", r"\text{NA}"],
                    ["1", "104", "4.6444", "", ""]],
                   widths=[0.9, 1.6, 2.3, 2.9, 2.6], row_h=0.8, size=40, head_size=34).move_to(UP * 0.9 + LEFT * 0.6)
        for c in (2, 3, 4):
            t2.column(c).set_opacity(0)
        self.until("series"); self.play(FadeIn(t2), run_time=0.5); self.point(t2.column(1, [1, 2]))
        gr = t2.make(2, 4, "4")
        self.until("four", 1); self.play(t2.column(4).animate.set_opacity(1), FadeIn(gr), run_time=0.4); t2.put(2, 4, gr)
        self.point(t2.column(4, [1, 2]))
        self.until("log", 1); self.play(t2.column(2).animate.set_opacity(1), run_time=0.4); self.point(t2.column(2, [1, 2]))
        dl = t2.make(2, 3, "3.92", WARM)
        self.until("change"); self.play(t2.column(3).animate.set_opacity(1), run_time=0.3)
        self.until("three"); self.play(Write(dl), run_time=0.4); t2.put(2, 3, dl); self.point(t2.column(3, [1, 2]))
        self.until("Almost"); self.point(VGroup(t2.cells[2][3], t2.cells[2][4]))
        self.hold()

        # ---- 7. why: morph chain ----
        self.play(*self.step(7), run_time=0.3)
        self.unpoint()
        A = M(r"\Delta\ln x_t", "=", r"\ln x_t - \ln x_{t-1}", size=48).move_to(DOWN * 1.2 + LEFT * 2.6)
        B = M(r"\Delta\ln x_t", "=", r"\ln \frac{x_t}{x_{t-1}}", size=48).move_to(A, aligned_edge=LEFT)
        C = M(r"\Delta\ln x_t", "=", r"\ln(1 + r)", size=48).move_to(A, aligned_edge=LEFT)
        D = M(r"\Delta\ln x_t", "=", r"\ln(1 + r)", r"\approx", "r", size=48).move_to(A, aligned_edge=LEFT)
        self.play(FadeIn(A), run_time=0.5)
        self.until("ratio"); self.play(TransformMatchingTex(A, B), run_time=0.9)
        self.until("one", 1); self.play(TransformMatchingTex(B, C), run_time=0.9)
        self.until("about"); self.play(TransformMatchingTex(C, D), run_time=0.9)
        self.play(rl[1].animate.set_opacity(1), run_time=0.4); self.point(rl[1])
        self.hold()

        # ---- 8. graph, pause and predict ----
        self.play(*self.step(8), *self.clear_but(rules), run_time=0.5)
        ax = Axes(x_range=[0, 35, 5], y_range=[0, 35, 5], x_length=6.2, y_length=4.4, tips=False,
                  axis_config={"color": SOFT, "stroke_width": 2, "include_numbers": True, "font_size": 26,
                               "decimal_number_config": {"num_decimal_places": 0, "color": SOFT}}).move_to(LEFT * 2.6 + DOWN * 0.55)
        xl = T("growth, 100·r (%)", 22, SOFT).next_to(ax.x_axis, DOWN, buff=0.45)
        yl = T("log points", 22, SOFT).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.55)
        line = DashedLine(ax.c2p(0, 0), ax.c2p(35, 35), color=SOFT, stroke_width=3)
        curve = ax.plot(lambda r: 100 * np.log(1 + r / 100), x_range=[0, 35], color=ACCENT, stroke_width=5)
        ll = T("100·r", 24, SOFT).next_to(ax.c2p(35, 35), RIGHT, buff=0.1)
        cl = M(r"100\ln(1+r)", size=32, color=ACCENT).next_to(ax.c2p(24, 100 * np.log(1.24)), DR, buff=0.15)
        p4 = Dot(ax.c2p(4, 100 * np.log(1.04)), color=WARM, radius=0.08)
        p4l = M(r"4 \to 3.92", size=30, color=WARM).next_to(p4, RIGHT, buff=0.2).shift(DOWN * 0.15)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.8)
        self.play(Create(line), Create(curve), FadeIn(ll), FadeIn(cl), FadeIn(p4), FadeIn(p4l), run_time=1.0)
        q30 = M(r"r = 30\%:\ \ 100\,\Delta\ln \approx 30\ ?", size=36, color=WARM).move_to(UP * 1.25 + RIGHT * 4.3)
        self.until("thirty", 1); self.play(FadeIn(q30), run_time=0.4)
        self.hold(-0.3)
        self.countdown(3, where=RIGHT * 4.3 + DOWN * 0.1)

        # ---- 9. answer ----
        self.play(*self.step(9), run_time=0.3)
        y30 = 100 * np.log(1.3)
        top = Dot(ax.c2p(30, 30), color=SOFT, radius=0.08)
        p30 = Dot(ax.c2p(30, y30), color=WARM, radius=0.09)
        gap = Line(ax.c2p(30, y30), ax.c2p(30, 30), color=BAD, stroke_width=6)
        a30 = M(r"100\ln 1.3 = 26.24", size=36, color=WARM).move_to(UP * 0.3 + RIGHT * 4.3)
        g30 = M(r"\text{gap} = 3.76", size=36, color=BAD).next_to(a30, DOWN, buff=0.35)
        self.until("One"); self.play(FadeIn(p30), FadeIn(top), FadeIn(a30), run_time=0.5); self.point(p30)
        self.until("short"); self.play(Create(gap), FadeIn(g30), run_time=0.5); self.point(VGroup(gap, top), color=BAD)
        self.until("great"); self.point(p4)
        self.until("poor"); self.point(VGroup(gap, top), color=BAD)
        self.hold()

        # ---- 10. back to the puzzle, in logs ----
        self.play(*self.step(10), *self.clear_but(rules), run_time=0.5)
        tb = self.puzzle_table().move_to(UP * 1.0)
        for r_, c_, v in ((1, 3, "6"), (2, 3, "4"), (3, 2, "551.2"), (3, 3, "10.24")):
            m = tb.make(r_, c_, v, ACCENT if c_ == 3 and r_ < 3 else (OK if c_ == 3 else INK)); tb.put(r_, c_, m)
        tb.cells[0][3].set_opacity(1)
        self.play(FadeIn(tb), run_time=0.5)
        L1 = M(r"\ln(PY)", "=", r"\ln P", "+", r"\ln Y", size=46).move_to(DOWN * 1.9 + LEFT * 3.4)
        L2 = M(r"\Delta\ln(PY)", "=", r"\Delta\ln P", "+", r"\Delta\ln Y", size=46).move_to(L1, aligned_edge=LEFT)
        self.until("log", 1); self.play(FadeIn(L1), run_time=0.5); self.point(L1)
        self.until("Take"); self.unpoint(); self.play(TransformMatchingTex(L1, L2), run_time=0.9)
        self.play(tb.cells[0][4].animate.set_opacity(1), run_time=0.3)
        v1, v2, v3 = tb.make(1, 4, "5.83", WARM), tb.make(2, 4, "3.92", WARM), tb.make(3, 4, "9.75", WARM)
        self.until("Five"); self.play(Write(v1), run_time=0.3); tb.put(1, 4, v1); self.point(v1)
        self.until("three"); self.play(Write(v2), run_time=0.3); tb.put(2, 4, v2); self.point(VGroup(v1, v2))
        self.until("nine"); self.play(Write(v3), run_time=0.3); tb.put(3, 4, v3); self.point(tb.column(4, [1, 2, 3]))
        L3 = M("9.75", "=", "5.83", "+", "3.92", size=46, color=WARM).next_to(L2, DOWN, buff=0.35, aligned_edge=LEFT)
        self.until("exactly"); self.play(FadeIn(L3), run_time=0.4)
        self.play(rl[2].animate.set_opacity(1), run_time=0.4); self.point(rl[2])
        self.hold()

        # ---- 11. percent only ≈; ratio subtracts ----
        self.play(*self.step(11), FadeOut(L2), FadeOut(L3), run_time=0.4)
        self.unpoint()
        pc = M(r"\text{percent: } 10.24 \approx 6 + 4", size=42).move_to(DOWN * 1.75 + LEFT * 3.3)
        self.until("ten"); self.play(FadeIn(pc), run_time=0.4); self.point(tb.column(3, [1, 2, 3]))
        rt = M(r"\Delta\ln Y = \Delta\ln(PY) - \Delta\ln P", size=40).next_to(pc, DOWN, buff=0.3, aligned_edge=LEFT)
        rn = M(r"= 9.75 - 5.83 = 3.92", size=40, color=WARM).next_to(rt, DOWN, buff=0.2, aligned_edge=LEFT)
        self.until("ratio"); self.play(FadeIn(rt), run_time=0.5); self.point(rt)
        self.until("nine"); self.play(FadeIn(rn), run_time=0.5); self.point(VGroup(tb.cells[3][4], tb.cells[1][4]))
        self.until("three", 2); self.point(tb.cells[2][4])
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        pay = VGroup(T("Now you can turn the growth of any product", 34),
                     T("into a sum of growth rates.", 34)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        nxt = T("Next: MV = PY becomes an equation for inflation.", 30, SOFT)
        end = VGroup(pay, nxt).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        end.scale_to_fit_width(min(end.width, 11)).move_to(DOWN * 0.4)
        self.play(FadeIn(pay, shift=UP * 0.1), run_time=0.6)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)


class QuantityGrowth(Lesson):
    """C3 (note §4–5, lab lesson 5 Watch screen, lecture 1.1 clip 4); replaces the old mv-growth clip. Mankiw's bread story
    (ch. 5, p. 103: 60 loaves at 0.50, money 10, so V = 3), carried one year on with illustrative numbers: money 10 → 11 (+10%),
    V = 3, loaves 60 → 63 (+5%), so P = 33/63 = 0.5238 (+4.76%); log points 9.53, 0, 4.88, 4.65.
    Avoids the note's answers (V = 4, V = 5, 6.8%, 7%, 6.575, 2.98) and the lab's (V = 4, P = 1, 6.8, 9, μ = 5, 6.575, 2.98)."""
    TITLE = "MV = PY: from money to inflation"
    REF = "1.1 c4"
    STEPS = [
        "Puzzle: money +10%, bread +5%. How fast do bread prices rise?",
        "60 loaves at €0.50 = €30 of spending, paid with only €10.",
        "The quantity equation: money × velocity = price × output.",
        "Tempting: money +10%, so prices +10%? Check: P = 33 / 63.",
        "Take logs: each product becomes a sum.",
        "Write it for last year too, and subtract: changes in logs.",
        "Each change in a log is a growth rate. Solve for inflation.",
        "Pause: velocity steady, μ = 10%, g = 5%. What is π?",
        "About 10 + 0 − 5 = 5%. In log points the formula is exact.",
        "Signs: money and velocity push prices up; more output pulls them down.",
        "Theory: V stable, g set by real things → π moves one-for-one with μ.",
        "Now you can turn MV = PY into an equation for inflation.",
    ]
    SAY = [
        "Here's a puzzle. An economy sells only bread. This year it has ten euros of money, and sells sixty loaves. "
        "Next year, money grows ten percent, to eleven euros, and bread grows five percent, to sixty-three loaves. "
        "How fast does the price of bread rise?",
        "Start with this year. A loaf costs fifty cents, so sixty loaves cost thirty euros. "
        "But there are only ten euros of money. So each euro must be spent three times a year. "
        "That number is called velocity.",
        "Money times velocity is total spending: ten times three is thirty. "
        "Price times output is the value of the bread: fifty cents times sixty, also thirty. "
        "This is the quantity equation, M V equals P Y. It always holds, because velocity is defined to make it hold.",
        "A tempting answer: money grew ten percent, so prices grow ten percent. Check it. Say velocity stays at three. "
        "Next year, spending is eleven times three, thirty-three euros. Divide by sixty-three loaves: "
        "the price is about fifty-two point four cents. That's up only four point seven six percent. "
        "Where did the rest go? Into more bread.",
        "To see the rule, take logs. The log of a product is the sum of the logs, "
        "so log M plus log V equals log P plus log Y.",
        "The same equation held last year. Subtract last year's from this year's, term by term. "
        "Each difference is a change in a log: delta log.",
        "And a change in a log is about a growth rate. Delta log M is money growth, mew. Delta log P is inflation, pie. "
        "Delta log Y is real growth, g. Move g to the other side: "
        "inflation equals money growth, plus velocity growth, minus real growth.",
        "Your turn. Velocity is steady, money grows ten percent, bread grows five. "
        "What does the formula say inflation is? Think for three seconds.",
        "About ten, plus zero, minus five: five percent. The exact answer was four point seven six. "
        "In log points the formula is exact: nine point five three, minus four point eight eight, "
        "is four point six five, the log change of the price.",
        "Read the signs. More money pushes prices up. Faster velocity does too: each euro is spent more often, "
        "just like having more money. More output pulls prices down: the same spending buys more goods.",
        "So far this is an identity. It becomes a theory with two assumptions: velocity is stable, "
        "and real growth is set by technology and labor, not by money. "
        "Then each extra point of money growth adds one point of inflation. "
        "On a chart, the points lie on a forty-five degree line, shifted down by real growth.",
        "Now you can turn M V equals P Y into an equation for inflation, and say when it is a theory. "
        "Next: is it true? To check, we measure how money growth and inflation move together.",
    ]

    def construct(self):
        self.begin()

        # ---- rule card, bottom right; fills in as each rule is named ----
        rl = [M(r"\ln(uv) = \ln u + \ln v", size=30),
              M(r"\Delta\ln x \approx \text{growth rate}", size=30),
              M(r"MV = PY", size=30),
              M(r"\pi = \mu + \Delta\ln V - g", size=30)]
        rules = self.card("rules", VGroup(*rl).arrange(DOWN, aligned_edge=LEFT, buff=0.14))
        rules.to_corner(DR, buff=0.45)
        for m in rl:
            m.set_opacity(0)

        # ---- the bread table: t | M | V | MV | P | Y | PY ----
        tb = Table([["", "M", "V", "MV", "P", "Y", "PY"],
                    [r"\text{year 0}", "10", "", "", "", "60", ""],
                    [r"\text{year 1}", "11", "", "", "", "63", ""],
                    [r"100\,\Delta\ln", "", "", "", "", "", ""]],
                   widths=[2.0, 1.3, 1.0, 1.4, 1.7, 1.2, 1.4], row_h=0.74, size=38, head_size=34)
        tb.move_to(UP * 0.3 + LEFT * 1.8)
        for c in (2, 3, 4, 6):
            tb.cells[0][c].set_opacity(0)
        tb.cells[3][0].set_opacity(0)
        heads = VGroup(T("money €", 20, SOFT), T("loaves", 20, SOFT))
        heads[0].next_to(tb.cells[0][1], UP, buff=0.12)
        heads[1].next_to(tb.cells[0][5], UP, buff=0.12)

        def fill(r, c, tex, color=INK):
            return tb.make(r, c, tex, color)   # not yet on screen; tb.put(r, c, m) after it is shown

        # ---- 1. puzzle ----
        unit = T("illustrative numbers (year 0: Mankiw's bread economy)", 22, SOFT).next_to(tb, DOWN, buff=0.3)
        self.play(*self.step(1), FadeIn(tb), FadeIn(heads), FadeIn(unit), run_time=0.8)
        self.until("ten", 1); self.point(tb.cells[1][1])
        self.until("sixty"); self.point(tb.cells[1][5])
        self.until("money", 2); self.point(tb.cells[2][1])
        g1 = M(r"+10\%", size=30, color=ACCENT).next_to(tb.cells[2][1], DOWN, buff=0.08)
        self.until("percent", 1); self.play(FadeIn(g1), run_time=0.3)
        self.until("bread", 2); self.point(tb.cells[2][5])
        g2 = M(r"+5\%", size=30, color=ACCENT).next_to(tb.cells[2][5], DOWN, buff=0.08)
        self.until("percent", 2); self.play(FadeIn(g2), run_time=0.3)
        self.play(tb.cells[0][4].animate.set_opacity(1), run_time=0.2)
        q = fill(2, 4, "?", WARM)
        self.until("price"); self.play(FadeIn(q, scale=1.3), run_time=0.4); tb.put(2, 4, q); self.point(q)
        self.hold()

        # ---- 2. story: spending 30 with 10 of money ----
        self.play(*self.step(2), FadeOut(unit), run_time=0.3)
        p0 = fill(1, 4, "0.50")
        self.until("fifty"); self.play(FadeIn(p0), run_time=0.3); tb.put(1, 4, p0); self.point(p0)
        self.play(tb.cells[0][6].animate.set_opacity(1), run_time=0.2)
        py0 = fill(1, 6, "30")
        self.until("thirty"); self.play(FadeIn(py0), run_time=0.3); tb.put(1, 6, py0); self.point(tb.column(4, [1]).add(tb.cells[1][5], py0))
        self.until("only"); self.point(tb.cells[1][1])
        self.play(tb.cells[0][2].animate.set_opacity(1), run_time=0.2)
        v0 = fill(1, 2, "3", WARM)
        self.until("three"); self.play(FadeIn(v0, scale=1.3), run_time=0.3); tb.put(1, 2, v0); self.point(v0)
        vdef = M(r"V = \frac{PY}{M} = \frac{30}{10} = 3", size=40, color=WARM).move_to(DOWN * 2.2 + LEFT * 3.4)
        self.until("velocity"); self.play(FadeIn(vdef), run_time=0.5)
        self.hold()

        # ---- 3. the quantity equation ----
        self.play(*self.step(3), FadeOut(vdef), run_time=0.3)
        self.play(tb.cells[0][3].animate.set_opacity(1), run_time=0.2)
        mv0 = fill(1, 3, "30")
        self.until("Money"); self.point(VGroup(tb.cells[1][1], tb.cells[1][2]))
        self.until("thirty", 1); self.play(FadeIn(mv0), run_time=0.3); tb.put(1, 3, mv0); self.point(mv0)
        self.until("Price"); self.point(VGroup(tb.cells[1][4], tb.cells[1][5]))
        self.until("also"); self.point(tb.cells[1][6])
        qe = M("M", "V", "=", "P", "Y", size=56).move_to(DOWN * 2.2 + LEFT * 3.4)
        self.until("quantity"); self.unpoint(); self.play(FadeIn(qe), run_time=0.5)
        self.play(FadeIn(rules), rl[2].animate.set_opacity(1), run_time=0.5)
        self.until("always"); self.point(VGroup(mv0, py0))
        self.until("velocity", 2); self.point(v0)
        self.hold()

        # ---- 4. wrong answer first ----
        self.play(*self.step(4), FadeOut(qe), run_time=0.3)
        self.unpoint()
        slip = M(r"M\ +10\% \;\Rightarrow\; P\ +10\%\ ?", size=42, color=BAD).move_to(DOWN * 2.0 + LEFT * 3.4)
        self.until("tempting"); self.play(FadeIn(slip), run_time=0.4)
        v1 = fill(2, 2, "3")
        self.until("Say"); self.play(FadeIn(v1), run_time=0.3); tb.put(2, 2, v1); self.point(v1)
        mv1 = fill(2, 3, "33")
        self.until("eleven"); self.play(FadeIn(mv1), run_time=0.3); tb.put(2, 3, mv1); self.point(VGroup(tb.cells[2][1], tb.cells[2][2], mv1))
        self.until("Divide"); self.point(tb.cells[2][5])
        p1 = tb.make(2, 4, "0.5238", OK)
        self.until("price", 1); self.play(FadeOut(tb.cells[2][4]), FadeIn(p1), run_time=0.4); tb.put(2, 4, p1); self.point(p1, color=OK)
        py1 = fill(2, 6, "33")
        self.play(FadeIn(py1), run_time=0.3); tb.put(2, 6, py1)
        res = M(r"\frac{0.5238}{0.50} - 1 = 4.76\%", size=40, color=OK).next_to(slip, DOWN, buff=0.3, aligned_edge=LEFT)
        cross = T("✗", 42, BAD).next_to(slip, RIGHT, buff=0.3)
        self.until("only"); self.play(FadeIn(res), FadeIn(cross, scale=1.4), run_time=0.4); self.point(res, color=OK)
        self.until("bread", 1); self.point(VGroup(tb.cells[2][5], g2))
        self.hold()

        # ---- 5. take logs (morph) ----
        self.play(*self.step(5), FadeOut(slip), FadeOut(res), FadeOut(cross), run_time=0.4)
        self.unpoint()
        A = M("M", "V", "=", "P", "Y", size=50).move_to(DOWN * 2.1 + LEFT * 3.6)
        B = M(r"\ln M_t", "+", r"\ln V_t", "=", r"\ln P_t", "+", r"\ln Y_t", size=46).move_to(A)
        self.play(FadeIn(A), run_time=0.4)
        self.until("product"); self.play(rl[0].animate.set_opacity(1), run_time=0.4); self.point(rl[0], buff=0.05)
        self.until("log", 2); self.unpoint(); self.play(TransformMatchingShapes(A, B), run_time=1.0)
        self.hold()

        # ---- 6. last year, subtract (morph) ----
        self.play(*self.step(6), run_time=0.3)
        B0 = M(r"\ln M_{t-1}", "+", r"\ln V_{t-1}", "=", r"\ln P_{t-1}", "+", r"\ln Y_{t-1}", size=40, color=SOFT)
        B0.next_to(B, DOWN, buff=0.3, aligned_edge=LEFT)
        self.until("last"); self.play(FadeIn(B0, shift=UP * 0.1), run_time=0.5)
        Cq = M(r"\Delta\ln M_t", "+", r"\Delta\ln V_t", "=", r"\Delta\ln P_t", "+", r"\Delta\ln Y_t", size=46).move_to(B, aligned_edge=LEFT)
        self.until("Subtract"); self.play(TransformMatchingShapes(VGroup(B, B0), Cq), run_time=1.1)
        self.until("delta"); self.point(Cq[0])
        self.hold()

        # ---- 7. name the growth rates, solve (morph) ----
        self.play(*self.step(7), run_time=0.3)
        self.play(rl[1].animate.set_opacity(1), run_time=0.4); self.point(rl[1], buff=0.05)
        Dq = M(r"\mu", "+", r"\Delta\ln V", "=", r"\pi", "+", "g", size=50).move_to(Cq, aligned_edge=LEFT)
        self.until("mew"); self.unpoint(); self.play(TransformMatchingShapes(Cq, Dq), run_time=1.0); self.point(Dq[0])
        self.until("pie"); self.point(Dq[4])
        self.until("g", 1); self.point(Dq[6])
        Eq = M(r"\pi", "=", r"\mu", "+", r"\Delta\ln V", "-", "g", size=50).move_to(Dq, aligned_edge=LEFT)
        self.until("Move"); self.unpoint(); self.play(TransformMatchingTex(Dq, Eq), run_time=1.0)
        self.play(rl[3].animate.set_opacity(1), run_time=0.4); self.point(rl[3], buff=0.05)
        self.hold()

        # ---- 8. pause and predict ----
        self.play(*self.step(8), run_time=0.3)
        self.unpoint()
        pq = M(r"\pi = 10 + 0 - 5 = \ ?", size=44, color=WARM).next_to(Eq, DOWN, buff=0.35, aligned_edge=LEFT)
        self.until("Velocity"); self.point(VGroup(tb.cells[1][2], tb.cells[2][2]))
        self.until("ten"); self.point(VGroup(tb.cells[2][1], g1))
        self.until("five"); self.point(VGroup(tb.cells[2][5], g2))
        self.until("What"); self.unpoint(); self.play(FadeIn(pq), run_time=0.4)
        self.hold(-0.3)
        self.countdown(3, where=RIGHT * 0.9 + DOWN * 2.6)

        # ---- 9. answer; exact in log points ----
        self.play(*self.step(9), run_time=0.3)
        pa = M(r"\pi \approx 10 + 0 - 5 = 5\%", size=44, color=OK).move_to(pq, aligned_edge=LEFT)
        self.until("five"); self.play(FadeOut(pq), FadeIn(pa), run_time=0.4); self.point(pa, color=OK)
        self.until("exact", 1); self.point(p1, color=OK)
        self.play(tb.cells[3][0].animate.set_opacity(1), run_time=0.3)
        lm, lv, lmv, lp, ly, lpy = (fill(3, 1, "9.53", WARM), fill(3, 2, "0", WARM), fill(3, 3, "9.53", WARM),
                                    fill(3, 4, "4.65", WARM), fill(3, 5, "4.88", WARM), fill(3, 6, "9.53", WARM))
        self.until("log", 1); self.play(FadeIn(VGroup(lm, lv, lmv, lp, ly, lpy)), run_time=0.5)
        for c_, m_ in enumerate((lm, lv, lmv, lp, ly, lpy), start=1):
            tb.put(3, c_, m_)
        self.point(tb.row(3))
        ex = M(r"9.53 + 0 - 4.88 = 4.65", size=42, color=WARM).move_to(pa, aligned_edge=LEFT)
        self.until("nine"); self.play(FadeOut(pa), FadeIn(ex), run_time=0.4); self.point(VGroup(lm, lv))
        self.until("four", 2); self.point(ly)
        self.until("four", 3); self.point(lp)
        self.hold()

        # ---- 10. signs ----
        self.play(*self.step(10), FadeOut(ex), run_time=0.3)
        self.unpoint()
        S = M(r"\pi", "=", r"\mu", "+", r"\Delta\ln V", "-", "g", size=50).move_to(Eq)
        self.remove(Eq); self.add(S)
        up1 = T("pushes up", 22, OK).next_to(S[2], DOWN, buff=0.25)
        up2 = T("pushes up", 22, OK).next_to(S[4], DOWN, buff=0.7)
        dn = T("pulls down", 22, BAD).next_to(S[6], DOWN, buff=0.25)
        self.until("money"); self.play(FadeIn(up1), run_time=0.3); self.point(S[2])
        self.until("velocity"); self.play(FadeIn(up2), run_time=0.3); self.point(S[4])
        self.until("output"); self.play(FadeIn(dn), run_time=0.3); self.point(S[6], color=BAD)
        self.hold()

        # ---- 11. identity -> theory; the 45-degree line shifted down by g ----
        self.play(*self.step(11), *self.clear_but(rules), run_time=0.5)
        ax = Axes(x_range=[0, 15, 5], y_range=[-5, 15, 5], x_length=5.6, y_length=4.6, tips=False,
                  axis_config={"color": SOFT, "stroke_width": 2, "include_numbers": True, "font_size": 26,
                               "decimal_number_config": {"num_decimal_places": 0, "color": SOFT}}).move_to(LEFT * 2.9 + DOWN * 0.6)
        xl = T("money growth μ (%)", 22, SOFT).next_to(ax, DOWN, buff=0.15)
        yl = T("inflation π (%)", 22, SOFT).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.5)
        a1 = VGroup(T("1. velocity stable: Δln V ≈ 0", 26), T("2. g set by technology and labor", 26)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(UP * 1.2 + RIGHT * 4.25)
        self.until("two"); self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.7)
        self.until("velocity"); self.play(FadeIn(a1[0]), run_time=0.4); self.point(a1[0])
        self.until("real"); self.play(FadeIn(a1[1]), run_time=0.4); self.point(a1[1])
        diag = DashedLine(ax.c2p(0, 0), ax.c2p(15, 15), color=SOFT, stroke_width=3)
        line = Line(ax.c2p(0, -5), ax.c2p(15, 10), color=ACCENT, stroke_width=5)
        pts = VGroup(*[Dot(ax.c2p(m, m - 5), color=WARM, radius=0.08) for m in (3, 7, 12)])
        self.until("each"); self.unpoint(); self.play(Create(diag), Create(line), FadeIn(pts), run_time=0.8)
        st = VGroup(Line(ax.c2p(7, 2), ax.c2p(12, 2), color=WARM, stroke_width=3),
                    Line(ax.c2p(12, 2), ax.c2p(12, 7), color=WARM, stroke_width=3))
        stl = M(r"+5 \to +5", size=30, color=WARM).next_to(ax.c2p(12, 4.5), RIGHT, buff=0.12)
        self.until("adds"); self.play(Create(st), FadeIn(stl), run_time=0.5)
        lab45 = M(r"45^\circ", size=28, color=SOFT).next_to(ax.c2p(13, 13), LEFT, buff=0.1)
        shift = DoubleArrow(ax.c2p(14, 14), ax.c2p(14, 9), buff=0, color=BAD, stroke_width=4, tip_length=0.18)
        shl = M(r"g = 5", size=30, color=BAD).next_to(shift, RIGHT, buff=0.1)
        self.until("degree"); self.play(FadeIn(lab45), run_time=0.3); self.point(diag)
        self.until("shifted"); self.play(GrowArrow(shift), FadeIn(shl), run_time=0.5); self.point(VGroup(shift, shl), color=BAD)
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        pay = VGroup(T("Now you can turn MV = PY into an equation for inflation,", 34),
                     T("and say when it is a theory.", 34)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        nxt = T("Next: is it true? Measure how money growth and inflation move together.", 28, SOFT)
        end = VGroup(pay, nxt).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        end.scale_to_fit_width(min(end.width, 12)).move_to(DOWN * 0.4)
        self.play(FadeIn(pay, shift=UP * 0.1), run_time=0.6)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)


class CorrelationByHand(Lesson):
    """C4 (note §6, lab lesson 6 Watch screen, lecture 1.1 clip 5). Its own five countries (illustrative), so it doesn't give away
    the note's or the lab's answers (table C: 34, 40, 30, cov 8.5, s 3.162/2.739, ρ 0.98; outlier 0.08/0.26):
    μ = 1, 3, 5, 7, 9 (mean 5), π = 1, 3, 2, 5, 9 (mean 4); deviations (−4,−3), (−2,−1), (0,−2), (2,1), (4,5);
    products 12, 2, 0, 2, 20 = 36; cov 9; squares 40 and 40, s = √10 = 3.16 each; ρ = 9/10 = 0.9.
    In fractions: products ×0.01 (sum 0.36), cov 0.09, ρ 0.9. Outlier: π₅ 9 → 1: π̄ 2.4, products 5.6, −1.2, 0, 5.2, −5.6 = 4;
    Σ(π−π̄)² = 11.2; ρ = 4/√(40 × 11.2) = 0.19."""
    TITLE = "Correlation by hand"
    REF = "1.1 c5"
    STEPS = [
        "Puzzle: do money growth and inflation move together? How strongly?",
        "Plot them: one dot per country.",
        "Averages: μ̄ = 25/5 = 5 and π̄ = 20/5 = 4.",
        "Deviations: how far each country is from the average.",
        "Multiply the deviations: same side +, opposite sides −.",
        "Add the products and average them: the covariance.",
        "Tempting: a bigger covariance means a tighter link? Rescale and see.",
        "Fix: measure each variable's spread, its standard deviation.",
        "Divide the covariance by both spreads: the correlation ρ.",
        "Reading ρ: from −1 (a falling line) to +1 (a rising line).",
        "Pause: country 5's inflation falls from 9% to 1%. What happens to ρ?",
        "ρ falls to 0.19: one country can move it a lot.",
        "Now you can compute a correlation by hand and read it.",
    ]
    SAY = [
        "Here are five countries, with their money growth and their inflation. Do the two move together? "
        "And how strongly? By the end, you'll have one number that says it.",
        "Put each country on a chart: money growth across, inflation up. Country five is top right, country one bottom left. "
        "The dots climb, but not along a perfect line. How tight is it?",
        "Start with the averages. Money growth adds up to twenty five; divide by five countries, and the average is five. "
        "Inflation adds up to twenty, so its average is four. Draw both averages as lines: they cut the chart into four quadrants.",
        "Now subtract the averages. Country five has money growth four above average, and inflation five above. "
        "Country one is four below, and three below. Country three sits right on the money average: zero.",
        "Multiply the two deviations. Country five: four times five is twenty. On the chart, that's the area of a rectangle, "
        "from the dot to where the averages cross. Same side of both averages counts plus, in green. "
        "Opposite sides would count minus, in red. Country one: minus four times minus three is plus twelve.",
        "Add up the rectangles: thirty six. Then average them, dividing by four, one less than the number of countries. "
        "That's the covariance: nine. It's positive, so money growth and inflation tend to be high together, and low together.",
        "Tempting: the bigger the covariance, the tighter the link. Test it. Measure inflation as a fraction, not in percent: "
        "four percent becomes zero point zero four. The picture doesn't change at all. But every product shrinks a hundred times, "
        "and the covariance falls from nine to zero point zero nine. Same link, different number.",
        "The fix: measure each variable's spread. Back in percent, square the deviations, so that below and above both count, "
        "and add them up: forty for money growth, forty for inflation. Divide by four, and take the square root. "
        "That's the standard deviation: about three point one six for each.",
        "Now divide the covariance by both standard deviations. Nine, over three point one six times three point one six, "
        "which is ten. The correlation, row, is zero point nine. The units cancel, so in fractions it's zero point nine too.",
        "Read it on a scale from minus one to one. One means all the dots lie on a rising straight line. "
        "Minus one, on a falling line. Zero, no straight-line pattern at all. Zero point nine: close to a rising line.",
        "Your turn. Country five's inflation falls from nine percent to one percent. Everything else stays the same. "
        "What happens to the correlation? Think for three seconds.",
        "It falls to zero point one nine. Average inflation drops to two point four, and country five's big green rectangle "
        "turns red: minus five point six. The products now add up to just four. One country can move the correlation a lot.",
        "Now you can compute a correlation by hand, and read it. "
        "Next: real data, from a hundred and ten countries.",
    ]

    MU = [1, 3, 5, 7, 9]
    PI = [1, 3, 2, 5, 9]

    def vanish(self, *ms):
        """Fade out copies, so the originals keep their state and can come back later."""
        cps = [m.copy() for m in ms]
        self.remove(*[f for m in ms for f in m.get_family()])
        self.add(*cps)
        return [FadeOut(c) for c in cps]

    def construct(self):
        self.begin()
        G, R = OK, BAD

        # ---- table: i | μ | π | μ−μ̄ | π−π̄ | prod. | (μ−μ̄)² | (π−π̄)² ; rows 1..5 countries, row 6 = sums ----
        rows = [["i", r"\mu", r"\pi", r"\mu-\bar\mu", r"\pi-\bar\pi", r"\text{prod.}", r"(\mu-\bar\mu)^2", r"(\pi-\bar\pi)^2"]]
        for i in range(5):
            rows.append([str(i + 1), str(self.MU[i]), str(self.PI[i]), "", "", "", "", ""])
        rows.append([r"\Sigma", "25", "20", "", "", "", "", ""])
        tb = Table(rows, widths=[0.7, 0.9, 0.9, 1.4, 1.4, 1.2, 1.6, 1.6], row_h=0.56, size=34, head_size=30)
        tb.shift(UP * (1.85 - tb.cells[0][0].get_y()) + RIGHT * (-6.9 + tb.get_width() / 2 - tb.get_x()))
        for c in range(3, 8):
            tb.cells[0][c].set_opacity(0)
        tb.row(6).set_opacity(0)
        x0 = tb.cells[0][0].get_x() - tb.widths[0] / 2
        x6 = x0 + sum(tb.widths[:6])
        rule6 = Line([x0, tb.rule.get_y(), 0], [x6, tb.rule.get_y(), 0], color=SOFT, stroke_width=2)
        tb.rule.set_opacity(0)
        tb.add(rule6)
        unit = T("illustrative numbers, % per year", 20, SOFT).next_to(tb.cells[1][1], UP, buff=0.75).align_to(tb, LEFT)

        def put(r, c, tex, color=INK):
            m = tb.make(r, c, tex, color)
            return m

        # ---- scatter ----
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=5.4, y_length=3.7, tips=False,
                  x_axis_config={"color": SOFT, "stroke_width": 2, "include_numbers": True, "font_size": 24,
                                 "decimal_number_config": {"num_decimal_places": 0, "color": SOFT}},
                  y_axis_config={"color": SOFT, "stroke_width": 2}).move_to(RIGHT * 3.95 + DOWN * 0.05)
        ylab = VGroup(*[MathTex(str(v), font_size=24, color=SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.12) for v in (2, 4, 6, 8, 10)])
        xl = T("money growth μ (%)", 20, SOFT).next_to(ax, DOWN, buff=0.32)
        yl = T("inflation π (%)", 20, SOFT).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.55)
        plot = VGroup(ax, ylab, xl, yl)

        def badge(i, at):
            c = Circle(radius=0.16, color=SOFT, stroke_width=2)
            n = T(str(i), 16, INK).move_to(c)
            return VGroup(c, n).move_to(at + np.array([0.3, 0.24, 0]))

        dots = VGroup(*[Dot(ax.c2p(m, p), color=ACCENT, radius=0.08) for m, p in zip(self.MU, self.PI)])
        tags = VGroup(*[badge(i + 1, d.get_center()) for i, d in enumerate(dots)])

        def rect(m, p, mb, pb):
            a, b = ax.c2p(mb, pb), ax.c2p(m, p)
            col = G if (m - mb) * (p - pb) >= 0 else R
            return Polygon([a[0], a[1], 0], [b[0], a[1], 0], [b[0], b[1], 0], [a[0], b[1], 0],
                           color=col, stroke_width=2, fill_color=col, fill_opacity=0.25)

        # ---- rules card, bottom left; fills in as each is named ----
        rl = [M(r"\text{cov} = \frac{\Sigma\,\text{prod.}}{N-1}", size=28),
              M(r"s = \sqrt{\frac{\Sigma\,(\text{dev.})^2}{N-1}}", size=28),
              M(r"\rho = \frac{\text{cov}}{s_\mu\, s_\pi}", size=28)]
        rules = self.card("rules", VGroup(*rl).arrange(RIGHT, buff=0.4))
        rules.to_corner(DL, buff=0.3)
        for m in rl:
            m.set_opacity(0)
        calc_at = RIGHT * 4.4 + DOWN * 3.25

        # ---- 1. puzzle ----
        self.play(*self.step(1), FadeIn(tb), FadeIn(unit), run_time=0.8)
        self.until("money"); self.point(tb.column(1, range(1, 6)))
        self.until("inflation"); self.point(tb.column(2, range(1, 6)))
        self.until("number"); self.unpoint()
        self.hold()

        # ---- 2. scatter ----
        self.play(*self.step(2), run_time=0.3)
        self.until("chart"); self.play(Create(ax), FadeIn(ylab), FadeIn(xl), FadeIn(yl), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(d, scale=1.6) for d in dots], lag_ratio=0.15), FadeIn(tags), run_time=0.8)
        self.until("five"); self.point(VGroup(dots[4], tags[4])); self.play(Indicate(tb.row(5), color=WARM), run_time=0.4)
        self.until("one"); self.point(VGroup(dots[0], tags[0]))
        self.until("perfect"); self.unpoint()
        self.hold()

        # ---- 3. averages ----
        self.play(*self.step(3), FadeOut(unit), run_time=0.3)
        self.until("Money"); self.play(tb.row(6)[:3].animate.set_opacity(1), run_time=0.3); self.point(tb.cells[6][1])
        mbar = DashedLine(ax.c2p(5, 0), ax.c2p(5, 10), color=SOFT, stroke_width=3)
        pbar = DashedLine(ax.c2p(0, 4), ax.c2p(10, 4), color=SOFT, stroke_width=3)
        ml = M(r"\bar\mu = 5", size=26, color=WARM).next_to(ax.c2p(5, 10), UP, buff=0.06)
        pl = M(r"\bar\pi = 4", size=26, color=WARM).next_to(ax.c2p(10, 4), DOWN, buff=0.08).align_to(ax.c2p(10, 4), RIGHT)
        self.until("five", 3); self.play(Create(mbar), FadeIn(ml), run_time=0.5); self.point(ml)
        self.until("twenty", 2); self.point(tb.cells[6][2])
        self.until("four"); self.play(Create(pbar), FadeIn(pl), run_time=0.5); self.point(pl)
        quads = VGroup(*[T(s, 22, INK).move_to(ax.c2p(x, y)) for s, x, y in
                         (("above both", 7.3, 7.2), ("below both", 3.0, 0.5), ("μ above, π below", 8.0, 0.5), ("μ below, π above", 2.6, 8.5))])
        self.until("quadrants"); self.unpoint(); self.play(FadeIn(quads), run_time=0.5)
        self.hold()

        # ---- 4. deviations ----
        self.play(*self.step(4), FadeOut(quads), run_time=0.3)
        self.play(tb.cells[0][3].animate.set_opacity(1), tb.cells[0][4].animate.set_opacity(1), run_time=0.3)
        dm = [m - 5 for m in self.MU]
        dp = [p - 4 for p in self.PI]
        fmt = lambda v: (r"-" if v < 0 else "") + (f"{abs(v):g}")
        dmc = [put(i + 1, 3, fmt(dm[i])) for i in range(5)]
        dpc = [put(i + 1, 4, fmt(dp[i])) for i in range(5)]
        self.play(FadeIn(VGroup(*dmc)), FadeIn(VGroup(*dpc)), run_time=0.6)
        for i in range(5):
            tb.put(i + 1, 3, dmc[i]); tb.put(i + 1, 4, dpc[i])
        arm = Line(ax.c2p(5, 9), ax.c2p(9, 9), color=WARM, stroke_width=4)
        arp = Line(ax.c2p(9, 4), ax.c2p(9, 9), color=WARM, stroke_width=4)
        self.until("five", 1); self.point(VGroup(dots[4], tags[4]))
        self.until("money", 1); self.play(Create(arm), run_time=0.3); self.point(dmc[4])
        self.until("inflation"); self.play(Create(arp), run_time=0.3); self.point(dpc[4])
        self.until("one"); self.play(FadeOut(arm), FadeOut(arp), run_time=0.2); self.point(VGroup(dmc[0], dpc[0]))
        self.until("three", 2); self.point(VGroup(dots[2], tags[2]))
        self.until("zero"); self.point(dmc[2])
        self.hold()

        # ---- 5. products as rectangles ----
        self.play(*self.step(5), run_time=0.3)
        self.play(tb.cells[0][5].animate.set_opacity(1), run_time=0.2)
        rects = [rect(m, p, 5, 4) for m, p in zip(self.MU, self.PI)]
        prods = [dm[i] * dp[i] for i in range(5)]
        prc = [put(i + 1, 5, fmt(prods[i]), G) for i in range(5)]
        self.until("five"); self.point(VGroup(dmc[4], dpc[4]))
        self.until("twenty"); self.play(FadeIn(prc[4]), run_time=0.3); tb.put(5, 5, prc[4]); self.point(prc[4], color=G)
        self.until("rectangle"); self.play(FadeIn(rects[4]), run_time=0.5); self.point(rects[4], color=G)
        self.until("plus"); self.unpoint()
        self.until("red")
        neg = VGroup(*[Polygon(*[ax.c2p(*p) for p in pts], color=R, stroke_width=0, fill_color=R, fill_opacity=0.12)
                       for pts in (((5, 0), (10, 0), (10, 4), (5, 4)), ((0, 4), (5, 4), (5, 10), (0, 10)))])
        self.play(FadeIn(neg), run_time=0.3); self.play(FadeOut(neg), run_time=0.5)
        self.until("Country", 2); self.point(VGroup(dmc[0], dpc[0]))
        self.until("twelve"); self.play(FadeIn(prc[0]), FadeIn(rects[0]), run_time=0.4); tb.put(1, 5, prc[0]); self.point(prc[0], color=G)
        rest = VGroup(prc[1], prc[2], prc[3], rects[1], rects[2], rects[3])
        self.play(FadeIn(rest), run_time=0.5)
        for i in (1, 2, 3):
            tb.put(i + 1, 5, prc[i])
        self.unpoint()
        self.hold()

        # ---- 6. covariance ----
        self.play(*self.step(6), run_time=0.3)
        s36 = put(6, 5, "36", WARM)
        self.until("rectangles"); self.play(FadeIn(s36), run_time=0.3); tb.put(6, 5, s36)
        self.point(VGroup(*rects), color=G)
        self.until("thirty"); self.point(s36)
        self.play(FadeIn(rules), rl[0].animate.set_opacity(1), run_time=0.5)
        self.until("dividing"); self.point(rl[0], buff=0.06)
        cv = M(r"\text{cov} = \frac{36}{4} = 9", size=38, color=WARM).move_to(calc_at)
        self.until("covariance"); self.play(FadeIn(cv), run_time=0.4); self.point(cv)
        self.until("positive"); self.point(VGroup(rects[0], rects[4]), color=G)
        self.hold()

        # ---- 7. wrong answer first: rescale to fractions ----
        self.play(*self.step(7), run_time=0.3)
        self.unpoint()
        self.until("Tempting"); self.point(cv)
        f2 = lambda v: (r"-" if v < 0 else "") + f"{abs(v) / 100:.2f}"
        pic = [put(i + 1, 2, f"{self.PI[i] / 100:.2f}") for i in range(5)]
        dpf = [put(i + 1, 4, f2(dp[i])) for i in range(5)]
        prf = [put(i + 1, 5, f2(prods[i]), G) for i in range(5)]
        ylab2 = VGroup(*[MathTex(f"{v / 100:.2f}", font_size=24, color=SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.12) for v in (2, 4, 6, 8, 10)])
        keep = {k: [tb.cells[i + 1][k].copy() for i in range(5)] for k in (2, 4, 5)}
        ylab_orig = ylab.copy()

        def swap(col, new):
            return [Transform(tb.cells[i + 1][col], new[i]) for i in range(5)]
        self.until("fraction"); self.point(tb.cells[0][2])
        self.until("becomes")
        self.play(*swap(2, pic), Transform(ylab, ylab2), tb.cells[6][2].animate.set_opacity(0), run_time=0.6)
        self.point(ylab)
        self.until("picture"); self.point(VGroup(dots, *rects))
        self.until("product"); self.play(*swap(4, dpf), *swap(5, prf),
                                         Transform(s36, M("0.36", size=34, color=WARM).move_to(s36)), run_time=0.6)
        self.point(VGroup(tb.column(5, range(1, 7))))
        cv2 = M(r"\text{cov} = \frac{0.36}{4} = 0.09", size=38, color=WARM).move_to(calc_at)
        self.until("falls"); self.play(Transform(cv, cv2), run_time=0.5); self.point(cv)
        cross = T("✗", 40, BAD).next_to(cv, LEFT, buff=0.3)
        self.until("Same"); self.play(FadeIn(cross, scale=1.4), run_time=0.3)
        self.hold()

        # ---- 8. back to percent; standard deviations ----
        self.play(*self.step(8), FadeOut(cross), run_time=0.3)
        self.unpoint()
        self.until("Back")
        self.play(*swap(2, keep[2]), *swap(4, keep[4]), *swap(5, keep[5]), Transform(ylab, ylab_orig),
                  Transform(s36, M("36", size=34, color=WARM).move_to(s36)), tb.cells[6][2].animate.set_opacity(1),
                  Transform(cv, M(r"\text{cov} = \frac{36}{4} = 9", size=38, color=WARM).move_to(calc_at)), run_time=0.5)
        self.play(*self.vanish(plot, dots, tags, *rects, mbar, pbar, ml, pl), run_time=0.5)
        self.play(tb.animate.shift(RIGHT * (0 - tb.get_x())), run_time=0.7)
        self.play(tb.rule.animate.set_opacity(1), rule6.animate.set_opacity(0), run_time=0.3)
        sq_m = [put(i + 1, 6, f"{dm[i] ** 2:g}") for i in range(5)]
        sq_p = [put(i + 1, 7, f"{dp[i] ** 2:g}") for i in range(5)]
        self.until("square")
        self.play(tb.cells[0][6].animate.set_opacity(1), tb.cells[0][7].animate.set_opacity(1),
                  FadeIn(VGroup(*sq_m)), FadeIn(VGroup(*sq_p)), run_time=0.6)
        for i in range(5):
            tb.put(i + 1, 6, sq_m[i]); tb.put(i + 1, 7, sq_p[i])
        self.point(VGroup(tb.column(6, range(1, 6)), tb.column(7, range(1, 6))))
        s40a, s40b = put(6, 6, "40", WARM), put(6, 7, "40", WARM)
        self.until("forty", 1); self.play(FadeIn(s40a), run_time=0.3); tb.put(6, 6, s40a); self.point(s40a)
        self.until("forty", 2); self.play(FadeIn(s40b), run_time=0.3); tb.put(6, 7, s40b); self.point(s40b)
        self.play(rl[1].animate.set_opacity(1), run_time=0.4)
        self.until("Divide"); self.point(rl[1], buff=0.06)
        sd = M(r"s_\mu = s_\pi = \sqrt{\frac{40}{4}} = 3.16", size=36, color=WARM).move_to(calc_at + LEFT * 0.6)
        self.until("standard"); self.play(Transform(cv, sd), run_time=0.4); self.point(cv)
        self.hold()

        # ---- 9. ρ ----
        self.play(*self.step(9), run_time=0.3)
        self.play(rl[2].animate.set_opacity(1), run_time=0.4); self.point(rl[2], buff=0.06)
        rho = M(r"\rho = \frac{9}{3.16 \times 3.16} = \frac{9}{10} = 0.9", size=38, color=OK).move_to(calc_at)
        self.until("Nine"); self.play(Transform(cv, rho), run_time=0.4); self.point(cv, color=OK)
        fr = M(r"\text{in fractions: } \frac{0.09}{3.16 \times 0.0316} = 0.9", size=28, color=SOFT).move_to(RIGHT * 4.3 + DOWN * 2.35)
        self.until("fractions"); self.play(FadeIn(fr), run_time=0.4); self.point(fr)
        self.hold()

        # ---- 10. reading ρ ----
        self.unpoint()
        self.play(*self.step(10), *self.vanish(tb, s36, cv), FadeOut(fr), run_time=0.5)
        nl = NumberLine(x_range=[-1, 1, 0.5], length=10, color=SOFT, include_numbers=True, font_size=30,
                        decimal_number_config={"num_decimal_places": 1, "color": SOFT}).move_to(DOWN * 0.3)

        def mini(slope, noise):
            box = Square(1.4, color=SOFT, stroke_width=1.5)
            pts = [(-0.5, -0.5 * slope + n) for n in [0]] + [(x, slope * x + e) for x, e in zip([-0.5, -0.25, 0, 0.25, 0.5], noise)]
            return VGroup(box, *[Dot(box.get_center() + np.array([x, y, 0]), radius=0.05, color=ACCENT) for x, y in pts[1:]])
        m_neg = mini(-1, [0, 0, 0, 0, 0]).next_to(nl.n2p(-1), UP, buff=0.5)
        m_zero = mini(0, [0.4, -0.4, 0.5, -0.3, 0.1]).next_to(nl.n2p(0), UP, buff=0.5)
        m_pos = mini(1, [0, 0, 0, 0, 0]).next_to(nl.n2p(1), UP, buff=0.5)
        self.until("scale"); self.play(Create(nl), run_time=0.6)
        self.until("means"); self.play(FadeIn(m_pos), run_time=0.4); self.point(m_pos)
        self.until("Minus", 2); self.play(FadeIn(m_neg), run_time=0.4); self.point(m_neg)
        self.until("Zero", 1); self.play(FadeIn(m_zero), run_time=0.4); self.point(m_zero)
        mark = Triangle(color=OK, fill_opacity=1).scale(0.15).next_to(nl.n2p(0.9), DOWN, buff=0.85)
        mtxt = M(r"\rho = 0.9", size=34, color=OK).next_to(mark, DOWN, buff=0.08)
        self.until("Zero", 2); self.play(FadeIn(mark), FadeIn(mtxt), run_time=0.4); self.point(VGroup(mark, mtxt), color=OK)
        self.hold()

        # ---- 11. pause and predict: an outlier ----
        self.play(*self.step(11), FadeOut(VGroup(nl, m_neg, m_zero, m_pos, mark, mtxt)), run_time=0.5)
        self.unpoint()
        # back to the left layout, without the squares columns
        for c in (6, 7):
            tb.column(c).set_opacity(0)
        tb.rule.set_opacity(0); rule6.set_opacity(1)
        tb.shift(RIGHT * (-6.9 + tb.get_width() / 2 - tb.get_x()))
        self.play(FadeIn(tb), FadeIn(plot), FadeIn(dots), FadeIn(tags), FadeIn(VGroup(*rects)),
                  FadeIn(VGroup(mbar, pbar, ml, pl)), run_time=0.6)
        rho0 = M(r"\rho = 0.9", size=38, color=OK).move_to(calc_at)
        self.play(FadeIn(rho0), run_time=0.3)
        self.until("Country"); self.point(VGroup(dots[4], tags[4]))
        target = ax.c2p(9, 1)
        ghost = Dot(ax.c2p(9, 9), color=SOFT, radius=0.07).set_opacity(0.5)
        self.until("one"); self.add(ghost)
        self.play(dots[4].animate.move_to(target), tags[4].animate.move_to(target + np.array([0.3, 0.24, 0])),
                  FadeOut(rects[4]), run_time=0.8)
        self.play(Transform(tb.cells[5][2], put(5, 2, "1", WARM)), run_time=0.3)
        self.point(VGroup(dots[4], tags[4]))
        q = M(r"\rho = \ ?", size=38, color=WARM).move_to(calc_at)
        self.until("What"); self.unpoint(); self.play(Transform(rho0, q), run_time=0.3)
        self.hold(-0.3)
        self.countdown(3, where=RIGHT * 6.0 + DOWN * 2.95)

        # ---- 12. answer ----
        self.play(*self.step(12), run_time=0.3)
        pi2 = [1, 3, 2, 5, 1]
        dp2 = [p - 2.4 for p in pi2]
        pr2 = [dm[i] * dp2[i] for i in range(5)]
        ans = M(r"\rho = \frac{4}{\sqrt{40 \times 11.2}} = 0.19", size=36, color=OK).move_to(calc_at + LEFT * 0.4)
        self.until("falls"); self.play(Transform(rho0, ans), run_time=0.4); self.point(rho0, color=OK)

        pbar2 = DashedLine(ax.c2p(0, 2.4), ax.c2p(10, 2.4), color=SOFT, stroke_width=3)
        pl2 = M(r"\bar\pi = 2.4", size=26, color=WARM).next_to(ax.c2p(10, 2.4), UP, buff=0.08).align_to(ax.c2p(10, 2.4), RIGHT)
        dpc2 = [put(i + 1, 4, f"{'-' if v < 0 else ''}{abs(v):.1f}") for i, v in enumerate(dp2)]
        rects2 = [rect(m, p, 5, 2.4) for m, p in zip(self.MU, pi2)]
        self.until("drops")
        self.play(Transform(pbar, pbar2), Transform(pl, pl2), Transform(tb.cells[6][2], put(6, 2, "12")), *swap(4, dpc2),
                  FadeOut(VGroup(*rects[:4])), FadeIn(VGroup(*rects2)), FadeOut(ghost), run_time=0.8)
        self.point(pl)
        prc2 = [put(i + 1, 5, f"{'-' if v < 0 else ''}{abs(v):.1f}", G if v >= 0 else R) for i, v in enumerate(pr2)]
        self.until("red")
        self.play(*swap(5, prc2), run_time=0.5)
        self.point(VGroup(rects2[4], tb.cells[5][5]), color=R)
        s4 = M("4", size=34, color=WARM).move_to(s36)
        self.until("four", 2); self.play(Transform(s36, s4), run_time=0.4); self.point(s36)
        self.until("one", 2); self.point(VGroup(dots[4], tags[4]))
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        pay = VGroup(T("Now you can compute a correlation by hand,", 34),
                     T("and read it on a scale from −1 to 1.", 34)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        nxt = T("Next: real data, from 110 countries.", 28, SOFT)
        end = VGroup(pay, nxt).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        end.scale_to_fit_width(min(end.width, 12)).move_to(DOWN * 0.4)
        self.play(FadeIn(pay, shift=UP * 0.1), run_time=0.6)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)


def mw_countries(noise=4.0):
    """The simulated 110-country cross-section of note 1.1 §7 (site/js/helpers.js rng(7) + randn, ported exactly):
    m = exp(1 + 3.2u), g = 3 + 2z, π = m − g + noise·z. Checked against node: ρ = 0.9626, first country (2.8220, −8.1997)."""
    import math

    def s32(x):
        x &= 0xffffffff
        return x - (1 << 32) if x >= 1 << 31 else x

    def imul(x, y):
        return s32((x & 0xffffffff) * (y & 0xffffffff))

    st = [7]

    def u():
        st[0] = s32(st[0] + 0x6d2b79f5)
        a = st[0]
        t = imul(a ^ ((a & 0xffffffff) >> 15), 1 | a)
        t = s32(s32(t + imul(t ^ ((t & 0xffffffff) >> 7), 61 | t)) ^ t)
        return ((t ^ ((t & 0xffffffff) >> 14)) & 0xffffffff) / 4294967296

    def z():
        a, b = max(u(), 1e-12), u()
        return math.sqrt(-2 * math.log(a)) * math.cos(2 * math.pi * b)

    out = []
    for _ in range(110):
        m = math.exp(1 + 3.2 * u())
        g = 3 + 2 * z()
        out.append((m, m - g + noise * z()))
    return out


def corr(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    return sxy / np.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))


class CrossCountry(Lesson):
    """C5 (note §7, lab lesson 7 Watch screen, lecture 1.1 clip 6). Simulated 110 countries (the note's fig-mw-sim data, noise 4):
    ρ = 0.96; μ < 10%: 35 countries, ρ = 0.50. One country (illustrative): M 100 → 448.2 in 30 years, 100 ln 4.482/30 = 150/30 = 5%;
    P 100 → 182.2, 100 ln 1.822/30 = 60/30 = 2%. Six countries = C4's five (μ 1,3,5,7,9; π 1,3,2,5,9; ρ 0.9) + country 6 (41, 40):
    means 11, 10; products 90, 56, 48, 20, 2, 900 = 1116; squares 1120 and 1120; ρ = 1116/1120 = 0.996.
    Doesn't give away the lab's answers (8.75 telescoping, 38 on the line, 0.996 asked in the lab but shown here only after the lab
    screen order: lab g5-six comes before the Watch screen, whose question is the 5% average)."""
    TITLE = "Money and inflation across 110 countries"
    REF = "1.1 c6"
    STEPS = [
        "Puzzle: 110 countries, ρ = 0.92–0.96. Does it hold at low money growth?",
        "One country: average money growth from the first and last year.",
        "Same for prices: 30 years of one country become one dot.",
        "110 countries (simulated): long averages, many countries.",
        "The prediction: π = μ + Δln V − g becomes π = μ − 3.",
        "The result: the dots hug the line.",
        "Why so tight? The five countries from the correlation clip, plus one.",
        "New averages 11 and 10: country 6's rectangle is 30 × 30 = 900.",
        "Sum 1116, squares 1120 and 1120: ρ = 1116/1120 = 0.996.",
        "The lesson: big differences in money growth swamp the other factors.",
        "Pause: keep only countries with μ below 10%. What happens to ρ?",
        "ρ falls to 0.50: the other factors are as big as the money differences.",
        "Tempting: money stops mattering below 10%? No.",
        "Now you can read the 0.92–0.96, and say when it is weaker.",
    ]
    SAY = [
        "McCandless and Weber looked at a hundred and ten countries, over thirty years. "
        "The correlation between money growth and inflation: between zero point nine two and zero point nine six. Almost one. "
        "The puzzle: keep only the countries with low money growth. Does it stay that high?",
        "What is one dot? Take one country. Its money growth jumps around from year to year. "
        "Over thirty years, its money stock goes from a hundred to four hundred forty eight point two. "
        "With logs, only the two ends matter: a hundred times the log of the ratio, over thirty, is five percent a year.",
        "Do the same for prices: a hundred to a hundred eighty two point two is two percent a year. "
        "So this country is one dot: money growth five, inflation two. Thirty years of ups and downs, squeezed into one point.",
        "Now a hundred and ten countries. These are simulated, not their data. "
        "Long averages wash out the short run, and with so many countries, no single country's story can drive the result.",
        "The prediction? From the quantity equation, inflation equals money growth, plus the change in velocity, "
        "minus real growth. In the long run velocity is stable, so drop it. "
        "With real growth of three percent, inflation is money growth minus three: a line with slope one.",
        "And the dots hug the line. In this simulation, the correlation is zero point nine six. "
        "McCandless and Weber found zero point nine two to zero point nine six, depending on how money is measured.",
        "Why so tight? Remember the five countries from the correlation clip: money growth from one to nine, "
        "and a correlation of zero point nine. Now add a sixth country, far out: money growth forty one percent, inflation forty.",
        "With six countries, the averages move to eleven and ten. Country six is thirty above both, "
        "so its rectangle is thirty times thirty: nine hundred. The other five sit below both averages, "
        "so their products are positive: ninety, fifty six, forty eight, twenty, and two.",
        "Add them up: one thousand one hundred sixteen. The squares add up to one thousand one hundred twenty, for each variable. "
        "So the correlation is eleven sixteen over eleven twenty: zero point nine nine six. Country six alone gives nine hundred of it.",
        "That's the lesson. Money growth differs by tens of points across countries; "
        "the other factors move inflation by only a few. So the correlation is close to one.",
        "Your turn. Keep only the countries with money growth below ten percent. "
        "What happens to the correlation? Think for three seconds.",
        "It falls to zero point five, with thirty five countries left. Zoom in: money growth now runs only from three to ten percent, "
        "and the other factors are just as big. Haldane found the same in real data: "
        "much less than one among low inflation countries.",
        "Tempting: below ten percent, money stops mattering? No. Here every country follows the same rule, "
        "by construction, and the line still runs through the cloud. "
        "What changed is the spread of money growth, not the effect of money.",
        "Now you can read McCandless and Weber's result: a long run fact, made tight by big differences "
        "in money growth, and much weaker among low inflation countries. Next: one country, year by year.",
    ]

    MU6 = [1, 3, 5, 7, 9, 41]
    PI6 = [1, 3, 2, 5, 9, 40]

    def vanish(self, *ms):
        cps = [m.copy() for m in ms]
        self.remove(*[f for m in ms for f in m.get_family()])
        self.add(*cps)
        return [FadeOut(c) for c in cps]

    def scatter_axes(self, xr, yr, xt, yt):
        """Axes with the x-axis at the bottom: y is plotted as π − yr[0]; returns (axes group, p2(μ, π))."""
        ax = Axes(x_range=[xr[0], xr[1], xr[2]], y_range=[0, yr[1] - yr[0], yr[2]], x_length=6.2, y_length=4.3, tips=False,
                  axis_config={"color": SOFT, "stroke_width": 2}).move_to(RIGHT * 3.55 + DOWN * 0.7)

        def p2(m, p):
            return ax.c2p(m, p - yr[0])
        xl = VGroup(*[MathTex(f"{v:g}", font_size=24, color=SOFT).next_to(ax.c2p(v, 0), DOWN, buff=0.12) for v in xt])
        yl = VGroup(*[MathTex(f"{v:g}", font_size=24, color=SOFT).next_to(p2(xr[0], v), LEFT, buff=0.12) for v in yt])
        zero = DashedLine(p2(xr[0], 0), p2(xr[1], 0), color=SOFT, stroke_width=1.5, dash_length=0.08).set_opacity(0.6)
        xn = T("money growth μ (%, average)", 20, SOFT).next_to(xl, DOWN, buff=0.12)
        yn = T("inflation π (%, average)", 20, SOFT).rotate(PI / 2).next_to(yl, LEFT, buff=0.15)
        return VGroup(ax, xl, yl, zero, xn, yn), p2

    def construct(self):
        self.begin()
        G, R = OK, BAD
        data = mw_countries()
        rho_all = corr([m for m, _ in data], [p for _, p in data])
        low = [(m, p) for m, p in data if m < 10]
        rho_low = corr([m for m, _ in low], [p for _, p in low])
        assert abs(rho_all - 0.9626) < 1e-3 and len(low) == 35 and abs(rho_low - 0.4962) < 1e-3
        LX = -3.75   # centre of the left panel

        # ---- 1. puzzle ----
        head = VGroup(T("McCandless and Weber (1995)", 30, SOFT),
                      T("110 countries · 30 years", 40),
                      M(r"\rho = 0.92 \text{ to } 0.96", size=64, color=OK)).arrange(DOWN, buff=0.35).move_to(UP * 0.2)
        q1 = T("Keep only the countries with low money growth: still that high?", 30, WARM).next_to(head, DOWN, buff=0.6)
        self.play(*self.step(1), FadeIn(head[0]), run_time=0.6)
        self.until("hundred"); self.play(FadeIn(head[1]), run_time=0.4); self.point(head[1])
        self.until("correlation"); self.play(FadeIn(head[2]), run_time=0.4); self.point(head[2], color=OK)
        self.until("puzzle"); self.unpoint(); self.play(FadeIn(q1), run_time=0.5)
        self.hold()

        # ---- 2. one country: money ----
        self.play(*self.step(2), FadeOut(head), FadeOut(q1), run_time=0.4)
        rs = np.random.default_rng(3)
        g30 = 5 + rs.normal(0, 2.6, 30)
        g30 = np.clip(g30, 0.3, None)
        g30 = g30 - g30.mean() + 5
        assert abs(g30.sum() - 150) < 1e-9
        sp = Axes(x_range=[0, 30, 10], y_range=[0, 15, 5], x_length=4.7, y_length=2.1, tips=False,
                  axis_config={"color": SOFT, "stroke_width": 2}).move_to(LEFT * 4.3 + UP * 0.6)
        spx = VGroup(*[MathTex(str(v), font_size=22, color=SOFT).next_to(sp.c2p(v, 0), DOWN, buff=0.1) for v in (0, 10, 20, 30)])
        spy = VGroup(*[MathTex(str(v), font_size=22, color=SOFT).next_to(sp.c2p(0, v), LEFT, buff=0.1) for v in (0, 5, 10)])
        spn = T("one country: money growth each year (%)", 20, SOFT).next_to(sp, UP, buff=0.2)
        spt = T("year", 18, SOFT).next_to(spx, RIGHT, buff=0.2)
        path = VMobject(color=ACCENT, stroke_width=3).set_points_as_corners([sp.c2p(i + 1, g) for i, g in enumerate(g30)])
        avg = DashedLine(sp.c2p(0, 5), sp.c2p(30, 5), color=WARM, stroke_width=3)
        avgl = T("average 5%", 18, WARM).next_to(sp.c2p(30, 5), RIGHT, buff=0.08)
        stock = M(r"M:\ 100 \ \to\ 448.2 \text{ in 30 years}", size=34).move_to(LEFT * 3.9 + DOWN * 1.05)
        f1 = M(r"\bar\mu", "=", r"\frac{100\,(\ln M_{30} - \ln M_0)}{30}", size=36).move_to(LEFT * 3.9 + DOWN * 2.15)
        f2 = M(r"\bar\mu", "=", r"\frac{100 \ln(448.2/100)}{30}", size=36).move_to(f1)
        f3 = M(r"\bar\mu", "=", r"\frac{150}{30}", "=", r"5\%", size=36, color=INK).move_to(f1)
        f3[-1].set_color(WARM)
        self.until("dot"); self.play(Create(sp), FadeIn(spx), FadeIn(spy), FadeIn(spn), FadeIn(spt), run_time=0.6)
        self.until("jumps"); self.play(Create(path), run_time=1.6)
        self.until("stock"); self.play(FadeIn(stock), run_time=0.4); self.point(stock)
        self.until("logs"); self.unpoint(); self.play(FadeIn(f1), run_time=0.4); self.point(f1[2])
        self.until("ratio"); self.play(TransformMatchingTex(f1, f2), run_time=0.7); self.point(f2[2])
        self.until("five"); self.play(TransformMatchingTex(f2, f3), run_time=0.7); self.point(f3[-1])
        self.play(Create(avg), FadeIn(avgl), run_time=0.5)
        self.hold()

        # ---- 3. prices; one dot ----
        self.play(*self.step(3), run_time=0.3)
        fp = M(r"\bar\pi", "=", r"\frac{100 \ln(182.2/100)}{30}", "=", r"\frac{60}{30}", "=", r"2\%", size=34).move_to(LEFT * 3.6 + DOWN * 3.1)
        fp[-1].set_color(WARM)
        self.until("prices"); self.play(FadeIn(fp), run_time=0.5)
        self.until("percent"); self.point(fp[-1])
        big, p2 = self.scatter_axes((0, 65, 10), (-10, 65, 10), (0, 10, 20, 30, 40, 50, 60), (-10, 0, 10, 20, 30, 40, 50, 60))
        one = Dot(p2(5, 2), color=WARM, radius=0.09)
        onel = M(r"(5,\ 2)", size=30, color=WARM).next_to(one, UR, buff=0.08)
        self.until("dot"); self.play(FadeIn(big), run_time=0.6)
        self.play(FadeIn(one, scale=2), FadeIn(onel), run_time=0.5); self.point(VGroup(one, onel))
        self.until("Thirty"); self.point(path)
        self.until("squeezed"); self.point(VGroup(one, onel))
        self.hold()

        # ---- 4. 110 countries ----
        self.unpoint()
        self.play(*self.step(4), FadeOut(VGroup(sp, spx, spy, spn, spt, path, avg, avgl, stock, f3, fp)), FadeOut(onel), run_time=0.5)
        dots = VGroup(*[Dot(p2(m, p), color=ACCENT, radius=0.055).set_opacity(0.85) for m, p in data])
        simt = T("simulated, not their data", 22, SOFT).move_to([LX, 1.1, 0])
        self.until("hundred")
        self.play(FadeOut(one), LaggedStart(*[FadeIn(d, scale=1.5) for d in dots], lag_ratio=0.02), run_time=2.0)
        self.until("simulated"); self.play(FadeIn(simt), run_time=0.3); self.point(simt)
        why = VGroup(T("long averages: the short run washes out", 24),
                     T("110 countries: no single country's story", 24)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([LX, -0.3, 0])
        self.until("averages"); self.play(FadeIn(why[0]), run_time=0.4); self.point(why[0])
        self.until("many"); self.play(FadeIn(why[1]), run_time=0.4); self.point(why[1])
        self.hold()

        # ---- 5. the prediction ----
        self.unpoint()
        self.play(*self.step(5), FadeOut(why), run_time=0.4)
        e1 = M(r"\pi", "=", r"\mu", r"+ \Delta\ln V", r"- g", size=46)
        rule = self.card("from the MV = PY clip (growth rates)", e1)
        rule.move_to([LX, -0.6, 0])
        self.until("quantity"); self.play(FadeIn(rule), run_time=0.5); self.point(e1)
        self.until("velocity", 1); self.point(e1[3])
        e2 = M(r"\pi", "=", r"\mu", r"- g", size=46).move_to(e1)
        self.until("stable"); self.play(TransformMatchingTex(e1, e2), run_time=0.7); self.point(e2)
        e3 = M(r"\pi", "=", r"\mu", r"- 3", size=46, color=WARM).move_to(e1)
        self.until("three"); self.play(TransformMatchingTex(e2, e3), run_time=0.7); self.point(e3)
        line = DashedLine(p2(0, -3), p2(65, 62), color=WARM, stroke_width=4)
        linel = M(r"\pi = \mu - 3", size=30, color=WARM).move_to(p2(52, 30))
        self.until("line", 1); self.play(Create(line), FadeIn(linel), run_time=0.8); self.point(linel)
        self.hold()

        # ---- 6. the result ----
        self.play(*self.step(6), run_time=0.3)
        self.until("hug"); self.point(VGroup(dots, line))
        r1 = M(r"\rho = 0.96", r"\text{ (simulated)}", size=40, color=OK).move_to([LX, -2.25, 0])
        r1[1].set_color(SOFT).scale(0.7, about_edge=LEFT)
        self.until("simulation"); self.play(FadeIn(r1), run_time=0.4); self.point(r1[0], color=OK)
        r2 = M(r"\text{their data: } 0.92 \text{ to } 0.96", size=32, color=INK).next_to(r1, DOWN, buff=0.3)
        self.until("found"); self.play(FadeIn(r2), run_time=0.4); self.point(r2)
        self.hold()

        # ---- 7. six countries ----
        self.unpoint()
        cloud = VGroup(big, dots, line, linel)
        self.play(*self.step(7), *self.vanish(cloud), FadeOut(VGroup(rule, e3, simt, r1, r2)), run_time=0.5)
        rows = [["i", r"\mu", r"\pi", r"\mu-\bar\mu", r"\pi-\bar\pi", r"\text{prod.}", r"(\mu-\bar\mu)^2", r"(\pi-\bar\pi)^2"]]
        for i in range(6):
            rows.append([str(i + 1), str(self.MU6[i]), str(self.PI6[i]), "", "", "", "", ""])
        rows.append([r"\Sigma", "66", "60", "", "", "", "", ""])
        tb = Table(rows, widths=[0.6, 0.85, 0.85, 1.3, 1.3, 1.1, 1.55, 1.55], row_h=0.5, size=30, head_size=26)
        tb.shift(UP * (1.75 - tb.cells[0][0].get_y()) + RIGHT * (-6.9 + tb.get_width() / 2 - tb.get_x()))
        for c in range(3, 8):
            tb.cells[0][c].set_opacity(0)
        tb.row(6).set_opacity(0)
        tb.row(7).set_opacity(0)
        x0 = tb.cells[0][0].get_x() - tb.widths[0] / 2
        x6 = x0 + sum(tb.widths[:6])
        rule6 = Line([x0, tb.rule.get_y(), 0], [x6, tb.rule.get_y(), 0], color=SOFT, stroke_width=2)
        tb.rule.set_opacity(0)
        tb.add(rule6)
        fb = T("from the correlation clip:", 20, SOFT)
        r09 = M(r"\rho = 0.9 \text{ (countries 1 to 5)}", size=28, color=OK)
        fbg = VGroup(fb, r09).arrange(RIGHT, buff=0.2).next_to(tb.cells[6][0], DOWN, buff=1.15).align_to(tb, LEFT)
        sx, sy = Axes(x_range=[0, 45, 10], y_range=[0, 45, 10], x_length=4.6, y_length=4.1, tips=False,
                      axis_config={"color": SOFT, "stroke_width": 2}).move_to(RIGHT * 4.1 + DOWN * 0.55), None
        sxl = VGroup(*[MathTex(str(v), font_size=22, color=SOFT).next_to(sx.c2p(v, 0), DOWN, buff=0.1) for v in (0, 10, 20, 30, 40)])
        syl = VGroup(*[MathTex(str(v), font_size=22, color=SOFT).next_to(sx.c2p(0, v), LEFT, buff=0.1) for v in (0, 10, 20, 30, 40)])
        sxn = T("money growth μ (%)", 20, SOFT).next_to(sxl, DOWN, buff=0.12)
        syn = T("inflation π (%)", 20, SOFT).rotate(PI / 2).next_to(syl, LEFT, buff=0.15)
        small = VGroup(sx, sxl, syl, sxn, syn)
        sd = VGroup(*[Dot(sx.c2p(m, p), color=ACCENT, radius=0.07) for m, p in zip(self.MU6, self.PI6)])
        tag6 = VGroup(Circle(radius=0.16, color=SOFT, stroke_width=2), T("6", 16, INK)).arrange(ORIGIN)
        tag6.move_to(sd[5].get_center() + np.array([0.3, 0.24, 0]))
        five = VGroup(*[c for r in range(1, 6) for c in tb.row(r)])
        six = tb.row(6)
        five3 = VGroup(*[tb.cells[r][c] for r in range(1, 6) for c in range(3)])  # box only the visible columns
        six3 = VGroup(*[tb.cells[6][c] for c in range(3)])
        self.until("Remember"); self.play(FadeIn(tb.row(0)[:3]), FadeIn(five), FadeIn(rule6), FadeIn(fbg), run_time=0.6)
        self.play(FadeIn(small), FadeIn(sd[:5]), run_time=0.5); self.point(five3)
        self.until("zero"); self.point(r09, color=OK)
        self.until("sixth"); self.play(six.animate.set_opacity(1), run_time=0.4); self.point(six3)
        self.play(FadeIn(sd[5], scale=1.8), FadeIn(tag6), run_time=0.4)
        self.until("forty", 1); self.point(tb.cells[6][1])
        self.until("inflation"); self.point(tb.cells[6][2])
        self.hold()

        # ---- 8. averages, deviations, products ----
        self.play(*self.step(8), FadeOut(fbg), run_time=0.3)
        tb.row(7)[:3].set_opacity(0)
        mbar = DashedLine(sx.c2p(11, 0), sx.c2p(11, 45), color=SOFT, stroke_width=3)
        pbar = DashedLine(sx.c2p(0, 10), sx.c2p(45, 10), color=SOFT, stroke_width=3)
        ml = M(r"\bar\mu = 11", size=24, color=WARM).next_to(sx.c2p(11, 45), RIGHT, buff=0.1)
        pl = M(r"\bar\pi = 10", size=24, color=WARM).next_to(sx.c2p(45, 10), UP, buff=0.18).align_to(sx.c2p(45, 10), RIGHT)
        self.until("averages")
        self.play(tb.row(7)[:3].animate.set_opacity(1), run_time=0.3)
        self.play(Create(mbar), Create(pbar), FadeIn(ml), FadeIn(pl), run_time=0.6)
        self.until("eleven"); self.point(ml)
        self.until("ten"); self.point(pl)
        dm = [m - 11 for m in self.MU6]
        dp = [p - 10 for p in self.PI6]
        pr = [a * b for a, b in zip(dm, dp)]
        fmt = lambda v: ("-" if v < 0 else "") + f"{abs(v):g}"
        dmc = [tb.make(i + 1, 3, fmt(dm[i])) for i in range(6)]
        dpc = [tb.make(i + 1, 4, fmt(dp[i])) for i in range(6)]
        prc = [tb.make(i + 1, 5, fmt(pr[i]), G) for i in range(6)]
        self.until("thirty", 1)
        self.play(tb.cells[0][3].animate.set_opacity(1), tb.cells[0][4].animate.set_opacity(1),
                  FadeIn(VGroup(*dmc)), FadeIn(VGroup(*dpc)), run_time=0.5)
        for i in range(6):
            tb.put(i + 1, 3, dmc[i]); tb.put(i + 1, 4, dpc[i])
        self.point(VGroup(dmc[5], dpc[5]))

        def rect(m, p):
            a, b = sx.c2p(11, 10), sx.c2p(m, p)
            return Polygon([a[0], a[1], 0], [b[0], a[1], 0], [b[0], b[1], 0], [a[0], b[1], 0],
                           color=G, stroke_width=2, fill_color=G, fill_opacity=0.22)
        rects = [rect(m, p) for m, p in zip(self.MU6, self.PI6)]
        self.until("rectangle"); self.play(FadeIn(rects[5]), run_time=0.5); self.point(rects[5], color=G)
        self.until("nine"); self.play(tb.cells[0][5].animate.set_opacity(1), FadeIn(prc[5]), run_time=0.4)
        tb.put(6, 5, prc[5]); self.point(prc[5], color=G)
        self.until("other"); self.play(FadeIn(VGroup(*rects[:5])), run_time=0.5); self.point(VGroup(*rects[:5]), color=G, buff=0.06)
        self.until("ninety")
        self.play(LaggedStart(*[FadeIn(prc[i]) for i in range(5)], lag_ratio=0.35), run_time=1.6)
        for i in range(5):
            tb.put(i + 1, 5, prc[i])
        self.point(VGroup(*prc[:5]), color=G)
        self.hold()

        # ---- 9. sums and ρ ----
        self.play(*self.step(9), run_time=0.3)
        s1116 = tb.make(7, 5, "1116", WARM)
        self.until("Add"); self.play(FadeIn(s1116), run_time=0.4); tb.put(7, 5, s1116); self.point(s1116)
        self.play(*self.vanish(small, sd, tag6, mbar, pbar, ml, pl, *rects), run_time=0.4)
        self.unpoint()
        self.play(tb.animate.shift(RIGHT * (0 - tb.get_x())), run_time=0.6)
        self.play(tb.rule.animate.set_opacity(1), rule6.animate.set_opacity(0), run_time=0.2)
        sqm = [tb.make(i + 1, 6, f"{dm[i] ** 2:g}") for i in range(6)]
        sqp = [tb.make(i + 1, 7, f"{dp[i] ** 2:g}") for i in range(6)]
        self.until("squares")
        self.play(tb.cells[0][6].animate.set_opacity(1), tb.cells[0][7].animate.set_opacity(1),
                  FadeIn(VGroup(*sqm)), FadeIn(VGroup(*sqp)), run_time=0.5)
        for i in range(6):
            tb.put(i + 1, 6, sqm[i]); tb.put(i + 1, 7, sqp[i])
        sa, sb = tb.make(7, 6, "1120", WARM), tb.make(7, 7, "1120", WARM)
        self.play(FadeIn(sa), FadeIn(sb), run_time=0.3); tb.put(7, 6, sa); tb.put(7, 7, sb)
        self.point(VGroup(sa, sb))
        calc = M(r"\rho = \frac{1116}{\sqrt{1120 \times 1120}} = \frac{1116}{1120} = 0.996", size=40, color=OK).move_to(DOWN * 2.85)
        self.until("correlation"); self.play(FadeIn(calc), run_time=0.5); self.point(calc, color=OK)
        share = M(r"\text{country 6: } 900 \text{ of } 1116", size=30, color=WARM).next_to(calc, DOWN, buff=0.2)
        self.until("alone"); self.play(FadeIn(share), run_time=0.3); self.point(tb.cells[6][5], color=G)
        self.hold()

        # ---- 10. the lesson, on the 110 countries ----
        self.unpoint()
        self.play(*self.step(10), *self.vanish(tb, s1116, sa, sb), FadeOut(calc), FadeOut(share), run_time=0.5)
        self.play(FadeIn(cloud), run_time=0.6)
        rr = M(r"\rho = 0.96", r"\text{ (simulated)}", size=40, color=OK).move_to([LX, 0.9, 0])
        rr[1].set_color(SOFT).scale(0.7, about_edge=LEFT)
        self.play(FadeIn(rr), run_time=0.3)
        span = DoubleArrow(p2(3, -7), p2(62, -7), color=WARM, buff=0, stroke_width=4, tip_length=0.18)
        spant = T("money growth: about 3% to 62%", 24, WARM).move_to([LX, -0.4, 0])
        nb = DoubleArrow(p2(52, 43), p2(52, 55), color=WARM, buff=0, stroke_width=4, tip_length=0.15).shift(RIGHT * 0.25)
        nbt = T("other factors: a few points", 24, WARM).move_to([LX, -1.2, 0])
        self.until("tens"); self.play(GrowFromCenter(span), FadeIn(spant), run_time=0.5)
        self.until("few"); self.play(GrowFromCenter(nb), FadeIn(nbt), run_time=0.5)
        self.until("close"); self.point(rr[0], color=OK)
        self.hold()

        # ---- 11. pause and predict ----
        self.unpoint()
        self.play(*self.step(11), FadeOut(VGroup(span, spant, nb, nbt)), run_time=0.4)
        shade = Polygon(p2(0, -10), p2(10, -10), p2(10, 65), p2(0, 65), stroke_width=0, fill_color=WARM, fill_opacity=0.14)
        shl = T("μ < 10%", 24, WARM).next_to(p2(10, 60), RIGHT, buff=0.1)
        self.until("below"); self.play(FadeIn(shade), FadeIn(shl), run_time=0.5)
        q = M(r"\rho = \ ?", size=44, color=WARM).move_to([LX, -0.6, 0])
        self.until("What"); self.play(Transform(rr, M(r"\text{all 110: } \rho = 0.96", size=36, color=OK).move_to(rr)), FadeIn(q), run_time=0.4)
        self.hold(-0.3)
        self.countdown(3, where=[LX, -2.2, 0])

        # ---- 12. answer: zoom in ----
        self.play(*self.step(12), run_time=0.3)
        ans = M(r"\mu < 10\%: \ \rho = 0.50", size=44, color=OK).move_to(q)
        self.until("falls"); self.play(Transform(q, ans), run_time=0.4); self.point(q, color=OK)
        n35 = T("35 of the 110 countries", 24, SOFT).next_to(ans, DOWN, buff=0.25)
        self.until("thirty"); self.play(FadeIn(n35), run_time=0.3)
        zoom, z2 = self.scatter_axes((0, 10, 2), (-10, 16, 5), (0, 2, 4, 6, 8, 10), (-10, -5, 0, 5, 10, 15))
        keep_idx = [i for i, (m, _) in enumerate(data) if m < 10]
        gone = VGroup(*[dots[i] for i in range(110) if i not in keep_idx])
        moved = [dots[i].animate.move_to(z2(*data[i])) for i in keep_idx]
        self.until("Zoom"); self.unpoint()
        self.play(FadeOut(gone), FadeOut(line), FadeOut(linel), FadeOut(shade), FadeOut(shl), run_time=0.4)
        self.play(ReplacementTransform(big, zoom), *moved, run_time=1.2)
        hal = VGroup(T("Haldane (1997), real data:", 22, SOFT),
                     T("“much less than 1 among", 24), T("low-inflation countries”", 24)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        hal.move_to([LX, -2.45, 0])
        self.until("Haldane"); self.play(FadeIn(hal), run_time=0.4); self.point(hal)
        self.hold()

        # ---- 13. wrong answer: money stops mattering? ----
        self.unpoint()
        self.play(*self.step(13), FadeOut(hal), FadeOut(n35), run_time=0.3)
        claim = T("“below 10%, money stops mattering”", 22, INK).move_to([LX + 0.2, -1.7, 0])
        self.until("Tempting"); self.play(FadeIn(claim), run_time=0.4)
        cross = T("✗", 44, BAD).next_to(claim, LEFT, buff=0.2)
        self.until("No"); self.play(FadeIn(cross, scale=1.4), claim.animate.set_color(SOFT), run_time=0.3)
        zl = DashedLine(z2(0, -3), z2(10, 7), color=WARM, stroke_width=4)
        zll = M(r"\pi = \mu - 3", size=30, color=WARM).move_to(z2(8.6, 1.2))
        self.until("line"); self.play(Create(zl), FadeIn(zll), run_time=0.7); self.point(zll)
        sp2 = DoubleArrow(z2(2.8, -9), z2(10, -9), color=WARM, buff=0, stroke_width=4, tip_length=0.18)
        self.until("spread"); self.unpoint(); self.play(GrowFromCenter(sp2), run_time=0.4)
        self.hold()

        # ---- 14. payoff ----
        self.play(*self.step(14), *self.clear_but(), run_time=0.5)
        pay = VGroup(T("Now you can read McCandless and Weber's 0.92–0.96:", 32),
                     T("a long-run fact across countries, made tight by big", 32),
                     T("differences in money growth; much weaker at low inflation.", 32)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        nxt = T("Next: one country, year by year.", 28, SOFT)
        end = VGroup(pay, nxt).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        end.scale_to_fit_width(min(end.width, 12.5)).move_to(DOWN * 0.4)
        self.play(FadeIn(pay, shift=UP * 0.1), run_time=0.6)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)


def js_rng(seed):
    """site/js/helpers.js rng(seed) + randn, ported exactly (as in mw_countries). Returns (u, z)."""
    import math

    def s32(x):
        x &= 0xffffffff
        return x - (1 << 32) if x >= 1 << 31 else x

    def imul(x, y):
        return s32((x & 0xffffffff) * (y & 0xffffffff))

    st = [s32(seed)]

    def u():
        st[0] = s32(st[0] + 0x6d2b79f5)
        a = st[0]
        t = imul(a ^ ((a & 0xffffffff) >> 15), 1 | a)
        t = s32(s32(t + imul(t ^ ((t & 0xffffffff) >> 7), 61 | t)) ^ t)
        return ((t ^ ((t & 0xffffffff) >> 14)) & 0xffffffff) / 4294967296

    def z():
        a, b = max(u(), 1e-12), u()
        return math.sqrt(-2 * math.log(a)) * math.cos(2 * math.pi * b)
    return u, z


def money_sim(seed=5, sdS=2.0, n=224):
    """site/js/helpers.js moneySim, ported: μ = 6 + s + v, ΔlnV = −v + e, g = 3 + w, π = μ + ΔlnV − g (annual rates, %)."""
    import math
    _, z = js_rng(seed)
    rho, burn, s, eta_prev, mu, pi = 0.97, 100, 0.0, 0.0, [], []
    for t in range(n + burn):
        s = rho * s + sdS * math.sqrt(1 - rho * rho) * z()
        eta = z()
        v = 3 * (eta - eta_prev)
        eta_prev = eta
        e, w = 2 * z(), 3 * z()
        m, dv, g = 6 + s + v, -v + e, 3 + w
        if t >= burn:
            mu.append(m)
            pi.append(m + dv - g)
    return mu, pi


def moving_avg(xs, k):
    h = (k - 1) // 2
    return [None if t - h < 0 or t + h >= len(xs) else sum(xs[t - h:t + h + 1]) / k for t in range(len(xs))]


def panel(xr, yr, xt, yt, xlab, ylab, center, w=5.6, h=4.0):
    """Axes for a right-hand panel; returns (group, c2p)."""
    ax = Axes(x_range=[0, xr[1] - xr[0], 1], y_range=[0, yr[1] - yr[0], 1], x_length=w, y_length=h, tips=False,
              axis_config={"color": SOFT, "stroke_width": 2, "include_ticks": False}).move_to(center)

    def c2p(x, y):   # axes meet at the bottom-left corner, whatever the ranges
        return ax.c2p(x - xr[0], y - yr[0])
    xl = VGroup(*[MathTex(f"{v:g}", font_size=24, color=SOFT).next_to(c2p(v, yr[0]), DOWN, buff=0.12) for v in xt])
    yl = VGroup(*[MathTex(f"{v:g}", font_size=24, color=SOFT).next_to(c2p(xr[0], v), LEFT, buff=0.12) for v in yt])
    grid = VGroup(*[DashedLine(c2p(xr[0], v), c2p(xr[1], v), color=SOFT, stroke_width=1, dash_length=0.06).set_opacity(0.35)
                    for v in yt if v != yr[0]])
    xn = T(xlab, 20, SOFT).next_to(xl, DOWN, buff=0.12)
    yn = T(ylab, 20, SOFT).rotate(PI / 2).next_to(yl, LEFT, buff=0.15)
    return VGroup(ax, grid, xl, yl, xn, yn), c2p


class Filtering(Lesson):
    """C6 (note §8, lab lesson 8 Watch screen, lecture 1.1 clip 7). Seven illustrative quarters (annual rates, %):
    μ = 9, 2, 7, 12, 5, 10, 15 = trend 5..11 + blip (+4, −4, 0 repeating); ΔlnV = −blip; g = 3, 1, 5 repeating; π = μ + ΔlnV − g
    = 2, 5, 2, 5, 8, 5, 8; raw ρ = 0.19. Centred 3-quarter moving average: μ̃ = 6..10, π̃ = 3..7, π̃ = μ̃ − 3, ρ = 1;
    filtered ΔlnV = 0, g = 3. Flat test: π = 5, 7, 3, … → π̃ = 5. Simulated 224 quarters (note fig-filter-sim, moneySim(5, 2)):
    window 1: ρ = 0.23, window 17: 0.83 (208 quarters). Walsh Fig. 1.1: 0.21 raw, 0.66 HP-filtered (weight 16,000), line π = μ − 3.02.
    The lab asks μ̃₄ = 8 on a screen before its Watch screen (as in C5)."""
    TITLE = "Short run versus long run: filtering"
    REF = "1.1 c7"
    STEPS = [
        "Puzzle: across countries ρ = 0.92–0.96; US quarterly only 0.21. Why?",
        "Seven quarters (illustrative): money growth at an annual rate.",
        "Plot each quarter as a dot: ρ = 0.19.",
        "Every quarter obeys π = μ + Δln V − g: velocity and growth swing.",
        "Money growth = a smooth path + a blip: 9 = 5 + 4.",
        "The filter: average each quarter with its two neighbours.",
        "The blips cancel: the filtered column is the smooth path.",
        "Pause: filter inflation too. Where do the filtered dots land?",
        "Filtered: inflation = money growth − 3 in every quarter; ρ = 1.",
        "Why − 3? The filter averages every term: velocity → 0, growth → 3.",
        "Tempting: did the filter create the link? Test it.",
        "Real data: wider windows (0.23 → 0.83); Walsh's HP filter: 0.21 → 0.66.",
        "Now you can explain 0.21 and 0.66: short-run noise, long-run link.",
    ]
    SAY = [
        "Across a hundred and ten countries, the correlation between money growth and inflation is zero point nine two to "
        "zero point nine six. But follow one country, the United States, quarter by quarter, from nineteen sixty to twenty fifteen, "
        "and Walsh finds only zero point two one. Did the quantity theory fail?",
        "Take seven quarters of a made up economy. Money growth, at an annual rate, which means the quarter's growth times four: "
        "nine, two, seven, twelve, five, ten, fifteen. It jumps around.",
        "Inflation: two, five, two, five, eight, five, eight. Now plot each quarter as a dot. The dots barely line up. "
        "The correlation is zero point one nine, about what Walsh found.",
        "Why so weak? Every quarter obeys the identity: inflation equals money growth, plus the change in velocity, minus real growth. "
        "In quarter one, money jumps to nine, but people just hold it, so velocity falls by four. Prices are sticky in the short run. "
        "And real growth swings: three, one, five.",
        "Look closer at money growth. It is a smooth path, five, six, seven, rising by one each quarter, plus a blip: "
        "plus four, minus four, zero, again and again. Nine is five plus four.",
        "A filter keeps the smooth path. The simplest is a moving average: replace each quarter by the average of itself "
        "and its two neighbours. For quarter two: nine plus two plus seven, over three, is six.",
        "Why six? The path averages to its middle value, six, and the blips, plus four, minus four and zero, add up to zero. "
        "Do it for every quarter: six, seven, eight, nine, ten. That is the smooth path. "
        "The first and last quarters have no neighbour on one side, so they drop out.",
        "Your turn. Filter inflation the same way, and plot the filtered dots. Where will they land? Think for three seconds.",
        "Filtered inflation is three, four, five, six, seven. Every filtered dot sits on the line: inflation equals money growth "
        "minus three. The correlation jumps from zero point one nine to one.",
        "Why minus three? The filter averages every term of the identity. The changes in velocity, minus four, plus four, zero, "
        "average to zero. Real growth, three, one, five, averages to three. So the filtered data follow the long run quantity theory.",
        "Tempting: did the filter create the link? Test it. Give inflation no rising path, just the swings: five, seven, three, "
        "again and again. Filtered, it is five in every quarter: a flat line. No link in, no link out. "
        "The filter only removes what was hiding the link.",
        "Real data are noisier, so you average over more quarters. In two hundred and twenty four simulated quarters, "
        "a seventeen quarter window lifts the correlation from zero point two three to zero point eight three. "
        "Walsh used a smoother filter, the HP filter: zero point two one became zero point six six, "
        "close to the line with slope one, shifted down by three point zero two.",
        "Now you can solve the puzzle: quarter by quarter, velocity and real growth hide the link; "
        "filtered, the long run, one for one link appears. Next: after nineteen eighty four, even the filtered link disappears. Why?",
    ]

    MU = [9, 2, 7, 12, 5, 10, 15]
    PI = [2, 5, 2, 5, 8, 5, 8]
    DV = [-4, 4, 0, -4, 4, 0, -4]
    G = [3, 1, 5, 3, 1, 5, 3]
    TR = [5, 6, 7, 8, 9, 10, 11]
    BL = [4, -4, 0, 4, -4, 0, 4]
    FLAT = [5, 7, 3, 5, 7, 3, 5]

    def vanish(self, *ms):
        cps = [m.copy() for m in ms]
        self.remove(*[f for m in ms for f in m.get_family()])
        self.add(*cps)
        return [FadeOut(c) for c in cps]

    def construct(self):
        self.begin()
        MU, PI, DV, G, TR, BL = self.MU, self.PI, self.DV, self.G, self.TR, self.BL
        assert all(p == m + d - g for m, p, d, g in zip(MU, PI, DV, G))
        assert all(m == t + b for m, t, b in zip(MU, TR, BL))
        r_raw = corr(MU, PI)
        assert abs(r_raw - 0.1876) < 1e-3
        fmu = [sum(MU[i - 1:i + 2]) / 3 for i in range(1, 6)]
        fpi = [sum(PI[i - 1:i + 2]) / 3 for i in range(1, 6)]
        assert fmu == [6, 7, 8, 9, 10] and fpi == [3, 4, 5, 6, 7]
        smu, spi = money_sim(5, 2.0)
        a17, b17 = moving_avg(smu, 17), moving_avg(spi, 17)
        idx17 = [t for t in range(224) if a17[t] is not None]
        r1, r17 = corr(smu, spi), corr([a17[t] for t in idx17], [b17[t] for t in idx17])
        assert abs(r1 - 0.229) < 1e-3 and abs(r17 - 0.830) < 1e-3 and len(idx17) == 208
        fmt = lambda v: ("-" if v < 0 else ("+" if v > 0 else "")) + f"{abs(v):g}"
        RC = np.array([3.75, -0.55, 0])   # right panel centre

        # ---- 1. puzzle ----
        a = VGroup(T("across 110 countries (McCandless and Weber)", 26, SOFT), M(r"\rho = 0.92 \text{ to } 0.96", size=56, color=OK))
        b = VGroup(T("the US, quarter by quarter, 1960–2015 (Walsh)", 26, SOFT), M(r"\rho = 0.21", size=56, color=BAD))
        for g in (a, b):
            g.arrange(DOWN, buff=0.2)
        VGroup(a, b).arrange(DOWN, buff=0.6).move_to(UP * 0.15)
        q1 = T("Did the quantity theory fail?", 32, WARM).next_to(b, DOWN, buff=0.6)
        self.play(*self.step(1), run_time=0.6)
        self.until("hundred"); self.play(FadeIn(a), run_time=0.5); self.point(a[1], color=OK)
        self.until("United"); self.play(FadeIn(b[0]), run_time=0.4); self.point(b[0])
        self.until("Walsh"); self.play(FadeIn(b[1]), run_time=0.4); self.point(b[1], color=BAD)
        self.until("fail"); self.unpoint(); self.play(FadeIn(q1), run_time=0.4)
        self.hold()

        # ---- 2. seven quarters: money growth ----
        rows = [["t", r"\mu", r"\pi", "", "", r"\tilde\mu", r"\tilde\pi"]]
        for i in range(7):
            rows.append([str(i + 1), str(MU[i]), str(PI[i]), "", "", "", ""])
        rows.append(["", "", "", "", "", "", ""])   # row 8: the 3-quarter averages (step 10)
        tb = Table(rows, widths=[0.6, 0.85, 0.85, 1.15, 0.95, 0.85, 0.85], row_h=0.49, size=30, head_size=28)
        tb.shift(UP * (1.8 - tb.cells[0][0].get_y()) + RIGHT * (-6.85 + tb.get_width() / 2 - tb.get_x()))
        for c in (5, 6):
            tb.cells[0][c].set_opacity(0)
        tb.column(2).set_opacity(0)
        x0 = tb.cells[0][0].get_x() - tb.widths[0] / 2
        colx = lambda c: x0 + sum(tb.widths[:c]) + tb.widths[c] / 2
        ann = T("annual rate: the quarter's growth × 4", 22, SOFT).next_to(tb.cells[7][0], DOWN, buff=0.35).align_to(tb, LEFT)
        tp, tc = panel((0, 8), (0, 16), (1, 2, 3, 4, 5, 6, 7), (0, 4, 8, 12, 16), "quarter t", "money growth μ (%)", RC)
        mdots = VGroup(*[Dot(tc(i + 1, MU[i]), color=ACCENT, radius=0.08) for i in range(7)])
        mpath = VMobject(color=ACCENT, stroke_width=3).set_points_as_corners([tc(i + 1, MU[i]) for i in range(7)])
        self.play(*self.step(2), FadeOut(VGroup(a, b, q1)), run_time=0.4)
        self.until("seven"); self.play(FadeIn(tb.column(0)), FadeIn(tb.rule), FadeIn(tb.cells[0][1]), FadeIn(tp), run_time=0.6)
        self.until("times"); self.play(FadeIn(ann), run_time=0.4); self.point(ann)
        self.until("nine"); self.unpoint()
        self.play(LaggedStart(*[AnimationGroup(FadeIn(tb.cells[i + 1][1]), FadeIn(mdots[i], scale=1.5)) for i in range(7)],
                              lag_ratio=0.45), run_time=3.2)
        self.until("jumps"); self.play(Create(mpath), run_time=0.8); self.point(mpath)
        self.hold()

        # ---- 3. inflation; scatter; ρ = 0.19 ----
        self.unpoint()
        self.play(*self.step(3), run_time=0.3)
        self.until("Inflation")
        self.play(tb.cells[0][2].animate.set_opacity(1), run_time=0.2)
        self.play(LaggedStart(*[tb.cells[i + 1][2].animate.set_opacity(1) for i in range(7)], lag_ratio=0.45), run_time=3.0)
        sp, sc = panel((0, 16), (0, 10), (0, 4, 8, 12, 16), (0, 2, 4, 6, 8, 10), "money growth μ (%)", "inflation π (%)", RC)
        sdots = VGroup(*[Dot(sc(MU[i], PI[i]), color=ACCENT, radius=0.09) for i in range(7)])
        self.until("plot")
        self.play(FadeOut(VGroup(mdots, mpath)), ReplacementTransform(tp, sp), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(d, scale=1.6) for d in sdots], lag_ratio=0.15), run_time=1.0)
        self.until("barely"); self.point(sdots)
        rr = M(r"\rho = 0.19", size=40, color=BAD).move_to(RC + np.array([1.6, 2.15, 0]))
        self.until("correlation"); self.play(FadeIn(rr), run_time=0.4); self.point(rr, color=BAD, inputs=[tb.column(1, range(1, 8)), tb.column(2, range(1, 8))])
        self.hold()

        # ---- 4. the identity, row by row ----
        self.unpoint()
        self.play(*self.step(4), FadeOut(ann), run_time=0.3)
        idc = M(r"\pi", "=", r"\mu", r"+\Delta\ln V", r"-g", size=40)
        card = self.card("every quarter (the MV = PY clip)", idc).next_to(tb.cells[7][0], DOWN, buff=0.35).align_to(tb, LEFT)
        hA, hB = tb.make(0, 3, r"\Delta\ln V", SOFT, 30), tb.make(0, 4, "g", SOFT, 30)
        dvc = [tb.make(i + 1, 3, fmt(DV[i]) if DV[i] else "0") for i in range(7)]
        gc = [tb.make(i + 1, 4, str(G[i])) for i in range(7)]
        self.until("identity"); self.play(FadeIn(card), run_time=0.4); self.point(idc)
        self.play(FadeIn(hA), FadeIn(hB), FadeIn(VGroup(*dvc)), FadeIn(VGroup(*gc)), run_time=0.5)
        tb.put(0, 3, hA); tb.put(0, 4, hB)
        for i in range(7):
            tb.put(i + 1, 3, dvc[i]); tb.put(i + 1, 4, gc[i])
        self.until("quarter", 1); self.point(tb.row(1))
        self.until("nine"); self.point(tb.cells[1][1])
        self.until("velocity", 2); self.point(dvc[0])
        self.until("sticky"); self.point(tb.cells[1][2], inputs=[tb.cells[1][1], dvc[0], gc[0]])
        self.until("real", 2); self.point(VGroup(*gc[:3]))
        self.hold()

        # ---- 5. smooth path + blip ----
        self.unpoint()
        self.play(*self.step(5), FadeOut(card), run_time=0.3)
        tp2, tc2 = panel((0, 8), (0, 16), (1, 2, 3, 4, 5, 6, 7), (0, 4, 8, 12, 16), "quarter t", "money growth μ (%)", RC)
        mdots2 = VGroup(*[Dot(tc2(i + 1, MU[i]), color=ACCENT, radius=0.08) for i in range(7)])
        mpath2 = VMobject(color=ACCENT, stroke_width=3).set_points_as_corners([tc2(i + 1, MU[i]) for i in range(7)])
        self.play(*self.vanish(sdots, rr), ReplacementTransform(sp, tp2), run_time=0.6)
        self.play(FadeIn(mdots2), FadeIn(mpath2), run_time=0.4)
        hT, hBl = tb.make(0, 3, r"\text{path}", SOFT, 28), tb.make(0, 4, r"\text{blip}", SOFT, 28)
        trc = [tb.make(i + 1, 3, str(TR[i]), WARM) for i in range(7)]
        blc = [tb.make(i + 1, 4, fmt(BL[i]) if BL[i] else "0", ACCENT) for i in range(7)]
        trend = DashedLine(tc2(1, 5), tc2(7, 11), color=WARM, stroke_width=4)
        blips = VGroup(*[Arrow(tc2(i + 1, TR[i]), tc2(i + 1, MU[i]), buff=0, color=ACCENT, stroke_width=3,
                               max_tip_length_to_length_ratio=0.25) for i in range(7) if BL[i]])
        old = VGroup(tb.cells[0][3], tb.cells[0][4], *[tb.cells[i + 1][c] for i in range(7) for c in (3, 4)])
        self.until("smooth")
        self.play(FadeOut(old), FadeIn(hT), FadeIn(VGroup(*trc)), Create(trend), run_time=0.7)
        tb.put(0, 3, hT)
        for i in range(7):
            tb.put(i + 1, 3, trc[i])
        self.until("five", 1); self.point(VGroup(*trc[:3]))
        self.until("blip")
        self.play(FadeIn(hBl), FadeIn(VGroup(*blc)), GrowFromPoint(blips, trend.get_center()), run_time=0.6)
        tb.put(0, 4, hBl)
        for i in range(7):
            tb.put(i + 1, 4, blc[i])
        self.point(VGroup(*blc[:3]))
        eq = M("9", "=", "5", "+", "4", size=44).next_to(tb.cells[7][0], DOWN, buff=0.45).align_to(tb, LEFT).shift(RIGHT * 0.3)
        eq[0].set_color(INK); eq[2].set_color(WARM); eq[4].set_color(ACCENT)
        self.until("Nine"); self.play(FadeIn(eq), run_time=0.4); self.point(eq, inputs=[tb.cells[1][1], trc[0], blc[0]])
        self.hold()

        # ---- 6. the moving average ----
        self.unpoint()
        self.play(*self.step(6), FadeOut(eq), run_time=0.3)
        f1 = M(r"\tilde\mu_2", "=", r"\frac{\mu_1 + \mu_2 + \mu_3}{3}", size=40)
        fcard = self.card("moving average (centred, 3 quarters)", f1).next_to(tb.cells[7][0], DOWN, buff=0.35).align_to(tb, LEFT)
        self.until("moving"); self.play(FadeIn(fcard), tb.cells[0][5].animate.set_opacity(1), run_time=0.5); self.point(f1)
        self.until("neighbours"); self.point(VGroup(*[tb.cells[r][1] for r in (1, 2, 3)]))
        f2 = M(r"\tilde\mu_2", "=", r"\frac{9 + 2 + 7}{3}", size=40).move_to(f1, aligned_edge=LEFT)
        self.until("nine"); self.play(TransformMatchingTex(f1, f2), run_time=0.7)
        self.point(f2[2], inputs=[tb.cells[1][1], tb.cells[2][1], tb.cells[3][1]])
        f3 = M(r"\tilde\mu_2", "=", r"\frac{18}{3}", "=", "6", size=40).move_to(f2, aligned_edge=LEFT)
        f3[-1].set_color(WARM)
        m2 = tb.make(2, 5, "6", WARM)
        self.until("six"); self.play(TransformMatchingTex(f2, f3), FadeIn(m2), run_time=0.7); tb.put(2, 5, m2)
        self.point(m2, inputs=[tb.cells[1][1], tb.cells[2][1], tb.cells[3][1]])
        self.hold()

        # ---- 7. blips cancel; fill the column ----
        self.unpoint()
        self.play(*self.step(7), run_time=0.3)
        why = M(r"\frac{5+6+7}{3}", "+", r"\frac{4-4+0}{3}", "=", "6", "+", "0", size=38).move_to(f3, aligned_edge=LEFT)
        why[0].set_color(WARM); why[2].set_color(ACCENT)
        self.until("path"); self.play(TransformMatchingShapes(f3, why), run_time=0.8); self.point(why[0], inputs=[VGroup(*trc[:3])])
        self.until("blips"); self.point(why[2], inputs=[VGroup(*blc[:3])])
        mc = [tb.make(i + 1, 5, f"{fmu[i - 1]:g}", WARM) for i in range(2, 6)]
        fd = VGroup(*[Dot(tc2(i + 1, fmu[i - 1]), color=WARM, radius=0.1) for i in range(1, 6)])
        self.until("every")
        self.play(LaggedStart(*[FadeIn(c) for c in mc], lag_ratio=0.5), run_time=2.2)
        for i, c in zip(range(3, 7), mc):
            tb.put(i, 5, c)
        self.play(FadeIn(fd, scale=1.5), run_time=0.4)
        self.point(VGroup(*[tb.cells[r][5] for r in range(2, 7)]))
        self.until("smooth"); self.point(VGroup(trend, fd))
        dash1, dash7 = tb.make(1, 5, r"\text{--}", SOFT), tb.make(7, 5, r"\text{--}", SOFT)
        self.until("first"); self.play(FadeIn(dash1), FadeIn(dash7), run_time=0.3); tb.put(1, 5, dash1); tb.put(7, 5, dash7)
        self.point(VGroup(*tb.cells[1][:2], dash1))
        self.until("drop"); self.point(VGroup(*tb.cells[7][:2], dash7))
        self.hold()

        # ---- 8. pause and predict ----
        self.unpoint()
        self.play(*self.step(8), FadeOut(fcard), FadeOut(why), run_time=0.3)
        sp2, sc2 = panel((0, 16), (0, 10), (0, 4, 8, 12, 16), (0, 2, 4, 6, 8, 10), "money growth μ (%)", "inflation π (%)", RC)
        sdots2 = VGroup(*[Dot(sc2(MU[i], PI[i]), color=ACCENT, radius=0.09) for i in range(7)])
        self.play(*self.vanish(mdots2, mpath2, trend, blips, fd), ReplacementTransform(tp2, sp2), run_time=0.6)
        self.play(FadeIn(sdots2), tb.cells[0][6].animate.set_opacity(1), run_time=0.4)
        qq = M(r"(\tilde\mu, \tilde\pi) \ ?", size=40, color=WARM).move_to(RC + np.array([1.4, 2.1, 0]))
        self.until("Where"); self.play(FadeIn(qq), run_time=0.3)
        self.hold(-0.3)
        self.countdown(3, where=RC + np.array([2.4, -1.0, 0]))

        # ---- 9. filtered inflation on π = μ − 3 ----
        self.play(*self.step(9), FadeOut(qq), run_time=0.3)
        pc = [tb.make(i + 1, 6, f"{fpi[i - 1]:g}", WARM) for i in range(1, 6)]
        self.until("three")
        self.play(LaggedStart(*[FadeIn(c) for c in pc], lag_ratio=0.5), run_time=2.2)
        for i, c in zip(range(2, 7), pc):
            tb.put(i, 6, c)
        p1, p7 = tb.make(1, 6, r"\text{--}", SOFT), tb.make(7, 6, r"\text{--}", SOFT)
        self.play(FadeIn(p1), FadeIn(p7), run_time=0.2); tb.put(1, 6, p1); tb.put(7, 6, p7)
        fdots = VGroup(*[Dot(sc2(fmu[i], fpi[i]), color=WARM, radius=0.11) for i in range(5)])
        line = DashedLine(sc2(3, 0), sc2(13, 10), color=WARM, stroke_width=4)
        linel = M(r"\pi = \mu - 3", size=30, color=WARM).move_to(sc2(14.0, 7.0))
        self.play(sdots2.animate.set_opacity(0.3), FadeIn(fdots, scale=1.6), run_time=0.6)
        self.point(VGroup(*[tb.cells[r][c] for r in range(2, 7) for c in (5, 6)]))
        self.until("line"); self.play(Create(line), FadeIn(linel), run_time=0.7); self.point(linel)
        rr2 = M(r"\rho:\ 0.19 \to 1", size=40, color=OK).move_to(RC + np.array([-1.0, 2.15, 0]))
        self.until("jumps"); self.play(FadeIn(rr2), run_time=0.4); self.point(rr2, color=OK, inputs=[fdots])
        self.hold()

        # ---- 10. filter the identity ----
        self.unpoint()
        self.play(*self.step(10), run_time=0.3)
        hA2, hB2 = tb.make(0, 3, r"\Delta\ln V", SOFT, 30), tb.make(0, 4, "g", SOFT, 30)
        dvc2 = [tb.make(i + 1, 3, fmt(DV[i]) if DV[i] else "0") for i in range(7)]
        gc2 = [tb.make(i + 1, 4, str(G[i])) for i in range(7)]
        old = VGroup(tb.cells[0][3], tb.cells[0][4], *[tb.cells[i + 1][c] for i in range(7) for c in (3, 4)])
        self.play(FadeOut(old), FadeIn(VGroup(hA2, hB2, *dvc2, *gc2)), run_time=0.5)
        tb.put(0, 3, hA2); tb.put(0, 4, hB2)
        for i in range(7):
            tb.put(i + 1, 3, dvc2[i]); tb.put(i + 1, 4, gc2[i])
        e1 = M(r"\tilde\pi", "=", r"\tilde\mu", r"+\widetilde{\Delta\ln V}", r"-\tilde g", size=40)
        ecard = self.card("filter every term of the identity", e1).next_to(tb.cells[8][0], DOWN, buff=0.3).align_to(tb, LEFT)
        self.until("averages", 1); self.play(FadeIn(ecard), run_time=0.4); self.point(e1)
        avl = tb.make(8, 0, r"\text{avg}", SOFT, 24)
        av1, av2 = tb.make(8, 3, "0", ACCENT), tb.make(8, 4, "3", ACCENT)
        avs = VGroup(avl, av1, av2)
        avrule = Line(tb.cells[8][0].get_center() + np.array([-0.3, 0.25, 0]), tb.cells[8][4].get_center() + np.array([0.5, 0.25, 0]),
                      color=SOFT, stroke_width=1.5)
        avs.add(avrule)
        self.until("velocity"); self.play(FadeIn(avl), FadeIn(av1), FadeIn(avrule), run_time=0.4)
        self.point(av1, inputs=[VGroup(*dvc2[:3])])
        e2 = M(r"\tilde\pi", "=", r"\tilde\mu", r"+0", r"-\tilde g", size=40).move_to(e1, aligned_edge=LEFT)
        self.play(TransformMatchingTex(e1, e2), run_time=0.6)
        self.until("Real"); self.play(FadeIn(av2), run_time=0.4); self.point(av2, inputs=[VGroup(*gc2[:3])])
        e3 = M(r"\tilde\pi", "=", r"\tilde\mu", r"-3", size=40, color=WARM).move_to(e2, aligned_edge=LEFT)
        self.play(TransformMatchingTex(e2, e3), run_time=0.6)
        self.until("follow"); self.point(e3)
        self.play(Indicate(linel, color=WARM), run_time=0.6)
        self.hold()

        # ---- 11. wrong answer first: does the filter create the link? ----
        self.unpoint()
        self.play(*self.step(11), FadeOut(avs), run_time=0.3)
        claim = T("“the filter creates the link”", 26).move_to(RC + np.array([0.2, 2.15, 0]))
        self.until("Tempting"); self.play(FadeOut(rr2), FadeIn(claim), run_time=0.4)
        hF = tb.make(0, 2, r"\pi'", WARM, 30)
        flc = [tb.make(i + 1, 2, str(self.FLAT[i]), WARM) for i in range(7)]
        hFf = tb.make(0, 6, r"\tilde\pi'", WARM, 30)
        ffc = [tb.make(i + 1, 6, "5" if 0 < i < 6 else r"\text{--}", WARM if 0 < i < 6 else SOFT) for i in range(7)]
        oldp = VGroup(tb.cells[0][2], *[tb.cells[i + 1][2] for i in range(7)])
        oldf = VGroup(tb.cells[0][6], *[tb.cells[i + 1][6] for i in range(7)])
        note = T("test: inflation with no rising path", 22, WARM).move_to(ecard).align_to(tb, LEFT)
        self.until("Give")
        self.play(FadeOut(oldp), FadeIn(VGroup(hF, *flc)), FadeOut(ecard), FadeOut(e3), FadeIn(note), run_time=0.6)
        tb.put(0, 2, hF)
        for i in range(7):
            tb.put(i + 1, 2, flc[i])
        self.until("five", 1); self.point(VGroup(*flc[:3]))
        flat = VGroup(*[Dot(sc2(fmu[i], 5), color=BAD, radius=0.11) for i in range(5)])
        flatl = Line(sc2(4, 5), sc2(12, 5), color=BAD, stroke_width=4)
        self.until("Filtered")
        self.play(FadeOut(oldf), FadeIn(VGroup(hFf, *ffc)), run_time=0.5)
        tb.put(0, 6, hFf)
        for i in range(7):
            tb.put(i + 1, 6, ffc[i])
        self.point(VGroup(*ffc[1:6]), inputs=[VGroup(*flc[:3])])
        self.until("flat")
        self.play(FadeOut(fdots), FadeOut(line), FadeOut(linel), sdots2.animate.set_opacity(0.15), run_time=0.4)
        self.play(FadeIn(flat, scale=1.5), Create(flatl), run_time=0.6); self.point(VGroup(flat, flatl), color=BAD)
        cross = T("✗", 40, BAD).next_to(claim, LEFT, buff=0.15)
        self.until("No"); self.play(FadeIn(cross, scale=1.4), claim.animate.set_color(SOFT), run_time=0.4)
        self.until("removes"); self.unpoint()
        self.hold()

        # ---- 12. real data: wider windows; Walsh's HP filter ----
        LX = -3.7
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        bp, bc = panel((-10, 22), (-12, 18), (-10, 0, 10, 20), (-10, 0, 10), "money growth μ (%, annual rate)",
                       "inflation π (%)", RC, w=6.0, h=4.4)
        raw = VGroup(*[Dot(bc(smu[t], spi[t]), color=ACCENT, radius=0.045).set_opacity(0.7) for t in range(224)])
        simt = T("224 simulated quarters", 24, SOFT).move_to([LX, 1.5, 0])
        w1 = M(r"\text{window } 1:\ \rho = 0.23", size=40, color=BAD).move_to([LX, 0.75, 0])
        self.until("noisier"); self.play(FadeIn(bp), run_time=0.5)
        self.until("two"); self.play(FadeIn(raw), FadeIn(simt), run_time=0.8); self.point(simt)
        self.until("seventeen"); self.play(FadeIn(w1), run_time=0.3); self.point(w1, color=BAD)
        keep = set(idx17)
        moves = [raw[t].animate.move_to(bc(a17[t], b17[t])) for t in idx17]
        ends = VGroup(*[raw[t] for t in range(224) if t not in keep])
        bl = DashedLine(bc(-7, -10), bc(21, 18), color=WARM, stroke_width=4)
        bll = M(r"\pi = \mu - 3", size=28, color=WARM).move_to(bc(17, 7))
        w17 = M(r"\text{window } 17:\ \rho = 0.83", size=40, color=OK).next_to(w1, DOWN, buff=0.3)
        self.until("zero", 2)
        self.play(*moves, FadeOut(ends), run_time=1.4)
        self.play(FadeIn(w17), Create(bl), FadeIn(bll), run_time=0.5); self.point(w17, color=OK)
        walsh = VGroup(T("Walsh, US 1960–2015, HP filter (weight 16,000):", 20, SOFT),
                       M(r"\rho:\ 0.21 \to 0.66", size=44, color=OK),
                       M(r"\text{close to } \pi = \mu - 3.02", size=32)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        walsh.move_to([LX + 0.15, -1.75, 0])
        self.until("Walsh"); self.play(FadeIn(walsh[0]), run_time=0.4); self.point(walsh[0])
        self.until("zero", 3); self.play(FadeIn(walsh[1]), run_time=0.4); self.point(walsh[1], color=OK)
        self.until("slope"); self.play(FadeIn(walsh[2]), run_time=0.4); self.point(walsh[2])
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        pay = VGroup(T("Now you can explain 0.21 and 0.66: quarter by quarter,", 32),
                     T("velocity and real growth hide the link; filtered,", 32),
                     T("the long-run, one-for-one link appears.", 32)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        nxt = T("Next: after 1984, even the filtered link disappears. Why?", 28, SOFT)
        end = VGroup(pay, nxt).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        end.scale_to_fit_width(min(end.width, 12.5)).move_to(DOWN * 0.4)
        self.play(FadeIn(pay, shift=UP * 0.1), run_time=0.6)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)


class Policy(Lesson):
    """C7 (note §9–10, lab lesson 9 Watch screen, lecture 1.1 clip 8). Illustrative, five years of filtered data, g = 3.
    Bank A: μ = 4..8, π = 1..5, ΔlnV = 0 → products 4,1,0,1,4 = 10, Σ(μ−6)² = 10, slope 1 (ρ = 1).
    Bank B: same μ, π = 2,3,1,1,3 (mean 2), ΔlnV = π − μ + 3 = 1,1,−2,−3,−2 → products 0,−1,0,−1,2 = 0, slope 0.
    Stories: A money printed (exogenous) → π = μ − 3; B wages/oil push π = 1..5, bank accommodates μ = π + 3 (endogenous): same table.
    Sargent–Surico (Walsh p. 2): filtered slope 1.01 (1960–83), −0.03 (1984–2005)."""
    TITLE = "When the link disappears: policy and causality"
    REF = "1.1 c8"
    STEPS = [
        "Puzzle: filtered US slope 1.01 (1960–83), −0.03 (1984–2005). Why?",
        "A slope: points of inflation per point of money growth.",
        "Slope = sum of products ÷ sum of squared money deviations = 10/10.",
        "Bank A lets money growth drift: velocity stays put, prices follow.",
        "Pause: bank B, same money growth, keeps inflation near 2. Slope?",
        "Bank B: the products add up to 0, so the slope is 0.",
        "Tempting: did money stop mattering? Check the identity.",
        "Why: bank B supplied the money people wanted to hold.",
        "Bank A's table again: does money cause inflation? Story A.",
        "Story B: inflation is pushed up; the bank accommodates, μ = π + 3.",
        "Exogenous or endogenous: same numbers, opposite arrows.",
        "Now you can explain 1.01 → −0.03, and why correlation isn't causation.",
    ]
    SAY = [
        "Filter the US data, as in the last clip, and fit a line of inflation on money growth. Sargent and Surico found a slope of "
        "one point zero one from nineteen sixty to nineteen eighty three. From nineteen eighty four to two thousand and five: "
        "minus zero point zero three. Did money stop causing inflation?",
        "First, what is a slope? Take five years of a made up economy, run by bank A. Money growth: four, five, six, seven, eight. "
        "Inflation: one, two, three, four, five. The slope says how many points inflation rises per point of money growth.",
        "To compute it, take deviations from the averages, six and three, and multiply them: four, one, zero, one, four. "
        "The products add up to ten. Divide by the sum of squared money deviations, also ten. The slope is one: one for one.",
        "Check the identity: inflation equals money growth, plus the change in velocity, minus real growth, three. "
        "Under bank A velocity doesn't change, so inflation is money growth minus three. Bank A lets money grow faster than people "
        "want to hold, and prices follow. That is nineteen sixty to eighty three.",
        "Now bank B. Same money growth, four to eight. But bank B raises interest rates whenever inflation rises, "
        "and keeps it near two. What will the slope be? Think for three seconds.",
        "Inflation under bank B: two, three, one, one, three. Its average is two. The products are zero, minus one, zero, minus one, two. "
        "They add up to zero. Divided by the same ten, the slope is zero, like after nineteen eighty four.",
        "Tempting: money stopped mattering, so the quantity theory failed. Check the identity. The change in velocity is inflation, "
        "minus money growth, plus three: one, one, minus two, minus three, minus two. The identity holds every year. "
        "Velocity absorbed the money.",
        "Why? Bank B sets an interest rate and supplies whatever money people want at that rate. People wanted to hold more money, "
        "so velocity fell and money grew, with no push on prices. Same money growth, a different reason, a different slope. "
        "The slope tells you about policy.",
        "Now go back to bank A's table, with slope one. Does money cause inflation? Story A: the government prints money to pay its bills. "
        "Money growth is set from outside, four to eight, and prices follow, one to five.",
        "Story B: wages and oil push inflation up: one, two, three, four, five. The central bank accommodates: it supplies the extra money "
        "people need, so money growth is inflation plus three. Four to eight: the same table.",
        "In story A, money growth is exogenous: set from outside. In story B it is endogenous: it responds to the economy. "
        "Same numbers, same slope, opposite arrows. As Walsh puts it, the second story is equally consistent with the high correlation.",
        "Now you can solve the puzzle: the slope fell because policy changed, not because money stopped mattering. "
        "And a correlation, however high, can't tell you which way the arrow runs. Next: money and output, and who moves first.",
    ]

    MU = [4, 5, 6, 7, 8]
    PA = [1, 2, 3, 4, 5]
    PB = [2, 3, 1, 1, 3]

    def vanish(self, *ms):
        cps = [m.copy() for m in ms]
        self.remove(*[f for m in ms for f in m.get_family()])
        self.add(*cps)
        return [FadeOut(c) for c in cps]

    def swap_col(self, tb, c, head, vals, color=INK, rows=None):
        """Replace column c (header + rows 1..5) by new cells; returns (animations, new cells)."""
        hd = tb.make(0, c, head, SOFT, 26)
        cells = [tb.make(i + 1, c, v, color) for i, v in enumerate(vals)]
        old = VGroup(tb.cells[0][c], *[tb.cells[i + 1][c] for i in range(len(vals))])
        anims = [FadeOut(old), FadeIn(VGroup(hd, *cells))]
        tb.put(0, c, hd)
        for i, m in enumerate(cells):
            tb.put(i + 1, c, m)
        return anims, cells

    def construct(self):
        self.begin()
        MU, PA, PB = self.MU, self.PA, self.PB
        g = 3
        dm = [m - 6 for m in MU]
        da = [p - 3 for p in PA]
        db = [p - 2 for p in PB]
        pa, pb = [x * y for x, y in zip(dm, da)], [x * y for x, y in zip(dm, db)]
        sq = [x * x for x in dm]
        dva, dvb = [p - m + g for m, p in zip(MU, PA)], [p - m + g for m, p in zip(MU, PB)]
        assert sum(pa) == 10 and sum(sq) == 10 and sum(pb) == 0 and sum(PB) / 5 == 2
        assert dva == [0] * 5 and dvb == [1, 1, -2, -3, -2]
        assert abs(corr(MU, PA) - 1) < 1e-12 and abs(corr(MU, PB)) < 1e-12
        fmt = lambda v: ("-" if v < 0 else "") + f"{abs(v):g}"
        RC = np.array([3.85, -0.55, 0])

        # ---- 1. puzzle ----
        hdr = T("US, filtered: slope of inflation on money growth (Sargent and Surico)", 24, SOFT)
        a = VGroup(T("1960–1983", 28, SOFT), M(r"\hat\beta = 1.01", size=56, color=OK)).arrange(DOWN, buff=0.2)
        b = VGroup(T("1984–2005", 28, SOFT), M(r"\hat\beta = -0.03", size=56, color=BAD)).arrange(DOWN, buff=0.2)
        ab = VGroup(a, b).arrange(RIGHT, buff=2.0)
        q1 = T("Did money stop causing inflation?", 32, WARM)
        VGroup(hdr, ab, q1).arrange(DOWN, buff=0.6).move_to(DOWN * 0.2)
        self.play(*self.step(1), run_time=0.6)
        self.until("Filter"); self.play(FadeIn(hdr), run_time=0.5)
        self.until("Sargent"); self.point(hdr)
        self.until("one", 1); self.play(FadeIn(a), run_time=0.4); self.point(a[1], color=OK)
        self.until("minus"); self.play(FadeIn(b), run_time=0.4); self.point(b[1], color=BAD)
        self.until("stop"); self.unpoint(); self.play(FadeIn(q1), run_time=0.4)
        self.hold()

        # ---- 2. bank A: table and scatter ----
        rows = [["t", r"\mu", r"\pi", r"\mu-\bar\mu", r"\pi-\bar\pi", r"\text{prod}", ""]]
        for i in range(5):
            rows.append([str(i + 1), str(MU[i]), "", "", "", "", ""])
        rows.append([r"\Sigma", "", "", "", "", "", ""])
        tb = Table(rows, widths=[0.6, 0.75, 0.75, 1.05, 1.05, 0.85, 1.15], row_h=0.5, size=30, head_size=26)
        tb.shift(UP * (1.85 - tb.cells[0][0].get_y()) + RIGHT * (-6.85 + tb.get_width() / 2 - tb.get_x()))
        for c in (2, 3, 4, 5):
            tb.cells[0][c].set_opacity(0)
        tb.cells[6][0].set_opacity(0)
        lab_a = T("bank A", 24, ACCENT).next_to(tb, UP, buff=0.15).align_to(tb, LEFT)
        sp, sc = panel((3, 9), (0, 6), (3, 4, 5, 6, 7, 8, 9), (0, 1, 2, 3, 4, 5, 6), "money growth μ (%)", "inflation π (%)", RC)
        self.play(*self.step(2), FadeOut(VGroup(hdr, ab, q1)), run_time=0.4)
        self.until("five"); self.play(FadeIn(tb.column(0, range(0, 6))), FadeIn(tb.rule), FadeIn(tb.cells[0][1]), FadeIn(lab_a),
                                      FadeIn(sp), run_time=0.6)
        self.until("Money"); self.play(LaggedStart(*[FadeIn(tb.cells[i + 1][1]) for i in range(5)], lag_ratio=0.4), run_time=1.6)
        self.point(tb.column(1, range(1, 6)))
        ca = [tb.make(i + 1, 2, str(PA[i])) for i in range(5)]
        dA = VGroup(*[Dot(sc(MU[i], PA[i]), color=ACCENT, radius=0.1) for i in range(5)])
        self.until("Inflation")
        self.play(tb.cells[0][2].animate.set_opacity(1), run_time=0.2)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(ca[i]), FadeIn(dA[i], scale=1.5)) for i in range(5)], lag_ratio=0.4), run_time=1.8)
        for i in range(5):
            tb.put(i + 1, 2, ca[i])
        self.point(tb.column(2, range(1, 6)))
        lineA = Line(sc(3.5, 0.5), sc(8.8, 5.8), color=OK, stroke_width=4)
        self.until("slope", 2); self.unpoint(); self.play(Create(lineA), run_time=0.7)
        run = DashedLine(sc(5, 2), sc(6, 2), color=WARM, stroke_width=3)
        rise = DashedLine(sc(6, 2), sc(6, 3), color=WARM, stroke_width=3)
        rl = T("+1 point of μ", 20, WARM).next_to(run, DOWN, buff=0.12).align_to(run, LEFT).shift(RIGHT * 0.35)
        ril = T("+1 point of π", 20, WARM).next_to(rise, RIGHT, buff=0.1)
        self.until("rises"); self.play(Create(run), FadeIn(rl), run_time=0.4); self.play(Create(rise), FadeIn(ril), run_time=0.4)
        self.point(VGroup(rise, ril))
        self.hold()

        # ---- 3. the slope formula ----
        self.unpoint()
        self.play(*self.step(3), FadeOut(VGroup(run, rise, rl, ril)), run_time=0.3)
        for c in (3, 4):
            self.play(tb.cells[0][c].animate.set_opacity(1), run_time=0.2)
        cdm = [tb.make(i + 1, 3, fmt(dm[i])) for i in range(5)]
        cda = [tb.make(i + 1, 4, fmt(da[i])) for i in range(5)]
        avg = T("averages: μ̄ = 6, π̄ = 3", 22, SOFT).next_to(tb, DOWN, buff=0.22).align_to(tb, LEFT)
        self.until("deviations"); self.play(FadeIn(avg), run_time=0.3)
        self.until("six"); self.point(avg)
        self.play(FadeIn(VGroup(*cdm)), FadeIn(VGroup(*cda)), run_time=0.6)
        for i in range(5):
            tb.put(i + 1, 3, cdm[i]); tb.put(i + 1, 4, cda[i])
        self.until("multiply")
        self.play(tb.cells[0][5].animate.set_opacity(1), run_time=0.2)
        cpa = [tb.make(i + 1, 5, fmt(pa[i]), WARM) for i in range(5)]
        self.play(LaggedStart(*[FadeIn(c) for c in cpa], lag_ratio=0.35), run_time=1.6)
        for i in range(5):
            tb.put(i + 1, 5, cpa[i])
        self.point(tb.column(5, range(1, 6)), inputs=[tb.column(3, range(1, 6)), tb.column(4, range(1, 6))])
        s10 = tb.make(6, 5, "10", WARM)
        self.until("add"); self.play(tb.cells[6][0].animate.set_opacity(1), FadeIn(s10), run_time=0.4); tb.put(6, 5, s10)
        self.point(s10, inputs=[tb.column(5, range(1, 6))])
        hsq = tb.make(0, 6, r"(\mu-\bar\mu)^2", SOFT, 24)
        csq = [tb.make(i + 1, 6, str(sq[i])) for i in range(5)]
        q10 = tb.make(6, 6, "10", ACCENT)
        self.until("squared")
        self.play(FadeIn(hsq), FadeIn(VGroup(*csq)), run_time=0.5)
        tb.put(0, 6, hsq)
        for i in range(5):
            tb.put(i + 1, 6, csq[i])
        self.play(FadeIn(q10), run_time=0.3); tb.put(6, 6, q10)
        self.point(q10, inputs=[tb.column(6, range(1, 6))])
        f1 = M(r"\hat\beta", "=", r"\textstyle\sum \text{prod} \,/\, \sum (\mu-\bar\mu)^2", size=40)
        fcard = self.card("the slope (least squares)", f1).next_to(avg, DOWN, buff=0.2).align_to(tb, LEFT)
        self.until("Divide"); self.play(FadeIn(fcard), run_time=0.4); self.point(f1)
        f2 = M(r"\hat\beta", "=", r"10/10", "=", "1", size=40).move_to(f1, aligned_edge=LEFT)
        f2[-1].set_color(OK)
        self.until("one", 3); self.play(TransformMatchingTex(f1, f2), run_time=0.7)
        self.point(f2[-1], color=OK, inputs=[s10, q10])
        self.hold()

        # ---- 4. the identity under bank A ----
        self.unpoint()
        self.play(*self.step(4), run_time=0.3)
        idc = M(r"\pi", "=", r"\mu", r"+\Delta\ln V", r"-g", size=40)
        icard = self.card("every year (the MV = PY clip)", idc).move_to(fcard, aligned_edge=LEFT)
        self.until("identity")
        self.play(FadeOut(fcard), FadeOut(f2), FadeIn(icard), run_time=0.5); self.point(idc)
        an, cdv = self.swap_col(tb, 6, r"\Delta\ln V", [fmt(v) for v in dva])
        self.until("change"); self.play(*an, FadeOut(tb.cells[6][6]), run_time=0.5)
        tb.put(6, 6, Dot(radius=0.001, fill_opacity=0).move_to(tb.cells[6][6].get_center()))
        self.point(VGroup(*cdv))
        self.until("three", 1); self.point(idc[4])
        i2 = M(r"\pi", "=", r"\mu", r"-3", size=40).move_to(idc, aligned_edge=LEFT)
        self.until("minus", 2); self.play(TransformMatchingTex(idc, i2), run_time=0.6); self.point(i2, inputs=[VGroup(*cdv)])
        self.until("prices"); self.point(VGroup(dA, lineA))
        era = T("like 1960–1983", 24, OK).move_to(RC + np.array([-1.2, 2.2, 0]))
        self.until("nineteen"); self.play(FadeIn(era), run_time=0.4); self.point(era, color=OK)
        self.hold()

        # ---- 5. bank B: pause and predict ----
        self.unpoint()
        self.play(*self.step(5), run_time=0.3)
        lab_b = T("bank B", 24, WARM).move_to(lab_a, aligned_edge=LEFT)
        self.until("bank"); self.play(dA.animate.set_opacity(0.25), lineA.animate.set_opacity(0.25), era.animate.set_opacity(0.3),
                                      ReplacementTransform(lab_a, lab_b), run_time=0.5)
        self.until("Same"); self.point(tb.column(1, range(1, 6)))
        goal = T("keeps inflation near 2", 22, WARM).next_to(lab_b, RIGHT, buff=0.4)
        self.until("raises"); self.unpoint(); self.play(FadeIn(goal), run_time=0.4); self.point(goal)
        qq = M(r"\hat\beta_B = \ ?", size=44, color=WARM).move_to(RC + np.array([1.6, 2.2, 0]))
        self.until("slope"); self.play(FadeIn(qq), run_time=0.3)
        self.hold(-0.3)
        self.unpoint()
        self.countdown(3, where=RC + np.array([2.4, -1.0, 0]))

        # ---- 6. bank B: products → 0 ----
        self.play(*self.step(6), FadeOut(qq), run_time=0.3)
        an, cpB = self.swap_col(tb, 2, r"\pi", [str(v) for v in PB], WARM)
        dB = VGroup(*[Dot(sc(MU[i], PB[i]), color=WARM, radius=0.1) for i in range(5)])
        self.until("two", 1); self.play(*an, LaggedStart(*[FadeIn(d, scale=1.5) for d in dB], lag_ratio=0.3), run_time=1.2)
        self.point(VGroup(*cpB))
        avg2 = T("averages: μ̄ = 6, π̄ = 2", 22, SOFT).move_to(avg, aligned_edge=LEFT)
        self.until("average"); self.play(ReplacementTransform(avg, avg2), run_time=0.4); self.point(avg2, inputs=[VGroup(*cpB)])
        an1, cdB = self.swap_col(tb, 4, r"\pi-\bar\pi", [fmt(v) for v in db])
        an2, cpb = self.swap_col(tb, 5, r"\text{prod}", [fmt(v) for v in pb], WARM)
        self.until("products"); self.play(*an1, run_time=0.5)
        self.play(*an2, run_time=0.6)
        self.point(VGroup(*cpb), inputs=[tb.column(3, range(1, 6)), VGroup(*cdB)])
        s0 = tb.make(6, 5, "0", WARM)
        self.until("add"); self.play(FadeOut(tb.cells[6][5]), FadeIn(s0), run_time=0.4); tb.put(6, 5, s0)
        self.point(s0, inputs=[VGroup(*cpb)])
        an3, csq2 = self.swap_col(tb, 6, r"(\mu-\bar\mu)^2", [str(v) for v in sq])
        q10b = tb.make(6, 6, "10", ACCENT)
        f3 = M(r"\hat\beta_B", "=", r"0/10", "=", "0", size=40)
        f3[-1].set_color(BAD)
        scard = self.card("the slope (least squares)", f3).move_to(icard, aligned_edge=LEFT)
        self.until("Divided")
        self.play(*an3, FadeIn(q10b), FadeOut(icard), FadeOut(i2), run_time=0.5); tb.put(6, 6, q10b)
        self.play(FadeIn(scard), run_time=0.4)
        self.point(f3[-1], color=BAD, inputs=[s0, q10b])
        lineB = Line(sc(3.5, 2), sc(8.8, 2), color=BAD, stroke_width=4)
        era2 = T("like after 1984", 24, BAD).move_to(RC + np.array([1.6, 2.2, 0]))
        self.until("like"); self.play(Create(lineB), FadeIn(era2), run_time=0.6); self.point(VGroup(dB, lineB), color=BAD)
        self.hold()

        # ---- 7. wrong answer first: the identity still holds ----
        self.unpoint()
        self.play(*self.step(7), run_time=0.3)
        claim = T("“money stopped mattering”", 26).move_to(RC + np.array([0.3, 2.2, 0]))
        self.until("Tempting"); self.play(FadeOut(era), FadeOut(era2), FadeIn(claim), run_time=0.4)
        idc2 = M(r"\Delta\ln V", "=", r"\pi", r"-\mu", r"+3", size=40)
        vcard = self.card("the identity, rearranged", idc2).move_to(scard, aligned_edge=LEFT)
        self.until("identity"); self.play(FadeOut(scard), FadeOut(f3), FadeIn(vcard), run_time=0.5); self.point(idc2)
        an, cdvB = self.swap_col(tb, 6, r"\Delta\ln V", [fmt(v) for v in dvb], ACCENT)
        self.until("one", 1); self.play(*an, FadeOut(tb.cells[6][6]), run_time=0.6)
        tb.put(6, 6, Dot(radius=0.001, fill_opacity=0).move_to(tb.cells[6][6].get_center()))
        self.point(VGroup(*cdvB), inputs=[tb.column(1, range(1, 6)), tb.column(2, range(1, 6))])
        self.until("holds"); self.point(tb.row(4))
        cross = T("✗", 40, BAD).next_to(claim, LEFT, buff=0.15)
        self.until("absorbed"); self.play(FadeIn(cross, scale=1.4), claim.animate.set_color(SOFT), run_time=0.4)
        self.point(VGroup(*cdvB))
        self.hold()

        # ---- 8. why: different reasons for the same money growth ----
        self.unpoint()
        self.play(*self.step(8), FadeOut(VGroup(claim, cross)), run_time=0.3)
        why = VGroup(
            VGroup(T("bank A:", 24, ACCENT), T("excess money → prices rise (Δln V = 0)", 24)).arrange(RIGHT, buff=0.2),
            VGroup(T("bank B:", 24, WARM), T("money people want → velocity falls", 24)).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        wcard = self.card("same money growth, different reason", why)
        if wcard.width > 6.3:
            wcard.scale_to_fit_width(6.3)
        wcard.move_to(vcard, aligned_edge=LEFT)
        self.until("interest"); self.point(goal)
        self.until("hold"); self.play(FadeOut(vcard), FadeOut(idc2), FadeIn(wcard), run_time=0.5); self.point(why[1])
        self.until("velocity"); self.point(VGroup(*cdvB))
        self.until("Same"); self.point(why)
        self.until("policy"); self.point(VGroup(lineA, lineB))
        self.hold()

        # ---- 9. bank A's table again: story A ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        recall = self.card("bank A's table (from before)", M(r"\mu = 4,\dots,8 \qquad \pi = 1,\dots,5 \qquad \hat\beta = 1", size=36))
        recall.move_to(UP * 1.8)
        st = Table([["t", r"\mu", r"\pi"]] + [[str(i + 1), str(MU[i]), str(PA[i])] for i in range(5)],
                   widths=[0.7, 0.9, 0.9], row_h=0.5, size=32, head_size=28)
        st.move_to(LEFT * 5.1 + DOWN * 1.55)
        self.until("back"); self.play(FadeIn(recall), FadeIn(st), run_time=0.6); self.point(recall)
        sA = VGroup(T("Story A: money drives prices", 26, ACCENT),
                    VGroup(T("government prints money", 22), M(r"\Rightarrow \mu = 4,\dots,8", size=32),
                           M(r"\Rightarrow \pi = \mu - 3", size=32)).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        sA.move_to(UP * 0.5).align_to(LEFT * 3.2, LEFT)
        self.until("Story"); self.play(FadeIn(sA[0]), run_time=0.4)
        self.until("prints"); self.play(FadeIn(sA[1][0]), run_time=0.4); self.point(sA[1][0])
        self.until("outside"); self.play(FadeIn(sA[1][1]), run_time=0.4); self.point(sA[1][1], inputs=[st.column(1, range(1, 6))])
        self.until("prices"); self.play(FadeIn(sA[1][2]), run_time=0.4); self.point(sA[1][2], inputs=[st.column(2, range(1, 6))])
        self.hold()

        # ---- 10. story B: accommodation ----
        self.unpoint()
        self.play(*self.step(10), run_time=0.3)
        sB = VGroup(T("Story B: money follows the economy", 26, WARM),
                    VGroup(T("wages, oil", 22), M(r"\Rightarrow \pi = 1,\dots,5", size=32),
                           M(r"\Rightarrow \mu = \pi + 3", size=32)).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        sB.next_to(sA, DOWN, buff=0.45).align_to(sA, LEFT)
        self.until("Story"); self.play(FadeIn(sB[0]), run_time=0.4)
        self.until("wages"); self.play(FadeIn(sB[1][0]), run_time=0.4); self.point(sB[1][0])
        self.until("one"); self.play(FadeIn(sB[1][1]), run_time=0.4); self.point(sB[1][1], inputs=[st.column(2, range(1, 6))])
        acc = T("the bank accommodates", 20, SOFT).next_to(sB[1][2], DOWN, buff=0.12)
        self.until("accommodates"); self.play(FadeIn(sB[1][2]), FadeIn(acc), run_time=0.4); self.point(sB[1][2])
        self.until("same"); self.point(st, inputs=[sB[1][1], sB[1][2]])
        self.hold()

        # ---- 11. exogenous vs endogenous ----
        self.unpoint()
        self.play(*self.step(11), run_time=0.3)
        exo = T("μ exogenous", 24, ACCENT).next_to(sA[0], RIGHT, buff=0.5)
        endo = T("μ endogenous", 24, WARM).next_to(sB[0], RIGHT, buff=0.5)
        exo.align_to(endo, LEFT)
        self.until("exogenous"); self.play(FadeIn(exo), run_time=0.4); self.point(exo)
        self.until("endogenous"); self.play(FadeIn(endo), run_time=0.4); self.point(endo)
        same = M(r"\text{both: } \rho = 1, \ \hat\beta = 1", size=36, color=OK).next_to(acc, DOWN, buff=0.45).align_to(sB, LEFT)
        self.until("Same"); self.play(FadeIn(same), run_time=0.4); self.point(same, inputs=[st])
        arrows = VGroup(M(r"\mu \Rightarrow \pi", size=36, color=ACCENT), M(r"\pi \Rightarrow \mu", size=36, color=WARM))
        arrows.arrange(RIGHT, buff=1.0).next_to(same, RIGHT, buff=0.9)
        self.until("opposite"); self.play(FadeIn(arrows), run_time=0.4); self.point(arrows)
        quote = T("Walsh: “equally consistent with the high correlation”", 22, SOFT).next_to(same, DOWN, buff=0.3).align_to(same, LEFT)
        self.until("Walsh"); self.play(FadeIn(quote), run_time=0.4); self.point(quote)
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        pay = VGroup(T("Now you can explain 1.01 → −0.03: policy changed,", 32),
                     T("not the power of money. And no correlation, however high,", 32),
                     T("tells you which way the arrow runs.", 32)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        nxt = T("Next: money and output, and who moves first.", 28, SOFT)
        end = VGroup(pay, nxt).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        end.scale_to_fit_width(min(end.width, 12.5)).move_to(DOWN * 0.4)
        self.play(FadeIn(pay, shift=UP * 0.1), run_time=0.6)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)
