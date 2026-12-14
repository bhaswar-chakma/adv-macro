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
        "Four thousand six hundred and twenty over four thousand two hundred is one hundred and ten. Prices rose ten percent. "
        "And fifteen point five is about five plus ten.",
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
        self.point(tb.column(3, [1, 2]))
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
        self.point(tb.column(4, [1, 2]))
        g = M(r"\text{real growth } g = \frac{4200 - 4000}{4000} \times 100 = 5\%", size=42, color=OK).move_to(DOWN * 2.6)
        self.until("grew"); self.play(FadeIn(g), run_time=0.6); self.point(g, color=OK)
        self.hold()

        # ---- 5. the deflator ----
        self.play(*self.step(5), FadeOut(VGroup(g, rcalc)), tb.cells[0][5].animate.set_opacity(1), run_time=0.5)
        self.unpoint()
        d0, d1 = tb.make(1, 5, "100", WARM), tb.make(2, 5, "110", WARM)
        dq = M(r"\text{deflator} = \frac{\text{nominal}}{\text{real}} \times 100 = \frac{4620}{4200} \times 100 = 110",
               size=40).move_to(DOWN * 1.5)
        self.until("nominal"); self.play(FadeIn(dq), run_time=0.6)
        self.until("ten", 1); self.play(FadeIn(d0), FadeIn(d1), run_time=0.5); tb.put(1, 5, d0); tb.put(2, 5, d1)
        self.point(tb.column(5, [1, 2]))
        sumline = M(r"1.05 \times 1.10 = 1.155:\quad 15.5 \approx 5 + 10", size=42, color=WARM).next_to(dq, DOWN, buff=0.45)
        self.until("about"); self.play(FadeIn(sumline), run_time=0.5); self.point(sumline)
        self.hold()

        # ---- 6. price path, pause and predict ----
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
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        self.until("starts"); self.play(FadeIn(boxes[0]), FadeIn(years[0]), run_time=0.4); self.point(boxes[0])
        self.until("six"); self.play(GrowArrow(arrows[0]), FadeIn(rlab[0]), FadeIn(boxes[1]), FadeIn(years[1]), run_time=0.6)
        self.point(rlab[0])
        self.until("three"); self.play(GrowArrow(arrows[1]), FadeIn(rlab[1]), run_time=0.5); self.point(rlab[1])
        q = M(r"\text{inflation fell} \Rightarrow \text{prices fall?}", size=44, color=WARM).move_to(DOWN * 1.8)
        self.until("falling"); self.unpoint(); self.play(FadeIn(q), run_time=0.4)
        self.hold(-0.3)
        self.countdown(3, where=RIGHT * 5.4 + DOWN * 1.8)

        # ---- 7. disinflation ----
        self.play(*self.step(7), FadeOut(q), FadeIn(boxes[2]), FadeIn(years[2]), run_time=0.5)
        self.until("hundred", 1); self.point(VGroup(boxes[1], boxes[2]), color=OK)
        tag1 = T("disinflation: π falls, prices still rise", 30, ACCENT).move_to(DOWN * 1.8)
        self.until("disinflation"); self.play(FadeIn(tag1), run_time=0.5)
        self.hold()

        # ---- 8. deflation ----
        self.play(*self.step(8), GrowArrow(arrows[2]), FadeIn(rlab[2]), FadeIn(boxes[3]), FadeIn(years[3]), run_time=0.6)
        self.point(rlab[2])
        self.until("negative"); self.play(GrowArrow(arrows[3]), FadeIn(rlab[3]), run_time=0.5); self.point(rlab[3], color=BAD)
        self.until("falls", 2); self.play(FadeIn(boxes[4]), FadeIn(years[4]), run_time=0.4); self.point(boxes[4], color=BAD)
        tag2 = T("deflation: π < 0, prices fall", 30, BAD).next_to(tag1, DOWN, buff=0.3)
        self.until("deflation"); self.play(FadeIn(tag2), run_time=0.5)
        self.hold()

        # ---- 9. CPI vs deflator card ----
        cmp = Table([["", r"\text{CPI}", r"\text{GDP deflator}"],
                     [r"\text{covers}", r"\text{what consumers buy}", r"\text{all goods produced here}"],
                     [r"\text{imports}", r"\text{included}", r"\text{excluded}"],
                     [r"\text{basket}", r"\text{fixed}", r"\text{changes}"]],
                    widths=[1.8, 4.0, 4.4], row_h=0.75, size=32, head_size=34, head_color=INK).move_to(UP * 0.4 + LEFT * 1.0)
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        self.play(FadeIn(cmp.row(0)), FadeIn(cmp.rule), run_time=0.4)
        self.until("fixed"); self.play(FadeIn(cmp.row(1)[:2]), FadeIn(cmp.row(3)[:2]), run_time=0.4)
        self.until("imports"); self.play(FadeIn(cmp.row(2)[:2]), run_time=0.4); self.point(cmp.cells[2][1])
        self.until("everything"); self.play(FadeIn(cmp.cells[1][2]), FadeIn(cmp.cells[2][2]), FadeIn(cmp.cells[3][2]), run_time=0.5)
        self.point(cmp.cells[1][2])
        self.until("changes"); self.point(cmp.cells[3][2])
        self.hold()

        # ---- 10. phone and tractor ----
        self.play(*self.step(10), run_time=0.3)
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
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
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
