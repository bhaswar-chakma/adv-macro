"""Clips for topic 1.9 Announcements and event studies. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t19.py News
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t19/1080p30/News.mp4 \
      manim/_build/audio/News.json manim/_build/t19-surprise-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t19-surprise-narrated.mp4 site/media/t19-surprise.mp4 \
      site/media/t19-surprise-poster.jpg <t>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t18 import at, panel, BLUE_, ORANGE_  # noqa: E402


class News(Lesson):
    """C1 (note §2.1–2.6; lab lesson 1 Watch screen; lecture 1.9 clip 1). Share 100/110, chance 50% → 105, +5; certain → 110, 0. Futures: 4.00, 4.15, 4.25 →
    25 = 15 + 10. Five meetings: actual 25 25 0 −25 0, expected 25 0 0 −25 −25, surprise 0 25 0 0 25, yield 0 12 −2 2 8; slopes 150/1750 = 0.09,
    300/750 = 0.4, both: 0 and 0.4. Path 2 2 2 → 2; 2 2.5 3 → 2.5. All illustrative except January 2004 and the two studies."""
    TITLE = "Why nothing can be news"
    REF = "1.9 c1"
    STEPS = [
        "Puzzle: the bank acts and bonds sleep. It rests and bonds jump.",
        "A price already contains what people expect.",
        "Futures show what people expect the bank to do.",
        "Five meetings: actual, expected, surprise.",
        "First try: yields against what the bank did.",
        "Pause: use the surprise instead. What happens to the line?",
        "The slope is 0.4, more than four times as large.",
        "The expected part gets a coefficient of zero.",
        "A long rate is an average of expected short rates.",
        "Words alone move the long rate.",
        "Two kinds of surprise: the rate today, and its path.",
        "Nothing is news when people expected something.",
    ]
    SAY = [
        "Picture two meetings of a central bank. At meeting A, it raises its rate by twenty five basis points, a quarter of a point. Bond yields, the interest you earn on bonds, don't move at all. At meeting B, the bank does nothing. And bond yields jump by eight. How can nothing be news?",
        "Start with a simpler price. A firm hears on Friday if it wins a contract. With it, a share is worth one hundred ten. Without it, one hundred. If the chance is fifty percent, people pay one hundred five on Thursday, and winning brings plus five. But if everybody is sure, they already pay one hundred ten, and winning brings nothing. A price moves only on news.",
        "So we need to know what people expected from the bank. There is a market for that. Futures are bets on the bank's rate. Say the rate is four percent, and futures say four point one five. Then the bank announces four point two five. The actual change is twenty five. Fifteen was expected. So the surprise is ten.",
        "Now take five meetings. This is what the bank did. This is what futures expected. Actual minus expected is the surprise. And this is what bond yields did. The first is our meeting A. Twenty five, fully expected, so the surprise is zero. The last is our meeting B. Zero, minus negative twenty five. That's a surprise of plus twenty five.",
        "The obvious first try is to compare yields with what the bank did. Each dot is one meeting. Take deviations from the averages, multiply, and add up. The best line has a slope of one hundred fifty over seventeen hundred fifty. That's zero point zero nine. So a rise of twenty five seems to move yields by only about two. It looks as if the bank hardly matters.",
        "Now keep the yields, but replace what the bank did by the surprise. What happens to the line? Does it get flatter, does it get steeper, or does it stay the same? Take three seconds.",
        "Watch the dots. Meetings one and four slide to zero, because nobody was surprised. Meeting five moves to the right. Now the slope is three hundred over seven hundred fifty. That's zero point four. A surprise of twenty five moves yields by ten.",
        "And the expected part? Put both into one regression. The surprise keeps its zero point four, and the expected part gets zero. In two thousand one, the economist Kenneth Kutner did this with real futures. Only the surprise had a significant effect on the yields of government bonds.",
        "But why does a long bond care about the bank's short rate? Because the yield of a long bond is an average. Say the short rate is two percent now, and people expect two percent next year, and the year after. Then a three year bond pays two percent, the average of the three.",
        "Now the bank keeps its rate at two, just as expected. No surprise about today. But its statement hints at rises. So people now expect two point five next year, and three after that. The average goes up to two point five. The bank did nothing, and the long rate rose by half a point.",
        "This really happened. In January two thousand four, the Fed left its rate alone, but changed its words, and long rates jumped. A study of fifteen years of Fed announcements found two kinds of surprise. One is about the rate today. The other is about the path ahead.",
        "So how can nothing be news? It's news when people expected something. Now you can split any decision of a bank into what was expected, and what was a surprise. Next, how can we be sure that it was the announcement that moved the price?",
    ]

    def construct(self):
        self.begin()
        act, exp_, y = [25, 25, 0, -25, 0], [25, 0, 0, -25, -25], [0, 12, -2, 2, 8]
        sur = [a - e for a, e in zip(act, exp_)]
        dev = lambda v: [q - sum(v) / 5 for q in v]
        sp = lambda a, b: sum(p * q for p, q in zip(dev(a), dev(b)))
        assert sur == [0, 25, 0, 0, 25] and round(sp(act, y)) == 150 and round(sp(act, act)) == 1750 and round(sp(sur, y)) == 300 and round(sp(sur, sur)) == 750
        num = lambda v: str(v).replace("-", "{-}") if v < 0 else str(v)
        E_, S_, Y_ = OK, WARM, BLUE_

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        def meeting(name, a, b, x, col):
            box = RoundedRectangle(width=5.6, height=3.6, corner_radius=0.2, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3).set_z_index(-1)
            h = T(name, 34, col).move_to([0, 1.25, 0]); r1 = VGroup(T("bank's rate", 28, SOFT), T(a, 38)).arrange(RIGHT, buff=0.5).move_to([0, 0.2, 0]); r2 = VGroup(T("bond yields", 28, SOFT), T(b, 38, Y_)).arrange(RIGHT, buff=0.5).move_to([0, -0.9, 0])
            return VGroup(box, h, r1, r2).move_to([x, -0.35, 0])
        A = meeting("meeting A", "+25", "0", -3.3, SOFT); B = meeting("meeting B", "0", "+8", 3.3, SOFT)
        fn = at(T("basis points (25 = 0.25 percentage points); illustrative", 24, SOFT), 0, -2.75)
        self.until("meeting", offset=-0.1); self.play(FadeIn(A[0]), FadeIn(A[1]), run_time=0.2); self.until("raises", offset=-0.1); self.play(FadeIn(A[2]), FadeIn(fn), run_time=0.2); self.until("twenty", offset=-0.1); self.point(A[2][1])
        self.until("Bond", offset=-0.1); self.play(FadeIn(A[3][0]), run_time=0.2); self.point(A[3][0]); self.until("don't", offset=-0.1); self.play(FadeIn(A[3][1]), run_time=0.15); self.point(A[3][1])
        self.until("meeting", 2, offset=-0.1); self.play(FadeIn(B[0]), FadeIn(B[1]), run_time=0.2); self.until("nothing", offset=-0.2); self.play(FadeIn(B[2]), run_time=0.15); self.point(B[2][1])
        self.until("jump", offset=-0.2); self.play(FadeIn(B[3]), run_time=0.15); self.until("eight", offset=-0.1); self.point(B[3][1]); self.until("nothing", 2, offset=-0.1); self.point(B[2][1], inputs=(B[3][1],))
        self.hold()

        # ---- 2. share ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        w1 = T("wins the contract:", 30, OK); w1b = M("110", size=46, color=OK); w0 = T("does not win:", 30, BAD); w0b = M("100", size=46, color=BAD)
        top = VGroup(VGroup(w1, w1b).arrange(RIGHT, buff=0.3), VGroup(w0, w0b).arrange(RIGHT, buff=0.3)).arrange(RIGHT, buff=1.3); at(top, 0, 1.4)
        fr = at(T("One share. On Friday the firm hears if it wins.", 30), 0, 1.4)
        t = Table([["\\text{chance, Thursday}", "\\text{price, Thursday}", "\\text{it wins: change}"], ["50\\%", "105", "+5"], ["100\\%", "110", "0"]], widths=[3.7, 3.7, 3.7], row_h=1.05, size=50, head_size=38); at(t, 0, -0.55); K = t.cells
        c = at(M("0.5 \\times 110 + 0.5 \\times 100 = 105", size=40, color=SOFT), 0, -2.45)
        for r in (1, 2): t.row(r).set_opacity(0)
        sh = lambda *c_: [m.animate.set_opacity(1) for m in c_]
        self.until("firm", offset=-0.1); self.play(FadeIn(fr), run_time=0.2); self.until("With", 2, offset=-0.1); self.play(FadeOut(fr), run_time=0.15); self.play(FadeIn(top[0]), run_time=0.15); self.until("ten", offset=-0.4); self.point(w1b); self.until("Without", offset=-0.1); self.play(FadeIn(top[1]), run_time=0.15); self.point(w0b)
        self.until("If", 2, offset=-0.1); self.play(FadeIn(t), run_time=0.2); self.until("fifty", offset=-0.1); self.play(*sh(K[1][0]), run_time=0.15); self.point(K[1][0])
        self.until("five", offset=-0.5); self.play(*sh(K[1][1]), FadeIn(c), run_time=0.15); self.point(K[1][1], inputs=(c, K[1][0])); self.until("winning", offset=-0.1); self.play(*sh(K[1][2]), run_time=0.15); self.point(K[1][2], inputs=(K[1][1], w1b))
        self.until("sure", offset=-0.2); self.play(*sh(K[2][0]), run_time=0.15); self.point(K[2][0]); self.until("already", offset=-0.1); self.play(*sh(K[2][1]), run_time=0.15); self.point(K[2][1]); self.until("winning", 2, offset=-0.1); self.play(*sh(K[2][2]), run_time=0.15); self.point(K[2][2], inputs=(K[2][1], w1b))
        nw = at(T("no news, no change", 34, S_), 0, -3.2); self.until("only", offset=-0.3); self.play(FadeIn(nw), run_time=0.2); self.point(nw)
        self.hold()

        # ---- 3. futures ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        q = at(T("What did people expect?", 38, E_), 0, 0.8); self.until("expected", offset=-0.2); self.play(FadeIn(q), run_time=0.2)
        fd = at(T("futures: bets on the bank's rate", 34, E_), 0, 1.45); self.until("Futures", offset=-0.1); self.play(FadeOut(q), FadeIn(fd), run_time=0.2); self.point(fd)
        ln = NumberLine(x_range=[3.95, 4.3, 0.05], length=11, color=SOFT, include_ticks=True); at(ln, 0, -0.35)
        def mark(v, s, name, col): d = Dot(ln.n2p(v), radius=0.13, color=col); return VGroup(d, M(s, size=42, color=col).next_to(d, UP, buff=0.2), T(name, 26, col).next_to(d, UP, buff=0.75))
        m0, m1, m2 = mark(4.0, "4.00\\%", "rate before", INK), mark(4.15, "4.15\\%", "futures", E_), mark(4.25, "4.25\\%", "announced", S_)
        self.until("four", offset=-0.2); self.play(FadeIn(ln), FadeIn(m0), run_time=0.2); self.point(m0[1]); self.until("four", 2, offset=-0.1); self.play(FadeIn(m1), run_time=0.2); self.point(m1[1]); self.until("four", 3, offset=-0.1); self.play(FadeIn(m2), run_time=0.2); self.point(m2[1])
        ba = BraceBetweenPoints(ln.n2p(4.0) + DOWN * 1.15, ln.n2p(4.25) + DOWN * 1.15, color=INK); la = M("\\text{actual } 25", size=42).next_to(ba, DOWN, buff=0.12)
        be = BraceBetweenPoints(ln.n2p(4.0) + DOWN * 0.15, ln.n2p(4.15) + DOWN * 0.15, color=E_); le = M("\\text{expected } 15", size=42, color=E_).next_to(be, DOWN, buff=0.1)
        bs = BraceBetweenPoints(ln.n2p(4.15) + DOWN * 0.15, ln.n2p(4.25) + DOWN * 0.15, color=S_); ls = M("\\text{surprise } 10", size=42, color=S_).next_to(bs, DOWN, buff=0.1)
        self.until("actual", offset=-0.1); self.play(FadeIn(ba), FadeIn(la), run_time=0.2); self.point(la, inputs=(m0[1], m2[1])); self.until("Fifteen", offset=-0.1); self.play(FadeIn(be), FadeIn(le), run_time=0.2); self.point(le, inputs=(m0[1], m1[1]))
        self.until("surprise", offset=-0.1); self.play(FadeIn(bs), FadeIn(ls), run_time=0.2); self.point(ls, inputs=(m1[1], m2[1])); bp = at(T("basis points", 24, SOFT), 5.6, -3.1); self.play(FadeIn(bp), run_time=0.15)
        self.hold()

        # ---- 4. five meetings ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        tb = Table([["\\text{meeting}", "\\text{actual}", "\\text{expected}", "\\text{surprise}", "\\text{yield}"]] + [[f"{i + 1}", num(act[i]), num(exp_[i]), num(sur[i]), num(y[i])] for i in range(5)], widths=[2.1, 1.9, 2.2, 2.2, 1.8], row_h=0.68, size=44, head_size=38); at(tb, 0, -0.45); K = tb.cells
        for c_, col in ((2, E_), (3, S_), (4, Y_)): [K[r][c_].set_color(col) for r in range(6)]
        cols = [tb.column(k) for k in range(5)]
        ds = at(T("changes in basis points; illustrative", 24, SOFT), 0, -2.95)
        self.play(FadeIn(cols[0]), FadeIn(tb.rule), FadeIn(ds), run_time=0.2)
        rng5 = range(1, 6)
        self.until("bank", offset=-0.2); self.play(FadeIn(cols[1]), run_time=0.2); self.point(tb.column(1, rng5)); self.until("futures", offset=-0.2); self.play(FadeIn(cols[2]), run_time=0.2); self.point(tb.column(2, rng5))
        self.until("surprise", offset=-0.2); self.play(FadeIn(cols[3]), run_time=0.2); self.point(tb.column(3, rng5), inputs=(tb.column(1, rng5), tb.column(2, rng5))); self.until("bond", offset=-0.2); self.play(FadeIn(cols[4]), run_time=0.2); self.point(tb.column(4, rng5))
        lA = T("meeting A", 26, SOFT).next_to(K[1][4], RIGHT, buff=0.7); lB = T("meeting B", 26, SOFT).next_to(K[5][4], RIGHT, buff=0.7); lB.align_to(lA, LEFT)
        self.until("first", offset=-0.1); self.play(FadeIn(lA), run_time=0.15); self.point(lA); self.until("Twenty", offset=-0.1); self.point(K[1][1]); self.until("fully", offset=-0.1); self.point(K[1][2]); self.until("zero", offset=-0.2); self.point(K[1][3], inputs=(K[1][1], K[1][2]))
        self.until("last", offset=-0.1); self.play(FadeIn(lB), run_time=0.15); self.point(lB); self.until("Zero", 2, offset=-0.1); self.point(K[5][1]); self.until("negative", offset=-0.1); self.point(K[5][2]); self.until("plus", offset=-0.2); self.point(K[5][3], inputs=(K[5][1], K[5][2]))
        self.hold()

        # ---- 5. first try ----
        self.play(*self.step(5), *self.clear_but(*cols, tb.rule), run_time=0.4)
        full = VGroup(*cols, tb.rule); self.play(full.animate.scale(0.62).move_to([-3.75, 0.75, 0]), run_time=0.4)
        ax = Axes(x_range=[-32, 32, 25], y_range=[-5, 15, 5], x_length=5.6, y_length=4.1, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, 3.6, -0.55)
        ty = T("yield change", 24, Y_).move_to(ax.c2p(0, 15) + UP * 0.22); tx = T("actual change", 26, INK).move_to([3.6, -3.1, 0])
        tk = VGroup(*[M(s, size=30, color=SOFT).next_to(ax.c2p(v, 0), DOWN, buff=0.2) for v, s in ((-25, "-25"), (25, "25"))], M("10", size=30, color=SOFT).next_to(ax.c2p(0, 10), LEFT, buff=0.1))
        dots = [Dot(ax.c2p(act[i], y[i]), radius=0.12, color=Y_) for i in range(5)]
        side = [RIGHT, UP, LEFT, UP, RIGHT]; lab = [T(f"no. {i + 1}", 22).next_to(dots[i], side[i], buff=0.1) for i in range(5)]; lab[0].next_to(dots[0], UP, buff=0.1); lab[2].next_to(dots[2], DL, buff=0.05)
        self.play(FadeIn(ax), FadeIn(ty), FadeIn(tx), FadeIn(tk), run_time=0.2); self.until("yields", offset=-0.1); self.point(cols[4]); self.until("bank", offset=-0.1); self.point(cols[1])
        self.until("Each", offset=-0.1); self.play(*[FadeIn(d) for d in dots], *[FadeIn(l) for l in lab], run_time=0.4); self.point(VGroup(dots[1], lab[1]))
        f0 = at(M("\\text{slope} = \\frac{\\text{sum of products}}{\\text{sum of squares}}", size=36, color=SOFT), -3.75, -1.4); fd2 = T("of deviations from the averages (5 and 4)", 22, SOFT).next_to(f0, DOWN, buff=0.2)
        self.until("deviations", offset=-0.2); self.play(FadeIn(f0), FadeIn(fd2), run_time=0.2); self.point(f0)
        s1 = at(M("\\frac{-80 + 160 + 30 + 60 - 20}{400 + 400 + 25 + 900 + 25}", "= \\frac{150}{1750}", "= 0.09", size=32), -3.75, -3.1)
        line = lambda b, a: Line(ax.c2p(-32, a - 32 * b), ax.c2p(32, a + 32 * b), color=ORANGE_, stroke_width=5).set_z_index(-1)
        b1, a1 = 150 / 1750, 4 - 5 * 150 / 1750; l1 = line(b1, a1)
        self.until("multiply", offset=-0.1); self.play(FadeIn(s1[0]), run_time=0.15); self.point(s1[0], inputs=(cols[1][1:], cols[4][1:]))
        self.until("fifty", offset=-0.5); self.play(FadeIn(s1[1]), run_time=0.15); self.play(Create(l1), run_time=0.4); self.point(s1[1], inputs=(s1[0],)); self.until("nine", offset=-0.5); self.play(FadeIn(s1[2]), run_time=0.15); self.point(s1[2], inputs=(s1[1],))
        self.hold()

        # ---- 6. pause ----
        self.play(*self.step(6), run_time=0.3)
        gone = VGroup(f0, fd2, s1); qs = at(VGroup(T("line on the actual change: slope 0.09", 26, ORANGE_), T("flatter, steeper, or the same?", 32, S_)).arrange(DOWN, buff=0.3), -3.75, -2.0)
        self.until("yields", offset=-0.1); self.point(cols[4]); self.play(FadeOut(gone), run_time=0.2); self.until("surprise", offset=-0.1); self.point(cols[3]); self.until("line", offset=-0.1); self.play(FadeIn(qs), run_time=0.2); self.point(qs[1])
        self.hold(-0.3); self.countdown(3, where=np.array([-6.0, -3.2, 0]))

        # ---- 7. surprise ----
        self.play(*self.step(7), FadeOut(qs), FadeOut(self.ptr), run_time=0.3); self.ptr = None
        tx2 = T("surprise", 26, S_).move_to(tx); mv = lambda i: [dots[i].animate.move_to(ax.c2p(sur[i], y[i])), lab[i].animate.move_to(ax.c2p(sur[i], y[i]) + (np.array([0.55, -0.24, 0]) if i == 0 else np.array([-0.55, 0.08, 0]) if i == 3 else np.array([0.55, 0, 0])))]
        self.play(FadeOut(tx), FadeIn(tx2), l1.animate.set_opacity(0.3), lab[2].animate.move_to(ax.c2p(0, -2) + np.array([0.55, -0.2, 0])), run_time=0.3)
        self.until("one", offset=-0.1); self.play(*mv(0), *mv(3), run_time=0.9); self.point(VGroup(dots[0], dots[3]), inputs=(K[1][3], K[4][3])); self.until("five", offset=-0.1); self.play(*mv(4), run_time=0.8); self.point(VGroup(dots[4], lab[4]), inputs=(K[5][3],))
        f1 = at(M("\\text{slope} = \\frac{\\text{sum of products}}{\\text{sum of squares}}", size=36, color=SOFT), -3.75, -1.4); s2 = at(M("\\frac{40 + 120 + 60 + 20 + 60}{100 + 225 + 100 + 100 + 225}", "= \\frac{300}{750}", "= 0.4", size=32), -3.75, -3.1); s2[2].set_color(S_); fd3 = T("of deviations from the averages (10 and 4)", 22, SOFT).next_to(f1, DOWN, buff=0.2)
        l2 = line(0.4, 0); l2 = Line(ax.c2p(-12, -4.8), ax.c2p(32, 12.8), color=S_, stroke_width=6).set_z_index(-1)
        self.until("slope", offset=-0.1); self.play(FadeIn(f1), FadeIn(fd3), FadeIn(s2[0]), Create(l2), run_time=0.4); self.point(s2[0], inputs=(cols[3][1:], cols[4][1:])); self.until("hundred", offset=-0.2); self.play(FadeIn(s2[1]), run_time=0.15); self.point(s2[1], inputs=(s2[0],)); self.until("four", 2, offset=-0.4); self.play(FadeIn(s2[2]), run_time=0.15); self.point(s2[2], inputs=(s2[1],))
        tn = M("0.4 \\times 25 = 10", size=36, color=S_).move_to(ax.c2p(-19, 12.5)); pt = Circle(radius=0.12, color=S_, stroke_width=5).move_to(ax.c2p(25, 10))
        self.until("moves", 2, offset=-0.1); self.play(FadeIn(tn), FadeIn(pt), run_time=0.2); self.point(tn, inputs=(s2[2],))
        self.hold()

        # ---- 8. both ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        eq = at(M("\\Delta y", "=", "0", "\\times", "\\text{expected}", "+", "0.4", "\\times", "\\text{surprise}", "+", "\\text{rest}", size=54), 0, 1.0); eq[4].set_color(E_); eq[2].set_color(E_); eq[6].set_color(S_); eq[8].set_color(S_); eq[0].set_color(Y_)
        dyn = T("Δy: change in the bond yield (same five meetings; the constant is 0)", 24, SOFT).next_to(eq, DOWN, buff=0.35)
        eq[2].set_opacity(0); eq[6].set_opacity(0); h1 = T("?", 38, SOFT).move_to(eq[2]); h2 = T("?", 38, SOFT).move_to(eq[6])
        self.until("expected", offset=-0.1); self.play(FadeIn(eq), FadeIn(dyn), FadeIn(h1), FadeIn(h2), run_time=0.3); self.point(eq[4]); self.until("both", offset=-0.1); self.point(eq[4:9]); self.until("surprise", offset=-0.1); self.play(eq[6].animate.set_opacity(1), FadeOut(h2), run_time=0.15); self.point(eq[6]); self.until("expected", 2, offset=-0.1); self.play(eq[2].animate.set_opacity(1), FadeOut(h1), run_time=0.15); self.point(eq[2])
        ku = panel(T("Kuttner (2001), real data", 28, SOFT), T("only the surprise moves government bond yields", 32, S_), S_, 0, -1.75, w=11.4, h=1.7)
        self.until("two", offset=-0.1); self.play(FadeIn(ku), run_time=0.2); self.point(ku[1][0]); self.until("Only", offset=-0.1); self.point(ku[1][1])
        self.hold()

        # ---- 9. long rate ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        cx = [-4.6, -2.1, 0.4, 4.2]; base = -2.0; u = 0.85
        bars = lambda v, col, op=1.0: [Rectangle(width=1.5, height=v_ * u, color=col, fill_color=col, fill_opacity=0.85 * op, stroke_width=0).move_to([x_, base + v_ * u / 2, 0]).set_z_index(-1) for v_, x_ in zip(v, cx)]
        nm = [T(s, 26, SOFT).move_to([x_, base - 0.35, 0]) for s, x_ in zip(("now", "next year", "year after", "3-year bond"), cx)]
        bl = Line([-5.8, base, 0], [5.6, base, 0], color=SOFT, stroke_width=3)
        cols9 = [INK, E_, E_, Y_]; b0 = [bars([2, 2, 2, 2], c_)[k] for k, c_ in enumerate(cols9)]; val = lambda b, s, c_: M(s, size=42, color=c_).next_to(b, UP, buff=0.12)
        v0 = [val(b0[k], "2\\%", cols9[k]) for k in range(4)]
        why = at(T("short rate, %: now, and what people expect", 28, SOFT), -2.1, 1.45); wh2 = T("average", 28, Y_).move_to([4.2, 1.45, 0])
        self.until("long", offset=-0.1); self.play(FadeIn(bl), FadeIn(nm[3]), run_time=0.2); self.point(nm[3]); self.until("average", offset=-0.2); self.play(FadeIn(wh2), run_time=0.15); self.point(wh2)
        self.until("two", offset=-0.2); self.play(FadeIn(why), FadeIn(nm[0]), FadeIn(b0[0]), FadeIn(v0[0]), run_time=0.2); self.point(v0[0]); self.until("next", offset=-0.2); self.play(FadeIn(nm[1]), FadeIn(b0[1]), FadeIn(v0[1]), run_time=0.2); self.point(v0[1]); self.until("after", offset=-0.3); self.play(FadeIn(nm[2]), FadeIn(b0[2]), FadeIn(v0[2]), run_time=0.2); self.point(v0[2])
        av = at(M("\\frac{2 + 2 + 2}{3} = 2", size=36, color=Y_), 4.2, -3.1); self.until("three", offset=-0.1); self.play(FadeIn(b0[3]), FadeIn(v0[3]), FadeIn(av), run_time=0.2); self.point(v0[3], inputs=tuple(v0[:3]))
        self.hold()

        # ---- 10. path ----
        self.play(*self.step(10), FadeOut(self.ptr), *self._drop_inputs(), run_time=0.4); self.ptr = None
        self.until("two", offset=-0.1); self.point(v0[0]); nc = T("as expected", 24, SOFT).next_to(nm[0], DOWN, buff=0.12); self.until("expected", offset=-0.1); self.play(FadeIn(nc), run_time=0.15)
        st = at(T("“Further rises may be needed.”", 28, S_), -0.55, -3.1); self.until("statement", offset=-0.1); self.play(FadeIn(st), run_time=0.2); self.point(st)
        nb = [bars([2, 2.5, 3, 2.5], c_)[k] for k, c_ in enumerate(cols9)]; nv = [val(nb[k], s, cols9[k]) for k, s in enumerate(("2\\%", "2.5\\%", "3\\%", "2.5\\%"))]
        self.until("five", offset=-0.5); self.play(Transform(b0[1], nb[1]), FadeOut(v0[1]), FadeIn(nv[1]), run_time=0.35); self.point(nv[1]); self.until("three", offset=-0.2); self.play(Transform(b0[2], nb[2]), FadeOut(v0[2]), FadeIn(nv[2]), run_time=0.35); self.point(nv[2])
        av2 = at(M("\\frac{2 + 2.5 + 3}{3} = 2.5", size=36, color=Y_), 4.2, -3.1); self.until("average", offset=-0.1); self.play(Transform(b0[3], nb[3]), FadeOut(v0[3]), FadeIn(nv[3]), FadeOut(av), FadeIn(av2), run_time=0.35); self.point(nv[3], inputs=(v0[0], nv[1], nv[2]))
        self.until("nothing", offset=-0.1); self.point(v0[0]); up = T("+0.5", 34, S_).next_to(nv[3], RIGHT, buff=0.3); self.until("half", offset=-0.4); self.play(FadeIn(up), run_time=0.15); self.point(up, inputs=(nv[3],))
        self.hold()

        # ---- 11. two kinds ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        ja = panel(T("January 2004, the Fed", 28, SOFT), T("same rate, new words: long rates jumped", 34, Y_), Y_, 0, 1.0, w=9.6, h=1.6)
        self.until("January", offset=-0.1); self.play(FadeIn(ja), run_time=0.2); self.point(ja[1][0]); self.until("words", offset=-0.1); self.point(ja[1][1])
        gs = at(T("15 years of Fed announcements (Gürkaynak, Sack and Swanson 2005)", 26, SOFT), 0, -0.4); self.until("study", offset=-0.1); self.play(FadeIn(gs), run_time=0.2); self.point(gs)
        p1 = panel(T("surprise 1", 26, SOFT), T("the rate today", 34, S_), S_, -3.2, -1.95, w=5.4, h=1.6); p2 = panel(T("surprise 2", 26, SOFT), T("the path ahead", 34, E_), E_, 3.2, -1.95, w=5.4, h=1.6)
        self.until("One", offset=-0.1); self.play(FadeIn(p1), run_time=0.2); self.point(p1[1][1]); self.until("other", offset=-0.1); self.play(FadeIn(p2), run_time=0.2); self.point(p2[1][1])
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        rb = VGroup(T("meeting B:", 34, SOFT), M("0", "-", "(-25)", "=", "+25", size=54)).arrange(RIGHT, buff=0.5); at(rb, 0, 1.0); rb[1][2].set_color(E_); rb[1][4].set_color(S_)
        rn = VGroup(T("actual", 24, SOFT).next_to(rb[1][0], DOWN, buff=0.3), T("expected", 24, E_).next_to(rb[1][2], DOWN, buff=0.3), T("surprise", 24, S_).next_to(rb[1][4], DOWN, buff=0.3))
        self.until("nothing", offset=-0.1); self.play(FadeIn(rb), FadeIn(rn), run_time=0.2); self.point(rb[1][0]); self.until("expected", offset=-0.1); self.point(rb[1][4], inputs=(rb[1][0], rb[1][2]))
        nw = at(T("Now you can split any decision: actual = expected + surprise.", 34, S_), 0, -1.0); self.until("Now", offset=-0.1); self.play(FadeIn(nw), run_time=0.2); self.point(nw)
        nx = at(T("Next: was it really the announcement that moved the price?", 30, SOFT), 0, -2.3); self.until("Next", offset=-0.1); self.play(FadeIn(nx), run_time=0.2); self.point(nx)
        self.hold(0.5)


class Window(Lesson):
    """C2 (note §3.1–3.7; lab lesson 2 Watch screen; lecture 1.9 clip 2). True effect −5 per point. Day: −5·0.2 = −1, jobs 0.5·(−2) = −1 → −2. Other news sd 1% a day,
    100 meetings, sd of surprises 0.1 → se √T: −5 ± 1.96√T: 1 day −7.0…−3.0, 25 days −14.8…4.8. Bank answers 0.2: months (e ±0.4, u ±2) x .4 0 0 −.4,
    a 0 −2 2 0, slope 0; same shocks on the day a 0 −4 4 0, slope −3.2/0.64 = −5. Leak −1.2 then −0.8. All illustrative."""
    TITLE = "One announcement in a noisy month"
    REF = "1.9 c2"
    STEPS = [
        "Puzzle: a surprise rise, and share prices end the month unchanged.",
        "Event study: the price just before, the price just after.",
        "The change has three parts: surprise, measured news, the rest.",
        "Other news piles up. The effect does not.",
        "The band around the estimate opens like a trumpet.",
        "Pause: would thousands of months give the right answer?",
        "No: within a month, the bank answers share prices.",
        "Four months: the regression says zero.",
        "Same shocks, one day: the regression finds the truth.",
        "Too short is a risk too: the news may leak out before.",
        "So show a short window and a longer one.",
        "Look at the moment, not at the month.",
    ]
    SAY = [
        "A central bank raises its rate by zero point four points, and nobody saw it coming. At the end of the month, share prices are exactly where they started. So the rise did nothing? In our story it did a lot. Each point of surprise costs share prices five percent. So why can't we see it?",
        "Don't look at the month. Look at the moment. Take the price just before the announcement, and the price just after. The time between them is called the window. This is an event study. Here, the index goes from five hundred to four hundred ninety. That's minus two percent.",
        "Now a different meeting. Share prices fall by two percent again. Is all of that the bank? The change has three parts. First, the surprise. This time it is only zero point two points. Times minus five, that makes minus one. Second, other news that we can measure. A bad report on jobs came out that day, two units worse than expected. Each unit costs half a percent, so that's another minus one. Third, the rest, which nobody measured. Say it's zero today. So only half of the fall was the bank.",
        "But the rest is rarely zero. Every day brings other news, and the longer the window, the more of it piles up. Say one day of news moves share prices by one percent, up or down. Over four days, it's two percent. Over nine days, three. Over twenty five days, five. It grows with the square root of the number of days. The effect of the announcement stays the same.",
        "Now estimate the effect with one hundred meetings. The truth is minus five. With a window of one day, the band goes from minus seven to minus three. Clearly below zero. But with twenty five days, it goes from minus fourteen point eight to plus four point eight. Zero is inside. The effect is still there. We just can't hear it.",
        "You could say, then let's take more data. With thousands of months, the noise would average out. Would the long window then find minus five? What do you think? Take three seconds.",
        "It would not. Because in a month, the bank can answer. When share prices fall by one percent, this bank lowers its rate by zero point two points. So the rate moves share prices, and share prices move the rate. Now a regression can't tell who moved whom.",
        "Here are four months. This is the bank's own move, and this is the other news. We don't see these two. We only see the rate, and share prices. Month one is our puzzle. The rise cost two percent, and good news brought two percent back. Now multiply the rate by share prices. Every product is zero. So the slope is zero. And a thousand months like these would say zero, too.",
        "Now take the same shocks, but only the day of the announcement. The decision is made. Share prices move after it, and the bank has no time to answer. So the rate is just the bank's own move. Multiply again. The sum is minus three point two. Divide by zero point six four, and you get minus five. That's the truth.",
        "So is shorter always better? No. Suppose a decision is worth minus two percent. But three days before, a newspaper writes about it, and share prices fall by one point two at once. On the day itself, only zero point eight is left. If everybody had known, the day would show nothing at all.",
        "And prices can fall on the day, and come back in the days after. A short window misses that. A longer window sees it, but it also catches more other news. That's why good studies show both, for example one day and five days.",
        "So why couldn't we see the rise? Because a month is long enough for other news, and for the bank to answer. Now you can check any event study. Ask how long the window is, and if the news was really new. Next, a real one. What did the European Central Bank do to expected inflation?",
    ]

    def construct(self):
        self.begin()
        S_, A_, N_ = WARM, BLUE_, SOFT
        e4, u4 = [.4, .4, -.4, -.4], [2, -2, 2, -2]
        am, xm = [(u - 5 * e) / 2 for e, u in zip(e4, u4)], [(e + .2 * u) / 2 for e, u in zip(e4, u4)]
        ad = [u - 5 * e for e, u in zip(e4, u4)]
        assert [round(v, 9) + 0 for v in xm] == [.4, 0, 0, -.4] and [round(v, 9) + 0 for v in am] == [0, -2, 2, 0] and [round(v, 9) + 0 for v in ad] == [0, -4, 4, 0]
        assert abs(sum(x * a for x, a in zip(e4, ad)) + 3.2) < 1e-9 and abs(sum(x * x for x in e4) - .64) < 1e-9
        rs = np.random.RandomState(3)

        # ---- 1. puzzle: a month of share prices ----
        self.play(*self.step(1), run_time=0.6)
        ax = Axes(x_range=[0, 22, 1], y_range=[-4, 4, 2], x_length=11, y_length=4.0, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, 0.3, -0.65)
        steps_ = rs.normal(0, .7, 22); day = 11; steps_[day - 1] = -2.0; path = np.concatenate([[0], np.cumsum(steps_)])
        drift = np.zeros(23); k_ = 0
        for i in range(1, 23):
            k_ += (i != day); drift[i] = k_ / 21
        path = path - path[-1] * drift
        assert abs(path[-1]) < 1e-9 and max(abs(path)) < 4
        pts = [ax.c2p(i, v) for i, v in enumerate(path)]
        seg = lambda a, b, col=A_, w=5: VMobject(color=col, stroke_width=w).set_points_as_corners(pts[a:b + 1])
        yl = T("share prices, % from the start", 24, A_).move_to(ax.c2p(0, 4) + UP * 0.25 + RIGHT * 2.0); xl = T("days of one month", 24, SOFT).move_to(ax.c2p(18.5, -3.4))
        ri = VGroup(DashedLine(ax.c2p(day, -3.9), ax.c2p(day, 2.5), color=S_, stroke_width=3), T("surprise: +0.4 points", 28, S_).move_to(ax.c2p(day, 3.0)))
        self.play(FadeIn(ax), FadeIn(yl), FadeIn(xl), run_time=0.2); s1 = seg(0, 22)
        self.until("raises", offset=-0.1); self.play(FadeIn(ri), run_time=0.25); self.point(ri[1])
        self.until("end", offset=-0.4); self.play(Create(s1), run_time=1.3); d0, d1 = Dot(pts[0], radius=0.12, color=INK), Dot(pts[-1], radius=0.12, color=INK)
        self.until("exactly", offset=-0.1); self.play(FadeIn(d0), FadeIn(d1), run_time=0.15); self.point(d1, inputs=(d0,))
        tr = at(T("truth in this story: −5% per point of surprise", 28, S_), 0.3, -3.25); self.until("Each", offset=-0.1); self.play(FadeIn(tr), run_time=0.2); self.point(tr)
        self.hold()

        # ---- 2. window ----
        self.play(*self.step(2), FadeOut(tr), FadeOut(self.ptr), *self._drop_inputs(), run_time=0.4); self.ptr = None
        mon = BraceBetweenPoints(ax.c2p(0, -4), ax.c2p(22, -4), color=SOFT); ml = T("the month", 24, SOFT).next_to(mon, DOWN, buff=0.08)
        self.until("month", offset=-0.1); self.play(FadeIn(mon), FadeIn(ml), xl.animate.set_opacity(0), run_time=0.2)
        zone = Rectangle(width=ax.c2p(1, 0)[0] - ax.c2p(0, 0)[0], height=3.2, color=S_, fill_color=S_, fill_opacity=0.25, stroke_width=0).move_to(ax.c2p(day - .5, -0.7)).set_z_index(-1)
        self.until("moment", offset=-0.1); self.play(FadeOut(mon), FadeOut(ml), FadeIn(zone), s1.animate.set_stroke(opacity=0.3), run_time=0.3); hot = seg(day - 1, day, S_, 8); self.play(FadeIn(hot), run_time=0.15)
        b_, a_ = Dot(pts[day - 1], radius=0.13, color=INK), Dot(pts[day], radius=0.13, color=INK)
        tb = VGroup(T("just before: 500", 32), T("just after: 490", 32), M("100 \\times \\frac{490 - 500}{500} = -2\\%", size=42, color=S_)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        pn = RoundedRectangle(width=tb.width + 0.5, height=tb.height + 0.5, corner_radius=0.15, color=SOFT, fill_color=PANEL, fill_opacity=1, stroke_width=2).move_to(tb).set_z_index(-1); gp = VGroup(pn, tb).move_to([4.3, -2.1, 0])
        self.until("before", offset=-0.1); self.play(FadeIn(b_), run_time=0.15); self.point(b_); self.until("after", offset=-0.1); self.play(FadeIn(a_), run_time=0.15); self.point(a_)
        wl = T("window", 30, S_).next_to(zone, LEFT, buff=0.25).shift(DOWN * 1.35); self.until("window", offset=-0.1); self.play(FadeIn(wl), run_time=0.2); self.point(wl)
        self.until("five", offset=-0.1); self.play(FadeIn(pn), FadeIn(tb[0]), s1.animate.set_stroke(opacity=0.12), run_time=0.2); self.point(tb[0]); self.until("four", offset=-0.1); self.play(FadeIn(tb[1]), run_time=0.15); self.point(tb[1]); self.until("minus", offset=-0.1); self.play(FadeIn(tb[2]), run_time=0.15); self.point(tb[2], inputs=(tb[0], tb[1]))
        self.hold()

        # ---- 3. equation ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        eq = at(M("\\Delta a", "=", "\\alpha\\,\\Delta x", "+", "z", "+", "\\varepsilon", size=64), 0, 1.25); eq[0].set_color(A_); eq[2].set_color(S_); eq[4].set_color(OK)
        nm = VGroup(*[T(s, 24, c).next_to(eq[k], DOWN, buff=0.3) for s, c, k in (("change", A_, 0), ("surprise", S_, 2), ("news we", OK, 4), ("the rest", SOFT, 6))]); nm[2].become(VGroup(T("measured", 24, OK), T("news", 24, OK)).arrange(DOWN, buff=0.13).next_to(eq[4], DOWN, buff=0.3)); nm[0].align_to(nm[1], UP); nm[3].align_to(nm[1], UP); nm[2].align_to(nm[1], UP)
        nm[1].shift(LEFT * 0.1); nm[3].shift(RIGHT * 0.45)
        rows = VGroup(VGroup(T("surprise", 30, S_), M("-5 \\times 0.2", "=", "-1", size=46)), VGroup(T("jobs report: −2 units", 30, OK), M("0.5 \\times (-2)", "=", "-1", size=46)), VGroup(T("the rest", 30, SOFT), M("0", size=46)), VGroup(T("change", 30, A_), M("-2\\%", size=46, color=A_)))
        for k, r in enumerate(rows): r[0].move_to([-2.4, -0.7 - 0.72 * k, 0]).align_to([-3.6, 0, 0], LEFT); r[1].move_to([2.2, -0.7 - 0.72 * k, 0]).align_to([4.6, 0, 0], RIGHT)
        dm = at(T("a different meeting: surprise +0.2 points, share prices −2%", 26, SOFT), 0, 2.05); self.until("different", offset=-0.1); self.play(FadeIn(dm), run_time=0.2); self.point(dm)
        self.until("three", offset=-0.2); self.play(FadeIn(eq), run_time=0.25); self.point(eq[2:7]); self.until("surprise", offset=-0.1); self.play(FadeIn(nm[1]), FadeIn(rows[0][0]), run_time=0.15); self.point(eq[2])
        self.until("zero", offset=-0.1); self.play(FadeIn(rows[0][1][0]), run_time=0.15); self.point(rows[0][1][0]); self.until("minus", 2, offset=-0.1); self.play(FadeIn(rows[0][1][1:]), run_time=0.15); self.point(rows[0][1][2], inputs=(rows[0][1][0],))
        self.until("news", offset=-0.1); self.play(FadeIn(nm[2]), run_time=0.15); self.point(eq[4]); self.until("report", offset=-0.1); self.play(FadeIn(rows[1][0]), FadeIn(rows[1][1][0]), run_time=0.15); self.point(rows[1][0]); self.until("units", offset=-0.1); self.point(rows[1][1][0]); self.until("another", offset=-0.1); self.play(FadeIn(rows[1][1][1:]), run_time=0.15); self.point(rows[1][1][2], inputs=(rows[1][1][0],))
        self.until("rest", offset=-0.1); self.play(FadeIn(nm[3]), FadeIn(rows[2][0]), run_time=0.15); self.point(eq[6]); self.until("zero", 2, offset=-0.1); self.play(FadeIn(rows[2][1]), run_time=0.15); self.point(rows[2][1])
        self.until("half", 2, offset=-0.3); self.play(FadeIn(rows[3]), FadeIn(nm[0]), run_time=0.15); self.point(rows[0][1][2], inputs=(rows[3][1],))
        self.hold()

        # ---- 4. news piles up ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        Ts, sd = [1, 4, 9, 25], [1, 2, 3, 5]; cx = [-4.6, -1.9, 0.8, 3.5]; base, u_ = -2.35, 0.62
        bl = Line([-6, base, 0], [6.2, base, 0], color=SOFT, stroke_width=3)
        bars = [Rectangle(width=1.0, height=v * u_, fill_color=A_, fill_opacity=0.85, stroke_width=0).move_to([c + .3, base + v * u_ / 2, 0]).set_z_index(-1) for v, c in zip(sd, cx)]
        eff = [Rectangle(width=0.5, height=0.5 * u_, fill_color=S_, fill_opacity=0.95, stroke_width=0).move_to([c - .55, base + 0.25 * u_, 0]).set_z_index(-1) for c in cx]
        nd = [T(s, 26, SOFT).move_to([c, base - 0.35, 0]) for s, c in zip(("1 day", "4 days", "9 days", "25 days"), cx)]; vs = [T(f"{v}%", 32, A_).next_to(b, UP, buff=0.1) for v, b in zip(sd, bars)]
        lg = VGroup(VGroup(Square(0.25, fill_color=A_, fill_opacity=0.85, stroke_width=0), T("other news, typical size", 26, A_)).arrange(RIGHT, buff=0.15), VGroup(Square(0.25, fill_color=S_, fill_opacity=0.95, stroke_width=0), T("effect of a surprise of 0.1 points: 0.5%", 26, S_)).arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.2, aligned_edge=LEFT); lg.move_to([-2.7, 1.25, 0])
        rt = M("\\sqrt{\\text{days}} \\times 1\\%", size=46, color=A_).move_to([-2.0, 0.1, 0])
        self.play(FadeIn(bl), FadeIn(lg[0]), run_time=0.2); self.until("one", offset=-0.1); self.play(FadeIn(bars[0]), FadeIn(vs[0]), FadeIn(nd[0]), run_time=0.2); self.point(vs[0])
        for w, o, k in (("four", 1, 1), ("nine", 1, 2), ("twenty", 1, 3)):
            self.until(w, o, offset=-0.1); self.play(FadeIn(nd[k]), GrowFromEdge(bars[k], DOWN), FadeIn(vs[k]), run_time=0.3); self.point(vs[k], inputs=(nd[k],))
        self.until("root", offset=-0.3); self.play(FadeIn(rt), run_time=0.2); self.point(rt); self.until("effect", offset=-0.1); self.play(FadeIn(lg[1]), *[FadeIn(e) for e in eff], run_time=0.25); self.point(lg[1], inputs=tuple(eff))
        self.hold()

        # ---- 5. trumpet ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        ax5 = Axes(x_range=[0, 26, 5], y_range=[-16, 6, 5], x_length=8.2, y_length=4.5, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax5, -1.6, -0.75)
        zero = ax5.get_x_axis(); yt = VGroup(*[M(str(v), size=30, color=SOFT).move_to(ax5.c2p(0, v) + LEFT * 0.4) for v in (5, 0, -5, -10, -15)]); xt = VGroup(*[M(str(v), size=30, color=SOFT).move_to(ax5.c2p(v, -16) + DOWN * 0.12) for v in (1, 5, 10, 15, 20, 25)])
        xn = T("window, days", 24, SOFT).move_to(ax5.c2p(13, -16) + DOWN * 0.45); yn = T("estimated effect of one point, %", 24, SOFT).move_to(ax5.c2p(0, 6) + RIGHT * 2.35 + UP * 0.18)
        g = np.linspace(1, 25, 60); up = [ax5.c2p(t, -5 + 1.96 * t ** .5) for t in g]; lo = [ax5.c2p(t, -5 - 1.96 * t ** .5) for t in g]
        band = Polygon(*up, *lo[::-1], color=ORANGE_, fill_color=ORANGE_, fill_opacity=0.25, stroke_width=2).set_z_index(-1); tl = DashedLine(ax5.c2p(0, -5), ax5.c2p(25.5, -5), color=S_, stroke_width=3)
        card = VGroup(M("-5 \\pm 1.96 \\times \\sqrt{\\text{days}}", size=36), M("1:\\ -5 \\pm 1.96", size=36), M("-7.0 \\text{ to } -3.0", size=38, color=OK), M("25:\\ -5 \\pm 1.96 \\times 5", size=36), M("-14.8 \\text{ to } +4.8", size=38, color=BAD)).arrange(DOWN, buff=0.3).move_to([5.0, -0.75, 0])
        why = VGroup(T("100 meetings,", 24, SOFT), T("surprises ±0.1 points:", 24, SOFT), T("standard error √days", 24, SOFT)).arrange(DOWN, buff=0.12).next_to(card, UP, buff=0.3)
        vb = lambda t, c: Line(ax5.c2p(t, -5 - 1.96 * t ** .5), ax5.c2p(t, -5 + 1.96 * t ** .5), color=c, stroke_width=9)
        self.play(FadeIn(ax5), FadeIn(yt), FadeIn(xt), FadeIn(xn), FadeIn(yn), run_time=0.25); self.until("truth", offset=-0.1); self.play(Create(tl), FadeIn(why), run_time=0.3); self.point(yt[2])
        v1, v25 = vb(1, OK), vb(25, BAD); self.until("band", offset=-0.2); self.play(FadeIn(v1), FadeIn(card[0]), run_time=0.15); self.point(card[0]); self.until("seven", offset=-0.2); self.play(FadeIn(card[1]), FadeIn(card[2]), run_time=0.15); self.point(card[2], inputs=(card[1], v1))
        self.until("twenty", offset=-0.5); self.play(FadeIn(band), run_time=0.6); self.play(FadeIn(v25), FadeIn(card[3]), run_time=0.15); self.until("fourteen", offset=-0.2); self.play(FadeIn(card[4]), run_time=0.15); self.point(card[4], inputs=(card[3], v25))
        self.until("Zero", 2, offset=-0.1); zd = Dot(ax5.c2p(25, 0), radius=0.13, color=INK); self.play(FadeIn(zd), run_time=0.1); self.point(zd); self.until("effect", 2, offset=-0.1); self.point(tl)
        self.hold()

        # ---- 6. pause ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        q = VGroup(T("window: one month", 36), T("data: thousands of months", 36, A_), T("Does the estimate go to −5?", 40, S_)).arrange(DOWN, buff=0.55); at(q, 0, -0.3)
        self.until("more", offset=-0.1); self.play(FadeIn(q[1]), run_time=0.2); self.point(q[1]); self.until("long", offset=-0.1); self.play(FadeIn(q[0]), run_time=0.2); self.point(q[0]); self.until("find", offset=-0.1); self.play(FadeIn(q[2]), run_time=0.2); self.point(q[2])
        self.hold(-0.3); self.countdown(3, where=np.array([0, -2.7, 0]))

        # ---- 7. two-way ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        bx = lambda s, x, c: VGroup(RoundedRectangle(width=3.6, height=1.3, corner_radius=0.2, color=c, fill_color=PANEL, fill_opacity=1, stroke_width=3).set_z_index(-1), T(s, 34, c)).move_to([x, 0.1, 0])
        R, P_ = bx("bank's rate", -4.0, S_), bx("share prices", 4.0, A_)
        a1 = CurvedArrow([-2.3, 0.85, 0], [2.3, 0.85, 0], angle=-0.9, color=INK, stroke_width=5); a2 = CurvedArrow([2.3, -0.65, 0], [-2.3, -0.65, 0], angle=-0.9, color=BAD, stroke_width=5)
        t1 = T("−5% per point", 28).move_to([0, 1.35, 0]); t2 = VGroup(T("the answer: 0.2 points per 1%", 28, BAD)).move_to([0, -1.15, 0]).shift(UP * 0.05)
        t1.move_to([0, 1.75, 0]); t2.move_to([0, -1.6, 0])
        self.play(FadeIn(R), FadeIn(P_), run_time=0.25); self.until("answer", offset=-0.2); self.play(Create(a2), run_time=0.35); self.until("fall", offset=-0.1); self.point(P_[1]); self.until("lowers", offset=-0.1); self.play(FadeIn(t2), run_time=0.15); self.point(R[1], inputs=(t2,))
        self.until("rate", 2, offset=-0.1); self.play(Create(a1), FadeIn(t1), run_time=0.35); self.point(t1); self.until("move", offset=-0.1); self.point(t2)
        en = at(T("the name: endogeneity", 34, S_), 0, -2.85); self.until("regression", offset=-0.1); self.play(FadeIn(en), run_time=0.2); self.point(en)
        self.hold()

        # ---- 8. months ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        n_ = lambda v: (f"{round(v, 1):g}").replace("-", "{-}")
        hd = ["\\text{month}", "\\text{bank's own}", "\\text{other news}", "\\text{rate}", "\\text{shares}", "\\text{product}"]
        tb8 = Table([hd] + [[f"{i + 1}", n_(e4[i]), n_(u4[i]), n_(xm[i] + 0.0), n_(am[i] + 0.0), "0"] for i in range(4)], widths=[1.6, 2.4, 2.4, 1.7, 1.8, 2.0], row_h=0.72, size=44, head_size=36); at(tb8, 0, 0.15); C8 = [tb8.column(k) for k in range(6)]; r4 = range(1, 5)
        for r in range(5): tb8.cells[r][3].set_color(S_); tb8.cells[r][4].set_color(A_)
        eqs = at(M("\\text{rate} = \\text{own} + 0.2 \\times \\text{shares}", "\\qquad", "\\text{shares} = -5 \\times \\text{rate} + \\text{news}", size=34, color=SOFT), 0, -1.95)
        self.play(FadeIn(C8[0]), FadeIn(tb8.rule), run_time=0.2); self.until("own", offset=-0.2); self.play(FadeIn(C8[1]), run_time=0.15); self.point(tb8.column(1, r4)); self.until("other", offset=-0.1); self.play(FadeIn(C8[2]), run_time=0.15); self.point(tb8.column(2, r4))
        hid = T("hidden from us", 24, SOFT).next_to(VGroup(tb8.cells[0][1], tb8.cells[0][2]), UP, buff=0.18); self.until("don't", offset=-0.1); self.play(FadeIn(hid), run_time=0.15); self.point(hid)
        self.until("rate", offset=-0.1); self.play(FadeIn(C8[3]), FadeIn(eqs), run_time=0.15); self.point(tb8.column(3, r4)); self.until("share", offset=-0.1); self.play(FadeIn(C8[4]), run_time=0.15); self.point(tb8.column(4, r4))
        K = tb8.cells; pz = M("-5 \\times 0.4 = -2", "\\qquad", "-2 + 2 = 0", size=38).move_to([0, -2.65, 0]); self.until("one", offset=-0.1); self.point(tb8.row(1)[0:5]); self.until("cost", offset=-0.1); self.play(FadeIn(pz[0]), run_time=0.15); self.point(pz[0], inputs=(K[1][3],)); self.until("good", offset=-0.1); self.play(FadeIn(pz[2]), run_time=0.15); self.point(pz[2], inputs=(K[1][2], K[1][4]))
        self.until("multiply", offset=-0.1); self.play(FadeIn(C8[5]), run_time=0.2); self.point(tb8.column(5, r4), inputs=(tb8.column(3, r4), tb8.column(4, r4)))
        sl = M("\\text{slope} = \\frac{0 + 0 + 0 + 0}{0.16 + 0 + 0 + 0.16} = 0", size=40, color=BAD).move_to([0, -2.95, 0]); self.until("slope", offset=-0.2); self.play(FadeOut(pz[0]), FadeOut(pz[2]), FadeIn(sl), run_time=0.2); self.point(sl, inputs=(tb8.column(5, r4),))
        self.hold()

        # ---- 9. the day ----
        self.play(*self.step(9), FadeOut(sl), FadeOut(eqs), FadeOut(self.ptr), *self._drop_inputs(), run_time=0.4); self.ptr = None
        self.until("day", offset=-0.1); dn = T("day", 26, SOFT).move_to(K[0][0]); old = VGroup(C8[3][1:], C8[4][1:], C8[5][1:]); self.play(FadeOut(C8[0][0]), FadeIn(dn), old.animate.set_opacity(0.25), run_time=0.25)
        eq9 = at(M("\\text{rate} = \\text{own}", "\\qquad", "\\text{shares} = -5 \\times \\text{own} + \\text{news}", size=36, color=SOFT), 0, -2.0)
        self.until("no", offset=-0.2); self.play(FadeIn(eq9[0]), FadeIn(eq9[2]), run_time=0.2); self.point(eq9[0])
        nr = [M(n_(e4[i]), size=44, color=S_).move_to(K[i + 1][3]) for i in range(4)]; na = [M(n_(ad[i] + 0.0), size=44, color=A_).move_to(K[i + 1][4]) for i in range(4)]; npd = [M(s, size=44).move_to(K[i + 1][5]) for i, s in enumerate(("0", "-1.6", "-1.6", "0"))]
        self.until("just", offset=-0.1); self.play(FadeOut(C8[3][1:]), *[FadeIn(m) for m in nr], run_time=0.25); self.point(VGroup(*nr), inputs=(tb8.column(1, r4),)); self.play(FadeOut(C8[4][1:]), *[FadeIn(m) for m in na], run_time=0.25)
        self.until("Multiply", offset=-0.1); self.play(FadeOut(C8[5][1:]), *[FadeIn(m) for m in npd], run_time=0.25); self.point(VGroup(*npd), inputs=(VGroup(*nr), VGroup(*na)))
        s9 = M("\\text{slope} = \\frac{-1.6 - 1.6}{4 \\times 0.4^2}", "= \\frac{-3.2}{0.64}", "= -5", size=42).move_to([0, -2.85, 0]); s9[2].set_color(OK)
        self.until("sum", offset=-0.2); self.play(FadeIn(s9[0]), run_time=0.15); self.point(s9[0], inputs=(VGroup(*npd),)); self.until("Divide", offset=-0.1); self.play(FadeIn(s9[1]), run_time=0.15); self.point(s9[1], inputs=(s9[0],)); self.until("five", offset=-0.3); self.play(FadeIn(s9[2]), run_time=0.15); self.point(s9[2], inputs=(s9[1],))
        self.hold()

        # ---- 10. leak ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        axl = Axes(x_range=[-5, 5, 1], y_range=[-2.6, .6, 1], x_length=10.4, y_length=3.8, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(axl, 0.2, -0.7)
        axl.get_y_axis().set_opacity(0)
        pl = lambda vals, c, w=6: VMobject(color=c, stroke_width=w).set_points_as_corners([axl.c2p(x, y) for x, y in vals])
        yb = VGroup(*[M(s, size=32, color=SOFT).move_to(axl.c2p(-5, v) + LEFT * 0.45) for v, s in ((0, "0"), (-1.2, "-1.2"), (-2, "-2"))]); ylab = T("share prices, %", 24, A_).move_to(axl.c2p(-4.2, .55))
        win = Rectangle(width=axl.c2p(.5, 0)[0] - axl.c2p(-.5, 0)[0], height=3.5, fill_color=S_, fill_opacity=0.2, stroke_width=0).move_to(axl.c2p(0, -1.1)).set_z_index(-1); wt = T("one-day window", 24, S_).move_to(axl.c2p(0, .55))
        dl = VGroup(T("3 days before", 24, SOFT).move_to(axl.c2p(-3, -2.85)), T("announcement", 24, SOFT).move_to(axl.c2p(0, -2.85)), T("4 days later", 24, SOFT).move_to(axl.c2p(4, -2.85)))
        p0 = pl([(-5, 0), (0, 0), (0, -2), (5, -2)], SOFT, 4); p1a, p1b = pl([(-5, 0), (-3, 0), (-3, -1.2), (0, -1.2)], A_), pl([(0, -1.2), (0, -2), (5, -2)], A_)
        self.play(FadeIn(axl), FadeIn(yb[0]), FadeIn(ylab), FadeIn(win), FadeIn(wt), FadeIn(dl[1]), run_time=0.25); self.until("minus", offset=-0.2); self.play(FadeIn(yb[2]), Create(p0), run_time=0.4); self.point(yb[2])
        self.until("three", offset=-0.1); self.play(FadeIn(dl[0]), run_time=0.15); self.point(dl[0]); self.until("newspaper", offset=-0.1); self.play(p0.animate.set_stroke(opacity=0.3), Create(p1a), run_time=0.7); lk = T("−1.2", 32, A_).move_to(axl.c2p(-3.55, -.6)); self.until("one", offset=-0.1); self.play(FadeIn(yb[1]), FadeIn(lk), run_time=0.15); self.point(lk)
        self.until("day", offset=-0.1); self.play(Create(p1b), run_time=0.4); ld = T("−0.8", 32, S_).move_to(axl.c2p(.6, -1.6)); self.until("point", 2, offset=-0.3); self.play(FadeIn(ld), run_time=0.15); self.point(ld, inputs=(yb[2], lk))
        nk = T("all known: 0 on the day", 28, S_).move_to(axl.c2p(3.0, -.8)); self.until("everybody", offset=-0.1); self.play(FadeIn(nk), run_time=0.2); self.until("nothing", offset=-0.1); self.point(nk)
        self.hold()

        # ---- 11. reversal ----
        self.play(*self.step(11), *[FadeOut(m) for m in (p0, p1a, p1b, lk, ld, nk, dl[0], yb[1])], FadeOut(self.ptr), *self._drop_inputs(), run_time=0.4); self.ptr = None
        q1 = pl([(-5, 0), (0, 0), (0, -2)], A_); q2 = pl([(0, -2), (1, -1.7), (2, -1.4), (3, -1.05), (4, -.8), (5, -.8)], A_); y8 = M("-0.8", size=32, color=SOFT).move_to(axl.c2p(-5, -.8) + LEFT * 0.45)
        self.until("fall", offset=-0.1); self.play(Create(q1), run_time=0.5); r1 = T("1 day: −2", 28, S_).move_to(axl.c2p(-1.45, -1.75)); self.play(FadeIn(r1), run_time=0.15); self.point(r1)
        self.until("back", offset=-0.2); self.play(Create(q2), FadeIn(dl[2]), run_time=0.9); self.until("longer", offset=-0.1); wd = Rectangle(width=axl.c2p(4.5, 0)[0] - axl.c2p(-.5, 0)[0], height=3.5, fill_color=OK, fill_opacity=0.13, stroke_width=0).move_to(axl.c2p(2, -1.1)).set_z_index(-2)
        r2 = T("5 days: −0.8", 28, OK).move_to(axl.c2p(3.0, -.4)); self.play(FadeIn(wd), FadeIn(r2), FadeIn(y8), run_time=0.3); self.point(r2); self.until("both", offset=-0.1); self.point(r1, inputs=(r2,))
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        w1 = VGroup(T("a month:", 36, SOFT), T("other news, and the bank answers", 36, BAD)).arrange(RIGHT, buff=0.4); w2 = VGroup(T("a day:", 36, SOFT), T("little other news, no time to answer", 36, OK)).arrange(RIGHT, buff=0.4); g12 = VGroup(w1, w2).arrange(DOWN, buff=0.45, aligned_edge=LEFT); at(g12, 0, 0.95)
        self.until("month", offset=-0.1); self.play(FadeIn(w1), run_time=0.2); self.point(w1[1]); self.play(FadeIn(w2), run_time=0.2)
        nw = at(VGroup(T("Now you can check any event study:", 34, S_), T("How long is the window? Was it really news?", 34, S_)).arrange(DOWN, buff=0.25), 0, -0.95); self.until("Now", offset=-0.1); self.play(FadeIn(nw), run_time=0.2); self.point(nw)
        nx = at(T("Next: a real one. The European Central Bank and expected inflation.", 30, SOFT), 0, -2.3); self.until("Next", offset=-0.1); self.play(FadeIn(nx), run_time=0.2); self.point(nx)
        self.hold(0.5)


class Ecb(Lesson):
    """C3 (note §4.2–4.8; lab lesson 3 Watch screen; lecture 1.9 clip 3). Swap 2% a year for 5 years on 100: 10.41 vs 12 (illustrative). Dummy table A 0,0,1,0,0,1,0,0;
    changes 1,−1,4,0,1,2,−1,0 → quiet 0, announcement 3. √(1/10 + 1/1295) = 0.317. Real: Moessner 2015 Table 2 (1 day 2.177, 1.704; 5 days 3.022*, 2.587**),
    Table 3, 1 day (first 5.049**, 4.711***; other 0.222, −0.342); (4·5.05 + 6·0.22)/10 = 2.15 (Table 2: 2.177)."""
    TITLE = "Did the ECB scare people about inflation?"
    REF = "1.9 c3"
    STEPS = [
        "Puzzle: a bank buys bonds with new money. Do people lose trust?",
        "An inflation swap shows what the market expects.",
        "One day, one change: basis points of expected inflation.",
        "The announcement has no size, so it becomes a 0 or a 1.",
        "Eight days: compare the two averages.",
        "The regression line joins the two averages.",
        "Pause: what if we throw the quiet days away?",
        "Quiet days show what is normal. But ten events are few.",
        "The real numbers: small, and clearer over five days.",
        "Significant is not the same as large.",
        "A first announcement is the most likely to be news.",
        "No sign of lost trust, and once more: ask what was news.",
    ]
    SAY = [
        "In two thousand nine, in the middle of the financial crisis, the European Central Bank began to announce that it would buy bonds, with newly created money. Many people worried. If a bank creates that much money, will anyone still believe in low inflation? Nobody can look into people's heads. So how could we find out?",
        "We look at a bet. It is called an inflation swap. Ana pays a fixed rate, two percent a year for five years. On one hundred euros, that makes ten point four one. Bruno pays what inflation turns out to be. If prices rise by twelve percent, he pays twelve, and Ana wins. If most people expected more than two percent, everybody would want to be Ana, and the fixed rate would go up. So the fixed rate shows what the market expects.",
        "And this rate has a new value every day. Say it goes from two point zero zero percent to two point zero three. That's a change of three basis points. Now we can do an event study.",
        "But there is a problem. In our last clips, a surprise had a size. How large is the sentence, we will buy bonds? There is no number for that. So we only ask, was there an announcement, yes or no? One for yes, zero for no. That is called a dummy variable. In the equation, alpha is the change on a normal day, and beta is what an announcement adds.",
        "Here are eight days. Two of them had an announcement. On those days, expected inflation rose by four and by two. The average is three. On the six quiet days, the changes add up to zero, so the average is zero. The difference is three.",
        "Now draw the same eight days. Quiet days on the left, at zero. Announcement days on the right, at one. Least squares looks for the best line. On each side, the best single number is the average. So the line joins the two averages. It starts at zero, that's alpha. And it climbs by three, that's beta. A dummy's coefficient is simply a difference of two averages.",
        "The real study has one thousand three hundred and five days, and only ten announcements. So most of the days are quiet. What happens if we throw the quiet days away? Take three seconds.",
        "Then every day has a one, and we can draw any line we like through that point. We would not know what is normal. So the quiet days are needed. But look at the uncertainty. The standard error is the noise of one day, times this square root. One over ten is large. One over one thousand two hundred ninety five is almost nothing. So the uncertainty comes from the ten announcements.",
        "Here are the real numbers, from Richhild Moessner's study. On the day itself, expected inflation rose by two point two basis points over five years, and one point seven over ten years. No stars, so we cannot rule out zero. In a five-day window, it's three point zero, with one star, and two point six, with two stars. Two stars mean significant at five percent.",
        "So was it a disaster? Look at the size. Three basis points means that two percent becomes two point zero three percent. That is tiny. A star says that it's probably not luck. It does not say that it's large.",
        "But wait. Only surprises count. A program is most likely to be news when it is announced for the first time. So the study splits the ten days. Four were the first announcement of a new purchase program. There, expected inflation rose by five point zero on the day, with two stars. The other six were follow-ups, or other measures, such as long loans to banks. There, it rose only by zero point two. Mix four large ones and six small ones, and you get about two point two. The single dummy mixed two very different groups.",
        "So did the bank scare people about inflation? Hardly. Expected inflation moved by a few hundredths of a point, and mostly when a purchase program was announced for the first time. Now you can read a table with a dummy. Ask what the zero stands for, how many ones there are, and if they were news. Next, the exam question. What does a promise of low rates do to share prices?",
    ]

    def construct(self):
        self.begin()
        S_, A_ = WARM, BLUE_
        ch = [1, -1, 4, 0, 1, 2, -1, 0]; an = [0, 0, 1, 0, 0, 1, 0, 0]
        q_ = [c for c, a in zip(ch, an) if not a]; e_ = [c for c, a in zip(ch, an) if a]
        assert sum(q_) == 0 and sum(e_) / 2 == 3 and round(100 * 1.02 ** 5 - 100, 2) == 10.41
        assert round((.1 + 1 / 1295) ** .5, 3) == .317 and round((4 * 5.05 + 6 * .22) / 10, 2) == 2.15

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        bank = VGroup(RoundedRectangle(width=3.6, height=1.3, corner_radius=0.2, color=S_, fill_color=PANEL, fill_opacity=1, stroke_width=3).set_z_index(-1), T("ECB", 40, S_)).move_to([-4.2, 0.9, 0])
        mk = VGroup(RoundedRectangle(width=3.6, height=1.3, corner_radius=0.2, color=A_, fill_color=PANEL, fill_opacity=1, stroke_width=3).set_z_index(-1), T("bond owners", 34, A_)).move_to([4.2, 0.9, 0])
        a1 = Arrow([-2.3, 1.25, 0], [2.3, 1.25, 0], color=S_, stroke_width=6, buff=0.05); a2 = Arrow([2.3, 0.55, 0], [-2.3, 0.55, 0], color=A_, stroke_width=6, buff=0.05)
        t1 = T("new money", 28, S_).move_to([0, 1.6, 0]); t2 = T("bonds", 28, A_).move_to([0, 0.2, 0]); yr = T("2009", 30, SOFT).next_to(bank, UP, buff=0.2)
        self.until("thousand", offset=-0.1); self.play(FadeIn(yr), run_time=0.2); self.until("European", offset=-0.1); self.play(FadeIn(bank), run_time=0.2); self.point(bank[1])
        self.until("buy", offset=-0.2); self.play(FadeIn(mk), GrowArrow(a2), FadeIn(t2), run_time=0.3); self.point(t2); self.until("newly", offset=-0.1); self.play(GrowArrow(a1), FadeIn(t1), run_time=0.3); self.point(t1)
        q = at(T("Do people still believe in about 2% inflation?", 38), 0, -1.2); self.until("believe", offset=-0.2); self.play(FadeIn(q), run_time=0.2); self.point(q)
        h = at(T("How could we see that?", 34, S_), 0, -2.3); self.until("how", offset=-0.1); self.play(FadeIn(h), run_time=0.2); self.point(h)
        self.hold()

        # ---- 2. swap ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        hd = at(T("a deal for 5 years, on €100 (illustrative)", 26, SOFT), 0, 1.95)
        row = lambda y, who, what, calc, val, c: VGroup(T(who, 36, c).move_to([-5.6, y, 0]), T(what, 30).move_to([-2.4, y, 0]), M(calc, size=42).move_to([2.0, y, 0]), M(val, size=46, color=c).move_to([5.2, y, 0]))
        ra = row(1.0, "Ana", "pays 2% a year", "100 \\times 1.02^5 - 100", "10.41", S_); rb = row(0.0, "Bruno", "pays inflation: +12%", "112 - 100", "12.00", A_)
        self.until("swap", offset=-0.2); self.play(FadeIn(hd), run_time=0.2); self.until("Ana", offset=-0.1); self.play(FadeIn(ra[:2]), run_time=0.2); self.point(ra[1])
        self.until("ten", offset=-0.2); self.play(FadeIn(ra[2:]), run_time=0.2); self.point(ra[3], inputs=(ra[2],)); self.until("Bruno", offset=-0.1); self.play(FadeIn(rb[0]), FadeIn(rb[1]), run_time=0.2); self.point(rb[1])
        self.until("twelve", 2, offset=-0.2); self.play(FadeIn(rb[2:]), run_time=0.2); self.point(rb[3], inputs=(rb[2],)); w = at(T("Ana wins: 12.00 − 10.41 = 1.59", 32, OK), 0, -0.95); self.until("wins", offset=-0.1); self.play(FadeIn(w), run_time=0.2); self.point(w, inputs=(ra[3], rb[3]))
        m1 = at(T("many expect more than 2%  →  all want to be Ana  →  the fixed rate rises", 29), 0, -1.95); self.until("everybody", offset=-0.3); self.play(FadeIn(m1), run_time=0.2); self.point(m1)
        m2 = at(T("fixed rate ≈ inflation that the market expects", 36, S_), 0, -2.85); self.until("shows", offset=-0.3); self.play(FadeIn(m2), run_time=0.2); self.point(m2)
        self.hold()

        # ---- 3. one change ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        ax = Axes(x_range=[0, 10, 1], y_range=[1.96, 2.06, .02], x_length=9.6, y_length=3.7, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -1.2, -0.7)
        v = [2.0, 2.01, 1.995, 2.005, 2.0, 2.03, 2.035, 2.025, 2.03, 2.035]; pts = [ax.c2p(i + .5, y) for i, y in enumerate(v)]
        yl = VGroup(*[M(f"{y:.2f}\\%", size=30, color=SOFT).move_to(ax.c2p(0, y) + LEFT * 0.65) for y in (1.98, 2.00, 2.03)]); nm = T("fixed rate of the swap, day by day", 26, A_).move_to(ax.c2p(2.8, 2.064)); xn = T("days", 24, SOFT).move_to(ax.c2p(9.4, 1.952) + DOWN * 0.05)
        ln = VMobject(color=A_, stroke_width=5).set_points_as_corners(pts); ds = VGroup(*[Dot(p, radius=0.09, color=A_) for p in pts])
        self.play(FadeIn(ax), FadeIn(yl[:2]), FadeIn(nm), FadeIn(xn), run_time=0.25); self.until("every", offset=-0.4); self.play(Create(ln), FadeIn(ds), run_time=1.0)
        self.until("zero", offset=-0.2); self.point(ds[4], inputs=(yl[1],)); self.until("three", offset=-0.3); self.play(FadeIn(yl[2]), run_time=0.15); self.point(ds[5], inputs=(yl[2],))
        c3 = VGroup(M("2.03 - 2.00", size=42), M("= 0.03 \\text{ points}", size=42), M("= 3 \\text{ basis points}", size=42, color=S_)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([5.3, -0.4, 0]); c3.shift(RIGHT * (6.75 - c3.get_right()[0]))
        self.until("change", offset=-0.2); self.play(FadeIn(c3[:2]), run_time=0.15); self.until("three", 2, offset=-0.1); self.play(FadeIn(c3[2]), run_time=0.15); self.point(c3[2], inputs=(c3[0],))
        self.hold()

        # ---- 4. dummy ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        o1 = at(T("before: surprise = 10 basis points", 32, SOFT), 0, 1.75); o2 = at(T("now: “We will buy bonds.”  Size = ?", 36, S_), 0, 0.95)
        self.until("size", offset=-0.4); self.play(FadeIn(o1), run_time=0.2); self.point(o1); self.until("sentence", offset=-0.1); self.play(FadeIn(o2), run_time=0.2); self.point(o2)
        d = VGroup(VGroup(M("A = 1", size=50, color=S_), T("announcement", 30)).arrange(RIGHT, buff=0.35), VGroup(M("A = 0", size=50, color=SOFT), T("quiet day", 30)).arrange(RIGHT, buff=0.35)).arrange(RIGHT, buff=1.5); at(d, 0, 0.0)
        self.until("One", offset=-0.1); self.play(FadeIn(d[0]), run_time=0.15); self.point(d[0]); self.until("zero", offset=-0.1); self.play(FadeIn(d[1]), run_time=0.15); self.point(d[1])
        eq = at(M("\\Delta\\pi^e", "=", "\\alpha", "+", "\\beta", "A", "+", "\\text{other news}", size=58), 0, -1.5); eq[0].set_color(A_); eq[4].set_color(S_); eq[5].set_color(S_)
        dn = at(T("a dummy variable", 32, S_), 2.2, -0.72); self.until("dummy", offset=-0.1); self.play(FadeIn(dn), run_time=0.15); self.point(dn); n0 = T("change of expected inflation", 24, A_).next_to(eq[0], UP, buff=0.35); self.until("equation", offset=-0.2); self.play(FadeIn(eq), FadeIn(n0), run_time=0.2); self.point(eq[0])
        n1 = T("normal day", 26, SOFT).next_to(eq[2], DOWN, buff=0.35).shift(LEFT * 0.55); n2 = T("what an announcement adds", 26, S_).next_to(eq[4], DOWN, buff=0.35).align_to(eq[4], LEFT); n2.align_to(n1, UP)
        self.until("alpha", offset=-0.1); self.play(FadeIn(n1), run_time=0.15); self.point(eq[2]); self.until("beta", offset=-0.1); self.play(FadeIn(n2), run_time=0.15); self.point(eq[4])
        self.hold()

        # ---- 5. table ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        s_ = lambda x: str(x).replace("-", "{-}")
        tb = Table([["\\text{day}"] + [str(i + 1) for i in range(8)], ["A"] + [str(a) for a in an], ["\\Delta\\pi^e"] + [s_(c) for c in ch]], widths=[2.0] + [1.15] * 8, row_h=0.85, size=46, head_size=38); at(tb, 0, 0.9)
        ev = [3, 6]; qd = [1, 2, 4, 5, 7, 8]
        for r in (1, 2):
            for c in ev: tb.cells[r][c].set_color(S_)
        note = at(T("change of expected inflation, basis points (illustrative)", 24, SOFT), 0, -0.55)
        self.play(FadeIn(tb), FadeIn(note), run_time=0.3); self.until("Two", offset=-0.1); self.point(tb.cells[1][3], inputs=(tb.cells[1][6],))
        g1 = VGroup(T("announcement days", 30, S_), M("\\frac{4 + 2}{2} = 3", size=44, color=S_)).arrange(DOWN, buff=0.25).move_to([-4.3, -1.75, 0]); g2 = VGroup(T("quiet days", 30, SOFT), M("\\frac{1 - 1 + 0 + 1 - 1 + 0}{6} = 0", size=44)).arrange(DOWN, buff=0.25).move_to([0.6, -1.75, 0]); g3 = VGroup(T("difference", 30, OK), M("3 - 0 = 3", size=44, color=OK)).arrange(DOWN, buff=0.25).move_to([5.1, -1.75, 0]); g2[0].align_to(g1[0], UP); g3[0].align_to(g1[0], UP); g3[1].match_y(g1[1])
        self.until("four", offset=-0.1); self.point(tb.cells[2][3]); self.until("two", 2, offset=-0.1); self.point(tb.cells[2][6]); self.until("average", offset=-0.2); self.play(FadeIn(g1), run_time=0.2); self.point(g1[1], inputs=(tb.cells[2][3], tb.cells[2][6]))
        self.until("quiet", offset=-0.1); self.play(FadeIn(g2), run_time=0.2); self.point(g2[1], inputs=tuple(tb.cells[2][c] for c in qd)); self.until("difference", offset=-0.1); self.play(FadeIn(g3), run_time=0.2); self.point(g3[1], inputs=(g1[1], g2[1]))
        self.hold()

        # ---- 6. line ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        a6 = Axes(x_range=[-.5, 1.6, 1], y_range=[-1.6, 4.6, 1], x_length=8.4, y_length=4.5, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(a6, -1.6, -0.75); a6.get_y_axis().set_opacity(0)
        yk = VGroup(*[M(str(k), size=32, color=SOFT).move_to(a6.c2p(-.5, k) + LEFT * 0.3) for k in (-1, 0, 1, 2, 3, 4)]); xk = VGroup(T("quiet: A = 0", 28, SOFT).move_to(a6.c2p(0, -1.6) + DOWN * 0.1), T("announcement: A = 1", 28, S_).move_to(a6.c2p(1, -1.6) + DOWN * 0.1))
        off = {1: [-.07, .07], -1: [-.07, .07], 0: [-.07, .07]}; cnt = {1: 0, -1: 0, 0: 0}; qdots = VGroup()
        for c in q_: qdots.add(Dot(a6.c2p(off[c][cnt[c]], c), radius=0.12, color=A_)); cnt[c] += 1
        edots = VGroup(*[Dot(a6.c2p(1, c), radius=0.12, color=S_) for c in e_]); yn = T("change, basis points", 24, SOFT).move_to(a6.c2p(-.12, 4.75))
        self.play(FadeIn(a6), FadeIn(yk), FadeIn(yn), run_time=0.25); self.until("Quiet", offset=-0.1); self.play(FadeIn(xk[0]), FadeIn(qdots), run_time=0.25); self.point(qdots); self.until("Announcement", offset=-0.1); self.play(FadeIn(xk[1]), FadeIn(edots), run_time=0.25); self.point(edots)
        mq, me = Dot(a6.c2p(0, 0), radius=0.17, color=ORANGE_), Dot(a6.c2p(1, 3), radius=0.17, color=ORANGE_); L = Line(a6.c2p(0, 0), a6.c2p(1, 3), color=ORANGE_, stroke_width=7)
        self.until("single", offset=-0.2); self.play(FadeIn(mq), FadeIn(me), run_time=0.25); self.point(me, inputs=(edots, )); self.until("joins", offset=-0.2); self.play(Create(L), run_time=0.7)
        al = M("\\alpha = 0", size=46, color=ORANGE_).move_to([5.3, -1.6, 0]); be = M("\\beta = 3 - 0 = 3", size=46, color=ORANGE_).move_to([5.0, 0.4, 0]); self.until("alpha", offset=-0.4); self.play(FadeIn(al), run_time=0.15); self.point(al, inputs=(mq,))
        dv = DashedLine(a6.c2p(0, 0), a6.c2p(1, 0), color=SOFT, stroke_width=3); rise = Line(a6.c2p(1.1, 0), a6.c2p(1.1, 3), color=OK, stroke_width=6); self.until("climbs", offset=-0.1); self.play(Create(dv), Create(rise), run_time=0.3); self.until("beta", offset=-0.4); self.play(FadeIn(be), run_time=0.15); self.point(be, inputs=(mq, me))
        ca = T("average minus average", 28, OK).next_to(be, DOWN, buff=0.35); ca.shift(LEFT * max(0, ca.get_right()[0] - 6.8)); self.until("simply", offset=-0.1); self.play(FadeIn(ca), run_time=0.15); self.point(ca)
        self.hold()

        # ---- 7. pause ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        dayg = VGroup(*[Rectangle(width=0.1, height=0.55, fill_color=SOFT, fill_opacity=0.5, stroke_width=0) for _ in range(75)]).arrange(RIGHT, buff=0.06); at(dayg, 0, 0.9)
        evs = [9, 12, 15, 26, 41, 46, 49, 53, 66, 69]
        n1 = T("1,305 days", 34).move_to([-3.2, 1.75, 0]); n2 = T("10 announcements", 34, S_).move_to([3.0, 1.75, 0]); sm = T("(drawing not to scale)", 22, SOFT).move_to([0, 0.35, 0])
        self.play(FadeIn(dayg), FadeIn(sm), run_time=0.3); self.until("thousand", offset=-0.2); self.play(FadeIn(n1), run_time=0.15); self.point(n1); self.until("ten", offset=-0.1); self.play(FadeIn(n2), *[dayg[i].animate.set_fill(S_, 1) for i in evs], run_time=0.3); self.point(n2)
        q7 = at(T("Keep only the yellow days. Do we still get β?", 38, S_), 0, -0.9); self.until("throw", offset=-0.2); self.play(FadeIn(q7), *[dayg[i].animate.set_fill(SOFT, .12) for i in range(75) if i not in evs], run_time=0.4); self.point(q7)
        self.hold(-0.3); self.countdown(3, where=np.array([0, -2.4, 0]))

        # ---- 8. answer + se ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        a8 = Axes(x_range=[-.3, 1.4, 1], y_range=[-1, 5, 1], x_length=5.4, y_length=4.0, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(a8, -3.8, -0.75); a8.get_y_axis().set_opacity(0)
        x8 = VGroup(T("A = 0: no days", 26, SOFT).move_to(a8.c2p(0.05, -1) + DOWN * 0.1), T("A = 1", 26, S_).move_to(a8.c2p(1, -1) + DOWN * 0.1)); pt = Dot(a8.c2p(1, 3), radius=0.17, color=ORANGE_)
        ls = VGroup(*[Line(a8.c2p(0, y0), a8.c2p(1.25, y0 + (3 - y0) * 1.25), color=ORANGE_, stroke_width=4, stroke_opacity=0.7) for y0 in (0, 1.2, 2.4, 3.6)])
        self.play(FadeIn(a8), FadeIn(x8), FadeIn(pt), run_time=0.25); self.point(pt); self.until("any", offset=-0.2); self.play(LaggedStart(*[Create(l) for l in ls], lag_ratio=0.4), run_time=1.1)
        qm = T("normal day = ?", 28, BAD).move_to(a8.c2p(0.0, 4.7) + RIGHT * 0.1); self.until("normal", offset=-0.2); self.play(FadeIn(qm), run_time=0.15); self.point(qm)
        se = M("\\text{se} = \\text{noise} \\times", "\\sqrt{\\frac{1}{10} + \\frac{1}{1295}}", size=46).move_to([3.5, 0.9, 0]); sv = M("\\sqrt{0.1 + 0.0008}", "= 0.317", size=46).move_to([3.5, -0.5, 0]); sv[1].set_color(S_)
        self.until("standard", offset=-0.1); self.play(FadeIn(se), run_time=0.2); self.point(se[1]); self.until("ten", offset=-0.4); self.play(FadeIn(sv), run_time=0.2); self.point(sv[0][2:5]); self.until("ninety", offset=-0.2); self.point(sv[0][6:]); 
        w8 = T("the 10 events decide", 34, S_).move_to([3.5, -1.7, 0]); self.until("announcements", offset=-0.5); self.play(FadeIn(w8), run_time=0.15); self.point(w8, inputs=(sv[1],))
        self.hold()

        # ---- 9. real numbers ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        t9 = Table([["\\text{expected inflation}", "\\text{on the day}", "\\text{5-day window}"], ["\\text{next 5 years}", "2.2", "3.0^{*}"], ["\\text{next 10 years}", "1.7", "2.6^{**}"]], widths=[4.6, 3.2, 3.4], row_h=1.0, size=52, head_size=38); at(t9, 0, 0.75); K = t9.cells
        src = at(T("Moessner (2015), Table 2: real data 2008–2012. Basis points per announcement.", 25, SOFT), 0, -0.95)
        self.play(FadeIn(VGroup(K[0][0], K[1][0], K[2][0])), FadeIn(t9.rule), FadeIn(src), run_time=0.3); self.until("day", offset=-0.2); self.play(FadeIn(K[0][1]), run_time=0.15)
        self.until("two", offset=-0.2); self.play(FadeIn(K[1][1]), run_time=0.15); self.point(K[1][1]); self.until("one", offset=-0.1); self.play(FadeIn(K[2][1]), run_time=0.15); self.point(K[2][1])
        z9 = at(T("no star: zero is not ruled out", 30), 0, -1.7); self.until("No", offset=-0.1); self.play(FadeIn(z9), run_time=0.15); self.point(z9); self.until("window", offset=-0.3); self.play(FadeIn(K[0][2]), run_time=0.15)
        self.until("three", offset=-0.1); self.play(FadeIn(K[1][2]), run_time=0.15); self.point(K[1][2]); self.until("six", offset=-0.4); self.play(FadeIn(K[2][2]), run_time=0.15); self.point(K[2][2])
        st = at(M("{}^{*}\\ 10\\%", "\\qquad", "{}^{**}\\ 5\\%", "\\qquad", "{}^{***}\\ 1\\%", size=42, color=SOFT), 0, -2.5); self.until("Two", 5, offset=-0.1); self.play(FadeIn(st), run_time=0.15); self.point(st[2], inputs=(K[2][2],))
        self.hold()

        # ---- 10. size ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        rc = VGroup(T("largest starred number: 3.0 basis points", 28, SOFT), M("2.00\\%", "+", "0.03", "=", "2.03\\%", size=60)).arrange(DOWN, buff=0.35); at(rc, 0, 1.1); rc[1][4].set_color(S_)
        nl = NumberLine(x_range=[0, 4, 1], length=10.5, color=SOFT, include_ticks=True); at(nl, 0, -1.1); lb = VGroup(*[M(f"{k}\\%", size=32, color=SOFT).next_to(nl.n2p(k), DOWN, buff=0.25) for k in range(5)]); xl = T("expected inflation", 24, SOFT).next_to(nl, UP, buff=0.75).align_to(nl, LEFT)
        b0 = Line(nl.n2p(2) + UP * 0.55, nl.n2p(2) + DOWN * 0.05, color=A_, stroke_width=4); b1 = Line(nl.n2p(2.03) + UP * 0.55, nl.n2p(2.03) + DOWN * 0.05, color=S_, stroke_width=4)
        self.play(FadeIn(nl), FadeIn(lb), FadeIn(xl), run_time=0.25); self.until("size", offset=-0.1); self.play(FadeIn(rc[0]), run_time=0.15); self.point(rc[0]); self.until("becomes", offset=-0.6); self.play(FadeIn(rc[1]), FadeIn(b0), run_time=0.2); self.play(FadeIn(b1), run_time=0.15); self.point(rc[1][4], inputs=(rc[1][0], rc[1][2])); self.until("tiny", offset=-0.2); self.point(VGroup(b0, b1))
        s1 = VGroup(T("star: probably not luck", 32, OK), T("star: large", 32, BAD)).arrange(RIGHT, buff=1.4); at(s1, 0, -2.65); self.until("luck", offset=-0.4); self.play(FadeIn(s1[0]), run_time=0.15); self.point(s1[0]); self.until("large", offset=-0.3); cr = Line(s1[1].get_left() + LEFT * 0.1, s1[1].get_right() + RIGHT * 0.1, color=BAD, stroke_width=5); self.play(FadeIn(s1[1]), run_time=0.15); self.point(s1[1]); self.play(Create(cr), run_time=0.2)
        self.hold()

        # ---- 11. first ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        dd = VGroup(*[Square(0.62, fill_color=S_, fill_opacity=0.9, stroke_width=0) for _ in range(10)]).arrange(RIGHT, buff=0.2); at(dd, 0, 1.55); firsts, oth = [0, 3, 5, 8], [1, 2, 4, 6, 7, 9]
        rl = at(T("only surprises count", 32, S_), 0, 0.65); self.play(FadeIn(dd), run_time=0.25); self.until("surprises", offset=-0.2); self.play(FadeIn(rl), run_time=0.15); self.point(rl); self.until("first", offset=-0.2); self.point(dd[0]); self.until("splits", offset=-0.1); self.play(*[dd[i].animate.set_fill(SOFT, .45) for i in oth], run_time=0.3)
        r1 = VGroup(T("4 first announcements", 32, S_), M("5.0^{**}", size=52, color=S_)); r2 = VGroup(T("6 others: follow-ups, loans", 32, SOFT), M("0.2", size=52)); 
        for r, y in ((r1, -0.25), (r2, -1.05)): r[0].move_to([-2.6, y, 0]).align_to([-5.4, 0, 0], LEFT); r[1].move_to([2.2, y, 0])
        un = T("next 5 years, on the day, basis points (Table 3)", 24, SOFT).move_to([0, 0.35, 0])
        self.until("Four", offset=-0.1); self.play(FadeOut(rl), FadeIn(r1[0]), FadeIn(un), run_time=0.15); self.point(r1[0], inputs=tuple(dd[i] for i in firsts)); self.until("five", offset=-0.1); self.play(FadeIn(r1[1]), run_time=0.15); self.point(r1[1]); self.until("other", offset=-0.1); self.play(FadeIn(r2[0]), run_time=0.15); self.point(r2[0], inputs=tuple(dd[i] for i in oth)); self.until("zero", 2, offset=-0.1); self.play(FadeIn(r2[1]), run_time=0.15); self.point(r2[1])
        mx = at(M("\\frac{4 \\times 5.05 + 6 \\times 0.22}{10}", "= 2.15 \\approx 2.2", size=48), -0.6, -2.4); mx[1].set_color(OK); rn = T("(two decimals: 5.049 and 0.222 before rounding)", 22, SOFT).next_to(mx, DOWN, buff=0.2); self.until("Mix", offset=-0.1); self.play(FadeIn(mx[0]), FadeIn(rn), run_time=0.15); self.point(mx[0], inputs=(r1[1], r2[1])); self.until("about", offset=-0.1); self.play(FadeIn(mx[1]), run_time=0.15); self.point(mx[1], inputs=(mx[0],))
        fb = T("the single dummy", 26, OK).next_to(mx, RIGHT, buff=0.35); self.until("single", offset=-0.1); self.play(FadeIn(fb), run_time=0.15); self.point(fb)
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        p1 = at(T("a few hundredths of a point, mostly at first announcements", 34, OK), 0, 1.35); self.until("hundredths", offset=-0.3); self.play(FadeIn(p1), run_time=0.2); self.point(p1)
        ql = VGroup(T("Now you can read a table with a dummy:", 34, S_), T("What does the 0 stand for?", 32), T("How many 1s are there?", 32), T("Were they news?", 32)).arrange(DOWN, buff=0.27, aligned_edge=LEFT); at(ql, 0, -0.6)
        self.until("Now", offset=-0.1); self.play(FadeIn(ql[0]), run_time=0.15); self.point(ql[0]); self.until("zero", offset=-0.2); self.play(FadeIn(ql[1]), run_time=0.15); self.point(ql[1]); self.until("many", offset=-0.2); self.play(FadeIn(ql[2]), run_time=0.15); self.point(ql[2]); self.until("news", offset=-0.4); self.play(FadeIn(ql[3]), run_time=0.15); self.point(ql[3])
        nx = at(T("Next: a promise of low rates, and share prices.", 30, SOFT), 0, -2.6); self.until("Next", offset=-0.1); self.play(FadeIn(nx), run_time=0.2); self.point(nx)
        self.hold(0.5)
