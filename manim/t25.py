"""Clips for topic 2.5 The three equations. Kit: manim/kit.py (rules: _manim-rules.md). Render: see manim/t23.py.
C1 Kappa -> site/media/t25-kappa.mp4
C2 IsCurve -> site/media/t25-is.mp4
C3 Closed -> site/media/t25-rule.mp4"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t21 import at, left, BLUE_, ORANGE_  # noqa: E402
from t23 import Household  # noqa: E402

PI, PN, FI = "\\pi_t", "\\pi_{t+1}", "\\hat\\varphi_t"


class Kappa(Household):
    """C1 (note 2; lab lesson 1 Watch screen; lecture 2.5 clip 1). Cafe town omega 3/4, beta 1, sigma = eta = 1: kappa = 2 x 1/4 x 1/3 = 1/6.
    Gap 6 -> cost 12 -> lead 3 -> pi 1. Slide 37: 2 x .208 x .25 = .104 (x 4 = .416). Expected 2, gap 0 -> 2; gap -12 -> 0. Festival in 2 quarters: 1, 1, 1."""
    TITLE = "From the output gap to inflation"
    REF = "2.5 c1"
    STEPS = [
        "Puzzle: a boom of 6%. How much inflation?",
        "Two results we already have.",
        "Slide 31: put one into the other.",
        "Follow the boom: from output to costs.",
        "From costs to prices.",
        "What κ is made of: three factors.",
        "The numbers of slide 37.",
        "What makes the curve steep or flat?",
        "Pause: no boom, but everybody expects inflation.",
        "Expected inflation shifts the whole curve.",
        "A boom that has not happened yet.",
        "Can inflation come down without a slump?",
        "Now you know how a boom turns into inflation.",
    ]
    SAY = [
        "Business is good in our café town. Everybody makes six percent more than they would with free prices. It lasts for one quarter. And in every quarter, one café in four may print a new menu. So how much inflation does this boom bring? Six percent? Two? Less?",
        "We have two results already. From topic two point two: inflation is beta, times the inflation expected for the next quarter, plus k tilde, times real marginal cost. Beta says how much the next quarter counts. And k tilde says how costs move inflation. And from topic two point four: real marginal cost is sigma plus eta, times the output gap. Sigma says how fast baskets lose their worth. Eta says how fast work gets harder. And the gap is output, against output with free prices.",
        "Now slide thirty-one. Take the second line, and put it into the first. Marginal cost is gone. Two fixed numbers now stand in front of the gap. Give their product one name: kappa. So inflation is beta, times expected inflation, plus kappa, times the gap.",
        "But don't just trust the letters. Let's walk through it. The gap is six. So people work six percent more, and they consume six percent more. With sigma and eta equal to one, they ask for six plus six: twelve percent more pay. The machines are the old ones. So a cup costs twelve percent more to make.",
        "Next, the winners: the cafés that may print a new menu. That menu must also fit the later, normal quarters. So today's cost counts for only one fourth. A fourth of twelve is three. The winners stand three percent above the average price. But only one café in four is a winner. As we saw in topic two point two, inflation is one third of that lead. A third of three: one. So a boom of six percent brings inflation of one percent.",
        "So kappa answers three questions. How much dearer does production get? Sigma plus eta: two. How much of that goes into a new menu? One minus omega beta: one minus three fourths, so one fourth. How far do the new menus move the average? One minus omega, over omega: one fourth over three fourths, so one third. Multiply them. Kappa is one sixth. And one sixth of six is one. It fits.",
        "Now the numbers of slide thirty-seven. There, omega is zero point eight, so prices last longer. And beta is zero point nine nine. The three factors are two, zero point two zero eight, and zero point two five. Kappa is zero point one zero four. So one percent more output brings only a tenth of a point of inflation in the quarter. Times four, that's zero point four at an annual rate. The curve is flat.",
        "Draw it: the gap to the right, inflation upwards. The slope of this line is kappa. What makes it steep? A large sigma, or a large eta. Then people ask for much more pay in a boom. What makes it flat? Stickier prices, a larger omega. Fewer cafés change their menu, and those look further ahead. Beta works the same way, a little.",
        "Now a different quarter in the café town. Output is exactly on the yardstick. The gap is zero, and costs are normal. But everybody expects inflation of two percent for the next quarter. How high is inflation today? Pause, and think.",
        "It's two percent. Beta is one here. So inflation is two, plus one sixth of zero. The winners know that all the others will be dearer soon, so they start now. In the picture, the whole line moves up. The gap moves us along the line. Expectations move the line itself. And to get back to zero today, the gap would have to be minus twelve. That's a very deep slump.",
        "So can a boom raise prices before it starts? A festival comes to town in two quarters. Then the gap is six, for one quarter. Work backwards. In quarter two, inflation is zero plus one: one. In quarter one, the gap is zero, but one percent is expected. So inflation is one. And today, the same: one. Prices rise today, although nothing has happened yet.",
        "The same logic works in the other direction. Prices rise by two percent every quarter, and the central bank wants zero. If people look back, it needs a slump. One sixth of minus six takes away one point. So it needs minus six for one quarter, and minus six for another. If people look ahead, and believe the bank, inflation falls to zero at once, with no slump at all. But be careful. If they don't believe it, we're back at minus twelve. And in real data, inflation comes down slowly, and at a cost.",
        "So, the boom of six percent brings one percent of inflation. Now you can say why it's so little: sticky prices damp it twice. But one question is open. Where does the gap come from? For that, we need to know how much people spend. Next: the second equation, the I S curve.",
    ]

    def nk(self, size, last=("\\kappa", "\\;x_t")):
        e = M(PI, "=", "\\beta\\,", "E_t", PN, "+", *last, size=size); e[3:5].set_color(BLUE_); e[6].set_color(WARM); e[7].set_color(OK); return e

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        c1 = [at(VGroup(T(a, 60, c), T(b, 27, SOFT)).arrange(DOWN, buff=.2), x, .9) for a, b, c, x in (("+6%", "output above the yardstick", OK, -4.3), ("1 in 4", "cafés may print a new menu", BLUE_, 3.6))]
        q1 = at(T("inflation: ?", 54, WARM), 0, -1.7); s1 = at(T("yardstick: output with free prices", 26, SOFT), -4.3, -.35)
        self.play(*self.step(1), run_time=.4)
        self.cue("six", show=(c1[0],), pt=c1[0][0]); self.cue("free", show=(s1,), pt=s1); self.cue("four", show=(c1[1],), pt=c1[1][0]); self.cue("inflation", show=(q1,), pt=q1)
        self.hold()

        # ---- 2. two results ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        a = at(self.nk(66, ("\\tilde k", "\\;" + FI)), -.4, 1.1); a[7].set_color(ORANGE_); b = at(M(FI, "=", "(\\sigma+\\eta)", "\\,x_t", size=66), -.4, -.9); b[0].set_color(ORANGE_); b[3].set_color(OK)
        ta, tb = at(T("topic 2.2", 26, SOFT), -6.0, 1.1), at(T("topic 2.4", 26, SOFT), -6.0, -.9); k2 = at(T("real marginal cost", 27, ORANGE_), 4.6, 1.1); nb = left(T("β: how much the next quarter counts", 27, SOFT), -6.4, .15); nk = left(T("k-tilde: how costs move inflation", 27, SOFT), .5, .15)
        n2 = [left(T(s, 27, c), x, y) for s, c, x, y in (("σ: how fast baskets lose their worth", SOFT, -6.4, -2.2), ("η: how fast work gets harder", SOFT, .5, -2.2), ("gap x: output against output with free prices, in %", OK, -6.4, -3.0))]
        self.cue("two", 2, show=(ta,)); self.cue("inflation", show=(a[:2],), pt=a[0]); self.cue("beta", show=(a[2:5],), pt=a[2:5]); self.cue("k", show=(a[5:7],), pt=a[6]); self.cue("real", show=(a[7], k2), pt=a[7]); self.cue("Beta", 2, show=(nb,), pt=nb); self.cue("k", 2, show=(nk,), pt=nk); self.cue("four", show=(tb,)); self.cue("real", 2, show=(b[:2],), pt=b[0]); self.cue("sigma", show=(b[2],), pt=b[2]); self.cue("gap", show=(b[3],), pt=b[3])
        self.cue("Sigma", 2, show=(n2[0],), pt=n2[0]); self.cue("Eta", 2, show=(n2[1],), pt=n2[1]); self.cue("gap", 2, show=(n2[2],), pt=n2[2])
        self.hold()

        # ---- 3. substitute ----
        self.play(*self.step(3), *self.clear_but(a, b), run_time=.5); self.play(a.animate.scale(.85).move_to([-3.2, 1.45, 0]), b.animate.scale(.85).move_to([4.1, 1.45, 0]), run_time=.4)
        c = at(M(PI, "=", "\\beta", "E_t", PN, "+", "\\tilde k", "\\;(\\sigma+\\eta)", "\\;x_t", size=66), 0, .05); c[3:5].set_color(BLUE_); c[8].set_color(OK); d = at(self.nk(84), 0, -1.55); kd = at(M("\\kappa", "=", "(\\sigma+\\eta)", "\\tilde k", size=48), 0, -2.95); kd[0].set_color(WARM)
        self.cue("second", pt=b); self.cue("first", pt=a); self.until("Marginal", offset=-.4); self.unpoint(.1); self.play(*[TransformFromCopy(a[i], c[i]) for i in range(7)], TransformFromCopy(b[2:], c[7:]), run_time=.8); self.point(c[7:], inputs=(b[2:],)); self.cue("numbers", pt=c[6:8]); self.cue("kappa", show=(kd,), pt=kd[0], inputs=(c[6:8],))
        self.until("So", offset=-.1); self.unpoint(.1); self.play(*[TransformFromCopy(c[i], d[i]) for i in range(6)], TransformFromCopy(c[6:8], d[6]), TransformFromCopy(c[8], d[7]), run_time=.8); self.cue("beta", pt=d[2:5]); self.cue("kappa", 2, pt=d[6]); self.cue("gap", 2, pt=d[7])
        self.hold()

        # ---- 4-5. the chain ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        t = Table([["\\text{link}", "\\text{sum}", "\\text{result}"], ["\\text{gap}", "", "6"], ["\\text{work, consumption}", "", "6,\\ 6"], ["\\text{pay they ask for}", "6+6", "12"], ["\\text{cost of a cup}", "12-0", "12"], ["\\text{winners' lead}", "\\tfrac14\\times 12", "3"], ["\\text{inflation}", "\\tfrac13\\times 3", "1"]], widths=[4.6, 3.0, 2.2], row_h=.74, size=46, head_size=36)
        at(t, -1.6, -.75); K = t.cells; self.rows(t, *range(1, 7))
        for r, col in ((1, OK), (3, ORANGE_), (4, ORANGE_), (5, BLUE_), (6, WARM)): K[r][2].set_color(col)
        n4 = at(T("all in percent", 25, SOFT), 5.2, 1.3); m4 = at(T("σ = η = 1", 32, SOFT), 5.2, .3); m5 = at(T("machines: +0", 28, SOFT), 5.2, -.75)
        self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], FadeIn(n4), run_time=.3); self.add(t)
        self.until("six", offset=-.1); self.lit(K[1][0], K[1][2]); self.point(K[1][2]); self.until("work", offset=-.1); self.lit(K[2][0], K[2][2]); self.point(K[2][2], inputs=(K[1][2],)); self.cue("sigma", show=(m4,), pt=m4); self.until("six", 4, offset=-.1); self.lit(K[3][0], K[3][1]); self.point(K[3][1], inputs=(K[2][2], m4)); self.until("twelve", offset=-.1); self.lit(K[3][2]); self.point(K[3][2], inputs=(K[3][1],)); self.cue("machines", show=(m5,), pt=m5); self.until("cup", offset=-.1); self.lit(K[4][0], K[4][1]); self.until("twelve", 2, offset=-.1); self.lit(K[4][2]); self.point(K[4][2], inputs=(K[3][2], m5))
        self.hold()
        self.play(*self.step(5), FadeOut(VGroup(m4, m5)), run_time=.4)
        w5 = [at(T(s, 27, BLUE_), 5.2, y) for s, y in (("winner: may print", .55), ("a new menu", .1))]; o5 = [at(T(s, 27, SOFT), 5.2, y) for s, y in (("today counts ¼", -.8), ("1 café in 4 wins", -1.6), ("inflation = ⅓ × lead", -2.4))]
        self.cue("winners", show=w5, pt=VGroup(*w5)); self.until("counts", offset=-.1); self.lit(K[5][0]); self.play(FadeIn(o5[0]), run_time=.15); self.point(o5[0]); self.until("fourth", 2, offset=-.1); self.lit(K[5][1]); self.point(K[5][1], inputs=(K[4][2], o5[0])); self.until("three", offset=-.1); self.lit(K[5][2]); self.point(K[5][2], inputs=(K[5][1],)); self.cue("only", 2, show=(o5[1],), pt=o5[1]); self.until("inflation", offset=-.1); self.lit(K[6][0]); self.play(FadeIn(o5[2]), run_time=.15); self.point(o5[2]); self.until("third", 2, offset=-.1); self.lit(K[6][1]); self.point(K[6][1], inputs=(K[5][2], o5[2])); self.until("one", 4, offset=-.1); self.lit(K[6][2]); self.point(K[6][2], inputs=(K[6][1],)); self.cue("six", pt=K[6][2], inputs=(K[1][2],))
        self.hold()

        # ---- 6. three factors ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        f = at(M("\\kappa", "=", "(\\sigma+\\eta)", "\\times", "(1-\\omega\\beta)", "\\times", "\\frac{1-\\omega}{\\omega}", size=66), 0, .9); f[0].set_color(WARM); f[2].set_color(ORANGE_); f[4].set_color(BLUE_); f[6].set_color(OK)
        u = [at(M(s, size=54, color=cc), f[i].get_center()[0], -1.55) for s, i, cc in (("2", 2, ORANGE_), ("\\tfrac14", 4, BLUE_), ("\\tfrac13", 6, OK))]; sm = [at(M(s, size=40, color=SOFT), f[i].get_center()[0], -.5) for s, i in (("1+1", 2), ("1-\\tfrac34\\times 1", 4), ("\\tfrac14\\,/\\,\\tfrac34", 6))]; tm = [at(M("\\times", size=46), f[i].get_center()[0], -1.55) for i in (3, 5)]; rs = at(M("\\kappa=", "\\tfrac16", size=54), -5.0, -1.55); rs[1].set_color(WARM); ck = at(M("\\tfrac16\\times 6", "=", "1", size=48), 0, -3.05); ck[2].set_color(WARM)
        kq = [T(s, 25, cc).next_to(f[i], UP, buff=.3 if i < 6 else .12) for s, i, cc in (("dearer production", 2, ORANGE_), ("into a new menu", 4, BLUE_), ("into the average", 6, OK))]; om = at(T("ω = ¾ (keep the menu),  β = 1,  σ = η = 1", 26, SOFT), 0, -2.35)
        self.play(FadeIn(f[:2]), FadeIn(om), run_time=.2); self.point(f[0]); self.cue("dearer", show=(kq[0], f[2])); self.cue("two", show=(sm[0], u[0]), pt=u[0], inputs=(sm[0],)); self.cue("new", show=(kq[1], f[3], f[4])); self.cue("minus", 2, show=(sm[1],), pt=sm[1], inputs=(f[4],)); self.cue("fourth", show=(u[1], tm[0]), pt=u[1], inputs=(sm[1],)); self.cue("average", show=(kq[2], f[5], f[6])); self.cue("fourth", 2, show=(sm[2],), pt=sm[2], inputs=(f[6],)); self.cue("third", show=(u[2], tm[1]), pt=u[2], inputs=(sm[2],)); self.cue("sixth", show=(rs,), pt=rs[1], inputs=u); self.cue("sixth", 2, show=(ck[0],), pt=ck[0], inputs=(rs[1],)); self.cue("one", 9, show=(ck[1:],), pt=ck[2], inputs=(ck[0],))
        self.hold()

        # ---- 7. slide 37 ----
        self.play(*self.step(7), *self.clear_but(f), run_time=.5); self.play(f.animate.scale(.85).move_to([0, 1.35, 0]), run_time=.3)
        g7 = [at(T(s, 32, SOFT), x, .25) for s, x in (("ω = 0.8", -3.4), ("β = 0.99", 0), ("σ = η = 1", 3.4))]; h7 = at(M("\\kappa", "=", "2", "\\times", "0.208", "\\times", "0.25", "=", "0.104", size=60), 0, -1.2); s7 = [at(M(s, size=36, color=SOFT), f[i].get_center()[0], -.45) for s, i in (("1+1", 2), ("1-0.8\\times 0.99", 4), ("0.2\\,/\\,0.8", 6))]; h7[0].set_color(WARM); h7[2].set_color(ORANGE_); h7[4].set_color(BLUE_); h7[6].set_color(OK); h7[8].set_color(WARM)
        i7 = at(T("gap +1%  →  inflation +0.1 points in the quarter", 30), 0, -2.05); j7 = at(M("4\\times 0.104", "=", "0.416", "\\approx", "0.4", "\\text{ at an annual rate}", size=44), 0, -2.95)
        self.cue("eight", show=(g7[0],), pt=g7[0]); self.cue("beta", show=(g7[1], g7[2]), pt=g7[1]); self.cue("two", show=(s7[0], h7[:3]), pt=h7[2], inputs=(s7[0], g7[2])); self.cue("zero", 3, show=(s7[1], h7[3:5]), pt=h7[4], inputs=(s7[1], g7[0], g7[1])); self.cue("zero", 5, show=(s7[2], h7[5:7]), pt=h7[6], inputs=(s7[2], g7[0])); self.cue("Kappa", show=(h7[7:],), pt=h7[8], inputs=(h7[2], h7[4], h7[6])); self.cue("tenth", show=(i7,), pt=i7, inputs=(h7[8],)); self.cue("Times", show=(j7[0],), pt=j7[0]); self.cue("four", 3, show=(j7[1:],), pt=j7[4], inputs=(j7[0],))
        self.hold()

        # ---- 8. the picture ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        def axes(cx, w=6.6, h=4.3):
            A = Axes(x_range=[-13, 13, 6], y_range=[-2.6, 3.6, 1], x_length=w, y_length=h, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(A, cx, -.95); return A
        A = axes(-3.1); xl, yl = T("gap", 27, SOFT).next_to(A.c2p(13, 0), DOWN, buff=.15).shift(LEFT * .3), T("inflation", 27, SOFT).next_to(A.c2p(0, 3.6), LEFT, buff=.15)
        ln = lambda k, e=0, col=WARM, X=12: Line(A.c2p(-X, e - k * X), A.c2p(X, e + k * X), color=col, stroke_width=6)
        L = ln(1 / 6); eq = at(M(PI, "=", "\\kappa", "\\;x_t", size=50), 3.9, 1.35); eq[2].set_color(WARM); eq[3].set_color(OK); ne = T("(no inflation expected)", 24, SOFT).next_to(eq, DOWN, buff=.2)
        r8 = [left(T(s, 29, cc), .9, y) for s, cc, y in (("steep: large σ, large η", ORANGE_, -.2), ("people ask for much more pay", SOFT, -.75), ("flat: large ω", BLUE_, -1.6), ("fewer new menus, made to last", SOFT, -2.15), ("β: the same way, a little", ACCENT, -3.0))]
        self.cue("gap", show=(A, xl), pt=xl); self.cue("inflation", show=(yl,), pt=yl); self.until("slope", offset=-.1); self.unpoint(.1); self.play(Create(L), FadeIn(eq), FadeIn(ne), run_time=.4); self.point(eq[2])
        self.until("sigma", offset=-.1); self.unpoint(.1); self.play(Transform(L, ln(.25, col=ORANGE_, X=10)), FadeIn(r8[0]), run_time=.8); self.point(r8[0]); self.cue("people", show=(r8[1],), pt=r8[1]); self.until("Stickier", offset=-.1); self.unpoint(.1); self.play(Transform(L, ln(.05, col=BLUE_)), run_time=.8); self.cue("omega", show=(r8[2],), pt=r8[2]); self.cue("Fewer", show=(r8[3],), pt=r8[3]); self.cue("Beta", show=(r8[4],), pt=r8[4])
        self.hold()

        # ---- 9. pause ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        z9 = at(self.nk(60), 0, 1.3); b9 = [at(T(s, 34, cc), 0, y) for s, cc, y in (("β = 1,  κ = 1/6", SOFT, .3), ("gap: 0", OK, -.55), ("expected for the next quarter: 2%", BLUE_, -1.4))]; q9 = at(T("inflation today: ?", 42, WARM), 0, -2.6)
        self.play(FadeIn(z9), FadeIn(b9[0]), run_time=.3); self.cue("gap", show=(b9[1],), pt=b9[1], inputs=(z9[7],)); self.cue("two", show=(b9[2],), pt=b9[2], inputs=(z9[3:5],)); self.cue("How", show=(q9,), pt=q9); self.hold(-.3); self.unpoint(.1); self.countdown(3, [5.2, -2.6, 0])

        # ---- 10. shift ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        A = axes(-3.1); xl, yl = T("gap", 27, SOFT).next_to(A.c2p(13, 0), DOWN, buff=.15).shift(LEFT * .3), T("inflation", 27, SOFT).next_to(A.c2p(0, 3.6), LEFT, buff=.15)
        L0 = DashedLine(A.c2p(-12, -2), A.c2p(12, 2), color=SOFT, stroke_width=3); L = Line(A.c2p(-12, -2), A.c2p(12, 2), color=BLUE_, stroke_width=6); D = Dot(A.c2p(0, 0), radius=.13, color=WARM)
        e10 = at(M("2", "+", "\\tfrac16\\times 0", "=", "2", size=56), 3.9, 1.2); e10[0].set_color(BLUE_); e10[2].set_color(OK); e10[4].set_color(WARM); r10 = [at(T(s, 30, cc), 3.9, y) for s, cc, y in (("gap: along the line", OK, .0), ("expectations: a new line", BLUE_, -.65))]; f10 = at(M("2", "+", "\\tfrac16\\times(-12)", "=", "0", size=56), 3.9, -1.9); f10[0].set_color(BLUE_); f10[2].set_color(OK); f10[4].set_color(WARM); n10 = at(T("a very deep slump", 30, BAD), 3.9, -2.9)
        tk = T("2", 28, BLUE_).next_to(A.c2p(0, 2), UL, buff=.12); t12 = T("−12", 27, OK).next_to(A.c2p(-12, 0), DOWN, buff=.18)
        self.play(FadeIn(A), FadeIn(xl), FadeIn(yl), FadeIn(L0), FadeIn(L), FadeIn(D), run_time=.3); self.cue("two", 2, show=(e10[0],), pt=e10[0]); self.cue("sixth", show=(e10[1:3],), pt=e10[2]); self.cue("zero", show=(e10[3:],), pt=e10[4], inputs=(e10[0], e10[2])); self.until("whole", offset=-.1); self.unpoint(.1); self.play(L.animate.move_to(A.c2p(0, 2)), D.animate.move_to(A.c2p(0, 2)), run_time=.8); self.play(FadeIn(tk), run_time=.15); self.point(tk)
        self.until("along", offset=-.4); self.unpoint(.1); self.play(FadeIn(r10[0]), D.animate.move_to(A.c2p(6, 3)), run_time=.7); self.until("Expectations", offset=-.1); self.play(FadeIn(r10[1]), run_time=.2); self.point(r10[1]); self.until("zero", 2, offset=-.4); self.unpoint(.1); self.play(D.animate.move_to(A.c2p(-12, 0)), run_time=.9); self.cue("minus", show=(f10[:3], t12), pt=t12); self.cue("twelve", show=(f10[3:],), pt=f10[4], inputs=(f10[0], f10[2])); self.cue("deep", show=(n10,), pt=n10)
        self.hold()

        # ---- 11. festival ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        t = Table([["\\text{quarter}", "\\text{today}", "1", "2", "3"], ["\\text{gap}", "0", "0", "6", "0"], ["\\tfrac16\\times\\text{gap}", "0", "0", "1", "0"], ["\\text{inflation}", "1", "1", "1", "0"]], widths=[3.2, 2.0, 1.8, 1.8, 1.8], row_h=.95, size=54, head_size=40); at(t, 0, -.55); K = t.cells; self.rows(t, 1, 2, 3)
        for k in range(1, 5): K[3][k].set_color(WARM); K[1][k].set_color(OK)
        ru = at(M(PI, "=", "E_t" + PN, "+", "\\tfrac16", "x_t", size=46), 0, -2.95); ru[2].set_color(BLUE_); ru[5].set_color(OK); n11 = at(T("work backwards: from right to left", 28, SOFT), 0, 1.75)
        self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.3); self.add(t); self.until("festival", offset=-.1); self.lit(*K[1]); self.point(K[0][3]); self.cue("six", pt=K[1][3]); self.until("Work", offset=-.1); self.play(FadeIn(n11), FadeIn(ru), run_time=.2); self.lit(*K[2]); self.point(n11); self.until("zero", offset=-.1); self.lit(K[3][0], K[3][4]); self.point(K[3][4]); self.until("one", 3, offset=-.1); self.lit(K[3][3]); self.point(K[3][3], inputs=(K[3][4], K[2][3]))
        self.cue("zero", 2, pt=K[1][2]); self.until("one", 6, offset=-.1); self.lit(K[3][2]); self.point(K[3][2], inputs=(K[3][3], K[2][2])); self.until("today", offset=-.1); self.until("one", 7, offset=-.1); self.lit(K[3][1]); self.point(K[3][1], inputs=(K[3][2], K[2][1])); self.cue("nothing", pt=K[1][1])
        self.hold()

        # ---- 12. disinflation ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        t = Table([["\\text{quarter}", "\\text{before}", "0", "1", "2"], ["\\text{look back: gap}", "0", "-6", "-6", "0"], ["\\text{inflation}", "2", "1", "0", "0"], ["\\text{look ahead: gap}", "0", "0", "0", "0"], ["\\text{inflation}", "2", "0", "0", "0"]], widths=[4.2, 1.9, 1.7, 1.7, 1.7], row_h=.78, size=48, head_size=38); at(t, 0, .1); K = t.cells; self.rows(t, 1, 2, 3, 4)
        for k in range(1, 5):
            for r in (1, 3): K[r][k].set_color(OK)
            for r in (2, 4): K[r][k].set_color(WARM)
        rb = [at(M(*s, size=36, color=SOFT), x, -2.25) for s, x in ((("\\text{look back: }\\pi_t=\\pi_{t-1}+\\tfrac16x_t",), -3.4), (("\\text{look ahead: }\\pi_t=E_t\\pi_{t+1}+\\tfrac16x_t",), 3.4))]; wn = [at(T(s, 28, BAD), x, -3.1) for s, x in (("not believed: gap −12", -3.4), ("real data: slow and costly", 3.4))]; s12 = at(M("\\tfrac16\\times(-6)", "=", "-1", size=34), 0, -3.1); s12[2].set_color(WARM)
        self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.3); self.add(t); self.until("two", offset=-.1); self.lit(K[2][0], K[2][1]); self.point(K[2][1]); self.until("look", offset=-.1); self.lit(K[1][0], K[1][1]); self.play(FadeIn(rb[0]), run_time=.15); self.point(K[1][0]); self.cue("sixth", show=(s12,), pt=s12); self.until("six", 2, offset=-.1); self.lit(K[1][2], K[2][2]); self.point(K[2][2], inputs=(K[2][1], K[1][2])); self.until("six", 3, offset=-.1); self.lit(K[1][3], K[2][3], K[1][4], K[2][4]); self.point(K[2][3], inputs=(K[2][2], K[1][3]))
        self.until("ahead", offset=-.1); self.play(FadeOut(s12), run_time=.15); self.lit(K[3][0], K[3][1], K[4][0], K[4][1]); self.play(FadeIn(rb[1]), run_time=.15); self.point(K[3][0]); self.until("falls", offset=-.1); self.lit(*K[4][2:]); self.point(K[4][2]); self.until("no", offset=-.1); self.lit(*K[3][2:]); self.point(K[3][2]); self.cue("minus", 4, show=(wn[0],), pt=wn[0]); self.cue("real", show=(wn[1],), pt=wn[1])
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        z = at(self.nk(80), 0, -.1); p = at(T("boom +6%  →  inflation +1%", 40, WARM), 0, 1.35); dm = at(T("damped twice: today counts little, and few menus change", 30), 0, -1.35); wq = at(T("Where does the gap come from?", 34, OK), 0, -2.2); nx = at(T("Next: how much do people spend? The IS curve.", 30, SOFT), 0, -3.05)
        self.cue("boom", show=(p,), pt=p); self.cue("Now", show=(z,), pt=z); self.cue("sticky", show=(dm,), pt=dm); self.cue("gap", show=(wq,), pt=wq, inputs=(z[7],)); self.cue("Next", show=(nx,), pt=nx)
        self.hold(.8)


class IsCurve(Household):
    """C2 (note 3; lab lesson 2 Watch screen; lecture 2.5 clip 2). sigma 1, beta .99 (ln beta = -1%): rate 1, 2, 2 with 1% inflation -> Y 10, 9.90, 10.
    One point: sigma .5, 1, 2 -> -2, -1, -.5. Machines for one quarter: yf 2, 0 -> u -2, gap -2; for good 0. Natural rate -2. Promise -1 in quarter 2: gaps 1, 1, 1, 0."""
    TITLE = "How much do people spend? The IS curve"
    REF = "2.5 c2"
    STEPS = [
        "Puzzle: a promise about the interest rate.",
        "Slide 32: start from the Euler equation.",
        "Take logs.",
        "From consumption to output, with numbers.",
        "Slide 33: measure everything from normal.",
        "Read it: three things move spending today.",
        "How strong is the interest rate? Look at σ.",
        "Slide 34: from output to the output gap.",
        "Pause: new machines, for one quarter only.",
        "The answer: nobody buys the extra output.",
        "The rate that keeps the gap at zero.",
        "Back to the promise: work backwards.",
        "Now you know why a promise can work today.",
    ]
    SAY = [
        "The central bank leaves the interest rate alone today. But it makes a promise. In two quarters, the real interest rate will be one point lower. Everybody believes it. Does anybody spend more today?",
        "Start with a household. Slide thirty-two gives its rule: the Euler equation. On the left, what it costs to give up one basket today. On the right, what that basket brings tomorrow. One plus the interest rate, over one plus expected inflation: that's the real interest. Beta says how much tomorrow counts. And then, the worth of a basket tomorrow. Sigma says how fast baskets lose their worth.",
        "Now take logs. A product becomes a sum, a ratio becomes a difference, and an exponent comes down. And for small rates, the log of one plus the rate is roughly the rate. Then divide by minus sigma, and every sign turns around. So consumption today is the consumption expected for tomorrow, minus one over sigma, times this bracket.",
        "In our town, everything that is made is consumed. So put output in place of consumption. The town normally makes ten baskets. Sigma is one, and the log of beta is minus one percent. Say the rate is one percent. One, minus zero, minus one: the bracket is zero, and output is ten. Now the rate is two. The bracket is one, so people spend one percent less: nine point nine. And if they also expect one percent of inflation? The bracket is back at zero, and output is ten again. Only the real rate counts.",
        "Slide thirty-three measures everything from normal. In a normal quarter, output doesn't move, and there's no inflation. So the bracket must be zero. The normal rate is minus the log of beta: one percent a quarter. Now take the normal line away from ours. The log of beta is gone. And a hat means: the distance from normal. This is the new Keynesian I S curve.",
        "Now read it, with sigma equal to one. The interest rate: one point up, and people postpone some consumption. Output falls by one percent. Expected inflation: one point up, and goods are cheap now. Output rises by one percent. And expected output: people expect two percent more tomorrow, and they want a smooth path. So they spend two percent more already today. And the cafés? Their menus are fixed, so they simply make what people order.",
        "How strong is the interest rate? That depends on sigma. The rate rises by one point. With sigma one half, output falls by two percent. With sigma one, by one percent. With sigma two, by only half a percent. A large sigma means that a lean quarter hurts a lot. Such people insist on a smooth path, so the central bank moves them less.",
        "The Phillips curve needs the output gap: output, minus the yardstick, output with free prices. So take today's yardstick away on both sides. On the right, take tomorrow's yardstick away too, and add it again. Now every piece has a name. The gap today. The gap expected for tomorrow. And the rest is called u hat: tomorrow's yardstick, minus today's. This is slide thirty-four.",
        "Try it. New machines come to town, for one quarter only. With free prices, the town would make two percent more today, and nothing extra in the next quarter. The central bank does nothing. And for the next quarter, people expect a gap of zero. How large is the gap today? Plus two, zero, or minus two? Pause, and think.",
        "It's minus two. U hat is tomorrow's yardstick, zero, minus today's, two. So the gap is minus two. Why? People know that the next quarter is normal again. They want a smooth path, so they spend as always. The town could make more, but nobody buys it. And if the machines stay for good? Then tomorrow's yardstick is two as well. U hat is zero. People feel richer, they spend two percent more, and there's no gap.",
        "Back to the machines for one quarter. Can the bank close the gap? It needs the real rate at which the gap is zero. Move the rate to the left: one over sigma, times this rate, equals u hat. So the rate is sigma, times u hat. One times minus two is minus two. So two points below normal. This is called the natural rate. Now put it back into the curve, in place of u hat, and pull the two rates together. That's the short form. What counts is the real rate, compared with the natural rate.",
        "Now the promise. The real rate will be one point lower in quarter two. Sigma is one, and the natural rate is normal. So the gap is the next gap, minus the real rate. Work backwards. In quarter three, everything is normal: zero. In quarter two: zero, minus minus one. That's one. In quarter one, the rate is normal, but the next gap is one. So the gap is one. And today, the same: one. People spend one percent more today, although today's rate hasn't moved.",
        "So yes, a promise works today, if people believe it. They see a good time coming, they want a smooth path, and so they start now. But who decides what the interest rate will be? For that, we need the third equation: the central bank's rule. That's next.",
    ]

    def isx(self, size, v="\\hat y", tail=()):
        e = M(v + "_t", "=", "E_t" + v + "_{t+1}", "\\,-\\,", "\\tfrac1\\sigma", "\\,(\\hat i_t-E_t\\pi_{t+1})", *tail, size=size); e[0].set_color(OK); e[2].set_color(OK); e[4].set_color(WARM); e[5].set_color(BLUE_); return e

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        a1 = at(VGroup(T("today", 30, SOFT), T("rate: no change", 42, BLUE_)).arrange(DOWN, buff=.25), -3.6, 1.0); b1 = at(VGroup(T("in two quarters", 30, SOFT), T("real rate: −1 point", 42, BLUE_)).arrange(DOWN, buff=.25), 3.4, 1.0); ar = Arrow([-1.1, .75, 0], [.6, .75, 0], color=SOFT, stroke_width=4, buff=0); q1 = at(T("spending today: ?", 52, WARM), 0, -1.6)
        self.play(*self.step(1), run_time=.4)
        self.cue("alone", show=(a1,), pt=a1[1]); self.cue("two", show=(ar, b1), pt=b1[1]); self.cue("anybody", show=(q1,), pt=q1)
        self.hold()

        # ---- 2. Euler equation ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        e = at(M("C_t^{-\\sigma}", "\\;=\\;", "\\frac{1+i_t}{1+E_t\\pi_{t+1}}", "\\;\\beta\\;", "E_tC_{t+1}^{-\\sigma}", size=74), 0, .55); e[0].set_color(OK); e[2].set_color(BLUE_); e[4].set_color(OK)
        lb = [at(T(s, 27, c), e[k].get_center()[0] + dx, y) for s, c, k, dx, y in (("one basket less today", OK, 0, -.45, -.75), ("real interest", BLUE_, 2, 0, -.75), ("how much tomorrow counts", SOFT, 3, .5, 1.75), ("a basket tomorrow", OK, 4, .9, -.75))]; sg = at(T("σ: how fast baskets lose their worth", 30, WARM), 0, -2.1); sy = at(T("C: consumption    i: interest rate    π: inflation    E: expected", 27, SOFT), 0, -3.0)
        self.cue("rule", show=(sy,)); self.cue("left", show=(e[0], lb[0]), pt=e[0]); self.cue("right", show=(e[1],)); self.cue("plus", show=(e[2],), pt=e[2]); self.cue("real", show=(lb[1],), pt=lb[1], inputs=(e[2],)); self.cue("Beta", show=(e[3], lb[2]), pt=e[3]); self.cue("worth", show=(e[4], lb[3]), pt=e[4]); self.cue("Sigma", show=(sg,), pt=sg)
        self.hold()

        # ---- 3. logs ----
        self.play(*self.step(3), *self.clear_but(e), run_time=.5); self.play(e.animate.scale(.68).move_to([0, 1.45, 0]), run_time=.35)
        l0 = at(M("-\\sigma\\ln C_t", "=", "\\ln(1+i_t)-\\ln(1+E_t\\pi_{t+1})", "\\,+\\ln\\beta\\,", "-\\,\\sigma\\ln E_tC_{t+1}", size=46), 0, .3); l0[0].set_color(OK); l0[2].set_color(BLUE_); l0[4].set_color(OK)
        l1 = at(M("-\\sigma\\ln C_t", "=", "i_t-E_t\\pi_{t+1}", "\\,+\\ln\\beta\\,", "-\\,\\sigma\\ln E_tC_{t+1}", size=46), -.4, -.85); l1[0].set_color(OK); l1[2].set_color(BLUE_); l1[4].set_color(OK)
        sm = at(M("\\ln(1+i)\\approx i", size=34, color=SOFT), 5.75, -.85); dv = at(M("\\div\\,(-\\sigma)", size=40, color=WARM), 5.75, -1.75)
        l2 = at(M("\\ln C_t", "=", "\\ln E_tC_{t+1}", "\\,-\\,", "\\tfrac1\\sigma", "\\,(i_t-E_t\\pi_{t+1}", "+\\ln\\beta)", size=58), 0, -2.75); l2[0].set_color(OK); l2[2].set_color(OK); l2[4].set_color(WARM); l2[5].set_color(BLUE_); l2[6].set_color(BLUE_)
        self.until("sum", offset=-.2); self.play(TransformFromCopy(e[0], l0[0]), FadeIn(l0[1]), TransformFromCopy(e[2], l0[2]), TransformFromCopy(e[3], l0[3]), TransformFromCopy(e[4], l0[4]), run_time=.8); self.cue("ratio", pt=l0[2], inputs=(e[2],)); self.cue("exponent", pt=l0[0], inputs=(e[0],)); self.cue("small", show=(sm,), pt=sm); self.until("roughly", offset=-.1); self.unpoint(.1); self.play(*[TransformFromCopy(l0[k], l1[k]) for k in range(5)], run_time=.6); self.point(l1[2], inputs=(l0[2],)); self.cue("divide", show=(dv,), pt=dv)
        self.until("sign", offset=-.2); self.unpoint(.1); self.play(TransformFromCopy(l1[0], l2[0]), FadeIn(l2[1]), TransformFromCopy(l1[4], l2[2]), FadeIn(l2[3]), FadeIn(l2[4]), TransformFromCopy(l1[2:4], l2[5:]), run_time=.8); self.cue("consumption", pt=l2[0]); self.cue("consumption", 2, pt=l2[2]); self.cue("one", 2, pt=l2[4]); self.cue("bracket", pt=l2[5:])
        self.hold()

        # ---- 4. output, numbers ----
        self.play(*self.step(4), *self.clear_but(l2), run_time=.5); self.play(l2.animate.scale(.85).move_to([0, 1.5, 0]), run_time=.35)
        y2 = at(M("\\ln Y_t", "=", "\\ln E_tY_{t+1}", "\\,-\\,", "\\tfrac1\\sigma", "\\,(i_t-E_t\\pi_{t+1}", "+\\ln\\beta)", size=58 * .85), 0, 1.5)
        for k, c in ((0, OK), (2, OK), (4, WARM), (5, BLUE_), (6, BLUE_)): y2[k].set_color(c)
        cy = at(M("Y=C", size=44, color=OK), -5.6, .55); g4 = at(M("\\sigma=1,\\quad\\ln\\beta=-1\\%,\\quad E_tY_{t+1}=10", size=40, color=SOFT), .8, .55)
        t = Table([["\\text{rate}", "\\text{expected inflation}", "\\text{bracket}", "\\text{output}"], ["1", "0", "1-0-1=0", "10.00"], ["2", "0", "2-0-1=1", "10-0.1=9.90"], ["2", "1", "2-1-1=0", "10.00"]], widths=[1.6, 3.6, 3.5, 3.8], row_h=.78, size=48, head_size=38); at(t, 0, -1.65); K = t.cells; self.rows(t, 1, 2, 3); n4 = at(T("rates in % a quarter", 24, SOFT), 5.0, -3.5)
        for r in (1, 2, 3): K[r][3].set_color(OK)
        self.cue("made", show=(cy,), pt=cy); self.until("output", offset=-.1); self.unpoint(.1); self.play(Transform(l2, y2), run_time=.6); self.cue("Sigma", show=(g4,), pt=g4); self.until("Say", offset=-.2); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], FadeIn(n4), run_time=.25); self.add(t)
        self.until("one", 3, offset=-.1); self.lit(K[1][0], K[1][1]); self.point(K[1][0]); self.until("minus", 3, offset=-.1); self.lit(K[1][2]); self.point(K[1][2], inputs=(K[1][0], K[1][1])); self.until("ten", 2, offset=-.1); self.lit(K[1][3]); self.point(K[1][3], inputs=(K[1][2],))
        self.until("two", offset=-.1); self.lit(K[2][0], K[2][1]); self.point(K[2][0]); self.until("bracket", 2, offset=-.1); self.lit(K[2][2]); self.point(K[2][2], inputs=(K[2][0], K[2][1])); self.until("nine", offset=-.1); self.lit(K[2][3]); self.point(K[2][3], inputs=(K[2][2],))
        self.until("inflation", offset=-.1); self.lit(K[3][0], K[3][1]); self.point(K[3][1]); self.until("bracket", 3, offset=-.1); self.lit(K[3][2]); self.point(K[3][2], inputs=(K[3][0], K[3][1])); self.until("ten", 3, offset=-.1); self.lit(K[3][3]); self.point(K[3][3], inputs=(K[3][2],)); self.cue("real", pt=l2[5])
        self.hold()

        # ---- 5. hats ----
        self.play(*self.step(5), *self.clear_but(l2), run_time=.5)
        ss = at(M("\\ln Y^{ss}", "=", "\\ln Y^{ss}", "\\,-\\,", "\\tfrac1\\sigma", "\\,(i^{ss}-0", "+\\ln\\beta)", size=58 * .85), 0, .55); ss[4].set_color(WARM); tn = at(T("our line", 26, SOFT), -6.0, 1.5); ts = at(T("normal", 26, SOFT), -6.0, .55)
        nr = at(M("i^{ss}=-\\ln\\beta=1\\%", size=46, color=BLUE_), 0, -.4); h = at(self.isx(72), 0, -1.85); hn = at(T("hat: distance from normal", 29, SOFT), -3.3, -3.0); nm = at(T("New Keynesian IS curve", 32, WARM), 3.6, -3.0)
        self.play(FadeIn(tn), run_time=.15); self.cue("normal", 2, show=(ss, ts), pt=ts); self.cue("output", pt=VGroup(ss[0], ss[2])); self.cue("inflation", pt=ss[5][-1]); self.cue("bracket", pt=ss[5:]); self.cue("minus", show=(nr,), pt=nr, inputs=(ss[5:],)); self.cue("line", pt=ss, inputs=(l2,))
        self.until("gone", offset=-.4); self.unpoint(.1); self.play(*[TransformFromCopy(l2[k], h[k]) for k in range(5)], TransformFromCopy(l2[5:], h[5]), run_time=.8); self.cue("hat", show=(hn,), pt=hn); self.cue("This", show=(nm,), pt=h, inputs=(nm,))
        self.hold()

        # ---- 6. read ----
        self.play(*self.step(6), *self.clear_but(h), run_time=.5); self.play(h.animate.scale(.85).move_to([0, 1.4, 0]), run_time=.35)
        t = Table([["\\text{one change}", "\\text{sum}", "\\text{output today}"], ["\\text{interest rate }+1", "0-1\\times(1-0)", "-1\\%"], ["\\text{expected inflation }+1", "0-1\\times(0-1)", "+1\\%"], ["\\text{expected output }+2", "2-1\\times(0-0)", "+2\\%"]], widths=[5.0, 3.9, 3.0], row_h=.88, size=46, head_size=36); at(t, 0, -1.05); K = t.cells; self.rows(t, 1, 2, 3); s6 = at(M("\\sigma=1", size=42, color=WARM), 5.9, 1.4); c6 = at(T("fixed menus: cafés make what people order", 29, SOFT), 0, -3.2)
        for r in (1, 2, 3): K[r][2].set_color(OK)
        self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], FadeIn(s6), run_time=.25); self.add(t)
        for r, w, o in ((1, "interest", "falls"), (2, "inflation", "rises"), (3, "output", "spend")):
            occ = 3 if r == 3 else 1
            self.until(w, occ, offset=-.2); self.lit(K[r][0]); self.point(K[r][0], inputs=(h[5] if r < 3 else h[2],)); self.until(o, offset=-.1); self.lit(K[r][1], K[r][2]); self.point(K[r][2], inputs=(K[r][1],))
        self.cue("fixed", show=(c6,), pt=c6)
        self.hold()

        # ---- 7. sigma ----
        self.play(*self.step(7), *self.clear_but(h), run_time=.5)
        t = Table([["\\sigma", "\\tfrac1\\sigma", "\\text{rate }+1\\text{: output}"], ["\\tfrac12", "2", "-2\\times1=-2\\%"], ["1", "1", "-1\\times1=-1\\%"], ["2", "\\tfrac12", "-\\tfrac12\\times1=-0.5\\%"]], widths=[1.6, 1.6, 4.8], row_h=.92, size=50, head_size=40); at(t, -2.4, -1.15); K = t.cells; self.rows(t, 1, 2, 3)
        r7 = [at(T(s, 30, c), 4.3, y) for s, c, y in (("large σ:", WARM, -.2), ("a lean quarter hurts", INK, -.8), ("smooth path", INK, -1.4), ("weak effect of the rate", BLUE_, -2.2))]
        self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.25); self.add(t); self.cue("sigma", pt=h[4]); self.cue("rate", 2, pt=K[0][2])
        self.until("half", offset=-.2); self.lit(*K[1][:2]); self.until("two", offset=-.1); self.lit(K[1][2]); self.point(K[1][2], inputs=(K[1][1],)); self.until("sigma", 3, offset=-.1); self.lit(*K[2][:2]); self.until("one", 4, offset=-.1); self.lit(K[2][2]); self.point(K[2][2], inputs=(K[2][1],)); self.until("sigma", 4, offset=-.1); self.lit(*K[3][:2]); self.until("half", 2, offset=-.1); self.lit(K[3][2]); self.point(K[3][2], inputs=(K[3][1],))
        self.cue("large", show=(r7[0],), pt=r7[0]); self.cue("lean", show=(r7[1],), pt=r7[1]); self.cue("smooth", show=(r7[2],), pt=r7[2]); self.cue("less", show=(r7[3],), pt=r7[3])
        self.hold()

        # ---- 8. gap ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        xd = at(M("x_t", "=", "\\hat y_t", "-", "\\hat y_t^f", size=48), -3.4, 1.55); xd[0].set_color(WARM); xd[4].set_color(ORANGE_); yk = at(T("yardstick: output with free prices", 26, ORANGE_), 2.6, 1.55)
        rr = at(M("\\hat r_t=\\hat i_t-E_t\\pi_{t+1}\\text{: real rate}", size=36, color=BLUE_), 0, -3.35)
        a = at(M("\\hat y_t", "=", "E_t\\hat y_{t+1}", "\\,-\\,\\tfrac1\\sigma\\hat r_t", size=50), 0, .65)
        b = at(M("\\hat y_t", "-\\hat y_t^f", "\\;=\\;", "E_t\\hat y_{t+1}", "-E_t\\hat y_{t+1}^f", "\\;-\\,\\tfrac1\\sigma\\hat r_t\\;", "+E_t\\hat y_{t+1}^f", "-\\hat y_t^f", size=50), 0, -.55); b[1].set_color(ORANGE_); b[4].set_color(ORANGE_); b[6].set_color(ORANGE_); b[7].set_color(ORANGE_)
        c = at(M("x_t", "\\;=\\;", "E_tx_{t+1}", "\\;-\\,\\tfrac1\\sigma\\hat r_t\\;", "+\\;\\hat u_t", size=64), 0, -2.05); c[0].set_color(WARM); c[2].set_color(WARM); c[4].set_color(ACCENT)
        self.play(FadeIn(a), FadeIn(rr), run_time=.25); self.cue("gap", show=(xd,), pt=xd[0]); self.cue("yardstick", show=(yk,), pt=xd[4], inputs=(yk,)); self.until("take", offset=-.2); self.unpoint(.1); self.play(TransformFromCopy(a[0], b[0]), FadeIn(b[2]), TransformFromCopy(a[2], b[3]), TransformFromCopy(a[3], b[5]), run_time=.5); self.cue("yardstick", 2, show=(b[1], b[7]), pt=b[1], inputs=(b[7],)); self.cue("yardstick", 3, show=(b[4],), pt=b[4]); self.cue("add", show=(b[6],), pt=b[6], inputs=(b[4],))
        self.until("today", offset=-.4); self.play(TransformFromCopy(b[:2], c[0]), FadeIn(c[1]), run_time=.35); self.point(c[0], inputs=(b[:2],)); self.until("expected", offset=-.1); self.play(TransformFromCopy(b[3:5], c[2]), run_time=.35); self.point(c[2], inputs=(b[3:5],)); self.until("rest", offset=-.1); self.play(TransformFromCopy(b[5], c[3]), TransformFromCopy(b[6:], c[4]), run_time=.35); self.point(c[4], inputs=(b[6:],)); self.cue("slide", pt=c)
        self.hold()

        # ---- 9. pause ----
        self.play(*self.step(9), *self.clear_but(c), run_time=.5); self.play(c.animate.scale(.85).move_to([0, 1.45, 0]), run_time=.35)
        ud = at(M("\\hat u_t=E_t\\hat y_{t+1}^f-\\hat y_t^f", size=40, color=ACCENT), 0, .6); b9 = [at(T(s, 33, cc), 0, y) for s, cc, y in (("yardstick today: +2%     next quarter: 0", ORANGE_, -.35), ("real rate: 0", BLUE_, -1.05), ("gap expected for the next quarter: 0", WARM, -1.75))]; q9 = at(T("gap today:  +2,  0  or  −2 ?", 42, WARM), -.6, -2.85)
        self.cue("machines", show=(ud,)); self.cue("two", show=(b9[0],), pt=b9[0]); self.cue("bank", show=(b9[1],), pt=b9[1], inputs=(c[3],)); self.cue("expect", show=(b9[2],), pt=b9[2], inputs=(c[2],)); self.cue("How", show=(q9,), pt=q9); self.hold(-.3); self.unpoint(.1); self.countdown(3, [5.2, -2.85, 0])

        # ---- 10. answer ----
        self.play(*self.step(10), *self.clear_but(c, ud), run_time=.5)
        t = Table([["\\text{machines}", "\\text{yardstick today}", "\\text{next}", "\\hat u_t", "\\text{spending}", "\\text{gap}"], ["\\text{one quarter}", "2", "0", "0-2=-2", "0", "-2"], ["\\text{for good}", "2", "2", "2-2=0", "2", "0"]], widths=[2.7, 3.2, 1.6, 2.6, 2.0, 1.4], row_h=.95, size=46, head_size=34); at(t, 0, -1.0); K = t.cells; self.rows(t, 1, 2); w10 = at(T("the town could make more, but nobody buys it", 30), 0, -2.95)
        for r in (1, 2):
            K[r][5].set_color(WARM); K[r][3].set_color(ACCENT)
            for k in (1, 2): K[r][k].set_color(ORANGE_)
            K[r][4].set_color(OK)
        self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.25); self.add(t); self.lit(K[1][0], K[1][5]); self.point(K[1][5]); self.until("hat", offset=-.1); self.lit(K[1][1], K[1][2], K[1][3]); self.until("zero", offset=-.1); self.point(K[1][2]); self.until("two", 2, offset=-.1); self.point(K[1][3], inputs=(K[1][2], K[1][1])); self.cue("gap", pt=K[1][5], inputs=(K[1][3],))
        self.until("spend", offset=-.1); self.lit(K[1][4]); self.point(K[1][4]); self.cue("could", show=(w10,), pt=w10); self.until("good", offset=-.1); self.lit(K[2][0], K[2][1]); self.point(K[2][0]); self.until("two", 4, offset=-.1); self.lit(K[2][2]); self.point(K[2][2]); self.until("zero", 2, offset=-.2); self.lit(K[2][3]); self.point(K[2][3], inputs=(K[2][2], K[2][1])); self.until("spend", 2, offset=-.1); self.lit(K[2][4]); self.point(K[2][4]); self.until("no", offset=-.1); self.lit(K[2][5]); self.point(K[2][5], inputs=(K[2][4], K[2][1]))
        self.hold()

        # ---- 11. natural rate ----
        self.play(*self.step(11), *self.clear_but(c), run_time=.5)
        rb = at(T("machines for one quarter: u-hat = −2,  σ = 1", 29, ACCENT), 0, .65); z1 = at(M("0", "=", "0", "\\,-\\,\\tfrac1\\sigma\\,", "\\hat r_t^f", "\\,+\\,\\hat u_t", size=48), -2.7, -.15); z1[4].set_color(OK); zb = at(M("\\tfrac1\\sigma\\,", "\\hat r_t^f", "=", "\\hat u_t", size=48), 2.9, -.15); zb[1].set_color(OK); z2 = at(M("\\hat r_t^f", "=", "\\sigma\\,\\hat u_t", "=", "1\\times(-2)", "=", "-2", size=52), -1.0, -1.15); z2[0].set_color(OK); z2[6].set_color(OK); nn = at(T("natural rate", 30, OK), 4.6, -1.15)
        sm11 = at(M("x_t", "\\;=\\;", "E_tx_{t+1}", "\\,-\\,\\tfrac1\\sigma\\hat r_t", "\\,+\\,\\tfrac1\\sigma\\hat r_t^f", size=46), 0, -2.1); sm11[0].set_color(WARM); sm11[2].set_color(WARM); sm11[4].set_color(OK)
        sh = at(M("x_t", "\\;=\\;", "E_tx_{t+1}", "\\,-\\,\\tfrac1\\sigma", "(\\hat r_t", "\\,-\\,", "\\hat r_t^f)", size=54), 0, -3.05); sh[0].set_color(WARM); sh[2].set_color(WARM); sh[4].set_color(BLUE_); sh[6].set_color(OK)
        self.cue("machines", show=(rb,), pt=rb); self.cue("real", show=(z1,), pt=z1[4]); self.until("Move", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(z1[3:5], zb[:2]), FadeIn(zb[2]), TransformFromCopy(z1[5], zb[3]), run_time=.6); self.point(zb, inputs=(z1,)); self.cue("sigma", 2, show=(z2[:3],), pt=z2[2], inputs=(zb,)); self.cue("One", 3, show=(z2[3:5],), pt=z2[4], inputs=(rb,)); self.cue("two", 2, show=(z2[5:],), pt=z2[6], inputs=(z2[4],)); self.cue("natural", show=(nn,), pt=nn, inputs=(z2[0],)); self.until("place", offset=-.3); self.unpoint(.1); self.play(TransformFromCopy(c[:3], sm11[:3]), TransformFromCopy(c[3], sm11[3]), TransformFromCopy(VGroup(zb[0], zb[1]), sm11[4]), run_time=.7); self.point(sm11[4], inputs=(c[4], zb)); self.until("together", offset=-.4); self.unpoint(.1); self.play(TransformFromCopy(sm11[:3], sh[:3]), TransformFromCopy(sm11[3:], sh[3:]), run_time=.7); self.cue("short", pt=sh); self.cue("real", 2, pt=sh[4]); self.cue("natural", 2, pt=sh[6])
        self.hold()

        # ---- 12. promise ----
        self.play(*self.step(12), *self.clear_but(sh), run_time=.5); self.play(sh.animate.scale(.976).move_to([0, 1.5, 0]), run_time=.35)
        ru = at(M("x_t", "=", "E_tx_{t+1}", "-", "\\hat r_t", size=46), -1.6, .6); ru[0].set_color(WARM); ru[2].set_color(WARM); ru[4].set_color(BLUE_); s12 = at(M("\\sigma=1,\\;\\hat r_t^f=0", size=38, color=SOFT), 3.4, .6)
        t = Table([["\\text{quarter}", "\\text{today}", "1", "2", "3"], ["\\text{real rate}", "0", "0", "-1", "0"], ["\\text{next gap}-\\text{rate}", "1-0", "1-0", "0-(-1)", "0-0"], ["\\text{gap}", "1", "1", "1", "0"]], widths=[4.0, 2.1, 1.9, 2.3, 1.9], row_h=.85, size=50, head_size=38); at(t, 0, -1.55); K = t.cells; self.rows(t, 1, 2, 3)
        for k in range(1, 5): K[1][k].set_color(BLUE_); K[3][k].set_color(WARM)
        self.until("real", offset=-.2); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.25); self.add(t); self.lit(*K[1]); self.point(K[1][0]); self.cue("one", pt=K[1][3]); self.cue("Sigma", show=(s12,), pt=s12); self.cue("gap", show=(ru,), pt=ru)
        self.until("three", offset=-.1); self.lit(K[2][0], K[3][0], K[2][4]); self.point(K[0][4]); self.until("zero", offset=-.1); self.lit(K[3][4]); self.point(K[3][4], inputs=(K[2][4],)); self.until("zero", 2, offset=-.1); self.lit(K[2][3]); self.point(K[2][3], inputs=(K[3][4], K[1][3])); self.until("one", 4, offset=-.1); self.lit(K[3][3]); self.point(K[3][3], inputs=(K[2][3],))
        self.until("next", 2, offset=-.1); self.lit(K[2][2]); self.point(K[2][2], inputs=(K[3][3], K[1][2])); self.until("one", 7, offset=-.1); self.lit(K[3][2]); self.point(K[3][2], inputs=(K[2][2],)); self.until("today", offset=-.1); self.lit(K[2][1]); self.point(K[2][1], inputs=(K[3][2], K[1][1])); self.until("one", 8, offset=-.1); self.lit(K[3][1]); self.point(K[3][1], inputs=(K[2][1],)); self.cue("moved", pt=K[1][1])
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        p = at(T("promise: real rate −1 in quarter 2", 34, BLUE_), 0, 1.45); p2 = at(T("spending today: +1%", 44, WARM), 0, .6); z = at(M("x_t", "\\;=\\;", "E_tx_{t+1}", "\\,-\\,\\tfrac1\\sigma", "(\\hat i_t-E_t\\pi_{t+1})", "+\\;\\hat u_t", size=62), 0, -.8); z[0].set_color(WARM); z[2].set_color(WARM); z[4].set_color(BLUE_); z[5].set_color(ACCENT); sp = at(T("people look ahead and want a smooth path", 30), 0, -1.95); nx = at(T("Next: the central bank's rule, the third equation", 31, SOFT), 0, -3.0)
        self.cue("promise", show=(p, p2), pt=p2, inputs=(p,)); self.cue("see", show=(z,), pt=z[2]); self.cue("smooth", show=(sp,), pt=sp); self.cue("interest", pt=z[4]); self.cue("third", show=(nx,), pt=nx)
        self.hold(.8)


class Closed(Household):
    """C3 (note 4; lab lesson 3 Watch screen; lecture 2.5 clip 3). Cafe town sigma 1, kappa 1/6, delta 1.5, shocks for one quarter: brake 5/4.
    Demand 3.75 -> 3, .5, .75. Cost 2.5 -> -3, 2, 3. Policy 3.75 -> -3, -.5, 3. With delta_x 1.25 (brake 2.5): demand 1.5, .25; cost -1.5, 2.25."""
    TITLE = "Who made the slump? The Taylor rule"
    REF = "2.5 c3"
    STEPS = [
        "Puzzle: two towns, the same report.",
        "Slide 35: the central bank follows a rule.",
        "Why must the reaction be larger than one?",
        "Slide 36: three equations, three unknowns, three kinds of news.",
        "One quarter in the café town: three short lines.",
        "Town 1, a festival: solve it by hand.",
        "Pause: town 2, coffee beans get dearer.",
        "The answer: the bank answers, and output falls.",
        "Town 3: the bank is stricter than its rule.",
        "Compare the three towns.",
        "The same in a picture.",
        "Can the bank do better by looking at output too?",
        "Now you know how to find out who started the slump.",
    ]
    SAY = [
        "Two towns. In both, the interest rate has jumped to three points above normal. In both, output has fallen by three percent. The newspaper writes: the central bank started this slump! In one town, that's true. In the other, it isn't. How can you tell?",
        "So far, we have two equations and three unknowns. The missing one is the central bank's rule, on slide thirty-five. The bank looks at inflation, and then sets its rate. Delta is the bank's reaction. Here, it's one point five. So with inflation of one half, the rate goes up by three quarters of a point. And v is the policy shock: whatever the rule does not explain.",
        "Why one point five? Say inflation rises by one point, and people expect it to stay. A timid bank raises its rate by only zero point eight. But spending follows the real rate. Zero point eight, minus one: that's minus zero point two. Borrowing got cheaper! With one point five, the real rate goes up by one half, and spending slows down. So delta must be larger than one. That's the Taylor principle.",
        "Now put the rule next to the other two equations. This is slide thirty-six. Households: the IS curve. Firms: the Phillips curve. The bank: the Taylor rule. You know the letters. Sigma says how fast baskets lose their worth. Beta, how much the next quarter counts. Kappa, how much inflation one percent of gap brings. And E stands for what people expect. The unknowns are the gap, inflation, and the rate. And there are three kinds of news. You-hat: people want to spend more. Epsilon: costs go up. And v: the bank gets strict.",
        "Let's solve it by hand. The news lasts for one quarter. After that, everything is normal again, so people expect zero for the next quarter. With the numbers of our café town, three short lines are left. The gap is minus the rate, plus you-hat. Inflation is one sixth of the gap, plus epsilon. And the rate is one point five times inflation, plus v.",
        "First, a festival: people want to spend three point seven five percent more. What will the bank do? One point five, times one sixth of the gap: that's a quarter of the gap. Put it into the first line. Now the gap is on both sides. Collect it: five quarters of the gap are three point seven five. So the gap is three. Inflation is one sixth of three: one half. And the rate is one point five times one half: zero point seven five.",
        "The second town has no festival. But coffee beans get dearer. At the same output, prices rise by two point five percent more. What happens to output? Does it rise, stay, or fall?",
        "It falls. The bank answers the higher prices: one point five times two point five is three point seven five, plus a quarter of the gap. Put it into the first line, and collect: five quarters of the gap are minus three point seven five. So the gap is minus three. Inflation is minus one half, plus two point five: two. And the rate is one point five times two: three. If the bank had done nothing, output would not have moved at all.",
        "In the third town, nothing has happened. But the bank gets strict. It goes three point seven five points above its rule. So the rate is a quarter of the gap, plus three point seven five. That's the same line as before, so the gap is minus three again. But inflation is now one sixth of minus three: minus one half. And the rate? One point five times minus one half, plus three point seven five: three.",
        "Now compare. In town two, the gap is minus three, and the rate is plus three. In town three, the gap is minus three, and the rate is plus three. The same report! But look at inflation. Plus two in the town with the dear beans. Minus one half in the town with the strict bank. Every shock leaves its own signs, like a fingerprint.",
        "In a picture, there are two lines. Supply rises, because a boom raises costs. Demand falls, because with more inflation the bank raises its rate, and people spend less. A festival moves demand to the right. Dear beans move supply up. And a strict bank moves demand to the left.",
        "Could the bank do better? Let it look at output too: one and a quarter points for each percent of gap. Then the brake is stronger: two and a half times the gap, where before it was one and a quarter. After the festival, the gap is one and a half instead of three, and inflation is one quarter instead of one half. Both are better. After dear beans, the slump is smaller too: minus one and a half. But inflation is higher: two and a quarter, instead of two. That's a trade-off: two problems, and only one interest rate.",
        "So, who started the slump? A high rate alone doesn't tell you. Ask what happened to prices. If inflation is up, the bank was answering bad news. If inflation is down, the bank was the news. One question is left. We said that people expect everything to be normal afterwards. But is that the only thing they can expect? That's next.",
    ]
    GX, GP, GI = "x", "\\pi", "\\hat i"

    def paint(self, m, **kw):
        """Colours by symbol, for whole parts: x warm, pi blue, i green."""
        for k, c in kw.items(): m[int(k[1:])].set_color(c)
        return m

    def model(self, cx, size=44, dy=.85, top=1.2):
        """The three short lines of the cafe town."""
        a = self.paint(M("x", "=", "-\\hat i", "+\\hat u", size=size), _0=WARM, _2=OK, _3=ACCENT)
        b = self.paint(M("\\pi", "=", "\\tfrac16x", "+\\varepsilon", size=size), _0=BLUE_, _2=WARM, _3=ACCENT)
        c = self.paint(M("\\hat i", "=", "1.5\\,\\pi", "+v", size=size), _0=OK, _2=BLUE_, _3=ACCENT)
        for k, m in enumerate((a, b, c)): left(m, cx, top - k * dy)
        return VGroup(a, b, c)

    def chain(self, lines, x0=.1, ys=(1.55, .75, -.05, -.85, -1.75, -2.65), size=44):
        out = []
        for tex, col, y in zip(lines, (OK, WARM, WARM, WARM, BLUE_, OK), ys):
            m = M(*tex, size=size); m[0].set_color(col); left(m, x0, y); out.append(m)
        return out

    def morph(self, w, o, src, dst, pt=None, inputs=()):
        """At the o-th `w`: build `dst` out of the line(s) before it, then box it."""
        self.until(w, o, offset=-.3); self.unpoint(.1); self.play(*[TransformFromCopy(s, d) for s, d in zip(src, dst)], run_time=.6); self.point(pt if pt is not None else dst[0], inputs=inputs, run_time=.25)

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        def report(head, x):
            h = T(head, 32, SOFT); a = T("interest rate: +3 points", 34, OK); b = T("output: −3%", 34, WARM)
            g = VGroup(h, a, b).arrange(DOWN, buff=.35); bx = RoundedRectangle(width=5.6, height=2.7, corner_radius=.18, color=SOFT, fill_color=PANEL, fill_opacity=1, stroke_width=2).move_to(g).set_z_index(-1)
            return at(VGroup(bx, g), x, .55)
        ra, rb = report("town A", -3.3), report("town B", 3.3); nw = at(T("“The central bank started this slump!”", 38, INK), 0, -1.65); q1 = at(T("True in one town, false in the other. Which?", 38, WARM), 0, -2.75)
        self.play(*self.step(1), run_time=.4)
        self.cue("towns", show=(ra[0], ra[1][0], rb[0], rb[1][0])); self.cue("interest", show=(ra[1][1], rb[1][1]), pt=ra[1][1], inputs=(rb[1][1],)); self.cue("output", show=(ra[1][2], rb[1][2]), pt=ra[1][2], inputs=(rb[1][2],))
        self.cue("newspaper", show=(nw,), pt=nw); self.cue("one", show=(q1,), pt=q1)
        self.hold()

        # ---- 2. the rule ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        e = at(M("\\hat i_t", "\\;=\\;", "\\delta", "\\,\\pi_t", "\\;+\\;", "v_t", size=88), 0, .95); self.paint(e, _0=OK, _2=WARM, _3=BLUE_, _5=ACCENT)
        n0 = at(T("rate, points from normal", 27, OK), -3.1, 1.95); n1 = at(T("inflation, %", 27, BLUE_), .65, 1.95); n2 = at(T("reaction of the bank", 27, WARM), -.9, -.05); n3 = at(T("policy shock", 27, ACCENT), 2.9, -.05)
        ex = at(M("\\delta=1.5,\\;\\;\\pi=0.5:", "\\quad 1.5\\times0.5", "=0.75", size=50), 0, -1.35); ex[2].set_color(OK); vv = at(T("v: what the rule does not explain", 32, ACCENT), 0, -2.6)
        self.cue("rule", show=(e[0], e[1], n0)); self.cue("inflation", show=(e[3], n1), pt=e[3]); self.cue("rate", pt=e[0]); self.cue("Delta", show=(e[2], n2), pt=e[2]); self.cue("one", 2, show=(ex[0],), pt=ex[0])
        self.cue("rate", 2, show=(ex[1], ex[2]), pt=ex[2], inputs=(ex[1],)); self.cue("v", show=(e[4], e[5], n3), pt=e[5]); self.cue("whatever", show=(vv,), pt=vv)
        self.hold()

        # ---- 3. delta > 1 ----
        self.play(*self.step(3), *self.clear_but(e), run_time=.5); self.play(e.animate.scale(.62).move_to([0, 1.65, 0]), run_time=.35)
        t = Table([["\\delta", "\\text{rate}", "\\text{expected inflation}", "\\text{real rate}", "\\text{spending}"], ["0.8", "0.8\\times1=0.8", "1", "0.8-1=-0.2", "\\text{up}"], ["1.5", "1.5\\times1=1.5", "1", "1.5-1=+0.5", "\\text{down}"]], widths=[1.3, 3.1, 3.7, 3.2, 1.9], row_h=.95, size=46, head_size=36); at(t, 0, -.35); K = t.cells; self.rows(t, 1, 2)
        for r in (1, 2): K[r][0].set_color(WARM); K[r][1].set_color(OK); K[r][2].set_color(BLUE_)
        tp = at(T("Taylor principle: δ above 1", 40, WARM), 0, -2.75)
        self.cue("inflation", show=(t.rule, *K[0])); self.add(t); self.until("expect", offset=-.1); self.lit(K[1][2], K[2][2]); self.point(K[1][2]); self.until("timid", offset=-.1); self.lit(K[1][0], K[1][1]); self.point(K[1][1], inputs=(K[1][0],)); self.cue("real", pt=K[0][3])
        self.until("zero", 2, offset=-.1); self.lit(K[1][3]); self.point(K[1][3], inputs=(K[1][1], K[1][2])); self.until("cheaper", offset=-.1); self.lit(K[1][4]); self.point(K[1][4], inputs=(K[1][3],))
        self.until("With", offset=-.1); self.lit(K[2][0], K[2][1]); self.point(K[2][1], inputs=(K[2][0],)); self.until("real", 2, offset=-.1); self.lit(K[2][3]); self.point(K[2][3], inputs=(K[2][1], K[2][2])); self.until("slows", offset=-.1); self.lit(K[2][4]); self.point(K[2][4], inputs=(K[2][3],))
        self.cue("delta", show=(tp,), pt=tp)
        self.hold()

        # ---- 4. the model ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        E1 = M("x_t", "=E_tx_{t+1}-\\tfrac1\\sigma(\\hat i_t-E_t\\pi_{t+1})", "+\\,\\hat u_t", size=40); E2 = M("\\pi_t", "=\\beta E_t\\pi_{t+1}+\\kappa x_t", "+\\,\\varepsilon_t", size=40); E3 = M("\\hat i_t", "=\\delta\\pi_t", "+\\,v_t", size=40)
        for m, c, y in ((E1, WARM, 1.6), (E2, BLUE_, .75), (E3, OK, -.1)): m[0].set_color(c); m[2].set_color(ACCENT); left(m, -2.6, y)
        who = [left(T(s, 29, SOFT), -6.7, y) for s, y in (("households: IS curve", 1.6), ("firms: Phillips curve", .75), ("bank: Taylor rule", -.1))]
        nn = [left(T(s, 24, ACCENT), 4.1, y) for s, y in (("people spend more", 1.6), ("costs go up", .75), ("the bank gets strict", -.1))]
        df = [left(T(s, 27, INK), x, y) for s, x, y in (("σ: how fast baskets lose their worth", -6.7, -.95), ("β: how much the next quarter counts", .35, -.95), ("κ: inflation for each percent of gap", -6.7, -1.5), ("E: what people expect today", .35, -1.5))]
        un = at(M("\\text{unknown:}\\quad", "x_t", "\\text{ (gap)}\\quad", "\\pi_t", "\\text{ (inflation)}\\quad", "\\hat i_t", "\\text{ (rate)}", size=44), 0, -2.35); self.paint(un, _1=WARM, _3=BLUE_, _5=OK)
        nw4 = at(T("news from outside the model: u-hat, ε, v", 30, ACCENT), 0, -3.1)
        self.cue("rule", show=(E3[0], E3[1], who[2]), pt=E3[:2]); self.cue("Households", show=(E1[0], E1[1], who[0]), pt=who[0], inputs=(E1[:2],)); self.cue("Firms", show=(E2[0], E2[1], who[1]), pt=who[1], inputs=(E2[:2],)); self.cue("bank", pt=who[2], inputs=(E3[:2],))
        for w, d in zip(("Sigma", "Beta", "Kappa", "E"), df): self.cue(w, show=(d,), pt=d)
        self.cue("unknowns", show=(un,), pt=un[1]); self.cue("inflation", 2, pt=un[3]); self.cue("rate", pt=un[5]); self.cue("news", show=(nw4,), pt=nw4)
        self.cue("people", 2, show=(E1[2], nn[0]), pt=E1[2], inputs=(nn[0],)); self.cue("Epsilon", show=(E2[2], nn[1]), pt=E2[2], inputs=(nn[1],)); self.cue("v", show=(E3[2], nn[2]), pt=E3[2], inputs=(nn[2],))
        self.hold()

        # ---- 5. three short lines ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        for m, y in ((E1, 1.45), (E2, .65), (E3, -.15)): m.scale(.92); left(m, -6.6, y)
        ex5 = left(T("after this quarter: normal", 27, SOFT), -6.6, -1.35); z5 = left(M("E_tx_{t+1}=0,\\quad E_t\\pi_{t+1}=0", size=40), -6.6, -2.0); p5 = left(M("\\sigma=1,\\quad\\kappa=\\tfrac16,\\quad\\delta=1.5", size=40, color=SOFT), -6.6, -2.85)
        sh = self.model(1.9, size=60, dy=1.35, top=1.3); ar = Arrow([.15, .2, 0], [1.4, .2, 0], color=SOFT, stroke_width=4, buff=0)
        self.play(FadeIn(E1), FadeIn(E2), FadeIn(E3), run_time=.25); self.cue("normal", show=(ex5,), pt=ex5); self.cue("zero", show=(z5,), pt=z5); self.cue("numbers", show=(p5,), pt=p5); self.cue("short", show=(ar,))
        self.morph("gap", 1, (E1,), (sh[0],), inputs=(E1,)); self.morph("Inflation", 1, (E2,), (sh[1],), inputs=(E2,)); self.morph("rate", 2, (E3,), (sh[2],), inputs=(E3,))
        self.hold()

        # ---- 6. festival ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        mo = self.model(-6.3); f6 = left(M("\\hat u=3.75,\\;\\;\\varepsilon=0,\\;\\;v=0", size=38, color=ACCENT), -6.3, -1.65); sep = Line([-.75, 1.9, 0], [-.75, -3.1, 0], color=SOFT, stroke_width=2)
        d = self.chain([("\\hat i", "=1.5\\times\\tfrac16x", "=\\tfrac14x"), ("x", "=-\\tfrac14x", "+\\,3.75"), ("\\tfrac54x", "=3.75"), ("x", "=3.75\\times\\tfrac45", "=3"), ("\\pi", "=\\tfrac16\\times3", "=0.5"), ("\\hat i", "=1.5\\times0.5", "=0.75")])
        self.play(FadeIn(mo), FadeIn(sep), run_time=.25); self.cue("festival", show=(f6,), pt=f6); self.cue("bank", pt=mo[2]); self.cue("One", show=(d[0][:2],), pt=d[0][1], inputs=(mo[1][2], mo[2][2])); self.cue("quarter", show=(d[0][2],), pt=d[0][2], inputs=(d[0][1],))
        self.morph("first", 2, (mo[0][:2], d[0][2], mo[0][3]), (d[1][0], d[1][1], d[1][2]), pt=d[1], inputs=(mo[0], d[0][2])); self.cue("both", pt=d[1][0], inputs=(d[1][1],)); self.morph("five", 3, (d[1][:2], d[1][2]), (d[2][0], d[2][1]), pt=d[2], inputs=(d[1],)); self.cue("three", 3, show=(d[3],), pt=d[3][2], inputs=(d[3][1],))
        self.cue("Inflation", show=(d[4],), pt=d[4][2], inputs=(d[3][2], d[4][1])); self.cue("rate", show=(d[5][:2],), pt=d[5][1], inputs=(d[4][2],)); self.cue("zero", show=(d[5][2],), pt=d[5][2], inputs=(d[5][1],))
        self.hold()

        # ---- 7. pause ----
        self.play(*self.step(7), *self.clear_but(mo), run_time=.5)
        b7 = [at(T(s, 36, c), 2.9, y) for s, c, y in (("no festival", SOFT, 1.2), ("coffee beans get dearer", INK, .4))]; e7 = at(M("\\varepsilon=2.5", size=56, color=ACCENT), 2.9, -.55); q7 = at(T("output:  up,  no change,  or  down?", 40, WARM), -.8, -2.6)
        self.cue("no", show=(b7[0],)); self.cue("coffee", show=(b7[1],), pt=b7[1]); self.cue("prices", show=(e7,), pt=e7, inputs=(mo[1][3],)); self.cue("output", 2, show=(q7,), pt=q7); self.hold(-.3); self.unpoint(.1); self.countdown(3, [5.6, -2.6, 0])

        # ---- 8. cost shock ----
        self.play(*self.step(8), *self.clear_but(mo), run_time=.5)
        f8 = left(M("\\hat u=0,\\;\\;\\varepsilon=2.5,\\;\\;v=0", size=38, color=ACCENT), -6.3, -1.65)
        d = self.chain([("\\hat i", "=1.5\\,(\\tfrac16x+2.5)", "=\\tfrac14x+3.75"), ("x", "=-\\tfrac14x", "-\\,3.75"), ("\\tfrac54x", "=-3.75"), ("x", "=-3.75\\times\\tfrac45", "=-3"), ("\\pi", "=\\tfrac16\\times(-3)+2.5", "=2"), ("\\hat i", "=1.5\\times2", "=3")])
        no = left(T("bank does nothing: output stays", 26, SOFT), -6.3, -2.65)
        self.play(FadeIn(sep), FadeIn(f8), run_time=.2); self.cue("bank", pt=mo[2]); self.cue("one", show=(d[0][:2],), pt=d[0][1], inputs=(mo[1], mo[2][2])); self.cue("quarter", show=(d[0][2],), pt=d[0][2], inputs=(d[0][1],))
        self.morph("first", 1, (mo[0][:2], d[0][2][:4], d[0][2][4:]), (d[1][0], d[1][1], d[1][2]), pt=d[1], inputs=(mo[0][:3], d[0][2])); self.morph("five", 4, (d[1][:2], d[1][2]), (d[2][0], d[2][1]), pt=d[2], inputs=(d[1],)); self.cue("minus", 2, show=(d[3],), pt=d[3][2], inputs=(d[3][1],))
        self.cue("Inflation", show=(d[4],), pt=d[4][2], inputs=(d[3][2], d[4][1])); self.cue("rate", show=(d[5],), pt=d[5][2], inputs=(d[4][2], d[5][1])); self.cue("nothing", show=(no,), pt=no)
        self.hold()

        # ---- 9. policy shock ----
        self.play(*self.step(9), *self.clear_but(mo), run_time=.5)
        f9 = left(M("\\hat u=0,\\;\\;\\varepsilon=0,\\;\\;v=3.75", size=38, color=ACCENT), -6.3, -1.65)
        d = self.chain([("\\hat i", "=1.5\\times\\tfrac16x+3.75", "=\\tfrac14x+3.75"), ("x", "=-\\tfrac14x", "-\\,3.75"), ("\\tfrac54x", "=-3.75"), ("x", "=-3.75\\times\\tfrac45", "=-3"), ("\\pi", "=\\tfrac16\\times(-3)", "=-0.5"), ("\\hat i", "=1.5\\times(-0.5)+3.75", "=3")])
        self.play(FadeIn(sep), run_time=.2); self.cue("strict", show=(f9,), pt=f9, inputs=(mo[2][3],)); self.cue("rate", show=(d[0],), pt=d[0][2], inputs=(d[0][1],)); self.morph("same", 1, (d[0][2], d[0][2]), (d[1], d[2]), pt=d[1], inputs=(d[0][2],)); self.cue("gap", 2, show=(d[3],), pt=d[3][2], inputs=(d[2], d[3][1]))
        self.cue("inflation", show=(d[4],), pt=d[4][2], inputs=(d[3][2], d[4][1])); self.cue("One", show=(d[5][:2],), pt=d[5][1], inputs=(d[4][2],)); self.cue("three", 5, show=(d[5][2],), pt=d[5][2], inputs=(d[5][1],))
        self.hold()

        # ---- 10. compare ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        t = Table([["\\text{town}", "\\text{gap}", "\\text{inflation}", "\\text{rate}"], ["\\text{1: festival}", "+3", "+0.5", "+0.75"], ["\\text{2: dear beans}", "-3", "+2", "+3"], ["\\text{3: strict bank}", "-3", "-0.5", "+3"]], widths=[4.4, 2.4, 2.8, 2.4], row_h=1.0, size=58, head_size=42); at(t, 0, -.1); K = t.cells
        for r in (1, 2, 3): K[r][1].set_color(WARM); K[r][2].set_color(BLUE_); K[r][3].set_color(OK)
        self.rows(t, 2, 3)
        for r in (2, 3): K[r][2].set_opacity(0)
        fp = at(T("three signs: a fingerprint", 36, WARM), 0, -2.95)
        self.play(FadeIn(t), run_time=.3); self.rows(t, 2, 3); self.until("two", offset=-.1); self.lit(K[2][0], K[2][1]); self.point(K[2][1]); self.until("rate", offset=-.1); self.lit(K[2][3]); self.point(K[2][3])
        self.until("three", 3, offset=-.1); self.lit(K[3][0], K[3][1]); self.point(K[3][1]); self.until("rate", 2, offset=-.1); self.lit(K[3][3]); self.point(K[3][3]); self.cue("same", pt=VGroup(K[2][3], K[3][3]), inputs=(VGroup(K[2][1], K[3][1]),))
        self.cue("inflation", pt=K[0][2]); self.until("Plus", 3, offset=-.1); self.lit(K[2][2]); self.point(K[2][2], inputs=(K[2][0],)); self.until("Minus", 3, offset=-.1); self.lit(K[3][2]); self.point(K[3][2], inputs=(K[3][0],)); self.cue("fingerprint", show=(fp,), pt=fp)
        self.hold()

        # ---- 11. picture ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        A = Axes(x_range=[-6, 6, 3], y_range=[-3, 3.5, 1], x_length=8.2, y_length=4.7, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(A, -2.55, -.75)
        def ln(f, c, lo=-6, hi=6, **kw): return Line(A.c2p(lo, f(lo)), A.c2p(hi, f(hi)), color=c, stroke_width=6, **kw)
        def dem(s): return ln(lambda x: (s - x) / 1.5, ORANGE_, lo=max(-6, s - 5.25), hi=min(6, s + 4.5))
        S0, D0 = ln(lambda x: x / 6, BLUE_), dem(0); S1, D1, D2 = ln(lambda x: x / 6 + 2.5, BLUE_), dem(3.75), dem(-3.75)
        lx = at(T("gap", 26, SOFT), 1.9, -.62); ly = at(T("inflation", 26, SOFT), -3.4, 1.75); ls = at(T("supply", 28, BLUE_), 2.25, .25); ld = at(T("demand", 28, ORANGE_), 1.35, -2.95)
        dot = Dot(A.c2p(0, 0), radius=.12, color=INK).set_z_index(3)
        def lab(s, c, x, y): return Dot(A.c2p(x, y), radius=.13, color=c).set_z_index(3), T(s, 26, c)
        L = [("festival:  (3, 0.5)", WARM, 3, .5, .55), ("dear beans:  (−3, 2)", BAD, -3, 2, -.35), ("strict bank:  (−3, −0.5)", ACCENT, -3, -.5, -1.25)]
        P = [lab(s, c, x, y) for s, c, x, y, _ in L]
        for (dd, tx), (_, _, _, _, y) in zip(P, L): left(tx, 3.2, y)
        self.play(FadeIn(A), FadeIn(lx), FadeIn(ly), run_time=.25); self.cue("Supply", show=(S0, ls), pt=ls); self.cue("Demand", show=(D0, ld, dot), pt=ld)
        self.until("festival", offset=-.1); self.unpoint(.1); g0 = D0.copy().set_stroke(opacity=.35); self.add(g0); self.play(Transform(D0, D1), run_time=.7); self.play(FadeIn(P[0][0]), FadeIn(P[0][1]), run_time=.2); self.point(P[0][1], inputs=(P[0][0],))
        self.until("Dear", offset=-.3); self.unpoint(.1); self.play(Transform(D0, g0.copy().set_stroke(opacity=1)), run_time=.35); s0 = S0.copy().set_stroke(opacity=.35); self.add(s0); self.play(Transform(S0, S1), run_time=.6); self.play(FadeIn(P[1][0]), FadeIn(P[1][1]), run_time=.2); self.point(P[1][1], inputs=(P[1][0],))
        self.until("strict", offset=-.3); self.unpoint(.1); self.play(Transform(S0, s0.copy().set_stroke(opacity=1)), run_time=.35); self.play(Transform(D0, D2), run_time=.6); self.play(FadeIn(P[2][0]), FadeIn(P[2][1]), run_time=.2); self.point(P[2][1], inputs=(P[2][0],))
        self.hold(.4)

        # ---- 12. trade-off ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        r0 = at(M("\\hat i=1.5\\,\\pi", "+1.25\\,x", size=52), -3.6, 1.55); r0[1].set_color(WARM); br = at(M("x+\\tfrac14x", "+1.25\\,x", "=2.5\\,x", size=44), 3.6, 2.0); br[1].set_color(WARM); b0 = at(M("\\text{before:}\\;", "x+\\tfrac14x", "=1.25\\,x", size=38, color=SOFT), 3.6, 1.3)
        t = Table([["\\text{shock}", "\\text{bank looks at}", "\\text{gap}", "\\text{inflation}"], ["\\text{festival}", "\\pi", "3.75/1.25=3", "\\tfrac16\\times3=0.5"], ["\\hat u=3.75", "\\pi\\text{ and }x", "3.75/2.5=1.5", "\\tfrac16\\times1.5=0.25"], ["\\text{dear beans}", "\\pi", "-3.75/1.25=-3", "\\tfrac16\\times(-3)+2.5=2"], ["1.5\\,\\varepsilon=3.75", "\\pi\\text{ and }x", "-3.75/2.5=-1.5", "\\tfrac16\\times(-1.5)+2.5=2.25"]], widths=[2.3, 2.4, 3.7, 4.9], row_h=.78, size=38, head_size=34); at(t, 0, -.95); K = t.cells
        for r in (1, 2, 3, 4): K[r][2].set_color(WARM); K[r][3].set_color(BLUE_)
        tr = at(T("cost shock: a smaller slump, but more inflation", 32, WARM), 0, -3.3)
        self.cue("output", show=(r0,), pt=r0[1]); self.cue("brake", show=(br,), pt=br[2], inputs=(br[:2],)); self.cue("before", show=(b0,), pt=b0[2], inputs=(b0[1],)); self.until("After", offset=-.3); self.rows(t, 2, 3, 4); K[2][0].set_opacity(1); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], *[FadeIn(m) for m in K[1]], FadeIn(K[2][0]), run_time=.25); self.add(t)
        self.until("gap", 3, offset=-.1); self.lit(K[2][1], K[2][2]); self.point(K[2][2], inputs=(K[1][2],)); self.until("inflation", offset=-.1); self.lit(K[2][3]); self.point(K[2][3], inputs=(K[1][3],)); self.until("After", 2, offset=-.1); self.lit(*K[3], K[4][0]); self.point(K[3][0], inputs=(K[4][0],))
        self.until("minus", offset=-.1); self.lit(K[4][1], K[4][2]); self.point(K[4][2], inputs=(K[3][2],)); self.until("inflation", 2, offset=-.1); self.lit(K[4][3]); self.point(K[4][3], inputs=(K[3][3],)); self.cue("trade-off", show=(tr,), pt=tr)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        h = at(T("rate +3,  output −3%", 40, INK), 0, 1.45); u1 = at(T("inflation up:  the bank was answering", 40, BLUE_), 0, .2); u2 = at(T("inflation down:  the bank was the news", 40, WARM), 0, -.75); nx = at(T("Next: is “everything normal” the only thing people can expect?", 30, SOFT), 0, -2.6)
        self.cue("high", show=(h,), pt=h); self.cue("up", show=(u1,), pt=u1); self.cue("down", show=(u2,), pt=u2); self.cue("question", show=(nx,), pt=nx)
        self.hold(.8)
