"""Clips for topic 2.7 How a rate rise travels. Kit: manim/kit.py (rules: _manim-rules.md). Render: see manim/t23.py.
C1 Travel -> site/media/t27-travel.mp4"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t21 import at, left, BLUE_, ORANGE_  # noqa: E402
from t23 import Household  # noqa: E402

PINK = "#e599f7"


class Travel(Household):
    """C1 (note 2; lab lesson 1 Watch screen; lecture 2.7 clip 1). Cafe town sigma 1, kappa 1/6, beta 1, delta 1.5.
    v 2.5, rho .5: x -3, pi -1, i 1, r 1.5, then halves. v 2.25, rho .75: x -3, pi -2, i -.75, r .75. Slide 37, v 1: -1.42, -.29, .56, .71."""
    TITLE = "How does a rate rise travel?"
    REF = "2.7 c1"
    STEPS = [
        "Puzzle: a strict bank, a small rate rise, a large slump.",
        "The shock fades: half of it is left each quarter.",
        "Three lines: people, cafés, and the bank.",
        "A guess: tomorrow is half of today.",
        "Put the guess into the first two lines.",
        "Put everything together: the gap.",
        "Inflation, the rate, and the real rate.",
        "Does the guess come true? Check it.",
        "The chain on slide 38.",
        "Where do the 3% come from?",
        "Pause: a bank that stays strict for longer.",
        "Its rate goes down, and still it is strict.",
        "The same with the numbers of slide 37.",
        "Now you know how policy gets into a coffee cup.",
    ]
    SAY = [
        "The central bank of our café town gets stricter. It wants its rate two point five points above its usual rule. And everybody knows: half of this strictness is left each quarter. What happens? The rate rises by only one point. And still, the cafés sell three percent less coffee. How can that be?",
        "Economists call the extra strictness a policy shock, and write v. Today, it's two point five. In the next quarter, half of it is left: one point two five. Then zero point six three. Then zero point three one. It fades like the sound of a bell. And people know it, so they look ahead.",
        "Here are the three lines of the model, with our town's numbers. The output gap, x, is the gap people expect, minus the real rate. That's the bank's rate, i, minus expected inflation. Next, inflation. It's expected inflation, plus one sixth of the gap. And the bank follows its rule: one point five times inflation, plus the shock.",
        "To know today, we need tomorrow. To know tomorrow, we need the day after. Is there a way out? Yes. The town works in the same way every quarter. Only the shock changes: it's half as large. So let's guess. The gap people expect is half of today's gap. And the inflation they expect is half of today's inflation.",
        "First, inflation. It's half of itself, plus one sixth of the gap. Take the half to the left, and multiply by two: inflation is one third of the gap. Now the gap. It's half of itself, minus the rate, plus half of inflation. Again, take the half to the left, and multiply by two. The gap is minus two times the rate, plus inflation.",
        "Now put the bank's rule in for the rate. Multiply out: minus three times inflation, minus five, plus inflation. That's minus two times inflation, minus five. And inflation is one third of the gap. So collect the gap on the left: five thirds of the gap is minus five. The gap is minus three percent. There's our slump.",
        "Now go back. Inflation is one third of minus three. That's minus one. The rate is one point five times minus one, plus two point five. That's one point. So the bank's own rule takes one point five points back, because prices fall. And the real rate? People expect half of today's inflation: minus one half. One, plus one half, is one point five.",
        "But was the guess right? Here's the next quarter, with half of everything. Check the gap. We expect minus one point five. Minus the real rate, one point five. That's minus three. It fits. Check inflation. Minus one half, plus one sixth of minus three. That's minus one. It fits, too. And our bank reacts by more than one for one. So there's no other calm answer.",
        "Now read the chain on the slide. The bank's rate goes up. Prices are sticky, so the real rate goes up as well. Waiting pays, so people consume less. The cafés make less, so the gap falls. And a slump makes a cup cheap to make, so inflation falls. But careful: these arrows are reasons, not dates. All of this happens in the same quarter.",
        "One thing is still strange. Today's real rate is only one point five. So why is the slump three? Because people look at all the real rates to come. The gap is minus the sum of all of them. One point five. Plus zero point seven five. Plus zero point three eight, and so on. Each is half of the one before. Together, they add up to three. So the gap is minus three, and half of the slump comes from rates that people only expect.",
        "Now a second bank. It's stricter by two point two five points. But this time, three fourths of the shock are left each quarter. The slump is three percent again. What does its rate do today? Does it go up by more than one point? Or by less? Pause, and think.",
        "It goes down! Tomorrow is now three fourths of today. So one fourth of inflation is one sixth of the gap, and inflation is two thirds of the gap: minus two. The rate is one point five times minus two, plus two point two five. That's minus zero point seven five. A rate cut! But people expect inflation of minus one point five. So the real rate is plus zero point seven five. It's above normal, and it stays there for long. A low rate can hide a strict bank.",
        "And in a real economy? Slide thirty seven has the numbers. For example, four fifths of the firms keep their price each quarter. For a shock of one point, the gap starts at minus one point four two. Inflation, at minus zero point two nine. The bank's rate, at zero point five six. And the real rate, at zero point seven one. Then all four fade by half each quarter. One warning: in real data, the slump comes slowly, like a hump. This simple model jumps at once.",
        "So how does a number in a computer get into a coffee cup? Through the real interest rate. Not only today's, but all the rates that people expect. And never judge a bank by its rate alone. Next: what if people suddenly want more coffee? And what if the beans get dearer?",
    ]

    def three(self, y=(1.45, .55, -.35), x0=-6.4, size=48):
        E = VGroup(M("x", "=", "x'", "-(", "i", "-", "\\pi'", ")", size=size), M("\\pi", "=", "\\pi'", "+\\tfrac16", "x", size=size), M("i", "=1.5", "\\pi", "+", "v", size=size))
        C = {"x": WARM, "x'": WARM, "i": OK, "\\pi": BLUE_, "\\pi'": BLUE_, "v": ORANGE_}
        for e, yy in zip(E, y):
            for p in e:
                if p.get_tex_string() in C: p.set_color(C[p.get_tex_string()])
            left(e, x0, yy)
        return E

    def morph(self, src, dst, w, o=1, inputs=(), off=-.2, rt=.6):
        """At the o-th `w`: the new line grows out of the old one and gets the pointer."""
        self.until(w, o, offset=off); self.unpoint(.1)
        self.play(TransformFromCopy(src, dst), run_time=rt); self.point(dst, inputs=inputs or (src,), run_time=.25)

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=.4)
        a = at(T("central bank: 2.5 points stricter than its rule", 38, ORANGE_), 0, 1.6); b = at(T("half of this is left each quarter, and everybody knows it", 32, SOFT), 0, .8)
        r = at(T("interest rate:  only +1 point", 42, OK), 0, -.35); c = at(T("coffee sold:  −3%", 42, WARM), 0, -1.3); q = at(T("How can that be?", 40, INK), 0, -2.6)
        self.cue("two", show=(a,), pt=a); self.cue("half", show=(b,), pt=b); self.cue("one", show=(r,), pt=r); self.cue("three", show=(c,), pt=c); self.cue("How", show=(q,), pt=q)
        self.hold()

        # ---- 2. the shock ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        base, u = -2.2, 1.25
        def bar(k, h): return Rectangle(width=1.3, height=u * h, color=ORANGE_, fill_color=ORANGE_, fill_opacity=.9, stroke_width=0).move_to([-4.6 + 2.2 * k, base + u * h / 2, 0]).set_z_index(-1)
        V = [2.5, 1.25, .625, .3125]; Bs = [bar(k, h) for k, h in enumerate(V)]; Ns = [T(s, 36).next_to(m, UP, buff=.15) for s, m in zip(("2.5", "1.25", "0.63", "0.31"), Bs)]
        ln = Line([-5.7, base, 0], [3.2, base, 0], color=SOFT, stroke_width=2); ls = VGroup(*[at(T(s, 26, SOFT), -4.6 + 2.2 * k, base - .4) for k, s in enumerate(("today", "quarter 1", "quarter 2", "quarter 3"))])
        nm = left(T("policy shock v", 36, ORANGE_), 1.6, 1.5); nm2 = left(T("points above the rule", 27, SOFT), 1.6, .95); fm = left(M("v'=\\tfrac12\\,v", size=56, color=ORANGE_), 3.4, -.4)
        self.play(FadeIn(ln), FadeIn(ls), run_time=.2); self.cue("shock", show=(nm, nm2), pt=nm); self.cue("two", show=(Bs[0], Ns[0]), pt=Ns[0]); self.cue("half", show=(fm,), pt=fm); self.cue("one", show=(Bs[1], Ns[1]), pt=Ns[1], inputs=(Ns[0],))
        self.cue("zero", show=(Bs[2], Ns[2]), pt=Ns[2], inputs=(Ns[1],)); self.cue("zero", 2, show=(Bs[3], Ns[3]), pt=Ns[3], inputs=(Ns[2],)); self.cue("ahead", pt=VGroup(*ls[1:]))
        self.hold()

        # ---- 3. three lines ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        E = self.three((1.3, -.15, -1.6), -6.4, 66)
        W = [left(T(s, 28, col), -.5, y) for s, y, col in (("people: spend less if the real rate is high", 1.55, WARM), ("cafés: prices rise in a boom", .1, BLUE_), ("bank: its rule, plus the shock", -1.35, OK))]
        N = [left(T(s, 23, SOFT), -.5, y) for s, y in (("σ = 1: taste for a smooth path", 1.0), ("β = 1: weight of the next quarter,  κ = 1/6", -.45), ("δ = 1.5: the bank’s reaction", -1.9))]
        ft = at(T("x: output gap, %    π: inflation, %    i: bank’s rate, points from normal    ′: next quarter", 23, SOFT), 0, -3.05)
        self.play(FadeIn(ft), run_time=.2); self.cue("output", show=(E[0], W[0], N[0]), pt=E[0][0]); self.cue("expect", pt=E[0][2]); self.cue("real", pt=E[0][3:8]); self.cue("rate", 2, pt=E[0][4]); self.cue("inflation", pt=E[0][6])
        self.cue("inflation", 2, show=(E[1], W[1], N[1]), pt=E[1][0]); self.cue("expected", 2, pt=E[1][2]); self.cue("sixth", pt=E[1][3:5]); self.cue("rule", show=(E[2], W[2], N[2]), pt=E[2][0]); self.cue("five", pt=E[2][1:3]); self.cue("shock", pt=E[2][4])
        self.hold()

        # ---- 4. the guess ----
        self.play(*self.step(4), *self.clear_but(E), run_time=.35); self.play(Transform(E, self.three()), run_time=.25)
        t1 = [at(T(s, 32, INK), x, 1.35) for s, x in (("today", 1.6), ("tomorrow", 4.05), ("…", 6.3))]; ars = [Arrow([2.25, 1.35, 0], [2.85, 1.35, 0], color=SOFT, buff=0, stroke_width=4, max_tip_length_to_length_ratio=.35), Arrow([5.25, 1.35, 0], [5.85, 1.35, 0], color=SOFT, buff=0, stroke_width=4, max_tip_length_to_length_ratio=.35)]
        s1 = left(T("same town every quarter", 30, SOFT), 1.0, .4); s2 = left(T("only the shock changes: half", 30, ORANGE_), 1.0, -.2)
        G = VGroup(M("x'", "=\\tfrac12", "x", size=72), M("\\pi'", "=\\tfrac12", "\\pi", size=72)); at(G[0], -2.6, -2.1); at(G[1], 2.6, -2.1)
        for g, col in zip(G, (WARM, BLUE_)): g[0].set_color(col); g[2].set_color(col)
        gl = at(T("our guess:", 28, SOFT), -5.6, -2.1)
        self.cue("today", show=(t1[0],), pt=t1[0]); self.cue("tomorrow", show=(ars[0], t1[1]), pt=t1[1]); self.cue("after", show=(ars[1], t1[2]), pt=t1[2]); self.cue("same", show=(s1,), pt=s1); self.cue("Only", show=(s2,), pt=s2)
        self.cue("guess", show=(gl,)); self.cue("gap", show=(G[0],), pt=G[0]); self.cue("inflation", show=(G[1],), pt=G[1])
        self.hold()

        # ---- 5. first two lines ----
        self.play(*self.step(5), *self.clear_but(E, G), run_time=.5); self.play(G.animate.scale(.62).move_to([-3.95, -1.9, 0]), run_time=.4)
        gb = left(T("the guess", 24, SOFT), -6.4, -1.35); self.play(FadeIn(gb), run_time=.15)
        X = .6
        p1 = left(M("\\pi=\\tfrac12\\pi+\\tfrac16x", size=48, color=BLUE_), X, 1.45); p2 = left(M("\\tfrac12\\pi=\\tfrac16x", size=48, color=BLUE_), X, .55); p3 = left(M("\\pi=\\tfrac13x", size=54, color=BLUE_), 4.2, .55)
        x1 = left(M("x=\\tfrac12x-i+\\tfrac12\\pi", size=48, color=WARM), X, -.75); x2 = left(M("\\tfrac12x=-i+\\tfrac12\\pi", size=48, color=WARM), X, -1.65); x3 = left(M("x=-2i+\\pi", size=54, color=WARM), X, -2.65)
        m1 = T("× 2", 26, SOFT).next_to(p2, RIGHT, buff=.3); m2 = T("× 2", 26, SOFT).next_to(x2, RIGHT, buff=.3)
        self.morph(E[1], p1, "half", inputs=(E[1], G[1])); self.morph(p1, p2, "Take"); self.cue("two", show=(m1,)); self.morph(p2, p3, "third", off=-.7)
        self.morph(E[0], x1, "half", 3, inputs=(E[0], G[0], G[1])); self.morph(x1, x2, "take", 2); self.cue("two", 2, show=(m2,)); self.morph(x2, x3, "minus", 2)
        self.hold()

        # ---- 6. together ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        K0 = [left(M("x=-2i+\\pi", size=46, color=WARM), -6.4, 1.45), left(M("i=1.5\\pi+2.5", size=46, color=OK), -2.0, 1.45), left(M("\\pi=\\tfrac13x", size=46, color=BLUE_), 3.2, 1.45)]
        L = [M(s, size=50, color=INK) for s in ("x=-2\\,(1.5\\pi+2.5)+\\pi", "x=-3\\pi-5+\\pi", "x=-2\\pi-5", "x=-\\tfrac23x-5", "\\tfrac53x=-5", "x=-3")]
        for m, (x, y) in zip(L, ((-6.4, .3), (-6.4, -.65), (-6.4, -1.6), (.6, .3), (.6, -.65), (.6, -1.75))): left(m, x, y)
        L[5].set_color(WARM).scale(1.25, about_edge=LEFT); sl = left(T("a slump of 3%", 34, WARM), 3.6, -1.75)
        self.play(*[FadeIn(k) for k in K0], run_time=.3); self.morph(VGroup(K0[0], K0[1]), L[0], "rule", inputs=(K0[0], K0[1])); self.morph(L[0], L[1], "Multiply"); self.morph(L[1], L[2], "two"); self.morph(L[2], L[3], "third", inputs=(L[2], K0[2])); self.morph(L[3], L[4], "collect"); self.morph(L[4], L[5], "three", 2); self.cue("slump", show=(sl,), pt=sl)
        self.hold()

        # ---- 7. the rest ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        K1 = [at(M("x=-3", size=50, color=WARM), -5.3, 1.45), at(M("v=2.5", size=50, color=ORANGE_), -2.6, 1.45)]
        A = [M("\\pi", "=\\tfrac13\\times(-3)", "=-1", size=54), M("i", "=1.5\\times(-1)", "+2.5", "=1", size=54), M("r", "=i-\\pi'", "=1-(-\\tfrac12)", "=1.5", size=54)]
        for m, y, col in zip(A, (.35, -.85, -2.25), (BLUE_, OK, PINK)): left(m, -6.0, y); m[0].set_color(col); m[-1].set_color(col)
        n1 = left(T("the rule takes 1.5 back", 30, OK), 1.4, -.85); n2 = left(T("expected inflation:", 28, SOFT), 2.0, -2.0); n3 = left(M("\\pi'=\\tfrac12\\times(-1)=-\\tfrac12", size=42, color=BLUE_), 2.0, -2.65); rr = left(T("r: real rate", 26, SOFT), -6.0, -3.1)
        self.play(*[FadeIn(k) for k in K1], run_time=.3); self.cue("third", show=(A[0][:2],), pt=A[0][1], inputs=(K1[0],)); self.cue("one", 2, show=(A[0][2],), pt=A[0][2], inputs=(A[0][1],)); self.cue("rate", show=(A[1][:3],), pt=A[1][1:3], inputs=(A[0][2], K1[1])); self.cue("That's", 2, show=(A[1][3],), pt=A[1][3], inputs=(A[1][1:3],))
        self.cue("takes", show=(n1,), pt=n1, inputs=(A[1][1],)); self.cue("real", show=(A[2][:2], rr), pt=A[2][:2]); self.cue("expect", show=(n2, n3), pt=n3, inputs=(A[0][2],)); self.cue("plus", 2, show=(A[2][2],), pt=A[2][2], inputs=(A[1][3], n3)); self.cue("five", 4, show=(A[2][3],), pt=A[2][3], inputs=(A[2][2],))
        self.hold()

        # ---- 8. check ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        t = Table([["\\text{quarter}", "v", "x", "\\pi", "i", "r"], ["0", "2.5", "-3", "-1", "1", "1.5"], ["1", "1.25", "-1.5", "-0.5", "0.5", "0.75"], ["2", "0.63", "-0.75", "-0.25", "0.25", "0.38"]], widths=[2.0, 1.9, 1.9, 1.9, 1.9, 1.9], row_h=.72, size=46, head_size=42); at(t, 0, .6); K = t.cells
        for c_, col in ((1, ORANGE_), (2, WARM), (3, BLUE_), (4, OK), (5, PINK)):
            for i in range(4): K[i][c_].set_color(col)
        self.rows(t, 2, 3); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], *[FadeIn(m) for m in K[1]], run_time=.3); self.add(t)
        c1 = left(M("x'-r", "=-1.5-1.5", "=-3", size=46), -5.9, -1.45); c2 = left(M("\\pi'+\\tfrac16x", "=-0.5+\\tfrac16\\times(-3)", "=-1", size=46), -5.9, -2.3); c1[2].set_color(WARM); c2[2].set_color(BLUE_)
        o1 = left(M("\\checkmark", size=52, color=OK), 3.6, -1.45); o2 = left(M("\\checkmark", size=52, color=OK), 3.6, -2.3); un = at(T("δ = 1.5 is above 1:  no other calm answer", 32, OK), 0, -3.2)
        self.until("next", offset=-.1); self.lit(*K[2], *K[3]); self.point(t.row(2), inputs=(t.row(1),)); self.cue("expect", show=(c1[:2],), pt=K[2][2]); self.cue("real", pt=K[1][5], inputs=(K[2][2],)); self.cue("three", show=(c1[2],), pt=c1[2], inputs=(c1[1], K[1][2])); self.cue("fits", show=(o1,), pt=o1)
        self.cue("half", 2, show=(c2[:2],), pt=K[2][3]); self.cue("sixth", pt=K[1][2], inputs=(K[2][3],)); self.cue("That's", 2, show=(c2[2],), pt=c2[2], inputs=(c2[1], K[1][3])); self.cue("fits", 2, show=(o2,), pt=o2); self.cue("reacts", show=(un,), pt=un)
        self.hold()

        # ---- 9. chain ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        def box(s1_, s2_, x, y, col):
            tx = VGroup(T(s1_, 27, col), T(s2_, 30, INK)).arrange(DOWN, buff=.16); bg = RoundedRectangle(width=3.8, height=1.35, corner_radius=.15, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=2).set_z_index(-1); return at(VGroup(bg, tx), x, y)
        B = [box("bank’s rate i  ↑", "+1", -4.75, 1.15, OK), box("real rate r  ↑", "+1.5", 0, 1.15, PINK), box("consumption  ↓", "−3%", 4.75, 1.15, WARM), box("output gap x  ↓", "−3%", 4.75, -1.25, WARM), box("inflation π  ↓", "−1%", 0, -1.25, BLUE_)]
        def ar(p1_, p2_): return Arrow(p1_, p2_, color=SOFT, buff=.08, stroke_width=5, max_tip_length_to_length_ratio=.35)
        Ar = [ar(B[0].get_right(), B[1].get_left()), ar(B[1].get_right(), B[2].get_left()), ar(B[2].get_bottom(), B[3].get_top()), ar(B[3].get_left(), B[4].get_right())]
        R = [at(T(s, 24, SOFT), x, y) for s, x, y in (("sticky prices", -2.35, 2.15), ("waiting pays", 2.35, 2.15), ("cafés make what is ordered", 2.4, -.05), ("a cup gets cheap to make", 2.4, -2.3))]
        nd = at(T("reasons, not dates: all in the same quarter", 36, INK), 0, -3.1)
        self.cue("rate", show=(B[0],), pt=B[0]); self.cue("sticky", show=(R[0],), pt=R[0]); self.cue("real", show=(Ar[0], B[1]), pt=B[1]); self.cue("Waiting", show=(R[1],), pt=R[1]); self.cue("consume", show=(Ar[1], B[2]), pt=B[2]); self.cue("make", show=(R[2],), pt=R[2]); self.cue("gap", show=(Ar[2], B[3]), pt=B[3])
        self.cue("slump", show=(R[3],), pt=R[3]); self.cue("inflation", show=(Ar[3], B[4]), pt=B[4]); self.cue("reasons", show=(nd,), pt=nd)
        self.hold()

        # ---- 10. the sum ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        base, u = -1.6, 1.55; Rv = [1.5, .75, .375, .1875, .09375]
        def rb(k, h): return Rectangle(width=1.2, height=u * h, color=PINK, fill_color=PINK, fill_opacity=.9, stroke_width=0).move_to([-5.5 + 1.5 * k, base + u * h / 2, 0]).set_z_index(-1)
        Rb = [rb(k, h) for k, h in enumerate(Rv)]; Rn = [T(s, 32).next_to(m, UP, buff=.13) for s, m in zip(("1.5", "0.75", "0.38", "0.19", "0.09"), Rb)]
        ln = Line([-6.3, base, 0], [1.3, base, 0], color=SOFT, stroke_width=2); lq = VGroup(*[at(T(s, 25, SOFT), -5.5 + 1.5 * k, base - .35) for k, s in enumerate(("today: 0", "1", "2", "3", "4"))]); hd = left(T("real rates r, points above normal", 28, PINK), -4.4, 1.7)
        g3 = left(M("x=-3", size=58, color=WARM), 2.0, 1.5); ru = left(M("x=-(r_0+r_1+r_2+\\dots)", size=42, color=WARM), 2.0, .55); ru2 = left(T("σ = 1: one point costs 1%", 26, SOFT), 2.0, -.05); hf = left(T("each: half of the one before", 26, SOFT), 2.4, -2.85); eq = at(M("1.5+0.75+0.38+\\dots", "=\\frac{1.5}{1-0.5}", "=3", size=48), -2.0, -2.85); eq[2].set_color(PINK); ex = left(T("today: 1.5", 32, INK), 2.0, -1.0); ex2 = left(T("expected: 1.5", 32, INK), 2.0, -1.6)
        self.play(FadeIn(ln), FadeIn(lq), FadeIn(hd), run_time=.2); self.cue("real", show=(Rb[0], Rn[0]), pt=Rn[0]); self.cue("slump", show=(g3,), pt=g3); self.cue("all", show=(*Rb[1:], *Rn[1:]), pt=hd); self.cue("minus", show=(ru, ru2), pt=ru); self.cue("One", 3, show=(eq[0],), pt=Rn[0]); self.cue("seven", pt=Rn[1]); self.cue("eight", pt=Rn[2]); self.cue("half", show=(hf,), pt=hf); self.cue("add", show=(eq[1:],), pt=eq[2], inputs=(eq[0],)); self.cue("minus", 2, pt=g3, inputs=(eq[2], ru))
        self.cue("half", 2, show=(ex, ex2), pt=ex2, inputs=(*Rn[1:],))
        self.hold()

        # ---- 11. pause ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        t = Table([["", "\\text{bank 1}", "\\text{bank 2}"], ["\\text{shock }v", "2.5", "2.25"], ["\\text{left each quarter}", "\\tfrac12", "\\tfrac34"], ["\\text{gap }x", "-3", "-3"], ["\\text{rate }i", "+1", "?"]], widths=[3.9, 2.4, 2.4], row_h=.82, size=46, head_size=38); at(t, -1.6, -.45); K = t.cells
        for c_ in (1, 2): K[1][c_].set_color(ORANGE_); K[3][c_].set_color(WARM); K[4][c_].set_color(OK)
        K[4][2].set_color(WARM).scale(1.3); up = left(T("more than +1?", 32, INK), 3.7, .3); lo = left(T("less?", 32, INK), 3.7, -.5)
        for r_ in range(1, 5): K[r_][2].set_opacity(0)
        K[0][2].set_opacity(0); self.play(FadeIn(t.rule), *[FadeIn(m) for i in range(5) for m in K[i][:2]], run_time=.3); self.add(t)
        self.cue("second", pt=None); self.lit(K[0][2]); self.point(K[0][2]); self.until("two", offset=-.1); self.lit(K[1][2]); self.point(K[1][2]); self.until("fourths", offset=-.1); self.lit(K[2][2]); self.point(K[2][2]); self.until("slump", offset=-.1); self.lit(K[3][2]); self.point(K[3][2], inputs=(K[3][1],)); self.until("rate", offset=-.1); self.lit(K[4][2]); self.point(K[4][2])
        self.cue("more", show=(up,), pt=up, inputs=(K[4][1],)); self.cue("less", show=(lo,), pt=lo); self.hold(-.3); self.unpoint(.1); self.countdown(3, [5.6, -2.3, 0])

        # ---- 12. it goes down ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        k2 = at(T("bank 2:  shock 2.25,  three fourths left,  gap −3%", 28, SOFT), 0, 1.75); big = left(T("the rate goes down", 32, OK), 1.7, .75)
        Z = [M("\\tfrac14\\pi=\\tfrac16x", "\\;\\Rightarrow\\;\\pi=\\tfrac23x", "=-2", size=46), M("i", "=1.5\\times(-2)+2.25", "=-0.75", size=46), M("\\pi'", "=\\tfrac34\\times(-2)", "=-1.5", size=46), M("r", "=-0.75-(-1.5)", "=+0.75", size=46)]
        for m, y, col in zip(Z, (.75, -.2, -1.15, -2.1), (BLUE_, OK, BLUE_, PINK)): left(m, -6.4, y); m[-1].set_color(col)
        cut = left(T("a rate cut", 32, OK), 1.7, -.2); ab = left(T("above normal, and for long", 28, PINK), 1.7, -2.1); hid = at(T("a low rate can hide a strict bank", 38, INK), 0, -3.1)
        self.play(FadeIn(k2), run_time=.2); self.cue("down", show=(big,), pt=big); self.cue("fourth", show=(Z[0][0],), pt=Z[0][0]); self.cue("thirds", show=(Z[0][1],), pt=Z[0][1], inputs=(Z[0][0],)); self.cue("minus", show=(Z[0][2],), pt=Z[0][2], inputs=(Z[0][1],)); self.cue("rate", show=(Z[1][:2],), pt=Z[1][1], inputs=(Z[0][2],)); self.cue("That's", show=(Z[1][2],), pt=Z[1][2], inputs=(Z[1][1],)); self.cue("cut", show=(cut,), pt=cut)
        self.cue("expect", show=(Z[2],), pt=Z[2][2], inputs=(Z[2][1],)); self.cue("real", show=(Z[3],), pt=Z[3][2], inputs=(Z[1][2], Z[2][2])); self.cue("above", show=(ab,), pt=ab); self.cue("low", show=(hid,), pt=hid)
        self.hold()

        # ---- 13. slide 37 ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        ax = Axes(x_range=[0, 8, 1], y_range=[-1.6, 1, .5], x_length=6.6, y_length=4.7, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -2.7, -.85)
        z = Line(ax.c2p(0, 0), ax.c2p(8, 0), color=SOFT, stroke_width=2); lx = left(T("quarter", 24, SOFT), -.75, -.75)
        def cu(v0, col): return VGroup(VMobject(stroke_color=col, stroke_width=5).set_points_as_corners([ax.c2p(k, v0 * .5 ** k) for k in range(9)]), *[Dot(ax.c2p(k, v0 * .5 ** k), radius=.07, color=col) for k in range(9)])
        S = [(-1.4165, WARM, "output gap", "−1.42"), (-.2917, BLUE_, "inflation", "−0.29"), (.5624, OK, "bank’s rate", "+0.56"), (.7083, PINK, "real rate", "+0.71")]
        Cu = [cu(v0, c_) for v0, c_, _, _ in S]; Lg = [VGroup(left(T(n_, 30, c_), 1.6, 1.08 - .58 * k), left(T(v_, 34, c_), 4.6, 1.08 - .58 * k)) for k, (_, c_, n_, v_) in enumerate(S)]
        pr = at(T("β 0.99,  σ 1,  δ 1.5,  shock: 1 point,  ρ 0.5 (share left)", 24, SOFT), 0, 2.33); pr2 = at(T("ω 0.8: firms that keep their price;  η 1: wages rise with work", 24, SOFT), 0, 1.82); ha = left(T("all four halve each quarter", 28, INK), 1.6, -1.45); wa = left(T("data: a slow hump", 30, ORANGE_), 1.6, -2.15); wa2 = left(T("model: a jump", 30, ORANGE_), 1.6, -2.75)
        self.cue("Slide", show=(ax, z, lx, pr, pr2), pt=pr); self.cue("fifths", pt=pr2); self.until("gap", offset=-.1); self.play(Create(Cu[0][0]), FadeIn(Cu[0][1:]), FadeIn(Lg[0]), run_time=.4); self.point(Lg[0][1]); self.until("Inflation", offset=-.1); self.play(Create(Cu[1][0]), FadeIn(Cu[1][1:]), FadeIn(Lg[1]), run_time=.4); self.point(Lg[1][1])
        self.until("rate", offset=-.1); self.play(Create(Cu[2][0]), FadeIn(Cu[2][1:]), FadeIn(Lg[2]), run_time=.4); self.point(Lg[2][1]); self.until("real", 2, offset=-.1); self.play(Create(Cu[3][0]), FadeIn(Cu[3][1:]), FadeIn(Lg[3]), run_time=.4); self.point(Lg[3][1]); self.cue("fade", show=(ha,), pt=ha); self.cue("data", show=(wa,), pt=wa); self.cue("jumps", show=(wa2,), pt=wa2)
        self.hold()

        # ---- 14. payoff ----
        self.play(*self.step(14), *self.clear_but(), run_time=.5)
        y1 = at(T("policy works through the real interest rate", 40, PINK), 0, 1.3); y2 = at(T("today’s, and all the rates that people expect", 36, INK), 0, .25); y3 = at(T("never judge a bank by its rate alone", 36, OK), 0, -.9); y4 = at(T("Next: more thirst for coffee, or dearer beans", 32, SOFT), 0, -2.6)
        self.cue("Through", show=(y1,), pt=y1); self.cue("all", show=(y2,), pt=y2); self.cue("judge", show=(y3,), pt=y3); self.cue("Next", show=(y4,), pt=y4)
        self.hold(.8)


class Shocks(Travel):
    """C2 (note 3; lab lesson 2 Watch screen; lecture 2.7 clip 2). Cafe town as above, rho .5: u 2.5 -> x 3, pi 1, i 1.5, r 1;
    eps 1.25 -> x -3, pi 1.5, i 2.25, r 1.5. delta 4: 1.5, .5 / -5.25, .75. Slide 40 (rho .9, size 1): 1.49, 1.42, 2.13 / -8.19, 1.36, 2.05."""
    TITLE = "A long festival, and dear beans"
    REF = "2.7 c2"
    STEPS = [
        "Puzzle: two higher rates, one boom and one slump.",
        "Two shocks. Half of each is left every quarter.",
        "Where the two shocks enter the model.",
        "The festival: put the guess into the model.",
        "The festival: everything goes up.",
        "Why a boom, if the real rate is high?",
        "Dear beans: put the guess into the model.",
        "Dear beans: prices up, output down.",
        "Who made the slump?",
        "Does coffee get cheap again?",
        "Pause: what if the bank reacts more strongly?",
        "One problem, or two.",
        "The two exercises with realistic numbers.",
        "Now you can tell the two towns apart.",
    ]
    SAY = [
        "Two towns. In both of them, the central bank has raised its interest rate. By one point five points in town one, and by two point two five in town two. In town one, the cafés sell three percent more coffee than usual. In town two, three percent less. The same model. The same bank rule. So what's going on?",
        "In town one, there's a festival. People want to spend two point five percent more. That's a demand shock, u. In town two, coffee beans get dearer. Prices rise by one point two five percent more. That's a cost shock, epsilon. And both of them last: half is left in the next quarter, then half of that. Everybody knows it.",
        "Here's the model. The gap is the gap people expect, minus the real rate. The festival is added here, because it changes spending. Inflation is expected inflation, plus one sixth of the gap. The beans are added here, because they change prices. And the bank just follows its rule: one point five times inflation. Our guess is the old one. Tomorrow is half of today.",
        "The festival first. In the second line there's nothing new, so inflation is one third of the gap. Now the first line: half the gap, minus the rate, plus half of inflation, plus two point five. Take the half to the left, and multiply by two. Don't forget the shock: it becomes five. Put in the rule, and we get minus two times inflation, plus five.",
        "Inflation is one third of the gap, so five thirds of the gap is five. The gap is three percent. A boom. Inflation is one third of three, so one percent. The rate is one point five times one: up by one point five. People expect inflation of one half, so the real rate is one point. Everything goes up, and then everything halves, quarter by quarter.",
        "But wait. The real rate is above normal, and still there's a boom? Yes, because normal is the wrong yardstick. A festival needs a real rate of two point five to keep the gap at zero. That's the natural rate. The bank gives only one. So the rate is one point five too low today, then zero point seven five, and so on. Add it all up: minus three. The gap is the opposite, plus three. That's the boom.",
        "Now the beans. This time the shock is in the second line. Half of inflation, plus one sixth of the gap, plus one point two five. Take the half to the left, times two: inflation is one third of the gap, plus two point five. The first line has no shock at all. With the bank's rule in it, the gap is minus two times inflation. That's the bank at work.",
        "Put the two together. The gap is minus two thirds of the gap, minus five. So five thirds of the gap is minus five, and the gap is minus three percent. Inflation is minus one, plus two point five: one point five percent. The rate is one point five times that: two point two five. And the real rate? Minus half of inflation: one point five.",
        "So who made the slump? Not the beans! They aren't in the spending line at all. It's the real rate: one point five, plus zero point seven five, and so on. Together, three. The bank fights inflation, and the slump is the price. What does it get? The beans alone would bring inflation of two point five. The slump takes away one.",
        "Then inflation fades. One point five, zero point seven five, zero point three eight. So does coffee get cheap again? No. Add up all the inflation: prices end up three percent higher, and they stay there. Inflation goes back to normal. The price level doesn't.",
        "Now give both towns a stricter bank. It answers inflation not with one point five, but with four. What happens to the boom? What happens to the slump? And what happens to inflation? Pause, and think.",
        "After the festival, the boom is halved, and inflation is halved too. The bank had one problem, and a stronger answer helps with everything. After the beans, inflation is halved again. But the slump gets deeper: minus five point two five. Here the bank has two problems, and only one tool. Less inflation, or less slump. It can't have both.",
        "Slide forty asks for these two shocks. Let's take realistic numbers, a shock of one, and a long memory: ninety percent is left each quarter. After the demand shock, the gap starts at one point four nine, inflation at one point four two, the rate at two point one three. After the cost shock, inflation starts at one point three six, and the rate at two point zero five. Almost the same! But the gap is minus eight point one nine. A shock of one that lasts this long is very large.",
        "So a higher rate alone tells you nothing about output. Ask what the bank is answering. Output up, inflation up: a demand shock. Output down, inflation up: a cost shock. And output down, inflation down? Then the bank itself was the shock. Next: what if the bank doesn't set the interest rate at all, but the amount of money?",
    ]

    def model(self, y=(1.45, .45, -.55), x0=-6.4, size=48):
        E = VGroup(M("x", "=", "x'", "-(", "i", "-", "\\pi'", ")", "+\\,", "u", size=size), M("\\pi", "=", "\\pi'", "+\\tfrac16", "x", "+\\,", "\\varepsilon", size=size), M("i", "=1.5", "\\pi", size=size))
        C = {"x": WARM, "x'": WARM, "i": OK, "\\pi": BLUE_, "\\pi'": BLUE_, "u": ORANGE_, "\\varepsilon": PINK}
        for e, yy in zip(E, y):
            for p in e:
                if p.get_tex_string() in C: p.set_color(C[p.get_tex_string()])
            left(e, x0, yy)
        return E

    def curve(self, ax, v0, col, rho=.5, n=6):
        P = [ax.c2p(k, v0 * rho ** k) for k in range(n + 1)]
        return VGroup(VMobject(stroke_color=col, stroke_width=5).set_points_as_corners(P), *[Dot(p, radius=.07, color=col) for p in P])

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=.4)
        h1 = at(T("town 1", 40, INK), -3.4, 1.5); h2 = at(T("town 2", 40, INK), 3.4, 1.5); r1 = at(T("rate: +1.5 points", 36, OK), -3.4, .5); r2 = at(T("rate: +2.25 points", 36, OK), 3.4, .5)
        c1 = at(T("coffee: +3%", 42, WARM), -3.4, -.6); c2 = at(T("coffee: −3%", 42, WARM), 3.4, -.6); q = at(T("same model, same bank rule: what’s going on?", 36, INK), 0, -2.4)
        self.cue("Two", show=(h1, h2)); self.cue("one", show=(r1,), pt=r1); self.cue("two", 3, show=(r2,), pt=r2); self.cue("three", show=(c1,), pt=c1); self.cue("three", 2, show=(c2,), pt=c2); self.cue("model", show=(q,), pt=q)
        self.hold()

        # ---- 2. the shocks ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        base, u = -2.0, .95
        def bars(x0, V, col): return [Rectangle(width=.95, height=u * h, color=col, fill_color=col, fill_opacity=.9, stroke_width=0).move_to([x0 + 1.35 * k, base + u * h / 2, 0]).set_z_index(-1) for k, h in enumerate(V)]
        B1, B2 = bars(-5.4, (2.5, 1.25, .625, .3125), ORANGE_), bars(1.4, (1.25, .625, .3125, .15625), PINK)
        N1 = [T(s, 30).next_to(b, UP, buff=.12) for s, b in zip(("2.5", "1.25", "0.63", "0.31"), B1)]; N2 = [T(s, 30).next_to(b, UP, buff=.12) for s, b in zip(("1.25", "0.63", "0.31", "0.16"), B2)]
        t1 = left(T("festival: demand shock u, %", 30, ORANGE_), -5.9, 1.6); t2 = left(T("dear beans: cost shock ε, %", 30, PINK), .9, 1.6)
        ln = VGroup(Line([-6.1, base, 0], [-.6, base, 0], color=SOFT, stroke_width=2), Line([.7, base, 0], [6.2, base, 0], color=SOFT, stroke_width=2)); lq = VGroup(*[at(T(s, 25, SOFT), x0 + 1.35 * k, base - .35) for x0 in (-5.4, 1.4) for k, s in enumerate(("today", "1", "2", "3"))])
        hl = at(T("half is left each quarter, and everybody knows it", 32, INK), 0, -3.1)
        self.play(FadeIn(ln), FadeIn(lq), run_time=.2); self.cue("festival", show=(t1,), pt=t1); self.cue("two", show=(B1[0], N1[0]), pt=N1[0]); self.cue("demand", pt=t1); self.cue("dearer", show=(t2,), pt=t2); self.cue("one", 2, show=(B2[0], N2[0]), pt=N2[0]); self.cue("cost", pt=t2)
        self.cue("half", show=(B1[1], N1[1], B2[1], N2[1], hl), pt=hl); self.cue("half", 2, show=(*B1[2:], *N1[2:], *B2[2:], *N2[2:]))
        self.hold()

        # ---- 3. the model ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        E = self.model((1.4, .1, -1.2), -6.4, 62)
        W = [left(T(s, 27, col), 1.5, y) for s, y, col in (("people: spending", 1.65, WARM), ("cafés: prices", .35, BLUE_), ("bank: its rule", -.95, OK))]
        N = [left(T(s, 22, SOFT), 1.5, y) for s, y in (("σ = 1: taste for a smooth path", 1.2), ("κ = 1/6: prices follow the gap,  β = 1", -.1), ("δ = 1.5: the bank’s reaction", -1.4))]
        G = VGroup(M("x'", "=\\tfrac12", "x", size=54), M("\\pi'", "=\\tfrac12", "\\pi", size=54)); at(G[0], -1.3, -2.3); at(G[1], 2.2, -2.3); gl = at(T("our guess:", 28, SOFT), -4.3, -2.3)
        for g, col in zip(G, (WARM, BLUE_)): g[0].set_color(col); g[2].set_color(col)
        ft = at(T("x: output gap, %    π: inflation, %    i: bank’s rate, points from normal    ′: expected for next quarter", 22, SOFT), 0, -3.2)
        self.play(FadeIn(ft), run_time=.2); self.cue("gap", show=(E[0][:8], W[0], N[0]), pt=E[0][0]); self.cue("real", pt=E[0][3:8]); self.cue("festival", show=(E[0][8:],), pt=E[0][9]); self.cue("Inflation", show=(E[1][:5], W[1], N[1]), pt=E[1][0]); self.cue("sixth", pt=E[1][3:5]); self.cue("beans", show=(E[1][5:],), pt=E[1][6])
        self.cue("rule", show=(E[2], W[2], N[2]), pt=E[2]); self.cue("guess", show=(gl,)); self.cue("Tomorrow", show=(G,), pt=G)
        self.add(E); self.hold()

        # ---- 4. festival, equations ----
        self.play(*self.step(4), *self.clear_but(E, G), run_time=.5); self.play(Transform(E, self.model()), G.animate.scale(.8).move_to([-4.2, -2.3, 0]), run_time=.4)
        gb = left(T("the guess: tomorrow = half of today", 24, SOFT), -6.4, -1.6); no = left(T("festival: u = 2.5,  ε = 0", 26, ORANGE_), -6.4, -3.1); self.play(FadeIn(gb), FadeIn(no), run_time=.15)
        X = .4
        p1 = left(M("\\pi=\\tfrac12\\pi+\\tfrac16x", size=44, color=BLUE_), X, 1.45); p3 = left(M("\\Rightarrow\\;\\pi=\\tfrac13x", size=50, color=BLUE_), 3.6, 1.45)
        x1 = left(M("x=\\tfrac12x-i+\\tfrac12\\pi", "+2.5", size=46, color=WARM), X, .4); x2 = left(M("x=-2i+\\pi", "+5", size=46, color=WARM), X, -.6); x3 = left(M("x=-3\\pi+\\pi+5", size=46, color=WARM), X, -1.6); x4 = left(M("x=-2\\pi+5", size=52, color=WARM), X, -2.65); m2 = left(T("× 2, the shock too", 24, SOFT), 4.0, -.6); m3 = left(T("rule: i = 1.5π", 26, OK), 4.2, -1.6)
        self.morph(E[1], p1, "second", inputs=(E[1], G[1])); self.morph(p1, p3, "third"); self.morph(E[0], x1, "half", inputs=(E[0], G)); self.cue("five", pt=x1[1]); self.morph(x1, x2, "Take"); self.cue("two", 2, show=(m2,), pt=m2); self.cue("five", 2, pt=x2[1], inputs=(x1[1],)); self.cue("rule", show=(m3,)); self.play(TransformFromCopy(x2, x3), run_time=.4); self.point(x3, inputs=(x2, m3), run_time=.25); self.morph(x3, x4, "minus", 2)
        self.hold()

        # ---- 5. festival, numbers ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        K0 = [left(M("x=-2\\pi+5", size=42, color=WARM), -6.4, 1.6), left(M("\\pi=\\tfrac13x", size=42, color=BLUE_), -3.2, 1.6)]
        L = [left(M(*s, size=44, color=INK), -6.4, y) for s, y in ((("x=-\\tfrac23x+5", "\\;\\Rightarrow\\;\\tfrac53x=5"), .75), (("x=5\\times\\tfrac35", "=3"), -.05), (("\\pi=\\tfrac13\\times3", "=1"), -.9), (("i=1.5\\times1", "=1.5"), -1.75), (("r=1.5-\\tfrac12", "=1"), -2.6))]
        for m, col in zip(L[1:], (WARM, BLUE_, OK, PINK)): m[-1].set_color(col)
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 3.2, 1], x_length=5.6, y_length=4.0, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, 3.3, -.65); lx = at(T("quarter", 24, SOFT), 5.6, -2.95)
        Cu = [self.curve(ax, v, c_) for v, c_ in ((3, WARM), (1, BLUE_), (1.5, OK), (1, PINK))]; Cu[3][0].become(DashedVMobject(Cu[3][0].copy(), num_dashes=40))
        Lb = [left(T(s, 26, c_), 2.6, 1.55 - .45 * k) for k, (s, c_) in enumerate((("output gap: 3", WARM), ("inflation: 1", BLUE_), ("bank’s rate: 1.5", OK), ("real rate: 1", PINK)))]
        self.play(*[FadeIn(k) for k in K0], FadeIn(ax), FadeIn(lx), run_time=.3); self.cue("five", show=(L[0],), pt=L[0], inputs=(K0[0], K0[1])); self.until("three", offset=-.1); self.play(FadeIn(L[1]), FadeIn(Cu[0]), FadeIn(Lb[0]), run_time=.3); self.point(L[1][-1], inputs=(L[1][0],)); self.until("one", 2, offset=-.1); self.play(FadeIn(L[2]), FadeIn(Cu[1]), FadeIn(Lb[1]), run_time=.3); self.point(L[2][-1], inputs=(L[2][0],))
        self.until("rate", offset=-.1); self.play(FadeIn(L[3]), FadeIn(Cu[2]), FadeIn(Lb[2]), run_time=.3); self.point(L[3][-1], inputs=(L[3][0],)); self.cue("expect", show=(L[4][:1],), pt=L[4][0]); self.until("real", offset=-.1); self.play(FadeIn(L[4][1]), FadeIn(Cu[3]), FadeIn(Lb[3]), run_time=.3); self.point(L[4][1], inputs=(L[4][0],)); self.cue("Everything", pt=VGroup(*Lb))
        self.hold()

        # ---- 6. natural rate ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        t = Table([["\\text{quarter}", "\\text{real rate}", "\\text{natural rate}", "\\text{difference}"], ["0", "1", "2.5", "-1.5"], ["1", "0.5", "1.25", "-0.75"], ["2", "0.25", "0.63", "-0.38"], ["\\dots", "\\dots", "\\dots", "\\dots"]], widths=[2.1, 2.5, 2.9, 2.6], row_h=.68, size=44, head_size=36); at(t, -1.6, .35); K = t.cells
        for i in range(5): K[i][1].set_color(PINK); K[i][2].set_color(ORANGE_)
        for i in range(5):
            for c_ in (2, 3): K[i][c_].set_opacity(0)
        nn = at(T("natural rate = σu: the real rate that keeps the gap at zero", 29, ORANGE_), 0, -1.85); sm = at(M("-1.5-0.75-0.38-\\dots", "=-3", "\\;\\Rightarrow\\;", "x=+3", size=46), 0, -2.8); sm[3].set_color(WARM); ru = VGroup(left(T("gap = minus the sum", 23, WARM), 3.7, .6), left(T("of all differences", 23, WARM), 3.7, .2), left(T("(σ = 1)", 22, SOFT), 3.7, -.2))
        self.play(FadeIn(t.rule), *[FadeIn(m) for i in range(5) for m in K[i][:2]], run_time=.3); self.add(t); self.cue("above", pt=K[1][1]); self.until("needs", offset=-.1); self.lit(*[K[i][2] for i in range(5)]); self.point(K[1][2]); self.cue("natural", show=(nn,), pt=nn); self.cue("gives", pt=K[1][1]); self.until("low", offset=-.4); self.lit(K[0][3], K[1][3]); self.point(K[1][3], inputs=(K[1][1], K[1][2])); self.until("zero", 2, offset=-.1); self.lit(K[2][3], K[3][3], K[4][3]); self.point(K[2][3], inputs=(K[2][1], K[2][2]))
        self.cue("Add", show=(sm[:1],), pt=sm[0]); self.cue("three", show=(sm[1],), pt=sm[1], inputs=(sm[0],)); self.cue("opposite", show=(sm[2:], ru), pt=sm[3], inputs=(sm[1],))
        self.hold()

        # ---- 7. beans, equations ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        E = self.model(); G = VGroup(M("x'=\\tfrac12x", size=43, color=WARM), M("\\pi'=\\tfrac12\\pi", size=43, color=BLUE_)).arrange(RIGHT, buff=.9).move_to([-4.2, -2.3, 0]); gb = left(T("the guess: tomorrow = half of today", 24, SOFT), -6.4, -1.6); no = left(T("dear beans: ε = 1.25,  u = 0", 26, PINK), -6.4, -3.1)
        self.play(FadeIn(E), FadeIn(G), FadeIn(gb), FadeIn(no), run_time=.3)
        p1 = left(M("\\pi=\\tfrac12\\pi+\\tfrac16x", "+1.25", size=44, color=BLUE_), X, 1.45); p3 = left(M("\\pi=\\tfrac13x", "+2.5", size=50, color=BLUE_), X, .4); m1 = left(T("× 2", 26, SOFT), 3.9, .4); x2 = left(M("x=-2i+\\pi", size=46, color=WARM), X, -.75); m3 = left(T("rule: i = 1.5π", 26, OK), 3.9, -.75); x4 = left(M("x=-3\\pi+\\pi=-2\\pi", size=50, color=WARM), X, -1.8); bw = left(T("the bank at work", 30, OK), X, -2.7)
        self.cue("second", pt=E[1][6]); self.morph(E[1], p1, "Half", inputs=(E[1], G[1])); self.cue("five", pt=p1[1]); self.cue("times", show=(m1,)); self.morph(p1, p3, "third"); self.cue("five", 2, pt=p3[1], inputs=(p1[1],)); self.morph(E[0], x2, "first", inputs=(E[0], G)); self.cue("rule", show=(m3,), pt=m3); self.morph(x2, x4, "minus", inputs=(x2, m3)); self.cue("work", show=(bw,), pt=bw)
        self.hold()

        # ---- 8. beans, numbers ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        K0 = [left(M("x=-2\\pi", size=42, color=WARM), -6.4, 1.6), left(M("\\pi=\\tfrac13x+2.5", size=42, color=BLUE_), -3.9, 1.6)]
        L = [left(M(*s, size=43, color=INK), -6.4, y) for s, y in ((("x=-\\tfrac23x-5", "\\;\\Rightarrow\\;\\tfrac53x=-5"), .75), (("x=-5\\times\\tfrac35", "=-3"), -.05), (("\\pi=\\tfrac13\\times(-3)+2.5", "=1.5"), -.9), (("i=1.5\\times1.5", "=2.25"), -1.75), (("r=2.25-\\tfrac12\\times1.5", "=1.5"), -2.6))]
        for m, col in zip(L[1:], (WARM, BLUE_, OK, PINK)): m[-1].set_color(col)
        ax = Axes(x_range=[0, 6, 1], y_range=[-3.2, 2.5, 1], x_length=5.4, y_length=4.4, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, 3.5, -.75); z = Line(ax.c2p(0, 0), ax.c2p(6, 0), color=SOFT, stroke_width=2); ax[0].set_opacity(0); lx = at(T("quarter", 24, SOFT), 5.8, -.75 - .55)
        Cu = [self.curve(ax, v, c_) for v, c_ in ((-3, WARM), (1.5, BLUE_), (2.25, OK), (1.5, PINK))]; Cu[3][0].become(DashedVMobject(Cu[3][0].copy(), num_dashes=40))
        Lb = [left(T(s, 26, c_), 3.6, y) for s, c_, y in (("output gap: −3", WARM, -2.1), ("inflation: 1.5", BLUE_, .65), ("bank’s rate: 2.25", OK, 1.55), ("real rate: 1.5", PINK, 1.1))]
        self.play(*[FadeIn(k) for k in K0], FadeIn(ax), FadeIn(z), FadeIn(lx), run_time=.3); self.cue("gap", show=(L[0][:1],), pt=L[0][0], inputs=(K0[0], K0[1])); self.cue("five", 2, show=(L[0][1:],), pt=L[0][1], inputs=(L[0][0],)); self.until("three", offset=-.1); self.play(FadeIn(L[1]), FadeIn(Cu[0]), FadeIn(Lb[0]), run_time=.3); self.point(L[1][-1], inputs=(L[1][0],)); self.until("Inflation", offset=-.1); self.play(FadeIn(L[2]), FadeIn(Cu[1]), FadeIn(Lb[1]), run_time=.3); self.point(L[2][0]); self.cue("one", 2, pt=L[2][1], inputs=(L[2][0],))
        self.until("rate", offset=-.1); self.play(FadeIn(L[3]), FadeIn(Cu[2]), FadeIn(Lb[2]), run_time=.3); self.point(L[3][-1], inputs=(L[3][0],)); self.until("real", offset=-.1); self.play(FadeIn(L[4]), FadeIn(Cu[3]), FadeIn(Lb[3]), run_time=.3); self.point(L[4][0]); self.cue("one", 4, pt=L[4][1], inputs=(L[4][0],))
        self.hold()

        # ---- 9. who made it ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        e1 = left(M("x=x'-(i-\\pi')", size=50, color=WARM), -6.2, 1.35); nb = left(T("no beans in the spending line", 30, PINK), .2, 1.35); s1 = left(M("r:\\;1.5+0.75+0.38+\\dots", "=3", size=46), -6.2, .3); s1[0].set_color(PINK); s2 = left(M("\\Rightarrow\\;x=-3", size=50, color=WARM), .9, .3); bk = left(T("made by the bank’s answer", 30, OK), 3.6 - 2.7, -.35)
        t9 = left(M("\\pi=", "1.25+0.63+\\dots", "+\\tfrac16\\,(-3-1.5-\\dots)", size=42), -6.2, -1.4); t10 = left(M("\\pi=", "\\;2.5", "\\;-1", "\\;=1.5", size=52, color=BLUE_), -6.2, -2.55); t10[1].set_color(PINK); t10[2].set_color(WARM); r9 = left(T("gap = minus the sum of all real rates", 25, SOFT), -6.2, -.35); r9b = left(T("inflation = sum of all cost shocks + 1/6 × sum of all gaps", 25, SOFT), -6.2, -3.3); lb1 = left(T("beans: +2.5", 28, PINK), -.6, -2.55); lb2 = left(T("slump: 1/6 × (−6) = −1", 28, WARM), 2.0, -2.55)
        self.cue("beans", show=(e1,), pt=e1); self.cue("line", show=(nb,), pt=nb); self.cue("one", show=(s1[0],), pt=s1[0]); self.cue("three", show=(s1[1], s2, r9), pt=s2, inputs=(s1[1],)); self.cue("bank", show=(bk,), pt=bk); self.cue("alone", show=(r9b, t9[0], t9[1], t10[0], t10[1], lb1), pt=t10[1], inputs=(t9[1],)); self.cue("takes", show=(t9[2], t10[2], lb2), pt=t10[2], inputs=(t9[2],)); self.until("one", 2, offset=.35); self.play(FadeIn(t10[3]), run_time=.2)
        self.hold()

        # ---- 10. price level ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        ax = Axes(x_range=[-.5, 7.5, 1], y_range=[0, 3.3, 1], x_length=8.2, y_length=4.0, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -2.4, -.7); o = ax.c2p(0, 0)[1]; uy = ax.c2p(0, 1)[1] - o
        In = [1.5 * .5 ** k for k in range(8)]; Le = [3 * (1 - .5 ** (k + 1)) for k in range(8)]
        Ba = [Rectangle(width=.55, height=uy * h, color=BLUE_, fill_color=BLUE_, fill_opacity=.9, stroke_width=0).move_to([ax.c2p(k, 0)[0], o + uy * h / 2, 0]).set_z_index(-1) for k, h in enumerate(In)]; Bn = [T(s, 25).next_to(b, UP, buff=.08) for s, b in zip(("1.5", "0.75", "0.38"), Ba)]; Bn[0].move_to(Ba[0].get_top() + DOWN * .4); ax[1].set_opacity(0)
        pl = VGroup(VMobject(stroke_color=BAD, stroke_width=5).set_points_as_corners([ax.c2p(k, v) for k, v in enumerate(Le)]), *[Dot(ax.c2p(k, v), radius=.07, color=BAD) for k, v in enumerate(Le)])
        ds = DashedLine(ax.c2p(-.5, 3), ax.c2p(7.5, 3), color=SOFT, stroke_width=2); li = left(T("inflation, % per quarter", 27, BLUE_), 2.1, -1.8); lp = left(T("price level: all inflation", 27, BAD), 2.1, .95); lp2 = left(T("added up", 27, BAD), 2.1, .5); eq = left(M("\\frac{1.5}{1-0.5}=3\\%", size=46, color=BAD), 2.4, -.5); lx = at(T("quarter", 24, SOFT), -5.4, -3.0)
        self.play(FadeIn(ax), FadeIn(li), FadeIn(lx), run_time=.3); self.cue("One", show=(Ba[0], Bn[0]), pt=Bn[0]); self.cue("zero", show=(Ba[1], Bn[1]), pt=Bn[1]); self.cue("zero", 2, show=(Ba[2], Bn[2], *Ba[3:]), pt=Bn[2]); self.until("Add", offset=-.1); self.unpoint(.1); self.play(Create(pl[0]), FadeIn(pl[1:]), FadeIn(lp), FadeIn(lp2), run_time=.8); self.point(VGroup(lp, lp2)); self.cue("three", 2, show=(ds, eq), pt=eq); self.cue("level", pt=VGroup(lp, lp2))
        self.hold()

        # ---- 11. pause ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        def tab(): return at(Table([["", "\\delta", "\\text{gap}", "\\text{inflation}"], ["\\text{festival }2.5", "1.5", "3", "1"], ["\\text{festival }2.5", "4", "?", "?"], ["\\text{beans }1.25", "1.5", "-3", "1.5"], ["\\text{beans }1.25", "4", "?", "?"]], widths=[3.4, 1.7, 2.2, 2.4], row_h=.78, size=46, head_size=38), -1.4, .1)
        t = tab(); K = t.cells
        for i in range(1, 5): K[i][0].set_color(ORANGE_ if i < 3 else PINK); K[i][1].set_color(OK); K[i][2].set_color(WARM); K[i][3].set_color(BLUE_)
        for i in (2, 4):
            for m in K[i]: m.set_opacity(0)
        dl = at(T("δ: how strongly the bank’s rate answers inflation,  i = δπ", 27, SOFT), 0, -2.9)
        self.play(FadeIn(t.rule), *[FadeIn(m) for i in (0, 1, 3) for m in K[i]], FadeIn(dl), run_time=.3); self.add(t); self.cue("five", pt=VGroup(K[1][1])); self.until("four", offset=-.1); self.lit(*K[2], *K[4]); self.point(K[2][1], inputs=(K[4][1],)); self.cue("boom", pt=K[2][2], inputs=(K[1][2],)); self.cue("slump", pt=K[4][2], inputs=(K[3][2],)); self.cue("inflation", 2, pt=K[4][3], inputs=(K[2][3],)); self.hold(-.3); self.unpoint(.1); self.countdown(3, [5.9, -1.9, 0])

        # ---- 12. one or two problems ----
        self.play(*self.step(12), *self.clear_but(t), run_time=.4)
        A = [t.make(2, 2, "1.5", WARM), t.make(2, 3, "0.5", BLUE_), t.make(4, 2, "-5.25", WARM), t.make(4, 3, "0.75", BLUE_)]; pos = [(2, 2), (2, 3), (4, 2), (4, 3)]
        def put(n):
            r_, c_ = pos[n]; K[r_][c_].set_opacity(0); self.play(FadeIn(A[n]), run_time=.2)
        o1 = left(T("one problem:", 25, OK), 3.6, .66); o1b = left(T("both get smaller", 25, OK), 3.6, .26); o2 = left(T("two problems,", 27, BAD), 3.6, -1.0); o3 = left(T("one tool", 27, BAD), 3.6, -1.42); tr = at(T("less inflation or less slump: not both", 36, INK), 0, -3.4); ho = [VGroup(left(M("i=4\\pi:\\;x=-8\\pi+\\pi+5=-7\\pi+5", size=32, color=ORANGE_), -6.6, -2.15), left(M("\\pi=\\tfrac13x\\;\\Rightarrow\\;\\tfrac{10}3x=5,\\;x=1.5", size=32, color=ORANGE_), -6.6, -2.75)), VGroup(left(M("i=4\\pi:\\;x=-8\\pi+\\pi=-7\\pi", size=32, color=PINK), .2, -2.15), left(M("\\pi=\\tfrac13x+2.5\\;\\Rightarrow\\;\\tfrac{10}3x=-17.5,\\;x=-5.25", size=32, color=PINK), .2, -2.75))]
        self.until("boom", offset=-.35); self.play(FadeIn(ho[0]), run_time=.15); put(0); self.point(A[0], inputs=(K[1][2],)); self.until("inflation", offset=-.1); put(1); self.point(A[1], inputs=(K[1][3],)); self.cue("helps", show=(o1, o1b), pt=VGroup(o1, o1b)); self.until("inflation", 2, offset=-.35); self.play(FadeIn(ho[1]), run_time=.15); put(3); self.point(A[3], inputs=(K[3][3],)); self.until("deeper", offset=-.1); put(2); self.point(A[2], inputs=(K[3][2],)); self.cue("two", 2, show=(o2, o3), pt=VGroup(o2, o3)); self.cue("Less", show=(tr,), pt=tr)
        self.hold()

        # ---- 13. slide 40 ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        pr = at(T("shock 1,  ρ 0.9 (share left),  β 0.99,  σ 1,  η 1,  ω 0.8,  δ 1.5  (κ 0.104)", 24, SOFT), 0, 1.75)
        def axs(x): return at(Axes(x_range=[0, 12, 2], y_range=[-8.6, 2.6, 2], x_length=4.9, y_length=3.9, tips=False, axis_config={"color": SOFT, "include_ticks": False}), x, -.95)
        a1, a2 = axs(-3.7), axs(3.3); hd = [at(T("demand shock", 30, ORANGE_), -3.7, 1.25), at(T("cost shock", 30, PINK), 3.3, 1.25)]
        for a in (a1, a2): a[0].set_opacity(0)
        Z = [Line(a.c2p(0, 0), a.c2p(12, 0), color=SOFT, stroke_width=2) for a in (a1, a2)]
        D1 = [self.curve(a1, v, c_, .9, 12) for v, c_ in ((1.487, WARM), (1.419, BLUE_), (2.128, OK))]; D2 = [self.curve(a2, v, c_, .9, 12) for v, c_ in ((-8.186, WARM), (1.364, BLUE_), (2.046, OK))]
        for d in D1 + D2:
            for p in d[1:]: p.scale(.7)
        l1 = [left(T(s, 27, c_), -5.4, y) for s, c_, y in (("gap: 1.49", WARM, -1.2), ("inflation: 1.42", BLUE_, -1.7), ("bank’s rate: 2.13", OK, -2.2))]; l2 = [left(T(s, 27, c_), 3.85, y) for s, c_, y in (("inflation: 1.36", BLUE_, -1.7), ("bank’s rate: 2.05", OK, -2.2), ("gap: −8.19", WARM, -2.7))]
        nm = at(T("ω: share of firms that keep their price     η: how fast wages rise with work", 23, SOFT), 0, -3.2); big = at(T("a shock of 1 that lasts this long is very large", 27, INK), 0, -3.3)
        self.cue("realistic", show=(pr, nm), pt=pr); self.cue("demand", show=(hd[0], a1, Z[0]), pt=hd[0]); self.until("gap", offset=-.1); self.play(FadeIn(D1[0]), FadeIn(l1[0]), run_time=.3); self.point(l1[0]); self.until("inflation", offset=-.1); self.play(FadeIn(D1[1]), FadeIn(l1[1]), run_time=.3); self.point(l1[1]); self.until("rate", offset=-.1); self.play(FadeIn(D1[2]), FadeIn(l1[2]), run_time=.3); self.point(l1[2])
        self.cue("cost", show=(hd[1], a2, Z[1]), pt=hd[1]); self.until("inflation", 2, offset=-.1); self.play(FadeIn(D2[1]), FadeIn(l2[0]), run_time=.3); self.point(l2[0]); self.until("rate", 2, offset=-.1); self.play(FadeIn(D2[2]), FadeIn(l2[1]), run_time=.3); self.point(l2[1], inputs=(l1[2],)); self.until("gap", 2, offset=-.1); self.play(FadeIn(D2[0]), FadeIn(l2[2]), run_time=.3); self.point(l2[2], inputs=(l1[0],)); self.until("lasts", offset=-.25); self.play(FadeOut(nm), run_time=.15); self.cue("lasts", show=(big,), pt=big)
        self.hold()

        # ---- 14. payoff ----
        self.play(*self.step(14), *self.clear_but(), run_time=.5)
        y0 = at(T("a higher rate alone tells you nothing about output", 36, OK), 0, 1.6)
        R = [VGroup(left(T(a, 32, INK), -6.0, y), left(T(b, 34, c_), 1.6, y)) for a, b, c_, y in (("output up, inflation up", "a demand shock", ORANGE_, .22), ("output down, inflation up", "a cost shock", PINK, -.63), ("output down, inflation down", "the bank itself", OK, -1.48))]
        y4 = at(T("Next: a bank that sets the amount of money", 32, SOFT), 0, -2.8)
        y5 = left(T("the rate is up, and …", 26, SOFT), -6.0, .87)
        self.cue("rate", show=(y0,), pt=y0); self.cue("answering", show=(y5,)); self.cue("demand", show=(R[0],), pt=R[0][1], inputs=(R[0][0],)); self.cue("cost", show=(R[1],), pt=R[1][1], inputs=(R[1][0],)); self.cue("itself", show=(R[2],), pt=R[2][1], inputs=(R[2][0],)); self.cue("Next", show=(y4,), pt=y4)
        self.hold(.8)


class Money(Travel):
    """C3 (note 4; lab lesson 3 Watch screen; lecture 2.7 clip 3). The bank sets money: sigma = b = beta = 1, kappa 1/6, m - p = x - 4i, n = p + x.
    Cut 4.5 for good: n -4.5, i 0, x -3, -2, -1.33, pi -1.5, -1, r 1, .67, .44 (sum 3). 9 back by half: n -3, i 1.5, x -2.5. Growth -1.5: i -1.5, n -7.5, x -4."""
    TITLE = "What if the bank sets the money?"
    REF = "2.7 c3"
    STEPS = [
        "Puzzle: less money, less coffee. And the interest rate?",
        "The bank sets the money. Four lines describe the town.",
        "A short cut: spending in euros.",
        "Four lines become two.",
        "Money is 4.5% lower, for good. What does the rate do?",
        "Fewer cups, or lower prices?",
        "How much of the way is left each quarter?",
        "The path of the town.",
        "Who lowers the spending?",
        "Pause: 9% is taken away, but it comes back.",
        "Now the rate goes up.",
        "A third bank: money grows more slowly, for ever.",
        "So why do banks set the rate?",
        "Now you know what money does in this model.",
    ]
    SAY = [
        "The central bank of our café town takes four point five percent of the money away. For good. The cafés sell three percent less coffee. And the interest rate? Most people say: it goes up. Is that right? And where does the slump come from?",
        "Usually, our bank sets the rate, and money follows. Now it's the other way round. The first two lines are old friends: people, and cafés. The third line is new. It's the demand for cash. Real money, that's money minus prices, goes up with the gap, and down with the interest rate. And the last line: today's prices are yesterday's prices, plus inflation.",
        "Four lines are a lot. So here's a trick. Say the cafés sell three percent fewer cups, and each cup is one point five percent cheaper. Then they take in four point five percent less. Prices plus cups: that's spending in euros. Let's call it n.",
        "Look at the cash line. Bring prices to the right. Prices plus the gap is n. So money is n, minus four times the rate. Now the spending line. Inflation is tomorrow's prices, minus today's. Bring today's prices to the left. Then n today is n tomorrow, minus the rate. In other words: the rate is the growth of spending in euros.",
        "Now the bank acts. Money is four point five percent lower. Today, tomorrow, and always. Nothing changes from one quarter to the next. So we guess: spending doesn't change either. Then its growth is zero, and the rate is zero. It stays at normal! And spending in euros falls by four point five percent, just like money.",
        "But is that fewer cups, or lower prices? In the end, it's only prices. They must go all the way down, by four point five percent. But today, only one café in four prints a new menu. So a part of the way is left. And the part that's left is exactly the gap. Now guess: each quarter, the same share of the way is left. Call it s.",
        "Prices follow the gap, so the café line tells us s. Inflation is the piece of the way that prices have just gone: the way left yesterday, minus the way left today. That's one minus s, over s, times the gap. Put it into the café line. Multiply by six s, and drop x. Six times one minus s, squared, is s. Two thirds solves it: one third squared is one ninth, and six times one ninth is two thirds. It fits.",
        "So here's the path. Two thirds of minus four point five is minus three. That's the slump. Prices have gone the rest: minus one point five. In the next quarter, the gap is minus two. Then minus one point three three. Step by step, prices take over, and the coffee comes back. And in every quarter, the rate is zero.",
        "But if the rate doesn't move, who lowers the spending? Look at the real rate: the rate, minus the inflation that people expect. Prices go from minus one point five to minus two point five. So people expect them to fall by one percent. And the real rate is zero, minus minus one. That's one. Borrowing got dearer, and nobody touched the interest rate. Add up all the real rates: one, plus two thirds, plus four ninths, and so on. The sum is three. There's our slump.",
        "Now a second bank. It takes nine percent of the money away. Twice as much! But half of it comes back each quarter, and everybody knows it. Is the slump deeper now? And what does the rate do? Pause, and think.",
        "Everything is halved each quarter, so n tomorrow is one half of n. The rate is the growth of n: minus one half of n. Put it into the cash line. Minus nine is n, plus two n. So n is minus three. And the rate is one point five. It goes up! How does the minus three divide? The note works it out: prices fall by half a percent, and the gap is minus two point five. The café line agrees. So the slump is less deep than before, because people know that the money comes back.",
        "A third bank doesn't take money away once. It lets money grow by one point five percent less, every quarter, for ever. Then spending grows by one point five percent less, too. So the rate goes down, at once. At a lower rate, people want to hold more cash: four times one point five, that's six percent more. Nobody gives it to them. So they spend six percent less, on top. And two thirds of that is fewer cups: a slump of four percent, the deepest of all. Three strict banks. The rate goes up, stays, or goes down.",
        "So why do most banks today set the rate, and not the money? Say people suddenly want to hold four point five percent more cash. If money is fixed, that's the same as taking it away: a slump of three percent. If the bank sets the rate, it just hands out the cash. And the cafés don't notice anything.",
        "So where did the slump come from? From the real interest rate, again. Less money means that prices must fall. People see it coming, and wait. So money works through the same door as always. And the interest rate alone doesn't tell you what the bank is doing. Next: the exam question of this lecture, from beginning to end.",
    ]

    def four(self, y, x0=-6.4, size=48):
        E = VGroup(M("x", "=", "x'", "-(", "i", "-", "\\pi'", ")", size=size), M("\\pi", "=", "\\pi'", "+\\tfrac16", "x", size=size),
                   M("m", "-", "p", "=", "x", "-4", "i", size=size), M("p", "=", "p_{-1}", "+", "\\pi", size=size))
        C = {"x": WARM, "x'": WARM, "i": OK, "\\pi": BLUE_, "\\pi'": BLUE_, "m": ORANGE_, "p": PINK, "p_{-1}": PINK}
        for e, yy in zip(E, y):
            for q in e:
                if q.get_tex_string() in C: q.set_color(C[q.get_tex_string()])
            left(e, x0, yy)
        return E

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=.4)
        a = at(T("money: −4.5%, for good", 44, ORANGE_), 0, 1.4); b = at(T("coffee sold: −3%", 44, WARM), 0, .3); r = at(T("interest rate: ?", 44, OK), 0, -.8); mp = at(T("most people: it goes up", 30, SOFT), 0, -1.5); q = at(T("Where does the slump come from?", 38, INK), 0, -2.6)
        self.cue("four", show=(a,), pt=a); self.cue("three", show=(b,), pt=b); self.cue("interest", show=(r,), pt=r); self.cue("Most", show=(mp,), pt=mp); self.cue("where", show=(q,), pt=q)
        self.hold()

        # ---- 2. four lines ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        Y = (1.5, .4, -.7, -1.8); E = self.four(Y, -6.4, 58)
        W = [left(T(s, 27, c), .4, y + .2) for s, c, y in (("people: spending", WARM, Y[0]), ("cafés: prices", BLUE_, Y[1]), ("the demand for cash", ORANGE_, Y[2]), ("prices have a yesterday", PINK, Y[3]))]
        N = [left(T(s, 22, SOFT), .4, y - .24) for s, y in (("σ = 1: taste for a smooth path", Y[0]), ("κ = 1/6: prices follow the gap,  β = 1", Y[1]), ("b = 1;  rate +1 point: 4% less cash", Y[2]), ("p₋₁: prices in the last quarter", Y[3]))]
        ft = VGroup(at(T("x: output gap    π: inflation    m: money    p: prices, all in %    i: rate, points from normal", 22, SOFT), 0, -2.75), at(T("′: expected for the next quarter", 22, SOFT), 0, -3.15))
        self.play(FadeIn(ft), run_time=.2); self.cue("first", show=(E[0], W[0], N[0])); self.cue("cafés", show=(E[1], W[1], N[1]), pt=E[1]); self.cue("third", show=(E[2], W[2], N[2]), pt=E[2]); self.cue("Real", pt=E[2][:3]); self.cue("gap", pt=E[2][4]); self.cue("interest", pt=E[2][5:7])
        self.cue("last", show=(E[3], W[3], N[3]), pt=E[3][0]); self.cue("yesterday's", pt=E[3][2]); self.cue("inflation", pt=E[3][4])
        self.add(E); self.hold()

        # ---- 3. spending in euros ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        c1 = at(T("cups: −3%", 42, WARM), -3.6, .9); c2 = at(T("price of a cup: −1.5%", 42, PINK), 2.6, .9); c3 = at(T("money in the till: −4.5%", 44, INK), 0, -.5); f = at(M("n", "=", "p", "+", "x", size=72), 0, -1.9); f[2].set_color(PINK); f[4].set_color(WARM); f[0].set_color(ACCENT); fl = at(T("spending in euros, in % from normal", 28, SOFT), 0, -2.8)
        self.cue("three", show=(c1,), pt=c1); self.cue("one", show=(c2,), pt=c2); self.cue("four", 2, show=(c3,), pt=c3, inputs=(c1, c2)); self.cue("Prices", show=(f[2:],), pt=f[2:]); self.cue("spending", show=(fl,)); self.cue("n", show=(f[:2],), pt=f[0])
        self.hold()

        # ---- 4. two lines ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        nn = at(M("n=p+x", size=40, color=ACCENT), 5.2, 1.55)
        a0 = left(M("m-p=x-4i", size=44, color=ORANGE_), -6.4, 1.45); a1 = left(M("m=", "p+x", "-4i", size=44, color=ORANGE_), -6.4, .5); a2 = left(M("m=n-4i", size=54, color=ORANGE_), -6.4, -.6)
        b0 = left(M("x=x'-i+\\pi'", size=44, color=WARM), -1.2, 1.45); b1 = left(M("x=x'-i+p'-p", size=44, color=WARM), -1.2, .5); b2 = left(M("p+x", "=", "p'+x'", "-i", size=44, color=WARM), -1.2, -.45); b3 = left(M("n=n'-i", size=44, color=OK), -1.2, -1.4); b4 = left(M("i=n'-n", size=54, color=OK), -1.2, -2.5); g = left(T("= growth of spending in euros", 24, OK), 2.0, -2.5)
        self.play(FadeIn(nn), run_time=.2); self.cue("cash", show=(a0,), pt=a0); self.morph(a0, a1, "Bring"); self.cue("gap", pt=a1[1], inputs=(nn,)); self.morph(a1, a2, "money"); self.cue("spending", show=(b0,), pt=b0); self.morph(b0, b1, "Inflation"); self.morph(b1, b2, "Bring", 2); self.morph(b2, b3, "n", 3, inputs=(b2, nn)); self.morph(b3, b4, "rate", 3); self.cue("growth", show=(g,), pt=g)
        self.hold()

        # ---- 5. the cut for good ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        k = VGroup(left(M("m=n-4i", size=46, color=ORANGE_), -6.4, 1.45), left(M("i=n'-n", size=46, color=OK), -6.4, .55))
        ax = Axes(x_range=[0, 6, 1], y_range=[-5.5, 1, 1], x_length=5.4, y_length=3.9, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, 3.2, -.35); lx = at(T("quarter", 24, SOFT), 5.5, 1.2)
        mm = VGroup(Line(ax.c2p(0, -4.5), ax.c2p(6, -4.5), color=ORANGE_, stroke_width=6)); ml = at(T("money: −4.5", 28, ORANGE_), 3.3, -1.35)
        g1 = left(T("guess: n is the same every quarter", 27, INK), -6.4, -.4); L = [left(M("n'=n", size=46, color=ACCENT), -6.4, -1.1), left(M("i=n'-n", "=0", size=50, color=OK), -6.4, -1.95), left(M("n=m", "=-4.5", size=50, color=ACCENT), -6.4, -2.85)]
        self.play(FadeIn(k), FadeIn(ax), FadeIn(lx), run_time=.3); self.cue("four", show=(ml,), pt=ml); self.until("always", offset=-.6); self.play(Create(mm), run_time=.7); self.cue("guess", show=(g1,), pt=g1); self.cue("change", show=(L[0],), pt=L[0]); self.cue("growth", show=(L[1][0],), pt=L[1][0], inputs=(L[0], k[1])); self.cue("zero", 2, show=(L[1][1],), pt=L[1][1], inputs=(L[1][0],))
        self.cue("spending", 2, show=(L[2][0],), pt=L[2][0], inputs=(k[0], L[1][1])); self.cue("four", 2, show=(L[2][1],), pt=L[2][1], inputs=(ml,))
        self.hold()

        # ---- 6. the way ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        rl = left(M("p+x=-4.5", size=50, color=INK), -6.4, 1.4); rn = left(T("every quarter", 26, SOFT), -2.7, 1.4); u = 1.9; x0 = -5.2; yb = .1
        bar = Rectangle(width=4.5 * u, height=.75, color=SOFT, stroke_width=3).move_to([x0 + 2.25 * u, yb, 0]); gone = Rectangle(width=1.5 * u, height=.75, stroke_width=0, fill_color=PINK, fill_opacity=.9).move_to([x0 + .75 * u, yb, 0]); rest = Rectangle(width=3 * u, height=.75, stroke_width=0, fill_color=WARM, fill_opacity=.9).move_to([x0 + 3 * u, yb, 0])
        b_ = left(T("the whole way of prices: −4.5%", 27, SOFT), x0, .85); gt = at(T("gone: p", 30, PINK), x0 + .75 * u, -.7); rt_ = at(T("left: the gap x", 30, WARM), x0 + 3 * u, -.7)
        fx = left(M("x=-4.5-p", size=48, color=WARM), -6.4, -1.75); fs = left(M("x=s\\times x_{-1}", size=48, color=WARM), .6, -1.75); ft2 = left(T("s: the share of the way that is left, the same each quarter", 27, INK), -6.4, -2.75)
        self.play(FadeIn(rl), FadeIn(rn), run_time=.3); self.cue("way", show=(b_, bar), pt=bar); self.cue("part", show=(gone, gt)); self.cue("left", show=(rest, rt_), pt=rest); self.cue("exactly", show=(fx,), pt=fx, inputs=(rl,)); self.cue("same", show=(fs,), pt=fs); self.cue("s", show=(ft2,), pt=ft2)
        self.hold()

        # ---- 7. find s ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        P = [left(M("\\pi=\\pi'+\\tfrac16x", size=46, color=BLUE_), -6.4, 1.45), left(T("π′ = sπ, so", 26, SOFT), -2.7, 1.45), left(M("(1-s)\\,\\pi=\\tfrac16x", size=46, color=BLUE_), -.6, 1.45)]
        i1 = left(M("\\pi=x_{-1}-x", size=46, color=PINK), -6.4, .3); i2 = left(M("=\\tfrac{x}{s}-x", size=46, color=PINK), -3.3, .3); i3 = left(M("=\\tfrac{1-s}{s}\\,x", size=50, color=PINK), -.9, .3)
        j1 = left(M("(1-s)\\,\\tfrac{1-s}{s}\\,x=\\tfrac16x", size=46, color=INK), -6.4, -.95); jt = left(T("× 6s, drop x:", 24, SOFT), -1.7, -.95); j2 = left(M("6\\,(1-s)^2=s", size=50, color=INK), .4, -.95); s_ = left(M("s=\\tfrac23", size=60, color=ACCENT), -6.4, -2.4); ck = left(M("6\\times(\\tfrac13)^2", "=6\\times\\tfrac19=\\tfrac23", size=46, color=OK), -3.8, -2.4); no = VGroup(left(T("(3/2 solves it too,", 24, SOFT), 1.9, -2.2), left(T("but then the way gets longer)", 24, SOFT), 1.9, -2.6))
        self.cue("café", show=(P[0], P[1], P[2]), pt=P[0]); self.cue("Inflation", show=(i1,), pt=i1); self.morph(i1, i2, "minus"); self.morph(i2, i3, "one"); self.morph(VGroup(P[2], i3), j1, "Put", inputs=(P[2], i3)); self.cue("Multiply", show=(jt,), pt=jt); self.morph(j1, j2, "Six", 2); self.cue("Two", show=(s_, no), pt=s_); self.cue("third", show=(ck[0],), pt=ck[0], inputs=(s_,)); self.cue("ninth", show=(ck[1],), pt=ck[1], inputs=(ck[0],))
        self.hold()

        # ---- 8. the path ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        t = Table([["\\text{quarter}", "\\text{gap }x", "\\text{prices }p", "\\text{rate }i"], ["0", "-3", "-1.5", "0"], ["1", "-2", "-2.5", "0"], ["2", "-1.33", "-3.17", "0"], ["\\dots", "0", "-4.5", "0"]], widths=[1.7, 1.7, 1.9, 1.5], row_h=.66, size=42, head_size=34); at(t, -3.0, .15); K = t.cells
        for i in range(5): K[i][1].set_color(WARM); K[i][2].set_color(PINK); K[i][3].set_color(OK)
        for i in range(1, 5):
            for c in (1, 2, 3): K[i][c].set_opacity(0)
        ax = Axes(x_range=[0, 7, 1], y_range=[-5, .8, 1], x_length=5.2, y_length=3.7, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, 3.9, -.1); lx = at(T("quarter", 22, SOFT), 6.0, 1.45)
        def path(V, col): Q = [ax.c2p(j, v) for j, v in enumerate(V)]; return VGroup(VMobject(stroke_color=col, stroke_width=5).set_points_as_corners(Q), *[Dot(z, radius=.07, color=col) for z in Q])
        gx = [-3 * (2 / 3) ** j for j in range(8)]; cx, cp, ci = path(gx, WARM), path([-4.5 - v for v in gx], PINK), path([0] * 8, OK)
        lb = VGroup(at(T("gap", 26, WARM), 5.2, .35), at(T("prices", 26, PINK), 5.6, -1.95), at(T("rate", 26, OK), 1.75, 1.6)); ca = at(M("x=\\tfrac23\\times(-4.5)=-3", "\\qquad", "p=-4.5-(-3)=-1.5", size=42), -.0, -2.95); ca[0].set_color(WARM); ca[2].set_color(PINK)
        self.play(FadeIn(t.rule), *[FadeIn(h) for h in K[0]], *[FadeIn(K[i][0]) for i in range(1, 5)], FadeIn(ax), FadeIn(lx), run_time=.3); self.add(t)
        self.until("Two", offset=-.1); self.play(FadeIn(ca[0]), run_time=.2); self.until("three", offset=-.1); self.lit(K[1][1]); self.point(K[1][1], inputs=(ca[0],)); self.until("rest", offset=-.1); self.play(FadeIn(ca[2]), run_time=.2); self.lit(K[1][2]); self.point(K[1][2], inputs=(ca[2],))
        self.until("two", 2, offset=-.1); self.lit(K[2][1], K[2][2]); self.point(K[2][1], inputs=(K[1][1],)); self.until("three", 2, offset=-.6); self.lit(K[3][1], K[3][2], K[4][1], K[4][2]); self.point(K[3][1], inputs=(K[2][1],)); self.until("Step", offset=-.1); self.play(Create(cx), Create(cp), FadeIn(lb[0]), FadeIn(lb[1]), run_time=1.2)
        self.until("every", offset=-.1); self.lit(*[K[i][3] for i in range(1, 5)]); self.play(Create(ci), FadeIn(lb[2]), run_time=.4); self.cue("zero", pt=VGroup(*[K[i][3] for i in range(1, 5)]))
        self.hold()

        # ---- 9. real rate ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        t = Table([["\\text{quarter}", "\\text{rate}", "\\text{expected inflation}", "\\text{real rate}"], ["0", "0", "-1", "1"], ["1", "0", "-0.67", "0.67"], ["2", "0", "-0.44", "0.44"], ["\\dots", "\\dots", "\\dots", "\\dots"]], widths=[1.9, 1.6, 3.6, 2.3], row_h=.66, size=42, head_size=34); at(t, -1.6, .25); K = t.cells
        for i in range(5): K[i][1].set_color(OK); K[i][2].set_color(BLUE_); K[i][3].set_color(ACCENT)
        for i in range(5):
            for c in (2, 3): K[i][c].set_opacity(0)
        rr = VGroup(left(T("real rate =", 26, ACCENT), 3.6, .85), left(T("rate − expected", 26, ACCENT), 3.6, .45), left(T("inflation", 26, ACCENT), 3.6, .05)); pr = VGroup(left(T("prices: −1.5, −2.5,", 26, PINK), 3.6, -.65), left(T("−3.17, −3.61, …", 26, PINK), 3.6, -1.05)); eq = left(M("0-(-1)=1", size=42, color=ACCENT), 3.6, -1.65); sm = at(M("1+\\tfrac23+\\tfrac49+\\dots", "=\\tfrac{1}{1-\\frac23}", "=3", size=48), -2.6, -2.45); su = VGroup(left(T("gap = minus the sum", 27, WARM), 2.2, -2.2), left(T("of all real rates: −3", 27, WARM), 2.2, -2.65))
        self.play(FadeIn(t.rule), *[FadeIn(m) for i in range(5) for m in K[i][:2]], run_time=.3); self.add(t); self.cue("move", pt=VGroup(*[K[i][1] for i in (1, 2, 3)])); self.cue("real", show=(rr,)); self.cue("Prices", show=(pr,), pt=pr); self.until("expect", 2, offset=-.1); self.lit(*[K[i][2] for i in range(5)]); self.cue("one", 2, pt=K[1][2], inputs=(pr[0],)); self.cue("zero", show=(eq,), pt=eq, inputs=(K[1][1], K[1][2])); self.until("one", 4, offset=-.1); self.lit(K[0][3], K[1][3]); self.point(K[1][3], inputs=(eq,))
        self.until("Add", offset=-.1); self.lit(K[2][3], K[3][3], K[4][3]); self.cue("one", 5, show=(sm[0],), pt=sm[0], inputs=(VGroup(*[K[i][3] for i in (1, 2, 3)]),)); self.cue("sum", show=(sm[1:],), pt=sm[2], inputs=(sm[0],)); self.cue("There's", show=(su,), pt=su, inputs=(sm[2],))
        self.hold()

        # ---- 10. pause ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        base, u = 1.35, .33; V = (9, 4.5, 2.25, 1.125); bs = [Rectangle(width=1.0, height=u * v, stroke_width=0, fill_color=ORANGE_, fill_opacity=.9).move_to([-5.2 + 1.5 * j, base - u * v / 2, 0]).set_z_index(-1) for j, v in enumerate(V)]; ns = [T(s, 30).next_to(b, DOWN, buff=.12) for s, b in zip(("−9", "−4.5", "−2.25", "−1.13"), bs)]
        ln = Line([-5.9, base, 0], [.1, base, 0], color=SOFT, stroke_width=2); ml = at(T("money, % from normal", 26, ORANGE_), -2.9, -2.95)
        be = VGroup(left(T("before: −4.5% for good", 28, SOFT), 1.4, 1.2), left(T("slump 3%, rate 0", 28, SOFT), 1.4, .75)); q1 = left(T("Is the slump deeper now?", 34, WARM), 1.4, -.4); q2 = left(T("What does the rate do?", 34, OK), 1.4, -1.2)
        self.play(FadeIn(ln), FadeIn(ml), FadeIn(be), run_time=.3); self.cue("nine", show=(bs[0], ns[0]), pt=ns[0]); self.cue("half", show=(*bs[1:], *ns[1:]), pt=VGroup(*ns[1:])); self.cue("deeper", show=(q1,), pt=q1); self.cue("rate", show=(q2,), pt=q2); self.until("think", offset=.35); self.unpoint(.15); self.countdown(3, RIGHT * 5.6 + DOWN * 2.4)
        self.hold()

        # ---- 11. answer ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        k = VGroup(left(M("m=n-4i", size=44, color=ORANGE_), -6.4, 1.6), left(M("i=n'-n", size=44, color=OK), -2.8, 1.6)); m9 = left(T("money today: −9", 28, ORANGE_), .8, 1.6)
        L = [left(M("n'=\\tfrac12n", size=48, color=ACCENT), -6.4, .75), left(M("i=\\tfrac12n-n=-\\tfrac12n", size=48, color=OK), -2.8, .75), left(M("-9=n-4\\times(-\\tfrac12n)", size=46), -6.4, -.15), left(M("=n+2n=3n", size=46), -1.4, -.15), left(M("n=-3", size=54, color=ACCENT), -6.4, -1.05), left(M("i=-\\tfrac12\\times(-3)", "=1.5", size=50, color=OK), -2.8, -1.05)]
        r = VGroup(left(T("n = −3:", 28, ACCENT), -6.4, -1.95), left(T("prices −0.5", 28, PINK), -4.7, -1.95), left(T("and gap −2.5", 28, WARM), -2.6, -1.95), left(T("(worked out in the note, 4.7)", 24, SOFT), .4, -1.95)); w = VGroup(left(T("check: prices in the next quarter −0.58, so π′ = −0.58 − (−0.5) = −0.08", 25, SOFT), -6.4, -2.55), left(M("\\pi=\\pi'+\\tfrac16x=-0.08+\\tfrac16\\times(-2.5)=-0.5", size=38, color=BLUE_), -6.4, -3.15)); up = left(T("the rate goes up", 28, OK), 2.4, -1.05)
        self.play(FadeIn(k), FadeIn(m9), run_time=.3); self.cue("half", show=(L[0],), pt=L[0]); self.cue("minus", show=(L[1],), pt=L[1], inputs=(L[0], k[1])); self.cue("Minus", 2, show=(L[2],), pt=L[2], inputs=(k[0], m9, L[1])); self.morph(L[2], L[3], "two"); self.morph(L[3], L[4], "three"); self.cue("rate", 2, show=(L[5][0],), pt=L[5][0], inputs=(L[4],)); self.cue("point", show=(L[5][1],), pt=L[5][1], inputs=(L[5][0],)); self.cue("up", show=(up,)); self.cue("divide", show=(r[0],), pt=r[0], inputs=(L[4],)); self.cue("note", show=(r[3],)); self.cue("prices", show=(r[1],), pt=r[1]); self.cue("gap", show=(r[2],), pt=r[2], inputs=(r[0], r[1])); self.cue("café", show=(w,), pt=w[1], inputs=(r[1], r[2])); self.cue("slump", pt=r[2])
        self.hold()

        # ---- 12. third bank ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        z = VGroup(left(T("money: −1.5, −3, −4.5, −6, …", 30, ORANGE_), -6.4, 1.5), left(M("i=n'-n=-1.5", size=46, color=OK), .6, 1.5), left(M("m=n-4i:\\quad -1.5=n-4\\times(-1.5)", "=n+6", "\\;\\Rightarrow\\; n=-7.5", size=42, color=ACCENT), -6.4, .65), left(T("6% on top of the usual 1.5%", 25, SOFT), -6.4, -.25), left(M("x=\\tfrac23\\times(-6)", "=-4", size=46, color=WARM), .6, -.25))
        t = Table([["\\text{money}", "\\text{today}", "\\text{rate}", "\\text{gap}"], ["\\text{comes back}", "-9", "+1.5", "-2.5"], ["\\text{away for good}", "-4.5", "0", "-3"], ["\\text{grows more slowly}", "-1.5", "-1.5", "-4"]], widths=[4.4, 1.9, 1.9, 1.9], row_h=.62, size=40, head_size=34); at(t, -.6, -2.05); K = t.cells
        for i in range(4): K[i][1].set_color(ORANGE_); K[i][2].set_color(OK); K[i][3].set_color(WARM)
        for i in (0, 1, 2, 3):
            for c in range(4): K[i][c].set_opacity(0)
        t.rule.set_opacity(0); self.add(t)
        self.cue("grow", show=(z[0],), pt=z[0]); self.cue("spending", show=(z[1],), pt=z[1]); self.cue("down", pt=z[1]); self.cue("four", show=(z[2][0],), pt=z[2][0], inputs=(z[1],)); self.cue("six", show=(z[2][1],), pt=z[2][1], inputs=(z[2][0],)); self.cue("spend", show=(z[2][2], z[3]), pt=z[2][2], inputs=(z[2][1],)); self.cue("two", show=(z[4][0],), pt=z[4][0], inputs=(z[3],)); self.cue("four", 2, show=(z[4][1],), pt=z[4][1], inputs=(z[4][0],))
        self.until("Three", offset=-.5); self.lit(t.rule, *K[0], *K[1], *K[2], *K[3], rt=.25); self.cue("Three", pt=VGroup(*[K[i][0] for i in (1, 2, 3)])); self.cue("up", pt=K[1][2]); self.cue("stays", pt=K[2][2]); self.cue("down", 2, pt=K[3][2])
        self.hold()

        # ---- 13. why the rate ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        w = at(T("people want 4.5% more cash", 36, ORANGE_), 0, 1.4); h1 = at(T("the bank fixes the money", 32, INK), -3.4, .3); h2 = at(T("the bank sets the rate", 32, INK), 3.4, .3); dv = Line([0, .6, 0], [0, -2.9, 0], color=SOFT, stroke_width=2)
        o1 = VGroup(at(T("as if 4.5% were taken away", 27, SOFT), -3.4, -.6), at(T("slump: 3%", 40, BAD), -3.4, -1.7)); o2 = VGroup(at(T("it hands out 4.5% more", 27, SOFT), 3.4, -.6), at(T("slump: none", 40, OK), 3.4, -1.7))
        self.cue("Say", show=(w,), pt=w); self.cue("fixed", show=(h1, dv), pt=h1); self.cue("same", show=(o1[0],), pt=o1[0], inputs=(w,)); self.cue("three", show=(o1[1],), pt=o1[1]); self.cue("sets", show=(h2,), pt=h2); self.cue("hands", show=(o2[0],), pt=o2[0]); self.cue("cafés", show=(o2[1],), pt=o2[1])
        self.hold()

        # ---- 14. payoff ----
        self.play(*self.step(14), *self.clear_but(), run_time=.5)
        C = [T(s, 32, c) for s, c in (("less money", ORANGE_), ("prices must fall", PINK), ("real rate up", ACCENT), ("less coffee", WARM))]
        for m, x in zip(C, (-5.2, -1.9, 1.8, 5.0)): at(m, x, .9)
        A = [Arrow(C[j].get_right() + RIGHT * .08, C[j + 1].get_left() + LEFT * .08, color=SOFT, buff=0, stroke_width=4, max_tip_length_to_length_ratio=.35) for j in range(3)]
        e1 = at(T("Now you can explain a slump without a move of the interest rate.", 32, INK), 0, -.7); e2 = at(T("Next: the exam question, from beginning to end.", 30, SOFT), 0, -2.0)
        self.cue("real", show=(C[2],), pt=C[2]); self.cue("Less", show=(C[0],), pt=C[0]); self.cue("fall", show=(A[0], C[1]), pt=C[1]); self.cue("wait", show=(A[1], A[2], C[3]), pt=C[3]); self.cue("alone", show=(e1,), pt=e1); self.cue("Next", show=(e2,)); self.unpoint(.2)
        self.hold(.6)


class Exam(Travel):
    """C4 (note 5; lab lesson 4 Watch screen; lecture 2.7 clip 4). Exam 2018 question 2 from beginning to end. Exam town: sigma 2, eta 1, chi 4, Z 1, mu 2
    -> W/P .5, phi .5, N = Y = C = .5. Machines +3%: output +2%, work -1%, wage +3%. Money x 2: P 10 -> 20, W 5 -> 10, W/P .5."""
    TITLE = "One exam question, from beginning to end"
    REF = "2.7 c4"
    STEPS = [
        "Puzzle: machines get 3% better. Does output rise by 3%?",
        "The exam question has three parts, and one thread.",
        "Part (a): two slopes of one plan.",
        "Remove λ: the wage that people ask for.",
        "Read it, and check it with the exam town.",
        "Part (b): the cost of one more unit.",
        "Part (c): with free prices the two sides meet.",
        "Pause: what is left in percent?",
        "Percent from normal: two constants drop out.",
        "Two more facts, and solve.",
        "The answer to the puzzle.",
        "Is money neutral?",
        "And in the short run?",
        "Now you can write the whole answer.",
    ]
    SAY = [
        "Here's a small country with free prices. New machines arrive, and every hour of work makes three percent more. Does output rise by three percent, too? This is question two of the exam. Five points out of twenty. And you already know every piece of it.",
        "Look at the three parts. Part a: which wage do households ask for? Part b: what does one more unit cost a firm? Part c: how much is produced when prices are free, and does money matter? It looks like three tasks. But it's one story, and the thread is the real wage.",
        "Part a. A household likes goods, and dislikes work. It writes down its plan: utility, plus lambda times the budget. We need only two slopes. One more basket is worth C to the power minus sigma, and it costs lambda, the value of a basket in the budget. A bit more work costs chi, times N to the power eta. And it brings the real wage, W over P, and each basket of it is worth lambda.",
        "Now remove lambda. The first line says: lambda is C to the power minus sigma. Put it into the second line. Then divide. The real wage equals chi, times N to the power eta, over C to the power minus sigma. That's the proof of part a.",
        "The exam says: interpret. On top is what more work costs you. Below is what a basket is worth to you. So the fraction is the pay that just makes up for the work. If the market paid more, you would work more. Let's test it in a small town. Chi is four, eta is one, and sigma is two. People work half of the time, and consume half a basket. On top: four times one half is two. Below: one half to the power minus two is four. So they ask for half a basket.",
        "Part b. A firm must make c units, and wants to spend as little as possible. One unit of work costs the real wage, and makes Z units. We use a Lagrangian again, and call the multiplier phi. The slope for work must be zero: the real wage, minus phi times Z. So phi is the real wage, over Z. The multiplier tells you what one more unit costs. That is real marginal cost. In our town Z is one, so it's one half.",
        "Part c. Free prices. Every firm sets its price at the markup, mew, times its cost. All firms do the same, so real marginal cost is one over mew. Put that into part b. Firms can pay a real wage of Z over mew. And households ask for the wage of part a. The two must be equal. In our town the markup is two. One over two is one half. And people ask for two over four, that is one half, too. It fits.",
        "The exam wants output in deviations from the steady state. That means: in percent from normal. Two letters in this equation will disappear on the way. Which two? Pause, and think.",
        "The answer is: the markup, and chi. They're constants. They never move, so their percentage change is zero. On the left, only productivity stays. On the right, exponents come down. N to the power eta gives eta, times the hat of N. Dividing by C to the power minus sigma is the same as multiplying by C to the power sigma. That gives sigma, times the hat of C.",
        "One equation, but we want output. Two facts help. All output is consumed, so C moves like Y. And output is Z times N, so the hat of N is the hat of Y, minus the hat of Z. Put both in. Take the minus eta times Z to the left. Now collect. One plus eta, times productivity, equals sigma plus eta, times output. Divide, and there it is: the formula for output with free prices.",
        "Back to the puzzle. Eta is one, and sigma is two. The fraction is two over three. Productivity rises by three percent, so output rises by only two percent! And the missing one percent? Work: two minus three is minus one. People work one percent less. They're richer, and take a part of the gain as free time. Check it with part a. The wage they ask for: minus one, plus two times two, is three percent. And firms can pay three percent more. It fits.",
        "One question is left. Is money neutral in the long run? Look for money in the formula. It isn't there. And no interest rate, and no price. Say the bank doubles the money, and all prices adjust. A basket costs twenty euros instead of ten. The wage is ten euros instead of five. The real wage is still one half. So nobody works more, and nobody makes more. In the long run, money is neutral.",
        "But write one more sentence. In the short run, some prices are stuck. Then output can differ from this formula, and the difference is the output gap. Marginal cost moves with the gap. And from there, the lottery of the menus leads to the Phillips curve: inflation today is beta times the inflation people expect, plus kappa times the gap. So the exam question is the first half of the whole model.",
        "So here's your answer on one sheet. Part a: the wage people ask for. Part b: what a unit costs. Part c: set them equal, take percentages, and solve. The formulas are on your formula sheet. What counts is the way, and the words. Now you can write it yourself. Next comes part three of the course: firms that must borrow to pay their workers.",
    ]

    def wage(self, size, col=ORANGE_):
        e = M("\\frac{W_t}{P_t}", "=", "\\frac{\\chi N_t^{\\eta}}{C_t^{-\\sigma}}", size=size); e[0].set_color(OK); e[2].set_color(col); return e

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=.4)
        a = at(T("free prices, new machines", 34, SOFT), 0, 1.5); b = at(T("each hour of work makes +3%", 44, BLUE_), 0, .6); c = at(T("output: +3%, too?", 48, WARM), 0, -.6); d = at(T("exam 2018, question 2: 5 of 20 points", 34, INK), 0, -2.0)
        self.cue("free", show=(a,), pt=a); self.cue("hour", show=(b,), pt=b); self.cue("output", show=(c,), pt=c); self.cue("question", show=(d,), pt=d)
        self.hold()

        # ---- 2. three parts ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        def box(head, l1, l2, col, x):
            g = VGroup(T(head, 40, col), T(l1, 27), T(l2, 27)).arrange(DOWN, buff=.24); r = RoundedRectangle(width=3.9, height=2.3, corner_radius=.16, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3).set_z_index(-1); g.move_to(r); return VGroup(r, g).move_to([x, .5, 0])
        B = [box("(a)", "households:", "which wage?", ORANGE_, -4.5), box("(b)", "firms: cost of", "one more unit?", BLUE_, 0), box("(c)", "free prices:", "output? money?", WARM, 4.5)]
        th = Line([-6.3, -1.5, 0], [6.3, -1.5, 0], color=OK, stroke_width=7); tl = at(T("the thread: the real wage W/P (pay in baskets)", 34, OK), 0, -2.2)
        self.cue("a", show=(B[0],), pt=B[0]); self.cue("b", show=(B[1],), pt=B[1]); self.cue("c", show=(B[2],), pt=B[2]); self.until("thread", offset=-.2); self.play(Create(th), run_time=.4); self.cue("real", show=(tl,), pt=tl)
        self.hold()

        # ---- 3. two slopes ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        p = at(M("U_t", "\\;+\\;", "\\lambda_t", "\\,(\\text{income}-\\text{spending})", size=48), 0, 1.45); p[2].set_color(ACCENT)
        s1 = left(M("C_t^{-\\sigma}", "-", "\\lambda_t", "=0", size=58), -2.6, .25); s2 = left(M("-\\chi N_t^{\\eta}", "+\\;", "\\lambda_t", "\\;\\;\\frac{W_t}{P_t}", "=0", size=58), -2.6, -1.25)
        s1[0].set_color(WARM); s1[2].set_color(ACCENT); s2[0].set_color(ORANGE_); s2[2].set_color(ACCENT); s2[3].set_color(OK)
        h1, h2 = left(T("one more basket", 29, SOFT), -6.5, .25), left(T("a bit more work", 29, SOFT), -6.5, -1.25)
        ft = VGroup(at(T("U: utility   C: goods   N: work   W/P: real wage", 25, SOFT), 0, -2.35), at(T("λ: worth of one basket in the budget   χ: weight of work", 25, SOFT), 0, -2.8), at(T("σ: how fast goods lose worth   η: how fast work gets tiring", 25, SOFT), 0, -3.25))
        self.cue("utility", show=(p, ft), pt=p); self.cue("basket", show=(h1,)); self.cue("C", show=(s1[0],), pt=s1[0]); self.cue("lambda", 2, show=(s1[1:],), pt=s1[2]); self.cue("work", 2, show=(h2,)); self.cue("chi", show=(s2[0],), pt=s2[0]); self.cue("real", show=(s2[1], s2[3], s2[4]), pt=s2[3]); self.cue("lambda", 3, show=(s2[2],), pt=s2[2])
        self.hold()

        # ---- 4. remove lambda ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        a1 = left(M("\\lambda_t", "=", "C_t^{-\\sigma}", size=50), -6.2, 1.1); a1[0].set_color(ACCENT); a1[2].set_color(WARM); a2 = left(M("\\chi N_t^{\\eta}", "=", "\\lambda_t", "\\frac{W_t}{P_t}", size=50), 1.2, 1.1); a2[0].set_color(ORANGE_); a2[2].set_color(ACCENT); a2[3].set_color(OK)
        b1 = at(M("\\chi N_t^{\\eta}", "=", "C_t^{-\\sigma}", "\\frac{W_t}{P_t}", size=52), 0, -.4); b1[0].set_color(ORANGE_); b1[2].set_color(WARM); b1[3].set_color(OK)
        c1 = at(M("\\frac{W_t}{P_t}", "=", "\\frac{\\chi N_t^{\\eta}}{C_t^{-\\sigma}}", size=62), 0, -2.15); c1[0].set_color(OK); lab = left(T("part (a), slide 22", 28, SOFT), 2.4, -2.15)
        n1, n2 = left(T("first line", 24, SOFT), -6.2, 1.95), left(T("second line", 24, SOFT), 1.2, 1.95)
        self.play(FadeIn(a2), FadeIn(n2), run_time=.2); self.cue("first", show=(a1, n1), pt=a1); self.morph(VGroup(a1[2], a2), b1, "Put", inputs=(a1[2], a2)); self.morph(b1, c1, "divide"); self.cue("proof", show=(lab,))
        self.hold()

        # ---- 5. read and check ----
        c5 = at(self.wage(64), 0, -2.15); c5[2][5:].set_color(WARM); self.play(*self.step(5), *self.clear_but(), FadeIn(c5), run_time=.5); self.play(c5.animate.move_to([-3.6, .75, 0]), run_time=.4); c1 = c5
        r1, r2 = left(T("what more work costs you", 30, ORANGE_), -.6, 1.2), left(T("what a basket is worth to you", 30, WARM), -.6, .35)
        tn = at(T("exam town:  χ = 4,  η = 1,  σ = 2,  N = 0.5,  C = 0.5", 30, SOFT), 0, -.75)
        k = left(M("\\frac{4\\times0.5}{0.5^{-2}}", "=", "\\frac{2}{4}", "=0.5", size=60), -4.6, -2.05); k[3].set_color(OK); kl = left(T("they ask for half a basket", 28, OK), 1.6, -2.05); pw = left(M("0.5^{-2}=\\frac{1}{0.5^2}=\\frac{1}{0.25}=4", size=40, color=WARM), 1.6, -3.05)
        self.cue("top", show=(r1,), pt=r1); self.cue("Below", show=(r2,), pt=r2); self.cue("pay", pt=c1[2]); self.cue("Chi", show=(tn,), pt=tn); self.cue("four", 2, show=(k[0], k[1]), pt=k[0]); self.cue("Below", 2, show=(pw,), pt=pw); self.cue("four", 3, show=(k[2],), pt=k[2], inputs=(k[0], pw)); self.cue("half", 5, show=(k[3], kl), pt=k[3], inputs=(k[2],))
        self.hold()

        # ---- 6. part b ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        g = left(T("make c units as cheaply as possible;  one unit of work makes Z units", 28, SOFT), -6.4, 1.75)
        l1 = left(M("\\mathcal{L}=", "\\frac{W_t}{P_t}N_t", "+", "\\varphi_t", "(c_t-Z_tN_t)", size=44), -6.4, .85); l1[1].set_color(OK); l1[3].set_color(BLUE_)
        l2 = left(M("\\frac{W_t}{P_t}", "-", "\\varphi_t", "Z_t", "=0", size=46), -6.4, -.6); l2[0].set_color(OK); l2[2].set_color(BLUE_)
        l3 = left(M("\\varphi_t", "=", "\\frac{W_t/P_t}{Z_t}", size=58), -6.4, -2.25); l3[0].set_color(BLUE_); m = left(T("φ: real marginal cost,", 30, BLUE_), -1.6, -1.95); m2 = left(T("the cost of one more unit, in baskets", 30, BLUE_), -1.6, -2.5)
        e = left(M("\\text{exam town: }", "\\frac{0.5}{1}=0.5", size=42), 1.6, -.6); e[0].set_color(SOFT); e[1].set_color(BLUE_)
        self.cue("firm", show=(g,), pt=g); self.cue("Lagrangian", show=(l1,), pt=l1); self.cue("phi", pt=l1[3]); self.cue("slope", show=(l2,), pt=l2); self.morph(l2, l3, "So"); self.cue("costs", 2, show=(m, m2), pt=VGroup(m, m2)); self.cue("town", show=(e[0],)); self.cue("half", show=(e[1],), pt=e[1])
        self.hold()

        # ---- 7. both sides ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        q0 = left(T("price = μ × cost, the same for all firms", 29, SOFT), -6.4, 1.6); q1 = left(M("\\varphi_t", "=", "\\frac1\\mu", size=42), 1.8, 1.65); q1[0].set_color(BLUE_)
        fb = left(M("\\varphi_t=\\frac{W_t/P_t}{Z_t}", size=38, color=SOFT), 4.3, 1.65)
        f = at(M("\\frac{W_t}{P_t}", "=", "\\frac{Z_t}{\\mu}", size=50), -4.2, -.2); f[0].set_color(OK); f[2].set_color(BLUE_); w = at(self.wage(50), 4.0, -.2)
        fl, wl = at(T("firms can pay (b)", 27, BLUE_), -4.2, .75), at(T("households ask for (a)", 27, ORANGE_), 4.0, .75)
        z = at(M("\\frac{Z_t}{\\mu}", "=", "\\frac{\\chi N_t^{\\eta}}{C_t^{-\\sigma}}", size=60), 0, -1.6); z[0].set_color(BLUE_); z[2].set_color(ORANGE_); ck = at(M("\\text{exam town, }\\mu=2:\\quad", "\\tfrac12", "=", "\\tfrac24", "=\\tfrac12", size=42), 0, -2.95); ck[0].set_color(SOFT)
        self.cue("price", show=(q0,), pt=q0); self.cue("marginal", show=(q1,), pt=q1); self.cue("Put", show=(fb,), pt=fb); self.cue("pay", show=(fl, f), pt=f, inputs=(q1, fb)); self.cue("ask", show=(wl, w), pt=w); self.until("equal", offset=-.3); self.unpoint(.1); self.play(TransformFromCopy(f[2], z[0]), TransformFromCopy(w[2], z[2]), FadeIn(z[1]), run_time=.6); self.point(z); self.cue("two", 2, show=(ck[0],)); self.cue("half", show=(ck[1],), pt=ck[1]); self.cue("four", show=(ck[2:4],), pt=ck[3]); self.cue("half", 2, show=(ck[4],), pt=ck[4], inputs=(ck[3],))
        self.hold()

        # ---- 8. pause ----
        self.play(*self.step(8), *self.clear_but(z), run_time=.5); self.play(z.animate.scale(1.15).move_to([0, .7, 0]), run_time=.4)
        h = at(T("in percent from normal", 34, SOFT), 0, -1.1); qq = at(T("Which two letters will disappear?", 38, WARM), 0, -2.1)
        self.cue("percent", show=(h,), pt=h); self.cue("letters", show=(qq,), pt=z); self.cue("two", 2, pt=qq); self.until("think", offset=.35); self.unpoint(.15); self.countdown(3, RIGHT * 5.4 + DOWN * 2.3)
        self.hold()

        # ---- 9. hats ----
        self.play(*self.step(9), *self.clear_but(z), run_time=.5); self.play(z.animate.scale(.9).move_to([0, 1.1, 0]), run_time=.4)
        mu = z[0][-1]; ch = z[2][0]
        hz = at(M("\\hat z_t", "=", "\\eta\\,\\hat n_t^f", "+", "\\sigma\\,\\hat c_t^f", size=66), 0, -1.0); hz[0].set_color(BLUE_); hz[2].set_color(ORANGE_); hz[4].set_color(WARM)
        cs = left(T("constants: no change", 28, BAD), 2.6, 1.1); ru = at(M("\\text{dividing by }C^{-\\sigma}\\;=\\;\\text{multiplying by }C^{\\sigma}", size=36, color=SOFT), 0, -2.1); fs = at(T("hat: percent from normal     f: free prices", 26, SOFT), 0, -3.0)
        self.cue("markup", pt=mu); self.cue("chi", pt=ch); self.cue("constants", show=(cs,), pt=cs, inputs=(mu, ch)); self.play(mu.animate.set_opacity(.25), ch.animate.set_opacity(.25), run_time=.3); self.until("productivity", offset=-.3); self.unpoint(.1); self.play(TransformFromCopy(z[0], hz[0]), FadeIn(hz[1]), FadeIn(fs), run_time=.5); self.point(hz[0]); self.until("gives", offset=-.3); self.unpoint(.1); self.play(TransformFromCopy(z[2], hz[2]), run_time=.5); self.point(hz[2])
        self.cue("Dividing", show=(ru,), pt=ru); self.until("gives", 2, offset=-.3); self.unpoint(.1); self.play(TransformFromCopy(z[2], hz[4]), FadeIn(hz[3]), run_time=.5); self.point(hz[4], inputs=(ru,))
        self.hold()

        # ---- 10. solve ----
        self.play(*self.step(10), *self.clear_but(hz), run_time=.5); self.play(hz.animate.scale(.78).move_to([-2.0, 1.5, 0]), run_time=.4)
        g1 = at(M("\\hat c_t^f=\\hat y_t^f", size=40, color=SOFT), 4.9, 1.35); g2 = at(M("\\hat n_t^f=\\hat y_t^f-\\hat z_t", size=40, color=SOFT), 4.9, .3); gl = [at(T(s, 23, SOFT), 4.9, y) for s, y in (("made = consumed", 2.0), ("from Y = Z × N", -.35))]
        o1 = at(M("\\hat z_t", "=", "\\eta(\\hat y_t^f-\\hat z_t)", "+", "\\sigma\\,\\hat y_t^f", size=48), -2.0, .68); o1b = at(M("\\hat z_t+\\eta\\hat z_t", "=", "\\eta\\hat y_t^f", "+", "\\sigma\\,\\hat y_t^f", size=48), -2.0, -.12); o1b[0].set_color(BLUE_); o2 = at(M("(1+\\eta)", "\\hat z_t", "=", "(\\sigma+\\eta)", "\\,\\hat y_t^f", size=48), -2.0, -.92); o3 = at(M("\\hat y_t^f", "=", "\\frac{1+\\eta}{\\sigma+\\eta}", "\\,\\hat z_t", size=62), -2.0, -2.3)
        o1[0].set_color(BLUE_); o2[1].set_color(BLUE_); o2[4].set_color(OK); o3[0].set_color(OK); o3[3].set_color(BLUE_); nn = left(T("output with free prices,", 28, OK), 2.2, -2.0); nn2 = left(T("slide 27", 28, SOFT), 2.2, -2.5)
        self.cue("consumed", show=(g1, gl[0]), pt=g1); self.cue("times", show=(g2, gl[1]), pt=g2); self.morph(hz, o1, "Put", inputs=(g1, g2)); self.morph(o1, o1b, "Take"); self.morph(o1b, o2, "One", 2); self.morph(o2, o3, "Divide"); self.cue("formula", show=(nn, nn2))
        self.hold()

        # ---- 11. answer ----
        oo = M("\\hat y_t^f", "=", "\\frac{1+\\eta}{\\sigma+\\eta}", "\\,\\hat z_t", size=68).move_to(o3); oo[0].set_color(OK); oo[3].set_color(BLUE_); self.play(*self.step(11), *self.clear_but(), FadeIn(oo), run_time=.5); o3 = oo; self.play(o3.animate.scale(.85).move_to([-4.3, 1.2, 0]), run_time=.4)
        kk = left(T("η = 1,  σ = 2,  productivity +3%", 30, SOFT), -.9, 1.5); v1 = left(M("\\tfrac{1+1}{2+1}=\\tfrac23", size=44), -.9, .7); v2 = left(M("\\hat y=\\tfrac23\\times3", "=2", size=50, color=OK), 2.6, .7)
        u2 = left(M("\\hat n=\\hat y-\\hat z=2-3", "=-1", size=50, color=ORANGE_), -6.3, -.45); u3 = left(T("1% less work: more free time", 30, ORANGE_), .7, -.45)
        x1 = left(T("households ask for:", 28, SOFT), -6.3, -1.7); x2 = left(M("\\eta\\hat n+\\sigma\\hat c=-1+2\\times2", "=3", size=46, color=ORANGE_), -2.4, -1.7); y1 = left(T("firms can pay:", 28, SOFT), -6.3, -2.7); y2 = left(M("\\hat z", "=3", size=46, color=BLUE_), -2.4, -2.7)
        self.cue("Eta", show=(kk,), pt=kk); self.cue("fraction", show=(v1,), pt=v1, inputs=(o3[2], kk)); self.cue("output", show=(v2[0],), pt=v2[0], inputs=(v1, kk)); self.cue("two", 3, show=(v2[1],), pt=v2[1], inputs=(v2[0],)); self.cue("Work", show=(u2[0],), pt=u2[0], inputs=(v2[1],)); self.cue("minus", 2, show=(u2[1],), pt=u2[1], inputs=(u2[0],)); self.cue("less", show=(u3,), pt=u3); self.cue("ask", show=(x1,)); self.cue("minus", 3, show=(x2[0],), pt=x2[0], inputs=(u2[1], v2[1])); self.cue("three", 4, show=(x2[1],), pt=x2[1], inputs=(x2[0],)); self.cue("firms", show=(y1, y2), pt=y2[1]); self.cue("fits", pt=y2[1], inputs=(x2[1],))
        self.hold()

        # ---- 12. neutral ----
        self.play(*self.step(12), *self.clear_but(o3), run_time=.5); self.play(o3.animate.move_to([-3.6, 1.25, 0]), run_time=.4)
        no = [left(T(s, 30, SOFT), 1.2, y) for s, y in (("money", 1.8), ("interest rate", 1.2), ("prices", .6))]; cr = [Line(q.get_left() + LEFT * .08, q.get_right() + RIGHT * .08, color=BAD, stroke_width=5) for q in no]
        t = Table([["\\text{money}", "\\text{basket}", "\\text{wage}", "\\text{real wage}"], ["\\times1", "10", "5", "0.5"], ["\\times2", "20", "10", "0.5"]], widths=[2.0, 2.4, 2.4, 2.6], row_h=.72, size=46, head_size=36); at(t, 0, -.95); K = t.cells; self.rows(t, 1, 2); un = at(T("basket and wage in euros; real wage in baskets", 24, SOFT), 0, -2.25); nt = at(T("long run: money is neutral", 38, WARM), 0, -2.95)
        self.cue("formula", pt=o3); self.cue("there", show=(no[0], cr[0]), pt=no[0]); self.cue("interest", show=(no[1], cr[1]), pt=no[1]); self.cue("price", show=(no[2], cr[2]), pt=no[2])
        self.until("doubles", offset=-.3); self.play(FadeIn(t.rule), *[FadeIn(q) for q in K[0]], FadeIn(un), run_time=.2); self.add(t); self.lit(*K[1]); self.lit(K[2][0]); self.point(K[2][0]); self.until("twenty", offset=-.1); self.lit(K[2][1]); self.point(K[2][1], inputs=(K[1][1],)); self.until("wage", offset=-.1); self.lit(K[2][2]); self.point(K[2][2], inputs=(K[1][2],)); self.until("real", offset=-.1); self.lit(K[2][3]); self.point(K[2][3], inputs=(K[2][1], K[2][2])); self.cue("neutral", 2, show=(nt,), pt=nt)
        self.hold()

        # ---- 13. short run ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        j0 = at(T("short run: some prices are stuck", 36, WARM), 0, 1.5); j1 = at(M("x_t", "=", "\\hat y_t", "-", "\\hat y_t^f", size=54), -3.4, .3); j1[0].set_color(WARM); j1[4].set_color(OK); jl = at(T("the output gap", 27, SOFT), -3.4, -.4); j2 = at(M("\\hat\\varphi_t", "=", "(\\sigma+\\eta)", "x_t", size=54), 3.4, .3); j2[0].set_color(BLUE_); j2[3].set_color(WARM); jm = at(T("marginal cost follows the gap", 27, SOFT), 3.4, -.4)
        j3 = at(M("\\pi_t", "=", "\\beta E_t\\pi_{t+1}", "+", "\\kappa\\,x_t", size=58), 0, -1.7); j3[4].set_color(WARM); jn = at(T("the Phillips curve", 27, SOFT), 0, -2.35); jo = VGroup(at(T("π: inflation   E: what people expect   β: weight of the next quarter", 25, SOFT), 0, -2.85), at(T("κ: how strongly inflation answers the gap", 25, SOFT), 0, -3.25))
        self.cue("stuck", show=(j0,), pt=j0); self.cue("differ", show=(j1,), pt=j1); self.cue("gap", show=(jl,), pt=j1[0]); self.cue("Marginal", show=(j2, jm), pt=j2, inputs=(j1[0],)); self.cue("lottery", show=(j3, jn), pt=j3, inputs=(j2,)); self.cue("inflation", show=(jo,), pt=j3[0]); self.cue("beta", pt=j3[2]); self.cue("kappa", pt=j3[4])
        self.hold()

        # ---- 14. payoff ----
        self.play(*self.step(14), *self.clear_but(), run_time=.5)
        A = [at(T(s, 32, c), x, 1.55) for s, c, x in (("(a) wage asked", ORANGE_, -4.6), ("(b) cost of a unit", BLUE_, 0), ("(c) both meet", WARM, 4.6))]
        F = [at(self.wage(44), -4.6, .45), at(M("\\varphi_t=\\frac{W_t/P_t}{Z_t}", size=44, color=BLUE_), 0, .45), at(M("\\frac{Z_t}{\\mu}=\\frac{\\chi N_t^{\\eta}}{C_t^{-\\sigma}}", size=44, color=WARM), 4.6, .45)]
        G = at(M("\\hat y_t^f=\\frac{1+\\eta}{\\sigma+\\eta}\\,\\hat z_t", size=48, color=OK), 4.6, -.9); e1 = at(T("Now you can write the whole answer, with a reason for every line.", 31), 0, -2.05); e2 = at(T("Next: part 3, firms that borrow to pay their workers.", 28, SOFT), 0, -2.85)
        self.cue("a", show=(A[0], F[0]), pt=F[0]); self.cue("b", show=(A[1], F[1]), pt=F[1]); self.cue("c", show=(A[2], F[2]), pt=F[2]); self.cue("solve", show=(G,), pt=G, inputs=(F[2],)); self.cue("Now", show=(e1,), pt=e1); self.cue("Next", show=(e2,)); self.unpoint(.2)
        self.hold(.6)
