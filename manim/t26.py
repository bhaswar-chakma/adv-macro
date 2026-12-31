"""Clips for topic 2.6 One equilibrium or many? Kit: manim/kit.py (rules: _manim-rules.md). Render: see manim/t23.py.
C1 Rumour -> site/media/t26-rumour.mp4
C2 Principle -> site/media/t26-principle.mp4"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t21 import at, left, BLUE_, ORANGE_  # noqa: E402
from t23 import Household  # noqa: E402


class Rumour(Household):
    """C1 (note 2; lab lesson 1 Watch screen; lecture 2.6 clip 1). Cafe town sigma 1, kappa 1/6, beta 1, i-hat 0: x = x' + pi', pi = pi' + x/6.
    Rumour (6, 3) x 2/3 each quarter. (5, 0) -> 5.83, -.83 -> 7.64, -1.81 -> 10.72, -3.08 = (2, 1) + (3, -1). Roots 2/3, 3/2; slide 37: .73, 1.39."""
    TITLE = "Can a rumour make itself true?"
    REF = "2.6 c1"
    STEPS = [
        "Puzzle: a rumour, and a bank that never moves its rate.",
        "The model with a fixed rate: two short lines.",
        "What does the rumour do today?",
        "Will people turn out to be right?",
        "The loop: how a belief confirms itself.",
        "Any size works: endlessly many answers.",
        "Pause: a boom of 5%, but no inflation.",
        "This start runs away.",
        "Two special directions.",
        "Every start is a mix of the two.",
        "Find the two numbers by hand.",
        "Count the answers without solving the model.",
        "Now you know why a fixed rate is dangerous.",
    ]
    SAY = [
        "It's a normal morning in our café town. No festival. No dear coffee beans. But a rumour goes round: prices will soon rise faster. And the central bank? It never moves its rate, whatever happens. Can the rumour come true, only because people believe it?",
        "Take the model of slide thirty-six, without any shocks. The rate stays at normal, so its distance from normal is zero. Sigma, how much people insist on a smooth path, is one. Kappa, how strongly a boom moves prices, is one sixth. And beta, the weight of the next quarter, is one. So two short lines are left. The gap today is the gap people expect for tomorrow, plus the inflation they expect. Why inflation? Because with a fixed rate, it makes borrowing cheaper. And inflation today is expected inflation, plus one sixth of the gap.",
        "Now the rumour. For the next quarter, everybody expects inflation of two, and a gap of four. What happens today? The gap is four plus two: six. A boom! And inflation is two, plus one sixth of six: three. So prices rise today, and nothing has happened, except a belief.",
        "But are people right? In the next quarter, the gap must really be four, and inflation two. Let's continue the path. Each number is two thirds of the one before. Check the next quarter. Two point six seven plus one point three three: that's four. And one point three three, plus one sixth of four: that's two. It fits again, and it goes on fitting. In every quarter, people get exactly what they expected.",
        "Here is the loop in words. People expect inflation. The bank does not move, so the real rate falls. Borrowing is cheap, so people spend more. The boom makes production dearer, and prices rise. So the belief was right. Economists call it self-fulfilling.",
        "And the size doesn't matter. Halve the rumour, and both lines still hold. Turn it around: people expect falling prices, and they get a slump. The only thing that matters is that the gap is twice inflation. So there isn't one calm answer. There are endlessly many. And the normal path, with zero everywhere, is only one of them.",
        "Is every start calm, then? Try a boom of five percent, with no inflation. Both lines must hold again in every quarter. Will this boom fade, like the rumour? Or will it grow?",
        "Solve the two lines for tomorrow. Inflation tomorrow is inflation today, minus one sixth of the gap. And the gap tomorrow is the gap today, minus inflation tomorrow. Zero, minus five sixths: that's minus zero point eight three. Five, plus zero point eight three: five point eight three. Go on: seven point six four. Then ten point seven two. It grows and grows. This start is not calm.",
        "Why does one start fade, and the other run away? In this picture, the gap goes to the right, and inflation goes up. There are two special lines. Start on the green line, with a gap of two and inflation of one. For tomorrow, inflation is one, minus two sixths: two thirds. And the gap is two, minus two thirds: four thirds. So both are multiplied by two thirds. Start on the orange line, with three and minus one. Minus one, minus three sixths: minus one and a half. And three, plus one and a half: four and a half. So both are multiplied by three halves. Such a number is called an eigenvalue. Below one, things shrink. Above one, they grow.",
        "And our boom of five, with zero inflation? It's the sum: two and one, plus three and minus one. The green part fades. The orange part grows by half each quarter, and soon it's all you see. So a calm answer needs an orange part of exactly zero. But the green part can have any size. That's the rumour.",
        "How do you find these numbers? Ask that tomorrow is r times today. Put it into both lines, and collect. Multiply the two lines, and x times pie cancels, because neither is zero. Multiply out: r squared, minus thirteen sixths r, plus seven sixths, is one sixth. Take the one sixth over, and the last number is one. Now write it as a product. It's zero if r is two thirds, or if r is three halves.",
        "Now the counting rule, of Blanchard and Kahn. There is one calm answer, if as many eigenvalues are above one as things are free today. Two things are free today: the gap and inflation. Every eigenvalue above one fixes one of them, because its part must be zero. With a fixed rate, only one is above one. So one thing stays free: the rumour. This is not special to our town. With the numbers of slide thirty-seven, the two are zero point seven three, and one point three nine. Again, only one.",
        "So yes: if the bank never moves its rate, a rumour can make itself true. For a single answer, both eigenvalues must be above one. The bank can do that, if it raises its rate when inflation rises. But by how much? That's next.",
    ]

    def two(self, y1=1.35, y2=.45, x0=-6.4, size=52):
        a = M("x", "=", "x'", "+\\pi'", size=size); b = M("\\pi", "=", "\\pi'", "+\\tfrac16x", size=size)
        for m, cs in ((a, (WARM, INK, WARM, BLUE_)), (b, (BLUE_, INK, BLUE_, WARM))):
            for p, c in zip(m, cs): p.set_color(c)
        left(a, x0, y1); left(b, x0, y2)
        return VGroup(a, b)

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=.4)
        a = at(T("café town: a normal quarter", 38, INK), 0, 1.6); b = at(T("no festival,  no dear coffee beans", 32, SOFT), 0, .85)
        r = at(T("“Prices will soon rise faster!”", 44, WARM), 0, -.25); c = at(T("central bank: never moves its rate", 36, OK), 0, -1.4); q = at(T("Can the rumour come true, only because people believe it?", 36, INK), 0, -2.65)
        self.cue("morning", show=(a,), pt=a); self.cue("festival", show=(b,), pt=b); self.cue("rumour", show=(r,), pt=r); self.cue("bank", show=(c,), pt=c); self.cue("rumour", 2, show=(q,), pt=q)
        self.hold()

        # ---- 2. two lines ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        E1 = M("x_t", "=E_tx_{t+1}", "-\\tfrac1\\sigma(\\hat i_t", "-E_t\\pi_{t+1})", size=46); E2 = M("\\pi_t", "=\\beta E_t\\pi_{t+1}", "+\\kappa x_t", size=46)
        E1[0].set_color(WARM); E2[0].set_color(BLUE_); E1[2].set_color(OK); left(E1, -6.4, 1.6); left(E2, -6.4, .7)
        s0 = left(T("no shocks", 28, SOFT), 1.1, 1.75); s1 = left(M("\\hat i_t=0", size=42, color=OK), 3.9, 1.75)
        S2 = [VGroup(left(M(m_, size=40, color=INK), 1.1, y_), left(T(w_, 25, SOFT), 2.75, y_)) for m_, w_, y_ in (("\\sigma=1", "taste for a smooth path", 1.1), ("\\kappa=\\tfrac16", "how a boom moves prices", .4), ("\\beta=1", "weight of the next quarter", -.3))]
        lg = left(T("x: output gap,   π: inflation,   E: expected", 24, SOFT), -6.4, -.1)
        tw = self.two(-1.0, -2.15, -4.9, 66); sm = left(T("′ means: expected for the next quarter", 27, SOFT), -4.9, -3.1)
        w1 = left(T("tomorrow’s gap + cheaper borrowing", 27, INK), .3, -1.0); w2 = left(T("tomorrow’s inflation + today’s boom", 27, INK), .3, -2.15)
        self.play(FadeIn(E1), FadeIn(E2), FadeIn(lg), run_time=.3); self.cue("shocks", show=(s0,), pt=s0); self.cue("zero", show=(s1,), pt=s1, inputs=(E1[2],)); self.cue("Sigma", show=(S2[0],), pt=S2[0]); self.cue("Kappa", show=(S2[1],), pt=S2[1]); self.cue("beta", show=(S2[2],), pt=S2[2])
        self.until("gap", 1, offset=-.3); self.unpoint(.1); self.play(TransformFromCopy(E1, tw[0]), FadeIn(sm), run_time=.7); self.point(tw[0][0], run_time=.25); self.cue("gap", 2, pt=tw[0][2]); self.cue("inflation", pt=tw[0][3]); self.cue("cheaper", show=(w1,), pt=w1, inputs=(tw[0][3],))
        self.until("inflation", 3, offset=-.3); self.unpoint(.1); self.play(TransformFromCopy(E2, tw[1]), run_time=.6); self.point(tw[1][0], run_time=.25); self.cue("expected", pt=tw[1][2]); self.cue("sixth", 2, show=(w2,), pt=tw[1][3])
        self.hold()

        # ---- 3. the rumour today ----
        self.play(*self.step(3), *self.clear_but(tw), run_time=.5); self.play(Transform(tw, self.two()), run_time=.4)
        e1 = at(T("everybody expects for the next quarter:", 30, SOFT), 2.9, 1.5); e2 = at(M("\\pi'=2", size=60, color=BLUE_), 1.7, .6); e3 = at(M("x'=4", size=60, color=WARM), 4.2, .6)
        g = at(M("x", "=4+2", "=6", size=66), -3.2, -1.15); g[0].set_color(WARM); g[2].set_color(WARM); p = at(M("\\pi", "=2+\\tfrac16\\times6", "=3", size=66), 2.9, -1.15); p[0].set_color(BLUE_); p[2].set_color(BLUE_)
        n = at(T("a boom and inflation today, from nothing but a belief", 34, INK), 0, -2.75)
        self.cue("everybody", show=(e1,)); self.cue("two", show=(e2,), pt=e2); self.cue("four", show=(e3,), pt=e3); self.cue("gap", 2, show=(g[0], g[1]), pt=g[1], inputs=(e3, e2, tw[0])); self.cue("six", show=(g[2],), pt=g[2], inputs=(g[1],))
        self.cue("inflation", 2, show=(p[0], p[1]), pt=p[1], inputs=(e2, g[2], tw[1])); self.cue("three", show=(p[2],), pt=p[2], inputs=(p[1],)); self.cue("belief", show=(n,), pt=n)
        self.hold()

        # ---- 4. are they right? ----
        self.play(*self.step(4), *self.clear_but(tw), run_time=.5)
        t = Table([["\\text{quarter}", "x", "\\pi"], ["0", "6", "3"], ["1", "4", "2"], ["2", "2.67", "1.33"], ["3", "1.78", "0.89"]], widths=[1.9, 1.9, 1.9], row_h=.78, size=48, head_size=40); at(t, 3.6, .15); K = t.cells
        for i in range(5): K[i][1].set_color(WARM); K[i][2].set_color(BLUE_)
        self.rows(t, 2, 3, 4); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], *[FadeIn(m) for m in K[1]], run_time=.3); self.add(t)
        c1 = left(M("x", "=", "2.67+1.33", "=4", size=50), -6.4, -.95); c2 = left(M("\\pi", "=", "1.33+\\tfrac16\\times4", "=2", size=50), -6.4, -1.9); c1[0].set_color(WARM); c2[0].set_color(BLUE_); hd = left(T("check quarter 1:", 28, SOFT), -6.4, -.3)
        tt = at(M("\\times\\tfrac23\\text{ each quarter}", size=42, color=OK), 3.6, -2.35); ok = at(T("people get exactly what they expected", 36, OK), 0, -3.2)
        self.until("four", offset=-.1); self.lit(K[2][0], K[2][1]); self.point(K[2][1]); self.until("two", offset=-.1); self.lit(K[2][2]); self.point(K[2][2])
        self.until("path", offset=-.1); self.lit(*K[3], *K[4]); self.cue("thirds", show=(tt,), pt=tt, inputs=(t.column(1, range(1, 5)), t.column(2, range(1, 5))))
        self.cue("Check", show=(hd,), pt=hd); self.cue("Two", 3, show=(c1[:3],), pt=c1[2], inputs=(K[3][1], K[3][2], tw[0])); self.cue("four", 2, show=(c1[3],), pt=c1[3], inputs=(K[2][1],)); self.cue("one", 3, show=(c2[:3],), pt=c2[2], inputs=(K[3][2], K[2][1], tw[1])); self.cue("two", 4, show=(c2[3],), pt=c2[3], inputs=(K[2][2],)); self.cue("exactly", show=(ok,), pt=ok)
        self.hold()

        # ---- 5. loop ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        def box(s, x, y, col):
            tx = T(s, 27, col); bg = RoundedRectangle(width=3.9, height=1.05, corner_radius=.15, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=2).set_z_index(-1); return at(VGroup(bg, tx), x, y)
        B = [box("inflation is expected", -4.75, 1.35, BLUE_), box("the real rate falls", 0, 1.35, OK), box("people spend more", 4.75, 1.35, WARM), box("a boom: costs go up", 4.75, -1.35, WARM), box("prices rise", -4.75, -1.35, BLUE_)]
        def ar(p1, p2): return Arrow(p1, p2, color=SOFT, buff=.08, stroke_width=5, max_tip_length_to_length_ratio=.35)
        A = [ar(B[0].get_right(), B[1].get_left()), ar(B[1].get_right(), B[2].get_left()), ar(B[2].get_bottom(), B[3].get_top()), ar(B[3].get_left(), B[4].get_right()), ar(B[4].get_top(), B[0].get_bottom())]
        fx = at(T("the bank does not move", 26, OK), 0, .5); sf = at(T("self-fulfilling", 44, INK), 0, -2.9); rt = at(T("the belief was right", 28, INK), -2.75, -.35)
        self.cue("expect", show=(B[0],), pt=B[0]); self.cue("bank", show=(fx,), pt=fx); self.cue("real", show=(A[0], B[1]), pt=B[1]); self.cue("spend", show=(A[1], B[2]), pt=B[2]); self.cue("boom", show=(A[2], B[3]), pt=B[3]); self.cue("prices", show=(A[3], B[4]), pt=B[4]); self.cue("belief", show=(A[4], rt), pt=rt); self.cue("self-fulfilling", show=(sf,), pt=sf)
        self.hold()

        # ---- 6. any size ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        ax = Axes(x_range=[0, 7, 1], y_range=[-7, 7, 3], x_length=7.4, y_length=5.0, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -2.6, -.75)
        ly = left(T("output gap, %", 26, SOFT), -6.1, 1.95); lx = left(T("quarter", 26, SOFT), 1.2, -.75)
        def pa(x0, col, w=5): return VMobject(stroke_color=col, stroke_width=w).set_points_as_corners([ax.c2p(k, x0 * (2 / 3) ** k) for k in range(8)])
        def lb(s, x0, col): return T(s, 26, col).next_to(ax.c2p(0, x0), LEFT, buff=.12)
        P = {v: pa(v, WARM if v > 0 else BLUE_) for v in (6, 3, -6)}; Lb = {v: lb(s, v, WARM if v > 0 else BLUE_) for v, s in ((6, "6"), (3, "3"), (-6, "−6"))}
        more = VGroup(*[pa(v, SOFT, 2) for v in (5, 4, 2, 1, -1, -2, -3, -4, -5)]); z = Line(ax.c2p(0, 0), ax.c2p(7, 0), color=OK, stroke_width=6)
        r1 = left(M("x=2\\,\\pi", size=58, color=INK), 2.75, 1.35); r2 = left(T("endlessly many", 36, INK), 2.75, .3); r2b = left(T("calm answers", 36, INK), 2.75, -.25); r3 = left(T("the normal path: zero", 30, OK), 2.75, -1.6)
        self.play(FadeIn(ax), FadeIn(ly), FadeIn(lx), Create(P[6]), FadeIn(Lb[6]), run_time=.6); self.cue("Halve", show=(Lb[3],)); self.play(Create(P[3]), run_time=.5); self.point(Lb[3], inputs=(Lb[6],)); self.cue("falling", show=(Lb[-6],)); self.play(Create(P[-6]), run_time=.5); self.point(Lb[-6]); self.cue("twice", show=(r1,), pt=r1)
        self.until("endlessly", offset=-.2); self.unpoint(.1); self.play(FadeIn(r2), FadeIn(r2b), LaggedStart(*[Create(m) for m in more], lag_ratio=.05), run_time=.7); self.point(VGroup(r2, r2b)); self.cue("normal", show=(z, r3), pt=r3)
        self.hold()

        # ---- 7. pause ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        tw = self.two(1.35, .45); s7 = at(M("x=5,\\quad\\pi=0", size=70, color=INK), 2.8, .9); q7 = at(T("does it fade, or does it grow?", 44, WARM), -.6, -1.6)
        self.play(FadeIn(tw), run_time=.2); self.cue("five", show=(s7,), pt=s7); self.cue("lines", pt=tw); self.cue("fade", show=(q7,), pt=q7); self.hold(-.3); self.unpoint(.1); self.countdown(3, [5.6, -1.6, 0])

        # ---- 8. runs away ----
        self.play(*self.step(8), *self.clear_but(tw), run_time=.5)
        f1 = left(M("\\pi'", "=", "\\pi", "-\\tfrac16x", size=52), -6.4, -.85); f2 = left(M("x'", "=", "x", "-\\pi'", size=52), -6.4, -1.75)
        for m, cs in ((f1, (BLUE_, INK, BLUE_, WARM)), (f2, (WARM, INK, WARM, BLUE_))):
            for q_, c_ in zip(m, cs): q_.set_color(c_)
        fh = left(T("solved for tomorrow:", 28, SOFT), -6.4, -.15)
        t = Table([["\\text{quarter}", "x", "\\pi"], ["0", "5", "0"], ["1", "5+0.83=5.83", "0-\\tfrac56=-0.83"], ["2", "5.83+1.81=7.64", "-\\tfrac56-\\tfrac{5.83}6=-1.81"], ["3", "7.64+3.08=10.72", "-1.81-\\tfrac{7.64}6=-3.08"]], widths=[1.3, 3.8, 4.2], row_h=.88, size=39, head_size=36); at(t, 2.3, -.05); K = t.cells
        for i in range(5): K[i][1].set_color(WARM); K[i][2].set_color(BLUE_)
        self.rows(t, 2, 3, 4); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], *[FadeIn(m) for m in K[1]], run_time=.3); self.add(t); nc = at(T("not calm: it runs away", 38, BAD), 2.75, -2.95)
        self.play(FadeIn(fh), run_time=.2); self.until("Inflation", offset=-.2); self.play(TransformFromCopy(tw[1], f1), run_time=.6); self.point(f1, inputs=(tw[1],)); self.until("gap", 2, offset=-.2); self.play(TransformFromCopy(tw[0], f2), run_time=.6); self.point(f2, inputs=(tw[0],))
        self.until("Zero", offset=-.1); self.lit(K[2][0], K[2][2]); self.point(K[2][2], inputs=(K[1][1], K[1][2], f1)); self.until("Five", 2, offset=-.1); self.lit(K[2][1]); self.point(K[2][1], inputs=(K[1][1], K[2][2], f2)); self.until("seven", offset=-.1); self.lit(*K[3]); self.point(K[3][1], inputs=(K[2][1], K[3][2])); self.until("ten", offset=-.1); self.lit(*K[4]); self.point(K[4][1], inputs=(K[3][1], K[4][2])); self.cue("not", show=(nc,), pt=nc)
        self.hold()

        # ---- 9. two directions ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        pl = Axes(x_range=[-2, 8, 2], y_range=[-3, 3, 1], x_length=7.0, y_length=4.8, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(pl, -3.25, -.75)
        px = at(T("gap", 26, SOFT), -.05, -1.05); py = left(T("inflation", 26, SOFT), -5.2, 1.75)
        gl = Line(pl.c2p(-2, -1), pl.c2p(6, 3), color=OK, stroke_width=5); ol = Line(pl.c2p(-2, 2 / 3), pl.c2p(8, -8 / 3), color=ORANGE_, stroke_width=5)
        def d(x, y, c, r_=.12): return Dot(pl.c2p(x, y), radius=r_, color=c).set_z_index(3)
        def gd(k): return d(2 * (2 / 3) ** k, (2 / 3) ** k, INK)
        def od(k): return d(3 * 1.5 ** k, -1.5 ** k, INK)
        G0, O0 = gd(0), od(0)
        g1 = left(M("(2,\\,1)", "\\times\\tfrac23", "=(1.33,\\,0.67)", size=44, color=OK), .8, 1.45); o1 = left(M("(3,\\,-1)", "\\times\\tfrac32", "=(4.5,\\,-1.5)", size=44, color=ORANGE_), .8, -.1)
        gs = left(M("\\pi'=1-\\tfrac26=0.67", ",\\;\\; x'=2-0.67=1.33", size=33, color=SOFT), .8, .75); os_ = left(M("\\pi'=-1-\\tfrac36=-1.5", ",\\;\\; x'=3+1.5=4.5", size=33, color=SOFT), .8, -.8)
        ev = left(T("this number: an eigenvalue", 28, WARM), .8, -1.55); lo = left(T("below 1: shrinks", 32, OK), .8, -2.25); hi = left(T("above 1: grows", 32, ORANGE_), .8, -2.9)
        self.cue("picture", show=(pl,)); self.cue("gap", show=(px,), pt=px); self.cue("inflation", show=(py,), pt=py); self.until("special", offset=-.1); self.unpoint(.1); self.play(Create(gl), Create(ol), run_time=.6)
        self.cue("two", 2, show=(G0, g1[0]), pt=g1[0], inputs=(G0,)); self.cue("sixths", show=(gs[0],), pt=gs[0]); self.cue("gap", 3, show=(gs[1],), pt=gs[1]); self.cue("multiplied", show=(g1[1], g1[2]), pt=g1[1]); self.play(FadeIn(gd(1)), run_time=.25); self.play(FadeIn(gd(2)), run_time=.25)
        self.cue("three", show=(O0, o1[0]), pt=o1[0], inputs=(O0,)); self.cue("sixths", 2, show=(os_[0],), pt=os_[0]); self.cue("plus", show=(os_[1],), pt=os_[1]); self.cue("multiplied", 2, show=(o1[1], o1[2]), pt=o1[1]); self.play(FadeIn(od(1)), run_time=.25); self.play(FadeIn(od(2)), run_time=.25)
        self.cue("eigenvalue", show=(ev,), pt=ev, inputs=(g1[1], o1[1])); self.cue("Below", show=(lo,), pt=lo); self.cue("Above", show=(hi,), pt=hi)
        self.hold()

        # ---- 10. mix ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        su = at(M("(5,\\,0)", "=", "(2,\\,1)", "+", "(3,\\,-1)", size=64), 0, 1.5); su[2].set_color(OK); su[4].set_color(ORANGE_)
        t = Table([["\\text{quarter}", "\\text{green part of }x", "\\text{orange part of }x", "x"], ["0", "2", "3", "5"], ["1", "1.33", "4.5", "5.83"], ["2", "0.89", "6.75", "7.64"], ["3", "0.59", "10.13", "10.72"]], widths=[1.9, 3.7, 3.9, 2.0], row_h=.68, size=42, head_size=34); at(t, 0, -.8); K = t.cells
        for i in range(5): K[i][1].set_color(OK); K[i][2].set_color(ORANGE_)
        n1 = at(T("calm: orange part = 0", 34, ORANGE_), -3.4, -3.1); n2 = at(T("green part: any size", 34, OK), 3.4, -3.1)
        self.cue("five", show=(su[0],), pt=su[0]); self.cue("two", show=(su[1], su[2]), pt=su[2]); self.cue("three", show=(su[3], su[4]), pt=su[4]); self.cue("green", show=(t,), pt=t.column(1, range(1, 5))); self.cue("orange", pt=t.column(2, range(1, 5))); self.cue("all", pt=K[4][3], inputs=(K[4][1], K[4][2]))
        self.cue("orange", 2, show=(n1,), pt=n1); self.cue("green", 2, show=(n2,), pt=n2)
        self.hold()

        # ---- 11. by hand ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        u1 = left(M("x'", "=\\tfrac76x-\\pi", size=48), -6.4, 1.45); u2 = left(M("\\pi'", "=-\\tfrac16x+\\pi", size=48), -6.4, .55)
        v1 = left(M("r\\,x", "=\\tfrac76x-\\pi", size=48), -6.4, 1.45); v2 = left(M("r\\,\\pi", "=-\\tfrac16x+\\pi", size=48), -6.4, .55)
        fr = left(T("x′ = x − π′ = x − π + x/6", 26, SOFT), -6.4, -.25)
        w1 = left(M("(r-\\tfrac76)\\,x", "=-\\pi", size=48), .6, 1.45); w2 = left(M("(r-1)\\,\\pi", "=-\\tfrac16x", size=48), .6, .55)
        m3 = left(M("(r-\\tfrac76)(r-1)", "=", "\\tfrac16", size=48), -6.4, -1.15); m3b = left(M("r^2-\\tfrac{13}6r+\\tfrac76", "=", "\\tfrac16", size=48), .6, -1.15); m4 = left(M("r^2-\\tfrac{13}6r+1", "=", "0", size=48), -6.4, -2.1); m4b = left(M("(r-\\tfrac23)(r-\\tfrac32)", "=", "0", size=48), .6, -2.1)
        m5 = at(M("r=\\tfrac23", "\\qquad\\text{or}\\qquad", "r=\\tfrac32", size=54), 0, -3.12); m5[0].set_color(OK); m5[2].set_color(ORANGE_)
        ar1 = Arrow([-2.4, 1.0, 0], [.3, 1.0, 0], color=SOFT, stroke_width=4, buff=0)
        self.play(FadeIn(u1), FadeIn(u2), FadeIn(fr), run_time=.3); self.cue("tomorrow", pt=VGroup(u1[0], u2[0])); self.until("r", offset=-.2); self.unpoint(.1); self.play(ReplacementTransform(u1, v1), ReplacementTransform(u2, v2), run_time=.6); self.point(VGroup(v1[0], v2[0]), run_time=.25)
        self.until("collect", offset=-.3); self.unpoint(.1); self.play(FadeIn(ar1), TransformFromCopy(v1, w1), TransformFromCopy(v2, w2), run_time=.6); self.point(VGroup(w1, w2), run_time=.25)
        self.until("Multiply", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(VGroup(w1, w2), m3), run_time=.7); self.point(m3, inputs=(w1, w2), run_time=.25); self.until("squared", offset=-.5); self.unpoint(.1); self.play(TransformFromCopy(m3, m3b), run_time=.6); self.point(m3b, inputs=(m3,), run_time=.25)
        self.until("Take", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(m3b, m4), run_time=.6); self.point(m4, inputs=(m3b,), run_time=.25); self.until("product", offset=-.6); self.unpoint(.1); self.play(TransformFromCopy(m4, m4b), run_time=.6); self.point(m4b, inputs=(m4,), run_time=.25)
        self.cue("thirds", show=(m5[0],), pt=m5[0]); self.cue("halves", show=(m5[1], m5[2]), pt=m5[2])
        self.hold()

        # ---- 12. counting ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        h = at(T("one calm answer:  eigenvalues above 1  =  things that are free today", 30, INK), 0, 1.65)
        t = Table([["\\text{fixed rate}", "\\text{eigenvalues}", "\\text{above 1}", "\\text{free today}", "\\text{left free}"], ["\\text{café town}", "0.67,\\;\\;1.5", "1", "2\\;(x,\\,\\pi)", "1"], ["\\text{slide 37}", "0.73,\\;\\;1.39", "1", "2\\;(x,\\,\\pi)", "1"]], widths=[2.8, 3.2, 2.1, 2.7, 2.1], row_h=1.0, size=46, head_size=36); at(t, 0, -.2); K = t.cells
        for i in (1, 2): K[i][2].set_color(ORANGE_); K[i][3].set_color(WARM); K[i][4].set_color(OK)
        m = at(T("one thing left free: endlessly many answers", 38, OK), 0, -2.6); self.rows(t, 1, 2)
        self.cue("rule", show=(h,), pt=h); self.until("free", 2, offset=-.2); self.play(FadeIn(t.rule), *[FadeIn(q_) for q_ in K[0]], run_time=.2); self.add(t); self.lit(K[1][0], K[1][3]); self.point(K[1][3]); self.until("eigenvalue", offset=-.1); self.lit(K[1][1]); self.point(K[1][1]); self.until("only", offset=-.1); self.lit(K[1][2]); self.point(K[1][2], inputs=(K[1][1],))
        self.until("stays", offset=-.1); self.lit(K[1][4]); self.point(K[1][4], inputs=(K[1][3], K[1][2])); self.cue("rumour", show=(m,)); self.until("slide", offset=-.1); self.lit(K[2][0], K[2][3]); self.point(K[2][0]); self.until("zero", 2, offset=-.1); self.lit(K[2][1]); self.point(K[2][1]); self.until("Again", offset=-.1); self.lit(K[2][2], K[2][4]); self.point(K[2][2], inputs=(K[2][1],))
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        y1 = at(T("a rate that never moves:  a rumour can make itself true", 38, WARM), 0, 1.3); y2 = at(T("one answer:  both eigenvalues above 1", 38, INK), 0, .1); y3 = at(T("the bank raises its rate when inflation rises", 38, OK), 0, -1.1); y4 = at(T("Next: by how much?", 32, SOFT), 0, -2.7)
        self.cue("never", show=(y1,), pt=y1); self.cue("single", show=(y2,), pt=y2); self.cue("raises", show=(y3,), pt=y3); self.cue("much", show=(y4,), pt=y4)
        self.hold(.8)


class Principle(Household):
    """C2 (note 3; lab lesson 2 Watch screen; lecture 2.6 clip 2). Cafe town, i-hat = d pi: x' = x + (d pi - pi'), pi' = pi - x/6.
    d 2/3: (6, 6) x 5/6; d 1: (0, 2) for ever; d 1.5: 2.4, 4, 5.67, 7.28, peak 10.2 in q 6, then -41.5 in q 19 (swings x 1.118 a quarter). r^2 - 13/6 r + 1 + d/6 = 0. p(1) = k/(s b) (d - 1). Slide 37: d_pi .9 needs d_x 1.04."""
    TITLE = "How strongly must the bank react?"
    REF = "2.6 c2"
    STEPS = [
        "Puzzle: does a bank that reacts a little stop the rumour?",
        "One short line: tomorrow’s gap = today’s gap + the real rate.",
        "A weak bank: the rate goes up, the real rate goes down.",
        "The rumour lasts longer than before.",
        "One for one: the rumour never fades.",
        "Pause: a strong bank, and a boom of 2.4%.",
        "The boom does not fade: it has to grow.",
        "Follow it further: wider and wider swings.",
        "Put the bank into the equation for the eigenvalues.",
        "Turn δ up, and watch the two numbers.",
        "Where the 1 comes from: a proof in three lines.",
        "And if the bank looks at output too?",
        "Now you know why δ must be larger than one.",
    ]
    SAY = [
        "Remember the rumour in our café town? The bank never moved its rate, so the rumour came true. Now the bank wakes up. For each point of inflation, it raises its rate by two thirds of a point. Does the rumour die sooner? Most people say yes. Let's see.",
        "We need one line. The IS curve says: the gap today is the gap tomorrow, minus the real rate. And the real rate is the bank's rate, minus the inflation people expect. Turn it round. The gap tomorrow is the gap today, plus the real rate. So if the real rate is below normal, a boom fades. If it's above normal, the boom must grow. Keep this line in mind.",
        "Now the weak bank. A rumour has brought a gap of six, and inflation of six. People expect five for the next quarter. The bank raises its rate by two thirds of six: that's four. But expected inflation is five. So the real rate is four minus five: minus one. The bank did raise its rate, and still borrowing got cheaper. And the gap tomorrow is six minus one: five.",
        "And so it goes on. Six, five, four point one seven, three point four seven. Each number is five sixths of the one before. With a bank that did nothing, it was two thirds. So the rumour now lasts longer! Why? A boom fades only as fast as the real rate lets it. And the weak bank makes the fall in the real rate smaller.",
        "Next, a bank that answers one for one. Everybody believes in inflation of two percent, for ever. The rate goes up by two. Minus expected inflation of two: the real rate is zero. So the gap stays at zero, and inflation stays at two. This rumour never fades. And three percent, or five, would work just as well.",
        "Now a strong bank. It raises its rate by one and a half points for each point of inflation. The rumour brings a gap of two point four, and inflation of two point four. Will this boom fade? Or will it grow?",
        "Inflation tomorrow is two point four, minus one sixth of the gap: two. The rate is one and a half times two point four: three point six. Minus two: the real rate is plus one point six. Above normal! So the gap tomorrow must be four. The same again, and the gap is five point six seven. Then seven point two eight. The boom doesn't fade. It has to grow.",
        "What does that mean? Borrowing is dear. So people spend a lot today, only if they expect to spend even more tomorrow. And it doesn't settle later. The boom reaches ten point two percent. Inflation falls below normal, the bank cuts its rate, and the path turns round, into a slump of forty-one point five percent. Then an even larger boom. Wider and wider swings, without end. Nobody believes that. So the rumour never begins. The bank doesn't calm it down. It leaves no room for it.",
        "Let's prove it. Put the rule into both lines, and solve for tomorrow. The bank changes one number only: delta minus one. Now ask that tomorrow is r times today, and collect. Multiply the two lines, and x times pie cancels. Multiply out, and here is the equation. The sum of the two solutions is always thirteen sixths. The product is one plus delta over six. That's the bank.",
        "Here are the sizes of the two solutions. Delta goes to the right. With a fixed rate, they are two thirds and three halves. Turn delta up. The lower one climbs: rumours last longer and longer. At delta equal to one, it reaches one. A little further, the two meet, and from there on they are waves of the same size. Both are above one. Two things are free today, and two numbers are above one. So there is exactly one calm answer.",
        "And in any other town? Call the left side p of r. At r equal to one, it is kappa over sigma beta, times delta minus one. So its sign is the sign of delta minus one. If delta is below one, the curve is below zero here, so one solution is smaller than one. If delta is above one, both lie on the same side of one. And their product is larger than one. So both are above.",
        "Slide thirty-five has a second rule. The bank also reacts to the gap. The same steps give this condition. The gap helps, but only with a weight of one minus beta. That's one hundredth. Take a bank with zero point nine for inflation. It would need more than one full point for each percent of gap. So in general, the reaction to inflation must be above one.",
        "So a bank that reacts a little doesn't stop rumours. It makes them last. Only if it raises the real rate, with delta above one, there's one answer left. And here's the funny thing: when this works, you never see it. The bank is like a guard dog that never has to bite. Next: we follow a rate rise through the economy.",
    ]

    def construct(self):
        self.begin()
        GR, RD = OK, BAD
        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=.4)
        a = at(T("café town: a rumour of inflation goes round", 36, WARM), 0, 1.5); b = at(T("bank never moves its rate:  the rumour comes true", 34, SOFT), 0, .6)
        c = at(VGroup(T("now:  inflation + 1 point", 38, BLUE_), T("rate + 2/3 of a point", 38, GR)).arrange(RIGHT, buff=.8), 0, -.6); q = at(T("Does the rumour die sooner?", 46, INK), 0, -2.2)
        self.cue("rumour", show=(a,), pt=a); self.cue("never", show=(b,), pt=b); self.cue("point", show=(c[0],), pt=c[0]); self.cue("raises", show=(c[1],), pt=c[1]); self.cue("sooner", show=(q,), pt=q)
        self.hold()

        # ---- 2. the line ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        def col(m, cs):
            for p_, c_ in zip(m, cs): p_.set_color(c_)
            return m
        l1 = left(col(M("x", "=", "x'", "-", "\\hat r", size=62), (WARM, INK, WARM, INK, GR)), -5.6, 1.3); l2 = left(col(M("\\hat r", "=", "\\hat i", "-", "\\pi'", size=62), (GR, INK, GR, INK, BLUE_)), 1.4, 1.3)
        l3 = at(col(M("x'", "=", "x", "+", "\\hat r", size=84), (WARM, INK, WARM, INK, GR)), 0, -.5)
        lg = at(T("x: gap    π: inflation    i-hat: the bank’s rate    r-hat: real rate    ′: next quarter", 24, SOFT), 0, .5)
        e1 = at(T("real rate below normal:  the boom fades", 34, GR), 0, -1.75); e2 = at(T("real rate above normal:  the boom must grow", 34, RD), 0, -2.6)
        sg = at(T("rates in points from normal,  σ = 1,  no shocks", 24, SOFT), 0, -3.3)
        self.play(FadeIn(lg), FadeIn(sg), run_time=.2); self.cue("today", show=(l1[0],), pt=l1[0]); self.cue("tomorrow", show=(l1[1], l1[2]), pt=l1[2]); self.cue("real", show=(l1[3], l1[4]), pt=l1[4]); self.cue("bank's", show=(l2[:3],), pt=l2[2]); self.cue("inflation", show=(l2[3], l2[4]), pt=l2[4])
        self.until("Turn", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(l1, l3), run_time=.8); self.cue("tomorrow", 2, pt=l3[0]); self.cue("today", 2, pt=l3[2]); self.cue("plus", pt=l3[4]); self.cue("below", show=(e1,), pt=e1); self.cue("above", show=(e2,), pt=e2); self.cue("line", 2, pt=l3)
        self.hold()

        # ---- 3. weak bank ----
        def small(y=1.5, x=-6.3): return left(col(M("x'", "=", "x", "+", "\\hat r", size=48), (WARM, INK, WARM, INK, GR)), x, y)
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        ln = small(); d_ = left(M("\\delta=\\tfrac23", size=50, color=GR), -2.4, 1.5); g_ = left(T("δ: points of interest for each point of inflation", 25, SOFT), -.5, 1.5)
        s1 = at(col(M("x=6", ",\\quad", "\\pi=6", size=58), (WARM, INK, BLUE_)), -3.6, .3); s2 = at(M("\\pi'=5", size=58, color=BLUE_), 4.3, .3); s2l = at(T("people expect", 26, SOFT), 2.1, .3)
        r1 = left(M("\\hat i", "=\\tfrac23\\times6", "=4", size=54), -6.3, -1.0); r2 = left(M("\\hat r", "=4-5", "=-1", size=54), -1.6, -1.0); r3 = left(M("x'", "=6-1", "=5", size=54), 3.0, -1.0)
        r1[0].set_color(GR); r2[0].set_color(GR); r3[0].set_color(WARM); r3[2].set_color(WARM); n = at(T("the rate went up, and borrowing still got cheaper", 36, INK), 0, -2.6)
        self.play(FadeIn(ln), FadeIn(d_), FadeIn(g_), run_time=.2); self.cue("weak", pt=d_); self.cue("gap", show=(s1[0], s1[1]), pt=s1[0]); self.cue("inflation", show=(s1[2],), pt=s1[2]); self.cue("five", show=(s2, s2l), pt=s2)
        self.cue("thirds", show=(r1[:2],), pt=r1[1], inputs=(d_, s1[2])); self.cue("four", show=(r1[2],), pt=r1[2], inputs=(r1[1],)); self.cue("four", 2, show=(r2[:2],), pt=r2[1], inputs=(r1[2], s2)); self.cue("one", show=(r2[2],), pt=r2[2], inputs=(r2[1],)); self.cue("cheaper", show=(n,), pt=n)
        self.cue("six", 4, show=(r3[:2],), pt=r3[1], inputs=(s1[0], r2[2], ln)); self.cue("five", 4, show=(r3[2],), pt=r3[2], inputs=(r3[1],))
        self.hold()

        # ---- 4. lasts longer ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        t = Table([["\\text{quarter}", "x=\\pi", "\\hat i=\\tfrac23\\pi", "\\hat r=\\hat i-\\pi'"], ["0", "6", "4", "4-5=-1"], ["1", "5", "3.33", "3.33-4.17=-0.83"], ["2", "4.17", "2.78", "2.78-3.47=-0.69"], ["3", "3.47", "2.31", "2.31-2.89=-0.58"]], widths=[1.6, 1.7, 1.9, 3.9], row_h=.78, size=44, head_size=36); at(t, -2.2, -.05); K = t.cells
        for i in range(5): K[i][1].set_color(WARM); K[i][2].set_color(GR); K[i][3].set_color(GR)
        k1 = left(M("\\delta=\\tfrac23:\\;\\times\\tfrac56", size=46, color=WARM), 3.35, 1.0); k0 = left(M("\\delta=0:\\;\\times\\tfrac23", size=46, color=SOFT), 3.35, -.1); k2 = left(T("lasts longer!", 36, INK), 3.35, -1.1)
        w = at(T("the real rate falls less, so the boom steps down more slowly", 34, INK), 0, -2.75)
        self.rows(t, 1, 2, 3, 4); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.3); self.add(t)
        for r_, wd in ((1, "Six"), (2, "five"), (3, "four"), (4, "three")): self.until(wd, offset=-.1); self.lit(*K[r_]); self.point(K[r_][1], run_time=.2)
        self.cue("sixths", show=(k1,), pt=k1, inputs=(t.column(1, range(1, 5)),)); self.cue("thirds", show=(k0,), pt=k0); self.cue("longer", show=(k2,), pt=k2); self.cue("lets", pt=t.column(3, range(1, 5))); self.cue("smaller", show=(w,), pt=w)
        self.hold()

        # ---- 5. one for one ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        ln = small(); d_ = left(M("\\delta=1", size=50, color=GR), -2.4, 1.5); bl = at(M("\\pi=\\pi'=2,\\quad x=0", size=58, color=BLUE_), 0, .4); bs = at(T("believed for ever", 26, SOFT), 4.5, .4)
        r1 = at(M("\\hat i=1\\times2=2", size=52, color=GR), -4.3, -.9); r2 = at(M("\\hat r=2-2=0", size=52, color=GR), 0, -.9); r3 = at(M("x'=0+0=0", size=52, color=WARM), 4.3, -.9); r4 = at(M("\\pi=2+\\tfrac16\\times0=2", size=48, color=BLUE_), 0, -1.95); n = at(T("stays for ever:  and so would 3% or 5%", 36, INK), 0, -3.0)
        self.play(FadeIn(ln), run_time=.2); self.cue("one", show=(d_,), pt=d_); self.cue("two", show=(bl, bs), pt=bl); self.cue("rate", show=(r1,), pt=r1, inputs=(d_, bl)); self.cue("zero", show=(r2,), pt=r2, inputs=(r1, bl)); self.cue("zero", 2, show=(r3,), pt=r3, inputs=(r2, ln)); self.cue("stays", 2, show=(r4,), pt=r4, inputs=(bl,)); self.cue("never", show=(n,), pt=n)
        self.hold()

        # ---- 6. pause ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        ln = small(); d_ = left(M("\\delta=1.5", size=58, color=GR), -2.4, 1.5); s = at(col(M("x=2.4", ",\\quad", "\\pi=2.4", size=70), (WARM, INK, BLUE_)), 0, .2); q = at(T("does the boom fade, or does it grow?", 44, INK), -.6, -1.6)
        self.play(FadeIn(ln), run_time=.2); self.cue("half", show=(d_,), pt=d_); self.cue("gap", show=(s[0], s[1]), pt=s[0]); self.cue("inflation", 2, show=(s[2],), pt=s[2]); self.cue("fade", show=(q,), pt=q); self.hold(-.3); self.unpoint(.1); self.countdown(3, [5.9, -1.6, 0])

        # ---- 7. grows ----
        self.play(*self.step(7), *self.clear_but(ln, d_), run_time=.5)
        pc = left(col(M("\\pi'", "=", "\\pi", "-\\tfrac16x", size=48), (BLUE_, INK, BLUE_, WARM)), 1.6, 1.5)
        t = Table([["", "x", "\\pi", "\\hat i=1.5\\,\\pi", "\\hat r=\\hat i-\\pi'"], ["0", "2.4", "2.4", "3.6", "3.6-2=1.6"], ["1", "2.4+1.6=4", "2.4-0.4=2", "3", "3-1.33=1.67"], ["2", "4+1.67=5.67", "2-0.67=1.33", "2", "2-0.39=1.61"], ["3", "5.67+1.61=7.28", "1.33-0.94=0.39", "0.58", ""]], widths=[.8, 3.7, 3.7, 2.1, 3.1], row_h=.76, size=40, head_size=36); at(t, 0, -.85); K = t.cells
        for i in range(5): K[i][1].set_color(WARM); K[i][2].set_color(BLUE_); K[i][3].set_color(GR); K[i][4].set_color(GR)
        n = at(T("real rate above normal: the boom has to grow", 36, RD), 0, -3.2)
        self.rows(t, 1, 2, 3, 4); self.play(FadeIn(pc), FadeIn(t.rule), *[FadeIn(m) for m in K[0][1:]], run_time=.3); self.add(t); self.lit(K[1][0], K[1][1], K[1][2])
        self.until("sixth", offset=-.1); self.lit(K[2][0], K[2][2]); self.point(K[2][2], inputs=(K[1][1], K[1][2], pc)); self.until("half", offset=-.1); self.lit(K[1][3]); self.point(K[1][3], inputs=(K[1][2], d_)); self.until("plus", offset=-.1); self.lit(K[1][4]); self.point(K[1][4], inputs=(K[1][3], K[2][2]))
        self.until("must", offset=-.1); self.lit(K[2][1]); self.point(K[2][1], inputs=(K[1][1], K[1][4], ln)); self.until("same", offset=-.1); self.lit(K[3][0], K[3][2], K[2][3], K[2][4]); self.point(K[2][4], inputs=(K[2][3], K[3][2])); self.until("five", offset=-.1); self.lit(K[3][1]); self.point(K[3][1], inputs=(K[2][1], K[2][4]))
        self.until("seven", 2, offset=-.1); self.lit(K[4][0], K[4][2], K[3][3], K[3][4], K[4][1], K[4][3]); self.point(K[4][1], inputs=(K[3][1], K[3][4])); self.cue("grow", show=(n,), pt=n)
        self.hold()

        # ---- 8. wider swings, so it never begins ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        def box(s, x, y, col_):
            tx = T(s, 26, col_); bg = RoundedRectangle(width=4.0, height=.85, corner_radius=.15, color=col_, fill_color=PANEL, fill_opacity=1, stroke_width=2).set_z_index(-1); return at(VGroup(bg, tx), x, y)
        B = [box("borrowing is dear", -4.75, 1.4, GR), box("boom today? only if …", 0, 1.4, WARM), box("larger boom tomorrow", 4.75, 1.4, WARM)]
        def ar(p1, p2): return Arrow(p1, p2, color=SOFT, buff=.08, stroke_width=5, max_tip_length_to_length_ratio=.35)
        A = [ar(B[0].get_right(), B[1].get_left()), ar(B[1].get_right(), B[2].get_left())]
        P = [(2.4, 2.4)]
        for _ in range(24): x_, p_ = P[-1]; n_ = p_ - x_ / 6; P.append((x_ + 1.5 * p_ - n_, n_))
        ax = Axes(x_range=[0, 24, 6], y_range=[-50, 20, 10], x_length=5.6, y_length=3.7, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -3.4, -1.45)
        tk = VGroup(T("6", 22, SOFT).next_to(ax.c2p(6, 0), DOWN, buff=.1), T("19", 22, SOFT).next_to(ax.c2p(19, 0), UP, buff=.1), T("0", 22, SOFT).next_to(ax.c2p(0, 0), LEFT, buff=.12)); xl = left(T("quarter", 22, SOFT), -.45, ax.c2p(0, 0)[1]); yl = left(T("gap x, %", 22, WARM), -6.05, .55)
        def seg(a_, b_): return VMobject(stroke_color=WARM, stroke_width=5).set_points_as_corners([ax.c2p(t_, P[t_][0]) for t_ in range(a_, b_ + 1)])
        s1, s2, s3 = seg(0, 6), seg(6, 19), seg(19, 24); d1, d2 = Dot(ax.c2p(6, P[6][0]), radius=.1, color=WARM), Dot(ax.c2p(19, P[19][0]), radius=.1, color=WARM)
        v1 = T("10.2", 28, WARM).next_to(d1, UP, buff=.12); v2 = T("−41.5", 28, WARM).next_to(d2, DOWN, buff=.1)
        w1 = left(T("π below normal, rate cut:", 26, GR), 1.2, .25); w2 = left(T("the boom turns into a slump", 26, GR), 1.2, -.25)
        w3 = left(T("wider and wider swings", 32, RD), 1.2, -1.15); n1 = left(T("nobody believes that:", 30, INK), 1.2, -2.0); n2 = left(T("the rumour never begins", 34, INK), 1.2, -2.6); n3 = left(T("not calmed down: no room for it", 26, SOFT), 1.2, -3.2)
        self.cue("dear", show=(B[0],), pt=B[0]); self.cue("today", show=(A[0], B[1]), pt=B[1]); self.cue("tomorrow", show=(A[1], B[2]), pt=B[2]); self.until("settle", offset=-.1); self.unpoint(.1); self.play(FadeIn(ax), FadeIn(tk), FadeIn(xl), FadeIn(yl), run_time=.3)
        self.play(Create(s1), run_time=1.0, rate_func=linear); self.cue("ten", show=(d1, v1), pt=v1); self.cue("Inflation", show=(w1,), pt=w1); self.until("turns", offset=-.1); self.unpoint(.1); self.play(FadeIn(w2), Create(s2), run_time=1.5, rate_func=linear); self.cue("forty-one", show=(d2, v2), pt=v2)
        self.until("larger", offset=-.2); self.unpoint(.1); self.play(Create(s3), run_time=.8, rate_func=linear); self.cue("Wider", show=(w3,), pt=w3); self.cue("Nobody", show=(n1,), pt=n1); self.cue("begins", show=(n2,), pt=n2); self.cue("room", show=(n3,), pt=n3)
        self.hold()

        # ---- 9. by hand ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        z = left(T("x′ = x + δπ − π′,  with π′ = π − x/6", 27, SOFT), -6.4, 1.75)
        u1 = left(M("x'", "=\\tfrac76x+", "(\\delta-1)", "\\pi", size=46), -6.4, 1.0); u2 = left(M("\\pi'", "=-\\tfrac16x+", "\\pi", size=46), -6.4, .15); u1[2].set_color(GR)
        v1 = left(M("r\\,x", "=\\tfrac76x+", "(\\delta-1)", "\\pi", size=46), -6.4, 1.0); v2 = left(M("r\\,\\pi", "=-\\tfrac16x+", "\\pi", size=46), -6.4, .15); v1[2].set_color(GR)
        w1 = left(M("(r-\\tfrac76)\\,x", "=(\\delta-1)\\,\\pi", size=46), .8, 1.0); w2 = left(M("(r-1)\\,\\pi", "=-\\tfrac16x", size=46), .8, .15); ar1 = Arrow([-1.6, .6, 0], [.5, .6, 0], color=SOFT, stroke_width=4, buff=0)
        m1 = left(M("(r-\\tfrac76)(r-1)", "=-\\tfrac16(\\delta-1)", size=46), -6.4, -.85); m2 = left(M("r^2-\\tfrac{13}6r+\\tfrac76", "=-\\tfrac16\\delta+\\tfrac16", size=46), .8, -.85)
        m3 = at(M("r^2-", "\\tfrac{13}6", "r+", "1+\\tfrac\\delta6", "=0", size=62), 0, -2.0); m3[3].set_color(GR); su = at(T("sum of the two: always 13/6", 28, WARM), -3.6, -3.05); pr = at(T("product: 1 + δ/6, the bank", 28, GR), 3.4, -3.05)
        self.cue("rule", show=(z,), pt=z); self.cue("solve", show=(u1, u2), pt=VGroup(u1, u2)); self.cue("delta", pt=u1[2]); self.until("r", offset=-.3); self.unpoint(.1); self.play(ReplacementTransform(u1, v1), ReplacementTransform(u2, v2), run_time=.5); self.point(VGroup(v1[0], v2[0]), run_time=.2)
        self.until("collect", offset=-.2); self.unpoint(.1); self.play(FadeIn(ar1), TransformFromCopy(v1, w1), TransformFromCopy(v2, w2), run_time=.6); self.until("Multiply", offset=-.1); self.play(TransformFromCopy(VGroup(w1, w2), m1), run_time=.7); self.point(m1, inputs=(w1, w2), run_time=.2)
        self.until("Multiply", 2, offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(m1, m2), run_time=.6); self.point(m2, inputs=(m1,), run_time=.2); self.until("equation", offset=-.4); self.unpoint(.1); self.play(TransformFromCopy(m2, m3), run_time=.6); self.point(m3, run_time=.2); self.cue("sum", show=(su,), pt=m3[1], inputs=(su,)); self.cue("product", show=(pr,), pt=m3[3], inputs=(pr,))
        self.hold()

        # ---- 10. picture ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        def sizes(d):
            q_ = (13 / 6) ** 2 - 4 * (1 + d / 6); s_ = 13 / 6
            return ((s_ - q_ ** .5) / 2, (s_ + q_ ** .5) / 2) if q_ > 0 else ((1 + d / 6) ** .5,) * 2
        ax = Axes(x_range=[0, 2, .5], y_range=[.6, 1.6, .2], x_length=7.6, y_length=4.5, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -2.15, -.85)
        one = DashedLine(ax.c2p(0, 1), ax.c2p(2, 1), color=INK, stroke_width=3); o_l = T("1", 30, INK).next_to(ax.c2p(0, 1), LEFT, buff=.15); xl = T("δ", 32, GR).next_to(ax.c2p(2, .6), RIGHT, buff=.15); yl = left(T("size", 26, SOFT), -6.2, 1.75)
        tk = VGroup(*[T(s_, 24, SOFT).next_to(ax.c2p(v_, .6), DOWN, buff=.12) for v_, s_ in ((0, "0"), (1, "1"), (1.5, "1.5"))])
        ds = np.concatenate([np.linspace(0, 25 / 24, 200), np.linspace(25 / 24, 2, 60)])
        def curve(j, lo, hi, c_): return VMobject(stroke_color=c_, stroke_width=5).set_points_as_corners([ax.c2p(d, sizes(d)[j]) for d in ds if lo - 1e-9 <= d <= hi + 1e-9])
        tr = ValueTracker(0); dl = always_redraw(lambda: Dot(ax.c2p(tr.get_value(), sizes(tr.get_value())[0]), radius=.13, color=BLUE_)); du = always_redraw(lambda: Dot(ax.c2p(tr.get_value(), sizes(tr.get_value())[1]), radius=.13, color=ORANGE_))
        a0 = T("2/3", 28, BLUE_).next_to(ax.c2p(0, 2 / 3), LEFT, buff=.2); b0 = T("3/2", 28, ORANGE_).next_to(ax.c2p(0, 1.5), LEFT, buff=.2)
        c1, c2 = curve(0, 0, 1, BLUE_), curve(1, 0, 1, ORANGE_); c3, c4 = curve(0, 1, 2, BLUE_), curve(1, 1, 2, ORANGE_)
        t1 = left(T("δ below 1: rumours", 27, BLUE_), 2.7, 1.2); t2 = left(T("δ = 1: never fades", 27, INK), 2.7, .4); t3 = left(T("δ above 1: both above 1", 27, GR), 2.7, -.4); t4 = left(T("free today: gap, inflation", 26, SOFT), 2.7, -1.35); t5 = left(T("two and two:", 32, INK), 2.7, -2.1); t6 = left(T("one calm answer", 36, GR), 2.7, -2.8)
        self.play(FadeIn(ax), FadeIn(one), FadeIn(o_l), FadeIn(yl), FadeIn(tk), run_time=.3); self.cue("Delta", show=(xl,), pt=xl); self.cue("thirds", show=(a0, dl), pt=a0); self.cue("halves", show=(b0, du), pt=b0)
        self.until("climbs", offset=-.3); self.unpoint(.1); self.play(FadeIn(t1), Create(c1), Create(c2), tr.animate.set_value(1), run_time=2.6, rate_func=linear); self.cue("reaches", show=(t2,), pt=t2)
        self.until("further", offset=-.1); self.unpoint(.1); self.play(Create(c3), Create(c4), tr.animate.set_value(1.5), run_time=2.2, rate_func=linear); self.cue("Both", show=(t3,), pt=t3); self.cue("free", show=(t4,), pt=t4); self.cue("two", 5, show=(t5,), pt=t5, inputs=(t3, t4)); self.cue("exactly", show=(t6,), pt=t6)
        self.hold()

        # ---- 11. proof ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        p0 = at(M("p(r)=r^2-\\left(1+\\tfrac{\\kappa}{\\sigma\\beta}+\\tfrac1\\beta\\right)r+\\tfrac1\\beta\\left(1+\\tfrac{\\kappa\\delta}{\\sigma}\\right)", size=44), 0, 1.45); lg = at(T("κ: slope of the Phillips curve   σ: taste for a smooth path   β: weight of the next quarter", 23, SOFT), 0, .7)
        p1 = left(M("p(1)", "=", "\\frac{\\kappa}{\\sigma\\beta}", "\\,(\\delta-1)", size=56), -6.4, -.95); p1[3].set_color(GR)
        px = Axes(x_range=[0, 2, 1], y_range=[-.4, .6, .2], x_length=5.6, y_length=2.6, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(px, 3.7, -1.05)
        # drawn with a larger kappa (0.8) so that the sign of p(1) can be seen: sum 1 + .8 + 1 = 2.8, last number 1 + .8 d
        def par2(d, c_): return VMobject(stroke_color=c_, stroke_width=5).set_points_smoothly([px.c2p(r_, (r_ - 1) ** 2 - .8 * (r_ - 1) + .8 * (d - 1)) for r_ in np.linspace(*((.62, 2.0) if d < 1 else (.72, 2.0)), 40)])
        ol = Text("1", font=FONT, font_size=26, color=INK).next_to(px.c2p(1, -.4), DOWN, buff=.08); vl = DashedLine(px.c2p(1, -.4), px.c2p(1, .6), color=SOFT, stroke_width=2)
        lo_, hi_ = par2(.8, RD), par2(1.15, GR); dlo = Dot(px.c2p(1, -.16), radius=.11, color=RD); dhi = Dot(px.c2p(1, .12), radius=.11, color=GR)
        e1 = left(T("δ below 1:  one solution is below 1", 30, RD), -6.4, -2.0); e2 = left(T("δ above 1:  both on the same side of 1", 30, GR), -6.4, -2.65); e3 = VGroup(left(M("\\text{product }\\tfrac1\\beta\\left(1+\\tfrac{\\kappa\\delta}\\sigma\\right)>1", size=40, color=GR), -6.4, -3.35), left(T("both above 1", 30, GR), -1.6, -3.35)); hp = at(T("the curve p(r)", 24, SOFT), 5.4, -2.6); pa = left(M("1-1-\\tfrac{\\kappa}{\\sigma\\beta}-\\tfrac1\\beta+\\tfrac1\\beta+\\tfrac{\\kappa\\delta}{\\sigma\\beta}", size=36, color=SOFT), -6.4, .05)
        self.play(FadeIn(lg), run_time=.2); self.cue("p", show=(p0,), pt=p0); self.cue("equal", show=(p1[:2], pa), pt=p1[0], inputs=(pa,)); self.cue("kappa", show=(p1[2],), pt=p1[2]); self.cue("delta", show=(p1[3],), pt=p1[3]); self.cue("below", show=(px, vl, ol, hp, e1), pt=e1); self.play(Create(lo_), FadeIn(dlo), run_time=.5); self.cue("smaller", pt=dlo)
        self.cue("above", show=(e2,), pt=e2); self.play(Create(hi_), FadeIn(dhi), run_time=.5); self.cue("product", show=(e3[0],), pt=e3[0]); self.cue("above", 2, show=(e3[1],), pt=e3[1], inputs=(e2, e3[0]))
        self.hold()

        # ---- 12. the gap in the rule ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        g1 = at(M("\\hat i", "=\\delta_\\pi\\,\\pi", "+\\delta_x\\,x", size=60), 0, 1.4); g1[2].set_color(WARM); g2 = at(M("\\kappa(\\delta_\\pi-1)", "+", "(1-\\beta)", "\\delta_x", ">0", size=64), 0, .2); g2[3].set_color(WARM); g2[2].set_color(ORANGE_)
        g3 = at(M("1-\\beta=1-0.99=0.01", size=44, color=ORANGE_), 3.6, -.9); g4 = at(M("\\kappa=0.104", size=44), -1.6, -.9); g4b = at(M("\\delta_\\pi=0.9", size=44), -4.6, -.9)
        g5 = at(M("0.104\\times(-0.1)", "+0.01\\,\\delta_x", ">0", size=48), -3.1, -2.0); g6 = at(M("\\delta_x>\\frac{0.0104}{0.01}=1.04", size=48, color=WARM), 3.4, -2.0); n = at(T("in general: the reaction to inflation must be above 1", 36, GR), 0, -3.15)
        self.cue("second", show=(g1[0], g1[1]), pt=g1[1]); self.cue("gap", show=(g1[2],), pt=g1[2]); self.cue("condition", show=(g2,), pt=g2); self.cue("weight", pt=g2[2]); self.cue("hundredth", show=(g3,), pt=g3, inputs=(g2[2],)); self.cue("nine", show=(g4b, g4), pt=g4b)
        self.until("need", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(g2, g5), run_time=.6); self.point(g5, inputs=(g4b, g4, g3), run_time=.2); self.cue("full", show=(g6,), pt=g6, inputs=(g5,)); self.cue("general", show=(n,), pt=n)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        y1 = at(T("δ below 1:  rumours come true, and last", 38, WARM), 0, 1.3); y2 = at(T("δ above 1:  the real rate rises, one answer is left", 38, GR), 0, .3); y3 = at(T("a guard dog that never has to bite", 38, INK), 0, -1.0); y4 = at(T("Next: how a rate rise travels through the economy", 32, SOFT), 0, -2.6)
        self.cue("last", show=(y1,), pt=y1); self.cue("above", show=(y2,), pt=y2); self.cue("dog", show=(y3,), pt=y3); self.cue("Next", show=(y4,), pt=y4)
        self.hold(.8)
