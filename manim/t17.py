"""Clips for topic 1.7 What VARs find, and their puzzles. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t17.py Findings
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t17/1080p30/Findings.mp4 \
      manim/_build/audio/Findings.json manim/_build/t17-findings-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t17-findings-narrated.mp4 site/media/t17-findings.mp4 \
      site/media/t17-findings-poster.jpg <t>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401

RATE = "#ff922b"


def at(m, px, py):
    return m.move_to(np.array([px, py, 0]))


# Read off slide 31 by eye, ±0.02 (same numbers as slide31 in site/js/helpers.js): estimate, lower, upper dashed line.
S31 = {
    "rate": ([.66, .65, .21, .09, .08, .03, 0, -.06, -.12, -.09, -.07, -.07, -.06, -.04, -.04, -.03],),
    "gdp": ([0, -.05, -.24, -.32, -.35, -.37, -.36, -.33, -.29, -.25, -.21, -.18, -.15, -.12, -.10, -.09],
            [0, -.14, -.34, -.38, -.41, -.42, -.42, -.38, -.35, -.32, -.29, -.26, -.24, -.22, -.20, -.19],
            [0, .03, -.08, -.14, -.14, -.14, -.13, -.09, -.05, -.02, .02, .06, .09, .10, .11, .11]),
    "prices": ([0, .02, .02, .03, .03, .01, -.03, -.06, -.10, -.14, -.19, -.23, -.28, -.32, -.36, -.40],
               [0, -.03, -.05, -.06, -.09, -.11, -.15, -.21, -.25, -.29, -.32, -.36, -.40, -.44, -.49, -.52],
               [0, .06, .09, .11, .13, .13, .12, .11, .09, .08, .07, .07, .07, .07, .06, .05]),
}


class Findings(Lesson):
    """C1 (note §2.1–2.5 and 2.7, lab lesson 1 Watch screen, lecture 1.7 clip 1). Slide 31 (Christiano, Eichenbaum, Evans 1999) read off by
    eye: rate 0.66 → 0.09 in quarter 3; GDP low −0.37 in quarter 5; deflator −0.40 in quarter 15. Per point −0.37/0.66 = −0.56.
    Simulated lines: y = 0.5y₋₁ − 0.5x₋₁, x = 0.8x₋₁, 80 quarters. Band: −0.65 ± 1.96 × 0.11, −0.11 ± 1.96 × 0.08. Shares 21%, 38%: Walsh p. 23."""
    TITLE = "What a policy shock does"
    REF = "1.7 c1"
    STEPS = [
        "Puzzle: the rate jumps today. When do sales feel it, and when do prices?",
        "The experiment on slide 31: one shock, then fifteen quarters.",
        "The rate itself: up by 0.66, and soon back.",
        "Pause: when is GDP at its lowest?",
        "GDP falls in a hump. The low comes in quarter 5.",
        "Per point: divide by the size of the shock.",
        "Prices wait for five quarters, then slide.",
        "One history, one line. Another history, another line.",
        "So draw a band: the estimate, plus and minus 1.96 standard errors.",
        "GDP with its band: clearly below zero for two years.",
        "Prices: zero is always inside. That does not mean no effect.",
        "How much of output's ups and downs comes from policy shocks?",
        "Sales first, prices later.",
    ]
    SAY = [
        "A central bank surprises everybody. It raises its interest rate by two thirds of a point. You run a shop. When will you feel it in your sales? And when will you see it in your prices?",
        "Slide thirty one has an answer for the United States. The study uses quarterly data. The policy rate gets one shock, in quarter zero. And one thing is assumed. Output can't react in that same quarter. That's theta equals zero, from the last topic. After that, the VAR does the rest. We follow it for fifteen quarters.",
        "Start with the rate itself. It jumps by zero point six six points. But it doesn't stay up. After three quarters, only zero point zero nine is left.",
        "Now GDP. After a year, the rate is practically back to normal. So when is GDP at its lowest? In the first quarter? In the third? Or later still? Think for three seconds.",
        "Later still. In quarter one, almost nothing happens. Then GDP slides. The low comes in quarter five. Minus zero point three seven percent. And look at the rate in that quarter. It's practically back to normal. The old drag is still working its way through. This shape is called a hump.",
        "One more thing before you quote that number. The shock was zero point six six, not one. To compare studies, divide. Minus zero point three seven, divided by zero point six six. That's minus zero point five six percent for each full point.",
        "And prices? For five quarters, the price level doesn't fall at all. Only then does it start to slide. In quarter fifteen, it's zero point four percent lower. So output moves first, and prices follow later. Many prices are set in advance. Firms sell less before they charge less.",
        "But how sure are we? This line comes from one history. Take our own economy from before, the one where we know the truth. The truth is the blue line. Now let the computer write forty other histories. Each one gives a VAR of its own, and a line of its own. In real life, you only ever get one of them.",
        "So we draw a band around the estimate. The standard error says how far a line typically strays from the truth. Go one point nine six of them down, and the same up. In a large sample, such a band catches the truth ninety five times out of a hundred. Try it in our own economy. In quarter two, say the estimate is minus zero point six five, with a standard error of zero point one one. That gives a band from minus zero point eight seven to minus zero point four three. The whole band is below zero. Now take quarter twelve. The estimate is minus zero point one one, with a standard error of zero point zero eight. Here the band ends above zero, at plus zero point zero five. So zero is inside. We can't tell.",
        "Back to slide thirty one. Here's GDP again, now with its band. From quarter two to quarter nine, all of it lies below zero. So the size is uncertain, but the direction is not. GDP falls.",
        "Now prices. Zero is inside the band in every single quarter. So can you say that prices don't react? No. In quarter fifteen, zero fits the data. But minus zero point four fits as well. We can't tell is not the same as nothing happens.",
        "Last question. How much of output's ups and downs comes from such shocks? One study looks at the errors in forecasting GDP. Four quarters ahead, policy shocks cause twenty one percent of the variance. Twelve quarters ahead, thirty eight percent. The rest has other causes. And careful. This counts only the shocks, not the bank's usual rule.",
        "So, what do you tell the shop? Sales first. They're lowest after about five quarters. Prices later, and with less certainty. Now you can read an impulse response, and say how sure it is. Next, a puzzle. When money jumps up, interest rates go up too. Why?",
    ]

    def axes(self, lo, hi, step, px, py, w=7.3, h=4.2, qmax=15, unit="%", ticks=(0, 3, 6, 9, 12, 15)):
        ax = Axes(x_range=[0, qmax, 1], y_range=[lo, hi, step], x_length=w, y_length=h, tips=False,
                  axis_config={"color": SOFT, "include_ticks": False})
        at(ax, px, py); ax.x_axis.set_opacity(0)
        z = Line(ax.c2p(0, 0), ax.c2p(qmax, 0), color=SOFT, stroke_width=2)
        yl = VGroup(*[T(("0" if abs(v) < 1e-9 else f"{v:.1f}".replace("-", "−")), 24, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.18)
                      for v in np.arange(lo, hi + 1e-9, step)])
        xl = VGroup(*[T(str(t), 24, SOFT).next_to(ax.c2p(t, lo), DOWN, buff=0.14) for t in ticks])
        xt = T("quarters since the shock", 24, SOFT).next_to(xl, DOWN, buff=0.1)
        ut = T(unit, 24, SOFT).next_to(ax.c2p(0, hi), UP, buff=0.26)
        return ax, VGroup(ax, z, yl, xl, xt, ut)

    @staticmethod
    def path(ax, v, c, w=5, o=1):
        return VMobject(color=c, stroke_width=w, stroke_opacity=o).set_points_as_corners([ax.c2p(h, q) for h, q in enumerate(v)])

    def banded(self, ax, key, c):
        e, lo, hi = S31[key]
        area = Polygon(*[ax.c2p(h, q) for h, q in enumerate(lo)], *[ax.c2p(h, q) for h, q in reversed(list(enumerate(hi)))],
                       stroke_width=0, fill_color=c, fill_opacity=0.22)
        d = [DashedVMobject(self.path(ax, v, c, 3), num_dashes=36) for v in (lo, hi)]
        return self.path(ax, e, c, 6), VGroup(area, *d)

    def construct(self):
        self.begin()
        G, P_, R_ = S31["gdp"], S31["prices"], S31["rate"][0]
        assert min(G[0]) == G[0][5] == -.37 and round(-.37 / .66, 2) == -.56 and R_[3] == .09 and P_[0][15] == -.40
        assert [h for h in range(16) if G[2][h] < 0] == list(range(2, 10)) and all(P_[2][h] > 0 > P_[1][h] for h in range(1, 16))
        assert [round(v, 2) for v in (-.65 - 1.96 * .11, -.65 + 1.96 * .11, -.11 - 1.96 * .08, -.11 + 1.96 * .08)] == [-.87, -.43, -.27, .05]

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        def box(top, body, col, px, py, w=4.6, h=1.8):
            b = RoundedRectangle(width=w, height=h, corner_radius=0.18, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3)
            return at(VGroup(b, VGroup(top, body).arrange(DOWN, buff=0.25).move_to(b)), px, py)
        r = box(T("policy rate", 30, SOFT), T("+0.66 points", 44, RATE), RATE, 0, 1.0)
        s = box(T("your sales", 30, SOFT), T("when?", 44, ACCENT), ACCENT, -3.4, -1.9)
        p = box(T("your prices", 30, SOFT), T("when?", 44, OK), OK, 3.4, -1.9)
        a1, a2 = Arrow(r.get_bottom(), s.get_top(), color=SOFT, buff=0.15), Arrow(r.get_bottom(), p.get_top(), color=SOFT, buff=0.15)
        self.until("raises", offset=-0.2); self.play(FadeIn(r), run_time=0.3)
        self.until("thirds"); self.point(r[1][1])
        self.until("sales", offset=-0.5); self.play(FadeIn(s), GrowArrow(a1), run_time=0.4); self.point(s[1][1])
        self.until("prices", offset=-0.5); self.play(FadeIn(p), GrowArrow(a2), run_time=0.4); self.point(p[1][1])
        self.hold()

        # ---- 2. experiment ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        rows = [("data", T("United States, quarterly", 34)), ("the shock", T("policy rate, once, in quarter 0", 34, RATE)),
                ("assumed", VGroup(M("\\theta = 0", size=50, color=WARM), T("output waits one quarter", 34)).arrange(RIGHT, buff=0.45)),
                ("then", T("the VAR, for 15 quarters", 34))]
        L = VGroup()
        for i, (n, m) in enumerate(rows):
            y = 1.15 - 1.05 * i
            L.add(VGroup(T(n, 30, SOFT).move_to([0, y, 0]).align_to([-5.2, 0, 0], LEFT), m.move_to([0, y, 0]).align_to([-2.4, 0, 0], LEFT)))
        src = at(T("Christiano, Eichenbaum and Evans (1999), slide 31", 26, SOFT), 0, -3.2)
        self.until("Slide", offset=-0.1); self.play(FadeIn(src), run_time=0.2)
        self.until("quarterly", offset=-0.3); self.play(FadeIn(L[0]), run_time=0.2); self.point(L[0][1])
        self.until("shock", offset=-0.3); self.play(FadeIn(L[1]), run_time=0.2); self.point(L[1][1])
        self.until("Output"); self.play(FadeIn(L[2]), run_time=0.2); self.point(L[2][1][1])
        self.until("theta"); self.point(L[2][1][0])
        self.until("VAR", offset=-0.2); self.play(FadeIn(L[3]), run_time=0.2); self.point(L[3][1])
        self.hold()

        # ---- 3. rate ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        ax, gx = self.axes(-0.4, 0.8, 0.2, -2.2, -0.8, unit="points")
        nm = at(T("policy rate", 32, RATE), 4.3, 1.4)
        self.until("rate", offset=-0.3); self.play(FadeIn(gx), FadeIn(nm), run_time=0.3)
        rl = self.path(ax, R_, RATE)
        d0 = Dot(ax.c2p(0, .66), color=RATE, radius=0.09); t0 = T("quarter 0: +0.66", 30).move_to([4.3, 0.5, 0])
        self.until("jumps"); self.play(FadeIn(d0), run_time=0.2); self.until("six", 2, offset=-0.6); self.play(FadeIn(t0), run_time=0.2); self.point(t0, inputs=(d0,))
        self.until("stay"); self.unpoint(run_time=0.1); self.play(Create(rl), run_time=1.4)
        d3 = Dot(ax.c2p(3, .09), color=RATE, radius=0.09); t3 = T("quarter 3: +0.09", 30).move_to([4.3, -0.3, 0])
        self.until("nine", offset=-0.7); self.play(FadeIn(d3), FadeIn(t3), run_time=0.2); self.point(t3, inputs=(d3,))
        self.hold()

        # ---- 4. pause ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        mini, mg = self.axes(-0.4, 0.8, 0.4, 4.3, 0.55, w=3.6, h=1.7, unit="points", ticks=(0, 5, 10, 15)); mr = self.path(mini, R_, RATE, 4)
        mt = T("policy rate", 26, RATE).next_to(mini, UP, buff=0.1).align_to(mini, RIGHT)
        gxx, gg = self.axes(-0.5, 0.2, 0.1, -2.45, -0.8, w=6.7)
        gn = T("GDP", 32, ACCENT).next_to(gxx, UP, buff=0.1).align_to(gxx, RIGHT)
        self.until("GDP", offset=-0.1); self.play(FadeIn(gg), FadeIn(gn), run_time=0.3)
        self.until("rate", offset=-0.2); self.play(FadeIn(mg), FadeIn(mr), FadeIn(mt), run_time=0.3)
        def guess(q): return T("?", 44, WARM).move_to(gxx.c2p(q, -0.1))
        g1, g3, g7 = guess(1), guess(3), guess(7)
        self.until("first"); self.play(FadeIn(g1), run_time=0.15); self.until("third"); self.play(FadeIn(g3), run_time=0.15); self.until("later"); self.play(FadeIn(g7), run_time=0.15)
        self.hold(-0.3); self.countdown(3, where=np.array([4.2, -2.6, 0]))

        # ---- 5. hump ----
        self.play(*self.step(5), FadeOut(g1), FadeOut(g3), FadeOut(g7), run_time=0.4)
        l1 = self.path(gxx, G[0][:2], ACCENT, 6); l2 = VMobject(color=ACCENT, stroke_width=6).set_points_as_corners([gxx.c2p(h, G[0][h]) for h in range(1, 6)])
        l3 = VMobject(color=ACCENT, stroke_width=6).set_points_as_corners([gxx.c2p(h, G[0][h]) for h in range(5, 16)])
        self.until("almost"); self.play(Create(l1), run_time=0.4); d1 = Dot(gxx.c2p(1, G[0][1]), color=ACCENT, radius=0.08); self.play(FadeIn(d1), run_time=0.1); self.point(d1)
        self.until("slides"); self.unpoint(run_time=0.1); self.play(Create(l2), run_time=0.9)
        d5 = Dot(gxx.c2p(5, -.37), color=WARM, radius=0.1); t5 = T("quarter 5: −0.37%", 30, WARM).next_to(d5, DOWN, buff=0.15).shift(RIGHT * 0.9)
        self.until("low"); self.play(FadeIn(d5), run_time=0.15); self.point(d5); self.until("Minus"); self.play(FadeIn(t5), run_time=0.2); self.point(t5, inputs=(d5,))
        m5 = Dot(mini.c2p(5, R_[5]), color=WARM, radius=0.09)
        mtx = T("quarter 5: +0.03", 26, WARM).next_to(mini.c2p(4.4, .1), UR, buff=0.12)
        self.until("rate"); self.play(FadeIn(m5), FadeIn(mtx), run_time=0.15); self.point(mtx, inputs=(m5,))
        self.until("drag"); self.unpoint(run_time=0.1); self.play(Create(l3), run_time=1.0)
        hp = at(T("a hump", 34, ACCENT), 4.2, -2.2); self.until("hump", offset=-0.2); self.play(FadeIn(hp), run_time=0.2); self.point(hp)
        self.hold()

        # ---- 6. per point ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        k1 = VGroup(T("GDP's low, quarter 5", 28, SOFT), T("−0.37%", 46, ACCENT)).arrange(DOWN, buff=0.2)
        k2 = VGroup(T("the shock to the rate", 28, SOFT), T("0.66 points", 46, RATE)).arrange(DOWN, buff=0.2)
        at(k1, -3.3, 1.0); at(k2, 3.3, 1.0)
        self.until("number", offset=-0.2); self.play(FadeIn(k1), run_time=0.2); self.point(k1[1])
        self.until("shock"); self.play(FadeIn(k2), run_time=0.2); self.point(k2[1])
        eq = M("{-0.37", "\\over", "0.66}", "=", "-0.56", size=72); at(eq, 0, -1.0)
        self.until("Minus"); self.play(FadeIn(eq[0]), run_time=0.2); self.point(eq[0], inputs=(k1[1],))
        self.until("divided"); self.play(FadeIn(eq[1:3]), run_time=0.2); self.point(eq[2], inputs=(k2[1],))
        self.until("minus", 1 if self._first_is_lower("minus") else 2); self.play(FadeIn(eq[3:]), run_time=0.2); self.point(eq[4], inputs=(eq[0], eq[2]))
        ft = at(T("% of GDP, for a surprise of 1 full point", 30, SOFT), 0, -2.4); self.until("each", offset=-0.2); self.play(FadeIn(ft), run_time=0.2)
        self.hold()

        # ---- 7. prices ----
        kill7 = self.clear_but()
        px_, pg = self.axes(-0.5, 0.2, 0.1, -2.2, -0.8)
        lg = VGroup(T("GDP", 30, ACCENT), T("price level (GDP deflator)", 26, OK)).arrange(DOWN, buff=0.2, aligned_edge=LEFT); at(lg, 4.65, 1.4)
        old = self.path(px_, G[0], ACCENT, 4, 0.55)
        self.play(*self.step(7), *kill7, FadeIn(pg), FadeIn(old), FadeIn(lg), run_time=0.5)
        q1 = self.path(px_, P_[0][:6], OK, 6); q2 = VMobject(color=OK, stroke_width=6).set_points_as_corners([px_.c2p(h, P_[0][h]) for h in range(5, 16)])
        self.until("price"); self.play(Create(q1), run_time=1.0); fl = Line(px_.c2p(0, .09), px_.c2p(5, .09)); self.brace_ = Brace(fl, UP, color=WARM, buff=0.05); self.play(FadeIn(self.brace_), run_time=0.2)
        self.until("slide"); self.play(FadeOut(self.brace_), Create(q2), run_time=1.1)
        e15 = Dot(px_.c2p(15, -.40), color=WARM, radius=0.1); te = T("quarter 15: −0.40%", 30, WARM).move_to([4.5, 0.1, 0])
        self.until("fifteen"); self.play(FadeIn(e15), FadeIn(te), run_time=0.2); self.point(te, inputs=(e15,))
        o1 = T("1. output", 32, ACCENT).move_to([4.5, -0.9, 0]); o2 = T("2. prices", 32, OK).next_to(o1, DOWN, buff=0.25).align_to(o1, LEFT)
        self.until("output", offset=-0.1); self.play(FadeIn(o1), run_time=0.15); self.point(o1); self.until("prices", 2); self.play(FadeIn(o2), run_time=0.15); self.point(o2)
        wy = T("many prices are set in advance", 24, SOFT).move_to([4.6, -2.4, 0]); self.until("Many"); self.play(FadeIn(wy), run_time=0.2); self.point(wy)
        self.hold()

        # ---- 8. histories ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        A = np.array([[.5, -.5], [0, .8]])
        def irf(M_, H=16):
            z, o = np.array([0, 1.]), []
            for _ in range(H + 1): o.append(z[0]); z = M_ @ z
            return o
        rg = np.random.default_rng(1)
        def history(n=80):
            u, z = rg.normal(size=(n + 51, 2)), np.zeros((n + 51, 2))
            for k in range(1, n + 51): z[k] = A @ z[k - 1] + u[k]
            z = z[50:]
            return irf(np.linalg.lstsq(np.c_[np.ones(n), z[:-1]], z[1:], rcond=None)[0][1:].T)
        H40 = [history() for _ in range(40)]
        hx, hg = self.axes(-1.2, 0.4, 0.4, -2.2, -0.8, qmax=16, ticks=(0, 4, 8, 12, 16))
        vc = self.card("our economy: y output, x rate", VGroup(M("y_t = 0.5\\,y_{t-1} - 0.5\\,x_{t-1} + u_{yt}", size=34), M("x_t = 0.8\\,x_{t-1} + u_{xt}", size=34)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)); at(vc, 4.45, 1.1)
        self.until("own", offset=-0.4); self.play(FadeIn(hg), FadeIn(vc), run_time=0.3); self.point(vc)
        tr = self.path(hx, irf(A), ACCENT, 7); tt = T("the truth", 30, ACCENT).move_to([4.45, -0.4, 0])
        self.until("blue", offset=-0.5); self.unpoint(run_time=0.1); self.play(Create(tr), FadeIn(tt), run_time=0.7)
        gl = VGroup(*[self.path(hx, v, SOFT, 2, 0.5) for v in H40]); tg = T("40 other histories", 30, SOFT).move_to([4.45, -1.0, 0]); sm = T("80 quarters each, simulated", 24, SOFT).next_to(tg, DOWN, buff=0.15)
        self.until("forty", offset=-0.1); self.play(FadeIn(tg), FadeIn(sm), run_time=0.2); self.play(LaggedStart(*[Create(x) for x in gl], lag_ratio=0.06), run_time=3.2); self.bring_to_front(tr)
        on = self.path(hx, H40[7], WARM, 5); ol = T("you see one", 30, WARM).move_to([4.45, -2.3, 0])
        self.until("real"); self.play(Create(on), FadeIn(ol), run_time=0.6); self.point(ol)
        self.hold()

        # ---- 9. band ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        bt = Table([["\\text{quarter}", "\\text{estimate}", "\\text{se}", "\\text{lower}", "\\text{upper}"], ["2", "-0.65", "0.11", "-0.87", "-0.43"], ["12", "-0.11", "0.08", "-0.27", "+0.05"]],
                   widths=[1.8, 2.0, 1.4, 1.9, 1.9], row_h=0.8, size=44, head_size=34); at(bt, 0, 0.9)
        C = bt.cells
        for i in (1, 2):
            for j in range(5): C[i][j].set_opacity(0)
        fm = M("\\text{estimate} \\pm 1.96 \\times \\text{se}", size=48, color=WARM); at(fm, 0, -0.75)
        w1 = M("-0.65 \\pm 1.96 \\times 0.11 = -0.65 \\pm 0.22", size=42); w2 = M("-0.11 \\pm 1.96 \\times 0.08 = -0.11 \\pm 0.16", size=42); at(w1, 0, -1.55); at(w2, 0, -1.55)
        sh = lambda *c: [m.animate.set_opacity(1) for m in c]
        # number line under the table
        nl = NumberLine(x_range=[-1, 0.2, 0.2], length=9, color=SOFT, include_ticks=True); at(nl, 0, -2.85)
        nlb = VGroup(*[T("0" if abs(v) < 1e-9 else f"{v:.1f}".replace("-", "−"), 22, SOFT).next_to(nl.n2p(v), DOWN, buff=0.15) for v in np.arange(-1, 0.21, 0.2)])
        zero = Line(nl.n2p(0) + UP * 0.4, nl.n2p(0) + DOWN * 0.12, color=INK, stroke_width=4)
        self.until("band", offset=-0.3); self.play(FadeIn(bt), FadeIn(fm), run_time=0.3); self.point(fm)
        self.until("standard"); self.point(fm[0][-2:])
        self.until("Go"); self.point(fm)
        cv = at(T("catches the truth in 95% of large samples", 26, SOFT), 0, -1.4); self.until("catches"); self.play(FadeIn(cv), run_time=0.2); self.point(cv)
        own = at(T("our own economy, 80 quarters (simulated, not US data)", 26, SOFT), 0, 2.2); self.until("own", offset=-0.2); self.play(FadeIn(own), run_time=0.2); self.point(own)
        self.until("two"); self.play(*sh(C[1][0]), run_time=0.15); self.point(C[1][0])
        self.until("estimate", 2); self.play(*sh(C[1][1]), run_time=0.15); self.point(C[1][1])
        self.until("standard", 2); self.play(*sh(C[1][2]), run_time=0.15); self.point(C[1][2])
        self.until("That"); self.play(FadeOut(cv), FadeIn(w1), run_time=0.2); self.point(w1, inputs=(C[1][1], C[1][2]))
        self.until("eight", offset=-0.6); self.play(*sh(C[1][3]), run_time=0.15); self.point(C[1][3], inputs=(C[1][1], C[1][2]))
        self.until("four", offset=-0.6); self.play(*sh(C[1][4]), run_time=0.15); self.point(C[1][4], inputs=(C[1][1], C[1][2]))
        b1 = Line(nl.n2p(-.87), nl.n2p(-.43), color=OK, stroke_width=16).shift(UP * 0.2)
        self.until("whole", offset=-0.3); lb1 = T("quarter 2", 22, OK).next_to(b1, UP, buff=0.12); self.play(FadeIn(nl), FadeIn(nlb), FadeIn(zero), Create(b1), FadeIn(lb1), run_time=0.4); self.point(b1, color=OK)
        self.until("twelve"); self.unpoint(run_time=0.1); self.play(FadeOut(w1), *sh(C[2][0]), run_time=0.15); self.point(C[2][0])
        self.until("estimate", 3); self.play(*sh(C[2][1]), run_time=0.15); self.point(C[2][1])
        self.until("standard", 3); self.play(*sh(C[2][2]), run_time=0.15); self.point(C[2][2])
        self.until("Here"); self.play(FadeIn(w2), *sh(C[2][3]), run_time=0.2)
        self.until("plus"); self.play(*sh(C[2][4]), run_time=0.15); self.point(C[2][4], inputs=(C[2][1], C[2][2]))
        b2 = Line(nl.n2p(-.27), nl.n2p(.05), color=WARM, stroke_width=16).shift(UP * 0.2)
        self.until("inside", offset=-0.6); lb2 = T("quarter 12", 22, WARM).next_to(b2, UP, buff=0.12).align_to(b2, LEFT); self.play(Create(b2), FadeIn(lb2), run_time=0.3); self.bring_to_front(zero); self.point(zero, color=INK)
        self.hold()

        # ---- 10. GDP band ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        cx, cg = self.axes(-0.6, 0.2, 0.2, -2.2, -0.8); ge, gb = self.banded(cx, "gdp", ACCENT)
        gn = at(T("GDP, slide 31", 32, ACCENT), 4.4, 1.4)
        self.until("GDP", offset=-0.2); self.play(FadeIn(cg), Create(ge), FadeIn(gn), run_time=0.7); self.until("band", offset=-0.1); self.play(FadeIn(gb), run_time=0.4)
        v2, v9 = [DashedLine(cx.c2p(q, -.6), cx.c2p(q, .2), color=WARM, stroke_width=3) for q in (2, 9)]
        self.until("two"); self.play(Create(v2), run_time=0.2); self.until("nine"); self.play(Create(v9), run_time=0.2)
        tq = VGroup(T("quarters 2 to 9:", 30, WARM), T("all below zero", 30, WARM)).arrange(DOWN, buff=0.12); at(tq, 4.4, 0.3); self.until("below", offset=-0.4); self.play(FadeIn(tq), run_time=0.2); self.point(tq)
        n1 = at(T("size: uncertain", 30, SOFT), 4.4, -1.0); n2 = at(T("direction: down", 30, OK), 4.4, -1.7)
        self.until("size"); self.play(FadeIn(n1), run_time=0.15); self.point(n1); self.until("direction"); self.play(FadeIn(n2), run_time=0.15); self.point(n2)
        self.hold()

        # ---- 11. prices band ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        ex, eg = self.axes(-0.6, 0.2, 0.2, -2.2, -0.8); pe, pb = self.banded(ex, "prices", OK)
        pn = at(T("price level, slide 31", 32, OK), 4.4, 1.4)
        self.until("prices", offset=-0.2); self.play(FadeIn(eg), Create(pe), FadeIn(pn), run_time=0.6); self.play(FadeIn(pb), run_time=0.3)
        zl = Line(ex.c2p(0, 0), ex.c2p(15, 0), color=WARM, stroke_width=6); self.until("inside"); self.play(Create(zl), run_time=0.7)
        wr = at(T("\"prices do not react\"", 32), 4.4, 0.4); self.until("say"); self.play(FadeIn(wr), run_time=0.2); self.point(wr)
        self.until("No"); self.unpoint(run_time=0.1); cr = Cross(wr, stroke_color=BAD, stroke_width=6); self.play(Create(cr), run_time=0.3)
        z15 = Dot(ex.c2p(15, 0), color=WARM, radius=0.11); m15 = Dot(ex.c2p(15, -.40), color=WARM, radius=0.11)
        f1 = at(T("quarter 15: 0 fits", 30), 4.4, -0.6); f2 = at(T("−0.4 fits as well", 30), 4.4, -1.25)
        self.until("zero", 1 if self._first_is_lower("zero") else 2); self.play(FadeIn(z15), FadeIn(f1), run_time=0.15); self.point(f1, inputs=(z15,))
        self.until("minus"); self.play(FadeIn(m15), FadeIn(f2), run_time=0.15); self.point(f2, inputs=(m15,))
        ct = at(T("we cannot tell", 34, WARM), 4.4, -2.3); self.until("tell", offset=-0.5); self.play(FadeIn(ct), run_time=0.2); self.point(ct)
        self.hold()

        # ---- 12. shares ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        hd = at(T("variance of the forecast errors of US GDP", 30, SOFT), 0, 1.75)
        def bar(y, share, lab):
            W = 7.5; x0 = -3.0
            a_ = Rectangle(width=W * share, height=0.8, stroke_width=0, fill_color=RATE, fill_opacity=1).move_to([x0 + W * share / 2, y, 0])
            b_ = Rectangle(width=W * (1 - share), height=0.8, stroke_width=0, fill_color="#3a3d49", fill_opacity=1).move_to([x0 + W * share + W * (1 - share) / 2, y, 0])
            n_ = T(f"{round(100 * share)}%", 32, "#0d0e12").move_to(a_); o_ = T("other causes", 26, SOFT).move_to(b_); l_ = T(lab, 28).move_to([-5.1, y, 0])
            return VGroup(b_, o_, l_, a_, n_)
        u1, u2 = bar(0.3, .21, "4 quarters ahead"), bar(-0.9, .38, "12 quarters ahead")
        ky = T("policy shocks", 28, RATE).next_to(u1[3], UP, buff=0.12).align_to(u1[3], LEFT)
        self.until("errors", offset=-0.2); self.play(FadeIn(hd), run_time=0.2); self.point(hd)
        self.until("Four"); self.unpoint(run_time=0.1); self.play(FadeIn(u1[2]), FadeIn(u1[0]), run_time=0.2); self.until("policy"); self.play(FadeIn(u1[3]), FadeIn(ky), run_time=0.2)
        self.until("twenty"); self.play(FadeIn(u1[4]), run_time=0.15); self.point(u1[4], color=INK)
        self.until("Twelve"); self.play(FadeIn(u2[2]), FadeIn(u2[0]), FadeIn(u2[3]), run_time=0.2); self.until("thirty"); self.play(FadeIn(u2[4]), run_time=0.15); self.point(u2[4], color=INK)
        self.until("other"); self.unpoint(run_time=0.1); self.play(FadeIn(u1[1]), FadeIn(u2[1]), run_time=0.2)
        cw = at(VGroup(T("counted: shocks", 32, RATE), T("not counted: the bank's usual rule", 32, SOFT)).arrange(DOWN, buff=0.2), 0, -2.35)
        self.until("counts"); self.play(FadeIn(cw[0]), run_time=0.2); self.point(cw[0]); self.until("rule", offset=-0.5); self.play(FadeIn(cw[1]), run_time=0.2); self.point(cw[1])
        s12 = T("Christiano, Eichenbaum and Evans (1999), in Walsh, p. 23", 22, SOFT).move_to([0, -3.35, 0]); self.play(FadeIn(s12), run_time=0.2)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        s = box(T("your sales", 30, SOFT), T("lowest after about 5 quarters", 28, ACCENT), ACCENT, -3.4, 0.7, w=5.6)
        p = box(T("your prices", 30, SOFT), T("later, and less certain", 30, OK), OK, 3.4, 0.7, w=5.6)
        self.until("Sales"); self.play(FadeIn(s), run_time=0.2); self.point(s[1][1]); self.until("Prices"); self.play(FadeIn(p), run_time=0.2); self.point(p[1][1])
        p1 = at(T("Now you can read an impulse response, and say how sure it is.", 32, OK), 0, -1.4); self.until("Now"); self.unpoint(run_time=0.1); self.play(FadeIn(p1), run_time=0.3)
        p2 = at(T("Next: when money jumps up, interest rates go up too. Why?", 30, ACCENT), 0, -2.4); self.until("Next"); self.play(FadeIn(p2), run_time=0.3)
        self.hold(0.8)

    def _first_is_lower(self, w):
        """True if the first case-insensitive match of w in this line is already the wanted (lower-case) one."""
        return next(x for x, _ in self._words if x.lower().strip(".,;:!?") == w).strip(".,;:!?") == w


DEM, SUP, IR = "#ff922b", "#8b93ff", "#34d399"   # demand, supply, the rate


class Liquidity(Lesson):
    """C2 (note §3, lab lesson 2 Watch screen, lecture 1.7 clip 2). Demand 108 − 2i, supply 100 → 102: i 4 → 3; demand 110 − 2i: i = 5.
    Deviations: m = e_d − 2i, m = e_s + i → i = (e_d − e_s)/3, m = (e_d + 2e_s)/3. Four quarters: slope 8/32 = 0.25, output −4/32 = −0.125.
    Rate target: e_d 6, rate +1 → m = 4. All illustrative except the puzzle itself (Eichenbaum 1992)."""
    TITLE = "Why money shocks mislead"
    REF = "1.7 c2"
    STEPS = [
        "Puzzle: money jumps up, and so does the interest rate.",
        "The interest rate is the cost of holding money.",
        "More money: the rate falls until people hold it.",
        "Who pushes the rate down? Buyers of bonds.",
        "Pause: people want more cash. Where does the rate go?",
        "More money wanted: the rate goes up.",
        "Both shocks at once: solve for the rate, then for money.",
        "Money rises either way. The rate tells you who did it.",
        "Four quarters: more money, a higher rate.",
        "And output: more money, less output.",
        "\"There is no liquidity effect\"? It is there, but hidden.",
        "Watch what the bank really sets.",
        "Look at the rate, not only at the money.",
    ]
    SAY = [
        "Put the amount of money into a VAR for the United States, and shock it. Money jumps up. More money should push interest rates down, and output up. But look at what one famous study found. The interest rate goes up. And output goes down. Both signs are wrong. Why?",
        "Start with your own wallet. Cash earns nothing. A bond earns interest. So the interest rate is what holding money costs you. When it costs more, you hold less. Say people want one hundred and eight, minus two times the rate. At five percent, that's ninety eight. At four percent, it's one hundred. And at three percent, one hundred and two.",
        "Now draw that as a line. The central bank supplies one hundred. So the rate is four percent. Then it supplies one hundred and two. Prices are fixed for now. Who wants to hold the extra money? At the old rate, nobody. So the rate has to fall, to three percent. More money, a lower rate. This is the liquidity effect.",
        "But who pushes the rate down? People do. They have more money than they want, so they buy bonds. Take a bond that pays one hundred and four next year. Today it costs one hundred. So it earns four percent. With all those buyers, the price climbs to one hundred point nine seven. The payment stays the same. So now it earns only three percent. A higher bond price is a lower interest rate.",
        "Now a different story. There's a scare on the stock market, and everybody wants more cash. Two more, at every rate. The central bank does nothing. It still supplies one hundred. So where does the interest rate go? Up? Down? Or nowhere? Think for three seconds.",
        "It goes up. The whole line moves to the right. People now want one hundred and ten, minus two times the rate. But there is only one hundred. So the rate climbs until they make do with that. Two times the rate must be ten. The rate is five percent. And the central bank didn't do a thing.",
        "Now let both shocks hit at once. Count everything from normal. Demand is a demand shock, minus two times the rate. Supply is a supply shock, plus the rate. Why plus? This bank doesn't like jumps. When the rate climbs, it lets out some more money. Both sides give the same money, so set them equal. Collect the rates on one side. And divide by three. That's the rate. Put it into supply. Write the supply shock as three thirds. One of them cancels. And you get money. Look at the signs. In the rate, the two shocks pull in opposite directions. In money, they pull the same way.",
        "Try it with a shock of three. If the bank supplies more, money goes up by two, and the rate goes down by one. If people want more, money goes up by one, and the rate goes up by one. See the problem? Money rises in both rows. Only the rate tells you who did it.",
        "But usually both shocks hit, and the researcher can't see them. She sees only money and the rate. Here are four quarters, with large demand shocks. How does the rate move with money? Multiply the two, and add up. That gives eight. Then square money, and add up. That gives thirty two. Eight over thirty two is plus zero point two five. More money, a higher rate. There's the first puzzle.",
        "And output? A higher rate slows the economy. Say, half a percent for each point, one quarter later. So here is next quarter's output. Multiply it with money, and add up. That's minus four. Divide by the same thirty two. Minus zero point one two five. More money, less output. That's the second puzzle.",
        "So there's no liquidity effect? That's tempting, and it's wrong. Here are the four quarters as dots. The researcher's line goes up. But with supply shocks alone, the line goes down. Its slope is minus zero point five. That is the liquidity effect, and it was there all along. The demand shocks just hide it. The regression mixes the two.",
        "So what should the researcher watch? The thing the bank really sets. For most of the past fifty years, the Fed has set an interest rate. Then a demand shock goes into money, and leaves the rate alone. Say people want six more. And the bank raises its rate by one point. Then money is six, minus two. It goes up by four. Money says, easy policy. But the rate tells the truth. The bank tightened.",
        "So why can the rate go up when money jumps? Because the jump may come from people, not from the central bank. Now you can tell the two apart. Look at the rate. Next, another puzzle. The bank raises its rate. What do prices do?",
    ]

    @staticmethod
    def panel(top, body, col, px, py, w=4.2, h=1.7):
        b = RoundedRectangle(width=w, height=h, corner_radius=0.18, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3)
        return at(VGroup(b, VGroup(top, body).arrange(DOWN, buff=0.22).move_to(b)), px, py)

    def market(self, px=-2.6, py=-0.75):
        """Money market: money 96..106 across, the rate 1..6 up. Returns axes and the drawn group."""
        ax = Axes(x_range=[96, 106, 2], y_range=[1, 6, 1], x_length=7.0, y_length=4.1, tips=False, axis_config={"color": SOFT, "include_ticks": False})
        at(ax, px, py)
        xl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(v, 1), DOWN, buff=0.14) for v in (98, 100, 102, 104)])
        yl = VGroup(*[T(f"{v}%", 24, SOFT).next_to(ax.c2p(96, v), LEFT, buff=0.16) for v in (2, 3, 4, 5)])
        xt = T("money", 26, SOFT).next_to(xl, DOWN, buff=0.1); yt = T("rate", 26, SOFT).next_to(ax.c2p(96, 6), UP, buff=0.1)
        return ax, VGroup(ax, xl, yl, xt, yt)

    @staticmethod
    def dline(ax, k, c=DEM, lo=1.4, hi=5.8):
        return Line(ax.c2p(k - 2 * hi, hi), ax.c2p(k - 2 * lo, lo), color=c, stroke_width=6)

    def construct(self):
        self.begin()
        ED, ES = [6, 6, -6, -6], [3, -3, 3, -3]
        I_ = [(a - b) // 3 for a, b in zip(ED, ES)]; M_ = [(a + 2 * b) // 3 for a, b in zip(ED, ES)]
        assert I_ == [1, 3, -3, -1] and M_ == [4, 0, 0, -4] and sum(a * b for a, b in zip(I_, M_)) / sum(a * a for a in M_) == .25
        assert sum(-.5 * a * b for a, b in zip(I_, M_)) == -4 and round(100 * (104 / 100.97 - 1), 1) == 3.0 and 108 - 2 * 3 == 102 and 110 - 2 * 5 == 100

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        m0 = self.panel(T("money", 30, SOFT), T("jumps up", 42, SUP), SUP, 0, 1.0)
        r0 = self.panel(T("interest rate", 30, SOFT), VGroup(T("should fall", 30, SOFT), T("goes UP", 40, WARM)).arrange(DOWN, buff=0.18), IR, -3.4, -1.55, h=2.2)
        y0 = self.panel(T("output", 30, SOFT), VGroup(T("should rise", 30, SOFT), T("goes DOWN", 40, WARM)).arrange(DOWN, buff=0.18), DEM, 3.4, -1.55, h=2.2)
        for g in (r0, y0): g[1][1][1].set_opacity(0)
        a1, a2 = Arrow(m0.get_bottom(), r0.get_top(), color=SOFT, buff=0.12), Arrow(m0.get_bottom(), y0.get_top(), color=SOFT, buff=0.12)
        self.until("jumps", offset=-0.4); self.play(FadeIn(m0), run_time=0.3); self.point(m0[1][1])
        self.until("interest", offset=-0.2); self.play(FadeIn(r0[0]), FadeIn(r0[1][0]), FadeIn(r0[1][1][0]), GrowArrow(a1), run_time=0.3); self.point(r0[1][1][0])
        self.until("output"); self.play(FadeIn(y0[0]), FadeIn(y0[1][0]), FadeIn(y0[1][1][0]), GrowArrow(a2), run_time=0.3); self.point(y0[1][1][0])
        sr = at(T("Eichenbaum (1992), slide 27: M1, US data", 24, SOFT), 0, -3.25); self.until("famous"); self.play(FadeIn(sr), run_time=0.2)
        self.until("up", 3, offset=-0.2); self.play(r0[1][1][1].animate.set_opacity(1), run_time=0.15); self.point(r0[1][1][1])
        self.until("down", 2, offset=-0.2); self.play(y0[1][1][1].animate.set_opacity(1), run_time=0.15); self.point(y0[1][1][1])
        self.hold()

        # ---- 2. money demand ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        c1 = self.panel(T("cash", 30, SOFT), T("earns 0", 38), SOFT, -4.6, 1.0, w=3.3, h=1.5); c2 = self.panel(T("bond", 30, SOFT), T("earns i", 38, IR), IR, -4.6, -0.8, w=3.3, h=1.5)
        co = at(T("i = the cost of holding money", 28, WARM), -4.05, -2.3)
        self.until("Cash", offset=-0.2); self.play(FadeIn(c1), run_time=0.2); self.point(c1[1][1]); self.until("bond", offset=-0.2); self.play(FadeIn(c2), run_time=0.2); self.point(c2[1][1])
        self.until("costs", offset=-0.8); self.play(FadeIn(co), run_time=0.2); self.point(co)
        fd = M("\\text{money wanted} = 108 - 2\\,i", size=44, color=DEM); at(fd, 2.9, 1.3)
        tb = Table([["i", "108 - 2i", "\\text{money wanted}"], ["5\\%", "108 - 10", "98"], ["4\\%", "108 - 8", "100"], ["3\\%", "108 - 6", "102"]], widths=[1.4, 2.3, 2.9], row_h=0.8, size=42, head_size=34); at(tb, 2.9, -1.0)
        for i in (1, 2, 3): tb.row(i).set_opacity(0)
        self.until("Say"); self.play(FadeIn(fd), run_time=0.3); self.point(fd)
        for i, w in ((1, "five"), (2, "four"), (3, "three")):
            self.until(w, offset=-0.2); self.play(*([FadeIn(tb.cells[0][0]), FadeIn(tb.cells[0][1]), FadeIn(tb.cells[0][2]), FadeIn(tb.rule)] if i == 1 else []), tb.row(i).animate.set_opacity(1), run_time=0.2)
            self.point(tb.cells[i][2], inputs=(tb.cells[i][0], tb.cells[i][1]))
        self.hold()

        # ---- 3. supply ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        ax, gx = self.market(); d1 = self.dline(ax, 108)
        dl = T("demand: 108 − 2i", 26, DEM).move_to(ax.c2p(100.6, 5.65)); 
        s1 = Line(ax.c2p(100, 1), ax.c2p(100, 5.2), color=SUP, stroke_width=6); s2 = Line(ax.c2p(102, 1), ax.c2p(102, 5.2), color=SUP, stroke_width=6)
        self.until("line", offset=-0.6); self.play(FadeIn(gx), run_time=0.2); self.play(Create(d1), FadeIn(dl), run_time=0.5)
        e1 = Dot(ax.c2p(100, 4), color=INK, radius=0.11); e2 = Dot(ax.c2p(102, 3), color=WARM, radius=0.12)
        t1 = at(T("supply 100", 32, SUP), 3.9, 1.3); t2 = at(T("rate 4%", 34, IR), 3.9, 0.65); t3 = at(T("supply 102", 32, SUP), 3.9, -0.45); t4 = at(T("rate 3%", 34, IR), 3.9, -1.1)
        self.until("supplies", offset=0.1); self.play(Create(s1), FadeIn(t1), run_time=0.3); self.point(t1)
        self.until("four"); self.play(FadeIn(e1), FadeIn(t2), run_time=0.2); self.point(t2, inputs=(e1,))
        self.until("supplies", 2); self.unpoint(run_time=0.1); g1 = s1.copy().set_stroke(opacity=0.35); self.add(g1); self.play(Transform(s1, s2), FadeIn(t3), run_time=0.5); self.point(t3)
        gap = DoubleArrow(ax.c2p(100, 4), ax.c2p(102, 4), color=WARM, buff=0.05, stroke_width=5, max_tip_length_to_length_ratio=0.2); gl = T("extra 2", 24, WARM).next_to(ax.c2p(102, 4), RIGHT, buff=0.25)
        self.until("extra", offset=-0.2); self.play(FadeIn(gap), FadeIn(gl), run_time=0.2); self.point(gl)
        self.until("fall"); self.unpoint(run_time=0.1); mv = e1.copy().set_color(WARM); self.add(mv); self.play(FadeOut(gap), FadeOut(gl), MoveAlongPath(mv, Line(ax.c2p(100, 4), ax.c2p(102, 3))), run_time=0.4)
        self.until("three", offset=-0.1); self.play(FadeIn(t4), run_time=0.2); self.point(t4, inputs=(mv,))
        le = at(T("the liquidity effect", 32, WARM), 3.9, -2.3); self.until("liquidity"); self.play(FadeIn(le), run_time=0.2); self.point(le)
        self.hold()

        # ---- 4. bonds ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        bt = Table([["\\text{price today}", "\\text{paid next year}", "\\text{it earns}"], ["100", "104", "104/100 - 1 = 4\\%"], ["100.97", "104", "104/100.97 - 1 = 3\\%"]], widths=[2.8, 3.4, 5.4], row_h=0.95, size=44, head_size=36); at(bt, 0, 0.55)
        for i in (1, 2): bt.row(i).set_opacity(0)
        C = bt.cells; sh = lambda *c: [m.animate.set_opacity(1) for m in c]
        ch = VGroup(*[T(s, 28, c) for s, c in (("too much money", SUP), ("→ buy bonds", INK), ("→ price up", DEM), ("→ rate down", IR))]).arrange(RIGHT, buff=0.35); at(ch, 0, -1.75)
        self.until("more", offset=-0.2); self.play(FadeIn(ch[0]), run_time=0.2); self.point(ch[0]); self.until("buy", offset=-0.2); self.play(FadeIn(ch[1]), run_time=0.2); self.point(ch[1])
        self.until("bond", offset=-0.2); self.play(FadeIn(VGroup(*C[0], bt.rule)), *sh(C[1][1]), run_time=0.3); self.point(C[1][1])
        self.until("costs"); self.play(*sh(C[1][0]), run_time=0.2); self.point(C[1][0])
        self.until("four", 2, offset=-0.3); self.play(*sh(C[1][2]), run_time=0.15); self.point(C[1][2], inputs=(C[1][0], C[1][1]))
        self.until("climbs"); self.play(*sh(C[2][0]), FadeIn(ch[2]), run_time=0.2); self.point(C[2][0])
        self.until("payment"); self.play(*sh(C[2][1]), run_time=0.15); self.point(C[2][1])
        self.until("three", offset=-0.3); self.play(*sh(C[2][2]), FadeIn(ch[3]), run_time=0.15); self.point(C[2][2], inputs=(C[2][0], C[2][1]))
        ru = at(T("higher bond price = lower interest rate", 32, WARM), 0, -2.75); self.until("higher", offset=-0.2); self.play(FadeIn(ru), run_time=0.2); self.point(ru)
        self.hold()

        # ---- 5. pause ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        ax, gx = self.market(); d1 = self.dline(ax, 108); s1 = Line(ax.c2p(100, 1), ax.c2p(100, 5.2), color=SUP, stroke_width=6); e1 = Dot(ax.c2p(100, 4), color=INK, radius=0.11)
        dl = T("demand: 108 − 2i", 26, DEM).move_to(ax.c2p(103.9, 1.3)).shift(RIGHT * 0.6 + UP * 1.35)
        self.play(FadeIn(gx), FadeIn(d1), FadeIn(s1), FadeIn(e1), FadeIn(dl), run_time=0.4)
        w1 = at(T("everybody wants 2 more", 30, DEM), 4.1, 1.2); w2 = at(T("supply: still 100", 30, SUP), 4.1, 0.4); w3 = at(T("rate: 4% → ?", 38, WARM), 4.1, -0.7)
        self.until("everybody"); self.play(FadeIn(w1), run_time=0.2); self.point(w1); self.until("still"); self.play(FadeIn(w2), run_time=0.2); self.point(w2)
        self.until("where", offset=-0.2); self.play(FadeIn(w3), run_time=0.2); self.point(w3)
        self.hold(-0.3); self.countdown(3, where=np.array([4.1, -2.3, 0]))

        # ---- 6. demand shift ----
        self.play(*self.step(6), FadeOut(self.ptr), FadeOut(w3), run_time=0.4); self.ptr = None
        d2 = self.dline(ax, 110); g1 = d1.copy().set_stroke(opacity=0.35); self.add(g1)
        self.until("line", offset=-0.2); self.play(Transform(d1, d2), FadeOut(dl), FadeIn(T("demand: 110 − 2i", 26, DEM).next_to(ax.c2p(102, 4), RIGHT, buff=0.3)), run_time=0.8)
        q = VGroup(M("110 - 2\\,i", "=", "100", size=44), M("2\\,i", "=", "10", size=44), M("i", "=", "5\\%", size=50, color=IR)).arrange(DOWN, buff=0.3); at(q, 4.1, -1.3)
        self.until("ten", offset=-0.5); self.play(FadeIn(q[0][0]), run_time=0.2); self.point(q[0][0], inputs=(w1,))
        self.until("only"); self.play(FadeIn(q[0][1:]), run_time=0.2); self.point(q[0][2], inputs=(w2,))
        mv = e1.copy().set_color(WARM); self.add(mv); self.until("climbs"); self.unpoint(run_time=0.1); self.play(MoveAlongPath(mv, Line(ax.c2p(100, 4), ax.c2p(100, 5))), run_time=0.7)
        self.until("Two", 2, offset=-0.1); self.play(TransformMatchingTex(q[0].copy(), q[1]), run_time=0.4); self.point(q[1])
        self.until("five", offset=-0.5); self.play(FadeIn(q[2]), run_time=0.2); self.point(q[2], inputs=(mv,))
        self.hold()

        # ---- 7. algebra ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        ds = M("\\text{demand:}\\quad", "m", "=", "e_d", "-", "2\\,i", size=42); su = M("\\text{supply:}\\quad", "m", "=", "e_s", "+", "i", size=42)
        ds[3:].set_color(DEM); su[3:].set_color(SUP)
        L = VGroup(ds, su).arrange(DOWN, buff=0.35, aligned_edge=LEFT); at(L, -3.9, 1.1)
        kn = VGroup(T("m: money, % from normal", 24, SOFT), T("i: rate, points from normal", 24, SOFT)).arrange(DOWN, buff=0.12, aligned_edge=LEFT); at(kn, -3.9, -0.5)
        self.until("Count"); self.play(FadeIn(kn), run_time=0.2); self.point(kn)
        self.until("Demand", offset=-0.1); self.play(FadeIn(ds), run_time=0.2); self.point(ds[3]); self.until("minus"); self.point(ds[4:])
        self.until("Supply", offset=-0.1); self.play(FadeIn(su), run_time=0.2); self.point(su[3]); self.until("plus"); self.point(su[4:])
        ln = T("the bank dislikes jumps in its rate", 24, SOFT); at(ln, -3.9, -1.55); self.until("doesn't"); self.play(FadeIn(ln), run_time=0.2); self.point(ln, inputs=(su[4:],))
        E1 = M("e_d", "-", "2\\,i", "=", "e_s", "+", "i", size=44); E2 = M("e_d", "-", "e_s", "=", "3\\,i", size=44)
        E3 = M("i", "=", "{", "e_d", "-", "e_s", "\\over", "3", "}", size=44, color=IR)
        E4 = M("m = e_s + i", "= e_s + \\frac{e_d - e_s}{3}", size=42, color=SUP); E5 = M("= \\frac{3e_s + e_d - e_s}{3}", "=", "\\frac{e_d + 2e_s}{3}", size=42, color=SUP)
        for e, y in ((E1, 1.45), (E2, 0.8), (E3, -0.1), (E4, -1.3), (E5, -2.55)): at(e, 3.4, y)
        self.until("equal", offset=-0.5); self.unpoint(run_time=0.1); self.play(TransformFromCopy(ds[3:], E1[:3]), TransformFromCopy(su[3:], E1[4:]), FadeIn(E1[3]), run_time=0.6)
        self.until("Collect"); self.play(TransformMatchingTex(E1.copy(), E2), run_time=0.7)
        self.until("divide"); self.play(TransformMatchingTex(E2.copy(), E3), run_time=0.7); self.point(E3)
        self.until("Put"); self.play(FadeIn(E4), run_time=0.3); self.point(E4[1], inputs=(E3,))
        self.until("Write"); self.play(FadeIn(E5[0]), run_time=0.3); self.point(E5[0], inputs=(E4[1],)); self.until("get"); self.play(FadeIn(E5[1:]), run_time=0.3); self.point(E5[2], inputs=(E5[0],))
        self.until("opposite", offset=-0.5); self.point(E3[3:6]); self.until("same", 2, offset=-0.3); self.point(E5[2])
        self.hold()

        # ---- 8. two shocks ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        r1 = M("i = \\frac{e_d - e_s}{3}", size=40, color=IR); r2 = M("m = \\frac{e_d + 2e_s}{3}", size=40, color=SUP); at(r1, 2.4, 1.35); at(r2, -2.4, 1.35)
        tt = Table([["\\text{shock of 3}", "\\text{money } m", "\\text{rate } i"], ["\\text{the bank supplies more}", "+2", "-1"], ["\\text{people want more}", "+1", "+1"]], widths=[5.0, 2.5, 2.3], row_h=1.0, size=44, head_size=36); at(tt, 0, -0.95)
        for i in (1, 2): tt.row(i).set_opacity(0)
        C = tt.cells
        self.play(FadeIn(r1), FadeIn(r2), FadeIn(VGroup(*C[0], tt.rule)), run_time=0.3)
        self.until("bank"); self.play(*sh(C[1][0]), run_time=0.15); self.point(C[1][0]); self.until("two", offset=-0.5); self.play(*sh(C[1][1]), run_time=0.15); self.point(C[1][1], inputs=(r2,))
        self.until("down"); self.play(*sh(C[1][2]), run_time=0.15); self.point(C[1][2], inputs=(r1,))
        self.until("people"); self.play(*sh(C[2][0]), run_time=0.15); self.point(C[2][0]); self.until("money", 2, offset=0.3); self.play(*sh(C[2][1]), run_time=0.15); self.point(C[2][1], inputs=(r2,))
        self.until("rate", 2, offset=0.2); self.play(*sh(C[2][2]), run_time=0.15); self.point(C[2][2], inputs=(r1,))
        self.until("both"); self.point(VGroup(C[1][1], C[2][1])); self.until("tells"); self.point(VGroup(C[1][2], C[2][2]))
        self.hold()

        # ---- 9. four quarters ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        n_ = lambda v: f"{v:g}"
        rows = [["", "e_d", "e_s", "m", "i", "m \\times i", "m^2", "y_{\\text{next}}", "m \\times y"]]
        Y_ = [-.5 * v for v in I_]
        for q_, a, b, c, d, y in zip("ABCD", ED, ES, M_, I_, Y_): rows.append([f"\\text{{{q_}}}", n_(a), n_(b), n_(c), n_(d), n_(c * d), n_(c * c), n_(y), n_(c * y + 0.0)])
        rows.append(["\\text{sum}", "", "", "0", "0", "8", "32", "0", "-4"])
        ft = Table(rows, widths=[1.1, 1.1, 1.1, 1.1, 1.1, 1.5, 1.2, 1.5, 1.5], row_h=0.62, size=36, head_size=32); at(ft, 0, 0.2)
        C = ft.cells
        for r in range(6):
            for c in range(9): C[r][c].set_opacity(0)
        col = lambda c, rs=range(5): [C[r][c].animate.set_opacity(1) for r in rs]
        for r in range(1, 5): C[r][1].set_color(DEM); C[r][2].set_color(SUP)
        hid = T("hidden from the researcher", 22, SOFT).next_to(VGroup(C[4][1], C[4][2]), DOWN, buff=0.5)
        self.until("shocks", offset=-0.2); self.play(FadeIn(ft.rule), *col(0), *col(1), *col(2), run_time=0.3); self.until("see", offset=-0.2)
        self.play(*[C[r][c].animate.set_opacity(0.35) for r in range(5) for c in (1, 2)], FadeIn(hid), run_time=0.3); self.point(hid)
        rc = VGroup(M("m = \\frac{e_d + 2e_s}{3}", size=38, color=SUP), M("i = \\frac{e_d - e_s}{3}", size=38, color=IR)).arrange(RIGHT, buff=1.2); at(rc, 0, -2.75)
        self.until("only"); self.play(*col(3), *col(4), FadeIn(rc), run_time=0.3); self.point(VGroup(*[C[r][c] for r in range(5) for c in (3, 4)]))
        self.until("Multiply"); self.play(FadeOut(hid), *col(5), run_time=0.3); self.point(ft.column(5, range(1, 5)), inputs=(ft.column(3, range(1, 5)), ft.column(4, range(1, 5))))
        self.until("eight", offset=-0.2); self.play(*sh(C[5][0], C[5][5]), run_time=0.15); self.point(C[5][5], inputs=(ft.column(5, range(1, 5)),))
        self.until("square"); self.play(*col(6), run_time=0.3); self.point(ft.column(6, range(1, 5)), inputs=(ft.column(3, range(1, 5)),))
        self.until("thirty", offset=-0.2); self.play(*sh(C[5][6]), run_time=0.15); self.point(C[5][6], inputs=(ft.column(6, range(1, 5)),))
        z1 = M("\\text{slope of } i \\text{ on } m", "=", "{8", "\\over", "32}", "=", "+0.25", size=44); at(z1, 0, -2.6)
        self.until("Eight", 2, offset=-0.1); self.play(FadeOut(rc), FadeIn(z1[:5]), run_time=0.2); self.point(z1[2:5], inputs=(C[5][5], C[5][6]))
        self.until("plus"); self.play(FadeIn(z1[5:]), run_time=0.15); self.point(z1[6], inputs=(z1[2:5],))
        self.hold()

        # ---- 10. output ----
        self.play(*self.step(10), FadeOut(z1), FadeOut(self.ptr), *self._drop_inputs(), run_time=0.4); self.ptr = None
        yr = M("y_{\\text{next}} = -0.5 \\times i", size=40, color=WARM); at(yr, 0, -2.35)
        self.until("Say"); self.play(FadeIn(yr), run_time=0.2); self.point(yr)
        self.until("here", offset=-0.1); self.play(*col(7), run_time=0.3); self.point(ft.column(7, range(1, 5)), inputs=(ft.column(4, range(1, 5)),))
        self.until("Multiply"); self.play(*col(8), run_time=0.3); self.point(ft.column(8, range(1, 5)), inputs=(ft.column(3, range(1, 5)), ft.column(7, range(1, 5))))
        self.until("minus", offset=-0.2); self.play(*sh(C[5][8]), run_time=0.15); self.point(C[5][8], inputs=(ft.column(8, range(1, 5)),))
        z2 = M("\\text{slope of } y_{\\text{next}} \\text{ on } m", "=", "{-4", "\\over", "32}", "=", "-0.125", size=44); at(z2, 0, -2.6)
        self.until("Divide"); self.play(FadeOut(yr), FadeIn(z2[:5]), run_time=0.2); self.point(z2[2:5], inputs=(C[5][8], C[5][6]))
        self.until("minus", 2, offset=-0.1); self.play(FadeIn(z2[5:]), run_time=0.15); self.point(z2[6], inputs=(z2[2:5],))
        self.hold()

        # ---- 11. hidden effect ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        wr = at(T("\"no liquidity effect\"", 32), 4.3, 1.4); self.until("liquidity", offset=-0.2); self.play(FadeIn(wr), run_time=0.2); self.point(wr)
        self.until("wrong"); self.unpoint(run_time=0.1); cr = Cross(wr, stroke_color=BAD, stroke_width=6); self.play(Create(cr), run_time=0.3)
        px = Axes(x_range=[-6, 6, 2], y_range=[-4, 4, 1], x_length=7.2, y_length=4.4, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(px, -2.5, -0.95)
        lx = T("money", 24, SOFT).next_to(px.c2p(6, 0), UP, buff=0.12).shift(LEFT * 0.35); ly = T("rate", 24, SOFT).next_to(px.c2p(0, 4), RIGHT, buff=0.12)
        dots = VGroup(*[Dot(px.c2p(a, b), color=INK, radius=0.11) for a, b in zip(M_, I_)]); nm = VGroup(*[T(q_, 24, SOFT).next_to(d, d_, buff=0.12) for q_, d, d_ in zip("ABCD", dots, (UP, RIGHT, RIGHT, DOWN))])
        self.until("dots", offset=-0.8); self.play(FadeIn(px), FadeIn(lx), FadeIn(ly), FadeIn(dots), FadeIn(nm), run_time=0.3)
        up = Line(px.c2p(-6, -1.5), px.c2p(6, 1.5), color=WARM, stroke_width=6); dn = DashedLine(px.c2p(-6, 3), px.c2p(6, -3), color=OK, stroke_width=6)
        u1 = at(VGroup(T("all four quarters", 26, SOFT), T("slope +0.25", 32, WARM)).arrange(DOWN, buff=0.22), 4.3, 0.2); u2 = at(VGroup(T("supply shocks alone", 26, SOFT), T("slope −1/2 = −0.5", 32, OK)).arrange(DOWN, buff=0.22), 4.3, -1.1)
        self.until("researcher's"); self.play(Create(up), FadeIn(u1), run_time=0.5); self.point(u1[1])
        self.until("alone"); self.unpoint(run_time=0.1); self.play(Create(dn), FadeIn(u2[0]), run_time=0.6); self.until("minus", offset=-0.2); self.play(FadeIn(u2[1]), run_time=0.15); self.point(u2[1])
        mx = at(VGroup(T("regression =", 28), T("demand and supply mixed", 28)).arrange(DOWN, buff=0.12), 4.3, -2.6); self.until("mixes", offset=-0.4); self.play(FadeIn(mx), run_time=0.2); self.point(mx)
        self.hold()

        # ---- 12. rate target ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        b1 = M("\\text{supply:}\\quad i = \\text{what the bank chooses}", size=42, color=SUP); b2 = M("\\text{demand:}\\quad m = e_d - 2\\,i", size=42, color=DEM); g = VGroup(b1, b2).arrange(DOWN, buff=0.35, aligned_edge=LEFT); at(g, -1.6, 1.15)
        self.until("sets"); self.play(FadeIn(b1), run_time=0.2); self.point(b1); self.until("demand", offset=-0.2); self.play(FadeIn(b2), run_time=0.2); self.point(b2)
        h1 = self.panel(T("people want", 28, SOFT), M("e_d = +6", size=46, color=DEM), DEM, -4.4, -1.0, w=3.6, h=1.6); h2 = self.panel(T("the bank's rate", 28, SOFT), M("i = +1", size=46, color=IR), IR, 0, -1.0, w=3.6, h=1.6)
        h3 = self.panel(T("money", 28, SOFT), M("6 - 2 =", "+4", size=46, color=INK), SUP, 4.4, -1.0, w=3.6, h=1.6); h3[1][1][1].set_opacity(0)
        self.until("Say", offset=-0.1); self.play(FadeIn(h1), run_time=0.2); self.point(h1[1][1]); self.until("raises"); self.play(FadeIn(h2), run_time=0.2); self.point(h2[1][1])
        self.until("minus", offset=-0.8); self.play(FadeIn(h3[0]), FadeIn(h3[1][0]), FadeIn(h3[1][1][0]), run_time=0.2); self.point(h3[1][1][0], inputs=(h1[1][1], h2[1][1])); self.until("four", offset=-0.2); self.add(h3[1][1][1]); self.play(h3[1][1][1].animate.set_opacity(1), run_time=0.15); self.point(h3[1][1][1], inputs=(h3[1][1][0],))
        v3 = T("\"easy policy\"", 30, SOFT).next_to(h3, DOWN, buff=0.35); v2 = T("the bank tightened", 30, OK).next_to(h2, DOWN, buff=0.35)
        self.until("easy", offset=-0.2); self.play(FadeIn(v3), run_time=0.2); self.point(v3); self.until("truth", offset=-0.4); cr = Cross(v3, stroke_color=BAD, stroke_width=5); self.play(FadeIn(v2), Create(cr), run_time=0.3); self.point(v2)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        s = self.panel(T("money up, rate down", 32), T("the central bank", 36, SUP), SUP, -3.4, 0.7, w=5.8); p = self.panel(T("money up, rate up", 32), T("people wanted more", 36, DEM), DEM, 3.4, 0.7, w=5.8)
        self.until("people", offset=-0.2); self.play(FadeIn(p), run_time=0.2); self.point(p[1][1]); self.until("central", offset=-0.2); self.play(FadeIn(s), run_time=0.2); self.point(s[1][1])
        p1 = at(T("Now you can tell the two apart: look at the rate.", 32, OK), 0, -1.4); self.until("Now"); self.unpoint(run_time=0.1); self.play(FadeIn(p1), run_time=0.3)
        p2 = at(T("Next: the bank raises its rate. What do prices do?", 30, ACCENT), 0, -2.4); self.until("Next"); self.play(FadeIn(p2), run_time=0.3)
        self.hold(0.8)


class RatePath(Lesson):
    """C3 (note §3.6, lab lesson 2 second Watch screen, lecture 1.7 clip 3). Money growth +3 points for good: r 2, .5, .5, 1, 1.5, 2, 2;
    π^e 2 → 5 in six years; i 4, 3, 3.5, 4.5, 5.5, 6.5, 7 (illustrative). Volcker: T-bill 10, 12, 14, 6 (Mankiw ch. 11, p. 320)."""
    TITLE = "First liquidity, then Fisher"
    REF = "1.7 c3"
    STEPS = [
        "Puzzle: money grows faster for good. Lower rates, or higher?",
        "The rate has two parts: the real rate and expected inflation.",
        "At first: the real rate falls. That is the liquidity effect.",
        "Later: expected inflation wins. That is the Fisher effect.",
        "The mirror image: tight money in the US, 1979 to 1986.",
        "Both experts are right. It depends on when you look.",
    ]
    SAY = [
        "The central bank lets money grow faster. Not just for a while, but for good. Growth is three points higher from now on. One expert says, interest rates will fall. Another one says, they will rise. Who is right?",
        "The nominal rate has two parts. The real rate, plus expected inflation. That's the Fisher equation. Before the change, it's two plus two. So the rate is four percent. Now watch each part on its own.",
        "In the first year, prices are sticky. The extra money pushes the real rate down, to zero point five. Expected inflation has only crept up, to two point five. Together, that makes three. So the rate has dropped, from four to three. That's the liquidity effect. And after that? Does it go back to four, and stay there? Think for three seconds.",
        "It goes further. Year by year, prices catch up, and the real rate climbs back to two. Meanwhile, people get used to more inflation. In the end, they expect five percent. Two plus five is seven. So the rate ends three points above its start. As much as money growth has risen. That's the Fisher effect.",
        "Now turn everything around. In October nineteen seventy nine, the Fed began to fight inflation with tight money. The rate on Treasury bills was ten percent. First it climbed. Twelve percent in nineteen eighty. Fourteen in eighty one. Then inflation came down, and people expected less of it. By nineteen eighty six, the rate was six percent. First up, then down.",
        "So both experts are right. The first one, about the early years. The second one, about the long run. Now you can say which effect you are looking at. Just ask how long the change has been going on.",
    ]

    def construct(self):
        self.begin()
        R = [2, .5, .5, 1, 1.5, 2, 2, 2, 2]; PE = [2 + .5 * min(t, 6) for t in range(9)]; N = [a + b for a, b in zip(R, PE)]
        assert N[:7] == [4, 3, 3.5, 4.5, 5.5, 6.5, 7]

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        g = Liquidity.panel(T("money growth", 30, SOFT), T("3 points higher, for good", 34, INK), INK, 0, 0.9, w=6.6)
        x1 = Liquidity.panel(T("expert 1", 30, SOFT), T("rates will fall", 36, SUP), SUP, -3.4, -1.7, w=4.8); x2 = Liquidity.panel(T("expert 2", 30, SOFT), T("rates will rise", 36, DEM), DEM, 3.4, -1.7, w=4.8)
        self.until("faster", offset=-0.3); self.play(FadeIn(g), run_time=0.3); self.until("Three", offset=-0.1); self.point(g[1][1])
        self.until("One", offset=-0.1); self.play(FadeIn(x1), run_time=0.3); self.until("fall", offset=-0.4); self.point(x1[1][1]); self.until("Another", offset=-0.1); self.play(FadeIn(x2), run_time=0.3); self.until("rise", offset=-0.4); self.point(x2[1][1])
        self.hold()

        # ---- 2. parts ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        tx = Axes(x_range=[0, 8, 1], y_range=[0, 8, 1], x_length=7.0, y_length=4.2, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(tx, -2.6, -0.75)
        tl = VGroup(*[T(str(t), 24, SOFT).next_to(tx.c2p(t, 0), DOWN, buff=0.14) for t in (0, 2, 4, 6, 8)], *[T(f"{v}%", 24, SOFT).next_to(tx.c2p(0, v), LEFT, buff=0.16) for v in (2, 4, 6)]); yt = T("years since the change", 24, SOFT).next_to(tx.c2p(4, 0), DOWN, buff=0.5)
        old = DashedLine(tx.c2p(0, 4), tx.c2p(8, 4), color=SOFT, stroke_width=2)
        pth = lambda v, c, a=0, b=9, w=6: VMobject(color=c, stroke_width=w).set_points_as_corners([tx.c2p(t, v[t]) for t in range(a, b)])
        F = M("i", "=", "r", "+", "\\pi^e", size=52); F[0].set_color(IR); F[2].set_color(SUP); F[4].set_color(DEM); at(F, 4.2, 1.5)
        w_ = VGroup(T("i: nominal rate", 26, IR), T("r: real rate", 26, SUP), T("πᵉ: expected inflation", 26, DEM)).arrange(DOWN, buff=0.14, aligned_edge=LEFT); at(w_, 4.2, 0.4)
        self.until("nominal"); self.play(FadeIn(F[0]), FadeIn(w_[0]), run_time=0.2); self.point(F[0]); self.until("real"); self.play(FadeIn(F[1:3]), FadeIn(w_[1]), run_time=0.2); self.point(F[2])
        self.until("expected"); self.play(FadeIn(F[3:]), FadeIn(w_[2]), run_time=0.2); self.point(F[4]); self.until("Fisher", offset=-0.2); self.point(F)
        line = lambda txt, y: at(M(*txt, size=42), 4.2, y)
        k0, k1, k6 = line(("\\text{start: }", "2 + 2 =", "4"), -0.8), line(("\\text{year 1: }", "0.5 + 2.5 =", "3"), -1.55), line(("\\text{year 6: }", "2 + 5 =", "7"), -2.3)
        p0 = Dot(tx.c2p(0, 2), color=SUP, radius=0.1); p1 = Dot(tx.c2p(0, 4), color=IR, radius=0.11)
        self.until("Before", offset=-0.1); self.play(FadeIn(tx), FadeIn(tl), FadeIn(yt), run_time=0.3); self.until("two", 2, offset=-0.1); self.play(FadeIn(p0), FadeIn(k0[:2]), run_time=0.2); self.point(k0[1], inputs=(p0,)); self.until("four", offset=-0.2); self.play(FadeIn(p1), FadeIn(old), FadeIn(k0[2]), run_time=0.2); self.point(k0[2], inputs=(k0[1], p1))
        self.hold()

        # ---- 3. year 1, pause ----
        self.play(*self.step(3), run_time=0.4); self.unpoint(run_time=0.1)
        end = lambda v, t, c: Dot(tx.c2p(t, v[t]), color=c, radius=0.1)
        r1, e1, n1 = end(R, 1, SUP), end(PE, 1, DEM), end(N, 1, IR)
        self.until("pushes"); self.play(Create(pth(R, SUP, 0, 2)), run_time=0.7); self.until("zero", offset=-0.1); self.play(FadeIn(r1), run_time=0.1); self.point(r1)
        self.until("crept", offset=-0.2); self.play(Create(pth(PE, DEM, 0, 2)), run_time=0.5); self.play(FadeIn(e1), run_time=0.1); self.point(e1)
        self.until("Together", offset=-0.1); self.play(FadeIn(k1[:2]), run_time=0.15); self.until("three", offset=-0.2); self.play(FadeIn(k1[2]), run_time=0.15); self.point(k1[2], inputs=(k1[1], r1, e1))
        self.until("dropped"); self.play(Create(pth(N, IR, 0, 2, 8)), FadeIn(n1), run_time=0.5); self.point(n1, inputs=(p1,))
        w1 = T("liquidity", 26, WARM).move_to(tx.c2p(1.15, 4.75)); self.until("liquidity"); self.play(FadeIn(w1), run_time=0.15); self.point(w1)
        q = T("?", 48, WARM).move_to(tx.c2p(4.6, 5.0)); self.until("after", offset=-0.1); self.unpoint(run_time=0.1); self.play(FadeIn(q), run_time=0.15); self.point(q)
        self.hold(-0.3); self.countdown(3, where=tx.c2p(6.4, 6.2))

        # ---- 4. later ----
        self.play(*self.step(4), FadeOut(q), FadeOut(self.ptr), run_time=0.4); self.ptr = None
        self.until("climbs", offset=-0.6); self.play(Create(pth(R, SUP, 1)), run_time=1.2); r6 = end(R, 6, SUP); self.play(FadeIn(r6), run_time=0.1); self.point(r6)
        self.until("used", offset=-0.2); self.play(Create(pth(PE, DEM, 1)), run_time=1.2); e6 = end(PE, 6, DEM); self.until("five", offset=-0.2); self.play(FadeIn(e6), run_time=0.1); self.point(e6)
        self.until("Two", 2, offset=-0.1); self.play(FadeIn(k6[:2]), run_time=0.15); self.point(k6[1], inputs=(r6, e6)); self.until("seven", offset=-0.2); self.play(FadeIn(k6[2]), run_time=0.15); self.point(k6[2], inputs=(k6[1],))
        self.until("ends", offset=-0.7); self.unpoint(run_time=0.1); self.play(Create(pth(N, IR, 1, 9, 8)), run_time=0.9)
        up = DoubleArrow(tx.c2p(7.4, 4), tx.c2p(7.4, 7), color=WARM, buff=0.05, stroke_width=5, max_tip_length_to_length_ratio=0.15); ul = T("+3", 30, WARM).next_to(up, LEFT, buff=0.1).shift(DOWN * 0.25 + RIGHT * 0.02)
        ul.move_to(tx.c2p(6.85, 6.2)); self.until("above", offset=-0.2); self.play(FadeIn(up), FadeIn(ul), run_time=0.2); self.point(ul)
        w2 = T("Fisher effect", 26, WARM).move_to(tx.c2p(3.2, 6.8)); self.until("Fisher"); self.play(FadeIn(w2), run_time=0.15); self.point(w2)
        self.hold()

        # ---- 5. Volcker ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        vx = Axes(x_range=[1979, 1987, 1], y_range=[4, 16, 2], x_length=8.2, y_length=4.2, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(vx, -1.8, -0.75)
        vl = VGroup(*[T(str(t), 24, SOFT).next_to(vx.c2p(t, 4), DOWN, buff=0.14) for t in (1980, 1982, 1984, 1986)], *[T(f"{v}%", 24, SOFT).next_to(vx.c2p(1979, v), LEFT, buff=0.16) for v in (6, 10, 14)])
        P = [(1979.75, 10, "10%", RIGHT), (1980.5, 12, "12%", LEFT), (1981.5, 14, "14%", UP), (1986.5, 6, "6%", UP)]
        D = [Dot(vx.c2p(a, b), color=IR, radius=0.12) for a, b, *_ in P]; LB = [T(t, 30, IR).next_to(d, d_, buff=0.16) for d, (_, _, t, d_) in zip(D, P)]
        seg = lambda a, b: DashedLine(D[a].get_center(), D[b].get_center(), color=IR, stroke_width=4)
        vt = at(VGroup(T("rate on three-month", 24, SOFT), T("US Treasury bills", 24, SOFT), T("Mankiw, ch. 11, p. 320", 22, SOFT)).arrange(DOWN, buff=0.12), 5.0, 1.2)
        self.until("nineteen", offset=-0.2); self.play(FadeIn(vx), FadeIn(vl), run_time=0.3); tm = at(T("tight money", 30, WARM), 5.0, 0.0); self.until("tight", offset=-0.1); self.play(FadeIn(tm), run_time=0.2); self.point(tm)
        self.until("Treasury", offset=-0.1); self.play(FadeIn(vt), run_time=0.2); self.until("ten", offset=-0.2); self.play(FadeIn(D[0]), FadeIn(LB[0]), run_time=0.15); self.point(LB[0], inputs=(D[0],))
        self.until("Twelve"); self.play(Create(seg(0, 1)), FadeIn(D[1]), FadeIn(LB[1]), run_time=0.25); self.point(LB[1], inputs=(D[1],)); self.until("Fourteen"); self.play(Create(seg(1, 2)), FadeIn(D[2]), FadeIn(LB[2]), run_time=0.25); self.point(LB[2], inputs=(D[2],))
        l1 = at(T("up: liquidity", 28, SUP), 5.0, -1.0); l2 = at(T("down: Fisher", 28, DEM), 5.0, -1.7)
        self.until("Then", offset=-0.1); self.unpoint(run_time=0.1); self.play(Create(seg(2, 3)), run_time=1.0); self.until("six", 2, offset=-0.2); self.play(FadeIn(D[3]), FadeIn(LB[3]), run_time=0.15); self.point(LB[3], inputs=(D[3],))
        self.until("First", 2, offset=-0.1); self.play(FadeIn(l1), run_time=0.15); self.point(l1); self.until("down", 2, offset=-0.1); self.play(FadeIn(l2), run_time=0.15); self.point(l2)
        self.hold()

        # ---- 6. payoff ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        x1 = Liquidity.panel(T("the early years", 30, SOFT), T("lower: liquidity effect", 34, SUP), SUP, -3.4, 0.6, w=5.8); x2 = Liquidity.panel(T("the long run", 30, SOFT), T("higher: Fisher effect", 34, DEM), DEM, 3.4, 0.6, w=5.8)
        self.until("first", offset=-0.2); self.play(FadeIn(x1), run_time=0.2); self.until("early", offset=-0.1); self.point(x1[1]); self.until("second", offset=-0.2); self.play(FadeIn(x2), run_time=0.2); self.until("long", offset=-0.1); self.point(x2[1])
        a = at(T("Now you can say which effect you are looking at.", 32, OK), 0, -1.4); self.until("Now"); self.unpoint(run_time=0.1); self.play(FadeIn(a), run_time=0.3)
        b = at(T("Ask: how long has the change been going on?", 30, ACCENT), 0, -2.4); self.until("Just"); self.play(FadeIn(b), run_time=0.3)
        self.hold(0.8)


NEWS = "#fbbf24"


class PricePuzzle(Lesson):
    """C4 (note §4, lab lesson 3 Watch screen, lecture 1.7 clip 4). News z, policy shock e: i = z + e, next quarter p = z − 0.5i.
    z 2,2,−2,−2; e 1,−1,1,−1 → i 3,1,−1,−3; p .5,1.5,−1.5,−.5: slope 6/20 = +0.3; z on i 16/20 = 0.8; with z −0.5; noisy index +0.17.
    Cost channel: −0.5 + 0.8 = +0.3. All illustrative except the findings (Sims 1992, Eichenbaum 1992, Barth and Ramey 2002)."""
    TITLE = "Higher rates, higher prices?"
    REF = "1.7 c4"
    STEPS = [
        "Puzzle: the bank raises its rate, and prices go up.",
        "A drought today is news about prices tomorrow.",
        "The bank answers the news, and adds a shock of its own.",
        "Four quarters without the news: a plus sign.",
        "Pause: what do the two dots on the right have in common?",
        "Hold the news fixed, and the truth appears.",
        "The rate gets the blame for the news.",
        "First solution: give the VAR the news.",
        "A noisy index: the puzzle gets smaller, but it stays.",
        "Second explanation: interest is a cost.",
        "Two stories, one number. How to tell them apart?",
        "Ask what the bank knew.",
    ]
    SAY = [
        "A central bank wants lower prices. So it surprises everybody with a higher interest rate. Now look at what small VARs find, in five different countries. Output falls, as it should. But prices go up. Do higher rates make things more expensive? Or is the VAR missing something?",
        "Start with a drought. Today, the price of wheat jumps. A few weeks later, the baker pays more for flour. And a few months later, bread gets more expensive. So the wheat price is news about tomorrow. The central bank reads that news. And it raises its rate before the bread price moves.",
        "Let's put numbers on it. Call the news z. The bank answers it, one for one, and adds a shock of its own. That last part is the policy shock. A quarter later, prices go up by the news, minus half of the rate. So in this economy, the rate does its job. One point more, and prices are half a percent lower.",
        "Here are four quarters. In quarter A, the news is two, and the bank adds one. So the rate is three. And prices are two, minus one point five. That's zero point five. The others work the same way. But the researcher can't see the news. She has only the rate, and prices. Multiply the two, and add up. That's six. Square the rate, and add up. That's twenty. Six over twenty is plus zero point three. A higher rate, higher prices. There's the puzzle.",
        "But we know the truth. It's minus zero point five. So how can she get a plus? Here are the four quarters as dots. Her line goes up. Now look at the two dots on the right, A and B. What do they have in common? Think for three seconds.",
        "They have the same news. It's two in both. So compare only those two. From B to A, the rate goes up by two. And prices go down by one. That's minus zero point five for each point. C and D share their news as well, and they say the same. Hold the news fixed, and the truth is right there.",
        "So where does the plus come from? High rates and bad news come together, because the bank makes them come together. Multiply the rate and the news, and add up. That's sixteen. Over twenty, that's zero point eight. So each point of the rate brings that much news along. The news pushes prices up by zero point eight. The rate pulls them down by zero point five. Together, plus zero point three. The rate gets the blame. It's like umbrellas. When you see many, it rains more. But they don't make the rain.",
        "So give the VAR the news. Add a price that moves at once, like the price of commodities. Suppose it showed the news exactly. Then the regression compares quarters with the same news. A with B, and C with D. And the rate's number is minus zero point five. The puzzle is gone.",
        "But commodity prices have a life of their own. Say the index reads two too high half of the time, and two too low the other half. In A and B, the news is two. But the index says four, or zero. Now take all eight quarters, and add up the products and the squares. Put these sums into the formula for two regressors. The rate's number is plus zero point one seven. Smaller than before, but not gone. It's much the same with real data. Without commodity prices and an exchange rate, prices rise in all five countries. With them, the puzzle gets smaller. But in some countries, it's still there.",
        "Now a very different idea. What if the VAR is right? A firm pays its workers today, and sells later. In between, it needs credit. So interest is a cost, just like flour. Now raise the rate by one point. People buy less, and that takes zero point five off prices. But credit costs more, and that adds zero point eight. Together, plus zero point three. Prices really go up. This is the cost channel.",
        "Two stories, and the same number. In the first one, the VAR is wrong. In the second one, it's right. How can you tell them apart? Give the VAR better news. If news was missing, the number turns to minus zero point five. If it's the cost channel, the number stays. In real data, it shrinks, but not always to zero. So both may be at work.",
        "So why do prices seem to rise after a higher rate? Maybe the bank saw inflation coming, and the VAR didn't. Or maybe credit is a cost. Now you can read a price puzzle. Ask what the bank knew, and the VAR did not. Next, what else can go wrong when you estimate a VAR?",
    ]

    def construct(self):
        self.begin()
        panel = Liquidity.panel
        Z, E_ = [2, 2, -2, -2], [1, -1, 1, -1]
        I_ = [a + b for a, b in zip(Z, E_)]; P_ = [a - .5 * b for a, b in zip(Z, I_)]
        assert I_ == [3, 1, -1, -3] and P_ == [.5, 1.5, -1.5, -.5] and sum(a * b for a, b in zip(I_, P_)) == 6 and sum(a * a for a in I_) == 20
        assert sum(a * b for a, b in zip(I_, Z)) == 16 and round(256 / 1536, 2) == .17
        sh = lambda *c: [m.animate.set_opacity(1) for m in c]
        n_ = lambda v: f"{v:g}"

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        r0 = panel(T("interest rate", 30, SOFT), T("surprise: up", 42, IR), IR, 0, 1.0)
        y0 = panel(T("output", 30, SOFT), T("falls", 42, OK), OK, -3.4, -1.45, h=1.8); p0 = panel(T("prices", 30, SOFT), T("go UP", 42, WARM), WARM, 3.4, -1.45, h=1.8)
        a1, a2 = Arrow(r0.get_bottom(), y0.get_top(), color=SOFT, buff=0.12), Arrow(r0.get_bottom(), p0.get_top(), color=SOFT, buff=0.12)
        sr = at(T("Sims (1992): France, Germany, Japan, UK, US", 24, SOFT), 0, -3.05)
        self.until("surprises"); self.play(FadeIn(r0), run_time=0.3); self.point(r0[1][1])
        self.until("five", offset=-0.2); self.play(FadeIn(sr), run_time=0.2)
        self.until("Output"); self.play(FadeIn(y0), GrowArrow(a1), run_time=0.3); self.point(y0[1][1]); self.until("prices", 2, offset=-0.2); self.play(FadeIn(p0), GrowArrow(a2), run_time=0.3); self.point(p0[1][1])
        self.hold()

        # ---- 2. drought ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        W = [panel(T(t, 28, SOFT), T(b, 34, c), c, x, 0.55, w=3.7, h=1.7) for t, b, c, x in (("today", "wheat price up", NEWS, -4.6), ("weeks later", "flour costs more", INK, 0), ("months later", "bread price up", DEM, 4.6))]
        ar = [Arrow(W[j].get_right(), W[j + 1].get_left(), color=SOFT, buff=0.08) for j in (0, 1)]
        self.until("Today", offset=-0.1); self.play(FadeIn(W[0]), run_time=0.2); self.point(W[0][1][1])
        self.until("weeks", offset=-0.2); self.play(FadeIn(W[1]), GrowArrow(ar[0]), run_time=0.25); self.point(W[1][1][1])
        self.until("months", offset=-0.2); self.play(FadeIn(W[2]), GrowArrow(ar[1]), run_time=0.25); self.point(W[2][1][1])
        nw = T("news about tomorrow", 30, NEWS).next_to(W[0], DOWN, buff=0.4); self.until("news", offset=-0.2); self.play(FadeIn(nw), run_time=0.2); self.point(nw, inputs=(W[0][1][1],))
        cb = panel(T("central bank", 28, SOFT), T("raises its rate now", 32, IR), IR, 0, -2.2, w=4.6, h=1.5); ca = Arrow(nw.get_bottom(), cb.get_left(), color=SOFT, buff=0.12)
        self.until("central"); self.play(FadeIn(cb[0]), FadeIn(cb[1][0]), GrowArrow(ca), run_time=0.3); self.until("raises", offset=-0.2); self.play(FadeIn(cb[1][1]), run_time=0.2); self.point(cb[1][1])
        self.hold()

        # ---- 3. equations ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        b1 = M("\\text{the bank:}\\quad", "i", "=", "z", "+", "e", size=50); b2 = M("\\text{prices, a quarter later:}\\quad", "p", "=", "z", "-", "0.5\\,i", size=50)
        for b in (b1, b2): b[1].set_color(IR if b is b1 else DEM); b[3].set_color(NEWS)
        b1[5].set_color(SUP); b2[5].set_color(IR)
        G = VGroup(b1, b2).arrange(DOWN, buff=0.5, aligned_edge=LEFT); at(G, 0, 0.75)
        kn = VGroup(T("z: news about coming prices, %", 26, NEWS), T("e: the policy shock", 26, SUP), T("i: rate, points from normal", 26, IR), T("p: prices, % from normal", 26, DEM)).arrange_in_grid(2, 2, buff=(1.2, 0.25), col_alignments="ll"); at(kn, 0, -1.35)
        self.until("z", offset=-0.2); self.play(FadeIn(b1[:4]), FadeIn(kn[0]), FadeIn(kn[2]), run_time=0.25); self.point(b1[3]); self.until("adds", offset=-0.1); self.play(FadeIn(b1[4:]), FadeIn(kn[1]), run_time=0.2); self.point(b1[5])
        self.until("policy"); self.point(kn[1], inputs=(b1[5],))
        self.until("prices"); self.play(FadeIn(b2[:4]), FadeIn(kn[3]), run_time=0.2); self.point(b2[3]); self.until("minus"); self.play(FadeIn(b2[4:]), run_time=0.2); self.point(b2[4:])
        tr = at(T("true effect: one point more, prices 0.5% lower", 32, OK), 0, -2.75); self.until("One", 3, offset=-0.1); self.play(FadeIn(tr), run_time=0.2); self.point(tr, inputs=(b2[4:],))
        self.hold()

        # ---- 4. four quarters ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        rows = [["", "z", "e", "i", "p", "i \\times p", "i^2"]] + [[f"\\text{{{q}}}"] + [n_(v) for v in (a, b, c, d, c * d, c * c)] for q, a, b, c, d in zip("ABCD", Z, E_, I_, P_)] + [["\\text{sum}", "", "", "0", "0", "6", "20"]]
        ft = Table(rows, widths=[1.2, 1.3, 1.3, 1.3, 1.5, 1.9, 1.5], row_h=0.62, size=38, head_size=36); at(ft, 0, 0.2); C = ft.cells
        for r in range(6):
            for c in range(7): C[r][c].set_opacity(0)
        for r in range(1, 5): C[r][1].set_color(NEWS); C[r][2].set_color(SUP)
        col = lambda c, rs=range(5): [C[r][c].animate.set_opacity(1) for r in rs]
        rc = VGroup(M("i = z + e", size=40, color=IR), M("p = z - 0.5\\,i", size=40, color=DEM)).arrange(RIGHT, buff=1.4); at(rc, 0, -2.6)
        self.play(FadeIn(rc), FadeIn(ft.rule), *sh(*[C[0][c] for c in range(5)]), run_time=0.3)
        self.until("news", offset=-0.2); self.play(*sh(C[1][0], C[1][1]), run_time=0.15); self.point(C[1][1]); self.until("adds"); self.play(*sh(C[1][2]), run_time=0.15); self.point(C[1][2])
        self.until("three", offset=-0.2); self.play(*sh(C[1][3]), run_time=0.15); self.point(C[1][3], inputs=(C[1][1], C[1][2]))
        w5 = M("2 - 0.5 \\times 3 = 2 - 1.5", size=40, color=DEM).move_to(rc[1]).shift(RIGHT * 0.6); self.until("minus", offset=-0.5); self.play(FadeOut(rc[1]), FadeIn(w5), run_time=0.2); self.point(w5, inputs=(C[1][1], C[1][3]))
        self.until("zero", offset=-0.2); self.play(*sh(C[1][4]), run_time=0.15); self.point(C[1][4], inputs=(w5,))
        self.until("others"); self.unpoint(run_time=0.1); self.play(*[m for c in range(5) for m in col(c, (2, 3, 4))], FadeOut(w5), FadeIn(rc[1]), run_time=0.3)
        hid = T("hidden", 24, SOFT).next_to(VGroup(C[4][1], C[4][2]), DOWN, buff=0.28); self.until("see", offset=-0.2); self.play(*[C[r][c].animate.set_opacity(0.3) for r in range(5) for c in (1, 2)], FadeIn(hid), run_time=0.3); self.point(hid)
        self.until("only"); self.point(VGroup(*[C[r][c] for r in range(5) for c in (3, 4)]))
        self.until("Multiply"); self.play(*col(5), run_time=0.3); self.point(ft.column(5, range(1, 5)), inputs=(ft.column(3, range(1, 5)), ft.column(4, range(1, 5))))
        self.until("six", offset=-0.2); self.play(FadeOut(hid), *sh(C[5][0], C[5][5]), run_time=0.15); self.point(C[5][5], inputs=(ft.column(5, range(1, 5)),))
        self.until("Square"); self.play(*col(6), run_time=0.3); self.point(ft.column(6, range(1, 5)), inputs=(ft.column(3, range(1, 5)),))
        self.until("twenty", offset=-0.2); self.play(*sh(C[5][6]), run_time=0.15); self.point(C[5][6], inputs=(ft.column(6, range(1, 5)),))
        z1 = M("\\text{slope of } p \\text{ on } i", "=", "{6", "\\over", "20}", "=", "+0.3", size=46); at(z1, 0, -2.6)
        self.until("Six", 2, offset=-0.1); self.play(FadeOut(rc), FadeIn(z1[:5]), run_time=0.2); self.point(z1[2:5], inputs=(C[5][5], C[5][6])); self.until("plus", offset=-0.1); self.play(FadeIn(z1[5:]), run_time=0.15); self.point(z1[6], inputs=(z1[2:5],))
        self.hold()

        # ---- 5. dots, pause ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        px = Axes(x_range=[-4, 4, 1], y_range=[-2.5, 2.5, 1], x_length=7.4, y_length=4.5, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(px, -2.5, -0.9)
        lx = T("rate i", 24, SOFT).next_to(px.c2p(4, 0), DOWN, buff=0.12).shift(LEFT * 0.3); ly = T("prices p", 24, SOFT).next_to(px.c2p(0, 2.5), LEFT, buff=0.12)
        D = [Dot(px.c2p(a, b), color=INK, radius=0.13) for a, b in zip(I_, P_)]
        LB = [T(f"{q} ({n_(a)}, {n_(b)})".replace("-", "−"), 24, INK).next_to(d, d_, buff=0.14) for q, a, b, d, d_ in zip("ABCD", I_, P_, D, (RIGHT, UP, DOWN, LEFT))]
        LB[3].move_to(px.c2p(-2.95, 0.34))  # above the axis: left of D it runs off the screen
        tt = at(VGroup(T("the truth", 26, SOFT), T("−0.5", 38, OK)).arrange(DOWN, buff=0.15), 4.4, 1.3); th = at(VGroup(T("her regression", 26, SOFT), T("+0.3", 38, WARM)).arrange(DOWN, buff=0.15), 4.4, 0.0)
        self.until("minus", offset=-0.3); self.play(FadeIn(tt), run_time=0.2); self.point(tt[1]); self.until("plus", offset=-0.4); self.play(FadeIn(th), run_time=0.2); self.point(th[1])
        self.until("dots", offset=-0.8); self.unpoint(run_time=0.1); self.play(FadeIn(px), FadeIn(lx), FadeIn(ly), *[FadeIn(d) for d in D], *[FadeIn(l) for l in LB], run_time=0.3)
        up = Line(px.c2p(-4, -1.2), px.c2p(4, 1.2), color=WARM, stroke_width=6).set_z_index(-1); self.until("line", offset=-0.1); self.play(Create(up), run_time=0.5)
        self.until("right", offset=-0.3); self.point(VGroup(D[0], D[1], LB[0], LB[1]))
        self.hold(-0.3); self.countdown(3, where=np.array([4.4, -1.9, 0]))

        # ---- 6. hold the news fixed ----
        self.play(*self.step(6), FadeOut(self.ptr), up.animate.set_stroke(opacity=0.25), run_time=0.4); self.ptr = None
        nA = T("news z = 2", 26, NEWS).move_to(px.c2p(3.3, 1.75)); nC = T("news z = −2", 26, NEWS).move_to(px.c2p(-3.25, -1.9))
        self.until("news", offset=-0.2); self.play(FadeIn(nA), D[0].animate.set_color(NEWS), D[1].animate.set_color(NEWS), run_time=0.2); self.point(nA, inputs=(D[0], D[1]))
        lab = Line(px.c2p(1, 1.5), px.c2p(3, .5), color=OK, stroke_width=7).set_z_index(-1); lcd = Line(px.c2p(-3, -.5), px.c2p(-1, -1.5), color=OK, stroke_width=7).set_z_index(-1)
        s1 = at(T("B → A: rate 1 → 3: +2", 26, IR), 4.5, -1.1); s2 = at(T("prices 1.5 → 0.5: −1", 26, DEM), 4.5, -1.65); s3 = at(T("−1 / 2 = −0.5", 36, OK), 4.5, -2.4)
        self.until("From"); self.unpoint(run_time=0.1); self.play(Create(lab), run_time=0.4); self.until("rate", offset=-0.1); self.play(FadeIn(s1), run_time=0.15); self.point(s1); self.until("prices", offset=-0.1); self.play(FadeIn(s2), run_time=0.15); self.point(s2)
        self.until("minus", offset=-0.1); self.play(FadeIn(s3), run_time=0.15); self.point(s3, inputs=(s1, s2))
        self.until("C", offset=-0.1); self.unpoint(run_time=0.1); self.play(FadeIn(nC), D[2].animate.set_color(NEWS), D[3].animate.set_color(NEWS), run_time=0.2); self.point(nC, inputs=(D[2], D[3])); self.until("same", 2, offset=-0.5); self.unpoint(run_time=0.1); self.play(Create(lcd), run_time=0.4)
        self.until("truth", offset=-0.2); self.point(tt[1], inputs=(s3,))
        self.hold()

        # ---- 7. blame ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        rw = [["", "i", "z", "i \\times z", "i^2"]] + [[f"\\text{{{q}}}"] + [n_(v) for v in (c, a, a * c, c * c)] for q, a, c in zip("ABCD", Z, I_)] + [["\\text{sum}", "0", "0", "16", "20"]]
        t7 = Table(rw, widths=[1.1, 1.0, 1.0, 1.5, 1.1], row_h=0.6, size=36, head_size=34); at(t7, -3.9, 0.35); K = t7.cells
        for r in range(6): K[r][3].set_opacity(0)
        for r in range(1, 5): K[r][2].set_color(NEWS)
        for m in K[5]: m.set_opacity(0)
        self.until("High", offset=-0.2); self.play(FadeIn(t7), run_time=0.3); 
        for r in range(6): self.add(K[r][3])
        self.until("together", offset=-0.2); self.point(VGroup(*[K[r][c] for r in range(5) for c in (1, 2)]))
        self.until("Multiply"); self.play(*[K[r][3].animate.set_opacity(1) for r in range(5)], run_time=0.2); self.point(t7.column(3, range(1, 5)), inputs=(t7.column(1, range(1, 5)), t7.column(2, range(1, 5))))
        self.until("sixteen", offset=-0.2); self.play(*sh(K[5][0], K[5][3]), run_time=0.15); self.point(K[5][3], inputs=(t7.column(3, range(1, 5)),))
        ql = M("\\text{slope of } z \\text{ on } i =", size=42, color=NEWS); q8 = M("{16", "\\over", "20}", "=", "0.8", size=46, color=NEWS); VGroup(ql, q8).arrange(RIGHT, buff=0.2); at(VGroup(ql, q8), -3.9, -2.5); self.until("twenty", offset=-0.2); self.play(*sh(K[5][4]), FadeIn(ql), FadeIn(q8[:3]), run_time=0.15); self.point(q8[:3], inputs=(K[5][3], K[5][4])); self.until("eight", offset=-0.4); self.play(FadeIn(q8[3:]), run_time=0.15); self.point(q8[4], inputs=(q8[:3],))
        g1 = T("one point more on the rate:", 28, SOFT); g2 = M("\\text{news:}\\ ", "+0.8", size=46, color=NEWS); g3 = M("\\text{rate:}\\ ", "-0.5", size=46, color=OK); g4 = M("\\text{together:}\\ ", "+0.3", size=52, color=WARM)
        for m, y in ((g1, 1.35), (g2, 0.6), (g3, -0.1), (g4, -0.95)): at(m, 3.3, y)
        self.until("news", 3, offset=-0.2); self.play(FadeIn(g1), FadeIn(g2), run_time=0.2); self.until("up", 2, offset=-0.1); self.point(g2[1], inputs=(q8[4],)); self.until("pulls", offset=-0.1); self.play(FadeIn(g3), run_time=0.15); self.point(g3[1])
        self.until("Together", 3, offset=-0.1); self.play(FadeIn(g4), run_time=0.15); self.point(g4[1], inputs=(g2[1], g3[1]))
        um = at(VGroup(T("many umbrellas, more rain", 28), T("umbrellas do not make rain", 28, SOFT)).arrange(DOWN, buff=0.18), 3.3, -2.35); self.until("umbrellas", offset=-0.1); self.unpoint(run_time=0.1); self.play(FadeIn(um[0]), run_time=0.2); self.point(um[0]); self.until("don't", offset=-0.1); self.play(FadeIn(um[1]), run_time=0.2); self.point(um[1])
        self.hold()

        # ---- 8. add the news ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        v1 = panel(T("small VAR", 28, SOFT), T("prices, output, money, rate", 28), SOFT, -3.4, 0.9, w=5.6, h=1.5); v2 = panel(T("add", 28, SOFT), T("commodity prices", 34, NEWS), NEWS, 3.4, 0.9, w=4.6, h=1.5); pl = T("+", 48).move_to((v1.get_right() + v2.get_left()) / 2)
        self.play(FadeIn(v1), run_time=0.3); self.until("Add", offset=-0.1); self.play(FadeIn(v2), FadeIn(pl), run_time=0.2); self.until("commodities", offset=-0.3); self.point(v2[1][1])
        cp = Table([["\\text{compare}", "\\text{news } z", "\\text{rate } i", "\\text{prices } p", "\\text{per point}"], ["B \\to A", "\\text{both } 2", "1 \\to 3", "1.5 \\to 0.5", "-1/2 = -0.5"], ["D \\to C", "\\text{both } {-2}", "-3 \\to -1", "-0.5 \\to -1.5", "-1/2 = -0.5"]], widths=[2.0, 2.2, 2.3, 2.9, 3.0], row_h=0.75, size=38, head_size=34); at(cp, 0, -1.25); Q = cp.cells
        for i in (1, 2): cp.row(i).set_opacity(0); Q[i][1].set_color(NEWS)
        for i in (1, 2): cp.row(i).set_opacity(0)
        self.until("compares", offset=-0.1); self.play(FadeIn(VGroup(*Q[0], cp.rule)), run_time=0.2); self.until("same", offset=-0.1); self.point(Q[0][1])
        self.until("A", 2, offset=-0.2); self.play(*sh(*Q[1]), run_time=0.2); self.point(Q[1][4], inputs=(Q[1][2], Q[1][3])); self.until("C", offset=-0.2); self.play(*sh(*Q[2]), run_time=0.2); self.point(Q[2][4], inputs=(Q[2][2], Q[2][3]))
        rs = at(M("\\text{with the news in the VAR:}\\ ", "-0.5", size=46, color=OK), 0, -2.95); self.until("minus", offset=-0.5); self.play(FadeIn(rs), run_time=0.2); self.point(rs[1], inputs=(Q[1][4], Q[2][4]))
        self.hold()

        # ---- 9. noisy index ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        nt = Table([["", "\\text{news}", "\\text{index, } {+2}", "\\text{index, } {-2}"], ["A, B", "2", "4", "0"], ["C, D", "-2", "0", "-4"]], widths=[1.4, 1.5, 2.2, 2.2], row_h=0.8, size=42, head_size=34); at(nt, -3.2, 0.7); N = nt.cells
        for i in (1, 2): N[i][1].set_color(NEWS)
        for i in (1, 2): nt.row(i).set_opacity(0)
        hi, lo = VGroup(N[0][2]), VGroup(N[0][3])
        self.until("Say"); self.play(FadeIn(VGroup(*N[0], nt.rule)), run_time=0.2); self.until("high", offset=-0.2); self.point(hi); self.until("low", offset=-0.2); self.point(lo)
        self.until("news", offset=-0.2); self.play(*sh(N[1][0], N[1][1]), run_time=0.15); self.point(N[1][1]); self.until("four", offset=-0.2); self.play(*sh(N[1][2]), run_time=0.15); self.point(N[1][2], inputs=(N[1][1],)); self.until("zero", offset=-0.2); self.play(*sh(N[1][3], *N[2]), run_time=0.15); self.point(N[1][3], inputs=(N[1][1],))
        rr = Table([["\\text{in the VAR}", "\\text{rate's number}"], ["\\text{no news}", "+0.3"], ["\\text{noisy index}", "+0.17"], ["\\text{the news itself}", "-0.5"]], widths=[2.9, 2.6], row_h=0.75, size=42, head_size=34); at(rr, 3.8, 0.75); U = rr.cells
        rr.row(2).set_opacity(0); U[3][1].set_color(OK); U[1][1].set_color(WARM)
        sl = at(T("sums over eight quarters (A to D, each with +2 and −2), c = index:", 24, SOFT), 0, -1.3)
        sm = at(M("i \\times p: 12 \\qquad c^2: 64 \\qquad c \\times p: 16 \\qquad i \\times c: 32 \\qquad i^2: 40", size=38), 0, -1.85)
        self.until("Now", offset=-0.1); self.unpoint(run_time=0.1); self.play(*[N[i][j].animate.set_color(INK) for i in (1, 2) for j in (2, 3)], FadeIn(sl), run_time=0.2); self.until("add", offset=-0.2); self.play(FadeIn(sm), run_time=0.2); self.point(sm)
        fm = M("{12 \\times 64 - 16 \\times 32", "\\over", "40 \\times 64 - 32^2}", "=", "{256", "\\over", "1536}", "=", "+0.17", size=42); at(fm, 0, -2.75)
        self.until("formula", offset=-0.3); self.play(FadeIn(fm[:3]), run_time=0.2); self.point(fm[:3], inputs=(sm,)); self.until("number", offset=-0.1); self.play(FadeIn(fm[3:7]), run_time=0.15)
        self.until("plus", offset=-0.3); self.play(FadeIn(fm[7:]), FadeIn(rr), *sh(*U[2]), run_time=0.2); self.point(U[2][1], inputs=(fm[8],)); self.until("Smaller", offset=-0.1); self.point(U[2][1], inputs=(U[1][1],))
        rd = at(T("real data (Sims), small VAR: prices rise in all five countries", 28), 0, -1.75); re = at(T("+ commodity prices, exchange rate: smaller, but in some it is still there", 28, WARM), 0, -2.45)
        self.until("real", offset=-0.3); self.unpoint(run_time=0.1); self.play(FadeOut(VGroup(sl, sm, fm)), run_time=0.2); self.until("Without", offset=-0.1); self.play(FadeIn(rd), run_time=0.2); self.point(rd); self.until("With", 2, offset=-0.1); self.play(FadeIn(re), run_time=0.2); self.point(re)
        self.hold()

        # ---- 10. cost channel ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        F_ = [panel(T(t, 28, SOFT), T(b, 32, c), c, x, 1.05, w=3.7, h=1.4) for t, b, c, x in (("today", "pays its workers", INK, -4.6), ("in between", "needs credit", IR, 0), ("later", "sells", INK, 4.6))]
        fa = [Arrow(F_[j].get_right(), F_[j + 1].get_left(), color=SOFT, buff=0.08) for j in (0, 1)]
        self.until("pays", offset=-0.2); self.play(FadeIn(F_[0]), run_time=0.2); self.point(F_[0][1][1]); self.until("sells", offset=-0.2); self.play(FadeIn(F_[2]), run_time=0.2); self.point(F_[2][1][1]); self.until("needs", offset=-0.2); self.play(FadeIn(F_[1]), *[GrowArrow(a) for a in fa], run_time=0.25); self.point(F_[1][1][1])
        ic = at(T("interest is a cost", 32, IR), 0, -0.1); self.until("cost", offset=-0.4); self.play(FadeIn(ic), run_time=0.2); self.point(ic)
        h0 = T("rate up by one point:", 28, SOFT); h1 = M("\\text{people buy less:}\\ ", "-0.5", size=44, color=OK); h2 = M("\\text{credit costs more:}\\ ", "+0.8", size=44, color=IR); h3 = M("\\text{prices:}\\ ", "+0.3", size=52, color=WARM)
        at(h0, -4.3, -1.1); at(h1, -3.4, -1.75); at(h2, -3.4, -2.45); at(h3, 0.9, -2.1)
        self.until("raise", offset=-0.1); self.play(FadeIn(h0), run_time=0.2); self.point(h0); self.until("People"); self.play(FadeIn(h1), run_time=0.2); self.until("takes", offset=-0.1); self.point(h1[1]); self.until("credit", 2, offset=-0.1); self.play(FadeIn(h2), run_time=0.2); self.until("adds", offset=-0.1); self.point(h2[1])
        self.until("Together"); self.play(FadeIn(h3), run_time=0.2); self.point(h3[1], inputs=(h1[1], h2[1]))
        cc = at(VGroup(T("the cost channel", 30, WARM), T("Barth and Ramey (2002)", 24, SOFT)).arrange(DOWN, buff=0.15), 4.75, -2.1); self.until("cost", 2, offset=-0.2); self.play(FadeIn(cc), run_time=0.2); self.point(cc[0])
        self.hold()

        # ---- 11. two stories ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        ts = Table([["", "\\text{missing news}", "\\text{cost channel}"], ["\\text{small VAR}", "+0.3", "+0.3"], ["\\text{the VAR is}", "\\text{wrong}", "\\text{right}"], ["\\text{with the news}", "-0.5", "+0.3"]], widths=[3.4, 3.6, 3.6], row_h=0.9, size=46, head_size=40); at(ts, 0, 0.1); V = ts.cells
        for i in (1, 2, 3): ts.row(i).set_opacity(0)
        self.play(FadeIn(VGroup(*V[0], ts.rule)), run_time=0.2); self.until("same", offset=-0.2); self.play(*sh(*V[1]), run_time=0.2); self.point(VGroup(V[1][1], V[1][2]))
        self.until("wrong", offset=-0.2); self.play(*sh(V[2][0], V[2][1]), run_time=0.15); self.point(V[2][1]); self.until("right", offset=-0.2); self.play(*sh(V[2][2]), run_time=0.15); self.point(V[2][2])
        self.until("better", offset=-0.2); self.play(*sh(V[3][0]), run_time=0.15); self.point(V[3][0]); self.until("minus", offset=-0.2); self.play(*sh(V[3][1]), run_time=0.15); self.point(V[3][1], inputs=(V[1][1],)); self.until("stays", offset=-0.2); self.play(*sh(V[3][2]), run_time=0.15); self.point(V[3][2], inputs=(V[1][2],))
        rl = at(T("real data: it shrinks, but not always to zero", 30), 0, -2.55); self.until("real", offset=-0.1); self.play(FadeIn(rl), run_time=0.2); self.point(rl)
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        s = panel(T("the bank saw inflation coming", 28), T("missing news", 36, NEWS), NEWS, -3.4, 0.7, w=5.8); p = panel(T("credit is a cost", 28), T("cost channel", 36, IR), IR, 3.4, 0.7, w=5.8)
        self.until("Maybe", offset=-0.1); self.play(FadeIn(s), run_time=0.2); self.point(s[1][1]); self.until("maybe", 2, offset=-0.1); self.play(FadeIn(p), run_time=0.2); self.point(p[1][1])
        p1 = at(T("Now you can read a price puzzle: what did the bank know?", 32, OK), 0, -1.4); self.until("Now"); self.unpoint(run_time=0.1); self.play(FadeIn(p1), run_time=0.3)
        p2 = at(T("Next: what else can go wrong when you estimate a VAR?", 30, ACCENT), 0, -2.4); self.until("Next"); self.play(FadeIn(p2), run_time=0.3)
        self.hold(0.8)


class Issues(Lesson):
    """C5 (note §5.2, 5.3, 5.6; lab lesson 4 Watch screen; lecture 1.7 clip 5). Three traps in estimating a VAR (slide 32).
    Trends: y = 2t + cycle, m = 3t + cycle: levels correlate 0.97, cycles 0. Frequency: monthly θ = 0, reaction −0.6 a month later →
    quarterly −0.533/1.556 = −0.34, yearly −0.53. Two periods: −0.75 and −0.25 pool to −13/20 = −0.65. All illustrative."""
    TITLE = "Three traps in a VAR"
    REF = "1.7 c5"
    STEPS = [
        "Puzzle: two unrelated countries, correlation 0.97.",
        "Each series is a trend plus a small cycle.",
        "The cycles have nothing in common.",
        "Way out: look at changes, not levels.",
        "Second trap: the calendar of the data.",
        "Pause: what do quarterly averages show?",
        "The same economy, but output now seems to react at once.",
        "A false zero turns policy's effect into the bank's habit.",
        "Third trap: two periods, one number.",
        "The louder period wins.",
        "Three questions before you believe a VAR.",
    ]
    SAY = [
        "Here is output in one country. And here is money in another country, on the other side of the world. The two have nothing to do with each other. But their correlation is zero point nine seven. That's almost perfect. How can that be?",
        "Look inside. Output grows by two every quarter, and it has a small cycle, plus one or minus one. Money grows by three, with a small cycle of its own. In quarter four, output is eight minus one. That's seven. And money is twelve plus one. That's thirteen.",
        "Now compare only the cycles. Multiply them, quarter by quarter. One, minus one, one, minus one, and so on. The sum is zero. So the cycles are not related at all. The trends did it. Both series are low early, and high late. This is called a spurious regression.",
        "The way out is to take the trend away. For example, use the change from one quarter to the next. A steady trend turns into a constant, and only the cycle still moves. The correlation of the changes is zero. That's the honest answer.",
        "The second trap is the calendar. The bank raises its rate by one point, and keeps it there. In that month, output does nothing. From the next month on, it's zero point six percent lower. So month by month, it's true that output does not react at once. Theta is zero.",
        "But your data are quarterly. Each number is the average of three months. Does output still wait? What do you think the quarterly data show? Take three seconds.",
        "Say the surprise comes in month one. The average rate is one, and average output is minus zero point four. In month two, the rate is two thirds, and output is minus zero point two. In month three, one third, and zero. Now the slope. Multiply and add up, that's minus zero point five three. Square the rate and add up, that's one point five six. The slope is minus zero point three four. Same economy. But theta is not zero any more.",
        "Suppose you still assume that theta is zero. But the rate and output move in opposite directions. So now, only the bank can be the reason. It seems to cut its rate when output is high. A strange habit, and it's not true. With yearly data, it gets worse. Minus zero point five three. So the shorter the period, the safer the zero.",
        "The third trap is time itself. In the early years, one point on the rate costs zero point seven five percent of output. In the late years, only zero point two five. Now put all the years into one regression. The products add up to minus thirteen. The squares add up to twenty. So the answer is minus zero point six five.",
        "That's true in neither period. And it's not the middle, either. Why not? Early on, the surprises were large, so those years hold sixteen of the twenty. That's eighty percent of the weight. If you use this number today, you expect far too much. So split the sample, or test for a break.",
        "So here is why the two countries looked like twins. Both were growing, and nothing else. Now you can question a VAR. Are there trends? How long is a period? And is it one economy, or two? Next, a central bank that does everything right, and a VAR that doesn't notice.",
    ]

    def construct(self):
        self.begin()
        panel = Liquidity.panel; sh = lambda *c: [m.animate.set_opacity(1) for m in c]; n_ = lambda v: f"{v:g}"; s_ = lambda t: t.replace("-", "−")
        cy, cm = [1, 1, -1, -1, 1, 1, -1, -1], [1, -1, -1, 1, 1, -1, -1, 1]; ts = range(1, 9)
        Y, Mn = [2 * t + c for t, c in zip(ts, cy)], [3 * t + c for t, c in zip(ts, cm)]
        assert round(np.corrcoef(Y, Mn)[0, 1], 2) == .97 and sum(a * b for a, b in zip(cy, cm)) == 0 and abs(np.corrcoef(np.diff(Y), np.diff(Mn))[0, 1]) < 1e-9
        BL, OR = "#74a0ff", RATE

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        ax = Axes(x_range=[0, 8.5, 1], y_range=[0, 27, 5], x_length=7.6, y_length=4.2, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -2.6, -0.95)
        lx = T("quarter", 24, SOFT).next_to(ax.c2p(8.5, 0), DOWN, buff=0.12).shift(LEFT * 0.4)
        ln = lambda V, col: VGroup(VMobject(color=col, stroke_width=5).set_points_as_corners([ax.c2p(t, v) for t, v in zip(ts, V)]), *[Dot(ax.c2p(t, v), color=col, radius=0.08) for t, v in zip(ts, V)])
        L1, L2 = ln(Y, BL), ln(Mn, OR)
        k1 = at(T("output, country 1", 28, BL), 4.4, 0.9); k2 = at(T("money, country 2", 28, OR), 4.4, 0.2)
        self.play(FadeIn(ax), FadeIn(lx), run_time=0.3); self.until("output", offset=-0.1); self.play(Create(L1), FadeIn(k1), run_time=0.8); self.until("money", offset=-0.1); self.play(Create(L2), FadeIn(k2), run_time=0.8)
        no = at(T("nothing in common", 28, SOFT), 4.4, -0.6); self.until("nothing", offset=-0.1); self.play(FadeIn(no), run_time=0.2); self.point(no)
        rh = at(VGroup(T("correlation", 26, SOFT), T("0.97", 52, WARM)).arrange(DOWN, buff=0.3), 4.4, -1.9); self.until("correlation", offset=-0.1); self.play(FadeIn(rh), run_time=0.2); self.point(rh[1], inputs=(k1, k2))
        self.hold()

        # ---- 2. table ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        rows = [["t", "\\text{cycle}", "\\text{output}", "\\text{cycle}", "\\text{money}", "\\text{product}"]] + [[n_(t), n_(a), n_(y), n_(b), n_(m), n_(a * b)] for t, a, y, b, m in zip(ts, cy, Y, cm, Mn)] + [["\\text{sum}", "", "", "", "", "0"]]
        tb = Table(rows, widths=[1.0, 1.3, 1.4, 1.3, 1.4, 1.5], row_h=0.455, size=32, head_size=30); at(tb, -2.7, -0.95); C = tb.cells
        for r in range(1, 9):
            for c in (1, 2): C[r][c].set_color(BL)
            for c in (3, 4): C[r][c].set_color(OR)
        for r in range(10): C[r][5].set_opacity(0)
        C[9][0].set_opacity(0)
        f1 = at(M("\\text{output} = 2t + \\text{cycle}", size=38, color=BL), 4.3, 0.7); f2 = at(M("\\text{money} = 3t + \\text{cycle}", size=38, color=OR), 4.3, -1.0)
        self.play(FadeIn(tb), run_time=0.4)
        for r in range(10): self.add(C[r][5])
        self.until("grows", offset=-0.1); self.play(FadeIn(f1), run_time=0.2); self.point(f1); self.until("cycle", offset=-0.1); self.point(tb.column(1, range(1, 9)))
        self.until("grows", 2, offset=-0.1); self.play(FadeIn(f2), run_time=0.2); self.point(f2); self.until("cycle", 2, offset=-0.1); self.point(tb.column(3, range(1, 9)))
        w1 = at(M("2 \\times 4 - 1 = 8 - 1 = 7", size=36, color=BL), 4.3, 0.05); w2 = at(M("3 \\times 4 + 1 = 12 + 1 = 13", size=36, color=OR), 4.3, -1.65)
        self.until("eight", offset=-0.2); self.play(FadeIn(w1), run_time=0.15); self.until("seven", offset=-0.1); self.point(C[4][2], inputs=(C[4][0], C[4][1], w1))
        self.until("twelve", offset=-0.2); self.play(FadeIn(w2), run_time=0.15); self.until("thirteen", offset=-0.1); self.point(C[4][4], inputs=(C[4][0], C[4][3], w2))
        self.hold()

        # ---- 3. cycles ----
        self.play(*self.step(3), FadeOut(VGroup(w1, w2)), *[C[r][c].animate.set_opacity(0.3) for r in range(1, 9) for c in (2, 4)], run_time=0.4)
        self.until("cycles", offset=-0.1); self.point(tb.column(1, range(1, 9)), inputs=(tb.column(3, range(1, 9)),))
        self.until("Multiply"); self.play(*[C[r][5].animate.set_opacity(1) for r in range(9)], run_time=0.3); self.point(tb.column(5, range(1, 9)), inputs=(tb.column(1, range(1, 9)), tb.column(3, range(1, 9))))
        self.until("zero", offset=-0.3); self.play(*sh(C[9][0], C[9][5]), run_time=0.15); self.point(C[9][5], inputs=(tb.column(5, range(1, 9)),))
        g = at(VGroup(T("early: both low", 28), T("late: both high", 28)).arrange(DOWN, buff=0.2), 4.3, -2.2)
        self.until("trends", offset=-0.1); self.point(VGroup(f1, f2)); self.until("low", offset=-0.3); self.play(FadeIn(g[0]), *[C[r][c].animate.set_opacity(1) for r in range(1, 9) for c in (2, 4)], run_time=0.2); self.point(g[0], inputs=(C[1][2], C[1][4])); self.until("high", offset=-0.3); self.play(FadeIn(g[1]), run_time=0.15); self.point(g[1], inputs=(C[8][2], C[8][4]))
        sp = at(T("spurious regression", 32, WARM), 4.3, -3.2); self.until("spurious", offset=-0.1); self.play(FadeIn(sp), run_time=0.2); self.point(sp)
        self.hold()

        # ---- 4. changes ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        dY, dM = np.diff(Y), np.diff(Mn)
        a4 = Axes(x_range=[1, 8.5, 1], y_range=[-0.5, 6, 1], x_length=7.6, y_length=3.4, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(a4, -2.6, -0.6)
        l4 = lambda V, col: VGroup(VMobject(color=col, stroke_width=5).set_points_as_corners([a4.c2p(t, v) for t, v in zip(range(2, 9), V)]), *[Dot(a4.c2p(t, v), color=col, radius=0.08) for t, v in zip(range(2, 9), V)])
        D1, D2 = l4(dY, BL), l4(dM, OR); ch = at(T("change in quarter 5: output 11 − 7 = 4, money 16 − 13 = 3", 26, SOFT), 0, -3.0)
        q1 = at(T("change in output", 28, BL), 4.4, 0.9); q2 = at(T("change in money", 28, OR), 4.4, 0.2)
        self.until("change", offset=-0.1); self.play(FadeIn(a4), FadeIn(ch), run_time=0.3); self.point(ch); self.unpoint(run_time=0.1); self.play(Create(D1), Create(D2), FadeIn(q1), FadeIn(q2), run_time=0.8)
        dl = [DashedLine(a4.c2p(1, v), a4.c2p(8.5, v), color=c, stroke_width=2) for v, c in ((2, BL), (3, OR))]; self.until("constant", offset=-0.2); self.play(*[FadeIn(d) for d in dl], run_time=0.3)
        r4 = at(VGroup(T("correlation", 26, SOFT), T("0", 52, OK)).arrange(DOWN, buff=0.3), 4.4, -1.3); self.until("correlation", offset=-0.1); self.play(FadeIn(r4), run_time=0.2); self.point(r4[1], inputs=(q1, q2))
        self.hold()

        # ---- 5. calendar ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        mo = Table([["\\text{month}", "1", "2", "3", "4"], ["\\text{rate}", "+1", "+1", "+1", "+1"], ["\\text{output, \\%}", "0", "-0.6", "-0.6", "-0.6"]], widths=[3.0, 1.7, 1.7, 1.7, 1.7], row_h=0.95, size=46, head_size=38); at(mo, 0, 0.1); O = mo.cells
        for c in range(1, 5): O[1][c].set_color(OR); O[2][c].set_color(BL)
        mo.row(1).set_opacity(0); mo.row(2).set_opacity(0)
        self.play(FadeIn(VGroup(*O[0], mo.rule)), run_time=0.3); self.until("raises", offset=-0.1); self.play(*sh(O[1][0], O[1][1]), run_time=0.15); self.point(O[1][1]); self.until("keeps", offset=-0.1); self.play(*sh(*O[1][2:]), run_time=0.15); self.point(VGroup(*O[1][1:]))
        self.until("nothing", offset=-0.2); self.play(*sh(O[2][0], O[2][1]), run_time=0.15); self.point(O[2][1]); self.until("next", offset=-0.1); self.play(*sh(*O[2][2:]), run_time=0.15); self.point(VGroup(*O[2][2:]))
        th = at(M("\\text{monthly data: } \\theta = 0 \\text{ is true}", size=44, color=OK), 0, -2.3); self.until("true", offset=-0.2); self.play(FadeIn(th), run_time=0.2); self.point(th, inputs=(O[2][1],))
        self.hold()

        # ---- 6. pause ----
        self.play(*self.step(6), FadeOut(self.ptr), *self._drop_inputs(), run_time=0.4); self.ptr = None
        br = Brace(VGroup(O[2][1], O[2][2], O[2][3]), DOWN, color=WARM); bt = T("one quarter = average of three months", 28, WARM).next_to(br, DOWN, buff=0.15)
        self.until("average", offset=-0.2); self.play(FadeOut(th), FadeIn(br), FadeIn(bt), run_time=0.3)
        self.hold(-0.3); self.countdown(3)

        # ---- 7. averages ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        av = Table([["\\text{surprise in}", "\\text{rate}", "\\text{average}", "\\text{output}", "\\text{average}", "x \\times y", "x^2"],
                    ["\\text{month 1}", "1, 1, 1", "1", "0, {-0.6}, {-0.6}", "-0.4", "-0.4", "1"], ["\\text{month 2}", "0, 1, 1", "2/3", "0, 0, {-0.6}", "-0.2", "-0.13", "0.44"], ["\\text{month 3}", "0, 0, 1", "1/3", "0, 0, 0", "0", "0", "0.11"], ["\\text{sum}", "", "", "", "", "-0.53", "1.56"]],
                   widths=[2.1, 1.6, 1.5, 2.7, 1.5, 1.5, 1.4], row_h=0.8, size=38, head_size=32); at(av, 0, 0.25); A = av.cells
        for r in range(1, 4):
            for c in (1, 2): A[r][c].set_color(OR)
            for c in (3, 4): A[r][c].set_color(BL)
        for r in range(1, 5): av.row(r).set_opacity(0)
        for c in (5, 6): A[0][c].set_opacity(0)
        self.play(FadeIn(VGroup(*A[0][:5], av.rule)), run_time=0.3); self.add(A[0][5], A[0][6])
        self.until("one", offset=-0.3); self.play(*sh(A[1][0], A[1][1]), run_time=0.15); self.until("one", 2, offset=-0.2); self.play(*sh(A[1][2]), run_time=0.15); self.point(A[1][2], inputs=(A[1][1],))
        self.until("minus", offset=-0.2); self.play(*sh(A[1][3], A[1][4]), run_time=0.15); self.point(A[1][4], inputs=(A[1][3],))
        self.until("thirds", offset=-0.2); self.play(*sh(*A[2][:3]), run_time=0.15); self.point(A[2][2], inputs=(A[2][1],)); self.until("minus", 2, offset=-0.2); self.play(*sh(*A[2][3:5]), run_time=0.15); self.point(A[2][4], inputs=(A[2][3],))
        self.until("third", offset=-0.2); self.play(*sh(*A[3][:3]), run_time=0.15); self.point(A[3][2], inputs=(A[3][1],)); self.until("zero", 3, offset=-0.1); self.play(*sh(*A[3][3:5]), run_time=0.15); self.point(A[3][4], inputs=(A[3][3],))
        self.until("Multiply"); self.play(*sh(*[A[r][5] for r in range(4)]), run_time=0.2); self.point(av.column(5, range(1, 4)), inputs=(av.column(2, range(1, 4)), av.column(4, range(1, 4)))); self.until("minus", 3, offset=-0.2); self.play(*sh(A[4][0], A[4][5]), run_time=0.15); self.point(A[4][5], inputs=(av.column(5, range(1, 4)),))
        self.until("Square"); self.play(*sh(*[A[r][6] for r in range(4)]), run_time=0.2); self.point(av.column(6, range(1, 4)), inputs=(av.column(2, range(1, 4)),)); self.until("one", 4, offset=-0.2); self.play(*sh(A[4][6]), run_time=0.15); self.point(A[4][6], inputs=(av.column(6, range(1, 4)),))
        z7 = at(M("\\theta =", "{-0.53", "\\over", "1.56}", "=", "-0.34", size=48), 0, -2.75); self.until("slope", 2, offset=-0.1); self.play(FadeIn(z7[:4]), run_time=0.2); self.point(z7[1:4], inputs=(A[4][5], A[4][6])); self.until("minus", 4, offset=-0.1); self.play(FadeIn(z7[4:]), run_time=0.15); self.point(z7[5], inputs=(z7[1:4],))
        self.hold()

        # ---- 8. false zero ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        p8 = panel(T("true", 28, SOFT), T("rate up → output down", 34, OK), OK, -3.4, 0.9, w=5.9, h=1.6); q8 = panel(M("\\text{with } \\theta = 0", size=36, color=SOFT), T("output high → rate cut", 34, WARM), WARM, 3.4, 0.9, w=5.9, h=1.6)
        self.until("opposite", offset=-0.2); self.play(FadeIn(p8), run_time=0.2); self.point(p8[1][1]); self.until("cut", offset=-0.3); self.play(FadeIn(q8), run_time=0.2); self.point(q8[1][1]); self.until("strange", offset=-0.1); nt = at(T("the bank never did this", 28, SOFT), 3.4, -0.35); self.play(FadeIn(nt), run_time=0.2); self.point(nt)
        pt = Table([["\\text{data}", "\\text{true } \\theta"], ["\\text{monthly}", "0"], ["\\text{quarterly}", "-0.34"], ["\\text{yearly}", "-0.53"]], widths=[2.8, 2.4], row_h=0.58, size=40, head_size=34); at(pt, -3.4, -2.05); P = pt.cells; pt.row(3).set_opacity(0)
        self.until("yearly", offset=-0.4); self.play(FadeIn(VGroup(*P[0], *P[1], *P[2], pt.rule)), run_time=0.2); self.add(*P[3]); self.play(*sh(*P[3]), run_time=0.15); self.until("Minus", offset=-0.1); self.point(P[3][1], inputs=(P[2][1],)); 
        st = at(T("shorter period, safer zero", 32, OK), 3.4, -2.2); self.until("shorter", offset=-0.1); self.play(FadeIn(st), run_time=0.2); self.point(st)
        self.hold()

        # ---- 9. two periods ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        t9 = Table([["", "\\text{per point}", "\\text{rate } x", "\\text{output } y", "\\sum x\\,y", "\\sum x^2"], ["\\text{early}", "-0.75", "2, {-2}, 2, {-2}", "-1.5, 1.5, {-1.5}, 1.5", "-12", "16"], ["\\text{late}", "-0.25", "1, {-1}, 1, {-1}", "-0.25, 0.25, {-0.25}, 0.25", "-1", "4"], ["\\text{all}", "", "", "", "-13", "20"]], widths=[1.1, 1.8, 2.7, 4.2, 1.6, 1.5], row_h=0.9, size=38, head_size=34); at(t9, 0, 0.2); K = t9.cells
        for r in (1, 2, 3): t9.row(r).set_opacity(0)
        for r in (1, 2): K[r][2].set_color(OR); K[r][3].set_color(BL)
        for c in (4, 5): K[0][c].set_opacity(0)
        self.play(FadeIn(VGroup(*K[0][:4], t9.rule)), run_time=0.3); self.add(K[0][4], K[0][5])
        self.until("early", offset=-0.1); self.play(*sh(*K[1][:4]), run_time=0.2); self.until("seven", offset=-0.4); self.point(K[1][1]); self.until("late", offset=-0.1); self.play(*sh(*K[2][:4]), run_time=0.2); self.until("two", offset=-0.5); self.point(K[2][1])
        self.until("products", offset=-0.1); self.play(*sh(K[0][4], K[1][4], K[2][4]), run_time=0.2); self.until("minus", offset=-0.2); self.play(*sh(K[3][0], K[3][4]), run_time=0.15); self.point(K[3][4], inputs=(K[1][4], K[2][4]))
        self.until("squares", offset=-0.1); self.play(*sh(K[0][5], K[1][5], K[2][5]), run_time=0.2); self.until("twenty", offset=-0.2); self.play(*sh(K[3][5]), run_time=0.15); self.point(K[3][5], inputs=(K[1][5], K[2][5]))
        z9 = at(M("{-13", "\\over", "20}", "=", "-0.65", size=50), 0, -2.55); self.until("answer", offset=-0.1); self.play(FadeIn(z9[:3]), run_time=0.15); self.until("minus", 2, offset=-0.1); self.play(FadeIn(z9[3:]), run_time=0.15); self.point(z9[4], inputs=(K[3][4], K[3][5]))
        self.hold()

        # ---- 10. weights ----
        self.play(*self.step(10), FadeOut(self.ptr), *self._drop_inputs(), z9.animate.shift(LEFT * 4.3), run_time=0.4); self.ptr = None
        self.until("neither", offset=-0.1); self.point(z9[4], inputs=(K[1][1], K[2][1]))
        md = at(T("middle: −0.5", 28, SOFT), -0.8, -2.55); self.until("middle", offset=-0.1); self.play(FadeIn(md), run_time=0.15); self.point(md)
        self.until("large", offset=-0.2); self.point(K[1][2]); self.until("sixteen", offset=-0.2); self.point(K[1][5], inputs=(K[3][5],))
        we = at(M("{16", "\\over", "20}", "=", "80\\%", size=46, color=WARM), 1.9, -2.55); self.until("eighty", offset=-0.2); self.play(FadeIn(we), run_time=0.15); self.point(we[4], inputs=(K[1][5], K[3][5]))
        sp = at(T("split, or test", 32, OK), 5.1, -2.55); self.until("split", offset=-0.1); self.play(FadeIn(sp), run_time=0.2); self.point(sp)
        self.hold()

        # ---- 11. payoff ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        tw = at(T("0.97: both were growing, nothing else", 32, WARM), 0, 1.35); self.until("growing", offset=-0.2); self.play(FadeIn(tw), run_time=0.2)
        Q = [at(T(s, 34), 0, y) for s, y in (("1. Are there trends?", 0.4), ("2. How long is a period?", -0.35), ("3. One economy, or two?", -1.1))]
        for q, w in zip(Q, ("trends", "long", "one")): self.until(w, offset=-0.3); self.play(FadeIn(q), run_time=0.2); self.point(q)
        nw = at(T("Now you can question a VAR before you believe it.", 32, OK), 0, -2.0); self.until("two", 2, offset=0.2); self.unpoint(run_time=0.1); self.play(FadeIn(nw), run_time=0.2)
        p2 = at(T("Next: a perfect central bank, and a VAR that does not notice", 30, ACCENT), 0, -2.8); self.until("Next"); self.play(FadeIn(p2), run_time=0.3)
        self.hold(0.8)


class Rules(Lesson):
    """C6 (note §6.1, 6.2, 6.4, 6.5; lab lesson 4; lecture 1.7 clip 6). y = z − 0.5x, x = c z + e. z 2,−2,1,−1: average y² 2.5, 0.625, 0
    for c = 0, 1, 2; with V_e = 1 shock share 9, 29, 100%. Taylor rule 1.5π + 0.5y put into the past: 1.75 on last quarter's inflation; 2 → 2.25."""
    TITLE = "The perfect central bank"
    REF = "1.7 c6"
    STEPS = [
        "Puzzle: a perfect bank, and a VAR that calls it useless.",
        "News hits output. The rate works against it.",
        "Three banks, the same news.",
        "How much does output still move?",
        "Pause: what does a VAR say about each bank?",
        "No surprises: the VAR gives policy no credit.",
        "Give each bank the same shocks: the best has the largest share.",
        "Where is the rule? Inside the coefficients.",
        "A new rule, a new coefficient.",
        "A VAR measures shocks. It does not grade the rule.",
    ]
    SAY = [
        "Imagine a perfect central bank. It answers every piece of news, and it never surprises anybody. Output never leaves its normal path. Now you estimate a VAR. And it tells you that monetary policy is not important at all. What went wrong?",
        "Here is a small economy. News, z, moves output. The rate, x, works against it, by half a percent for each point. And the bank follows a rule. For each unit of news, it moves the rate by c points. It never adds a shock of its own. So e is zero, always.",
        "The news is two, minus two, one, minus one. The first bank does nothing. Its rule is c equals zero. So output moves just like the news. The second bank has c equals one. If the news is two, the rate goes up by two. That takes away one, and output is one. The third bank has c equals two. The rate goes up by four, that takes away two, and output is zero.",
        "Square output, and take the average. With no rule, it's two point five. With c equals one, it's zero point six two five. Three quarters of the ups and downs are gone. And with c equals two, it's zero. That's what policy really does.",
        "Now ask the VAR. It looks for policy shocks, and it asks how much of output's variance comes from them. What will it say for these three banks? Think for three seconds.",
        "It gives policy no credit, for any of the three. There are no shocks, so a VAR has nothing to trace. For the first two banks, the share is zero percent. The third bank has no variance left to share out. That's zero over zero. So the bank that does nothing, and the bank that does everything, get the same credit. None.",
        "Real banks do make some surprises. So give each of them shocks of the same size. They add zero point two five to the variance of output. For the first bank, that's zero point two five out of two point seven five. Nine percent. For the second one, twenty nine percent. And for the third one, one hundred percent. The best bank has the largest share, because nothing else is left. So the share is not a grade.",
        "So where is the rule? Take a bank that answers inflation with one point five, and output with zero point five. A VAR explains the rate by the past only. So replace today's inflation and output by last quarter's numbers. The bank's one point five is still there, plus zero point two five that comes through output. Together, one point seven five. The rule is hidden in this coefficient.",
        "Now the bank gets tougher. It answers inflation with two. Then the coefficient becomes two point two five. The rule changed, so the VAR changed. That's the Lucas critique again. For changes in the past, the damage seems to be small. But for a rule that nobody has tried, a VAR can't tell you.",
        "So the perfect bank looks useless, because it never gives the VAR a surprise to learn from. Now you can say what a VAR measures. The shocks, not the rule. Next, models that can compare one rule with another.",
    ]

    def construct(self):
        self.begin()
        panel = Liquidity.panel; sh = lambda *c: [m.animate.set_opacity(1) for m in c]; n_ = lambda v: f"{v:g}"
        BL, OR = "#74a0ff", RATE; Z = [2, -2, 1, -1]; V = [sum(((1 - .5 * c) * z) ** 2 for z in Z) / 4 for c in (0, 1, 2)]
        assert V == [2.5, .625, 0] and [round(25 / (v + .25)) for v in V] == [9, 29, 100] and 1.5 + .5 * .5 == 1.75

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        ax = Axes(x_range=[0, 10, 1], y_range=[-1, 1, 1], x_length=6.2, y_length=2.6, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -3.4, -0.3)
        fl = Line(ax.c2p(0, 0), ax.c2p(10, 0), color=BL, stroke_width=8); fo = T("output: always normal", 30, BL).next_to(ax, UP, buff=0.1)
        pb = at(T("answers all news, never surprises", 30, OK), 0, -2.5); self.play(FadeIn(ax), run_time=0.3)
        self.until("answers", offset=-0.1); self.play(FadeIn(pb), run_time=0.2); self.point(pb)
        self.until("Output", offset=-0.1); self.play(FadeIn(fo), run_time=0.2); self.play(Create(fl), run_time=0.8); self.point(fo)
        vr = panel(T("the VAR says: policy is", 28, SOFT), T("not important", 42, WARM), WARM, 3.6, -0.3, w=5.6, h=2.0); self.until("tells", offset=-0.1); self.play(FadeIn(vr), run_time=0.2); self.until("not", offset=-0.1); self.point(vr[1][1])
        self.hold()

        # ---- 2. economy ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        b1 = M("\\text{output:}\\quad", "y", "=", "z", "-", "0.5\\,x", size=52); b2 = M("\\text{the bank:}\\quad", "x", "=", "c\\,z", "+", "e", size=52)
        b1[1].set_color(BL); b1[3].set_color(WARM); b1[5].set_color(OR); b2[1].set_color(OR); b2[3].set_color(OK); b2[5].set_color(BAD)
        G = VGroup(b1, b2).arrange(DOWN, buff=0.6, aligned_edge=LEFT); at(G, 0, 0.55)
        kn = VGroup(T("z: news about the economy", 26, WARM), T("x: the rate, points", 26, OR), T("c: the rule", 26, OK), T("e: the policy shock", 26, BAD)).arrange_in_grid(2, 2, buff=(1.4, 0.25), col_alignments="ll"); at(kn, 0, -1.4)
        self.until("News", offset=-0.1); self.play(FadeIn(b1[:4]), FadeIn(kn[0]), run_time=0.2); self.point(b1[3]); self.until("rate", offset=-0.1); self.play(FadeIn(b1[4:]), FadeIn(kn[1]), run_time=0.2); self.point(b1[5])
        self.until("rule", offset=-0.1); self.play(FadeIn(b2[:4]), FadeIn(kn[2]), run_time=0.2); self.point(b2[3]); self.until("adds", offset=-0.1); self.play(FadeIn(b2[4:]), FadeIn(kn[3]), run_time=0.2); self.point(b2[5])
        e0 = at(M("e = 0", size=52, color=BAD), 0, -2.75); self.until("zero", offset=-0.3); self.play(FadeIn(e0), run_time=0.2); self.point(e0, inputs=(b2[5],))
        self.hold()

        # ---- 3. three banks ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        t3 = Table([["\\text{news } z", "c = 0", "c = 1", "c = 2"]] + [[n_(z)] + [n_((1 - .5 * c) * z + 0.0) if c < 2 else "0" for c in (0, 1, 2)] for z in Z] + [["\\text{average } y^2", "2.5", "0.625", "0"], ["\\text{share of shocks}", "0\\%", "0\\%", "0/0"]], widths=[3.4, 1.9, 1.9, 1.9], row_h=0.62, size=42, head_size=38); at(t3, -1.9, -0.55); C = t3.cells
        for r in range(1, 5): C[r][0].set_color(WARM); [C[r][c].set_color(BL) for c in (1, 2, 3)]
        for c in (1, 2, 3): C[0][c].set_color(OK); C[6][c].set_color(BAD)
        for r in range(7): t3.row(r).set_opacity(0)
        rc = at(VGroup(M("x = c\\,z", size=40, color=OR), M("y = z - 0.5\\,x", size=40, color=BL)).arrange(DOWN, buff=0.3, aligned_edge=LEFT), 5.1, 0.6)
        self.play(FadeIn(t3), FadeIn(rc), run_time=0.2)
        self.until("two", offset=-0.2); self.play(*sh(*[C[r][0] for r in range(5)]), run_time=0.2); self.point(t3.column(0, range(1, 5)))
        self.until("nothing", offset=-0.3); self.play(*sh(C[0][1]), run_time=0.15); self.point(C[0][1]); self.until("output", offset=-0.1); self.play(*sh(*[C[r][1] for r in range(1, 5)]), run_time=0.2); self.point(t3.column(1, range(1, 5)), inputs=(t3.column(0, range(1, 5)),))
        self.until("second", offset=-0.1); self.play(*sh(C[0][2]), run_time=0.15); self.point(C[0][2])
        w1 = at(M("x = 1 \\times 2 = 2", size=38, color=OR), 5.0, -0.85); w2 = at(M("y = 2 - 0.5 \\times 2 = 1", size=38, color=BL), 5.0, -1.5)
        self.until("up", offset=-0.2); self.play(FadeIn(w1), run_time=0.15); self.point(w1, inputs=(C[0][2], C[1][0])); self.until("takes", offset=-0.1); self.play(FadeIn(w2), run_time=0.15); self.until("output", 2, offset=0); self.play(*sh(*[C[r][2] for r in range(1, 5)]), run_time=0.15); self.point(C[1][2], inputs=(w2,))
        self.until("third", offset=-0.1); self.play(*sh(C[0][3]), FadeOut(VGroup(w1, w2)), run_time=0.15); self.point(C[0][3])
        w3 = at(M("x = 2 \\times 2 = 4", size=38, color=OR), 5.0, -0.85); w4 = at(M("y = 2 - 0.5 \\times 4 = 0", size=38, color=BL), 5.0, -1.5)
        self.until("four", offset=-0.3); self.play(FadeIn(w3), run_time=0.15); self.point(w3, inputs=(C[0][3], C[1][0])); self.until("takes", 2, offset=-0.1); self.play(FadeIn(w4), run_time=0.15); self.until("zero", 2, offset=-0.3); self.play(*sh(*[C[r][3] for r in range(1, 5)]), run_time=0.15); self.point(C[1][3], inputs=(w4,))
        self.hold()

        # ---- 4. variance ----
        self.play(*self.step(4), FadeOut(self.ptr), *self._drop_inputs(), FadeOut(VGroup(w3, w4, rc)), run_time=0.4); self.ptr = None
        W = [at(M(s, size=32), 4.95, -0.45) for s in ("(4 + 4 + 1 + 1)/4 = 2.5", "(1 + 1 + \\tfrac14 + \\tfrac14)/4 = 0.625", "(0 + 0 + 0 + 0)/4 = 0")]
        self.until("average", offset=-0.1); self.play(*sh(C[5][0]), run_time=0.15); self.point(C[5][0])
        self.until("two", offset=-0.2); self.play(*sh(C[5][1]), FadeIn(W[0]), run_time=0.15); self.point(C[5][1], inputs=(t3.column(1, range(1, 5)), W[0])); self.until("six", offset=-0.5); self.play(*sh(C[5][2]), FadeOut(W[0]), FadeIn(W[1]), run_time=0.15); self.point(C[5][2], inputs=(t3.column(2, range(1, 5)), W[1]))
        tq = at(T("0.625 / 2.5 = 1/4 is left", 26, OK), 4.8, -1.3); self.until("Three", offset=-0.1); self.play(FadeIn(tq), run_time=0.15); self.point(tq, inputs=(C[5][1], C[5][2]))
        self.until("zero", 2, offset=-0.2); self.play(*sh(C[5][3]), FadeOut(W[1]), FadeOut(tq), FadeIn(W[2]), run_time=0.15); self.point(C[5][3], inputs=(t3.column(3, range(1, 5)), W[2])); self.until("really", offset=-0.1); self.point(VGroup(*C[5]))
        self.hold()

        # ---- 5. pause ----
        self.play(*self.step(5), FadeOut(self.ptr), *self._drop_inputs(), FadeOut(W[2]), run_time=0.4); self.ptr = None
        qm = [T("?", 34, BAD).move_to(C[6][c]) for c in (1, 2, 3)]; self.until("how", offset=-0.1); self.play(*sh(C[6][0]), *[FadeIn(q) for q in qm], run_time=0.2); self.point(VGroup(C[6][0], *qm))
        self.hold(-0.3); self.countdown(3, where=np.array([5.0, -0.8, 0]))

        # ---- 6. zero ----
        self.play(*self.step(6), run_time=0.3)
        e1 = at(M("e = 0", size=46, color=BAD), 5.0, -0.8); self.until("shocks", offset=-0.1); self.play(FadeIn(e1), run_time=0.15); self.point(e1)
        self.until("percent", offset=-0.4); self.play(FadeOut(qm[0]), FadeOut(qm[1]), *sh(C[6][1], C[6][2]), run_time=0.15); self.point(VGroup(C[6][1], C[6][2]), inputs=(e1, C[5][1], C[5][2]))
        self.until("variance", offset=-0.1); self.point(C[5][3]); self.until("zero", 2, offset=-0.2); self.play(FadeOut(qm[2]), *sh(C[6][3]), run_time=0.15); self.point(C[6][3], inputs=(e1, C[5][3])); self.until("nothing", 2, offset=-0.2); self.point(t3.column(1)); self.until("everything", offset=-0.2); self.point(t3.column(3)); self.until("same", offset=-0.2); self.point(VGroup(*C[6][1:]))
        self.hold()

        # ---- 7. shares ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        bx = {0: -4.2, 1: 0.0, 2: 4.2}; base, sc = -2.55, 1.1; bars, tops, labs = [], [], []
        for c in (0, 1, 2):
            s = Rectangle(width=1.7, height=.25 * sc, fill_color=BAD, fill_opacity=1, stroke_width=0).move_to([bx[c], base + .125 * sc, 0]); n = Rectangle(width=1.7, height=max(V[c], .001) * sc, fill_color=BL, fill_opacity=.85, stroke_width=0).next_to(s, UP, buff=0)
            bars.append((s, n)); labs.append(VGroup(M(f"c = {c}", size=36, color=OK), M(f"{V[c]:g} + 0.25 = {V[c] + .25:g}", size=32)).arrange(DOWN, buff=0.1).move_to([bx[c], -3.13, 0]))
        lg = at(VGroup(T("from news", 26, BL), T("from policy shocks: 0.25", 26, BAD)).arrange(DOWN, buff=0.3, aligned_edge=LEFT), 4.7, 1.2)
        self.play(*[FadeIn(n) for _, n in bars if n.height > .01], *[FadeIn(l[0]) for l in labs], FadeIn(lg[0]), run_time=0.4)
        self.until("They", offset=-0.1); self.play(*[FadeIn(s) for s, _ in bars], FadeIn(lg[1]), run_time=0.3); self.point(lg[1])
        for c, w, o, frac, pc in ((0, "first", 1, "0.25/2.75", "9%"), (1, "second", 1, "0.25/0.875", "29%"), (2, "third", 1, "0.25/0.25", "100%")):
            tp = VGroup(T(pc, 40, WARM), T(frac, 24, SOFT)).arrange(RIGHT, buff=0.25)
            tp.move_to([bx[c] + (2.15 if c == 0 else 0), base + (V[c] + .25) * sc + (.45 if c else -.4), 0]) if c else tp.arrange(DOWN, buff=0.28).move_to([bx[c] + 1.75, base + 1.6, 0]); tops.append(tp)
            self.until(w, o, offset=-0.1); self.play(FadeIn(labs[c][1]), run_time=0.15); self.until(("Nine", "twenty", "hundred")[c], offset=-0.2); self.play(FadeIn(tp), run_time=0.15); self.point(tp[0], inputs=(bars[c][0], labs[c][1]))
        self.until("nothing", offset=-0.2); self.point(bars[2][0]); ng = at(T("a share is not a grade", 32, OK), -0.7, 1.2); self.until("not", offset=-0.4); self.play(FadeIn(ng), run_time=0.2); self.point(ng)
        self.hold()

        # ---- 8. hidden rule ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        r1 = at(M("i_t", "=", "1.5", "\\,\\pi_t", "+", "0.5", "\\,y_t", "+ e_{it}", size=50), 0, 1.15); r1[2].set_color(OK); r1[5].set_color(OK); rl = T("the rule (i: rate, π: inflation, y: output)", 24, SOFT).next_to(r1, DOWN, buff=0.15)
        s1 = at(M("\\pi_t", "=", "\\pi_{t-1} + 0.4\\,y_{t-1} + e_{\\pi t}", size=36, color=SOFT), 0, -0.05); s2 = at(M("y_t", "=", "0.5\\,y_{t-1} - 0.5\\,(i_{t-1} - \\pi_{t-1}) + e_{yt}", size=36, color=SOFT), 0, -0.65)
        self.until("inflation", offset=-0.1); self.play(FadeIn(r1), FadeIn(rl), run_time=0.2); self.point(r1[2]); self.until("output", offset=-0.1); self.point(r1[5])
        self.until("replace", offset=-0.1); self.play(FadeIn(s1), FadeIn(s2), run_time=0.25); self.point(VGroup(s1, s2), inputs=(r1[3], r1[6]))
        g0 = M("\\text{on } \\pi_{t-1}:\\quad", size=46); g1 = M("1.5", size=46, color=OK); g2 = M("+\\;", "0.5 \\times 0.5", size=46); g3 = M("=\\;", "1.75", size=50, color=WARM); g2[1].set_color(OK); g = at(VGroup(g0, g1, g2, g3).arrange(RIGHT, buff=0.2), 0, -1.65)
        self.until("still", offset=-0.2); self.play(FadeIn(g0), FadeIn(g1), run_time=0.15); self.point(g1, inputs=(r1[2],)); self.until("plus", offset=-0.1); self.play(FadeIn(g2), run_time=0.15); self.point(g2[1], inputs=(r1[5], s2)); self.until("Together", offset=-0.1); self.play(FadeIn(g3), run_time=0.15); self.point(g3[1], inputs=(g1, g2[1]))
        vv = at(M("\\text{VAR: } i_t = 0.85\\,y_{t-1} + ", "1.75", "\\,\\pi_{t-1} - 0.25\\,i_{t-1} + u_{it}", size=40), 0, -2.65); vv[1].set_color(WARM); self.until("hidden", offset=-0.3); self.play(FadeIn(vv), run_time=0.2); self.point(vv[1], inputs=(g3[1],))
        self.hold()

        # ---- 9. new rule ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        t9 = Table([["\\text{rule: answer to } \\pi_t", "\\text{VAR: number on } \\pi_{t-1}"], ["1.5", "1.5 + 0.25 = 1.75"], ["2", "2 + 0.25 = 2.25"]], widths=[4.6, 5.4], row_h=0.9, size=46, head_size=36); at(t9, 0, 0.55); K = t9.cells; K[1][0].set_color(OK); K[2][0].set_color(OK); t9.row(2).set_opacity(0)
        self.play(FadeIn(t9), run_time=0.3); self.until("two", offset=-0.2); self.play(*sh(K[2][0]), run_time=0.15); self.point(K[2][0], inputs=(K[1][0],)); self.until("two", 2, offset=-0.2); self.play(*sh(K[2][1]), run_time=0.15); self.point(K[2][1], inputs=(K[2][0], K[1][1]))
        lc = at(T("Lucas critique: new rule, new coefficients", 32, WARM), 0, -1.2); self.until("Lucas", offset=-0.2); self.play(FadeIn(lc), run_time=0.2); self.point(lc)
        l1 = at(T("past changes of the rule: small damage (Rudebusch 2005, slide 33)", 28), 0, -2.0); l2 = at(T("a rule nobody has tried: a VAR cannot tell", 28, BAD), 0, -2.7); self.until("past", offset=-0.1); self.play(FadeIn(l1), run_time=0.2); self.point(l1); self.until("nobody", offset=-0.2); self.play(FadeIn(l2), run_time=0.2); self.point(l2)
        self.hold()

        # ---- 10. payoff ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        a = panel(T("a VAR measures", 28, SOFT), T("the shocks", 38, BAD), BAD, -3.4, 0.7, w=5.6); b = panel(T("it does not grade", 28, SOFT), T("the rule", 38, OK), OK, 3.4, 0.7, w=5.6)
        why = at(T("perfect bank: no surprise to learn from", 30, WARM), 0, -0.85); self.until("never", offset=-0.1); self.play(FadeIn(why), run_time=0.2); self.point(why)
        self.until("shocks", offset=-0.1); self.play(FadeIn(a), run_time=0.2); self.point(a[1][1]); self.until("rule", offset=-0.1); self.play(FadeIn(b), run_time=0.2); self.point(b[1][1])
        nw = at(T("Now you can say what a VAR measures: shocks, not rules.", 32, OK), 0, -1.8); self.until("Next", offset=-0.4); self.unpoint(run_time=0.1); self.play(FadeIn(nw), run_time=0.2)
        p2 = at(T("Next: models that can compare rules", 30, ACCENT), 0, -2.6); self.play(FadeIn(p2), run_time=0.3)
        self.hold(0.8)
