"""Clips for topic 1.3 Timing and Granger causality. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t13.py Timing
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t13/1080p30/Timing.mp4 \
      manim/_build/audio/Timing.json manim/_build/t13-timing-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t13-timing-narrated.mp4 site/media/t13-timing.mp4 \
      site/media/t13-timing-poster.jpg <t>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t11 import panel  # noqa: E402

CYC = [0, 1, 2, 1, 0, -1, -2, -1]          # the money cycle, quarters 1..8 (repeats)


def mq(t):
    """Money cycle in quarter t (t can be 0 or negative: the cycle continues)."""
    return CYC[(t - 1) % 8]


class Timing(Lesson):
    """C1 (note §2.1–2.3, lab lesson 2 Watch screen, lecture 1.3 clip 1). Illustrative. Money cycle m = 0,1,2,1,0,−1,−2,−1
    (quarters 1–8; m₀ = −1, m₋₁ = −2), output copies it two quarters later, y_t = m_{t−2} = −2,−1,0,1,2,1,0,−1.
    Σy² = Σm² = 12. Products sum 0, 8, 12, 8, 0 at lags 0–4 → ρ = 0, 0.67, 1, 0.67, 0. Episode B (lag 3) pooled:
    lags 1–4: 8, 20, 20, 8 over 24 → 0.33, 0.83, 0.83, 0.33. Facts: Mankiw ch. 12 p. 344 (−25%, 3.2 → 25.2), ch. 18 p. 523
    (ship, outside lag ≈ 6 months); Walsh ch. 1 pp. 9–10 (~100 years, long lead, Fig. 1.7, after 1982, suggestive);
    slides 11–12. The lab's tasks use another table (lag 1); its Watch question asks the clip's ρ₁ (0.67)."""
    TITLE = "Who moves first? Money, output and timing"
    REF = "1.3 c1"
    STEPS = [
        "Puzzle: 1929–33, money −25%, unemployment 3.2% → 25.2%. Which caused which?",
        "Friedman and Schwartz: look at timing. Does money move first?",
        "Eight quarters (illustrative): money and output cycles, % from trend.",
        "Tempting: compare the same quarter. The products sum to 0, so ρ₀ = 0.",
        "A lag: shift money down one quarter (m at t − 1). Sum 8, ρ₁ = 0.67.",
        "Pause: shift money down two quarters. What is ρ₂?",
        "ρ₂ = 12/12 = 1: output copies money two quarters later.",
        "The correlation at each lag peaks at k = 2: money leads by 2 quarters.",
        "Long and variable lags: add an episode with lag 3. The peak flattens.",
        "Friedman–Schwartz: money leads; it causes output after long, variable lags.",
        "US since 1960 (Walsh Fig. 1.7): clear until the early 1980s, not after 1982.",
        "Now you can measure who moves first. But first is not proof.",
    ]
    SAY = [
        "Here's a puzzle. From nineteen twenty nine to nineteen thirty three, the US money supply fell twenty five percent, "
        "and unemployment rose from three point two percent to twenty five point two. Did the fall in money cause the "
        "Depression, or did the Depression shrink money?",
        "Friedman and Schwartz answered with timing. If money changes first, at time t, and output changes later, at t plus "
        "one, money looks like the cause. That's slide twelve. So how do you measure who moves first?",
        "Take eight quarters, with made up numbers. Each series is its cycle: how far it is above its trend, in percent. "
        "Money peaks in quarter three. Output peaks in quarter five.",
        "A tempting first try: compare each quarter's output with the same quarter's money. Multiply them, row by row. The "
        "products add up to zero. Both sums of squares are twelve, so the correlation is zero over twelve: zero. Are money "
        "and output unrelated?",
        "No. Shift the money column down one row. Now each quarter's output sits next to last quarter's money: m, t minus "
        "one. The products now add up to eight. So the correlation is eight over twelve: zero point six seven.",
        "Now pause and predict. Shift money down two rows, so output meets money from two quarters back. What is the "
        "correlation? Think for three seconds.",
        "One. Every product is a square: four, one, zero, one, four, one, zero, one. They add up to twelve, and twelve over "
        "twelve is one. Output is an exact copy of money, two quarters late. Slide the money line right by two, and it "
        "lands on output.",
        "Put the correlations side by side, one bar per lag. Zero at lag zero, point six seven at lag one, one at lag two, "
        "point six seven at lag three, zero at lag four. The peak is at lag two: money leads output by two quarters.",
        "Real lags vary. Add a second episode, where output follows money by three quarters. Pool the two episodes. At "
        "lags one to four the correlations are point three three, point eight three, point eight three, point three three. "
        "No lag fits perfectly. The peak is lower, and flatter.",
        "That is Friedman and Schwartz's evidence. Almost a hundred years of US data: money growth leads output, with a long "
        "lead. Their conclusion, on slide eleven: money causes output, after long and variable lags. Mankiw compares it to "
        "steering a big ship. Monetary policy takes about six months to reach spending, and the delay is hard to predict.",
        "Does it still hold? Walsh's figure one point seven plots US money and output since nineteen sixty. Money slowdowns "
        "lead most downturns until the early nineteen eighties. After nineteen eighty two, the pattern is not so apparent. "
        "And Walsh calls timing evidence suggestive, not proof. A weather forecast moves before the rain, but it doesn't "
        "cause it.",
        "Now you can measure who moves first: correlate output with money from k quarters back, and find the peak. But "
        "moving first is not causing. Next: could output be causing money?",
    ]

    def construct(self):
        self.begin()
        ORANGE = WARM
        # ---- numbers (checked) ----
        ys = [mq(t - 2) for t in range(1, 9)]
        assert ys == [-2, -1, 0, 1, 2, 1, 0, -1] and sum(v * v for v in ys) == 12 and sum(v * v for v in CYC) == 12
        sums = {k: sum(ys[t - 1] * mq(t - k) for t in range(1, 9)) for k in range(5)}
        assert sums == {0: 0, 1: 8, 2: 12, 3: 8, 4: 0}
        yb = [mq(t - 3) for t in range(1, 9)]
        pooled = {k: sums[k] + sum(yb[t - 1] * mq(t - k) for t in range(1, 9)) for k in range(1, 5)}
        assert pooled == {1: 8, 2: 20, 3: 20, 4: 8}
        rho = {k: sums[k] / 12 for k in sums}
        prho = {k: pooled[k] / 24 for k in pooled}
        assert [round(v, 2) for v in prho.values()] == [0.33, 0.83, 0.83, 0.33]

        # ---- 1. puzzle ----
        big = VGroup(T("United States, 1929 → 1933", 34, SOFT),
                     VGroup(T("money supply", 34), M(r"-25\%", size=52, color=WARM)).arrange(RIGHT, buff=0.4),
                     VGroup(T("unemployment", 34), M(r"3.2\%", r"\to", r"25.2\%", size=52, color=WARM)).arrange(RIGHT, buff=0.4),
                     T("Which caused which?", 40, ACCENT)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.4)
        src1 = T("Mankiw, ch. 12, p. 344", 20, SOFT).to_corner(DL, buff=0.3)
        self.play(*self.step(1), run_time=0.6)
        self.until("nineteen"); self.play(FadeIn(big[0]), FadeIn(src1), run_time=0.4)
        self.until("money"); self.play(FadeIn(big[1]), run_time=0.4); self.point(big[1][1])
        self.until("unemployment"); self.play(FadeIn(big[2]), run_time=0.4); self.point(big[2][1:])
        self.until("Did"); self.unpoint(); self.play(FadeIn(big[3]), run_time=0.4)
        self.hold()

        # ---- 2. timing: slide 12 ----
        self.play(*self.step(2), FadeOut(VGroup(big, src1)), run_time=0.4)
        axis = Line(LEFT * 4.5, RIGHT * 4.5, color=SOFT, stroke_width=3).shift(UP * 0.4)
        tk1 = Line(UP * 0.25, DOWN * 0.25, color=SOFT, stroke_width=3).move_to(axis.point_from_proportion(0.25))
        tk2 = tk1.copy().move_to(axis.point_from_proportion(0.75))
        l1 = M("t", size=44).next_to(tk1, DOWN, buff=0.3)
        l2 = M("t+1", size=44).next_to(tk2, DOWN, buff=0.3)
        dm = M(r"\Delta M", size=56, color=ACCENT).next_to(l1, DOWN, buff=0.5)
        dy = M(r"\Delta Y", size=56, color=ORANGE).next_to(l2, DOWN, buff=0.5)
        arr = Arrow(dm.get_right(), dy.get_left(), buff=0.3, color=SOFT, stroke_width=5)
        s12 = T("slide 12: money first, output later", 24, SOFT).next_to(VGroup(dm, dy), DOWN, buff=0.6)
        self.until("timing"); self.play(Create(axis), FadeIn(VGroup(tk1, tk2, l1, l2)), run_time=0.5)
        self.until("first"); self.play(FadeIn(dm), run_time=0.4); self.point(dm)
        self.until("later"); self.play(FadeIn(dy), GrowArrow(arr), run_time=0.5); self.point(dy)
        self.until("slide"); self.unpoint(); self.play(FadeIn(s12), run_time=0.4)
        self.hold()

        # ---- 3. the table and the two lines ----
        self.play(*self.step(3), FadeOut(VGroup(axis, tk1, tk2, l1, l2, dm, dy, arr, s12)), run_time=0.4)
        rows = [["t", "y_t", "m_t", r"y_t\,m_{t-k}"]] + [[str(t), str(ys[t - 1]), str(mq(t)), ""] for t in range(1, 9)] + [["", "", "", ""]]
        tb = Table(rows, widths=[0.8, 1.1, 1.5, 1.7], row_h=0.44, size=30, head_size=28)
        tb.shift(UP * (1.95 - tb.cells[0][0].get_y()) + RIGHT * (-3.7 - tb.get_x()))
        for r in range(1, 9):
            tb.cells[r][1].set_color(ORANGE)
            tb.cells[r][2].set_color(ACCENT)
        RC = np.array([3.4, 0.55, 0])
        lp, lc = panel((0.5, 8.5), (-2.5, 2.5), range(1, 9), (-2, 0, 2), "quarter t", "% from trend", RC, w=5.2, h=3.0)
        mline = VMobject(color=ACCENT, stroke_width=5).set_points_as_corners([lc(t, mq(t)) for t in range(1, 9)])
        yline = VMobject(color=ORANGE, stroke_width=5).set_points_as_corners([lc(t, ys[t - 1]) for t in range(1, 9)])
        mlab = M(r"\text{money } m_t", size=30, color=ACCENT).move_to(lc(3, 2) + np.array([0, 0.3, 0]))
        ylab = M(r"\text{output } y_t", size=30, color=ORANGE).move_to(lc(6.4, 2) + np.array([0, 0.3, 0]))
        self.until("eight"); self.play(FadeIn(tb), run_time=0.5)
        self.until("cycle"); self.play(FadeIn(lp), Create(mline), Create(yline), FadeIn(mlab), FadeIn(ylab), run_time=0.8)
        self.until("Money", 1); self.point(tb.cells[3][2], inputs=[Dot(lc(3, 2), radius=0.08)])
        self.until("Output", 1); self.point(tb.cells[5][1], inputs=[Dot(lc(5, 2), radius=0.08)])
        self.hold()

        # helpers for the product column
        def fill_products(k, word_mul, word_sum):
            prods = [ys[t - 1] * mq(t - k) for t in range(1, 9)]
            cells = [tb.make(r, 3, str(prods[r - 1]), INK) for r in range(1, 9)]
            self.until(word_mul); self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.12), run_time=1.2)
            for r, c in enumerate(cells, start=1):
                tb.put(r, 3, c)
            sl = tb.make(9, 0, r"\Sigma", SOFT)
            sc_ = tb.make(9, 3, str(sums[k]), WARM)
            self.until(word_sum); self.play(FadeIn(sl), FadeIn(sc_), run_time=0.4)
            tb.put(9, 0, sl); tb.put(9, 3, sc_)
            self.point(sc_, inputs=[tb.column(3, range(1, 9))])
            return sc_

        def clear_products():
            gone = [tb.cells[r][3] for r in range(1, 10)] + [tb.cells[9][0]]
            self.play(FadeOut(VGroup(*gone)), run_time=0.3)
            for r in range(1, 10):
                tb.put(r, 3, Dot(radius=0.001, fill_opacity=0).move_to(tb.cells[r][3].get_center()))
            tb.put(9, 0, Dot(radius=0.001, fill_opacity=0).move_to(tb.cells[9][0].get_center()))

        def shift_money(k_new):
            """Shift the money column down one row: values move down, the earlier quarter enters at the top."""
            old = [tb.cells[r][2] for r in range(1, 9)]
            new = [tb.make(r, 2, str(mq(r - k_new)), ACCENT) for r in range(1, 9)]
            top = new[0].copy().shift(UP * tb.row_h).set_opacity(0)
            self.play(*[o.animate.shift(DOWN * tb.row_h) for o in old[:-1]], FadeOut(old[-1], shift=DOWN * tb.row_h),
                      Transform(top, new[0]), run_time=0.8)
            self.remove(top, *old[:-1])
            self.add(*new)
            for r, c in enumerate(new, start=1):
                tb.put(r, 2, c)
            head = tb.make(0, 2, rf"m_{{t-{k_new}}}", SOFT, size=28)
            self.play(Transform(tb.cells[0][2], head), run_time=0.3)

        rho_pos = np.array([-3.7, -2.7, 0])
        card_pos = np.array([3.4, -2.55, 0])

        # ---- 4. same quarter ----
        self.unpoint()
        self.play(*self.step(4), run_time=0.3)
        f0 = M(r"\rho_k", "=", r"\frac{\Sigma\, y_t m_{t-k}}{\sqrt{12\times 12}}", "=", r"\frac{\Sigma}{12}", size=38)
        cd = self.card("sums of squares: Σy² = Σm² = 12", f0).move_to(card_pos)
        sum0 = fill_products(0, "Multiply", "add")
        r0 = M(r"\rho_0", "=", r"\tfrac{0}{12}", "=", "0", size=44, color=WARM).move_to(rho_pos)
        self.until("squares"); self.play(FadeIn(cd), run_time=0.4)
        self.until("correlation"); self.play(FadeIn(r0), run_time=0.4); self.point(r0[4], inputs=[sum0])
        unrel = T("unrelated?", 28, BAD).next_to(r0, RIGHT, buff=0.4)
        self.until("unrelated"); self.play(FadeIn(unrel), run_time=0.3)
        self.hold()

        # ---- 5. lag 1 ----
        self.unpoint()
        self.play(*self.step(5), FadeOut(unrel), run_time=0.3)
        self.until("Shift"); clear_products(); shift_money(1)
        self.until("last"); self.point(tb.cells[2][2], inputs=[tb.cells[2][1]])
        sum1 = fill_products(1, "products", "eight")
        r1 = M(r"\rho_1", "=", r"\tfrac{8}{12}", "=", "0.67", size=44, color=WARM).move_to(rho_pos)
        self.until("correlation"); self.play(FadeOut(r0), FadeIn(r1), run_time=0.4); self.point(r1[4], inputs=[sum1])
        self.hold()

        # ---- 6. pause and predict ----
        self.unpoint()
        self.play(*self.step(6), run_time=0.3)
        q = M(r"\rho_2", "=", "?", size=44, color=WARM).move_to(rho_pos)
        self.until("Shift"); self.play(FadeOut(r1), FadeIn(q), run_time=0.3)
        self.hold(-0.3)
        self.countdown(3, where=np.array([-0.6, -2.7, 0]))

        # ---- 7. lag 2 ----
        self.play(*self.step(7), run_time=0.3)
        clear_products(); shift_money(2)
        sum2 = fill_products(2, "square", "twelve")
        r2 = M(r"\rho_2", "=", r"\tfrac{12}{12}", "=", "1", size=44, color=WARM).move_to(rho_pos)
        self.until("one", 6); self.play(FadeOut(q), FadeIn(r2), run_time=0.4); self.point(r2[4], inputs=[sum2])
        shifted = VMobject(color=ACCENT, stroke_width=5).set_points_as_corners([lc(t + 2, mq(t)) for t in range(1, 7)])
        self.until("Slide"); self.unpoint()
        self.play(Transform(mline, shifted), mlab.animate.move_to(lc(5, 2) + np.array([0, 0.3, 0])), ylab.animate.set_opacity(0),
                  run_time=1.2)
        same = T("money, 2 quarters later = output", 20, OK).move_to(lc(6.2, -2.15))
        self.play(FadeIn(same), run_time=0.3)
        self.hold()

        # ---- 8. bars ----
        self.play(*self.step(8), FadeOut(VGroup(lp, mline, yline, mlab, ylab, same, cd)), run_time=0.4)
        bp, bc = panel((-0.5, 4.5), (0, 1), range(0, 5), (0, 0.5, 1), "lag k (quarters)", "correlation", RC, w=5.0, h=3.0)
        bars, blabs = {}, {}
        for k in range(5):
            h = max(rho[k], 0.004)
            bars[k] = Rectangle(width=0.55, height=bc(k, h)[1] - bc(k, 0)[1], fill_color=ORANGE if k == 2 else ACCENT,
                                fill_opacity=0.9, stroke_width=0).move_to(bc(k, 0), aligned_edge=DOWN)
            blabs[k] = MathTex(f"{rho[k]:.2f}".rstrip("0").rstrip(".") if k != 1 and k != 3 else "0.67", font_size=26,
                               color=INK).next_to(bars[k], UP, buff=0.08)
        self.until("bar"); self.play(FadeIn(bp), run_time=0.4)
        for k, w in ((0, "Zero"), (1, "six"), (2, "one"), (3, "three"), (4, "four")):
            occ = 3 if w == "one" else 1
            self.until(w, occ); self.play(GrowFromEdge(bars[k], DOWN), FadeIn(blabs[k]), run_time=0.35)
        self.until("peak"); self.point(VGroup(bars[2], blabs[2]))
        lead = T("money leads by 2 quarters", 26, OK).move_to(card_pos)
        self.until("leads"); self.play(FadeIn(lead), run_time=0.3)
        self.hold()

        # ---- 9. variable lags ----
        self.unpoint()
        self.play(*self.step(9), FadeOut(lead), run_time=0.3)
        ep = VGroup(T("episode A: output 2 quarters behind", 22, SOFT), T("episode B: output 3 quarters behind", 22, SOFT)
                    ).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(card_pos + np.array([0, 0.15, 0]))
        self.until("second"); self.play(FadeIn(ep), run_time=0.4)
        new_b, new_l = {}, {}
        for k in range(1, 5):
            new_b[k] = Rectangle(width=0.55, height=bc(k, prho[k])[1] - bc(k, 0)[1], fill_color=ORANGE if k in (2, 3) else ACCENT,
                                 fill_opacity=0.9, stroke_width=0).move_to(bc(k, 0), aligned_edge=DOWN)
            new_l[k] = MathTex(f"{prho[k]:.2f}", font_size=26, color=INK).next_to(new_b[k], UP, buff=0.08)
        self.until("Pool")
        self.play(FadeOut(VGroup(bars[0], blabs[0])), *[Transform(bars[k], new_b[k]) for k in range(1, 5)],
                  *[Transform(blabs[k], new_l[k]) for k in range(1, 5)], run_time=1.0)
        self.until("point", 2); self.point(VGroup(bars[2], bars[3], blabs[2], blabs[3]))
        flat = T("lower, flatter peak", 24, OK).next_to(ep, DOWN, buff=0.2)
        self.until("lower"); self.play(FadeIn(flat), run_time=0.3)
        self.hold()

        # ---- 10. Friedman and Schwartz ----
        self.unpoint()
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        fs = VGroup(T("Friedman and Schwartz (1963)", 34, ACCENT),
                    T("almost 100 years of US data: money growth leads output, \u201cwith a long lead\u201d", 28),
                    T("slide 11: money causes output, after long and variable lags", 28, WARM)).arrange(DOWN, buff=0.4).move_to(UP * 0.9)
        ship = VGroup(T("like steering a big ship (Mankiw, ch. 18)", 26, SOFT),
                      T("monetary policy reaches spending after about six months: the outside lag", 26),
                      T("and the delay is hard to predict", 26)).arrange(DOWN, buff=0.25).next_to(fs, DOWN, buff=0.6)
        src = T("Walsh, ch. 1, p. 9; slide 11", 20, SOFT).to_corner(DL, buff=0.3)
        self.until("Friedman"); self.play(FadeIn(fs[0]), FadeIn(src), run_time=0.4)
        self.until("Almost"); self.play(FadeIn(fs[1]), run_time=0.4); self.point(fs[1])
        self.until("conclusion"); self.play(FadeIn(fs[2]), run_time=0.4); self.point(fs[2])
        self.until("Mankiw"); self.unpoint(); self.play(FadeIn(ship[0]), run_time=0.4)
        self.until("six"); self.play(FadeIn(ship[1]), run_time=0.4); self.point(ship[1])
        self.until("delay"); self.play(FadeIn(ship[2]), run_time=0.4)
        self.hold()

        # ---- 11. Walsh Fig. 1.7 and "not proof" ----
        self.unpoint()
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        rows11 = Table([[r"\text{period}", r"\text{detrended money and output (US)}"],
                        [r"\text{1960 -- early 1980s}", r"\text{money slowdowns lead most downturns}"],
                        [r"\text{after 1982}", r"\text{pattern not so apparent}"]], widths=[4.2, 7.2], row_h=0.75, size=34, head_size=30)
        rows11.move_to(UP * 0.7)
        src11 = T("Walsh, ch. 1, p. 10, Fig. 1.7 (M2 and real GDP, HP-filtered, 1960–2015)", 20, SOFT).to_corner(DL, buff=0.3)
        rain = VGroup(T("suggestive, not proof:", 28, WARM),
                      T("a weather forecast moves before the rain, but doesn't cause it", 28)).arrange(DOWN, buff=0.2).move_to(DOWN * 1.9)
        self.until("figure"); self.play(FadeIn(rows11.row(0)), FadeIn(rows11.rule), FadeIn(src11), run_time=0.4)
        self.until("Money", 2); self.play(FadeIn(rows11.row(1)), run_time=0.4); self.point(rows11.cells[1][1])
        self.until("After"); self.play(FadeIn(rows11.row(2)), run_time=0.4); self.point(rows11.cells[2][1])
        self.until("suggestive"); self.unpoint(); self.play(FadeIn(rain[0]), run_time=0.4)
        self.until("weather"); self.play(FadeIn(rain[1]), run_time=0.4)
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        p1 = VGroup(T("Now you can measure who moves first:", 30),
                    M(r"\rho_k=\text{corr}(y_t,\ m_{t-k})", r"\quad\text{the lag with the largest } \rho_k", size=40)
                    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        p2 = T("But moving first is not causing.", 30, WARM)
        nxt = T("Next: could output be causing money?", 28, SOFT)
        end = VGroup(p1, p2, nxt).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(DOWN * 0.3)
        self.until("Now"); self.play(FadeIn(p1, shift=UP * 0.1), run_time=0.5)
        self.until("moving"); self.play(FadeIn(p2), run_time=0.4)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.4)
        self.hold(1.0)


class Reverse(Lesson):
    """C2 (note §3.1–3.5, lab lesson 3 Watch screen, lecture 1.3 clip 2). Illustrative unless cited. Firstbank: deposit 1,000, rr = 0.2,
    reserves 200, loan 800 → money 1,800; chain 1,000, 800, 640, 512 … → 1,000/0.2 = 5,000 (Mankiw ch. 4 pp. 88–90). Outside money
    (central bank: currency, reserves = base B) vs inside money (bank deposits) (Walsh pp. 10–11); M = (cr+1)/(cr+rr) B (Mankiw p. 93).
    1929 → 1933: base 7.1 → 8.4 (+18%), money 26.5 → 19.0 (−28%), deposits 22.6 → 13.5 (−40%) (Mankiw ch. 4 p. 97, Table 4-2).
    Rate target: M = kY, k = 0.5: Y 100, 102, 104 → M 50, 51, 52. Banks lend ahead: m_t = y_{t+2} with clip 1's output cycle →
    money 0, 1, 2, 1, 0, −1, −2, −1 (clip 1's money): ρ = 0, 0.67, 1. King–Plosser split at lag 2: d = y (Σ 12, ρ 1), b = ±1 (Σ 0, ρ 0),
    m = b + d (Σ 12, Σm² 20, ρ = 12/√240 = 0.77). Coleman (1996) and "suggestive … cannot be decisive" (Walsh pp. 11–12)."""
    TITLE = "Could output be causing money?"
    REF = "1.3 c2"
    STEPS = [
        "Puzzle: money leads output by two quarters. Who is causing whom?",
        "Tempting: money moved first, so it is the cause. Slide 11 disagrees.",
        "Where money comes from: a bank keeps 20% and lends 800. Money: 1,800.",
        "The chain: 1,000 + 800 + 640 + … = 1,000 / 0.2 = 5,000.",
        "Outside money (the central bank's) and inside money (bank deposits).",
        "1929–33: the base rose 18%, money fell 28%. Inside money fell.",
        "Channel 1, a rate target: money demand M = kY, so money follows output.",
        "Channel 2, banks lend ahead: money now = output two quarters on.",
        "Two stories, one table: ρ = 0, 0.67, 1 either way.",
        "Pause: if banks drive the link, which money tracks output?",
        "King–Plosser: inside ρ = 1, outside 0, total 0.77.",
        "Not settled: Coleman (1996); Walsh: suggestive, not decisive.",
        "Now you can explain how money can lead output without causing it.",
    ]
    SAY = [
        "Here's where clip one left us. Money leads output by two quarters: the correlation peaks at lag two, at one. Friedman "
        "and Schwartz read that as money causing output. But could output be causing money?",
        "The tempting answer: money moved first, so money must be the cause. That's the old trap: after this, therefore because "
        "of this. Slide eleven says the timing may be reverse causality. Expected output rises, so money rises first.",
        "To see how, ask where money comes from. A household deposits a thousand dollars at a bank. The bank keeps twenty percent "
        "as reserves, two hundred, and lends out eight hundred. The depositor still has a thousand, and the borrower has eight "
        "hundred to spend. Money is now eighteen hundred. Banks create money.",
        "And it goes on. The eight hundred is deposited at a second bank, which lends six hundred forty, and the next lends five "
        "hundred twelve. Add it all up, and the thousand turns into five thousand of deposits: a thousand divided by the reserve "
        "share, point two.",
        "So money comes in two kinds. Outside money is what the central bank owes: currency, and banks' reserves. Together, that's "
        "the base. Inside money is what banks owe: your deposits. The central bank sets the base. Banks and households decide how "
        "much money it becomes.",
        "The Great Depression shows the difference. From nineteen twenty nine to nineteen thirty three, the central bank's base "
        "rose eighteen percent. Yet money fell twenty eight percent, because deposits fell forty percent, as thousands of banks "
        "failed. The fall was inside money.",
        "Now the first channel. Most central banks set an interest rate, not the money stock. At that rate, people want money "
        "equal to a share, kay, of output: here, one half. When output goes from a hundred, to a hundred and two, to a hundred and "
        "four, money must go from fifty, to fifty one, to fifty two. Money follows output, with no change in policy.",
        "The second channel makes money move first. A firm expects its sales to rise in two quarters. It borrows now, and the loan "
        "becomes a deposit. So money today equals output two quarters ahead. Take the output cycle from clip one, and read each "
        "money value two rows down.",
        "Look at the money column: zero, one, two, one, zero, minus one, minus two, minus one. It's exactly the money of clip one. "
        "So the correlations are the same: zero, point six seven, one. In the first story, money causes output. In the second, "
        "output causes money. Same table.",
        "So how could we tell them apart? Pause and predict. If banks drive the link, which part of money should track output: "
        "inside money, or outside money? Think for three seconds.",
        "Inside money. Here is the split, two quarters back. Inside money matches output exactly: its correlation is one. Outside "
        "money moves for other reasons: its products add up to zero. Total money still correlates point seven seven, but only "
        "through its inside part. That's King and Plosser's test. In US data, inside money is more correlated with output than "
        "outside money.",
        "But it's not settled. Coleman found that a model where banks respond to the economy makes money follow output, while in "
        "the data, money leads it. And Walsh's verdict: simple correlations are suggestive, but they cannot be decisive.",
        "Now you can explain how money can move first without being the cause: banks lend ahead of booms. Next: the Granger test. "
        "Does money's past still help predict output, once output's own past is known?",
    ]

    def construct(self):
        self.begin()
        ORANGE = WARM
        # ---- numbers (checked) ----
        ys = [mq(t - 2) for t in range(1, 11)]            # y_1 .. y_10 (the cycle continues)
        assert ys[:8] == [-2, -1, 0, 1, 2, 1, 0, -1] and ys[8:] == [-2, -1]
        ms = [ys[t + 1] for t in range(1, 9)]                 # m_t = y_{t+2}
        assert ms == CYC
        chain = [1000 * 0.8 ** i for i in range(3)]
        assert [round(c) for c in chain] == [1000, 800, 640] and round(1000 / 0.2) == 5000 and round(640 * 0.8) == 512
        assert round(8.4 / 7.1 - 1, 2) == 0.18 and round(19.0 / 26.5 - 1, 2) == -0.28 and round(13.5 / 22.6 - 1, 2) == -0.40
        d2, b2 = ys[:8], [1, -1] * 4
        m2 = [a + b for a, b in zip(d2, b2)]
        y8 = ys[:8]
        S = lambda x: sum(a * b for a, b in zip(y8, x))
        Q = lambda x: sum(v * v for v in x)
        assert (S(d2), S(b2), S(m2), Q(d2), Q(b2), Q(m2)) == (12, 0, 12, 12, 8, 20) and round(12 / np.sqrt(240), 2) == 0.77

        # ---- 1. puzzle (recall from clip 1) ----
        self.play(*self.step(1), run_time=0.6)
        rc = self.card("from clip 1: correlation of output with money k quarters earlier",
                       M(r"k = 0,\ 1,\ 2:\quad \rho_k = 0,\ 0.67,\ 1", size=40)).move_to(UP * 1.0)
        fwd = M(r"\Delta M_t", r"\;\longrightarrow\;", r"\Delta Y_{t+2}", size=56).move_to(DOWN * 0.9)
        fwd[0].set_color(ACCENT); fwd[2].set_color(ORANGE)
        fsl = T("Friedman and Schwartz: money causes output", 26, SOFT).next_to(fwd, DOWN, buff=0.3)
        rev = M(r"\Delta M_t", r"\;\longleftarrow\;", r"\Delta Y_{t+2}", size=56).move_to(fwd)
        rev[0].set_color(ACCENT); rev[2].set_color(ORANGE)
        q = T("output causing money?", 28, WARM).next_to(fwd, DOWN, buff=0.3)
        self.until("clip"); self.play(FadeIn(rc), run_time=0.5)
        self.until("lag"); self.point(rc[1][1])
        self.until("Friedman"); self.unpoint(); self.play(FadeIn(fwd), FadeIn(fsl), run_time=0.5)
        self.until("causing", 2); self.play(TransformMatchingTex(fwd, rev), FadeOut(fsl), FadeIn(q), run_time=0.8)
        self.hold()

        # ---- 2. wrong answer first ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.4)
        wrong = VGroup(T("money moved first", 32), M(r"\Rightarrow", size=48), T("money is the cause", 32)).arrange(RIGHT, buff=0.35)
        wrong.move_to(UP * 1.0)
        cross = Line(wrong.get_left() + LEFT * 0.1, wrong.get_right() + RIGHT * 0.1, color=BAD, stroke_width=6)
        latin = T("after this, therefore because of this", 26, BAD).next_to(wrong, DOWN, buff=0.35)
        s11 = self.card("slide 11: reverse causality (King and Plosser, 1984)",
                        M(r"\text{expected } \uparrow Y", r"\;\Rightarrow\;", r"\uparrow M", size=48)).move_to(DOWN * 1.6)
        self.until("first"); self.play(FadeIn(wrong), run_time=0.5)
        self.until("trap"); self.play(Create(cross), FadeIn(latin), run_time=0.5)
        self.until("eleven"); self.play(FadeIn(s11), run_time=0.5)
        self.until("Expected"); self.point(s11[1][1])
        self.hold()

        # ---- 3. Firstbank ----
        self.unpoint()
        self.play(*self.step(3), *self.clear_but(), run_time=0.4)
        bs = Table([[r"\text{Firstbank}", r"\text{assets}", r"\text{liabilities}"],
                    [r"\text{reserves}", "", ""], [r"\text{loans}", "", ""], [r"\text{deposits}", "", ""]],
                   widths=[3.0, 2.2, 2.6], row_h=0.7, size=40, head_size=32)
        bs.shift(UP * (1.6 - bs.cells[0][0].get_y()) + RIGHT * (-2.6 - bs.get_x()))
        dep = bs.make(3, 2, "1000"); res = bs.make(1, 1, "200", OK); loan = bs.make(2, 1, "800", ORANGE)
        rr_card = self.card("reserve share", M(r"rr = 20\%", size=40)).move_to(np.array([4.4, 1.2, 0]))
        money = M(r"\text{money}", "=", "1000", "+", "800", "=", "1800", size=50).move_to(DOWN * 1.9)
        money[2].set_color(INK); money[4].set_color(ORANGE); money[6].set_color(WARM)
        self.until("deposits"); self.play(FadeIn(bs), FadeIn(dep), run_time=0.5); self.point(dep)
        self.until("reserves"); self.play(FadeIn(res), FadeIn(rr_card), run_time=0.4); self.point(res, inputs=[rr_card[1][1]])
        self.until("lends"); self.play(FadeIn(loan), run_time=0.4); self.point(loan)
        self.until("still"); self.point(dep)
        self.until("eighteen"); self.play(FadeIn(money), run_time=0.5); self.point(money[6], inputs=[money[2], money[4]])
        create = T("banks create money", 30, OK).next_to(money, DOWN, buff=0.3)
        self.until("create"); self.play(FadeIn(create), run_time=0.3)
        self.hold()

        # ---- 4. the chain ----
        self.unpoint()
        self.play(*self.step(4), *self.clear_but(), run_time=0.4)
        ch = Table([[r"\text{bank}", r"\text{deposit}", r"\text{reserve}", r"\text{loan}"],
                    [r"\text{1st}", "1000", "200", "800"], [r"\text{2nd}", "", "", ""], [r"\text{3rd}", "", "", ""],
                    [r"\dots", "", "", ""], [r"\text{all}", "", "", ""]],
                   widths=[1.8, 2.2, 2.2, 2.0], row_h=0.62, size=38, head_size=30)
        ch.shift(UP * (1.75 - ch.cells[0][0].get_y()) + RIGHT * (-2.6 - ch.get_x()))
        ch.cells[1][3].set_color(ORANGE)
        self.play(FadeIn(ch), run_time=0.5)
        r2 = [ch.make(2, 1, "800"), ch.make(2, 2, "160"), ch.make(2, 3, "640", ORANGE)]
        r3 = [ch.make(3, 1, "640"), ch.make(3, 2, "128"), ch.make(3, 3, "512", ORANGE)]
        r4 = [ch.make(4, c, r"\dots", SOFT) for c in (1, 2, 3)]
        tot = [ch.make(5, 1, "5000", WARM), ch.make(5, 2, "1000"), ch.make(5, 3, "4000")]
        arr = CurvedArrow(ch.cells[1][3].get_right() + RIGHT * 0.1, r2[0].get_right() + RIGHT * 0.15 + UP * 0.05, angle=-TAU / 6,
                          color=SOFT, stroke_width=3)
        self.until("second"); self.play(FadeIn(VGroup(*r2[:2])), Create(arr), run_time=0.5)
        self.until("forty"); self.play(FadeIn(r2[2]), run_time=0.3); self.point(r2[2])
        self.until("twelve"); self.play(FadeIn(VGroup(*r3)), run_time=0.4); self.point(r3[2])
        self.until("Add"); self.unpoint(); self.play(FadeIn(VGroup(*r4)), FadeIn(VGroup(*tot)), FadeOut(arr), run_time=0.5)
        geo = M(r"\frac{1000}{rr}", "=", r"\frac{1000}{0.2}", "=", "5000", size=46).move_to(np.array([4.6, -0.2, 0]))
        geo[4].set_color(WARM)
        self.until("turns"); self.point(tot[0])
        self.until("divided"); self.play(FadeIn(geo), run_time=0.5); self.point(geo[4], inputs=[ch.cells[1][1], geo[2]])
        self.hold()

        # ---- 5. outside and inside money ----
        self.unpoint()
        self.play(*self.step(5), *self.clear_but(), run_time=0.4)
        io = Table([[r"\text{piece}", r"\text{owed by}", r"\text{kind}"],
                    [r"\text{currency}", r"\text{central bank}", r"\text{outside}"],
                    [r"\text{reserves}", r"\text{central bank}", r"\text{outside}"],
                    [r"\text{deposits}", r"\text{banks}", r"\text{inside}"]],
                   widths=[3.0, 3.8, 2.6], row_h=0.72, size=38, head_size=32)
        io.shift(UP * (1.6 - io.cells[0][0].get_y()) - RIGHT * io.get_x())
        for r in (1, 2):
            io.cells[r][2].set_color(ACCENT)
        io.cells[3][2].set_color(ORANGE)
        mult = M(r"M", "=", r"\frac{cr + 1}{cr + rr}", r"\,B", size=48).move_to(DOWN * 1.75 + LEFT * 2.4)
        who = VGroup(T("B: set by the central bank", 24, ACCENT), T("rr: banks;  cr: households", 24, ORANGE)
                     ).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(mult, RIGHT, buff=0.7)
        src5 = T("Walsh, ch. 1, pp. 10–11; Mankiw, ch. 4, pp. 92–93", 20, SOFT).to_corner(DL, buff=0.3)
        self.play(FadeIn(io.row(0)), FadeIn(io.rule), FadeIn(src5), run_time=0.4)
        self.until("Outside"); self.play(FadeIn(io.row(1)), FadeIn(io.row(2)), run_time=0.5)
        self.point(VGroup(io.cells[1][2], io.cells[2][2]))
        self.until("base"); self.unpoint()
        br = self.brace([io.row(1), io.row(2)], LEFT, label=M("B", size=40, color=ACCENT))
        self.until("Inside"); self.play(FadeIn(io.row(3)), run_time=0.4); self.point(io.cells[3][2])
        self.until("sets"); self.play(FadeIn(mult), FadeIn(who[0]), run_time=0.5); self.point(mult[3])
        self.until("households"); self.play(FadeIn(who[1]), run_time=0.4); self.point(mult[2])
        self.hold()

        # ---- 6. 1929–33 ----
        self.unpoint()
        self.play(*self.step(6), *self.clear_but(), run_time=0.4)
        dp = Table([[r"\text{US}", r"\text{Aug 1929}", r"\text{Mar 1933}", r"\text{change}"],
                    [r"\text{base } B", "7.1", "8.4", r"+18\%"],
                    [r"\text{money } M", "26.5", "19.0", r"-28\%"],
                    [r"\text{deposits}", "22.6", "13.5", r"-40\%"]],
                   widths=[3.2, 2.6, 2.6, 2.2], row_h=0.78, size=40, head_size=32)
        dp.shift(UP * (1.5 - dp.cells[0][0].get_y()) - RIGHT * dp.get_x())
        dp.cells[1][3].set_color(OK); dp.cells[2][3].set_color(BAD); dp.cells[3][3].set_color(BAD)
        src6 = T("billions of dollars; Mankiw, ch. 4, p. 97, Table 4-2 (from Friedman and Schwartz)", 20, SOFT).to_corner(DL, buff=0.3)
        self.until("Depression"); self.play(FadeIn(dp.row(0)), FadeIn(dp.rule), FadeIn(src6), run_time=0.4)
        self.until("base"); self.play(FadeIn(dp.row(1)), run_time=0.4)
        self.until("eighteen"); self.point(dp.cells[1][3], inputs=[dp.cells[1][1], dp.cells[1][2]])
        self.until("Yet"); self.play(FadeIn(dp.row(2)), run_time=0.4); self.point(dp.cells[2][3], inputs=[dp.cells[2][1], dp.cells[2][2]])
        self.until("deposits"); self.play(FadeIn(dp.row(3)), run_time=0.4); self.point(dp.cells[3][3], inputs=[dp.cells[3][1], dp.cells[3][2]])
        insd = T("the fall was inside money: bank deposits", 30, ORANGE).move_to(DOWN * 2.3)
        self.until("inside"); self.unpoint(); self.play(FadeIn(insd), run_time=0.4)
        self.hold()

        # ---- 7. channel 1: rate target ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.4)
        rt = Table([[r"\text{quarter}", r"\text{output } Y", r"\text{money } M"], ["1", "", ""], ["2", "", ""], ["3", "", ""]],
                   widths=[2.0, 2.4, 2.4], row_h=0.75, size=42, head_size=32)
        rt.shift(UP * (1.5 - rt.cells[0][0].get_y()) + RIGHT * (-3.0 - rt.get_x()))
        kc = self.card("money demand at the target rate", M(r"M = k\,Y,\quad k = 0.5", size=44)).move_to(np.array([4.0, 1.0, 0]))
        rate = T("interest rate: fixed at its target", 24, SOFT).next_to(kc, DOWN, buff=0.35)
        Yv, Mv = ["100", "102", "104"], ["50", "51", "52"]
        yc = [rt.make(r, 1, Yv[r - 1], ORANGE) for r in (1, 2, 3)]
        mc = [rt.make(r, 2, Mv[r - 1], ACCENT) for r in (1, 2, 3)]
        self.until("interest"); self.play(FadeIn(rate), run_time=0.4)
        self.until("share"); self.play(FadeIn(kc), run_time=0.4); self.point(kc[1][1])
        self.until("hundred"); self.unpoint(); self.play(FadeIn(rt.row(0)), FadeIn(rt.rule), FadeIn(VGroup(*[rt.cells[r][0] for r in (1, 2, 3)])), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(c) for c in yc], lag_ratio=0.5), run_time=1.2)
        self.until("fifty"); self.play(LaggedStart(*[FadeIn(c) for c in mc], lag_ratio=0.5), run_time=1.4)
        self.point(mc[2], inputs=[yc[2]])
        fol = T("money follows output: no change in policy", 28, OK).move_to(DOWN * 2.2)
        self.until("follows"); self.unpoint(); self.play(FadeIn(fol), run_time=0.4)
        self.hold()

        # ---- 8. channel 2: banks lend ahead ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.4)
        rows8 = [["t", "y_t", r"m_t = y_{t+2}"]] + [[str(t), str(ys[t - 1]), ""] for t in range(1, 11)]
        tb = Table(rows8, widths=[0.9, 1.2, 2.4], row_h=0.42, size=30, head_size=28)
        tb.shift(UP * (1.95 - tb.cells[0][0].get_y()) + RIGHT * (-3.9 - tb.get_x()))
        for r in range(1, 11):
            tb.cells[r][1].set_color(ORANGE)
        for r in (9, 10):
            tb.cells[r][0].set_color(SOFT); tb.cells[r][1].set_color(SOFT)
        story = VGroup(T("a firm expects sales to rise in 2 quarters", 24),
                       T("it borrows now: the loan becomes a deposit", 24),
                       M(r"m_t = y_{t+2}", size=46, color=ACCENT)).arrange(DOWN, buff=0.3).move_to(np.array([3.3, 0.9, 0]))
        self.until("expects"); self.play(FadeIn(story[0]), run_time=0.4)
        self.until("borrows"); self.play(FadeIn(story[1]), run_time=0.4)
        self.until("equals"); self.play(FadeIn(story[2]), run_time=0.4); self.point(story[2])
        self.until("Take"); self.unpoint(); self.play(FadeIn(tb), run_time=0.5)
        mcells = [tb.make(r, 2, str(ms[r - 1]), ACCENT) for r in range(1, 9)]
        self.until("read")
        a1 = Arrow(tb.cells[3][1].get_right(), mcells[0].get_left() + DOWN * 0.05, buff=0.12, color=SOFT, stroke_width=4,
                   max_tip_length_to_length_ratio=0.15)
        self.play(GrowArrow(a1), FadeIn(mcells[0]), run_time=0.6)
        self.point(mcells[0], inputs=[tb.cells[3][1]])
        self.play(FadeOut(a1), LaggedStart(*[FadeIn(c) for c in mcells[1:]], lag_ratio=0.15), run_time=1.4)
        for r, c in enumerate(mcells, start=1):
            tb.put(r, 2, c)
        self.hold()

        # ---- 9. two stories, one table ----
        self.unpoint()
        self.play(*self.step(9), FadeOut(story), run_time=0.4)
        self.until("Look"); self.point(tb.column(2, range(1, 9)))
        clip1 = self.card("clip 1's money cycle", M(r"0,\ 1,\ 2,\ 1,\ 0,\ -1,\ -2,\ -1", size=36)).move_to(np.array([3.3, 1.5, 0]))
        self.until("exactly"); self.play(FadeIn(clip1), run_time=0.4)
        rr9 = M(r"\rho_0,\ \rho_1,\ \rho_2", "=", r"0,\ 0.67,\ 1", size=42).move_to(np.array([3.3, 0.1, 0]))
        rr9[2].set_color(WARM)
        self.until("correlations"); self.play(FadeIn(rr9), run_time=0.4); self.point(rr9[2])
        st = Table([["", r"\text{1st story}", r"\text{2nd story}"],
                    [r"\text{cause}", r"\text{money}", r"\text{exp. output}"],
                    [r"\text{first}", r"\text{money}", r"\text{money}"]],
                   widths=[1.6, 2.4, 2.6], row_h=0.6, size=30, head_size=28).move_to(np.array([3.3, -1.9, 0]))
        self.until("first"); self.unpoint(); self.play(FadeIn(st.row(0)), FadeIn(st.rule), FadeIn(st.row(1)), FadeIn(st.row(2)), run_time=0.5)
        self.point(st.cells[1][1])
        self.until("second"); self.point(st.cells[1][2])
        self.until("Same"); self.point(rr9[2])
        self.hold()

        # ---- 10. pause and predict ----
        self.unpoint()
        self.play(*self.step(10), *self.clear_but(), run_time=0.4)
        qq = VGroup(T("If banks drive the link,", 34), T("which money tracks later output?", 34),
                    VGroup(T("inside (deposits)", 32, ORANGE), T("or", 30, SOFT), T("outside (the base)", 32, ACCENT)).arrange(RIGHT, buff=0.4)
                    ).arrange(DOWN, buff=0.45).move_to(UP * 0.4)
        self.until("tell"); self.play(FadeIn(qq[0]), FadeIn(qq[1]), run_time=0.5)
        self.until("inside"); self.play(FadeIn(qq[2]), run_time=0.4)
        self.hold(-0.3)
        self.countdown(3, where=np.array([0, -2.3, 0]))

        # ---- 11. King and Plosser ----
        self.play(*self.step(11), FadeOut(qq), run_time=0.4)
        rows11 = [["t", "y_t", "d_{t-2}", "b_{t-2}", "m_{t-2}"]] + \
                 [[str(t), str(y8[t - 1]), str(d2[t - 1]), str(b2[t - 1]), str(m2[t - 1])] for t in range(1, 9)] + \
                 [[r"\Sigma\,y\times", "", "12", "0", "12"]]
        kp = Table(rows11, widths=[1.3, 1.0, 1.25, 1.25, 1.35], row_h=0.42, size=30, head_size=28)
        kp.shift(UP * (1.95 - kp.cells[0][0].get_y()) + RIGHT * (-3.6 - kp.get_x()))
        for r in range(1, 9):
            kp.cells[r][1].set_color(INK); kp.cells[r][2].set_color(ORANGE); kp.cells[r][3].set_color(ACCENT); kp.cells[r][4].set_color(OK)
        for c in (2, 3, 4):
            kp.cells[9][c].set_color(WARM)
        lg = VGroup(T("d: inside money", 22, ORANGE), T("b: outside money", 22, ACCENT), T("m = b + d: total", 22, OK)
                    ).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(np.array([3.6, 1.6, 0]))
        res = VGroup(M(r"\rho_2^{\,\text{inside}}", "=", r"\tfrac{12}{\sqrt{12\cdot 12}}", "=", "1", size=38),
                     M(r"\rho_2^{\,\text{outside}}", "=", r"\tfrac{0}{\sqrt{12\cdot 8}}", "=", "0", size=38),
                     M(r"\rho_2^{\,\text{total}}", "=", r"\tfrac{12}{\sqrt{12\cdot 20}}", "=", "0.77", size=38)
                     ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(np.array([3.6, -0.9, 0]))
        for r_ in res:
            r_[4].set_color(WARM)
        self.until("split"); self.play(FadeIn(kp.row(0)), FadeIn(kp.rule), *[FadeIn(kp.row(r)) for r in range(1, 9)], FadeIn(lg), run_time=0.6)
        self.until("exactly"); self.play(FadeIn(kp.cells[9][0]), FadeIn(kp.cells[9][2]), FadeIn(res[0]), run_time=0.4)
        self.point(res[0][4], inputs=[kp.cells[9][2]])
        self.until("zero"); self.play(FadeIn(kp.cells[9][3]), FadeIn(res[1]), run_time=0.4)
        self.point(res[1][4], inputs=[kp.cells[9][3]])
        self.until("Total"); self.play(FadeIn(kp.cells[9][4]), FadeIn(res[2]), run_time=0.4)
        self.point(res[2][4], inputs=[kp.cells[9][4]])
        self.until("King"); self.unpoint()
        kpf = T("US data: inside money more correlated with output", 22, OK).next_to(res, DOWN, buff=0.35)
        self.until("US"); self.play(FadeIn(kpf), run_time=0.4)
        self.hold()

        # ---- 12. not settled ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.4)
        col = VGroup(T("Coleman (1996): a model where banks respond to the economy", 28),
                     T("model: money follows output", 28, ACCENT),
                     T("data: money (M2) leads output", 28, ORANGE)).arrange(DOWN, buff=0.35).move_to(UP * 0.9)
        wv = VGroup(T("Walsh: simple plots and correlations are", 30),
                    T("suggestive, but they cannot be decisive", 30, WARM)).arrange(DOWN, buff=0.2).move_to(DOWN * 1.8)
        src12 = T("Walsh, ch. 1, pp. 11–12", 20, SOFT).to_corner(DL, buff=0.3)
        self.until("Coleman"); self.play(FadeIn(col[0]), FadeIn(src12), run_time=0.4)
        self.until("follow"); self.play(FadeIn(col[1]), run_time=0.4); self.point(col[1])
        self.until("leads"); self.play(FadeIn(col[2]), run_time=0.4); self.point(col[2])
        self.until("verdict"); self.unpoint(); self.play(FadeIn(wv), run_time=0.5)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        p1 = VGroup(T("Now you can explain how money can move first", 30),
                    T("without being the cause: banks lend ahead of booms.", 30)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        p2 = M(r"m_t = y_{t+2}\ \text{ gives the same table as }\ y_t = m_{t-2}", size=40)
        nxt = T("Next: the Granger test. Does money's past help predict output, given output's own past?", 24, SOFT)
        end = VGroup(p1, p2, nxt).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(DOWN * 0.3)
        self.until("Now"); self.play(FadeIn(p1, shift=UP * 0.1), run_time=0.5)
        self.until("banks"); self.play(FadeIn(p2), run_time=0.4)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.4)
        self.hold(1.0)


class Granger(Lesson):
    """C3 (note §4.1–4.5, lab lesson 4 Watch screen, lecture 1.3 clip 3). Illustrative. Output cycle y = −2,−1,0,1,2,1,0,−1 (y₀ = −1),
    y_{t−1} = −1,−2,−1,0,1,2,1,0: Σy² = 12, S_yy = 12, S_y = Σy y₁ = 8 → b̂ = 0.67, SSE_R = 60/9 = 6.67.
    World A (money drives, y_t = m_{t−2}): m_{t−1} = −1,0,1,2,1,0,−1,−2: S_mm 12, S_ym 0, S_m 8 → b̂ = â = 0.67, SSE_U = 12 − 5.33 − 5.33 = 1.33 (−80%).
    World B (money follows, m = y + u, u = ±1): m_{t−1} = 0,−3,0,−1,2,1,2,−1: S_mm 20, S_ym 12, S_m 8 → ρ₁ = 8/√240 = 0.52, slope 0.4;
    normal equations 8 = 12b + 12a, 8 = 12b + 20a → a = 0, b = 0.67, SSE 6.67 → 6.67. Sources: slide 13; Walsh ch. 1 p. 13 (definition, eq. 1.2);
    Verbeek ch. 2 p. 8 (normal equations)."""
    TITLE = "Does money's past help predict output?"
    REF = "1.3 c3"
    STEPS = [
        "Puzzle: in two worlds, money last quarter goes with output now.",
        "Own past first: regress output on output last quarter.",
        "The forecast misses: sum of squared errors, SSE = 6.67.",
        "Granger: does money's past help beyond output's own past?",
        "Two coefficients: both partial derivatives zero → normal equations.",
        "World A, money drives output: five sums from the table.",
        "Solve: b₁ = 0.67 and a₁ = 0.67.",
        "Adding money's past: SSE 6.67 → 1.33, a fall of 80%.",
        "World B, money follows output: alone, money's slope is 0.4.",
        "Pause: with output's past held fixed, money's coefficient?",
        "Subtract the equations: a₁ = 0. SSE stays 6.67.",
        "Money's past was output's past plus noise: no news.",
        "Now you can run a Granger regression by hand.",
    ]
    SAY = [
        "Here are two worlds. In both, money last quarter goes with output this quarter: the correlation is point six seven in world "
        "ay, and point five two in world B. So, does money's past help predict output, in both worlds?",
        "Start without money. Forecast output from its own last value. Each column averages zero, so the best slope is the sum of "
        "products, eight, over the sum of squares, twelve. That's point six seven: two thirds of last quarter's gap carries over.",
        "Now the forecast errors: output minus point six seven times output last quarter. Square them and add them up. The sum of "
        "squared errors is six point six seven. That's our yardstick.",
        "Granger's idea, brought into the money debate by Sims: money Granger causes output if money's past helps predict output, "
        "beyond output's own past. So we compare two equations. The restricted one leaves money out. The unrestricted one adds money "
        "last quarter, with a coefficient, ay one.",
        "Now we choose two coefficients at once. The sum of squared errors is a bowl in b one and ay one. At the bottom, both partial "
        "derivatives are zero. That gives two equations, the normal equations, built from five sums.",
        "World ay: money drives output, two quarters later. Here's money last quarter. The sums: twelve and twelve for the squares, "
        "zero for the overlap of the two pasts, and eight and eight for output with each past.",
        "Put them in. With zero overlap, each equation has one unknown. Eight equals twelve b one, so b one is point six seven. "
        "And eight equals twelve ay one, so ay one is point six seven too.",
        "How much better is the forecast? The sum of squared errors is twelve, minus point six seven times eight, minus point six "
        "seven times eight: one point three three. Down from six point six seven: a fall of eighty percent. Money's past helps.",
        "World B: money follows output. The central bank sets a rate, so money moves with output, plus some noise. Look at money "
        "alone: the correlation is point five two, and the slope is point four. Money seems to help. But wait.",
        "Pause and predict. Put output's past in the equation too. What happens to money's coefficient? Think for three seconds.",
        "The sums: twelve, twenty, an overlap of twelve, eight and eight. Subtract the first equation from the second. Eight minus "
        "eight is zero, so zero equals eight ay one: ay one is zero. Then b one is point six seven, and the sum of squared errors "
        "stays at six point six seven.",
        "Why? Money last quarter is just output last quarter, plus noise. The forecast already uses output last quarter, and the "
        "noise predicts nothing. So money brings no news. That's what marginal predictive content means.",
        "Now you can run a Granger regression by hand: forecast from own past, add money's past, and compare the errors. Next: how "
        "big must the fall be before we believe it?",
    ]

    def construct(self):
        self.begin()
        ORANGE = WARM
        # ---- numbers (checked) ----
        y = [mq(t - 2) for t in range(1, 9)]
        y1 = [mq(t - 3) for t in range(1, 9)]
        mA = [mq(t - 1) for t in range(1, 9)]
        u = [1, -1] * 4
        mB = [a + b for a, b in zip(y1, u)]
        dot = lambda a, b: sum(p * q for p, q in zip(a, b))
        assert y == [-2, -1, 0, 1, 2, 1, 0, -1] and y1 == [-1, -2, -1, 0, 1, 2, 1, 0]
        assert mA == [-1, 0, 1, 2, 1, 0, -1, -2] and mB == [0, -3, 0, -1, 2, 1, 2, -1]
        assert (dot(y, y), dot(y1, y1), dot(y, y1)) == (12, 12, 8)
        assert (dot(mA, mA), dot(y1, mA), dot(y, mA)) == (12, 0, 8)
        assert (dot(mB, mB), dot(y1, mB), dot(y, mB)) == (20, 12, 8)
        b = 8 / 12
        err = [yy - b * z for yy, z in zip(y, y1)]
        assert round(sum(e * e for e in err), 2) == 6.67 and round(12 - 2 * b * 8, 2) == 1.33
        assert round(8 / np.sqrt(12 * 12), 2) == 0.67 and round(8 / np.sqrt(12 * 20), 2) == 0.52 and 8 / 20 == 0.4
        f2 = lambda v: (f"{v:.2f}".rstrip("0").rstrip(".") if abs(v - round(v)) > 1e-9 else str(int(round(v)))).replace("-", "-")

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        wa = self.card("world A", M(r"\text{corr}(y_t,\ m_{t-1}) = 0.67", size=40)).move_to(np.array([-3.3, 0.9, 0]))
        wb = self.card("world B", M(r"\text{corr}(y_t,\ m_{t-1}) = 0.52", size=40)).move_to(np.array([3.3, 0.9, 0]))
        qq = T("Does money's past help predict output in both?", 32, WARM).move_to(DOWN * 1.4)
        self.until("correlation"); self.play(FadeIn(wa), run_time=0.4); self.point(wa[1][1])
        self.until("B"); self.play(FadeIn(wb), run_time=0.4); self.point(wb[1][1])
        self.until("help"); self.unpoint(); self.play(FadeIn(qq), run_time=0.4)
        self.hold()

        # ---- 2. own past: b1 ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.4)
        rows = [["t", "y_t", "y_{t-1}", "y_t\\,y_{t-1}", "y_{t-1}^2"]] + \
               [[str(t), str(y[t - 1]), str(y1[t - 1]), "", ""] for t in range(1, 9)] + [[r"\Sigma", "", "", "", ""]]
        tb = Table(rows, widths=[0.9, 1.1, 1.4, 1.8, 1.5], row_h=0.42, size=30, head_size=28)
        tb.shift(UP * (1.95 - tb.cells[0][0].get_y()) + RIGHT * (-3.4 - tb.get_x()))
        for r in range(1, 9):
            tb.cells[r][1].set_color(ORANGE)
        ar1 = self.card("own past only", M(r"y_t = b_1\, y_{t-1} + e_t", size=40)).move_to(np.array([3.6, 1.4, 0]))
        prod = [tb.make(r, 3, str(y[r - 1] * y1[r - 1])) for r in range(1, 9)]
        sq = [tb.make(r, 4, str(y1[r - 1] ** 2)) for r in range(1, 9)]
        s3, s4 = tb.make(9, 3, "8", WARM), tb.make(9, 4, "12", WARM)
        bh = M(r"\hat b_1", "=", r"\frac{8}{12}", "=", "0.67", size=48).move_to(np.array([3.6, -0.9, 0]))
        bh[4].set_color(WARM)
        self.until("Forecast"); self.play(FadeIn(ar1), FadeIn(tb), run_time=0.5)
        self.until("products"); self.play(LaggedStart(*[FadeIn(c) for c in prod], lag_ratio=0.1), FadeIn(s3), run_time=0.8)
        self.point(s3, inputs=[VGroup(*prod)])
        self.until("squares"); self.play(LaggedStart(*[FadeIn(c) for c in sq], lag_ratio=0.1), FadeIn(s4), run_time=0.8)
        self.point(s4, inputs=[VGroup(*sq)])
        self.until("That's"); self.play(FadeIn(bh), run_time=0.4); self.point(bh[4], buff=0.05, inputs=[s3, s4])
        self.hold()

        # ---- 3. errors, SSE ----
        self.unpoint()
        self.play(*self.step(3), *self.clear_but(ar1, bh), run_time=0.4)
        rows3 = [["t", "y_t", "y_{t-1}", r"0.67\,y_{t-1}", "e_t", "e_t^2"]] + \
                [[str(t), str(y[t - 1]), str(y1[t - 1]), "", "", ""] for t in range(1, 9)] + [[r"\text{SSE}", "", "", "", "", ""]]
        t3 = Table(rows3, widths=[1.3, 0.9, 1.2, 1.7, 1.3, 1.2], row_h=0.42, size=30, head_size=28)
        t3.shift(UP * (1.95 - t3.cells[0][0].get_y()) + RIGHT * (-3.2 - t3.get_x()))
        for r in range(1, 9):
            t3.cells[r][1].set_color(ORANGE)
        fc = [t3.make(r, 3, f"{b * y1[r - 1]:.2f}".replace("-0.00", "0.00").replace(".00", "")) for r in range(1, 9)]
        ec = [t3.make(r, 4, f"{err[r - 1]:.2f}".replace(".00", "")) for r in range(1, 9)]
        e2 = [t3.make(r, 5, f"{err[r - 1] ** 2:.2f}".replace(".00", "")) for r in range(1, 9)]
        sse = t3.make(9, 5, "6.67", WARM)
        self.play(ar1.animate.move_to(np.array([4.9, 1.4, 0])).scale(0.8), bh.animate.scale(0.7).move_to(np.array([4.9, 0.2, 0])), run_time=0.5)
        self.play(FadeIn(t3), run_time=0.4)
        self.until("errors"); self.play(LaggedStart(*[FadeIn(c) for c in fc], lag_ratio=0.08), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(c) for c in ec], lag_ratio=0.08), run_time=0.7)
        self.point(VGroup(*ec))
        self.until("Square"); self.play(LaggedStart(*[FadeIn(c) for c in e2], lag_ratio=0.08), run_time=0.7)
        self.until("six"); self.play(FadeIn(sse), run_time=0.3); self.point(sse, inputs=[VGroup(*e2)])
        yard = self.card("yardstick", M(r"\text{SSE}_R = 6.67", size=40)).move_to(np.array([4.9, -1.4, 0]))
        self.until("yardstick"); self.play(FadeIn(yard), run_time=0.4)
        self.hold()

        # ---- 4. Granger's idea ----
        self.unpoint()
        self.play(*self.step(4), *self.clear_but(), run_time=0.4)
        dfn = VGroup(T("Sims (1972), slide 13: money Granger-causes output", 28),
                     T("if money's past helps predict output, beyond output's own past", 28, ORANGE)
                     ).arrange(DOWN, buff=0.2).move_to(UP * 1.5)
        rlab = T("restricted", 26, SOFT); ulab = T("unrestricted", 26, SOFT)
        req = M(r"y_t", "=", r"b_1\, y_{t-1}", r"+\, e_t", size=50)
        ueq = M(r"y_t", "=", r"b_1\, y_{t-1}", r"+\, a_1\, m_{t-1}", r"+\, e_t", size=50)
        ueq[3].set_color(ACCENT)
        req.move_to(np.array([0.6, -0.4, 0])); rlab.next_to(req, LEFT, buff=0.5)
        ueq.move_to(np.array([0.9, -1.8, 0])); ulab.next_to(ueq, LEFT, buff=0.5)
        src4 = T("Walsh, ch. 1, p. 13, eq. 1.2 (with one lag of each)", 20, SOFT).to_corner(DL, buff=0.3)
        self.until("Granger"); self.play(FadeIn(dfn[0]), FadeIn(src4), run_time=0.5)
        self.until("beyond"); self.play(FadeIn(dfn[1]), run_time=0.4); self.point(dfn[1])
        self.until("restricted"); self.unpoint(); self.play(FadeIn(rlab), FadeIn(req), run_time=0.4)
        self.until("unrestricted"); self.play(FadeIn(ulab), TransformMatchingTex(req.copy(), ueq), run_time=0.9)
        self.until("coefficient"); self.point(ueq[3])
        self.hold()

        # ---- 5. normal equations ----
        self.unpoint()
        self.play(*self.step(5), *self.clear_but(), run_time=0.4)
        sfun = M(r"S(b_1, a_1)", "=", r"\textstyle\sum", r"\big(y_t - b_1 y_{t-1} - a_1 m_{t-1}\big)^2", size=46).move_to(UP * 1.4)
        foc = M(r"\frac{\partial S}{\partial b_1} = 0", r"\quad\text{and}\quad", r"\frac{\partial S}{\partial a_1} = 0", size=46).move_to(UP * 0.0)
        ne = M(r"S_y", "=", r"b_1 S_{yy}", "+", r"a_1 S_{ym}", r"\\", r"S_m", "=", r"b_1 S_{ym}", "+", r"a_1 S_{mm}", size=46).move_to(DOWN * 1.7)
        names = VGroup(M(r"S_{yy} = \textstyle\sum y_{t-1}^2,\ \ S_{mm} = \sum m_{t-1}^2,\ \ S_{ym} = \sum y_{t-1}m_{t-1}", size=30),
                       M(r"S_y = \textstyle\sum y_t\,y_{t-1},\ \ S_m = \sum y_t\,m_{t-1}", size=30)
                       ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.35).set_color(SOFT)
        self.until("bowl"); self.play(FadeIn(sfun), run_time=0.5); self.point(sfun[3])
        self.until("partial"); self.unpoint(); self.play(FadeIn(foc), run_time=0.5)
        self.until("normal"); self.play(TransformMatchingShapes(foc.copy(), ne), run_time=0.9); self.point(ne)
        self.until("five"); self.play(FadeIn(names), run_time=0.4)
        self.hold()

        # rule card kept on screen from here on
        necard = self.card("normal equations (Verbeek, ch. 2, p. 8)",
                           M(r"S_y = b_1 S_{yy} + a_1 S_{ym}", r"\\", r"S_m = b_1 S_{ym} + a_1 S_{mm}", size=32))
        necard.to_corner(DR, buff=0.45).shift(UP * 0.1)

        # ---- 6. world A table ----
        self.unpoint()
        self.play(*self.step(6), *self.clear_but(), run_time=0.4)
        rows6 = [["t", "y_t", "y_{t-1}", "m_{t-1}", r"y_{t-1}m_{t-1}", r"y_t\,m_{t-1}"]] + \
                [[str(t), str(y[t - 1]), str(y1[t - 1]), "", "", ""] for t in range(1, 9)] + [[r"\Sigma", "", "", "", "", ""]]
        t6 = Table(rows6, widths=[0.8, 1.0, 1.3, 1.4, 2.0, 1.7], row_h=0.42, size=30, head_size=26)
        t6.shift(UP * (1.95 - t6.cells[0][0].get_y()) + RIGHT * (-2.9 - t6.get_x()))
        for r in range(1, 9):
            t6.cells[r][1].set_color(ORANGE)
        mcol = [t6.make(r, 3, str(mA[r - 1]), ACCENT) for r in range(1, 9)]
        pc = [t6.make(r, 4, str(y1[r - 1] * mA[r - 1])) for r in range(1, 9)]
        qc = [t6.make(r, 5, str(y[r - 1] * mA[r - 1])) for r in range(1, 9)]
        sumA = VGroup(M(r"S_{yy} = 12,\ \ S_{mm} = 12", size=34), M(r"S_{ym} = 0", size=34, color=WARM),
                      M(r"S_y = 8,\ \ S_m = 8", size=34)).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(np.array([4.6, 0.5, 0]))
        cA = T("world A: money drives output", 24, ACCENT).next_to(sumA, UP, buff=0.3)
        self.until("drives"); self.play(FadeIn(t6), FadeIn(cA), FadeIn(necard), run_time=0.5)
        self.until("Here's"); self.play(LaggedStart(*[FadeIn(c) for c in mcol], lag_ratio=0.1), run_time=0.8)
        self.point(VGroup(*mcol))
        self.until("twelve"); self.play(FadeIn(sumA[0]), run_time=0.4); self.point(sumA[0])
        self.until("zero"); self.play(LaggedStart(*[FadeIn(c) for c in pc], lag_ratio=0.08), FadeIn(t6.make(9, 4, "0", WARM)), FadeIn(sumA[1]), run_time=0.7)
        self.point(sumA[1], inputs=[VGroup(*pc)])
        self.until("eight"); self.play(LaggedStart(*[FadeIn(c) for c in qc], lag_ratio=0.08), FadeIn(t6.make(9, 5, "8", WARM)), FadeIn(sumA[2]), run_time=0.7)
        self.point(sumA[2], inputs=[VGroup(*qc)])
        self.hold()

        # ---- 7. solve A ----
        self.unpoint()
        self.play(*self.step(7), *self.clear_but(necard), run_time=0.4)
        eA = M(r"8", "=", r"12\, b_1", "+", r"0\, a_1", r"\\", r"8", "=", r"0\, b_1", "+", r"12\, a_1", size=56).move_to(np.array([-2.4, 0.6, 0]))
        solA = VGroup(M(r"b_1 = \tfrac{8}{12} = 0.67", size=50), M(r"a_1 = \tfrac{8}{12} = 0.67", size=50, color=ACCENT)
                      ).arrange(DOWN, buff=0.4).move_to(np.array([-2.4, -1.9, 0]))
        rec = M(r"\text{from the table: } S_{yy} = S_{mm} = 12,\ S_{ym} = 0,\ S_y = S_m = 8", size=32, color=SOFT).move_to(UP * 2.0 + LEFT * 1.6)
        self.until("Put"); self.play(FadeIn(rec), FadeIn(eA), run_time=0.5); self.point(necard[1][1])
        self.until("overlap"); self.point(VGroup(eA[4], eA[8]))
        self.until("b", 2); self.unpoint(); self.play(FadeIn(solA[0]), run_time=0.4); self.point(solA[0], inputs=[eA[0], eA[2]])
        self.until("And"); self.play(FadeIn(solA[1]), run_time=0.4); self.point(solA[1], inputs=[eA[6], eA[10]])
        self.hold()

        # ---- 8. SSE falls ----
        self.unpoint()
        self.play(*self.step(8), *self.clear_but(), run_time=0.4)
        sseU = M(r"\text{SSE}_U", "=", "12", "-", r"0.67 \times 8", "-", r"0.67 \times 8", "=", "1.33", size=48).move_to(UP * 1.5)
        sseU[8].set_color(WARM)
        rule8 = M(r"\text{shortcut: SSE} = \textstyle\sum y_t^2 - \hat b_1 S_y - \hat a_1 S_m", size=32, color=SOFT).next_to(sseU, UP, buff=0.3)
        scale = 0.9
        base = DOWN * 2.6 + LEFT * 2.0
        barR = Rectangle(width=1.4, height=6.67 * 0.3, fill_color="#4c6ef5", fill_opacity=1, stroke_width=0)
        barU = Rectangle(width=1.4, height=1.33 * 0.3, fill_color=ORANGE, fill_opacity=1, stroke_width=0)
        barR.move_to(base + RIGHT * 0, aligned_edge=DOWN); barU.move_to(base + RIGHT * 3.0, aligned_edge=DOWN)
        lR = VGroup(T("own past only", 22, SOFT), M("6.67", size=36)).arrange(DOWN, buff=0.08).next_to(barR, UP, buff=0.12)
        lU = VGroup(T("+ money's past", 22, SOFT), M("1.33", size=36, color=WARM)).arrange(DOWN, buff=0.08).next_to(barU, UP, buff=0.12)
        axis = Line(base + LEFT * 1.2, base + RIGHT * 4.2, color=SOFT, stroke_width=2)
        pct = M(r"\frac{6.67 - 1.33}{6.67} = 80\%", size=44).move_to(np.array([4.3, -1.3, 0]))
        self.until("twelve"); self.play(FadeIn(rule8), FadeIn(sseU), run_time=0.5)
        self.until("one"); self.point(sseU[8], inputs=[sseU[2], sseU[4], sseU[6]])
        self.until("Down"); self.unpoint(); self.play(FadeIn(axis), GrowFromEdge(barR, DOWN), FadeIn(lR), run_time=0.6)
        self.play(GrowFromEdge(barU, DOWN), FadeIn(lU), run_time=0.5)
        self.until("eighty"); self.play(FadeIn(pct), run_time=0.4); self.point(pct, inputs=[lR[1], lU[1]])
        helps = T("money's past helps", 28, OK).next_to(pct, DOWN, buff=0.35)
        self.until("helps"); self.play(FadeIn(helps), run_time=0.3)
        self.hold()

        # ---- 9. world B: money alone ----
        self.unpoint()
        self.play(*self.step(9), *self.clear_but(), run_time=0.4)
        rows9 = [["t", "y_t", "y_{t-1}", "u_{t-1}", "m_{t-1}"]] + \
                [[str(t), str(y[t - 1]), str(y1[t - 1]), str(u[t - 1]), str(mB[t - 1])] for t in range(1, 9)]
        t9 = Table(rows9, widths=[0.8, 1.0, 1.3, 1.3, 1.4], row_h=0.42, size=30, head_size=26)
        t9.shift(UP * (1.95 - t9.cells[0][0].get_y()) + RIGHT * (-3.6 - t9.get_x()))
        for r in range(1, 9):
            t9.cells[r][1].set_color(ORANGE); t9.cells[r][3].set_color(SOFT); t9.cells[r][4].set_color(ACCENT)
        storyB = VGroup(T("world B: the central bank sets a rate,", 24), T("so money follows output", 24),
                        M(r"m_t = y_t + u_t,\quad u = +1, -1, \dots", size=36, color=ACCENT)
                        ).arrange(DOWN, buff=0.15).move_to(np.array([3.5, 1.4, 0]))
        alone = VGroup(M(r"\rho_1 = \tfrac{8}{\sqrt{12 \cdot 20}} = 0.52", size=40),
                       M(r"\text{slope} = \tfrac{8}{20} = 0.4", size=40)).arrange(DOWN, buff=0.3).move_to(np.array([3.5, -0.9, 0]))
        alone[0][0][-4:].set_color(WARM); alone[1][0][-3:].set_color(WARM)
        seems = T("money seems to help?", 28, WARM).next_to(alone, DOWN, buff=0.35)
        self.until("follows"); self.play(FadeIn(storyB[0]), FadeIn(storyB[1]), run_time=0.4)
        self.until("noise"); self.play(FadeIn(storyB[2]), FadeIn(t9), run_time=0.5); self.point(t9.column(4, range(1, 9)))
        self.until("correlation"); self.unpoint(); self.play(FadeIn(alone[0]), run_time=0.4); self.point(alone[0])
        self.until("slope"); self.play(FadeIn(alone[1]), run_time=0.4); self.point(alone[1])
        self.until("seems"); self.unpoint(); self.play(FadeIn(seems), run_time=0.3)
        self.hold()

        # ---- 10. pause ----
        self.play(*self.step(10), *self.clear_but(t9), run_time=0.4)
        q10 = VGroup(T("Put output's past in the equation too.", 30), T("Money's coefficient a₁: still 0.4?", 30, WARM)
                     ).arrange(DOWN, buff=0.3).move_to(np.array([3.4, 0.6, 0]))
        self.until("Put"); self.play(FadeIn(q10), run_time=0.5)
        self.hold(-0.3)
        self.countdown(3, where=np.array([3.4, -1.6, 0]))

        # ---- 11. solve B ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.4)
        sumB = M(r"S_{yy} = 12,\ \ S_{mm} = 20,\ \ S_{ym} = 12,\ \ S_y = 8,\ \ S_m = 8", size=36).move_to(UP * 2.0)
        eB = M(r"8", "=", r"12\, b_1", "+", r"12\, a_1", r"\\", r"8", "=", r"12\, b_1", "+", r"20\, a_1", size=56).move_to(np.array([-2.6, 0.4, 0]))
        sub = M(r"0", "=", r"0\, b_1", "+", r"8\, a_1", size=56).move_to(np.array([-2.6, -1.4, 0]))
        minus = T("second − first", 24, SOFT).next_to(sub, LEFT, buff=0.4)
        resB = VGroup(M(r"a_1 = 0", size=52, color=ACCENT), M(r"b_1 = \tfrac{8}{12} = 0.67", size=46),
                      M(r"\text{SSE}_U = 12 - 0.67 \times 8 - 0 = 6.67", size=40)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        resB.move_to(np.array([3.6, -0.15, 0]))
        self.until("sums"); self.play(FadeIn(sumB), FadeIn(necard), run_time=0.4)
        self.until("Subtract"); self.play(FadeIn(eB), run_time=0.4); self.point(eB)
        self.until("minus"); self.play(TransformMatchingTex(eB.copy(), sub), FadeIn(minus), run_time=0.9)
        self.point(sub[0], inputs=[eB[0], eB[6]])
        self.until("ay", 2); self.play(FadeIn(resB[0]), run_time=0.4); self.point(resB[0], inputs=[sub[4]])
        self.until("Then"); self.play(FadeIn(resB[1]), run_time=0.4); self.point(resB[1])
        self.until("stays"); self.play(FadeIn(resB[2]), run_time=0.4); self.point(resB[2])
        self.hold()

        # ---- 12. why: no news ----
        self.unpoint()
        self.play(*self.step(12), *self.clear_but(), run_time=0.4)
        why = M(r"m_{t-1}", "=", r"y_{t-1}", "+", r"u_{t-1}", size=60).move_to(UP * 1.3)
        why[0].set_color(ACCENT); why[2].set_color(ORANGE); why[4].set_color(SOFT)
        n1 = T("output last quarter: already in the forecast", 24, ORANGE)
        n2 = T("noise u: predicts nothing", 24, SOFT)
        VGroup(n1, n2).arrange(DOWN, buff=0.15).next_to(why, DOWN, buff=0.35)
        summ = Table([["", r"\text{world A}", r"\text{world B}"],
                      [r"\text{money alone: corr}", "0.67", "0.52"],
                      [r"a_1\ \text{(own past fixed)}", "0.67", "0"],
                      [r"\text{SSE}", r"6.67 \to 1.33", r"6.67 \to 6.67"]],
                     widths=[3.8, 2.8, 2.8], row_h=0.6, size=34, head_size=30).move_to(DOWN * 1.9)
        self.until("Money"); self.play(FadeIn(why), run_time=0.5)
        self.until("output"); self.point(why[2])
        self.until("forecast"); self.play(FadeIn(n1), run_time=0.3)
        self.until("noise", 2); self.point(why[4]); self.play(FadeIn(n2), run_time=0.3)
        self.until("news"); self.unpoint(); self.play(FadeIn(summ), run_time=0.5); self.point(summ.cells[2][2])
        self.until("marginal"); self.point(summ.row(2))
        self.hold()

        # ---- 13. payoff ----
        self.unpoint()
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        p1 = VGroup(T("Now you can run a Granger regression by hand:", 30),
                    T("forecast from own past, add money's past, compare the errors.", 30)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        p2 = T("World A: money's past helps (SSE −80%).  World B: no news (a₁ = 0).", 28, OK)
        nxt = T("Next: how big must the fall in the SSE be before we believe it?", 24, SOFT)
        end = VGroup(p1, p2, nxt).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(DOWN * 0.3)
        self.until("Now"); self.play(FadeIn(p1, shift=UP * 0.1), run_time=0.5)
        self.until("compare"); self.play(FadeIn(p2), run_time=0.4)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.4)
        self.hold(1.0)


class FTest(Lesson):
    """C4 (note §5.1–5.5, lab lesson 5 Watch screen, lecture 1.3 clip 4). Illustrative. Output cycle as in C3: Σy² = 12, S_yy = 12,
    S_y = 8, SSE_R = 20/3 = 6.67, n = 8, K = 2 (b₁, a₁), n − K = 6.
    World A (money drives, from C3): â = 0.67, SSE_U = 4/3 = 1.33; s² = 2/9 = 0.222, s = 0.471, se = s/√12 = 0.136, t = 4.90 = √24, F = 24.
    World C (coin flips): m_{t−1} = −1,1,1,−2,2,0,0,−1: S_ym 0, S_m 4, S_mm 12 → â = 0.33, SSE_U = 16/3 = 5.33 (−20%); s² = 8/9 = 0.889,
    s = 0.943, se = 0.272, t = 1.22 = √1.5, F = 1.5. t(6) 5% two-sided critical 2.447; F(1, 6) critical 5.99 = 2.447²; p-values 0.0027 and
    0.267. Simulated dots: 40 histories of 8 quarters where money does not matter (seeded). Sources: Verbeek ch. 2 pp. 14, 18, 23–24, 26,
    30–31; ch. 9 p. 363; slide 46 (4 lags)."""
    TITLE = "Is the fall more than luck?"
    REF = "1.3 c4"
    STEPS = [
        "Puzzle: adding money's past cut the SSE in two worlds. Which fall is real?",
        "World C: money is coin flips. Its sums give a₁ = 4/12 = 0.33.",
        "SSE 6.67 → 5.33: a useless regressor still lowers the SSE.",
        "Rerun the coin flips: a₁ wanders (simulated, 8 quarters each).",
        "Noise in output: s² = SSE_U / (n − K), with n − K = 8 − 2 = 6.",
        "Standard error: se(a₁) = s / √(Σm²), here with no overlap (r = 0).",
        "t = a₁ / se: how many standard errors from zero?",
        "If money didn't matter, t follows this bell: beyond ±2.45 only 5%.",
        "Pause: which world's t lands beyond 2.45?",
        "A: t = 4.90, reject. C: t = 1.22, can't reject.",
        "p-value: the tail area if money didn't matter. A 0.003, C 0.27.",
        "F-test: the fall per lag, in units of noise. F = t² = 24 and 1.5.",
        "Now you can tell a real fall from luck.",
    ]
    SAY = [
        "From the last clip: in world ay, adding money's past cut the sum of squared errors from six point six seven to one point "
        "three three. Here's world C, where it falls to five point three three. Both fell. Which fall is real?",
        "In world C, money is set by coin flips. It has nothing to do with output. Here's money last quarter. The overlap with "
        "output's past is zero, the sum with output is four, and the squares add to twelve. So ay one is four over twelve: point "
        "three three.",
        "The sum of squared errors: twelve, minus point six seven times eight, minus point three three times four. That's five point "
        "three three, a fall of twenty percent. From coin flips! Setting ay one to zero is always allowed, so the errors can never "
        "grow. A fall alone proves nothing.",
        "Imagine rerunning history, with new coin flips each time. Each dot is ay one from one simulated history of eight quarters. "
        "They scatter around zero, the truth, and point three three is nothing unusual. How far ay one wanders is what we need.",
        "First, how noisy is output? Take the unrestricted sum of squared errors, and divide by the quarters minus the coefficients, "
        "eight minus two, six. World C: five point three three over six, point eight eight nine. World ay: one point three three "
        "over six, point two two two.",
        "The standard error of ay one is s, the square root of that, over the square root of the sum of money squared, twelve. "
        "World C: point nine four three over three point four six, point two seven two. World ay: half that, point one three six.",
        "Now measure the estimate in standard errors. World C: point three three three over point two seven two, one point two two. "
        "World ay: point six six seven over point one three six, four point nine zero.",
        "If money truly didn't matter, t would follow this bell: the t distribution with six degrees of freedom. Beyond plus or minus "
        "two point four five, there's only five percent of the area. That's the critical value.",
        "Pause and predict. World ay's t is four point nine zero. World C's is one point two two. Which one lands beyond two point "
        "four five? Think for three seconds.",
        "World ay's four point nine zero is far out in the tail: luck rarely does that, so we reject. Money Granger causes output. "
        "World C's one point two two sits in the middle: we can't reject. The test spots the coin flips.",
        "The p-value is the area beyond the t you got, if money didn't matter. World C: point two seven, so about a quarter of "
        "histories look like this by luck. World ay: point zero zero three. It's not the chance that money doesn't matter.",
        "With several lags of money, test them all at once. F is the fall in the sum of squared errors per lag, over the noise. "
        "World ay: five point three three over point two two two, twenty four. World C: one point three three over point eight "
        "eight nine, one point five. With one lag, F is t squared, and the critical value is five point nine nine.",
        "Now you can tell a real fall from luck: standard error, t, p-value, and the F-test of all money's lags. Next: even a "
        "significant test doesn't prove that money causes output.",
    ]

    def construct(self):
        from scipy import stats
        self.begin()
        # ---- numbers (checked) ----
        y = [mq(t - 2) for t in range(1, 9)]
        y1 = [mq(t - 3) for t in range(1, 9)]
        mC = [-1, 1, 1, -2, 2, 0, 0, -1]
        dot = lambda a, b: sum(p * q for p, q in zip(a, b))
        assert (dot(y, y), dot(y1, y1), dot(y, y1)) == (12, 12, 8)
        assert (dot(mC, mC), dot(y1, mC), dot(y, mC)) == (12, 0, 4) and sum(mC) == 0
        sseR, sseA, sseC = 20 / 3, 4 / 3, 16 / 3
        assert abs(12 - (2 / 3) * 8 - (1 / 3) * 4 - sseC) < 1e-12
        sA, sC = np.sqrt(sseA / 6), np.sqrt(sseC / 6)
        seA, seC = sA / np.sqrt(12), sC / np.sqrt(12)
        tA, tC = (2 / 3) / seA, (1 / 3) / seC
        assert (round(sseC / 6, 3), round(sC, 3), round(seC, 3), round(tC, 2)) == (0.889, 0.943, 0.272, 1.22)
        assert (round(sseA / 6, 3), round(sA, 3), round(seA, 3), round(tA, 2)) == (0.222, 0.471, 0.136, 4.90)
        tc = stats.t.ppf(0.975, 6)
        assert round(tc, 2) == 2.45 and round(stats.f.ppf(0.95, 1, 6), 2) == 5.99
        assert round(2 * stats.t.sf(tA, 6), 3) == 0.003 and round(2 * stats.t.sf(tC, 6), 2) == 0.27
        assert abs((sseR - sseA) / (sseA / 6) - 24) < 1e-9 and abs((sseR - sseC) / (sseC / 6) - 1.5) < 1e-9
        # simulated histories (money does not matter): m AR(0.7), y = 0.6 y + e; regress y on y_{t-1}, m_{t-1}
        rs = np.random.default_rng(13)
        sims = []
        for _ in range(40):
            N = 48
            m = np.zeros(N); yy = np.zeros(N)
            for t in range(1, N):
                m[t] = 0.7 * m[t - 1] + rs.standard_normal()
                yy[t] = 0.6 * yy[t - 1] + rs.standard_normal()
            Y, X = yy[-8:], np.c_[yy[-9:-1], m[-9:-1]]
            sims.append(np.linalg.lstsq(X, Y, rcond=None)[0][1])
        sims = np.clip(np.array(sims), -1.45, 1.45)
        share = float(np.mean(np.abs(sims) >= 1 / 3))

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        fromA = self.card("from clip 3: world A, money drives output", M(r"\text{SSE}: 6.67 \to 1.33\ \ (-80\%)", size=40)).move_to(np.array([-3.3, 0.9, 0]))
        wC = self.card("world C", M(r"\text{SSE}: 6.67 \to 5.33\ \ (-20\%)", size=40)).move_to(np.array([3.3, 0.9, 0]))
        qq = T("Both fell. Which fall is real?", 34, WARM).move_to(DOWN * 1.4)
        self.until("last"); self.play(FadeIn(fromA), run_time=0.4)
        self.until("one"); self.point(fromA[1][1])
        self.until("C"); self.play(FadeIn(wC), run_time=0.4); self.point(wC[1][1])
        self.until("Both"); self.unpoint(); self.play(FadeIn(qq), run_time=0.4)
        self.hold()

        # ---- 2. world C table ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.4)
        rows = [["t", "y_t", "y_{t-1}", "m_{t-1}", r"y_{t-1}m_{t-1}", r"y_t\,m_{t-1}", r"m_{t-1}^2"]] + \
               [[str(t), str(y[t - 1]), str(y1[t - 1]), "", "", "", ""] for t in range(1, 9)] + [[r"\Sigma", "", "", "", "", "", ""]]
        tb = Table(rows, widths=[0.7, 0.9, 1.2, 1.3, 2.0, 1.7, 1.4], row_h=0.42, size=30, head_size=26)
        tb.shift(UP * (1.95 - tb.cells[0][0].get_y()) + RIGHT * (-2.3 - tb.get_x()))
        for r in range(1, 9):
            tb.cells[r][1].set_color(WARM)
        mcol = [tb.make(r, 3, str(mC[r - 1]), ACCENT) for r in range(1, 9)]
        pc = [tb.make(r, 4, str(y1[r - 1] * mC[r - 1])) for r in range(1, 9)]
        qc = [tb.make(r, 5, str(y[r - 1] * mC[r - 1])) for r in range(1, 9)]
        sc = [tb.make(r, 6, str(mC[r - 1] ** 2)) for r in range(1, 9)]
        s4, s5, s6 = tb.make(9, 4, "0", WARM), tb.make(9, 5, "4", WARM), tb.make(9, 6, "12", WARM)
        coin = T("world C: money = coin flips", 22, ACCENT).move_to(np.array([5.0, 0.6, 0]))
        aC = M(r"\hat a_1", "=", r"\frac{4}{12}", "=", "0.33", size=46).move_to(np.array([5.3, -1.0, 0]))
        aC[4].set_color(WARM)
        self.until("coin"); self.play(FadeIn(tb), FadeIn(coin), run_time=0.5)
        self.until("Here's"); self.play(LaggedStart(*[FadeIn(c) for c in mcol], lag_ratio=0.1), run_time=0.8); self.point(VGroup(*mcol))
        self.until("overlap"); self.play(LaggedStart(*[FadeIn(c) for c in pc], lag_ratio=0.06), FadeIn(s4), run_time=0.6); self.point(s4, inputs=[VGroup(*pc)])
        self.until("four"); self.play(LaggedStart(*[FadeIn(c) for c in qc], lag_ratio=0.06), FadeIn(s5), run_time=0.6); self.point(s5, inputs=[VGroup(*qc)])
        self.until("squares"); self.play(LaggedStart(*[FadeIn(c) for c in sc], lag_ratio=0.06), FadeIn(s6), run_time=0.6); self.point(s6, inputs=[VGroup(*sc)])
        self.until("So"); self.play(FadeIn(aC), run_time=0.4); self.point(aC[4], buff=0.05, inputs=[s5, s6])
        self.hold()

        # ---- 3. SSE falls anyway ----
        self.unpoint()
        self.play(*self.step(3), *self.clear_but(), run_time=0.4)
        rule3 = M(r"\text{SSE} = \textstyle\sum y_t^2 - \hat b_1 S_y - \hat a_1 S_m", size=32, color=SOFT).move_to(UP * 2.0)
        sseC_m = M(r"\text{SSE}_U", "=", "12", "-", r"0.67 \times 8", "-", r"0.33 \times 4", "=", "5.33", size=48).move_to(UP * 1.1)
        sseC_m[8].set_color(WARM)
        base = DOWN * 2.7 + LEFT * 3.6
        barR = Rectangle(width=1.4, height=sseR * 0.3, fill_color="#4c6ef5", fill_opacity=1, stroke_width=0).move_to(base, aligned_edge=DOWN)
        barU = Rectangle(width=1.4, height=sseC * 0.3, fill_color=WARM, fill_opacity=1, stroke_width=0).move_to(base + RIGHT * 2.6, aligned_edge=DOWN)
        lR = VGroup(T("own past only", 22, SOFT), M("6.67", size=34)).arrange(DOWN, buff=0.08).next_to(barR, UP, buff=0.12)
        lU = VGroup(T("+ coin-flip money", 22, SOFT), M("5.33", size=34, color=WARM)).arrange(DOWN, buff=0.08).next_to(barU, UP, buff=0.12)
        axis = Line(base + LEFT * 1.2, base + RIGHT * 3.8, color=SOFT, stroke_width=2)
        pct = M(r"\frac{6.67 - 5.33}{6.67} = 20\%", size=42).move_to(np.array([3.6, -0.6, 0]))
        never = VGroup(T("a₁ = 0 is always allowed,", 26), T("so the SSE can never rise", 26)).arrange(DOWN, buff=0.1).move_to(np.array([3.6, -2.2, 0]))
        self.until("twelve"); self.play(FadeIn(rule3), FadeIn(sseC_m), run_time=0.5)
        self.until("That's"); self.point(sseC_m[8], inputs=[sseC_m[4], sseC_m[6]])
        self.until("fall"); self.unpoint(); self.play(FadeIn(axis), GrowFromEdge(barR, DOWN), FadeIn(lR), GrowFromEdge(barU, DOWN), FadeIn(lU), run_time=0.7)
        self.until("twenty"); self.play(FadeIn(pct), run_time=0.4); self.point(pct, inputs=[lR[1], lU[1]])
        self.until("Setting"); self.unpoint(); self.play(FadeIn(never), run_time=0.4)
        self.hold()

        # ---- 4. sampling: a1 wanders ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.4)
        ax = NumberLine(x_range=[-1.5, 1.5, 0.5], length=11, color=SOFT, include_numbers=True, font_size=28,
                        decimal_number_config={"num_decimal_places": 1}).move_to(DOWN * 2.2)
        lab4 = T("â₁ in 40 simulated histories (money does not matter, 8 quarters each)", 22, SOFT).next_to(ax, DOWN, buff=0.45)
        cnt = {}
        dots = VGroup()
        for v in sims:
            k = int(np.floor(v / 0.1))
            h = cnt.get(k, 0); cnt[k] = h + 1
            dots.add(Dot(ax.n2p((k + 0.5) * 0.1) + UP * (0.22 + 0.24 * h), radius=0.09, color=ACCENT))
        zero = DashedLine(ax.n2p(0) + DOWN * 0.1, ax.n2p(0) + UP * 3.4, color=INK, stroke_width=2)
        zl = T("truth: 0", 22).next_to(zero.get_top(), LEFT, buff=0.12)
        mk = DashedLine(ax.n2p(1 / 3) + DOWN * 0.1, ax.n2p(1 / 3) + UP * 3.4, color=WARM, stroke_width=3)
        ml = T("world C: 0.33", 22, WARM).next_to(mk.get_top(), RIGHT, buff=0.12)
        self.until("Each"); self.play(FadeIn(ax), FadeIn(lab4), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.05), run_time=1.6)
        self.until("zero"); self.play(Create(zero), FadeIn(zl), run_time=0.4); self.point(zl)
        self.until("point"); self.play(Create(mk), FadeIn(ml), run_time=0.4); self.point(ml)
        far = VGroup(T(f"{round(100 * share)}% of the dots are", 24, WARM), T("at least 0.33 from 0", 24, WARM)).arrange(DOWN, buff=0.08).move_to(np.array([4.6, 0.2, 0]))
        self.until("unusual"); self.play(FadeIn(far), run_time=0.4)
        self.until("wanders"); self.unpoint()
        self.hold()

        # ---- 5–7. the build-up table: s², s, se, t for A and C ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.4)
        rows5 = [["", r"\text{world A}", r"\text{world C}"],
                 [r"\hat a_1", "0.667", "0.333"],
                 [r"\text{SSE}_U", "1.33", "5.33"],
                 [r"s^2 = \text{SSE}_U/6", "", ""],
                 [r"s = \sqrt{s^2}", "", ""],
                 [r"\text{se} = s/\sqrt{12}", "", ""],
                 [r"t = \hat a_1/\text{se}", "", ""]]
        tt = Table(rows5, widths=[3.8, 2.3, 2.3], row_h=0.62, size=36, head_size=32)
        tt.shift(UP * (1.7 - tt.cells[0][0].get_y()) + RIGHT * (-3.0 - tt.get_x()))
        for c in (1, 2):
            for r in (1, 2):
                tt.cells[r][c].set_color(SOFT)
        rule5 = self.card("noise in output (Verbeek, ch. 2, eq. 2.35)", M(r"s^2 = \frac{\text{SSE}_U}{n - K}", r"= \frac{\text{SSE}_U}{8 - 2}", size=40))
        rule5.move_to(np.array([4.5, 0.6, 0]))
        cs2C, cs2A = tt.make(3, 2, "0.889", WARM), tt.make(3, 1, "0.222", WARM)
        self.until("noisy"); self.play(FadeIn(tt), run_time=0.5)
        self.until("divide"); self.play(FadeIn(rule5), run_time=0.4); self.point(rule5[1][1])
        self.until("six", 1); self.point(rule5[1][1][1])
        self.until("C"); self.play(FadeIn(cs2C), run_time=0.3); self.point(cs2C, inputs=[tt.cells[2][2]]); tt.put(3, 2, cs2C)
        self.until("ay"); self.play(FadeIn(cs2A), run_time=0.3); self.point(cs2A, inputs=[tt.cells[2][1]]); tt.put(3, 1, cs2A)
        self.hold()

        self.unpoint()
        self.play(*self.step(6), FadeOut(rule5), run_time=0.4)
        rule6 = self.card("standard error (Verbeek, eq. 2.37)", M(r"\text{se}(\hat a_1) = \frac{s}{\sqrt{(1 - r^2)\,S_{mm}}}", size=36))
        rule6.move_to(np.array([4.4, 0.9, 0]))
        r0 = M(r"r = 0,\ \ S_{mm} = 12,\ \ \sqrt{12} = 3.46", size=32, color=SOFT).next_to(rule6, DOWN, buff=0.3)
        csC, csA = tt.make(4, 2, "0.943"), tt.make(4, 1, "0.471")
        ceC, ceA = tt.make(5, 2, "0.272", WARM), tt.make(5, 1, "0.136", WARM)
        self.until("standard"); self.play(FadeIn(rule6), FadeIn(r0), run_time=0.4)
        self.until("s"); self.play(FadeIn(csC), FadeIn(csA), run_time=0.4); tt.put(4, 2, csC); tt.put(4, 1, csA)
        self.until("twelve"); self.point(r0)
        self.until("C"); self.play(FadeIn(ceC), run_time=0.3); self.point(ceC, inputs=[csC, r0]); tt.put(5, 2, ceC)
        self.until("half"); self.play(FadeIn(ceA), run_time=0.3); self.point(ceA, inputs=[csA]); tt.put(5, 1, ceA)
        self.hold()

        self.unpoint()
        self.play(*self.step(7), FadeOut(rule6), FadeOut(r0), run_time=0.4)
        rule7 = self.card("t statistic (Verbeek, ch. 2, eq. 2.49)", M(r"t = \frac{\hat a_1 - 0}{\text{se}(\hat a_1)}", size=40))
        rule7.move_to(np.array([4.5, 0.9, 0]))
        ctC, ctA = tt.make(6, 2, "1.22", WARM), tt.make(6, 1, "4.90", WARM)
        self.until("measure"); self.play(FadeIn(rule7), run_time=0.4); self.point(rule7[1][1])
        self.until("C"); self.play(FadeIn(ctC), run_time=0.3); self.point(ctC, inputs=[tt.cells[1][2], ceC]); tt.put(6, 2, ctC)
        self.until("ay", 1); self.play(FadeIn(ctA), run_time=0.3); self.point(ctA, inputs=[tt.cells[1][1], ceA]); tt.put(6, 1, ctA)
        self.hold()

        # ---- 8. the bell ----
        self.unpoint()
        self.play(*self.step(8), *self.clear_but(), run_time=0.4)
        axes = Axes(x_range=[-6, 6, 1], y_range=[0, 0.42, 0.1], x_length=11, y_length=3.6, tips=False,
                    axis_config={"color": SOFT, "stroke_width": 2}, x_axis_config={"include_numbers": True, "font_size": 26},
                    y_axis_config={"include_ticks": False}).move_to(DOWN * 1.0)
        axes.y_axis.set_opacity(0)
        f = lambda x: stats.t.pdf(x, 6)
        curve = axes.plot(f, x_range=[-6, 6], color="#4c6ef5", stroke_width=4)
        tailL = axes.get_area(axes.plot(f, x_range=[-6, -tc]), x_range=[-6, -tc], color=BAD, opacity=0.6)
        tailR = axes.get_area(axes.plot(f, x_range=[tc, 6]), x_range=[tc, 6], color=BAD, opacity=0.6)
        cl = DashedLine(axes.c2p(-tc, 0), axes.c2p(-tc, 0.3), color=BAD); cr = DashedLine(axes.c2p(tc, 0), axes.c2p(tc, 0.3), color=BAD)
        cll = M("-2.45", size=32, color=BAD).next_to(cl, UP, buff=0.08); crl = M("2.45", size=32, color=BAD).next_to(cr, UP, buff=0.08)
        pct5 = T("2.5% + 2.5% = 5%", 24, BAD).move_to(axes.c2p(4.4, 0.2))
        cap8 = T("t distribution, 6 degrees of freedom: if money didn't matter", 22, SOFT).move_to(DOWN * 3.4)
        self.until("bell"); self.play(Create(axes), Create(curve), FadeIn(cap8), run_time=0.8)
        self.until("Beyond"); self.play(FadeIn(tailL), FadeIn(tailR), Create(cl), Create(cr), run_time=0.5)
        self.until("two"); self.play(FadeIn(cll), FadeIn(crl), run_time=0.3); self.point(VGroup(cll, crl))
        self.until("five", 2); self.play(FadeIn(pct5), run_time=0.3); self.point(pct5)
        self.until("critical"); self.point(crl)
        self.hold()

        # ---- 9. pause ----
        self.unpoint()
        self.play(*self.step(9), run_time=0.4)
        rec9 = self.card("from the table", M(r"t_A = 4.90,\quad t_C = 1.22", size=36)).move_to(np.array([-4.4, 1.95, 0]))
        self.until("ay's"); self.play(FadeIn(rec9), run_time=0.4); self.point(rec9[1][1])
        self.until("Which"); self.unpoint()
        self.hold(-0.3)
        self.countdown(3, where=np.array([5.6, 1.95, 0]))

        # ---- 10. verdicts ----
        self.play(*self.step(10), run_time=0.4)
        dA = Dot(axes.c2p(tA, 0), radius=0.13, color=WARM); dC = Dot(axes.c2p(tC, 0), radius=0.13, color=ACCENT)
        lA = VGroup(T("A", 26, WARM), M("4.90", size=32, color=WARM)).arrange(DOWN, buff=0.05).next_to(dA, UP, buff=0.5)
        lC = VGroup(T("C", 26, ACCENT), M("1.22", size=32, color=ACCENT)).arrange(DOWN, buff=0.05).next_to(axes.c2p(tC, f(tC)), UR, buff=0.12)
        vA = T("reject: money Granger-causes output", 24, OK).move_to(np.array([3.9, 0.85, 0]))
        vC = T("can't reject: consistent with luck", 24, ACCENT).move_to(np.array([-4.0, 0.85, 0]))
        self.until("far"); self.play(FadeIn(dA, scale=0.5), FadeIn(lA), run_time=0.4); self.point(lA)
        self.until("reject"); self.play(FadeIn(vA), run_time=0.3)
        self.until("sits"); self.play(FadeIn(dC, scale=0.5), FadeIn(lC), run_time=0.4); self.point(lC)
        self.until("middle"); self.play(FadeIn(vC), run_time=0.3)
        self.until("spots"); self.unpoint()
        self.hold()

        # ---- 11. p-values ----
        self.play(*self.step(11), FadeOut(vA), FadeOut(vC), FadeOut(rec9), FadeOut(tailL), FadeOut(tailR), FadeOut(pct5), run_time=0.4)
        pL = axes.get_area(axes.plot(f, x_range=[-6, -tC]), x_range=[-6, -tC], color=ACCENT, opacity=0.45)
        pR = axes.get_area(axes.plot(f, x_range=[tC, 6]), x_range=[tC, 6], color=ACCENT, opacity=0.45)
        pC = M(r"p_C = 0.27", size=40, color=ACCENT).move_to(np.array([-4.8, 1.6, 0]))
        pA = M(r"p_A = 0.003", size=40, color=WARM).move_to(np.array([4.8, 1.6, 0]))
        notp = T("not the chance that money doesn't matter", 24, BAD).move_to(UP * 1.6)
        self.until("area"); self.play(FadeIn(pL), FadeIn(pR), run_time=0.5)
        self.until("C"); self.play(FadeIn(pC), run_time=0.3); self.point(pC, inputs=[lC])
        self.until("ay"); self.unpoint(); self.play(FadeIn(pA), run_time=0.3); self.point(pA, inputs=[lA])
        self.until("not"); self.unpoint(); self.play(FadeIn(notp), run_time=0.3)
        self.hold()

        # ---- 12. F-test ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.4)
        rule12 = self.card("F-test (Verbeek, ch. 2, eq. 2.58)", M(r"F = \frac{(\text{SSE}_R - \text{SSE}_U)/J}{\text{SSE}_U/(n - K)}", size=40)).move_to(UP * 1.2)
        jline = T("J = number of money lags (slide 46: 4 lags → J = 4); here J = 1", 22, SOFT).next_to(rule12, DOWN, buff=0.25)
        fA = M(r"\text{A}:\ \frac{6.67 - 1.33}{1.33/6}", "=", r"\frac{5.33}{0.222}", "=", "24", size=40).move_to(np.array([-3.3, -1.5, 0]))
        fC = M(r"\text{C}:\ \frac{6.67 - 5.33}{5.33/6}", "=", r"\frac{1.33}{0.889}", "=", "1.5", size=40).move_to(np.array([3.3, -1.5, 0]))
        fA[4].set_color(WARM); fC[4].set_color(ACCENT)
        crit = M(r"F = t^2:\ \ 4.90^2 = 24,\ \ 1.22^2 = 1.5,\ \ \text{critical } 2.45^2 = 5.99", size=34, color=SOFT).move_to(DOWN * 3.0)
        self.until("once"); self.play(FadeIn(rule12), FadeIn(jline), run_time=0.5)
        self.until("fall"); self.point(rule12[1][1])
        self.until("ay"); self.play(FadeIn(fA), run_time=0.4)
        self.until("twenty"); self.point(fA[4], inputs=[fA[2]])
        self.until("C"); self.play(FadeIn(fC), run_time=0.4)
        self.until("one", 2); self.point(fC[4], inputs=[fC[2]])
        self.until("squared"); self.unpoint(); self.play(FadeIn(crit), run_time=0.4)
        self.until("nine", 2); self.point(crit)
        self.hold()

        # ---- 13. payoff ----
        self.unpoint()
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        p1 = VGroup(T("Now you can tell a real fall in the SSE from luck:", 30),
                    T("standard error, t, p-value, and the F-test of all money's lags.", 30)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        p2 = T("World A: F = 24, reject.  World C (coin flips): F = 1.5, can't reject.", 28, OK)
        nxt = T("Next: even a significant test doesn't prove that money causes output.", 24, SOFT)
        end = VGroup(p1, p2, nxt).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(DOWN * 0.3)
        self.until("Now"); self.play(FadeIn(p1, shift=UP * 0.1), run_time=0.5)
        self.until("standard"); self.play(FadeIn(p2), run_time=0.4)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.4)
        self.hold(1.0)


class Caution(Lesson):
    """C5 (note §6.1–6.4, lab lesson 6 Watch screen, lecture 1.3 clip 5). Illustrative.
    World A / story B (§6.1): y_t = m_{t−2} ≡ m_t = y_{t+2}; y = −2,−1,0,1,2,1,0,−1, m_{t−1} = −1,0,1,2,1,0,−1,−2: â 0.67, SSE 6.67 → 1.33, F = 24.
    Example 4 (§6.2–6.3): r_{t−1} = 1,1,−1,−1,1,1,−1,−1, u_{t−1} = 1,0,−1,0,−1,0,1,0, m_{t−1} = −r + u, y_t = −r_{t−1}:
    S_m 8, S_mm 12 → â 0.67, SSE 8 → 2.67, F = 12; with the rate S_rr 8, S_rm −8, S_r −8: â = 0, ĉ = −1.
    Example 5 (§6.4): d = 2,−2,…, v = 1,1,−1,−1,…, m_{t−1} = −d + v, y = v: Σym 8, Σm² 40 → â 0.2, SSE 8 → 6.4, F = 1.5.
    Sources: slides 11, 13; Walsh ch. 1 pp. 13–14; Verbeek ch. 9 p. 363; Mankiw ch. 5 p. 114."""
    TITLE = "Granger-causes is not causes"
    REF = "1.3 c5"
    STEPS = [
        "Puzzle: F = 24, money Granger-causes output. Does money cause output?",
        "Story A: money drives output, two quarters later.",
        "Story B: banks lend ahead of the boom they expect.",
        "Pause: in story B output is the cause. What F does the test give?",
        "Same numbers, same F = 24: the test only sees the table.",
        "A third variable: the central bank's interest rate.",
        "Without the rate: a₁ = 8/12 = 0.67 and F = 12 > 5.99.",
        "Pause: add the rate's past to z. What happens to money's a₁?",
        "With the rate: money's a₁ = 0, the rate's coefficient = −1.",
        "Slide 13 and Sims (1980): money's role shrinks once a rate is in.",
        "The thermostat: the central bank offsets shocks it sees coming.",
        "True effect 1, but a₁ = 8/40 = 0.2 and F = 1.5 < 5.99.",
        "Now you can read a Granger test: help in predicting, not cause.",
    ]
    SAY = [
        "From the last clip: in world ay, adding money's past cut the sum of squared errors from six point six seven to one point "
        "three three, and F was twenty four. Money Granger causes output. So does money cause output?",
        "Here are world ay's eight quarters: output, and money last quarter. Story ay: money moves output two quarters later. "
        "Output today is money two quarters ago.",
        "Now a second story. Banks see a boom coming, and lend two quarters ahead. So money today is output two quarters ahead. "
        "Shift time by two, and it's the same equation, and the same table.",
        "In story B, output is the cause, and money is the effect. Pause and predict: what F does the Granger test give for story "
        "B? Think for three seconds.",
        "Twenty four again. The test only sees the numbers, and they're identical. So F of twenty four can't mean money causes "
        "output. Granger causes only means: helps predict.",
        "A second trap. The central bank sets an interest rate. A higher rate last quarter lowers output now. And people hold less "
        "money when the rate is high, because money pays no interest. Money is not in the output equation at all.",
        "Here's a table. Money last quarter is minus the rate, plus noise. Output is minus the rate. Output times money adds to "
        "eight, money squared to twelve, so ay one is point six seven. And F is twelve: money Granger causes output, yet it does "
        "nothing.",
        "Now add the rate's past to the regression. What happens to money's coefficient? Think for three seconds.",
        "It drops to zero. Put the rate where output's past was in the two regressor formula. Eight times eight, minus sixty four, "
        "is zero. The rate gets minus one, the true value. Holding the rate fixed, money's only news is noise.",
        "That's slide thirteen's warning: money helps predict output, but the effect shrinks once an interest rate is included. "
        "Sims found it in nineteen eighty. The rate may measure policy better than money does.",
        "The test can also miss. Money really does raise output, one for one. But the central bank sees each shock coming, and "
        "sets money to cancel it, missing by a small error. Substitute, and output is just the error.",
        "Output times money adds to eight, money squared to forty. So ay one is point two, a fifth of the truth. And F is one "
        "point five, below five point nine nine. Like a good thermostat, a good central bank hides its own power.",
        "Now you can read a Granger test. It tells you whether money's past helps predict output. Foresight, a third variable, or "
        "a policy that offsets shocks can all fool it. Next: can a regression like this guide policy?",
    ]

    def construct(self):
        from scipy import stats
        self.begin()
        dot = lambda a, b: sum(p * q for p, q in zip(a, b))
        # ---- numbers (checked) ----
        y = [mq(t - 2) for t in range(1, 9)]
        m1 = [mq(t - 1) for t in range(1, 9)]
        assert y == [-2, -1, 0, 1, 2, 1, 0, -1] and m1 == [-1, 0, 1, 2, 1, 0, -1, -2]
        assert [mq(t) for t in range(1, 9)] == [mq(t + 2 - 2) for t in range(1, 9)]   # story B: m_t = y_{t+2}
        assert all(mq(t) == mq(t + 2 - 2) for t in range(1, 9))
        assert all(y[t - 1] == mq(t - 2) for t in range(1, 9)) and all(mq(t) == mq((t + 2) - 2) for t in range(1, 9))
        r = [1, 1, -1, -1, 1, 1, -1, -1]; u = [1, 0, -1, 0, -1, 0, 1, 0]
        m4 = [-a + b for a, b in zip(r, u)]; y4 = [-a for a in r]
        assert m4 == [0, -1, 0, 1, -2, -1, 2, 1]
        Sm, Smm, Srr, Srm, Sr = dot(y4, m4), dot(m4, m4), dot(r, r), dot(r, m4), dot(y4, r)
        assert (Sm, Smm, Srr, Srm, Sr) == (8, 12, 8, -8, -8)
        a4 = Sm / Smm; sseU4 = 8 - a4 * Sm; F4 = (8 - sseU4) / (sseU4 / 6)
        assert round(a4, 2) == 0.67 and round(sseU4, 2) == 2.67 and abs(F4 - 12) < 1e-9
        assert (Sm * Srr - Sr * Srm) == 0 and (Sr * Smm - Sm * Srm) / (Srr * Smm - Srm ** 2) == -1
        assert dot(y4, u) == 0
        d = [2, -2] * 4; v = [1, 1, -1, -1] * 2
        m5 = [-a + b for a, b in zip(d, v)]; y5 = [a + b for a, b in zip(m5, d)]
        assert y5 == v and dot(y5, m5) == 8 and dot(m5, m5) == 40
        sseU5 = 8 - 0.2 * 8; F5 = (8 - sseU5) / (sseU5 / 6)
        assert abs(F5 - 1.5) < 1e-9 and round(stats.f.ppf(0.95, 1, 6), 2) == 5.99 and round(stats.f.sf(12, 1, 6), 3) == 0.013

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        rec = self.card("from clip 4: world A", VGroup(M(r"\text{SSE}: 6.67 \to 1.33", size=42), M(r"F = 24 > 5.99", size=42)).arrange(DOWN, buff=0.2)).move_to(UP * 0.7)
        verdict = T("money Granger-causes output", 30, OK).next_to(rec, DOWN, buff=0.4)
        q1 = T("So does money cause output?", 36, WARM).next_to(verdict, DOWN, buff=0.5)
        self.until("last"); self.play(FadeIn(rec), run_time=0.4)
        self.until("six"); self.point(rec[1][1][0])
        self.until("twenty"); self.point(rec[1][1][1])
        self.until("Granger"); self.unpoint(); self.play(FadeIn(verdict), run_time=0.3)
        self.until("does"); self.play(FadeIn(q1), run_time=0.4)
        self.hold()

        # ---- 2. story A table ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.4)
        rows = [["t", "y_t", "m_{t-1}"]] + [[str(t), str(y[t - 1]), str(m1[t - 1])] for t in range(1, 9)]
        tb = Table(rows, widths=[0.8, 1.3, 1.6], row_h=0.5, size=32, head_size=30)
        tb.shift(UP * (1.9 - tb.cells[0][0].get_y()) + RIGHT * (-4.6 - tb.get_x()))
        ycol, mcol = tb.column(1, range(1, 9)), tb.column(2, range(1, 9))
        ycol.set_color(WARM); mcol.set_color(ACCENT)
        eqA = M("y_t", "=", "m_{t-2}", size=56)
        cardA = self.card("story A (Friedman–Schwartz): money is the cause", eqA).move_to(np.array([2.6, 1.1, 0]))
        self.until("eight"); self.play(FadeIn(tb), run_time=0.5)
        self.until("output", 1); self.point(ycol)
        self.until("money", 1); self.point(mcol)
        self.until("Story"); self.unpoint(); self.play(FadeIn(cardA), run_time=0.4)
        self.until("Output", 3); self.point(eqA)
        self.hold()

        # ---- 3. story B: same equation ----
        self.unpoint()
        self.play(*self.step(3), run_time=0.4)
        eqB0 = M("y_t", "=", "m_{t-2}", size=56)
        eqB = M("m_t", "=", "y_{t+2}", size=56)
        cardB = self.card("story B (King–Plosser, slide 11): output is the cause", eqB).move_to(np.array([2.6, -1.4, 0]))
        eqB0.move_to(eqB)
        bgB = cardB[0]; headB = cardB[1][0]
        shift = M(r"\text{replace } t \text{ by } t - 2:\ \ m_{t-2} = y_t", size=34, color=SOFT).next_to(cardB, DOWN, buff=0.3)
        self.until("Banks"); self.play(FadeIn(bgB), FadeIn(headB), run_time=0.4)
        self.until("money", 1); self.play(FadeIn(eqB), run_time=0.4); self.point(eqB)
        self.until("Shift"); self.unpoint(); self.play(FadeIn(shift), run_time=0.3)
        self.play(TransformMatchingShapes(eqB, eqB0), run_time=1.0)
        self.until("same", 1); self.point(eqB0)
        self.until("table"); self.point(VGroup(ycol, mcol))
        eqB = M("m_t", "=", "y_{t+2}", size=56).move_to(eqB0)
        self.play(TransformMatchingShapes(eqB0, eqB), run_time=0.8)
        self.hold()

        # ---- 4. pause ----
        self.unpoint()
        self.play(*self.step(4), FadeOut(shift), run_time=0.4)
        qF = M(r"F_B = \ ?", size=56, color=WARM).move_to(np.array([2.6, -3.15, 0]))
        self.until("cause"); self.point(headB)
        self.until("predict"); self.unpoint(); self.play(FadeIn(qF), run_time=0.3)
        self.hold(-0.3)
        self.countdown(3, where=np.array([5.6, -3.15, 0]))

        # ---- 5. same F; wrong reading crossed out ----
        self.play(*self.step(5), run_time=0.4)
        aF = M(r"F_B = 24", size=56, color=WARM).move_to(qF)
        self.play(TransformMatchingTex(qF, aF), run_time=0.5)
        self.until("only"); self.point(VGroup(ycol, mcol), inputs=[aF])
        self.until("mean"); self.unpoint()
        self.play(*self.clear_but(), run_time=0.4)
        wrong = M(r"F = 24", r"\ \Rightarrow\ ", r"\text{money causes output}", size=48).move_to(UP * 1.2)
        cross = Cross(wrong, stroke_color=BAD, stroke_width=6)
        right = M(r"F = 24", r"\ \Rightarrow\ ", r"\text{money's past helps predict output}", size=48, color=OK).move_to(DOWN * 0.3)
        verb = self.card("Verbeek, ch. 9, p. 363", T("\"Granger causality does not imply causality\"", 28)).move_to(DOWN * 2.3)
        self.play(FadeIn(wrong), run_time=0.3); self.play(Create(cross), run_time=0.4)
        self.until("Granger"); self.play(FadeIn(right), run_time=0.4)
        self.until("predict"); self.play(FadeIn(verb), run_time=0.4); self.point(right[2])
        self.hold()

        # ---- 6. the rate ----
        self.unpoint()
        self.play(*self.step(6), *self.clear_but(), run_time=0.4)
        eqY = M("y_t", "=", "-", "r_{t-1}", size=56).move_to(np.array([-3.2, 1.0, 0]))
        eqM = M("m_t", "=", "-", "r_t", "+", "u_t", size=56).move_to(np.array([3.2, 1.0, 0]))
        lY = T("a higher rate lowers output next quarter", 24, SOFT).next_to(eqY, DOWN, buff=0.3)
        lM = T("less money is held when the rate is high", 24, SOFT).next_to(eqM, DOWN, buff=0.3)
        dem = self.card("money demand (Mankiw, ch. 5, p. 114)", M(r"(M/P)^d = L(i, Y):\ \ i \uparrow\ \Rightarrow\ \text{less money}", size=36)).move_to(DOWN * 1.6)
        nom = T("money is not in the output equation", 28, WARM).move_to(DOWN * 3.15)
        self.until("lowers"); self.play(FadeIn(eqY), FadeIn(lY), run_time=0.4); self.point(eqY[3])
        self.until("people"); self.play(FadeIn(eqM), FadeIn(lM), run_time=0.4); self.point(eqM[2:4])
        self.until("because"); self.play(FadeIn(dem), run_time=0.4); self.point(dem[1][1])
        self.until("not"); self.unpoint(); self.play(FadeIn(nom), run_time=0.3); self.point(eqY)
        self.hold()

        # ---- 7. without the rate ----
        self.unpoint()
        self.play(*self.step(7), *self.clear_but(), run_time=0.4)
        rows7 = [["t", "r_{t-1}", "u_{t-1}", "m_{t-1}", "y_t", r"y_t m_{t-1}", r"m_{t-1}^2"]] + \
                [[str(t), str(r[t - 1]), str(u[t - 1]), str(m4[t - 1]), str(y4[t - 1]), str(y4[t - 1] * m4[t - 1]), str(m4[t - 1] ** 2)] for t in range(1, 9)] + \
                [[r"\Sigma", "0", "0", "0", "0", "8", "12"]]
        t7 = Table(rows7, widths=[0.6, 1.1, 1.1, 1.2, 0.9, 1.6, 1.3], row_h=0.44, size=30, head_size=26)
        t7.shift(UP * (1.95 - t7.cells[0][0].get_y()) + RIGHT * (-2.7 - t7.get_x()))
        mc7, yc7 = t7.column(3, range(1, 9)), t7.column(4, range(1, 9))
        pc7, sc7 = t7.column(5, range(1, 9)), t7.column(6, range(1, 9))
        for c in (5, 6):
            t7.cells[9][c].set_color(WARM)
        a7 = M(r"\hat a_1", "=", r"\frac{8}{12}", "=", "0.67", size=42).move_to(np.array([4.6, 1.0, 0]))
        a7[4].set_color(WARM)
        f7 = M(r"\text{SSE}: 8 \to 2.67", size=34).move_to(np.array([4.6, -0.3, 0]))
        F7 = M(r"F = 12 > 5.99", size=42, color=WARM).move_to(np.array([4.6, -1.3, 0]))
        v7 = VGroup(T("\"Granger-causes\",", 26, OK), T("yet money does nothing", 26, BAD)).arrange(DOWN, buff=0.1).move_to(np.array([4.6, -2.6, 0]))
        self.play(FadeIn(t7), run_time=0.5)
        self.until("minus", 1); self.point(mc7, inputs=[t7.column(1, range(1, 9)), t7.column(2, range(1, 9))])
        self.until("Output", 1); self.point(yc7, inputs=[t7.column(1, range(1, 9))])
        self.until("eight"); self.point(t7.cells[9][5], inputs=[pc7])
        self.until("twelve"); self.point(t7.cells[9][6], inputs=[sc7])
        self.until("so"); self.play(FadeIn(a7), run_time=0.3); self.point(a7[4], inputs=[t7.cells[9][5], t7.cells[9][6]])
        self.until("F"); self.play(FadeIn(f7), FadeIn(F7), run_time=0.4); self.point(F7, inputs=[f7])
        self.until("yet"); self.unpoint(); self.play(FadeIn(v7), run_time=0.3)
        self.hold()

        # ---- 8. pause ----
        self.play(*self.step(8), FadeOut(v7), FadeOut(f7), FadeOut(F7), run_time=0.4)
        q8 = M(r"\text{with } r_{t-1}:\ \hat a_1 = \ ?", size=42, color=WARM).move_to(np.array([4.6, -1.0, 0]))
        self.until("coefficient"); self.play(FadeIn(q8), run_time=0.3)
        self.hold(-0.3)
        self.countdown(3, where=np.array([4.6, -2.6, 0]))

        # ---- 9. with the rate ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.4)
        sums = self.card("sums from the table", M(r"S_{rr} = 8,\ \ S_{mm} = 12,\ \ S_{rm} = -8,\ \ S_r = -8,\ \ S_m = 8", size=34)).move_to(UP * 1.7)
        fa0 = M(r"\hat a_1", "=", r"\frac{S_m S_{rr} - S_r S_{rm}}{S_{rr} S_{mm} - S_{rm}^2}", size=46).move_to(np.array([0, 0.0, 0]))
        fa1 = M(r"\hat a_1", "=", r"\frac{8 \cdot 8 - 64}{96 - 64}", "=", r"\frac{0}{32}", "=", "0", size=46).move_to(fa0)
        fa1[6].set_color(WARM)
        fc = M(r"\hat c_1 = \frac{-96 + 64}{32} = -1", size=40).move_to(np.array([0, -1.6, 0]))
        hold9 = T("holding the rate fixed, money's only news is the noise u: Σ y·u = 0", 24, SOFT).move_to(DOWN * 2.9)
        self.until("zero"); self.play(FadeIn(sums), FadeIn(fa0), run_time=0.5)
        self.until("formula"); self.point(fa0[2])
        self.until("Eight"); self.unpoint(); self.play(TransformMatchingTex(fa0, fa1), run_time=0.9)
        self.until("zero", 2); self.point(fa1[6], inputs=[fa1[2]])
        self.until("minus", 2); self.play(FadeIn(fc), run_time=0.4); self.point(fc)
        self.until("Holding"); self.unpoint(); self.play(FadeIn(hold9), run_time=0.4)
        self.hold()

        # ---- 10. slide 13, Sims ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.4)
        s13 = self.card("slide 13", VGroup(T("\"Generally, money helps to predict output, but the effect", 28),
                                            T("is reduced when nominal interest rate is included\"", 28)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)).move_to(UP * 1.0)
        sims = self.card("Sims (1980), in Walsh ch. 1, p. 14", T("money's share of output's movements greatly reduced with a rate in z", 26)).move_to(DOWN * 1.2)
        meas = T("the rate may measure policy better than money", 28, WARM).move_to(DOWN * 2.8)
        self.play(FadeIn(s13), run_time=0.4); self.point(s13[1][1])
        self.until("Sims"); self.play(FadeIn(sims), run_time=0.4); self.point(sims[1][1])
        self.until("measure"); self.unpoint(); self.play(FadeIn(meas), run_time=0.3)
        self.hold()

        # ---- 11. thermostat ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.4)
        e1 = M("y_t", "=", "m_{t-1}", "+", "d_t", size=52).move_to(np.array([-3.4, 1.3, 0]))
        e2 = M("m_{t-1}", "=", "-d_t", "+", "v_t", size=52).move_to(np.array([3.4, 1.3, 0]))
        l1 = T("d: demand shock; money's effect is 1", 22, SOFT).next_to(e1, DOWN, buff=0.25)
        l2 = T("v: the bank's small error", 22, SOFT).next_to(e2, DOWN, buff=0.25)
        s0 = M("y_t", "=", "m_{t-1}", "+", "d_t", size=52).move_to(DOWN * 1.2)
        s1 = M("y_t", "=", "-d_t", "+", "v_t", "+", "d_t", size=52).move_to(DOWN * 1.2)
        s2 = M("y_t", "=", "v_t", size=52).move_to(DOWN * 1.2)
        s2[2].set_color(WARM)
        thermo = T("like a thermostat: the heating works, the room temperature barely moves", 22, SOFT).move_to(DOWN * 2.6)
        self.until("raise"); self.play(FadeIn(e1), FadeIn(l1), run_time=0.4); self.point(e1[2])
        self.until("cancel"); self.play(FadeIn(e2), FadeIn(l2), run_time=0.4); self.point(e2[2])
        self.until("error"); self.point(e2[4])
        self.until("Substitute"); self.unpoint(); self.play(FadeIn(s0), run_time=0.3)
        self.play(TransformMatchingTex(s0, s1), run_time=0.8)
        self.play(TransformMatchingTex(s1, s2), run_time=0.8)
        self.until("error", 2); self.point(s2[2]); self.play(FadeIn(thermo), run_time=0.3)
        self.hold()

        # ---- 12. thermostat table ----
        self.unpoint()
        self.play(*self.step(12), *self.clear_but(), run_time=0.4)
        rows12 = [["t", "d_t", "v_t", "m_{t-1}", "y_t", r"y_t m_{t-1}", r"m_{t-1}^2"]] + \
                 [[str(t), str(d[t - 1]), str(v[t - 1]), str(m5[t - 1]), str(y5[t - 1]), str(y5[t - 1] * m5[t - 1]), str(m5[t - 1] ** 2)] for t in range(1, 9)] + \
                 [[r"\Sigma", "0", "0", "0", "0", "8", "40"]]
        t12 = Table(rows12, widths=[0.6, 1.0, 1.0, 1.2, 0.9, 1.6, 1.3], row_h=0.44, size=30, head_size=26)
        t12.shift(UP * (1.95 - t12.cells[0][0].get_y()) + RIGHT * (-2.7 - t12.get_x()))
        for c in (5, 6):
            t12.cells[9][c].set_color(WARM)
        a12 = M(r"\hat a_1", "=", r"\frac{8}{40}", "=", "0.2", size=42).move_to(np.array([4.5, 1.2, 0]))
        a12[4].set_color(WARM)
        tru = T("true effect: 1", 26, OK).move_to(np.array([4.5, 0.2, 0]))
        F12 = M(r"F = 1.5 < 5.99", size=42, color=BAD).move_to(np.array([4.5, -0.8, 0]))
        nog = VGroup(T("\"doesn't Granger-cause\",", 26, BAD), T("yet money works", 26, OK)).arrange(DOWN, buff=0.1).move_to(np.array([4.5, -2.1, 0]))
        self.play(FadeIn(t12), run_time=0.5)
        self.until("eight"); self.point(t12.cells[9][5], inputs=[t12.column(5, range(1, 9))])
        self.until("forty"); self.point(t12.cells[9][6], inputs=[t12.column(6, range(1, 9))])
        self.until("So"); self.play(FadeIn(a12), run_time=0.3); self.point(a12[4], inputs=[t12.cells[9][5], t12.cells[9][6]])
        self.until("fifth"); self.play(FadeIn(tru), run_time=0.3)
        self.until("F"); self.play(FadeIn(F12), run_time=0.3); self.point(F12)
        self.until("thermostat"); self.unpoint(); self.play(FadeIn(nog), run_time=0.3)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        rows13 = [[r"\text{case}", r"\text{money's true effect}", r"\text{Granger test}"],
                  [r"\text{story B: banks lend ahead}", r"\text{none}", r"F = 24,\ \text{causes}"],
                  [r"\text{the rate drives both}", r"\text{none}", r"F = 12,\ \text{causes}"],
                  [r"\text{thermostat}", "1", r"F = 1.5,\ \text{doesn't}"]]
        t13 = Table(rows13, widths=[4.6, 3.6, 3.8], row_h=0.62, size=32, head_size=30)
        t13.shift(UP * (1.5 - t13.cells[0][0].get_y()) - RIGHT * t13.get_x())
        p1 = T("Now you can read a Granger test: it measures help in predicting, not cause.", 28, OK)
        nxt = T("Next (topic 1.4): can a regression like this guide policy?", 24, SOFT)
        end = VGroup(p1, nxt).arrange(DOWN, buff=0.35).move_to(DOWN * 2.3)
        self.until("Now"); self.play(FadeIn(t13), FadeIn(p1), run_time=0.5)
        self.until("Foresight"); self.point(t13.row(1))
        self.until("third"); self.point(t13.row(2))
        self.until("offsets"); self.point(t13.row(3))
        self.until("Next"); self.unpoint(); self.play(FadeIn(nxt), run_time=0.4)
        self.hold(1.0)
