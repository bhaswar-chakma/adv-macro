"""Clips for topic 1.5 The vector autoregression. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t15.py System
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t15/1080p30/System.mp4 \
      manim/_build/audio/System.json manim/_build/t15-system-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t15-system-narrated.mp4 site/media/t15-system.mp4 \
      site/media/t15-system-poster.jpg <t>
C2: the same with MatrixForm and t15-matrix. C3: ImpulseResponse and t15-irf. C4: PastSurprises and t15-surprises.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401

# Note 1.5 §2.4: eight quarters, deviations from normal
Y = [-2, 0, 0, 1, 1, 0, -1, -1, -2]
X = [-2, -1, -2, -1, 1, 1, 2, 2, 2]


def fmt(v):
    v = round(v, 2)
    return str(int(v)) if v == int(v) else str(v)


class System(Lesson):
    """C1 (note §2.1–2.7, lab lesson 1 Watch screen, lecture 1.5 clip 1). Illustrative.
    y = 0.5 y₋₁ − 0.5 x₋₁ + u_y, x = 0 y₋₁ + 0.8 x₋₁ + u_x. Two ahead from (1, 1): (0, 0.8), (−0.4, 0.64).
    u_y = 0, −0.5, 0, 0, 0, −0.5, 0.5, −0.5; u_x = 0.6, −1.2, 0.6, 1.8, 0.2, 1.2, 0.4, 0.4.
    Σ y x₋₁ = −10, Σ x₋₁² = 20 → −0.5; SSE 1 vs 6 → F = 30; other way F = 0.
    Sources: slides 19–20; Walsh ch. 1 p. 17; Verbeek ch. 9 pp. 360–363."""
    TITLE = "Two equations, one system"
    REF = "1.5 c1"
    STEPS = [
        "Puzzle: each one moves the other. How do you measure what policy does?",
        "Eight quarters: output y (%) and the policy rate x (points), from normal.",
        "Slide 20: output is explained by both pasts, plus an error u.",
        "The rate gets its own equation, with the same two pasts.",
        "With numbers: 0.5 and −0.5 for output, 0 and 0.8 for the rate.",
        "Tempting: one equation is enough. But two quarters ahead it gets stuck.",
        "The rate equation supplies the missing number: 0.8. Output: −0.4.",
        "Quarter 4: forecast −0.8, actual 1. The error u = 1.8 is a surprise.",
        "Pause: what output does the equation forecast for quarter 6?",
        "Forecast −0.5, actual −1: surprise −0.5. Then every quarter.",
        "Least squares, one equation at a time: −10/20 = −0.5.",
        "Granger, both ways: rate → output F = 30, output → rate F = 0.",
        "Now you can set up a VAR. Next: the whole system in one line.",
    ]
    SAY = [
        "The central bank raises its rate, and output falls. Output falls, and the bank cuts its rate. Each one moves the other. "
        "So how do you measure what policy does, when policy itself reacts?",
        "Here are eight quarters, measured from normal. We start in a slump: output is two percent below normal, and the rate is two "
        "points below. Output climbs to plus one. In quarter four the rate jumps above normal, and output slides back to minus two.",
        "Slide twenty gives output an equation. A constant, plus output's own past, plus the rate's past, plus an error: whatever the "
        "two pasts did not predict.",
        "The rate gets an equation too, with the same two pasts on the right. Only the coefficients and the error differ. All the "
        "letters ay belong to output, and all the letters bee belong to the rate.",
        "Now put numbers in. We measure from normal, so the constants are zero. Output keeps half of its past, and loses half a "
        "percent for each point of the rate. The rate keeps eighty percent of its past. And this bank ignores output: zero.",
        "Tempting: I only care about output, so one equation is enough. Try it, starting from quarter four: output one, rate one. "
        "Next quarter, output is one half minus one half: zero. Now go one quarter further. You need next quarter's rate, and the "
        "output equation doesn't have it.",
        "The second equation does. Eighty percent of one is zero point eight. Feed that back in, and output is forecast at minus zero "
        "point four. That's why the two equations form one system.",
        "Now compare forecasts with what happened. Before quarter four, the rate stood at minus one, so its equation said minus zero "
        "point eight. The rate actually came in at one. The gap, one point eight, is the error. Nobody could see it coming from the "
        "past: it's a surprise.",
        "Pause and predict. Before quarter six, output was zero and the rate was one. What output does the equation forecast? Think "
        "for three seconds.",
        "Half of zero, minus half of one: minus zero point five. Output came in at minus one, so the surprise is minus zero point "
        "five. Do that in every quarter, and you get two columns of surprises. One surprise should say nothing about the next. Slide "
        "nineteen calls that serially independent.",
        "Where do the coefficients come from? Least squares, one equation at a time. Take the rate's effect on output. Multiply "
        "output by the rate's past, and add: minus ten. The squares of the rate's past add up to twenty. Minus ten over twenty is "
        "minus one half. In this table the two pasts don't overlap, so each coefficient is that simple. The other three follow the "
        "same recipe: products over squares.",
        "And the Granger question from topic one point three now has two directions. Drop the rate's past from the output equation, "
        "and the sum of squared errors grows from one to six. Eight quarters minus two coefficients leaves six, so we get an F of "
        "thirty, far above the critical value. Drop output's past from the rate equation, and nothing changes: seven point two "
        "both times. F is zero.",
        "So here's the answer to the puzzle. Give both variables an equation, and look at the surprises: the moves that the past "
        "does not explain. Next: writing the whole system in one line.",
    ]

    def construct(self):
        self.begin()
        # ---- numbers (checked) ----
        uy = [Y[t] - .5 * Y[t - 1] + .5 * X[t - 1] for t in range(1, 9)]
        ux = [round(X[t] - .8 * X[t - 1], 2) for t in range(1, 9)]
        assert uy == [0, -.5, 0, 0, 0, -.5, .5, -.5] and ux == [.6, -1.2, .6, 1.8, .2, 1.2, .4, .4]
        prod = [Y[t] * X[t - 1] for t in range(1, 9)]
        sq = [X[t - 1] ** 2 for t in range(1, 9)]
        assert sum(prod) == -10 and sum(sq) == 20 and sum(Y[t] * Y[t - 1] for t in range(1, 9)) == 4
        assert sum(u * u for u in uy) == 1 and sum((Y[t] - .5 * Y[t - 1]) ** 2 for t in range(1, 9)) == 6
        assert round(sum(u * u for u in ux), 6) == 7.2 and sum(X[t] * X[t - 1] for t in range(1, 9)) == 16
        assert sum(X[t] * Y[t - 1] for t in range(1, 9)) == 0 and sum(Y[t - 1] ** 2 for t in range(1, 9)) == 8

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)

        def node(s, sub, col, x):
            g = VGroup(T(s, 36, col), T(sub, 24, SOFT)).arrange(DOWN, buff=0.2)
            box = RoundedRectangle(width=3.6, height=1.7, corner_radius=0.2, stroke_color=col, fill_color=PANEL, fill_opacity=1)
            return VGroup(box, g.move_to(box)).move_to(np.array([x, 0.1, 0]))
        nx, ny = node("policy rate x", "set by the central bank", WARM, -4.6), node("output y", "% from normal", ACCENT, 4.6)
        a1 = CurvedArrow(nx.get_top() + RIGHT * 0.6, ny.get_top() + LEFT * 0.6, angle=-0.7, color=WARM)
        a2 = CurvedArrow(ny.get_bottom() + LEFT * 0.6, nx.get_bottom() + RIGHT * 0.6, angle=-0.7, color=ACCENT)
        l1 = T("rate up → output down", 26, WARM).move_to(UP * 0.75)
        l2 = T("output down → rate cut", 26, ACCENT).move_to(DOWN * 0.55)
        q = T("How do you measure what policy does, when policy reacts?", 32, WARM).move_to(DOWN * 2.85)
        self.play(FadeIn(nx), FadeIn(ny), run_time=0.4)
        self.until("falls", 1); self.play(Create(a1), FadeIn(l1), run_time=0.6)
        self.until("cuts"); self.play(Create(a2), FadeIn(l2), run_time=0.6)
        self.until("measure"); self.play(FadeIn(q), run_time=0.4)
        self.hold()

        # ---- 2. the table and its plot ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        hdr = [["t", "y_t", "x_t", "u_{yt}", "u_{xt}"]]
        body = [[str(t), str(Y[t]), str(X[t]), "", ""] for t in range(9)]
        tb = Table(hdr + body, widths=[0.6, 0.85, 0.85, 1.1, 1.1], row_h=0.53, size=34, head_size=32)
        tb.shift(UP * (1.7 - tb.cells[0][0].get_y()) + LEFT * (4.45 + tb.rule.get_center()[0]))
        for c in (3, 4):
            tb.cells[0][c].set_opacity(0)
        ax = Axes(x_range=[0, 8, 1], y_range=[-2, 2, 1], x_length=6.6, y_length=3.8,
                  axis_config={"color": SOFT, "include_numbers": True, "font_size": 26}, tips=False)
        ax.x_axis.numbers.set_opacity(0)
        ax.move_to(np.array([2.9, -0.7, 0]))
        tl = VGroup(*[T(str(t), 22, SOFT).move_to(ax.c2p(t, -2) + DOWN * 0.3) for t in range(9)])
        ql = T("quarter", 22, SOFT).next_to(tl, DOWN, buff=0.12)
        ly = VGroup(*[Line(ax.c2p(t, Y[t]), ax.c2p(t + 1, Y[t + 1]), color=ACCENT, stroke_width=5) for t in range(8)])
        lx = VGroup(*[Line(ax.c2p(t, X[t]), ax.c2p(t + 1, X[t + 1]), color=WARM, stroke_width=5) for t in range(8)])
        leg = VGroup(T("output y", 26, ACCENT), T("policy rate x", 26, WARM)).arrange(RIGHT, buff=0.7).next_to(ax, UP, buff=0.12)
        self.play(FadeIn(tb), FadeIn(ax), FadeIn(tl), FadeIn(ql), FadeIn(leg), run_time=0.6)
        self.until("output"); self.point(tb.cells[1][1])
        self.until("rate"); self.point(tb.cells[1][2])
        self.until("climbs"); self.play(*[Create(ly[i]) for i in range(3)], *[Create(lx[i]) for i in range(3)], run_time=0.8)
        self.point(tb.cells[4][1])
        self.until("jumps"); self.play(Create(ly[3]), Create(lx[3]), run_time=0.4)
        self.point(tb.cells[5][2])
        self.until("slides"); self.play(*[Create(ly[i]) for i in range(4, 8)], *[Create(lx[i]) for i in range(4, 8)], run_time=0.8)
        self.point(tb.cells[9][1])
        self.hold()

        # ---- 3. output equation ----
        self.unpoint()
        self.play(*self.step(3), *self.clear_but(tb), run_time=0.5)
        ey = M("y_t", "=", "a_0", "+", "a_1", "y_{t-1}", "+", "a_2", "x_{t-1}", "+", "u_{yt}", size=44)
        ey.move_to(np.array([2.55, 1.35, 0]))
        src = T("slide 20", 22, SOFT).next_to(ey, UP, buff=0.18).align_to(ey, RIGHT)
        self.until("equation"); self.play(Write(ey), FadeIn(src), run_time=0.9)
        labs = VGroup(T("own past", 24, SOFT).next_to(VGroup(ey[4], ey[5]), DOWN, buff=0.3),
                      T("rate's past", 24, SOFT).next_to(VGroup(ey[7], ey[8]), DOWN, buff=0.3),
                      T("error", 24, SOFT).next_to(ey[10], DOWN, buff=0.3))
        labs[2].align_to(labs[0], DOWN); labs[1].align_to(labs[0], DOWN)
        self.until("own"); self.point(VGroup(ey[4], ey[5])); self.play(FadeIn(labs[0]), run_time=0.25)
        self.until("rate's"); self.point(VGroup(ey[7], ey[8])); self.play(FadeIn(labs[1]), run_time=0.25)
        self.until("error"); self.point(ey[10]); self.play(FadeIn(labs[2]), run_time=0.25)
        self.hold()

        # ---- 4. rate equation ----
        self.unpoint()
        self.play(*self.step(4), FadeOut(labs), run_time=0.4)
        ex = M("x_t", "=", "b_0", "+", "b_1", "y_{t-1}", "+", "b_2", "x_{t-1}", "+", "u_{xt}", size=44)
        ex.next_to(ey, DOWN, buff=0.5).align_to(ey, LEFT)
        self.until("equation"); self.play(Write(ex), run_time=0.8)
        self.until("pasts")
        bx = [SurroundingRectangle(VGroup(ey[i], ex[i]), color=OK, buff=0.03, corner_radius=0.05, stroke_width=3) for i in (5, 8)]
        self.play(*[Create(b) for b in bx], run_time=0.4)
        self.until("ay"); self.play(*[FadeOut(b) for b in bx], *[ey[i].animate.set_color(ACCENT) for i in (2, 4, 7)], run_time=0.4)
        self.until("bee"); self.play(*[ex[i].animate.set_color(WARM) for i in (2, 4, 7)], run_time=0.4)
        self.hold()

        # ---- 5. numbers ----
        self.play(*self.step(5), FadeOut(src), run_time=0.4)
        ny_ = M("y_t", "=", "0.5", "y_{t-1}", "-", "0.5", "x_{t-1}", "+", "u_{yt}", size=44)
        nx_ = M("x_t", "=", "0", "y_{t-1}", "+", "0.8", "x_{t-1}", "+", "u_{xt}", size=44)
        ny_.move_to(ey).align_to(ey, LEFT); nx_.move_to(ex).align_to(ex, LEFT)
        for i in (2, 5):
            ny_[i].set_color(ACCENT); nx_[i].set_color(WARM)

        def morph(old, new):
            m = [(0, 0), (1, 1), (4, 2), (5, 3), (6, 4), (7, 5), (8, 6), (9, 7), (10, 8)]
            return [ReplacementTransform(old[i], new[j]) for i, j in m] + [FadeOut(old[2]), FadeOut(old[3])]
        self.until("constants"); self.play(*morph(ey, ny_), *morph(ex, nx_), run_time=1.0)
        self.add(ny_, nx_)
        self.until("half", 1); self.point(VGroup(ny_[2], ny_[3]))
        self.until("loses"); self.point(VGroup(ny_[4], ny_[5], ny_[6]))
        self.until("eighty"); self.point(VGroup(nx_[5], nx_[6]))
        self.until("ignores"); self.point(VGroup(nx_[2], nx_[3]))
        self.hold()

        # ---- 6. one equation gets stuck ----
        self.unpoint()
        self.play(*self.step(6), run_time=0.4)
        tempt = T("“I only need the output equation”", 28, WARM).move_to(np.array([2.55, -0.75, 0]))
        fc = Table([["", "y", "x"], [r"\text{quarter 4}", "", ""], [r"\text{one ahead}", "", ""], [r"\text{two ahead}", "", ""]],
                   widths=[2.5, 1.3, 1.3], row_h=0.56, size=34, head_size=32)
        fc.shift(np.array([2.55, -1.4, 0]) - fc.cells[0][1].get_center() + LEFT * 0.0)
        for r in (1, 2, 3):
            fc.cells[r][0].scale(0.85)

        def fput(r, c, tex, color=INK):
            m = fc.make(r, c, tex, color=color)
            self.play(FadeIn(m), run_time=0.3); fc.put(r, c, m); self.add(m)
            return m
        self.until("only"); self.play(FadeIn(tempt), run_time=0.4)
        self.until("Try"); self.play(FadeIn(fc), run_time=0.4)
        self.until("one", 2); y4 = fput(1, 1, "1"); x4 = fput(1, 2, "1"); self.point(VGroup(y4, x4), inputs=(VGroup(tb.cells[5][1], tb.cells[5][2]),))
        self.until("zero"); y5 = fput(2, 1, "0", OK); self.point(y5, inputs=(y4, x4))
        self.until("need"); qx = fput(2, 2, "?", BAD); self.point(qx, color=BAD)
        cross = Line(tempt.get_left(), tempt.get_right(), color=BAD, stroke_width=5)
        self.until("doesn't"); self.play(Create(cross), run_time=0.4)
        self.hold()

        # ---- 7. the second equation supplies it ----
        self.unpoint()
        self.play(*self.step(7), FadeOut(tempt), FadeOut(cross), run_time=0.4)
        self.until("equation"); self.point(nx_)
        self.until("zero", 1); self.play(FadeOut(qx), run_time=0.2)
        x5 = fput(2, 2, "0.8", OK); self.point(x5, inputs=(x4,))
        self.until("output"); y6 = fput(3, 1, "-0.4", OK); self.point(y6, inputs=(y5, x5))
        calc = M(r"0.5 \times 0 - 0.5 \times 0.8 = -0.4", size=36).move_to(np.array([2.55, -0.72, 0]))
        self.play(FadeIn(calc), run_time=0.4)
        x6 = fc.make(3, 2, "0.64", color=INK); self.play(FadeIn(x6), run_time=0.3); fc.put(3, 2, x6); self.add(x6)
        self.until("system"); self.point(VGroup(ny_, nx_))
        self.hold()

        # ---- 8. surprise in quarter 4 ----
        self.unpoint()
        self.play(*self.step(8), FadeOut(fc), FadeOut(calc), *[FadeOut(m) for m in (y4, x4, y5, x5, y6, x6)], run_time=0.5)
        self.play(tb.cells[0][3].animate.set_opacity(1), tb.cells[0][4].animate.set_opacity(1), run_time=0.3)
        w = VGroup(M(r"\text{forecast}", "=", r"0.8 \times (-1)", "=", "-0.8", size=40), M(r"\text{actual}", "=", "1", size=40),
                   M("u_{x4}", "=", "1 - (-0.8)", "=", "1.8", size=44, color=WARM)).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        w.move_to(np.array([2.4, -1.75, 0]))
        self.until("stood"); self.point(tb.cells[4][2])
        self.until("said"); self.play(Write(w[0]), run_time=0.6); self.point(w[0][4], inputs=(tb.cells[4][2], VGroup(nx_[5], nx_[6])))
        self.until("actually"); self.point(tb.cells[5][2]); self.play(FadeIn(w[1]), run_time=0.3)
        self.until("gap"); self.play(Write(w[2]), run_time=0.6)
        u4 = tb.make(5, 4, "1.8", color=WARM); self.play(FadeIn(u4), run_time=0.3); tb.put(5, 4, u4); self.add(u4)
        self.point(u4, inputs=(w[0][4], w[1][2]))
        self.hold()

        # ---- 9. pause ----
        self.unpoint()
        self.play(*self.step(9), FadeOut(w), run_time=0.4)
        qq = M(r"0.5 \times 0 - 0.5 \times 1", "=", "?", size=46).move_to(np.array([2.4, -1.3, 0]))
        self.until("output", 1); self.point(tb.cells[6][1])
        self.until("rate"); self.point(tb.cells[6][2])
        self.until("forecast"); self.unpoint(); self.play(FadeIn(qq), run_time=0.4)
        self.hold(-0.3)
        self.countdown(3, where=np.array([2.4, -2.6, 0]))

        # ---- 10. all surprises ----
        self.play(*self.step(10), run_time=0.4)
        ans = M("-0.5", size=46, color=OK).move_to(qq[2]).align_to(qq[2], LEFT).shift(RIGHT * 0.15)
        self.until("minus", 2); self.play(FadeOut(qq[2]), FadeIn(ans), run_time=0.3)
        self.until("came"); self.point(tb.cells[7][1])
        sl = M("u_{y6}", "=", "-1 - (-0.5)", "=", "-0.5", size=44, color=ACCENT).move_to(np.array([2.4, -2.25, 0]))
        self.until("surprise"); self.play(Write(sl), run_time=0.5)
        u6 = tb.make(7, 3, "-0.5", color=ACCENT); self.play(FadeIn(u6), run_time=0.3); tb.put(7, 3, u6); self.add(u6)
        self.point(u6, inputs=(tb.cells[7][1], ans))
        self.until("every"); self.unpoint(); an = []
        for t in range(1, 9):
            for c, u, col in ((3, uy, ACCENT), (4, ux, WARM)):
                if (t, c) in ((6, 3), (4, 4)):
                    continue
                m = tb.make(t + 1, c, fmt(u[t - 1]), color=col); an.append(FadeIn(m)); tb.put(t + 1, c, m)
        self.play(LaggedStart(*an, lag_ratio=0.08), run_time=1.4)
        self.until("columns"); self.point(VGroup(tb.column(3, range(2, 10)), tb.column(4, range(2, 10))))
        si = VGroup(T("One surprise says nothing about the next:", 28), T("serially independent (slide 19)", 28, WARM))
        si.arrange(DOWN, buff=0.15).move_to(np.array([2.4, -3.2, 0]))
        self.until("nothing"); self.play(FadeIn(si[0]), run_time=0.3)
        self.until("serially"); self.play(FadeIn(si[1]), run_time=0.3)
        self.hold()

        # ---- 11. least squares ----
        self.unpoint()
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        rows = [["t", "y_t", "x_{t-1}", r"y_t\, x_{t-1}", "x_{t-1}^2"]] + \
               [[str(t), str(Y[t]), str(X[t - 1]), str(prod[t - 1]), str(sq[t - 1])] for t in range(1, 9)] + [[r"\Sigma", "", "", "-10", "20"]]
        ls = Table(rows, widths=[0.6, 0.9, 1.1, 1.5, 1.2], row_h=0.51, size=34, head_size=32)
        ls.shift(UP * (1.7 - ls.cells[0][0].get_y()) + LEFT * (3.9 + ls.rule.get_center()[0]))
        for r in range(1, 9):
            ls.cells[r][3].set_opacity(0); ls.cells[r][4].set_opacity(0)
        for c in (3, 4):
            ls.cells[0][c].set_opacity(0); ls.cells[9][c].set_opacity(0)
        ls.cells[9][0].set_opacity(0)
        eq0 = M("y_t", "=", "a_1", "y_{t-1}", "+", "a_2", "x_{t-1}", "+", "u_{yt}", size=42).move_to(np.array([3.3, 1.3, 0]))
        self.play(FadeIn(ls), FadeIn(eq0), run_time=0.5)
        self.until("effect"); self.point(eq0[5])
        self.until("Multiply"); self.point(VGroup(ls.column(1, range(1, 9)), ls.column(2, range(1, 9))))
        self.play(*[ls.cells[r][3].animate.set_opacity(1) for r in range(0, 9)], run_time=0.5)
        self.until("minus", 1)
        self.play(ls.cells[9][3].animate.set_opacity(1), ls.cells[9][0].animate.set_opacity(1), run_time=0.2)
        self.point(ls.cells[9][3], inputs=(ls.column(3, range(1, 9)),))
        self.until("squares", 2); self.play(*[ls.cells[r][4].animate.set_opacity(1) for r in range(0, 9)], run_time=0.4)
        self.until("twenty", 1); self.play(ls.cells[9][4].animate.set_opacity(1), run_time=0.2)
        self.point(ls.cells[9][4], inputs=(ls.column(4, range(1, 9)),))
        est = M(r"\hat a_2", "=", r"\frac{-10}{20}", "=", "-0.5", size=46).move_to(np.array([3.3, 0.35, 0]))
        self.until("Minus"); self.play(Write(est), run_time=0.6)
        self.until("half"); self.point(est[4], inputs=(ls.cells[9][3], ls.cells[9][4]))
        rest = VGroup(M(r"\hat a_1 = \frac{\sum y_t\, y_{t-1}}{\sum y_{t-1}^2} = \frac{4}{8} = 0.5", size=34),
                      M(r"\hat b_1 = \frac{\sum x_t\, y_{t-1}}{\sum y_{t-1}^2} = \frac{0}{8} = 0", size=34),
                      M(r"\hat b_2 = \frac{\sum x_t\, x_{t-1}}{\sum x_{t-1}^2} = \frac{16}{20} = 0.8", size=34))
        rest.arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to(np.array([3.3, -2.0, 0]))
        self.until("table"); self.unpoint()
        self.until("other"); self.play(FadeIn(rest), run_time=0.5)
        self.hold()

        # ---- 12. Granger both ways ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        gy = M("y_t", "=", "0.5", "y_{t-1}", "-", "0.5", "x_{t-1}", "+", "u_{yt}", size=44)
        gx = M("x_t", "=", "0", "y_{t-1}", "+", "0.8", "x_{t-1}", "+", "u_{xt}", size=44)
        hy, hx = T("Rate → output?", 30, ACCENT), T("Output → rate?", 30, WARM)
        ry = M(r"\text{SSE: }1 \to 6", r"\qquad F = \frac{(6-1)/1}{1/6} =", "30", size=40)
        rx = M(r"\text{SSE: }7.2 \to 7.2", r"\qquad F =", "0", size=40)
        g1 = VGroup(hy, gy, ry).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        g2 = VGroup(hx, gx, rx).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        VGroup(g1, g2).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(np.array([-1.4, -0.85, 0]))
        ry[2].set_color(OK); rx[2].set_color(BAD)
        crit = T("5% critical value: 5.99", 26, SOFT).move_to(np.array([5.0, ry.get_y() - 0.3, 0]))
        nk = M("n - K = 8 - 2 = 6", size=36, color=SOFT).move_to(np.array([5.0, ry.get_y() + 0.3, 0]))
        same = T("the rate's surprises, squared, add to 7.2 both times", 24, SOFT).next_to(hx, RIGHT, buff=0.6)
        self.play(FadeIn(hy), FadeIn(gy), FadeIn(hx), FadeIn(gx), run_time=0.5)
        self.until("Drop", 1); self.point(VGroup(gy[4], gy[5], gy[6]))
        where = T("both pasts: four surprises of ±0.5, squared, add to 1", 24, SOFT).next_to(hy, RIGHT, buff=0.6)
        self.until("squared"); self.play(FadeIn(ry[0]), FadeIn(where), run_time=0.3); self.point(ry[0])
        self.until("Eight"); self.play(FadeIn(nk), run_time=0.3); self.point(nk)
        self.until("F", 1); self.play(FadeIn(ry[1]), FadeIn(ry[2]), run_time=0.4); self.point(ry[2], inputs=(ry[0], nk))
        self.until("critical"); self.play(FadeIn(crit), run_time=0.3)
        self.until("Drop", 2); self.point(VGroup(gx[2], gx[3]))
        self.until("nothing"); self.play(FadeIn(rx[0]), FadeIn(same), run_time=0.3); self.point(rx[0])
        self.until("F", 2); self.play(FadeIn(rx[1]), FadeIn(rx[2]), run_time=0.3); self.point(rx[2], inputs=(rx[0],))
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        pay = VGroup(
            T("Now you can set up a VAR:", 32, SOFT),
            M(r"y_t = a_0 + a_1 y_{t-1} + a_2 x_{t-1} + u_{yt}", size=46),
            M(r"x_t = b_0 + b_1 y_{t-1} + b_2 x_{t-1} + u_{xt}", size=46),
            T("The u's are surprises: what the past does not explain.", 32, OK),
            T("Next: the whole system in one line.", 30, ACCENT)).arrange(DOWN, buff=0.42).move_to(DOWN * 0.5)
        self.play(FadeIn(pay[0]), run_time=0.3)
        self.until("both"); self.play(FadeIn(pay[1]), FadeIn(pay[2]), run_time=0.5)
        self.until("surprises"); self.play(FadeIn(pay[3]), run_time=0.4)
        self.until("Next"); self.play(FadeIn(pay[4]), run_time=0.4)
        self.hold(0.8)


def mat(rows, size=44, hb=1.0, vb=0.72):
    """A bracketed matrix (note §3); entries row by row through get_entries()."""
    m = Matrix(rows, h_buff=hb * size / 34, v_buff=vb, bracket_h_buff=0.14, bracket_v_buff=0.12,
               element_to_mobject_config={"font_size": size}, element_to_mobject=MathTex)
    m.get_brackets().set_color(SOFT)
    return m


class MatrixForm(Lesson):
    """C2 (note §3.1–3.5, 3.7–3.8, lab lesson 2 Watch screen, lecture 1.5 clip 2). Illustrative.
    Baskets (2 1; 0 2) × prices (1, 3) = (5, 6). A0 = (0.5 −0.5; 0 0.8), A1 = (0.2 −0.2; 0.1 0).
    A0 (1, 1) = (0, 0.8); A0 (1, −1) = (1, −0.8); A1 (1, −1) = (0.4, 0.1); sum (0.4, 0.9). (0.5 + 0.2L) x4 = 0.3.
    Count k(1 + kp): 6, 18, 39, 150. AIC/BIC table: note §3.8.
    Sources: slide 19; Chiang ch. 4 pp. 50–54; Verbeek ch. 8 pp. 295, 320, ch. 9 pp. 361–363."""
    TITLE = "The whole system in one line"
    REF = "1.5 c2"
    STEPS = [
        "Puzzle: two equations, any number of lags. How does it fit in one line?",
        "Row times column: multiply pair by pair, then add.",
        "A second row gives a second answer.",
        "Pack the VAR's coefficients into a matrix: one equation per row.",
        "Row: which variable is explained. Column: whose past explains it.",
        "A forecast is now one multiplication.",
        "Pause: last quarter output was 1 and the rate −1. Forecast both.",
        "Output 1, the rate −0.8.",
        "The lag operator L: take the value one quarter earlier.",
        "A lag polynomial packs several lags into one bracket.",
        "Two lags: two matrices, and L pulls them into one bracket, A(L).",
        "A forecast with two lags: two multiplications, then add.",
        "The price of size: k variables, p lags, k(1 + kp) coefficients.",
        "How many lags? AIC and BIC charge a price for each coefficient.",
        "Slide 19's line, decoded. Next: follow one surprise through time.",
    ]
    SAY = [
        "This is slide nineteen's VAR. One line. Yet it holds two equations, and as many lags as you like. How does all of that fit? You need two "
        "tools: the matrix, and the letter L.",
        "Start with shopping. Bread costs one, coffee costs three. Ana buys two breads and one coffee. Multiply pair by pair: two times one, plus "
        "one times three. That's five.",
        "Ben buys no bread and two coffees. Put his list under Ana's. That table of numbers is a matrix. Zero times one, plus two times three: six. "
        "Each row gives one answer.",
        "Now look at the VAR, measured from normal, so the constants are gone. Each equation is a number times last quarter's output, plus a number times last quarter's rate. That is a row "
        "times a column. So the four numbers go into a matrix, and the errors get a column of their own.",
        "Read it like a map. The row tells you which variable is explained. Output on top, the rate below. The column tells you whose past does the explaining. "
        "So minus one half, top right, is the rate's effect on output. And the zero says that this bank ignores output.",
        "Take a quarter that ended with output one and rate one. Top row: one half minus one half, zero. Bottom row: zero plus zero point eight. One "
        "multiplication, both forecasts.",
        "Your turn. Last quarter output was one, and the rate was minus one. What does the VAR forecast for output, and for the rate? Think for three seconds.",
        "Top row: one half, plus one half, because minus times minus is plus. Output one. Bottom row: zero point eight times minus one. "
        "The rate, minus zero point eight.",
        "Second tool: the lag operator, L. L times x just means: take the value one quarter earlier. The whole column slides down by one row. L is not a "
        "number, it's an instruction. L squared: do it twice.",
        "Why is that useful? Take half of today's rate, plus a fifth of last quarter's. With L, both fit in one bracket: a lag polynomial. In quarter four, "
        "half of one, plus a fifth of minus one, is zero point three.",
        "Now combine the two tools. With a second lag, the VAR gets a second matrix, for the values two quarters back. Two quarters back is last quarter, lagged once. "
        "So pull out last quarter's values, and one bracket is left. That bracket is slide nineteen's A of L. A zero belongs to lag one, A one to lag two.",
        "With numbers. Last quarter was one and one. Lag one gives zero, and zero point eight. The quarter before was one and minus one. Lag two adds "
        "zero point four, and zero point one. Add them up: output zero point four, the rate zero point nine.",
        "The short line hides a price. Every equation has a constant, and every lag of every variable. Two variables, one lag: six coefficients. Three variables and four "
        "lags: thirty nine. Six variables and four lags: one hundred and fifty.",
        "So how many lags? More lags never fit worse, so the misfit alone would never stop. Information criteria add a price for each coefficient, and you take the "
        "smallest total. Here ay eye see picks two lags. Bee eye see charges more, and picks one.",
        "So, decoded. Today's economy is what the past predicts, through A of L, plus the surprises. Now you can read slide nineteen's line. Next, we send one surprise "
        "through the system, and watch what happens.",
    ]

    def construct(self):
        self.begin()
        # ---- numbers (checked) ----
        A0, A1 = np.array([[.5, -.5], [0, .8]]), np.array([[.2, -.2], [.1, 0]])
        assert np.allclose(np.array([[2, 1], [0, 2]]) @ [1, 3], [5, 6])
        assert np.allclose(A0 @ [1, 1], [0, .8]) and np.allclose(A0 @ [1, -1], [1, -.8]) and np.allclose(A1 @ [1, -1], [.4, .1])
        assert np.isclose(.5 * X[4] + .2 * X[3], .3) and [k * (1 + k * p) for k, p in ((2, 1), (2, 4), (3, 4), (6, 4))] == [6, 18, 39, 150]
        ic = [(p, 1 + 2 * p, s, np.log(s), np.log(s) + 2 * (1 + 2 * p) / 100, np.log(s) + (1 + 2 * p) * np.log(100) / 100)
              for p, s in ((1, 1.0), (2, .93), (3, .92), (4, .91))]
        assert min(ic, key=lambda r: r[4])[0] == 2 and min(ic, key=lambda r: r[5])[0] == 1

        def at(m, x, y):
            return m.move_to(np.array([x, y, 0]))

        def slide19(size=52):
            return VGroup(mat([["y_t"], ["x_t"]], size), M("=", size=size), M("A(L)", size=size, color=WARM), mat([["y_{t-1}"], ["x_{t-1}"]], size),
                          M("+", size=size), mat([["u_{yt}"], ["u_{xt}"]], size)).arrange(RIGHT, buff=0.25)

        # ---- 1. slide 19 ----
        self.play(*self.step(1), run_time=0.6)
        s19 = at(slide19(), 0, 0.6)
        tag = T("slide 19", 28, SOFT).next_to(s19, UP, buff=0.3).align_to(s19, RIGHT)
        two = at(M(r"y_t = a_0 + a_1 y_{t-1} + a_2 x_{t-1} + u_{yt}", size=38, color=SOFT), 0, -1.45)
        two2 = M(r"x_t = b_0 + b_1 y_{t-1} + b_2 x_{t-1} + u_{xt}", size=38, color=SOFT).next_to(two, DOWN, buff=0.25)
        self.play(FadeIn(s19), FadeIn(tag), run_time=0.6)
        self.until("two", 1); self.play(FadeIn(two), FadeIn(two2), run_time=0.5)
        self.until("How"); self.point(s19[2])
        tools = at(T("Two tools: the matrix [ ] and the lag operator L", 30, WARM), 0, -3.2)
        self.until("tools"); self.play(FadeIn(tools), run_time=0.4)
        self.hold()

        # ---- 2. row times column ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        price = mat([["1"], ["3"]], 50)
        row1 = mat([["2", "1"]], 50, hb=0.6)
        g = VGroup(row1, price).arrange(RIGHT, buff=0.3); at(g, -2.9, 0.2)
        lb = T("bread", 28, SOFT).next_to(price.get_entries()[0], RIGHT, buff=0.55)
        lc = T("coffee", 28, SOFT).next_to(price.get_entries()[1], RIGHT, buff=0.55)
        pl = T("prices", 28, SOFT).next_to(price, UP, buff=0.2)
        ana = T("Ana", 26, ACCENT).next_to(row1, LEFT, buff=0.3)
        calc = at(M("2 \\times 1", "+", "1 \\times 3", "=", "5", size=48), 3.2, 0.2)
        self.until("Bread"); self.play(FadeIn(price), FadeIn(lb), FadeIn(lc), FadeIn(pl), run_time=0.4)
        self.until("Ana"); self.play(FadeIn(row1), FadeIn(ana), run_time=0.4)
        re, pe = row1.get_entries(), price.get_entries()
        self.until("two", 2); self.play(FadeIn(calc[0]), run_time=0.25); self.point(calc[0], inputs=(re[0], pe[0]))
        self.until("plus"); self.play(FadeIn(calc[1]), FadeIn(calc[2]), run_time=0.25); self.point(calc[2], inputs=(re[1], pe[1]))
        self.until("five"); self.play(FadeIn(calc[3]), FadeIn(calc[4]), run_time=0.25); self.point(calc[4], inputs=(calc[0], calc[2]))
        self.hold()

        # ---- 3. second row ----
        self.unpoint()
        self.play(*self.step(3), run_time=0.4)
        both = mat([["2", "1"], ["0", "2"]], 50, hb=0.6).move_to(row1).align_to(row1, RIGHT)
        be = both.get_entries()
        ben = T("Ben", 26, WARM)
        self.until("under")
        self.play(ReplacementTransform(row1, both), ana.animate.next_to(be[0], LEFT, buff=0.65), run_time=0.6)
        ben.next_to(be[2], LEFT, buff=0.65).align_to(ana, LEFT); self.play(FadeIn(ben), run_time=0.2)
        self.play(calc.animate.shift(UP * 0.55), run_time=0.3)
        self.until("matrix"); self.point(both)
        c2 = M("0 \\times 1", "+", "2 \\times 3", "=", "6", size=48).next_to(calc, DOWN, buff=0.55).align_to(calc, LEFT)
        self.until("Zero"); self.play(FadeIn(c2[0]), run_time=0.2); self.point(c2[0], inputs=(be[2], pe[0]))
        self.until("plus"); self.play(FadeIn(c2[1]), FadeIn(c2[2]), run_time=0.2); self.point(c2[2], inputs=(be[3], pe[1]))
        self.until("six"); self.play(FadeIn(c2[3]), FadeIn(c2[4]), run_time=0.2); self.point(c2[4], inputs=(c2[0], c2[2]))
        self.until("answer"); self.unpoint()
        r1 = SurroundingRectangle(VGroup(be[0], be[1]), color=ACCENT, buff=0.1, stroke_width=3)
        r2 = SurroundingRectangle(VGroup(be[2], be[3]), color=WARM, buff=0.1, stroke_width=3)
        s1 = SurroundingRectangle(calc[4], color=ACCENT, buff=0.1, stroke_width=3)
        s2 = SurroundingRectangle(c2[4], color=WARM, buff=0.1, stroke_width=3)
        self.play(*[Create(b) for b in (r1, r2, s1, s2)], run_time=0.4)
        self.hold()

        # ---- 4. the VAR as a matrix ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        ey = M("y_t", "=", "0.5", "y_{t-1}", "-", "0.5", "x_{t-1}", "+", "u_{yt}", size=46)
        ex = M("x_t", "=", "0", "y_{t-1}", "+", "0.8", "x_{t-1}", "+", "u_{xt}", size=46)
        at(ey, 0, 1.35); ex.next_to(ey, DOWN, buff=0.35).align_to(ey, LEFT)
        ey[2].set_color(ACCENT); VGroup(ey[4], ey[5]).set_color(ACCENT); ex[2].set_color(WARM); ex[5].set_color(WARM)
        self.play(FadeIn(ey), FadeIn(ex), run_time=0.5)
        nrm = T("measured from normal: no constants", 28, SOFT).next_to(ex, DOWN, buff=0.4)
        self.until("normal"); self.play(FadeIn(nrm), run_time=0.3)
        self.until("output", 1); self.point(VGroup(ey[2], ey[3]))
        self.until("rate", 1); self.point(VGroup(ey[4], ey[5], ey[6]))
        z = mat([["y_t"], ["x_t"]], 48); A = mat([["0.5", "-0.5"], ["0", "0.8"]], 48, hb=1.15)
        zl = mat([["y_{t-1}"], ["x_{t-1}"]], 48); u = mat([["u_{yt}"], ["u_{xt}"]], 48)
        line = VGroup(z, M("=", size=48), A, zl, M("+", size=48), u).arrange(RIGHT, buff=0.25); at(line, 0, -1.75)
        ae = A.get_entries()
        VGroup(ae[0], ae[1]).set_color(ACCENT); VGroup(ae[2], ae[3]).set_color(WARM)
        self.until("column", 1); self.unpoint(); self.play(FadeIn(z), FadeIn(line[1]), FadeIn(zl), FadeIn(A.get_brackets()), run_time=0.5)
        self.until("four"); self.play(TransformFromCopy(ey[2], ae[0]), TransformFromCopy(VGroup(ey[4], ey[5]), ae[1]),
                                      TransformFromCopy(ex[2], ae[2]), TransformFromCopy(ex[5], ae[3]), run_time=1.0)
        self.until("errors"); self.play(FadeIn(line[4]), FadeIn(u), run_time=0.4); self.point(u, inputs=(ey[8], ex[8]))
        self.hold()

        # ---- 5. read the matrix ----
        self.unpoint()
        self.add(A)
        self.play(*self.step(5), FadeOut(ey), FadeOut(ex), FadeOut(nrm), line.animate.move_to(np.array([1.9, -0.2, 0])), run_time=0.7)
        rl = VGroup(T("output is explained", 28, ACCENT), T("the rate is explained", 28, WARM))
        for lab, e in zip(rl, (z.get_entries()[0], z.get_entries()[1])):
            lab.next_to(z, LEFT, buff=0.3).set_y(e.get_y())
        cl = VGroup(T("output's past", 28, SOFT), T("the rate's past", 28, SOFT))
        cl[0].next_to(A, UP, buff=0.75).set_x(ae[0].get_x() - 0.75); cl[1].next_to(A, UP, buff=0.75).set_x(ae[1].get_x() + 0.75)
        arr = VGroup(*[Arrow(c.get_bottom(), e.get_top() + UP * 0.05, buff=0.08, color=SOFT, stroke_width=3, max_tip_length_to_length_ratio=0.2)
                       for c, e in zip(cl, (ae[0], ae[1]))])
        self.until("top", 1); self.play(FadeIn(rl[0]), run_time=0.3); self.point(VGroup(ae[0], ae[1]))
        self.until("below"); self.play(FadeIn(rl[1]), run_time=0.3); self.point(VGroup(ae[2], ae[3]))
        self.until("column"); self.play(FadeIn(cl), FadeIn(arr), run_time=0.4); self.point(VGroup(ae[0], ae[2]))
        self.until("minus"); self.point(ae[1])
        n1 = at(T("−0.5: the rate's effect on output", 28), 0, -2.1)
        self.until("effect"); self.play(FadeIn(n1), run_time=0.3)
        self.until("zero"); self.point(ae[2])
        n2 = at(T("0: this bank ignores output", 28), 0, -2.75)
        self.until("ignores"); self.play(FadeIn(n2), run_time=0.3)
        self.hold()

        # ---- 6. one multiplication ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)

        def product(v, wy, ans, name="A_0", M_=None):
            Am = mat(M_ or [["0.5", "-0.5"], ["0", "0.8"]], 46, hb=1.15)
            vm = mat([[v[0]], [v[1]]], 46)
            w = mat([[wy[0]], [wy[1]]], 42, hb=3.0)
            a = mat([[ans[0]], [ans[1]]], 46)
            return VGroup(Am, vm, M("=", size=46), w, M("=", size=46), a).arrange(RIGHT, buff=0.25)
        p1 = at(product(("1", "1"), ("0.5 - 0.5", "0 + 0.8"), ("0", "0.8")), 0.2, 0.0)
        hd = VGroup(T("output", 28, ACCENT), T("rate", 28, WARM))

        def labels(p):
            for lab, e in zip(hd, p[5].get_entries()):
                lab.next_to(p[5], RIGHT, buff=0.3).set_y(e.get_y())
            return hd
        labels(p1)
        e1 = p1[0].get_entries()
        nm = T("last quarter", 28, SOFT).next_to(p1[1], UP, buff=0.25)
        self.play(FadeIn(p1[0]), FadeIn(p1[1]), FadeIn(nm), run_time=0.4)
        self.until("ended"); self.point(p1[1])
        self.until("Top"); self.play(FadeIn(p1[2]), FadeIn(p1[3].get_brackets()), FadeIn(p1[3].get_entries()[0]), run_time=0.3)
        self.point(p1[3].get_entries()[0], inputs=(VGroup(e1[0], e1[1]), p1[1]))
        self.until("zero", 1); self.play(FadeIn(p1[4]), FadeIn(p1[5].get_brackets()), FadeIn(p1[5].get_entries()[0]), FadeIn(hd[0]), run_time=0.3)
        self.point(p1[5].get_entries()[0], inputs=(p1[3].get_entries()[0],))
        self.until("Bottom"); self.play(FadeIn(p1[3].get_entries()[1]), run_time=0.3)
        self.point(p1[3].get_entries()[1], inputs=(VGroup(e1[2], e1[3]), p1[1]))
        self.until("eight"); self.play(FadeIn(p1[5].get_entries()[1]), FadeIn(hd[1]), run_time=0.3)
        self.point(p1[5].get_entries()[1], inputs=(p1[3].get_entries()[1],))
        self.until("both"); self.point(p1[5])
        self.hold()

        # ---- 7. pause ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        p2 = at(product(("1", "-1"), ("0.5 + 0.5", "0 - 0.8"), ("1", "-0.8")), 0.2, 0.3)
        hd = VGroup(T("output", 28, ACCENT), T("rate", 28, WARM)); labels(p2)
        nm2 = T("last quarter", 28, SOFT).next_to(p2[1], UP, buff=0.25)
        q = VGroup(M("?", size=60, color=WARM)).next_to(p2[2], RIGHT, buff=0.4)
        self.play(FadeIn(p2[0]), FadeIn(p2[1]), FadeIn(nm2), FadeIn(p2[2]), FadeIn(q), run_time=0.4)
        self.until("output", 1); self.point(p2[1].get_entries()[0])
        self.until("minus"); self.point(p2[1].get_entries()[1])
        self.until("forecast"); self.unpoint()
        self.hold(-0.3)
        self.countdown(3, where=np.array([0, -2.0, 0]))

        # ---- 8. answer ----
        self.play(*self.step(8), FadeOut(q), run_time=0.4)
        e2, w2, a2 = p2[0].get_entries(), p2[3].get_entries(), p2[5].get_entries()
        self.play(FadeIn(p2[3].get_brackets()), FadeIn(w2[0]), run_time=0.3)
        self.point(w2[0], inputs=(VGroup(e2[0], e2[1]), p2[1]))
        self.until("Output"); self.play(FadeIn(p2[4]), FadeIn(p2[5].get_brackets()), FadeIn(a2[0]), FadeIn(hd[0]), run_time=0.3); self.point(a2[0], inputs=(w2[0],))
        self.until("Bottom"); self.play(FadeIn(w2[1]), run_time=0.3); self.point(w2[1], inputs=(VGroup(e2[2], e2[3]), p2[1]))
        self.until("rate"); self.play(FadeIn(a2[1]), FadeIn(hd[1]), run_time=0.3); self.point(a2[1], inputs=(w2[1],))
        self.hold()

        # ---- 9. lag operator ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        rows = [["t", "x_t", "L\\,x_t", "L^2 x_t"]] + [[str(t), str(X[t]), str(X[t - 1]), str(X[t - 2]) if t > 1 else ""] for t in range(1, 6)]
        tb = at(Table(rows, widths=[0.9, 1.5, 1.5, 1.6], row_h=0.66, size=40, head_size=38), -3.2, -0.85)
        for r in range(6):
            for c in (2, 3):
                if not isinstance(tb.cells[r][c], Dot):
                    tb.cells[r][c].set_opacity(0)
        defs = VGroup(M(r"L\, x_t = x_{t-1}", size=52), M(r"L^2 x_t = x_{t-2}", size=52)).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        at(defs, 3.6, 0.2)
        ins = T("an instruction, not a number", 28, SOFT).next_to(defs, DOWN, buff=0.6)
        self.play(FadeIn(tb), run_time=0.4)
        self.until("earlier"); self.play(Write(defs[0]), run_time=0.5)
        self.until("slides"); self.play(tb.cells[0][2].animate.set_opacity(1), run_time=0.2)
        cp = [tb.cells[r][1].copy() for r in range(1, 5)]
        self.play(*[c.animate.move_to(tb.cells[r + 1][2]) for r, c in zip(range(1, 5), cp)], tb.cells[1][2].animate.set_opacity(1), run_time=1.0)
        self.remove(*cp)
        for r in range(1, 6):
            tb.cells[r][2].set_opacity(1)
        self.point(tb.cells[4][2], inputs=(tb.cells[3][1],))
        self.until("instruction"); self.play(FadeIn(ins), run_time=0.3)
        self.until("squared"); self.play(Write(defs[1]), *[tb.cells[r][3].animate.set_opacity(1) for r in (0, 2, 3, 4, 5)], run_time=0.5)
        self.point(tb.cells[4][3], inputs=(tb.cells[2][1],))
        self.hold()

        # ---- 10. lag polynomial ----
        self.unpoint()
        self.play(*self.step(10), FadeOut(defs), FadeOut(ins), *[tb.cells[r][3].animate.set_opacity(0) for r in (0, 2, 3, 4, 5)], run_time=0.5)
        l1 = at(M("0.5\\, x_t", "+", "0.2\\, x_{t-1}", size=46), 3.5, 1.0)
        l2 = M("=", "0.5\\, x_t", "+", "0.2\\, L x_t", size=46).next_to(l1, DOWN, buff=0.4).align_to(l1, LEFT).shift(LEFT * 0.6)
        l3 = M("=", "(0.5 + 0.2 L)", "\\, x_t", size=46).next_to(l2, DOWN, buff=0.4).align_to(l2, LEFT)
        l3[1].set_color(WARM)
        l4 = at(M("0.5 \\times 1", "+", "0.2 \\times (-1)", "=", "0.3", size=44), 3.5, -2.4)
        self.until("half", 1); self.play(FadeIn(l1[0]), run_time=0.3)
        self.until("fifth", 1); self.play(FadeIn(l1[1]), FadeIn(l1[2]), run_time=0.3)
        self.until("L"); self.play(TransformMatchingTex(l1.copy(), l2), run_time=0.7)
        self.until("bracket"); self.play(TransformFromCopy(VGroup(*l2[1:]), VGroup(l3[1], l3[2])), FadeIn(l3[0]), run_time=0.7); self.point(l3[1])
        self.until("half", 2); self.play(FadeIn(l4[0]), run_time=0.2); self.point(l4[0], inputs=(tb.cells[4][1],))
        self.until("fifth", 2); self.play(FadeIn(l4[1]), FadeIn(l4[2]), run_time=0.2); self.point(l4[2], inputs=(tb.cells[4][2],))
        self.until("three"); self.play(FadeIn(l4[3]), FadeIn(l4[4]), run_time=0.2); self.point(l4[4], inputs=(l4[0], l4[2]))
        self.hold()

        # ---- 11. A(L) ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        zz = lambda s: r"\;\mathbf z_{" + s + "}"  # noqa: E731
        k1 = M(zz("t"), "=", "A_0", zz("t-1"), "+", "A_1", zz("t-2"), "+", r"\mathbf u_t", size=50)
        k2 = M(zz("t"), "=", "A_0", zz("t-1"), "+", "A_1", "L", zz("t-1"), "+", r"\mathbf u_t", size=50)
        k3 = M(zz("t"), "=", "(A_0 + A_1 L)", zz("t-1"), "+", r"\mathbf u_t", size=50)
        k4 = M(zz("t"), "=", "A(L)", zz("t-1"), "+", r"\mathbf u_t", size=50)
        ks = VGroup(k1, k2, k3, k4).arrange(DOWN, buff=0.42, aligned_edge=LEFT); at(ks, -1.9, -0.35)
        zd = VGroup(M(r"\mathbf z_t =", size=40), mat([["y_t"], ["x_t"]], 40)).arrange(RIGHT, buff=0.2); at(zd, 4.9, 0.95)
        self.play(FadeIn(zd), run_time=0.3)
        self.until("second", 1); self.play(FadeIn(k1), run_time=0.4)
        self.until("matrix"); self.point(VGroup(k1[5], k1[6]))
        self.until("lagged"); self.play(TransformMatchingTex(k1.copy(), k2), run_time=0.7); self.point(VGroup(k2[6], k2[7]), inputs=(k1[6],))
        self.until("pull"); self.play(TransformFromCopy(VGroup(k2[2], *k2[4:7]), k3[2]), TransformFromCopy(VGroup(k2[3], k2[7]), k3[3]),
                                      TransformFromCopy(VGroup(k2[0], k2[1]), VGroup(k3[0], k3[1])), TransformFromCopy(VGroup(k2[8], k2[9]), VGroup(k3[4], k3[5])), run_time=0.8); self.point(k3[2], buff=0.07, inputs=(k2[2], VGroup(k2[5], k2[6])))
        k4[2].set_color(WARM)
        self.until("nineteen's"); self.play(*[TransformFromCopy(k3[i], k4[i]) for i in range(6)], run_time=0.7); self.point(k4[2], buff=0.07, inputs=(k3[2],))
        lg = VGroup(M(r"A_0:\ \text{lag one}", size=38), M(r"A_1:\ \text{lag two}", size=38)).arrange(DOWN, buff=0.25, aligned_edge=LEFT); at(lg, 4.9, -1.9)
        self.until("belongs"); self.play(FadeIn(lg[0]), run_time=0.3)
        self.until("two", 3); self.play(FadeIn(lg[1]), run_time=0.3)
        self.hold()

        # ---- 12. two lags with numbers ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        q1 = product(("1", "1"), ("0.5 - 0.5", "0 + 0.8"), ("0", "0.8"))
        q2 = product(("1", "-1"), ("0.2 + 0.2", "0.1 + 0"), ("0.4", "0.1"), M_=[["0.2", "-0.2"], ["0.1", "0"]])
        for qq in (q1, q2):
            qq.scale(0.86)
        at(q1, 0.9, 0.75); at(q2, 0.9, -0.95); q2.align_to(q1, LEFT)
        t1 = T("lag one, A₀", 28, ACCENT).next_to(q1, LEFT, buff=0.35); t2 = T("lag two, A₁", 28, WARM).next_to(q2, LEFT, buff=0.35)
        t2.align_to(t1, LEFT)
        self.until("Last"); self.play(FadeIn(t1), FadeIn(q1[0]), FadeIn(q1[1]), run_time=0.3); self.point(q1[1])
        self.until("zero", 1); self.play(FadeIn(VGroup(*q1[2:])), run_time=0.4); self.point(q1[5], inputs=(q1[3],))
        self.until("before"); self.play(FadeIn(t2), FadeIn(q2[0]), FadeIn(q2[1]), run_time=0.3); self.point(q2[1])
        self.until("adds"); self.play(FadeIn(VGroup(*q2[2:])), run_time=0.4); self.point(q2[5], inputs=(q2[3],))
        tot = VGroup(mat([["0"], ["0.8"]], 40), M("+", size=40), mat([["0.4"], ["0.1"]], 40), M("=", size=40), mat([["0.4"], ["0.9"]], 40)).arrange(RIGHT, buff=0.22)
        at(tot, 0.3, -2.75)
        tl = VGroup(T("output", 28, ACCENT), T("rate", 28, WARM))
        for lab, e in zip(tl, tot[4].get_entries()):
            lab.next_to(tot[4], RIGHT, buff=0.3).set_y(e.get_y())
        self.until("Add"); self.play(FadeIn(tot), FadeIn(tl), run_time=0.4)
        self.until("output"); self.point(tot[4].get_entries()[0], inputs=(tot[0].get_entries()[0], tot[2].get_entries()[0]))
        self.until("rate"); self.point(tot[4].get_entries()[1], inputs=(tot[0].get_entries()[1], tot[2].get_entries()[1]))
        self.hold()

        # ---- 13. counting ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        f = at(M("k", "\\,(", "1", "+", "kp", ")", size=60), 0, 1.0)
        fl = VGroup(T("equations", 28, SOFT).next_to(f[0], DOWN, buff=0.4).shift(LEFT * 0.35), T("constant", 28, SOFT).next_to(f[2], UP, buff=0.3),
                    T("k variables × p lags", 28, SOFT).next_to(f[4], DOWN, buff=0.36).shift(RIGHT * 1.0))
        ct = Table([[r"\text{variables } k", r"\text{lags } p", r"\text{per equation}", r"\text{total}"], ["2", "1", "1 + 2 = 3", "6"],
                    ["2", "4", "1 + 8 = 9", "18"], ["3", "4", "1 + 12 = 13", "39"], ["6", "4", "1 + 24 = 25", "150"]],
                   widths=[2.4, 1.8, 3.2, 1.8], row_h=0.62, size=40, head_size=34)
        at(ct, 0, -1.85)
        self.until("equation"); self.play(FadeIn(f), FadeIn(fl[0]), run_time=0.4)
        self.until("constant"); self.play(FadeIn(fl[1]), run_time=0.25); self.point(f[2])
        self.until("lag", 1); self.play(FadeIn(fl[2]), run_time=0.25); self.point(f[4])
        self.until("Two"); self.play(FadeIn(ct.row(0)), FadeIn(ct.rule), FadeIn(ct.row(1)), run_time=0.4)
        self.until("six", 1); self.point(ct.cells[1][3], inputs=(ct.cells[1][0], ct.cells[1][2]))
        self.until("Three"); self.play(FadeIn(ct.row(2)), FadeIn(ct.row(3)), run_time=0.4)
        self.until("thirty"); self.point(ct.cells[3][3], inputs=(ct.cells[3][0], ct.cells[3][2]))
        self.until("Six"); self.play(FadeIn(ct.row(4)), run_time=0.3); self.until("hundred"); self.point(ct.cells[4][3], inputs=(ct.cells[4][0], ct.cells[4][2]))
        self.hold()

        # ---- 14. information criteria ----
        self.play(*self.step(14), *self.clear_but(), run_time=0.5)
        fr = lambda v, d=3: f"{v:.{d}f}" if abs(v) > 1e-9 else "0"  # noqa: E731
        it = Table([[r"\text{lags}", "K", r"\hat\sigma^2", r"\text{misfit } \ln\hat\sigma^2", r"\text{AIC}", r"\text{BIC}"]] +
                   [[str(p), str(K), fr(s, 2), fr(m), fr(a), fr(b)] for p, K, s, m, a, b in ic],
                   widths=[1.3, 1.1, 1.5, 2.6, 1.7, 1.7], row_h=0.68, size=40, head_size=34)
        at(it, 0, 0.0)
        for r in range(5):
            for c in (4, 5):
                it.cells[r][c].set_opacity(0)
        fa = M(r"\text{AIC} = \ln\hat\sigma^2 + 2\,\tfrac{K}{T}", size=42); fb = M(r"\text{BIC} = \ln\hat\sigma^2 + \ln T\,\tfrac{K}{T}", size=42)
        ff = VGroup(fa, fb).arrange(RIGHT, buff=1.3); at(ff, 0, -2.5)
        nt = at(T("output equation, T = 100 quarters, K coefficients (illustrative)", 28, SOFT), 0, -3.3)
        self.play(FadeIn(it), FadeIn(nt), run_time=0.4)
        self.until("misfit"); self.point(it.column(3, range(1, 5)))
        self.until("price"); self.play(FadeIn(fa), *[it.cells[r][4].animate.set_opacity(1) for r in range(5)], run_time=0.4)
        self.until("picks", 1); self.point(it.cells[2][4], inputs=(it.cells[2][1], it.cells[2][3]))
        self.until("charges"); self.play(FadeIn(fb), *[it.cells[r][5].animate.set_opacity(1) for r in range(5)], run_time=0.4)
        self.until("picks", 2); self.point(it.cells[1][5], inputs=(it.cells[1][1], it.cells[1][3]))
        self.hold()

        # ---- 15. payoff ----
        self.play(*self.step(15), *self.clear_but(), run_time=0.5)
        s = at(slide19(), 0, 0.75)
        al = M("A(L) = A_0 + A_1 L + A_2 L^2 + \\dots", size=42, color=WARM); at(al, 0, -0.85)
        an = VGroup(T("today", 26, SOFT).next_to(s[0], UP, buff=0.25), T("what the past predicts", 26, SOFT).next_to(VGroup(s[2], s[3]), UP, buff=0.25),
                    T("surprises", 26, SOFT).next_to(s[5], UP, buff=0.25))
        an[2].align_to(an[0], DOWN); an[1].align_to(an[0], DOWN)
        self.play(FadeIn(s), run_time=0.4)
        self.until("Today's"); self.play(FadeIn(an[0]), run_time=0.2); self.point(s[0])
        self.until("past"); self.play(FadeIn(an[1]), run_time=0.2); self.point(VGroup(s[2], s[3])); self.play(FadeIn(al), run_time=0.3)
        self.until("surprises"); self.play(FadeIn(an[2]), run_time=0.2); self.point(s[5])
        now = at(T("Now you can read slide 19's line: two equations, any number of lags.", 29, OK), 0, -2.0)
        self.until("Now"); self.play(FadeIn(now), run_time=0.4)
        nx = at(T("Next: one surprise, followed quarter by quarter.", 30, ACCENT), 0, -2.85)
        self.until("Next"); self.play(FadeIn(nx), run_time=0.4)
        self.hold(0.8)


class ImpulseResponse(Lesson):
    """C3 (note §4.1–4.7, lab lesson 3 Watch screen, lecture 1.5 clip 3). Illustrative.
    y = 0.5y₋₁ − 0.5x₋₁, x = b1 y₋₁ + 0.8x₋₁, surprise u_x0 = 1. b1 = 0: y 0, −0.5, −0.65, −0.645, −0.5785; x 1, 0.8, 0.64, 0.512.
    b2 = 0: y −0.5, −0.25, −0.125. b2 = 1.1: y −0.5, −0.8, −1.005. b1 = 0.4: x2 = 0.44, y3 = −0.545, y6 = 0.08.
    Difference: note §2.4's quarters 4–8, rerun with u_x4 = 0.8: y 1, 0.5, −0.35, −0.355.
    Sources: Verbeek ch. 9 p. 363 (IRF); Chiang ch. 4 pp. 53–54, ch. 17 pp. 552–554; Walsh ch. 1 p. 20."""
    TITLE = "One surprise, followed quarter by quarter"
    REF = "1.5 c3"
    STEPS = [
        "Puzzle: the rate jumps once, today. When is output at its lowest?",
        "Quarter 0: the rate is 1 point above normal, output has not moved.",
        "Quarter 1: the high rate reaches output.",
        "Pause: feed quarter 1 back in. What is output in quarter 2?",
        "Output −0.65: old damage plus new drag.",
        "The whole path is the impulse response: a hump.",
        "Why a hump? Recovery grows while the drag shrinks.",
        "Take away the rate's momentum, and the hump is gone.",
        "\"Real quarters are full of surprises, so this is useless\"? No.",
        "With matrices: apply A₀ again and again.",
        "Does it die out? Only if deviations shrink every quarter.",
        "Let the bank react: it cuts when output is low.",
        "The answer: a hump. Next: all past surprises added up.",
    ]
    SAY = [
        "Everything is normal. Then, out of the blue, the central bank raises its rate by one point. Just one surprise. After that, the rate drifts back. "
        "So when is output at its lowest? Right away, when the rate is highest? Let's follow it.",
        "Here is our VAR, without errors. In quarter zero the rate jumps to one. Output stays at zero, because it only looks at last quarter's rate, and last quarter was normal.",
        "Quarter one. Output keeps half of zero, and loses half of one. Minus one half. The rate keeps eighty percent of itself: zero point eight.",
        "Your turn. Now quarter one is last quarter. Output was minus one half, and the rate was zero point eight. What is output in quarter two? Think for three seconds.",
        "Half of minus one half is minus zero point two five. Half of zero point eight is zero point four, and it pulls down. Together, minus zero point six five. "
        "Output is lower than before, although the rate is already falling.",
        "Keep going. Quarter three, minus zero point six four five, a touch better. From there output climbs back. The surprise is the impulse, and this whole path is the response. "
        "Its shape is a hump, with the bottom in quarter two.",
        "Why? Look at the change in output. Two forces. Recovery pushes output up, by half of the gap. The drag of the rate pushes it down. At first there is no gap, so drag wins. "
        "In quarter three, recovery is zero point three two five, and the drag zero point three two. Recovery wins, just. That's the turning point.",
        "So the hump needs a rate that stays high for a while. Suppose the rate were back to normal after one quarter. Then output falls to minus one half, and heals from there. "
        "No new drag, no hump.",
        "But wait. In real life there is a new surprise every quarter. Take our old quarters four to seven, and rerun them with the rate surprise one point lower. All other surprises stay. "
        "Output changes, of course. But look at the difference between the two histories. Zero, minus one half, minus zero point six five. Our path again. The other surprises cancel.",
        "Now the short way. Each quarter multiplies by the matrix A zero. Two quarters means A zero times A zero. Row times column, one column at a time. Look at the right column: minus zero point six five, "
        "and zero point six four. That's quarter two. The column says whose surprise. The row says who responds.",
        "Does every response fade? Ours does, because the rate shrinks to eighty percent each quarter, and output keeps only half. If the rate grew by ten percent each quarter, output would "
        "fall further and further. That VAR explodes. Fading needs numbers below one, in size.",
        "Last twist: this bank reacts to output. Zero point four points lower, for each percent of slump. In quarter two, the rate is only zero point four four. So output recovers sooner, from quarter three on. "
        "It even overshoots a little, in quarter six. That's feedback.",
        "So, when is output at its lowest? Not today, but two quarters later in our example, because new drag arrives before the old damage has healed. Now you can read an impulse response. "
        "Next, we add up all the surprises of the past.",
    ]

    def construct(self):
        self.begin()

        # ---- numbers (checked) ----
        def path(a1=.5, a2=-.5, b1=0., b2=.8, H=12):
            y, x = [0.], [1.]
            for _ in range(H):
                y0, x0 = y[-1], x[-1]
                y.append(a1 * y0 + a2 * x0); x.append(b1 * y0 + b2 * x0)
            return y, x
        y, x = path()
        assert np.allclose(y[:5], [0, -.5, -.65, -.645, -.5785]) and np.allclose(x[:4], [1, .8, .64, .512])
        yq, _ = path(b2=0.); ye, xe = path(b2=1.1); yf, xf = path(b1=.4)
        assert np.allclose(yq[1:4], [-.5, -.25, -.125]) and np.isclose(xf[2], .44) and np.isclose(yf[3], -.545) and 0 < yf[6] < .1
        A = np.array([[.5, -.5], [0, .8]]); assert np.allclose(A @ A, [[.25, -.65], [0, .64]])
        uy, ux = [0, 0, -.5, .5], [.8, .2, 1.2, .4]   # quarters 4..7, the rate's surprise in 4 cut from 1.8 to 0.8
        ry, rx, yy, xx = [], [], 1, -1
        for a, b in zip(uy, ux):
            yy, xx = .5 * yy - .5 * xx + a, .8 * xx + b; ry.append(yy); rx.append(xx)
        assert np.allclose(ry, [1, .5, -.35, -.355]) and np.allclose(np.array(Y[4:8]) - ry, y[:4])

        def at(m, px, py):
            return m.move_to(np.array([px, py, 0]))

        def num(v, d=3):
            s = f"{v:.{d}f}".rstrip("0").rstrip("."); return "0" if s in ("-0", "") else s

        def chart(H=12, lo=-0.8, hi=1.0, step=0.4, w=6.1, h=4.3, cx=-2.85, cy=-1.0):
            ax = Axes(x_range=[0, H, 1], y_range=[lo, hi, step], x_length=w, y_length=h, tips=False,
                      axis_config={"color": SOFT, "include_ticks": False})
            ax.move_to(np.array([cx, cy, 0]))
            ax.x_axis.set_opacity(0)
            zero = Line(ax.c2p(0, 0), ax.c2p(H, 0), color=SOFT, stroke_width=2)
            vals = [v for v in np.arange(-2, 2.01, 0.5) if lo <= v <= hi]
            yl = VGroup(*[T(f"{v:g}".replace("-", "−"), 24, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.2) for v in vals])
            xl = VGroup(*[T(str(t), 24, SOFT).next_to(ax.c2p(t, lo), DOWN, buff=0.12) for t in range(0, H + 1, 2)])
            nm = T("quarters since the surprise", 24, SOFT).next_to(xl, DOWN, buff=0.1)
            return ax, VGroup(ax, zero, yl, xl, nm)

        def dots(ax, v, color, r=0.075):
            return [Dot(ax.c2p(t, q), radius=r, color=color) for t, q in enumerate(v)]

        def line(ax, v, color, dashed=False, a=0, b=None):
            b = len(v) - 1 if b is None else b
            p = VMobject(color=color, stroke_width=4).set_points_as_corners([ax.c2p(t, v[t]) for t in range(a, b + 1)])
            return DashedVMobject(p, num_dashes=40, color=color) if dashed else p

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        ax, gx = chart()
        dx, dy = dots(ax, x, WARM), dots(ax, y, ACCENT)
        lr, lo_ = T("policy rate", 28, WARM), T("output", 28, ACCENT)
        lr.next_to(ax.c2p(5, 0.52), RIGHT, buff=0); lo_.next_to(ax.c2p(7.5, -0.55), RIGHT, buff=0)
        self.play(FadeIn(gx), run_time=0.5)
        self.until("one"); self.play(FadeIn(dx[0], scale=2), run_time=0.3); self.point(dx[0], buff=0.14)
        lx = line(ax, x, WARM)
        self.until("drifts"); self.unpoint(); self.play(Create(lx), FadeIn(lr), run_time=1.0)
        ques = VGroup(T("When is output", 32), T("at its lowest?", 32)).arrange(DOWN, buff=0.15); at(ques, 3.9, 0.3)
        qm = at(T("Right away?", 32, WARM), 3.9, -0.9)
        self.until("output"); self.play(FadeIn(ques), FadeIn(lo_), run_time=0.4)
        self.until("Right"); self.play(FadeIn(qm), run_time=0.3)
        self.hold()

        # ---- 2. quarter 0 ----
        self.unpoint()
        ey = M("y_t", "=", "0.5\\,y_{t-1}", "-", "0.5\\,x_{t-1}", size=42); ex = M("x_t", "=", "0.8\\,x_{t-1}", size=42)
        at(ey, 3.9, 1.35); ex.next_to(ey, DOWN, buff=0.25).align_to(ey, LEFT)
        ey[0].set_color(ACCENT); ex[0].set_color(WARM)
        self.play(*self.step(2), FadeOut(ques), FadeOut(qm), FadeOut(lx), run_time=0.5)
        rows = [["h", "y", "x"]] + [[str(t), num(y[t], 4 if t == 4 else 3), num(x[t])] for t in range(4)]
        tb = at(Table(rows, widths=[1.0, 1.9, 1.7], row_h=0.62, size=42, head_size=42), 3.9, -2.05)
        tb.cells[0][1].set_color(ACCENT); tb.cells[0][2].set_color(WARM)
        for r in range(1, 5):
            tb.row(r).set_opacity(0)
        show = lambda *c: [m.animate.set_opacity(1) for m in c]  # noqa: E731
        self.play(FadeIn(ey), FadeIn(ex), run_time=0.4)
        self.until("quarter", 1); self.play(FadeIn(tb), run_time=0.3); self.play(*show(tb.cells[1][0], tb.cells[1][2]), run_time=0.2); self.point(tb.cells[1][2], inputs=(dx[0],))
        self.until("Output"); self.play(*show(tb.cells[1][1]), FadeIn(dy[0]), run_time=0.3); self.point(tb.cells[1][1], inputs=(dy[0],))
        self.until("last"); self.point(ey[4])
        self.hold()

        # ---- 3. quarter 1 ----
        self.play(*self.step(3), run_time=0.4)
        cy1 = at(M("0.5 \\times 0", "-", "0.5 \\times 1", "=", "-0.5", size=40), 3.9, 0.05)
        self.until("half", 1); self.play(FadeIn(cy1[0]), run_time=0.2); self.point(cy1[0], inputs=(ey[2], tb.cells[1][1]))
        self.until("loses"); self.play(FadeIn(cy1[1]), FadeIn(cy1[2]), run_time=0.2); self.point(cy1[2], inputs=(ey[4], tb.cells[1][2]))
        self.until("Minus"); self.play(FadeIn(cy1[3]), FadeIn(cy1[4]), *show(tb.cells[2][0], tb.cells[2][1]), FadeIn(dy[1]), run_time=0.3)
        self.point(tb.cells[2][1], inputs=(cy1[4], dy[1]))
        self.until("rate"); self.play(*show(tb.cells[2][2]), FadeIn(dx[1]), run_time=0.3); self.point(tb.cells[2][2], inputs=(ex[2], tb.cells[1][2]))
        self.hold()

        # ---- 4. pause ----
        self.unpoint()
        self.play(*self.step(4), FadeOut(cy1), run_time=0.4)
        self.until("minus"); self.point(tb.cells[2][1])
        self.until("eight"); self.point(tb.cells[2][2])
        q = M("?", size=44, color=WARM).move_to(tb.cells[3][1])
        self.until("What"); self.play(*show(tb.cells[3][0]), FadeIn(q), run_time=0.3); self.point(q)
        self.hold(-0.3)
        self.countdown(3, where=np.array([6.35, -2.65, 0]))

        # ---- 5. answer ----
        self.unpoint()
        self.play(*self.step(5), run_time=0.4)
        cy2 = at(M("-0.25", "-", "0.4", "=", "-0.65", size=42), 3.9, 0.05)
        self.until("minus", 2); self.play(FadeIn(cy2[0]), run_time=0.2); self.point(cy2[0], inputs=(ey[2], tb.cells[2][1]))
        self.until("point", 3); self.play(FadeIn(cy2[1]), FadeIn(cy2[2]), run_time=0.2); self.point(cy2[2], inputs=(ey[4], tb.cells[2][2]))
        self.until("Together"); self.play(FadeIn(cy2[3]), FadeIn(cy2[4]), FadeOut(q), *show(tb.cells[3][1]), FadeIn(dy[2]), run_time=0.3)
        self.point(cy2[4], inputs=(cy2[0], cy2[2]))
        self.until("lower"); self.play(*show(tb.cells[3][2]), FadeIn(dx[2]), run_time=0.3); self.point(dy[2], buff=0.12, inputs=(dy[1],))
        self.hold()

        # ---- 6. the response ----
        self.unpoint()
        self.play(*self.step(6), FadeOut(cy2), run_time=0.4)
        self.until("three"); self.play(*show(*tb.row(4)), FadeIn(dx[3]), FadeIn(dy[3]), run_time=0.3); self.point(tb.cells[4][1], inputs=(dy[3],))
        self.until("climbs"); self.unpoint()
        ly = line(ax, y, ACCENT)
        self.play(LaggedStart(*[FadeIn(VGroup(a, b)) for a, b in zip(dx[4:], dy[4:])], lag_ratio=0.12), run_time=1.0)
        self.play(Create(ly), Create(lx), run_time=0.7)
        imp = T("impulse", 26, WARM).next_to(dx[0], RIGHT, buff=0.3).shift(UP * 0.12)
        self.until("impulse"); self.play(FadeIn(imp), run_time=0.2); self.point(dx[0], buff=0.12)
        self.until("response"); self.point(ly, buff=0.1)
        self.until("bottom"); self.point(dy[2], buff=0.12, inputs=(tb.cells[3][1],))
        self.hold()

        # ---- 7. why ----
        self.unpoint()
        self.play(*self.step(7), FadeOut(tb), FadeOut(ey), FadeOut(ex), FadeOut(imp), run_time=0.4)
        eq = at(M("y_h - y_{h-1}", "=", "-0.5\\,y_{h-1}", "-\\,0.5\\,x_{h-1}", size=38), 3.75, 1.3)
        eq[2].set_color(OK); eq[3].set_color(WARM)
        wr = [["h", r"\text{recovery}", r"\text{drag}", r"\text{change}"]]
        for t in range(1, 5):
            c = -.5 * y[t - 1] - .5 * x[t - 1]
            wr.append([str(t), num(-.5 * y[t - 1], 4), num(-.5 * x[t - 1]), ("+" if c > 0 else "") + num(c, 4)])
        wt = at(Table(wr, widths=[0.6, 1.75, 1.6, 1.7], row_h=0.66, size=38, head_size=34), 3.85, -0.85)
        wt.cells[0][1].set_color(OK); wt.cells[0][2].set_color(WARM)
        for r in range(2, 5):
            wt.row(r).set_opacity(0)
        self.until("change"); self.play(FadeIn(eq), run_time=0.3); self.point(eq[0])
        self.until("Recovery", 1); self.point(eq[2])
        self.until("drag", 1); self.point(eq[3])
        self.until("first"); self.play(FadeIn(wt), run_time=0.3); self.point(wt.cells[1][3], inputs=(wt.cells[1][1], wt.cells[1][2]))
        self.until("quarter"); self.play(*[m.animate.set_opacity(1) for r in (2, 3) for m in wt.row(r)], run_time=0.3)
        self.until("three", 2); self.point(wt.cells[3][1])
        self.until("drag", 3); self.point(wt.cells[3][2])
        self.until("Recovery", 2); self.play(*show(*wt.row(4)), run_time=0.2); self.point(wt.cells[3][3], inputs=(wt.cells[3][1], wt.cells[3][2]))
        self.until("turning"); self.point(VGroup(dy[2], dy[3]), buff=0.12)
        self.hold()

        # ---- 8. no persistence ----
        self.unpoint()
        self.play(*self.step(8), FadeOut(eq), FadeOut(wt), *[d.animate.set_opacity(0.25) for d in dx + dy], lx.animate.set_stroke(opacity=0.25), ly.animate.set_stroke(opacity=0.25), run_time=0.5)
        xq = [1.] + [0.] * 12
        dq, dxq = dots(ax, yq, ACCENT, 0.085), dots(ax, xq, WARM, 0.085)
        lq, lxq = line(ax, yq, ACCENT), line(ax, xq, WARM)
        ct = Table([["h", "y", "x"], ["0", "0", "1"], ["1", "-0.5", "0"], ["2", "-0.25", "0"], ["3", "-0.125", "0"]], widths=[1.0, 1.9, 1.3], row_h=0.62, size=42, head_size=42)
        at(ct, 3.9, -0.6); ct.cells[0][1].set_color(ACCENT); ct.cells[0][2].set_color(WARM)
        ch = T("rate back after one quarter", 28, SOFT).next_to(ct, UP, buff=0.35)
        for r in range(1, 5):
            ct.cells[r][1].set_opacity(0)
        self.until("Suppose"); self.play(FadeIn(ch), FadeIn(ct), Create(lxq), FadeIn(VGroup(*dxq)), run_time=0.7); self.point(ct.cells[2][2])
        self.until("falls"); self.play(*show(ct.cells[1][1], ct.cells[2][1]), FadeIn(dq[0]), FadeIn(dq[1]), run_time=0.3); self.point(ct.cells[2][1], inputs=(dq[1],))
        self.until("heals"); self.play(*show(ct.cells[3][1], ct.cells[4][1]), Create(lq), FadeIn(VGroup(*dq[2:])), run_time=0.8)
        self.point(VGroup(ct.cells[3][1], ct.cells[4][1]))
        self.hold()

        # ---- 9. two histories ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        dr = [[r"\text{quarter}", r"\text{actual } y", r"\text{rerun } y", r"\text{difference}", r"\text{our path}"]]
        dr += [[str(4 + i), num(Y[4 + i]), num(ry[i]), num(Y[4 + i] - ry[i]), num(y[i])] for i in range(4)]
        dt = at(Table(dr, widths=[1.8, 2.1, 2.1, 2.3, 2.1], row_h=0.74, size=46, head_size=38), 0, -0.2)
        for r in range(5):
            for c in (2, 3, 4):
                dt.cells[r][c].set_opacity(0)
        n1 = VGroup(T("rerun: the rate's surprise in quarter 4 is 0.8 instead of 1.8;", 28, SOFT), T("every other surprise is the same", 28, SOFT)).arrange(DOWN, buff=0.14)
        at(n1, 0, -2.95)
        self.until("Take"); self.play(FadeIn(dt), run_time=0.4)
        self.until("rerun"); self.play(FadeIn(n1), *show(*[dt.cells[r][2] for r in range(5)]), run_time=0.4)
        self.until("changes"); self.point(dt.column(2, range(1, 5)), inputs=(dt.column(1, range(1, 5)),))
        self.until("difference"); self.play(*show(*[dt.cells[r][3] for r in range(5)]), run_time=0.3)
        self.until("Zero"); self.point(dt.cells[1][3], inputs=(dt.cells[1][1], dt.cells[1][2]))
        self.until("half"); self.point(dt.cells[2][3], inputs=(dt.cells[2][1], dt.cells[2][2]))
        self.until("six"); self.point(dt.cells[3][3], inputs=(dt.cells[3][1], dt.cells[3][2]))
        self.until("path"); self.play(*show(*[dt.cells[r][4] for r in range(5)]), run_time=0.3); self.point(dt.column(3, range(1, 5)), inputs=(dt.column(4, range(1, 5)),))
        self.hold()

        # ---- 10. matrices ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        p = at(M(r"\mathbf z_1 = A_0\,\mathbf z_0,", r"\qquad \mathbf z_2 = A_0 A_0\,\mathbf z_0", size=46), 0, 1.35)
        m1 = mat([["0.5", "-0.5"], ["0", "0.8"]], 46, hb=1.15); m2 = m1.copy(); m3 = mat([["0.25", "-0.65"], ["0", "0.64"]], 46, hb=1.3)
        pr = VGroup(m1, m2, M("=", size=46), m3).arrange(RIGHT, buff=0.35); at(pr, 0.4, -0.65)
        e1, e2, e3 = m1.get_entries(), m2.get_entries(), m3.get_entries()
        nms = VGroup(M("A_0", size=40, color=SOFT).next_to(m1, UP, buff=0.2), M("A_0", size=40, color=SOFT).next_to(m2, UP, buff=0.2))
        self.until("multiplies"); self.play(FadeIn(p[0]), run_time=0.3)
        self.until("Two"); self.play(FadeIn(p[1]), run_time=0.3); self.play(FadeIn(m1), FadeIn(m2), FadeIn(nms), run_time=0.4)
        self.until("column", 1); self.play(FadeIn(pr[2]), FadeIn(m3.get_brackets()), FadeIn(e3[0]), FadeIn(e3[2]), run_time=0.3)
        self.point(VGroup(e3[0], e3[2]), inputs=(m1, VGroup(e2[0], e2[2])))
        self.until("right"); self.play(FadeIn(e3[1]), FadeIn(e3[3]), run_time=0.3); self.point(VGroup(e3[1], e3[3]), inputs=(m1, VGroup(e2[1], e2[3])))
        c1 = at(M("0.5 \\times (-0.5) - 0.5 \\times 0.8 = -0.65", size=38, color=SOFT), 0.4, -2.0)
        self.until("minus"); self.play(FadeIn(c1), run_time=0.3); self.point(e3[1], inputs=(VGroup(e1[0], e1[1]), VGroup(e2[1], e2[3])))
        q2 = T("quarter 2", 28, WARM).next_to(VGroup(e3[1], e3[3]), UP, buff=0.35)
        self.until("quarter", 2); self.play(FadeIn(q2), run_time=0.2); self.point(VGroup(e3[1], e3[3]))
        leg = at(T("column: whose surprise (left: output, right: the rate)", 28, SOFT), 0, -2.65)
        leg2 = T("row: who responds (top: output, bottom: the rate)", 28, SOFT).next_to(leg, DOWN, buff=0.18).align_to(leg, LEFT)
        self.until("whose"); self.play(FadeIn(leg), run_time=0.25)
        self.until("row", 2); self.play(FadeIn(leg2), run_time=0.25); self.point(VGroup(e3[0], e3[1]))
        self.hold()

        # ---- 11. fade or explode ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        ax2, g2 = chart(H=8, lo=-1.9, hi=2.2, step=0.5, w=6.1, h=4.5, cx=-2.85, cy=-0.95)
        a_x, a_y = line(ax2, x[:9], WARM), line(ax2, y[:9], ACCENT)
        b_x, b_y = line(ax2, xe[:9], WARM, True), line(ax2, ye[:9], ACCENT, True)
        t8 = T("rate", 26, WARM).next_to(ax2.c2p(2.2, 0.62), UR, buff=0.05); t9 = T("output", 26, ACCENT).next_to(ax2.c2p(6.2, -0.42), DOWN, buff=0.1)
        self.play(FadeIn(g2), Create(a_x), Create(a_y), FadeIn(t8), FadeIn(t9), run_time=0.8)
        th = Table([["h", "0.8^h", "1.1^h"]] + [[str(t), num(.8 ** t), num(1.1 ** t)] for t in range(4)], widths=[0.9, 1.7, 1.7], row_h=0.62, size=42, head_size=42)
        at(th, 3.9, -0.3)
        for r in range(5):
            th.cells[r][2].set_opacity(0)
        self.until("shrinks"); self.play(FadeIn(th), run_time=0.3); self.point(th.column(1, range(1, 5)))
        self.until("grew"); self.unpoint(); self.play(*show(*[th.cells[r][2] for r in range(5)]), Create(b_x), run_time=0.6); self.point(th.column(2, range(1, 5)))
        self.until("fall"); self.unpoint(); self.play(Create(b_y), run_time=0.8)
        bx = T("explodes", 28, BAD).move_to(ax2.c2p(3.4, -1.6))
        self.until("explodes"); self.play(FadeIn(bx), run_time=0.3)
        ru = at(T("dies out only if the size is below 1", 28, OK), 3.9, -2.75)
        self.until("Fading"); self.play(FadeIn(ru), run_time=0.3); self.point(ru)
        self.hold()

        # ---- 12. feedback ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        ax3, g3 = chart()
        ox, oy = line(ax3, x, WARM, True).set_opacity(0.55), line(ax3, y, ACCENT, True).set_opacity(0.55)
        nx_, ny_ = line(ax3, xf, WARM), line(ax3, yf, ACCENT)
        dfx, dfy = dots(ax3, xf, WARM), dots(ax3, yf, ACCENT)
        ef = at(M("x_t", "=", "0.4\\,y_{t-1}", "+", "0.8\\,x_{t-1}", size=42), 3.9, 1.35); ef[0].set_color(WARM)
        ft = Table([["h", "y", "x"], ["1", "-0.5", "0.8"], ["2", "-0.65", "0.44"], ["3", "-0.545", "0.09"], ["6", "0.08", "-0.23"]], widths=[1.0, 1.9, 1.7], row_h=0.62, size=42, head_size=42)
        at(ft, 3.9, -1.05); ft.cells[0][1].set_color(ACCENT); ft.cells[0][2].set_color(WARM)
        for r in range(2, 5):
            ft.row(r).set_opacity(0)
        kl = VGroup(T("solid: the bank reacts", 26, SOFT), T("dashed: it does not", 26, SOFT)).arrange(DOWN, buff=0.1, aligned_edge=LEFT); at(kl, 3.9, -3.2)
        self.play(FadeIn(g3), FadeIn(ox), FadeIn(oy), FadeIn(kl), run_time=0.5)
        self.until("Zero", 1); self.play(FadeIn(ef), run_time=0.3); self.point(ef[2])
        self.until("quarter", 1); self.play(FadeIn(ft), run_time=0.2); self.play(*show(*ft.row(2)), *[FadeIn(VGroup(dfx[t], dfy[t])) for t in range(3)], run_time=0.4)
        cx2 = M("0.4 \\times (-0.5) + 0.8 \\times 0.8 = 0.44", size=34, color=SOFT); at(cx2, 3.9, 0.72)
        self.until("only"); self.play(FadeIn(cx2), run_time=0.2); self.point(ft.cells[2][2], inputs=(ft.cells[1][1], ft.cells[1][2]))
        self.until("sooner"); self.play(*show(*ft.row(3)), FadeIn(dfx[3]), FadeIn(dfy[3]), run_time=0.3); self.point(ft.cells[3][1], inputs=(dfy[3],))
        self.until("overshoots"); self.play(*show(*ft.row(4)), Create(nx_), Create(ny_), FadeIn(VGroup(*dfx[4:], *dfy[4:])), run_time=0.8); self.point(ft.cells[4][1], inputs=(dfy[6],))
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        ax4, g4 = chart()
        fx, fy = line(ax4, x, WARM), line(ax4, y, ACCENT)
        d2 = Dot(ax4.c2p(2, y[2]), radius=0.09, color=ACCENT); d0 = Dot(ax4.c2p(0, 1), radius=0.09, color=WARM)
        r4 = T("policy rate", 28, WARM).next_to(ax4.c2p(5, 0.52), RIGHT, buff=0); o4 = T("output", 28, ACCENT).next_to(ax4.c2p(7.5, -0.55), RIGHT, buff=0)
        self.play(FadeIn(g4), FadeIn(fx), FadeIn(fy), FadeIn(d2), FadeIn(d0), FadeIn(r4), FadeIn(o4), run_time=0.5)
        self.until("two"); self.point(d2, buff=0.14)
        a1 = VGroup(T("Lowest in quarter 2:", 30), T("new drag arrives before", 30), T("the old damage has healed.", 30)).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        at(a1, 3.9, 0.75)
        self.until("because"); self.play(FadeIn(a1), run_time=0.3)
        now = VGroup(T("Now you can read", 30, OK), T("an impulse response.", 30, OK)).arrange(DOWN, buff=0.16, aligned_edge=LEFT); at(now, 3.9, -0.8).align_to(a1, LEFT)
        self.until("Now"); self.play(FadeIn(now), run_time=0.3)
        nx = VGroup(T("Next: output as the sum", 30, ACCENT), T("of all past surprises.", 30, ACCENT)).arrange(DOWN, buff=0.16, aligned_edge=LEFT); at(nx, 3.9, -2.1).align_to(a1, LEFT)
        self.until("Next"); self.play(FadeIn(nx), run_time=0.3)
        self.hold(0.8)


class PastSurprises(Lesson):
    """C4 (note §5.1–5.6 and 6.2, lab lesson 4 Watch screen, lecture 1.5 clip 4). Illustrative.
    One variable: u = 4, 0, −2, 1, y = 0.5y₋₁ + u → 4, 2, −1, 0.5 = 1 − 1 + 0 + 0.5. 1 + 0.5 + 0.25 + … = 2.
    Walsh eq. 1.10 weights 0, −0.5, −0.25, −0.125; our economy 0, −0.5, −0.65, −0.645, …; b2 = 0.3: 0, −0.5, −0.4, −0.245.
    Quarter 8 (note §2.4): rate's surprises −2.156, own −0.383, start 0.538 → −2.
    Sources: Walsh ch. 1 p. 18 (eq. 1.10); Verbeek ch. 8 pp. 291, 295, ch. 9 p. 363; Mankiw ch. 4 p. 90 n. 3; slide 19."""
    TITLE = "Output as a sum of past surprises"
    REF = "1.5 c4"
    STEPS = [
        "Puzzle: output is at −2 in quarter 8. Which surprises did it?",
        "Start simple: keep half of the past, add a surprise.",
        "Unroll it: replace the past until only surprises are left.",
        "Pause: 1 + 0.5 + 0.25 + 0.125 + … What is the total?",
        "The total is 2: a geometric series.",
        "The lag operator says it in one line.",
        "Walsh's example: the weights are 0, −0.5, −0.25, −0.125.",
        "Our economy: the weights are the impulse response.",
        "Quarter 8: each rate surprise times the weight for its age.",
        "Add it all up: −2.156 − 0.383 + 0.538 = −2.",
        "\"Only surprises in the sum, so only surprises matter\"? No.",
        "Change the bank's rule, and the weights change.",
        "The answer: old surprises in the rate. Next: were they policy?",
    ]
    SAY = [
        "Here are our eight quarters again. In quarter eight, output is two percent below normal. But the bad surprise in output that quarter was only minus one half. "
        "So where does the rest come from? From the past. Let's find out which surprises did it.",
        "Start simple. One variable that keeps half of its past, and adds a surprise. The surprises are four, zero, minus two, and one. So it starts at four. Then two. "
        "Then one, minus two, makes minus one. And last, minus one half, plus one. One half.",
        "Where does that last one half come from? Quarter four is its own surprise, plus half of quarter three. But quarter three is also a surprise, plus half of quarter two. Replace it. "
        "And again. In the end, only surprises are left, with weights that shrink with age. One, minus one, zero, and one half. Together, one half. Same answer.",
        "Now go back forever. The weights are one, plus a half, plus a quarter, plus an eighth, and so on, without end. What does that add up to? Infinity? Think for three seconds.",
        "Two. Each new piece covers half of what is missing. Here's the trick. Call the total S. Half of S is the same sum, without its first term. So S minus half of S is one, and S is two. "
        "In general, it's one, divided by one minus theta, as long as theta is below one in size.",
        "The lag operator says all this in one line. One minus theta L, times our variable, is the surprise. Divide by the bracket, and out comes the same sum. L means one quarter back, "
        "so each old surprise gets its weight. This is the moving average form.",
        "Now a real VAR. In Walsh's example, the rate is nothing but its surprise, and output feels it one quarter later. So what weight does a rate surprise get? Zero when it is new. "
        "Then minus one half. Then half of that, and half again. You have seen these numbers. They are an impulse response.",
        "In our economy, the rate keeps eighty percent. So an old surprise keeps hitting. The weights are zero, minus one half, minus zero point six five, minus zero point six four five. "
        "That's the path from the last clip. And that's the big idea: the weights are the impulse response.",
        "Back to quarter eight. Take every surprise in the rate, and give it the weight for its age. Quarter four's was the biggest, one point eight. It is four quarters old, so its weight is "
        "minus zero point five seven nine. The product is minus one point zero four one. Quarter six did minus zero point seven eight. And quarter eight's own surprise? Weight zero. Output has not felt it yet.",
        "Add them up. The rate's surprises take away two point one five six. Output's own surprises, weighted the same way, zero point three eight three. And the low rate at the start still gives back zero point five three eight. "
        "Together, minus two. So the slump came from the rate's side.",
        "Careful now. This sum has only surprises in it. So does the predictable part of policy not matter? That's the trap. Output reacts to the whole rate, expected or not. "
        "And the expected part is made of older surprises. It hides inside the weights. Look at age two. Minus zero point two five is Walsh's weight, without a memory in the rate. The rest is the expected rate.",
        "Here's the test. Change the bank's rule, so that the rate keeps only thirty percent. After two quarters the weight is now minus zero point four, not minus zero point six five. "
        "So these weights belong to the old rule. That's why a VAR is good for surprises, and not for a policy change that people expect.",
        "So who made the slump of quarter eight? Mostly two old surprises in the rate, from quarters four and six. Now you can split any quarter into the surprises that made it. "
        "But was a surprise in the rate really a decision of the central bank? That's next: identification.",
    ]

    def construct(self):
        self.begin()

        # ---- numbers (checked) ----
        A = np.array([[.5, -.5], [0, .8]]); Z = np.array([Y, X], float).T
        U = np.array([Z[t] - A @ Z[t - 1] for t in range(1, 9)])
        P = [np.linalg.matrix_power(A, h) for h in range(9)]
        psi = [p[0, 1] for p in P]; pr = [psi[8 - s] * U[s - 1, 1] for s in range(1, 9)]
        own = sum(P[8 - s][0, 0] * U[s - 1, 0] for s in range(1, 9)); start = (P[8] @ Z[0])[0]
        assert np.allclose(np.round([sum(pr), own, start], 3), [-2.156, -.383, .538]) and np.isclose(sum(pr) + own + start, -2)
        assert np.isclose(U[7, 0], -.5) and np.isclose(pr[3], -1.0413) and np.isclose(pr[5], -.78)
        ps3 = [np.linalg.matrix_power(np.array([[.5, -.5], [0, .3]]), h)[0, 1] for h in range(5)]
        assert np.allclose(ps3[:4], [0, -.5, -.4, -.245]) and np.allclose(psi[:4], [0, -.5, -.65, -.645])

        def at(m, px, py):
            return m.move_to(np.array([px, py, 0]))

        def num(v, d=3):
            s = f"{v:.{d}f}".rstrip("0").rstrip("."); return "0" if s in ("-0", "") else s

        def show(*c):
            return [m.animate.set_opacity(1) for m in c]

        def hide(tb, rows, cols=None):
            for r in rows:
                for c in (cols if cols is not None else range(len(tb.cells[r]))):
                    tb.cells[r][c].set_opacity(0)

        def chart(H, lo, hi, step, w=6.0, h=4.2, cx=-3.0, cy=-0.8, name="quarter", first=0):
            ax = Axes(x_range=[0, H, 1], y_range=[lo, hi, step], x_length=w, y_length=h, tips=False, axis_config={"color": SOFT, "include_ticks": False})
            at(ax, cx, cy); ax.x_axis.set_opacity(0)
            zero = Line(ax.c2p(0, 0), ax.c2p(H, 0), color=SOFT, stroke_width=2)
            yl = VGroup(*[T(f"{round(v, 6) + 0.0:g}".replace("-", "−"), 24, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.2) for v in np.arange(lo, hi + 1e-9, step)])
            xl = VGroup(*[T(str(t), 24, SOFT).next_to(ax.c2p(t, lo), DOWN, buff=0.18) for t in range(first, H + 1)])
            return ax, VGroup(ax, zero, yl, xl, T(name, 24, SOFT).next_to(xl, DOWN, buff=0.1))

        def path(ax, v, color):
            ln = VMobject(color=color, stroke_width=4).set_points_as_corners([ax.c2p(t, q) for t, q in enumerate(v)])
            return ln, VGroup(*[Dot(ax.c2p(t, q), radius=0.075, color=color) for t, q in enumerate(v)])

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        ax, gx = chart(8, -2, 1, 1)
        ln, ds = path(ax, Y, ACCENT); lab = T("output, % from normal", 26, ACCENT).next_to(ax, UP, buff=0.15)
        self.play(FadeIn(gx), FadeIn(lab), Create(ln), FadeIn(ds), run_time=1.0)
        q = VGroup(T("quarter 8: output −2", 32), T("its own surprise: −0.5", 32), T("and the rest?", 32, WARM)).arrange(DOWN, buff=0.35, aligned_edge=LEFT); at(q, 3.9, -0.4)
        self.until("two"); self.play(FadeIn(q[0]), run_time=0.3); self.point(ds[8], buff=0.14)
        self.until("only"); self.play(FadeIn(q[1]), run_time=0.3); self.point(q[1][-4:])
        self.until("rest"); self.play(FadeIn(q[2]), run_time=0.3); self.point(q[2])
        self.until("past"); self.unpoint(); self.play(Indicate(VGroup(*ds[:8]), color=WARM, scale_factor=1.15), run_time=0.9)
        self.hold()

        # ---- 2. one variable ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        e2 = at(M("y_t", "=", "0.5\\,y_{t-1}", "+", "u_t", size=52), 0, 1.6)
        tb = at(Table([["t", "0.5\\,y_{t-1}", "u_t", "y_t"], ["1", "0", "4", "4"], ["2", "2", "0", "2"], ["3", "1", "-2", "-1"], ["4", "-0.5", "1", "0.5"]],
                      widths=[1.2, 2.3, 1.7, 1.7], row_h=0.72, size=44, head_size=42), 0, -1.1)
        hide(tb, range(1, 5), (1, 3)); hide(tb, range(5), (2,))
        self.until("One", 1); self.play(FadeIn(e2), FadeIn(tb), run_time=0.4)
        self.until("half", 1); self.point(e2[2])
        self.until("adds"); self.point(e2[4])
        self.until("surprises"); self.play(*show(*tb.column(2)), run_time=0.3); self.point(tb.column(2, range(1, 5)))
        self.until("starts"); self.play(*show(tb.cells[1][1], tb.cells[1][3]), run_time=0.2); self.point(tb.cells[1][3], inputs=(tb.cells[1][1], tb.cells[1][2]))
        self.until("two", 2); self.play(*show(tb.cells[2][1], tb.cells[2][3]), run_time=0.2); self.point(tb.cells[2][3], inputs=(tb.cells[2][1], tb.cells[2][2]))
        self.until("Then", 2); self.play(*show(tb.cells[3][1], tb.cells[3][3]), run_time=0.2); self.point(tb.cells[3][3], inputs=(tb.cells[3][1], tb.cells[3][2]))
        self.until("last"); self.play(*show(tb.cells[4][1], tb.cells[4][3]), run_time=0.2); self.point(tb.cells[4][3], inputs=(tb.cells[4][1], tb.cells[4][2]))
        self.hold()

        # ---- 3. unroll ----
        self.unpoint()
        self.play(*self.step(3), FadeOut(e2), tb.animate.scale(0.7).move_to([-4.4, 0.6, 0]), run_time=0.6)
        self.point(tb.cells[4][3])
        L = [M("y_4", "=", "u_4", "+", "0.5", "y_3", size=46),
             M("y_4", "=", "u_4", "+", "0.5", "(u_3 + 0.5\\,y_2)", size=46),
             M("y_4", "=", "u_4", "+", "0.5\\,u_3", "+", "0.25\\,(u_2 + 0.5\\,y_1)", size=46),
             M("y_4", "=", "u_4", "+", "0.5\\,u_3", "+", "0.25\\,u_2", "+", "0.125\\,u_1", size=46)]
        for m in L:
            m.move_to([0, 1.2, 0]).align_to(np.array([-1.5, 0, 0]), LEFT)
        self.until("own"); self.unpoint(); self.play(FadeIn(L[0]), run_time=0.3); self.point(L[0][2])
        self.until("half", 2); self.point(VGroup(L[0][4], L[0][5]))
        cur = L[0]
        self.until("Replace"); self.unpoint(); self.play(TransformMatchingShapes(cur, L[1]), run_time=0.8)
        self.until("again"); self.play(TransformMatchingShapes(L[1], L[2]), run_time=0.9)
        self.until("end"); self.play(TransformMatchingShapes(L[2], L[3]), run_time=0.9)
        uu = Table([[r"\text{surprise}", "u_4", "u_3", "u_2", "u_1"], [r"\text{size}", "1", "-2", "0", "4"], [r"\text{weight}", "1", "0.5", "0.25", "0.125"], [r"\text{product}", "1", "-1", "0", "0.5"]],
                   widths=[2.0, 1.4, 1.4, 1.4, 1.4], row_h=0.72, size=42, head_size=40)
        at(uu, 2.0, -1.2); hide(uu, (3,), (1, 2, 3, 4))
        self.until("weights"); self.play(FadeIn(uu), run_time=0.4); self.point(VGroup(*uu.cells[2][1:]))
        for w, occ, c in (("One", 2, 1), ("minus", 1, 2), ("zero", 1, 3), ("one", 4, 4)):
            self.until(w, occ); self.play(*show(uu.cells[3][c]), run_time=0.1); self.point(uu.cells[3][c], run_time=0.2, inputs=(uu.cells[1][c], uu.cells[2][c]))
        tot = at(M("1 - 1 + 0 + 0.5 = 0.5", size=44, color=OK), 2.0, -3.15)
        self.until("Together"); self.play(FadeIn(tot), run_time=0.3); self.point(tot, inputs=(tb.cells[4][3],))
        self.hold()

        # ---- 4. pause: the endless sum ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        sm = at(M("1", "+", "0.5", "+", "0.25", "+", "0.125", "+", "\\dots", "=", "\\;?", size=56), 0, 1.4); sm[10].set_color(WARM)
        W = 10.0; x0 = -W / 2; yb = -0.9; cols = [ACCENT, OK, WARM, "#f472b6", "#38bdf8", ACCENT, OK]
        bars, pos = VGroup(), x0
        for i in range(7):
            w = W / 2 * .5 ** i
            bars.add(Rectangle(width=w, height=1.0, fill_color=cols[i], fill_opacity=0.75, stroke_color="#0d0e12", stroke_width=2).move_to([pos + w / 2, yb, 0])); pos += w
        for i, w in enumerate(("one", "half", "quarter", "eighth")):
            self.until(w); self.play(*[FadeIn(m) for m in ([sm[0]] if i == 0 else [sm[2 * i - 1], sm[2 * i]])], FadeIn(bars[i], shift=RIGHT * 0.1), run_time=0.3)
        self.until("end"); self.play(FadeIn(sm[7]), FadeIn(sm[8]), *[FadeIn(b) for b in bars[4:]], run_time=0.5)
        self.until("add"); self.play(FadeIn(sm[9]), FadeIn(sm[10]), run_time=0.3); self.point(sm[10])
        self.hold(-0.3)
        self.countdown(3, where=np.array([6.2, -2.65, 0]))

        # ---- 5. the total ----
        self.unpoint()
        two = M("2", size=56, color=OK).move_to(sm[10])
        frame = Rectangle(width=W, height=1.12, color=INK, stroke_width=3).move_to([0, yb, 0])
        tk = VGroup(T("0", 26, SOFT).next_to([x0, yb - .56, 0], DOWN, buff=0.15), T("1", 26, SOFT).next_to([0, yb - .56, 0], DOWN, buff=0.15), T("2", 26, OK).next_to([-x0, yb - .56, 0], DOWN, buff=0.15))
        self.play(*self.step(5), FadeOut(sm[10]), FadeIn(two), FadeIn(frame), FadeIn(tk), run_time=0.4); self.point(two)
        self.until("missing"); self.point(VGroup(*bars[1:]))
        top = VGroup(*sm[:10], two)
        self.until("trick"); self.unpoint(); self.play(FadeOut(top), VGroup(bars, frame, tk).animate.shift(DOWN * 1.35), run_time=0.5)
        s1 = M("S", "=", "1", "+ 0.5 + 0.25 + 0.125 + \\dots", size=46); s2 = M("0.5\\,S", "=", "\\phantom{1}", "+ 0.5 + 0.25 + 0.125 + \\dots", size=46)
        s1.move_to([-1.6, 1.5, 0]); s2.next_to(s1, DOWN, buff=0.35); s2.shift(RIGHT * (s1[1].get_x() - s2[1].get_x()))
        s3 = M("S - 0.5\\,S", "=", "1", size=46).next_to(s2, DOWN, buff=0.35); s3.shift(RIGHT * (s1[1].get_x() - s3[1].get_x()))
        self.until("Call"); self.play(FadeIn(s1), run_time=0.3); self.point(s1[0])
        self.until("Half", 2); self.play(FadeIn(s2), run_time=0.3); self.point(s2[3], inputs=(s1[3],))
        self.until("first"); self.point(s1[2])
        self.until("minus"); self.play(FadeIn(s3), run_time=0.3); self.point(s3[2], inputs=(s1[2],))
        s4 = at(M("S = \\frac{1}{0.5} = 2", size=46, color=OK), 4.2, 1.3)
        self.until("two", 2); self.play(FadeIn(s4), run_time=0.3); self.point(s4)
        s5 = at(M("1 + \\theta + \\theta^2 + \\dots", "=", "\\frac{1}{1-\\theta}", size=44), 4.2, -0.25); s6 = T("if the size of θ is below 1", 26, SOFT).next_to(s5, DOWN, buff=0.18)
        self.until("general"); self.play(FadeIn(s5), run_time=0.3); self.point(s5[2])
        self.until("long"); self.play(FadeIn(s6), run_time=0.3)
        self.hold()

        # ---- 6. lag operator ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        g0 = at(M("y_t", "=", "\\theta\\,y_{t-1}", "+", "u_t", size=48), 0, 1.7)
        g1 = at(M("(1 - \\theta L)", "\\,y_t", "=", "u_t", size=48), 0, 0.75)
        g2 = at(M("y_t", "=", "(1 - \\theta L)^{-1}", "u_t", size=48), 0, -0.2)
        g3 = at(M("y_t", "=", "(1 + \\theta L + \\theta^2 L^2 + \\dots)", "u_t", size=48), 0, -1.15)
        g4 = at(M("y_t", "=", "u_t", "+", "\\theta\\,u_{t-1}", "+", "\\theta^2 u_{t-2}", "+ \\dots", size=48), 0, -2.1)
        self.play(FadeIn(g0), run_time=0.3)
        self.until("One", 2); self.play(TransformMatchingShapes(g0.copy(), g1), run_time=0.7); self.point(g1[0])
        self.until("Divide"); self.unpoint(); self.play(TransformMatchingShapes(g1.copy(), g2), run_time=0.7); self.point(g2[2], inputs=(g1[0],))
        self.until("sum"); self.unpoint(); self.play(TransformMatchingShapes(g2.copy(), g3), run_time=0.7); self.point(g3[2])
        Lc = M("L\\,u_t = u_{t-1}", size=38, color=SOFT)
        at(Lc, 5.0, -0.2)
        self.until("back"); self.play(FadeIn(Lc), run_time=0.2); self.point(Lc)
        self.until("each"); self.unpoint(); self.play(TransformMatchingShapes(g3.copy(), g4), run_time=0.7)
        maf = at(T("moving average form", 30, OK), 0, -2.95)
        self.until("moving"); self.play(FadeIn(maf), run_time=0.3); self.point(VGroup(*g4[2:]))
        self.hold()

        # ---- 7. Walsh ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        w1 = M("y_t", "=", "0.5\\,y_{t-1}", "-", "0.5\\,x_{t-1}", "+", "u_{yt}", size=42); w2 = M("x_t", "=", "u_{xt}", size=42)
        at(w1, 3.7, 1.45); w2.next_to(w1, DOWN, buff=0.25).align_to(w1, LEFT)
        for w, c in ((w1[0], ACCENT), (w2[0], WARM), (w2[2], WARM)):
            w.set_color(c)
        ax7, g7 = chart(6, -0.8, 0.2, 0.2, name="age of the rate surprise, in quarters")
        wt7 = [0] + [-.5 * .5 ** i for i in range(6)]
        l7, d7 = path(ax7, wt7, ACCENT); t7 = T("weight in the sum for output", 26, ACCENT).next_to(ax7, UP, buff=0.12)
        tw = at(Table([[r"\text{age}", r"\text{weight}"], ["0", "0"], ["1", "-0.5"], ["2", "-0.25"], ["3", "-0.125"]], widths=[1.5, 2.3], row_h=0.66, size=42, head_size=38), 3.7, -1.45)
        hide(tw, range(1, 5))
        self.play(FadeIn(w1), FadeIn(w2), run_time=0.3)
        self.until("nothing"); self.point(w2[2])
        self.until("feels"); self.point(w1[4])
        self.until("weight"); self.unpoint(); self.play(FadeIn(g7), FadeIn(t7), FadeIn(tw), run_time=0.4)
        self.until("Zero"); self.play(*show(*tw.row(1)), FadeIn(d7[0]), run_time=0.2); self.point(tw.cells[1][1], inputs=(d7[0],))
        self.until("minus"); self.play(*show(*tw.row(2)), FadeIn(d7[1]), run_time=0.2); self.point(tw.cells[2][1], inputs=(d7[1],))
        self.until("half", 2); self.play(*show(*tw.row(3)), FadeIn(d7[2]), run_time=0.2); self.point(tw.cells[3][1], inputs=(tw.cells[2][1],))
        self.until("half", 3); self.play(*show(*tw.row(4)), FadeIn(d7[3]), run_time=0.2); self.point(tw.cells[4][1], inputs=(tw.cells[3][1],))
        self.until("seen"); self.unpoint(); self.play(FadeIn(VGroup(*d7[4:])), Create(l7), run_time=0.7)
        ir = T("impulse response", 28, OK).move_to(ax7.c2p(4.2, -0.35))
        self.until("impulse"); self.play(FadeIn(ir), run_time=0.3); self.point(tw.column(1, range(1, 5)))
        self.hold()

        # ---- 8. our economy ----
        self.unpoint()
        w3 = M("x_t", "=", "0.8\\,x_{t-1}", "+", "u_{xt}", size=42).move_to(w2).align_to(w1, LEFT); w3[0].set_color(WARM); w3[4].set_color(WARM)
        self.play(*self.step(8), TransformMatchingShapes(w2, w3), FadeOut(ir), l7.animate.set_stroke(opacity=0.25), d7.animate.set_opacity(0.25), FadeOut(tw), run_time=0.6)
        self.until("eighty"); self.point(w3[2])
        l8, d8 = path(ax7, psi[:7], ACCENT)
        t8 = at(Table([[r"\text{age}", r"\text{weight}"]] + [[str(h), num(psi[h])] for h in range(4)], widths=[1.5, 2.3], row_h=0.66, size=42, head_size=38), 3.7, -1.3)
        hide(t8, range(1, 5))
        self.until("weights", 1); self.play(FadeIn(t8), run_time=0.2)
        for w, occ, r in (("zero", 1, 1), ("minus", 1, 2), ("minus", 2, 3), ("minus", 3, 4)):
            self.until(w, occ); self.play(*show(*t8.row(r)), FadeIn(d8[r - 1]), run_time=0.15); self.point(t8.cells[r][1], run_time=0.25, inputs=(d8[r - 1],))
        self.until("path"); self.unpoint(); self.play(Create(l8), FadeIn(VGroup(*d8[4:])), run_time=0.7)
        big = at(T("weights = impulse response", 30, OK), 3.1, -3.3)
        self.until("big"); self.play(FadeIn(big), run_time=0.3); self.point(big)
        self.hold()

        # ---- 9. quarter 8, the rate's surprises ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        rows = [[r"\text{quarter}", r"u_x", r"\text{age}", r"\text{weight}", r"\text{product}"]]
        for s in range(1, 9):
            rows.append([str(s), num(U[s - 1, 1]), str(8 - s), num(psi[8 - s]), num(pr[s - 1])])
        t9 = at(Table(rows, widths=[1.8, 1.6, 1.3, 2.0, 2.1], row_h=0.53, size=38, head_size=34), -1.6, -0.55)
        t9.cells[0][1].set_color(WARM); hide(t9, range(9), (2, 3, 4))
        self.until("Take"); self.play(FadeIn(t9), run_time=0.4); self.point(t9.column(1, range(1, 9)))
        self.until("weight", 1); self.play(*show(*t9.column(2), *t9.column(3)), run_time=0.3); self.point(t9.column(3, range(1, 9)), inputs=(t9.column(2, range(1, 9)),))
        self.until("biggest"); self.point(t9.cells[4][1])
        self.until("four", 1); self.point(t9.cells[4][2])
        self.until("minus", 1); self.point(t9.cells[4][3], inputs=(t9.cells[4][2],))
        self.until("product"); self.play(*show(t9.cells[0][4], t9.cells[4][4]), run_time=0.2); self.point(t9.cells[4][4], inputs=(t9.cells[4][1], t9.cells[4][3]))
        self.until("six"); self.play(*show(t9.cells[6][4]), run_time=0.2); self.point(t9.cells[6][4], inputs=(t9.cells[6][1], t9.cells[6][3]))
        self.until("own"); self.play(*show(t9.cells[8][4]), run_time=0.2); self.point(t9.cells[8][4], inputs=(t9.cells[8][1], t9.cells[8][3]))
        self.until("felt"); self.unpoint(); self.play(*show(*t9.column(4)), run_time=0.4)
        self.hold()

        # ---- 10. add up ----
        self.play(*self.step(10), t9.animate.scale(0.78).move_to([-3.4, -0.6, 0]), run_time=0.6)
        cs = [("rate's surprises", "−2.156", WARM), ("output's own", "−0.383", ACCENT), ("starting point", "+0.538", SOFT), ("output, quarter 8", "−2", OK)]
        yy = [1.5, 0.7, -0.43, -1.85]
        ls = [at(T(a, 32, c), 0, y0).align_to([0.75, 0, 0], LEFT) for (a, b, c), y0 in zip(cs, yy)]
        ns = [at(T(b, 34, c), 0, y0).align_to([6.4, 0, 0], RIGHT) for (a, b, c), y0 in zip(cs, yy)]
        rl = Line([0.75, -1.42, 0], [6.4, -1.42, 0], color=SOFT, stroke_width=2)
        # where the two smaller parts come from (note §5.6): quarters 2, 6, 7, 8 and the start (−2, −2)
        qo = [P[8 - s][0, 0] * U[s - 1, 0] for s in (2, 6, 7, 8)]; st = [P[8][0, 0] * Z[0][0], P[8][0, 1] * Z[0][1]]
        assert np.allclose(np.round(qo, 3), [-.008, -.125, .25, -.5]) and np.allclose(np.round(st, 3), [-.008, .546])
        io = at(M("-0.008 - 0.125 + 0.25 - 0.5", size=36, color=SOFT), 0, 0.08).align_to([6.4, 0, 0], RIGHT)
        ist = at(M("-0.008 + 0.546", size=36, color=SOFT), 0, -1.05).align_to([6.4, 0, 0], RIGHT)
        rd = at(T("parts rounded", 26, SOFT), 0, -2.4).align_to([6.4, 0, 0], RIGHT)
        self.until("rate's", 1); self.play(FadeIn(ls[0]), FadeIn(ns[0]), run_time=0.3); self.point(ns[0], inputs=(t9.column(4, range(1, 9)),))
        self.until("own"); self.play(FadeIn(ls[1]), FadeIn(ns[1]), FadeIn(io), run_time=0.3); self.point(ns[1], inputs=(io,))
        self.until("low"); self.play(FadeIn(ls[2]), FadeIn(ns[2]), FadeIn(ist), run_time=0.3); self.point(ns[2], inputs=(ist,))
        self.until("Together"); self.play(FadeIn(rl), FadeIn(ls[3]), FadeIn(ns[3]), FadeIn(rd), run_time=0.3); self.point(ns[3], inputs=tuple(ns[:3]))
        self.until("slump"); self.point(VGroup(ls[0], ns[0]))
        self.hold()

        # ---- 11. the trap ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        k1 = at(M("y_t = \\text{own surprises}", "+ \\;0\\,u_{x,t} - 0.5\\,u_{x,t-1}", "-\\;0.65\\,u_{x,t-2}", "- \\dots", size=42), 0, 1.4)
        self.play(FadeIn(k1), run_time=0.4); self.until("sum"); self.point(k1)
        bad = at(T("so the predictable part does not matter", 32, BAD), 0, 0.4); cr = Line(bad.get_left(), bad.get_right(), color=BAD, stroke_width=5)
        self.until("predictable"); self.unpoint(); self.play(FadeIn(bad), run_time=0.3)
        self.until("trap"); self.play(Create(cr), run_time=0.4)
        k2 = at(M("-0.5\\,x_{t-1}", "\\quad\\text{with}\\quad x_{t-1} =", "u_{x,t-1}", "+", "0.8\\,u_{x,t-2} + 0.64\\,u_{x,t-3} + \\dots", size=42), 0, -0.9)
        self.until("whole"); self.play(FadeIn(k2[0]), run_time=0.3); self.point(k2[0])
        self.until("made"); self.play(FadeIn(VGroup(*k2[1:])), run_time=0.3); self.point(k2[4])
        k3 = T("the expected part", 28, OK).next_to(k2[4], DOWN, buff=0.3)
        self.play(FadeIn(k3), run_time=0.2)
        k4 = at(M("-0.65", "=", "-0.25", "-", "0.5 \\times 0.8", size=42), 0, -2.45)
        kl = VGroup(T("Walsh's weight", 26, SOFT).next_to(k4[2], DOWN, buff=0.3), T("the expected rate", 26, OK).next_to(k4[4], DOWN, buff=0.3))
        kl[0].align_to(k4[2], RIGHT).shift(RIGHT * 0.1); kl[1].align_to(k4[4], LEFT).shift(LEFT * 0.1)
        self.until("hides"); self.point(k1[2])
        self.until("age"); self.play(FadeIn(k4), run_time=0.3); self.point(k4[0], inputs=(k1[2],))
        self.until("Minus"); self.play(FadeIn(kl[0]), run_time=0.2); self.point(k4[2])
        self.until("rest"); self.play(FadeIn(kl[1]), run_time=0.2); self.point(k4[4], inputs=(k2[4],))
        self.hold()

        # ---- 12. another rule ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        ax2, g2_ = chart(6, -0.8, 0.2, 0.2, name="age of the rate surprise, in quarters")
        lo, do = path(ax2, psi[:7], ACCENT); vn = [np.linalg.matrix_power(np.array([[.5, -.5], [0, .3]]), h)[0, 1] for h in range(7)]
        lnw, dn = path(ax2, vn, OK); tt = T("weight in the sum for output", 26, SOFT).next_to(ax2, UP, buff=0.12)
        tc = at(Table([[r"\text{age}", r"\text{keeps } 80\%", r"\text{keeps } 30\%"]] + [[str(h), num(psi[h]), num(ps3[h])] for h in range(4)], widths=[1.1, 2.3, 2.3], row_h=0.7, size=42, head_size=36), 3.9, -0.3)
        tc.cells[0][1].set_color(ACCENT); tc.cells[0][2].set_color(OK); hide(tc, range(5), (2,))
        self.play(FadeIn(g2_), FadeIn(tt), FadeIn(lo), FadeIn(do), FadeIn(tc), run_time=0.5)
        self.until("thirty"); self.play(*show(*tc.column(2)), Create(lnw), FadeIn(dn), run_time=0.8); self.point(tc.cells[0][2])
        self.until("minus", 1); self.point(tc.cells[3][2], inputs=(dn[2],))
        self.until("minus", 2); self.point(tc.cells[3][1], inputs=(do[2],))
        self.until("old"); self.point(tc.column(1, range(1, 5)))
        vd = VGroup(T("good for surprises", 30, OK), T("not for an expected change", 30, BAD)).arrange(DOWN, buff=0.18); at(vd, 3.9, -2.95)
        self.until("good"); self.unpoint(); self.play(FadeIn(vd[0]), run_time=0.3)
        self.until("not", 2); self.play(FadeIn(vd[1]), run_time=0.3)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        axb, gb = chart(9, -1.2, 0.6, 0.6, name="quarter of the rate surprise", first=1)
        gb[3][-1].set_opacity(0)
        bb = VGroup(*[Rectangle(width=0.32, height=abs(axb.c2p(s, v)[1] - axb.c2p(s, 0)[1]), stroke_width=0, fill_color=WARM, fill_opacity=1).move_to(axb.c2p(s, v / 2)) if abs(v) > 1e-9 else Dot(axb.c2p(s, 0), radius=0.06, color=WARM) for s, v in enumerate(pr, 1)])
        tb13 = T("effect on output in quarter 8, %", 26, WARM).next_to(axb, UP, buff=0.12)
        self.play(FadeIn(gb), FadeIn(tb13), FadeIn(bb), run_time=0.6)
        a1 = VGroup(T("Quarters 4 and 6:", 30), T("−1.041 and −0.780", 30, WARM)).arrange(DOWN, buff=0.16, aligned_edge=LEFT); at(a1, 4.0, 1.0).align_to(np.array([0.9, 0, 0]), LEFT)
        self.until("two"); self.play(FadeIn(a1), run_time=0.3); self.point(bb[3], buff=0.1, inputs=(bb[5],))
        a2 = VGroup(T("Now you can split a quarter", 30, OK), T("into the surprises behind it.", 30, OK)).arrange(DOWN, buff=0.16, aligned_edge=LEFT); at(a2, 4.0, -0.4).align_to(a1, LEFT)
        self.until("Now"); self.play(FadeIn(a2), run_time=0.3)
        a3 = VGroup(T("Next: was it the bank's", 30, ACCENT), T("own decision? Identification.", 30, ACCENT)).arrange(DOWN, buff=0.16, aligned_edge=LEFT); at(a3, 4.0, -1.8).align_to(a1, LEFT)
        self.until("decision"); self.play(FadeIn(a3), run_time=0.3)
        self.hold(0.8)
