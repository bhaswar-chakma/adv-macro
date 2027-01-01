"""Clips for topic 3.2 A rate rise with two roads. Kit: manim/kit.py (rules: _manim-rules.md). Render: see manim/t23.py.
C1 TwoRoads -> site/media/t32-two-roads.mp4"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t21 import at, left, BLUE_, ORANGE_  # noqa: E402
from t27 import Travel  # noqa: E402

RED_, YEL_ = "#ff6b6b", "#ffd43b"


class TwoRoads(Travel):
    """C1 (note 2; lab lesson 1 Watch screen; lecture 3.2 clip 1). Twins, sigma = eta = 1, k 1/12, rule 1.5. Rate +3, one quarter: gap -3, cost -6 / -3, pi -.5 / -.25.
    v 3.75: (R, x, pi) 3, -3, -.5 / 3.33, -3.33, -.28. Price of one point 6 / 12. rho 1/2, v 2.5: 1, -3, -1 / 1.18, -3.24, -.88. rho 3/4, v 2.25: -.75, -3, -2 / -.9, -2.7, -2.1."""
    TITLE = "A rate rise with two roads"
    REF = "3.2 c1"
    STEPS = [
        "Puzzle: one surprise, two towns. Where does it work better?",
        "The two models differ in one single term.",
        "First the same rate in both: 3 points, for one quarter.",
        "Same slump, but inflation falls only half as much.",
        "Pause: what do the loans cancel?",
        "Open the cost: which part of the demand road survives?",
        "For any town: the loans cancel the part with the baskets.",
        "Now the bank follows its rule. Does 3 still fit?",
        "Solve it: a higher rate, a deeper slump, less to show for it.",
        "The price of one point less inflation.",
        "A surprise that fades slowly: the impulse responses.",
        "Strict for very long: the rate falls, and the loans get cheap.",
        "Now you can compare the two roads.",
    ]
    SAY = [
        "These two towns are twins. Same people, same machines, same sticky prices, same strict central bank. There's just one difference. In cash town, the cafés pay their wages out of today's sales. In loan town, they borrow the wages from a bank. One morning, the central bank surprises everybody with a higher rate. Where does inflation fall more? And where is the slump deeper?",
        "Here's the model, for one quarter of surprise. Tomorrow, all is normal again. Households: the output gap is minus the rate. That's the same in both towns. Firms: in cash town, inflation is one sixth of the gap. In loan town, there's one more term: plus one twelfth of the rate. Those are the dearer loans. And the bank follows the same rule in both. So every difference comes from this one term.",
        "Let's forget the rule for a moment, and fix the rate. It's three points above normal, in both towns. Households look at the rate, and wait with their shopping. So the gap is minus three percent. In both towns, because no household borrows wages.",
        "Now the firms. In cash town, inflation is one sixth of minus three. That's minus zero point five. In loan town, the gap gives the same minus zero point five. Call it the demand road: people buy less. But the loans add one twelfth of three, plus zero point two five. Call it the cost road. Together, that's minus zero point two five. So inflation still falls. But only half as much.",
        "Exactly half. Is that an accident? Inflation follows the cost of a cup. In cash town, the cost falls by six percent. In loan town, the loans add three, and it falls by three. Now, the six has two parts. People eat less, and people work less. The question is: which part do the loans cancel? Pause, and think.",
        "Open the cost. People eat three percent less. So a basket is worth more to them, and they ask for three percent less pay. They also work three percent less. So an hour is easier, and they ask for another three percent less. And the loans are three percent dearer. Now look. The loans cancel the baskets. What's left is less work.",
        "Is it always the baskets? Raise the rate by R. People buy R over sigma percent less. Sigma says how fast a basket loses its worth. In the wage, each percent counts sigma times. So sigma cancels: it's always minus R. And the loans are always plus R. They cancel. What's left is the work: minus eta over sigma, times R. Eta says how fast work gets harder. In our town, both are one. Minus one, times three: minus three. So after a short surprise, the loans can never win.",
        "But the bank isn't asleep. Its rule says: one point five times inflation, plus the surprise. Say, the surprise is three point seven five. In cash town, inflation is minus zero point five. So the rate is three. It fits. But in loan town, inflation is only minus zero point two five. And then the rule asks for three point three eight. Not three! Inflation has fallen less, so the bank stays stricter.",
        "So let's solve it. In loan town, the cost is minus the rate, so inflation is minus one twelfth of it. Put that into the rule. One point five times one twelfth is one eighth. So nine eighths of the rate is three point seven five. The rate is three point three three. The gap is minus three point three three. And inflation is minus zero point two eight. So loan town has the higher rate, and the deeper slump. And inflation falls less.",
        "So what does one point less inflation cost? Go back to the same rate of three in both towns. The gap was minus three in both. Inflation was minus zero point five in cash town, and minus zero point two five in loan town. Now divide the gap by inflation. Cash town: three over zero point five is six. Loan town: three over zero point two five is twelve. That's twice as much. Slide twenty says the same about the best possible policy: to get the same reduction in inflation, the output gap must fall more.",
        "Now a surprise that lasts. The bank is stricter by two point five, and each quarter, half of it is left. In cash town, the rate goes up by one, and inflation falls by one. In loan town, the rate goes up by one point one eight, and inflation falls by zero point eight eight. The note solves it, line by line. Here, just check the bank's rule. It fits in both towns. Then everything halves, quarter by quarter, in both towns. The same pattern. But the towns are close now. Because the rate moves only a little, and so do the loans.",
        "And if the bank stays strict for very long? Say, the surprise is two point two five, and three quarters of it are left each quarter. Then people expect falling prices, and the bank's rate goes down. In cash town to minus zero point seven five. In loan town to minus zero point nine. It's still strict, because the real rate is high. But firms pay the bank's rate. So now, their loans are cheap. And inflation falls more in loan town: two point one, against two. The bank's rule fits again, in both towns.",
        "So here's the answer. After a short surprise, inflation falls more in cash town, and the slump is deeper in loan town. The demand road is stronger, but the cost road takes a part of it back. And the cost road always follows the bank's rate: dear loans push prices up, cheap loans pull them down. Next: can the cost road ever win? That would explain the price puzzle.",
    ]

    def town(self, name, col, loan, x, y=0.3):
        """A little café with its name; loan town gets a bank beside it."""
        b = Rectangle(width=1.7, height=1.1, color=col, fill_color=col, fill_opacity=.25, stroke_width=4); r = Polygon([-1.0, .55, 0], [1.0, .55, 0], [0, 1.15, 0], color=col, fill_color=col, fill_opacity=.9, stroke_width=0); d = Rectangle(width=.36, height=.6, color=col, fill_color=col, fill_opacity=.9, stroke_width=0).shift(DOWN * .25)
        g = VGroup(b, r, d); g.move_to([x, y, 0]); return VGroup(g, T(name, 34, col).next_to(g, DOWN, buff=.2), T(loan, 27, SOFT).next_to(g, DOWN, buff=.75))

    def bars(self, rows, x0, u, ys, h=.6, tx=None):
        out = []
        for (w, v, c, s), y in zip(rows, ys):
            b = Rectangle(width=max(u * abs(v), .01), height=h, fill_color=c, fill_opacity=.9, stroke_width=0).move_to([x0 + u * v / 2, y, 0]).set_z_index(-1)
            n = M(s, size=46, color=c).next_to(b, LEFT if v < 0 else RIGHT, buff=.2); out.append((left(T(w, 29, SOFT), tx if tx is not None else 2.2, y), b, n))
        return out

    def construct(self):
        C, L = BLUE_, RED_
        self.begin()
        # ---- 1. puzzle ----
        ca, lo = self.town("cash town", C, "wages from today's sales", -3.7), self.town("loan town", L, "wages from a loan", 3.7)
        up = at(T("the same surprise: rate ↑", 32, WARM), 0, 1.95); q1 = at(T("Where does inflation fall more?", 32, WARM), 0, -2.3); q2 = at(T("Where is the slump deeper?", 32, WARM), 0, -3.0)
        self.play(*self.step(1), FadeIn(ca[0]), FadeIn(lo[0]), run_time=.4)
        self.cue("cash", show=(ca[1], ca[2]), pt=ca[1]); self.cue("loan", show=(lo[1], lo[2]), pt=lo[1]); self.cue("surprises", show=(up,), pt=up); self.cue("inflation", show=(q1,), pt=q1); self.cue("slump", show=(q2,), pt=q2)
        self.hold()

        # ---- 2. one term ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        hd = [at(T("cash town", 30, C), -1.0, 1.9), at(T("loan town", 30, L), 4.2, 1.9)]; ys = (1.0, -.15, -1.3); nm = [left(T(s, 29, SOFT), -6.6, y) for s, y in zip(("households", "firms", "the bank"), ys)]
        a2 = [at(M("x", "=", "-", "\\hat R", size=52), x, ys[0]) for x in (-1.0, 4.2)]; f2 = at(M("\\pi", "=", "\\tfrac16", "x", size=52), -1.0, ys[1]); g2 = at(M("\\pi", "=", "\\tfrac16", "x", "+", "\\tfrac1{12}\\hat R", size=52), 4.2, ys[1]); b2 = [at(M("\\hat R", "=", "1.5", "\\,\\pi", "+", "v", size=52), x, ys[2]) for x in (-1.0, 4.2)]
        g2[5].set_color(L); k2 = VGroup(T("x: output gap   π: inflation   R: the bank's rate   v: the surprise", 26, SOFT), T("σ = η = 1, k = 1/12, so κ = k(σ + η) = 1/6", 26, SOFT), T("one quarter; nothing is expected for tomorrow", 26, SOFT)).arrange(DOWN, buff=.12); at(k2, 0, -2.75)
        self.cue("quarter", show=(*hd, k2)); self.cue("Households", show=(nm[0],)); self.cue("gap", show=a2, pt=a2[0]); self.cue("same", pt=a2[1]); self.cue("Firms", show=(nm[1],)); self.cue("inflation", show=(f2,), pt=f2); self.cue("loan", show=(g2[:4],), pt=g2[:4]); self.cue("plus", show=(g2[4:],), pt=g2[5]); self.cue("rule", show=(nm[2], *b2), pt=b2[0]); self.cue("one", 5, pt=g2[5])
        self.hold()

        # ---- 3. same rate ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        r3 = at(M("\\hat R", "=", "+3", size=64), 0, 1.5); r3.set_color(WARM); n3 = at(T("one quarter, both towns", 28, SOFT), 0, .8)
        c3 = [at(T("cash town", 32, C), -3.6, -.2), at(T("loan town", 32, L), 3.6, -.2)]; e3 = [at(M("x", "=", "-\\hat R", "=", "-3", size=60), x, -1.1) for x in (-3.6, 3.6)]; w3 = at(T("people look at the rate, not at the cafés' loans", 29, SOFT), 0, -2.4)
        self.cue("three", show=(r3,), pt=r3); self.cue("both", show=(n3, *c3)); self.cue("gap", show=(e3[0],), pt=e3[0], inputs=(r3[2],)); self.cue("both", 2, show=(e3[1],), pt=e3[1], inputs=(r3[2],)); self.cue("household", show=(w3,), pt=w3)
        self.hold()

        # ---- 4. inflation ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        i4 = at(M("\\hat R=3", ",\\quad", "x=-3", size=46, color=SOFT), 0, 1.85); h4 = [left(T("cash town", 32, C), -6.5, .8), left(T("loan town", 32, L), -6.5, -.7)]
        m4 = left(M("\\pi", "=", "\\tfrac16\\times(-3)", "=", "-0.5", size=52), -3.6, .8); l4 = left(M("\\pi", "=", "-0.5", "+", "\\tfrac1{12}\\times3", "=", "-0.5+0.25", "=", "-0.25", size=52), -3.6, -.7); m4[4].set_color(C); l4[4].set_color(L); l4[8].set_color(L); z4 = at(T("only half", 36, WARM), 0, -2.5); dr = at(T("demand road", 26, ORANGE_), l4[2].get_center()[0] - .35, -1.55); cr = at(T("cost road", 26, L), l4[4].get_center()[0] + .15, -1.55)
        self.cue("cash", show=(i4, h4[0])); self.cue("sixth", show=(m4[:3],), pt=m4[2], inputs=(i4[2],)); self.cue("zero", show=(m4[3:],), pt=m4[4], inputs=(m4[2],)); self.cue("loan", show=(h4[1],)); self.cue("same", show=(l4[:3],), pt=l4[2], inputs=(m4[4],)); self.cue("demand", show=(dr,), pt=dr); self.cue("twelfth", show=(l4[3:5],), pt=l4[4], inputs=(i4[0],)); self.cue("cost", show=(cr,), pt=cr); self.cue("Together", show=(l4[5:7],), pt=l4[6], inputs=(l4[2], l4[4])); self.cue("minus", 4, show=(l4[7:],), pt=l4[8], inputs=(l4[6],)); self.cue("half", show=(z4,), pt=z4, inputs=(m4[4], l4[8]))
        self.hold()

        # ---- 5. pause ----
        r5 = at(VGroup(T("inflation:", 32, SOFT), M("-0.5", size=54, color=C), T("in cash town,", 32, C), M("-0.25", size=54, color=L), T("in loan town", 32, L)).arrange(RIGHT, buff=.3), 0, 1.75)
        self.play(*self.step(5), *self.clear_but(), FadeIn(r5), run_time=.5)
        o5 = at(M("\\pi", "=", "\\tfrac1{12}\\times\\text{cost}", size=54), 0, 1.75); c5 = left(T("cash town: cost", 32, C), -5.6, .6); cv = left(M("-6", size=58, color=C), -.8, .6); cw = left(M("\\tfrac1{12}\\times(-6)=-0.5", size=40, color=SOFT), 3.2, .6); d5 = left(T("loan town: cost", 32, L), -5.6, -.5); dv = left(M("-6+3", "=", "-3", size=58), -.8, -.5); dv[2].set_color(L); dw = left(M("\\tfrac1{12}\\times(-3)=-0.25", size=40, color=SOFT), 3.2, -.5)
        p5 = [at(T("−6: people eat less", 32, ORANGE_), -3.2, -1.7), at(T("and people work less", 32, YEL_), 2.6, -1.7)]
        self.until("follows", offset=-.4); self.play(FadeOut(r5), run_time=.3); self.cue("follows", show=(o5,), pt=o5); self.cue("cash", show=(c5,)); self.cue("six", show=(cv, cw), pt=cv); self.cue("loan", show=(d5,)); self.cue("three", show=(dv[:1],), pt=dv[0], inputs=(cv,)); self.cue("three", 2, show=(dv[1:], dw), pt=dv[2], inputs=(dv[0],)); self.cue("six", 2, pt=cv); self.cue("eat", show=(p5[0],), pt=p5[0]); self.cue("work", show=(p5[1],), pt=p5[1]); self.hold(-.3); self.unpoint(.1); self.countdown(3, [0, -2.85, 0])

        # ---- 6. open the cost ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        x0, u = 1.6, .95; B6 = self.bars([("fewer baskets", -3, ORANGE_, "-3"), ("less work", -3, YEL_, "-3"), ("loans", 3, L, "+3"), ("cost, loan town", -3, INK, "-3")], x0, u, (1.45, .45, -.55, -1.9), tx=-6.6); ax = Line([x0, 1.9, 0], [x0, -2.35, 0], color=SOFT, stroke_width=3); n6 = at(T("in % from normal; σ = η = 1, so 1 × (−3) each", 26, SOFT), 0, -2.95)
        self.add(ax)
        self.cue("eat", show=(B6[0][0], n6), pt=B6[0][0]); self.cue("pay", show=(B6[0][1], B6[0][2]), pt=B6[0][2]); self.cue("work", show=(B6[1][0],), pt=B6[1][0]); self.cue("another", show=(B6[1][1], B6[1][2]), pt=B6[1][2]); self.cue("loans", show=B6[2], pt=B6[2][2]); self.until("cancel", offset=-.1); self.unpoint(.1)
        s6 = VGroup(Line([x0 - u * 3, 1.45, 0], [x0, 1.45, 0], color=INK, stroke_width=7), Line([x0, -.55, 0], [x0 + u * 3, -.55, 0], color=INK, stroke_width=7)); self.play(Create(s6), B6[0][1].animate.set_opacity(.3), B6[2][1].animate.set_opacity(.3), run_time=.6); self.cue("left", show=B6[3], pt=B6[3][2], inputs=(B6[1][2],))
        self.hold()

        # ---- 7. any town ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        a7 = left(M("x", "=", "-\\tfrac1\\sigma\\hat R", size=52), -6.4, 1.6); t7 = [left(T("people buy less, and work less", 27, SOFT), -3.4, 1.6), left(T("σ: how fast a basket loses its worth", 26, SOFT), -6.4, -3.1), left(T("η: how fast work gets harder", 26, SOFT), .6, -3.1)]
        b7 = left(M("\\sigma x", "=", "-\\sigma\\tfrac1\\sigma\\hat R", "=", "-\\hat R", size=52), -6.4, .5); b7[4].set_color(ORANGE_); n7 = left(T("fewer baskets", 27, ORANGE_), -1.4, .5)
        c7 = at(M("\\text{cost}", "=", "-\\hat R", "-\\tfrac\\eta\\sigma\\hat R", "+\\hat R", size=58), -.6, -.85); c7[2].set_color(ORANGE_); c7[3].set_color(YEL_); c7[4].set_color(L); d7 = at(M("\\text{cost}", "=", "-\\tfrac\\eta\\sigma\\hat R", size=62), -2.6, -2.1); d7[2].set_color(YEL_); e7 = left(M("=", "-\\tfrac11\\times3", "=", "-3", size=50), .4, -2.1)
        self.cue("Raise", show=(a7[:2],)); self.cue("less", show=(a7[2], t7[0]), pt=a7[2]); self.cue("Sigma", 2, show=(t7[1],), pt=t7[1]); self.cue("counts", show=(b7[:3],), pt=b7[2], inputs=(a7[2],)); self.cue("cancels", show=(b7[3:], n7), pt=b7[4], inputs=(b7[2],)); self.cue("minus", show=(c7[:3],), pt=c7[2], inputs=(b7[4],)); self.cue("plus", show=(c7[3:],), pt=c7[4]); self.until("cancel", offset=-.1); self.unpoint(.1)
        s7 = VGroup(*[Line(c7[j].get_corner(DL), c7[j].get_corner(UR), color=INK, stroke_width=5) for j in (2, 4)]); self.play(Create(s7), run_time=.4); self.until("left", offset=-.1); self.play(TransformFromCopy(c7[3], d7[2]), FadeIn(d7[:2]), run_time=.6); self.point(d7[2]); self.cue("Eta", 2, show=(t7[2],), pt=t7[2]); self.cue("One", 2, show=(e7[:2],), pt=e7[1], inputs=(d7[2],)); self.cue("three", 2, show=(e7[2:],), pt=e7[3], inputs=(e7[1],)); self.cue("never", pt=d7)
        self.hold()

        # ---- 8. the rule ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        r8 = at(M("\\hat R", "=", "1.5", "\\,\\pi", "+", "3.75", size=60), 0, 1.6); r8[0].set_color(WARM); h8 = [left(T("cash town", 32, C), -6.5, .2), left(T("loan town", 32, L), -6.5, -1.1)]
        p8 = [left(M("\\pi=-0.5", size=46, color=C), -3.9, .2), left(M("\\pi=-0.25", size=46, color=L), -3.9, -1.1)]; c8 = left(M("1.5\\times(-0.5)+3.75", "=", "3", size=50), -.9, .2); l8 = left(M("1.5\\times(-0.25)+3.75", "=", "3.38", size=50), -.9, -1.1); c8[2].set_color(OK); l8[2].set_color(BAD); k8 = [left(T("fits", 30, OK), 4.9, .2), left(T("not 3!", 30, BAD), 5.4, -1.1)]; w8 = at(T("inflation falls less, so the bank stays stricter", 31, WARM), 0, -2.5)
        self.cue("rule", show=(r8[:4],), pt=r8[:4]); self.cue("three", show=(r8[4:],), pt=r8[5]); self.cue("cash", show=(h8[0],)); self.cue("minus", show=(p8[0],), pt=p8[0]); self.cue("rate", show=(c8,), pt=c8[2], inputs=(p8[0], r8[5])); self.cue("fits", show=(k8[0],)); self.cue("loan", show=(h8[1],)); self.cue("minus", 2, show=(p8[1],), pt=p8[1]); self.cue("asks", show=(l8,), pt=l8[2], inputs=(p8[1], r8[5])); self.cue("Not", show=(k8[1],), pt=k8[1]); self.cue("less", show=(w8,), pt=w8)
        self.hold()

        # ---- 9. solve ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        a9 = [left(M("\\pi", "=", "-\\tfrac1{12}\\hat R", size=48), -6.6, 1.6), left(M("\\hat R", "=", "1.5", "\\times\\big(-\\tfrac1{12}\\hat R\\big)", "+3.75", size=48), -6.6, .6), left(M("\\hat R", "=", "-\\tfrac18\\hat R", "+3.75", size=48), -6.6, -.45), left(M("\\tfrac98\\hat R", "=", "3.75", size=48), -6.6, -1.5), left(M("\\hat R", "=", "3.75\\times\\tfrac89", "=", "3.33", size=48), -6.6, -2.55)]; a9[4][4].set_color(WARM); u9 = left(VGroup(M("\\text{cost}=-\\hat R", size=38, color=SOFT), T("in loan town", 26, L)).arrange(RIGHT, buff=.3), -3.6, 1.6)
        tb = [[at(T(s, 28, c), x, 1.5) for s, c, x in (("cash", C, 4.1), ("loan", L, 5.9))]] + [[left(T(w, 28, SOFT), 1.1, y), at(M(p, size=46, color=C), 4.1, y), at(M(q, size=46, color=L), 5.9, y)] for w, p, q, y in (("rate", "3", "3.33", .6), ("gap", "-3", "-3.33", -.4), ("inflation", "-0.5", "-0.28", -1.4))]
        n9 = left(M("-\\tfrac1{12}\\times3.33=-0.28", size=38, color=SOFT), 2.1, -2.3)
        self.cue("loan", show=(a9[0], u9), pt=a9[0]); self.until("Put", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(a9[0], a9[1]), run_time=.6); self.cue("eighth", show=(a9[2],), pt=a9[2][2], inputs=(a9[1][2], a9[1][3])); self.cue("nine", show=(a9[3],), pt=a9[3], inputs=(a9[2][2],)); self.cue("rate", 3, show=(a9[4],), pt=a9[4][4], inputs=(a9[3],)); self.play(*[FadeIn(m) for m in (*tb[0], tb[1][0], tb[1][1], tb[1][2])], run_time=.2); self.cue("gap", show=tb[2], pt=tb[2][2], inputs=(a9[4][4],)); self.cue("inflation", 2, show=(*tb[3], n9), pt=tb[3][2], inputs=(a9[4][4],)); self.cue("higher", pt=tb[1][2], inputs=(tb[1][1],)); self.cue("deeper", pt=tb[2][2], inputs=(tb[2][1],)); self.cue("falls", pt=tb[3][2], inputs=(tb[3][1],))
        self.hold()

        # ---- 10. price ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        q0 = at(T("gap for one point of inflation", 32, SOFT), 0, 1.95); k10 = at(VGroup(T("rate 3 in both:", 28, SOFT), T("gap −3", 28, INK), T("inflation −0.5", 28, C), T("inflation −0.25", 28, L)).arrange(RIGHT, buff=.5), 0, 1.25); h10 = [left(T("cash town", 32, C), -6.0, .25), left(T("loan town", 32, L), -6.0, -1.15)]; c10 = left(M("\\frac{3}{0.5}", "=", "6", size=50), -2.8, .25); l10 = left(M("\\frac{3}{0.25}", "=", "12", size=50), -2.8, -1.15); c10[2].set_color(C); l10[2].set_color(L)
        bb = [Rectangle(width=.36 * v, height=.55, fill_color=c, fill_opacity=.9, stroke_width=0).move_to([1.2 + .18 * v, y, 0]).set_z_index(-1) for v, c, y in ((6, C, .25), (12, L, -1.15))]; z10 = at(T("twice as much output", 34, WARM), 0, -2.2); s10 = at(T("slide 20, best policy: the same fall in inflation needs a deeper gap", 27, SOFT), 0, -2.95)
        self.cue("cost", show=(q0,), pt=q0); self.cue("rate", show=(k10[0],)); self.cue("gap", show=(k10[1],), pt=k10[1]); self.cue("Inflation", 2, show=(k10[2],), pt=k10[2]); self.cue("minus", 3, show=(k10[3],), pt=k10[3]); self.cue("cash", 2, show=(h10[0], c10[0]), pt=c10[0], inputs=(k10[1], k10[2])); self.cue("six", show=(c10[1:], bb[0]), pt=c10[2], inputs=(c10[0],)); self.cue("loan", 2, show=(h10[1], l10[0]), pt=l10[0], inputs=(k10[1], k10[3])); self.cue("twelve", show=(l10[1:], bb[1]), pt=l10[2], inputs=(l10[0],)); self.cue("twice", show=(z10,), pt=z10); self.cue("Slide", show=(s10,), pt=s10)
        self.hold()

        # ---- 11. impulse responses ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        def chart(cx, ytop, name, a, b, uy):
            p = lambda t, v: np.array([cx + .9 * t, ytop + uy * v, 0]); g = VGroup(Line(p(0, 0), p(5.3, 0), color=SOFT, stroke_width=3)); pa = VMobject(color=C, stroke_width=6).set_points_as_corners([p(t, a * .5 ** t) for t in range(6)]); pb = VMobject(color=L, stroke_width=6).set_points_as_corners([p(t, b * .5 ** t) for t in range(6)])
            return p, g, DashedVMobject(pa, num_dashes=30), pb, T(name, 28, SOFT)
        v11 = at(T("surprise 2.5, half of it left each quarter", 30, WARM), 0, 1.95); p1, g1, r1a, r1b, t1 = chart(-5.9, -.9, "the bank's rate", 1, 1.1765, 1.5); p2, g2_, r2a, r2b, t2 = chart(1.5, 1.0, "inflation", -1, -.8824, 1.75); t1.move_to([-2.5, 1.15, 0]); t2.move_to([3.8, 1.35, 0])
        nn = [at(M("1", size=44, color=C), -6.3, .5), at(M("1.18", size=44, color=L), -5.1, 1.05), at(M("-1", size=44, color=C), .95, -.8), at(M("-0.88", size=44, color=L), 2.95, -.55)]; lg = VGroup(T("cash town (dashed)", 27, C), T("loan town", 27, L)).arrange(RIGHT, buff=.9); at(lg, 0, -1.75); z11 = at(T("the rate moves little, so loans get only a little dearer", 29, WARM), 0, -3.1); k11 = [at(M("1.5\\times(-1)+2.5", "=", "1", size=40, color=C), -3.3, -2.4), at(M("1.5\\times(-0.88)+2.5", "=", "1.18", size=40, color=L), 3.0, -2.4)]; qx = [at(T("quarters", 24, SOFT), -1.9, -1.2), at(T("quarters", 24, SOFT), 5.9, 1.28)]
        self.cue("stricter", show=(v11,), pt=v11); self.cue("cash", show=(g1, t1, g2_, t2, lg, *qx)); self.cue("one", show=(nn[0],), pt=nn[0]); self.cue("one", 2, show=(nn[2],), pt=nn[2]); self.cue("one", 3, show=(nn[1],), pt=nn[1], inputs=(nn[0],)); self.cue("zero", show=(nn[3],), pt=nn[3], inputs=(nn[2],)); self.cue("check", show=(k11[0],), pt=k11[0], inputs=(nn[0], nn[2])); self.cue("both", show=(k11[1],), pt=k11[1], inputs=(nn[1], nn[3])); self.until("halves", offset=-.2); self.unpoint(.1); self.play(Create(r1a), Create(r1b), Create(r2a), Create(r2b), run_time=2); self.cue("close", pt=lg); self.cue("little", show=(z11,), pt=z11)
        self.hold()

        # ---- 12. long ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        v12 = at(T("surprise 2.25, three quarters of it left each quarter", 30, WARM), 0, 1.95); T12 = [[at(T(s, 30, c), x, 1.1) for s, c, x in (("cash town", C, -.6), ("loan town", L, 3.2))]] + [[left(T(w, 30, SOFT), -6.2, y), at(M(a, size=52, color=C), -.6, y), at(M(b, size=52, color=L), 3.2, y)] for w, a, b, y in (("the bank's rate", "-0.75", "-0.9", .2), ("inflation", "-2", "-2.1", -2.15))]; k12 = [at(M("1.5\\times(-2)+2.25", "=", "-0.75", size=40, color=C), -3.4, -3.0), at(M("1.5\\times(-2.1)+2.25", "=", "-0.9", size=40, color=L), 2.6, -3.0)]
        w12 = at(T("expected inflation falls even more: the real rate is high", 28, SOFT), 0, -.6); c12 = at(T("rate below normal → loans are cheap", 32, OK), 0, -1.4)
        self.cue("surprise", show=(v12,), pt=v12); self.cue("down", show=(*T12[0], T12[1][0]), pt=T12[1][0]); self.cue("minus", show=(T12[1][1],), pt=T12[1][1]); self.cue("minus", 2, show=(T12[1][2],), pt=T12[1][2]); self.cue("real", show=(w12,), pt=w12); self.cue("cheap", show=(c12,), pt=c12, inputs=(T12[1][2],)); self.cue("inflation", show=(T12[2][0],)); self.cue("two", 3, show=(T12[2][2],), pt=T12[2][2]); self.cue("two", 4, show=(T12[2][1],), pt=T12[2][1]); self.cue("fits", show=(k12[0],), pt=k12[0], inputs=(T12[1][1], T12[2][1])); self.cue("both", show=(k12[1],), pt=k12[1], inputs=(T12[1][2], T12[2][2]))
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        a13 = [at(T("cash town: inflation falls more", 33, C), 0, 1.8), at(T("loan town: the deeper slump", 33, L), 0, 1.05)]; r13 = [at(T("demand road: the stronger one", 31, ORANGE_), -3.4, -.05), at(T("cost road: takes a part back", 31, L), 3.4, -.05)]; f13 = [at(T("rate ↑   dear loans   prices ↑", 31, BAD), -3.4, -1.1), at(T("rate ↓   cheap loans   prices ↓", 31, OK), 3.4, -1.1)]; q13 = at(T("Next: can the cost road ever win?", 34, WARM), 0, -2.5)
        self.cue("cash", show=(a13[0],), pt=a13[0]); self.cue("deeper", show=(a13[1],), pt=a13[1]); self.cue("demand", show=(r13[0],), pt=r13[0]); self.cue("cost", show=(r13[1],), pt=r13[1]); self.cue("dear", show=(f13[0],), pt=f13[0]); self.cue("cheap", show=(f13[1],), pt=f13[1]); self.cue("Next", show=(q13,), pt=q13); self.unpoint(.2)
        self.hold(.6)
