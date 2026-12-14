"""Clips for topic 1.1 Money and inflation (redo under the synced rules, 2026-12-14). Kit: manim/kit.py.

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t11.py MeasuringInflation
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t11/1080p30/MeasuringInflation.mp4 \
      manim/_build/audio/MeasuringInflation.json manim/_build/t11-measuring-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t11-measuring-narrated.mp4 site/media/t11-measuring.mp4 \
      site/media/t11-measuring-poster.jpg 12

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
