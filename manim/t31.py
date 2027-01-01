"""Clips for topic 3.1 When firms borrow to pay wages. Kit: manim/kit.py (rules: _manim-rules.md). Render: see manim/t23.py.
C1 Loan -> site/media/t31-loan.mp4, C2 Free -> site/media/t31-free.mp4, C3 Curves -> site/media/t31-curves.mp4"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t21 import at, left, BLUE_, ORANGE_  # noqa: E402
from t27 import Travel  # noqa: E402

RED_ = "#ff6b6b"


class Loan(Travel):
    """C1 (note 2; lab lesson 1 Watch screen; lecture 3.1 clip 1). Cafe W 20, A 10, P 4, quarter 400 h, 4,000 cups: wages 8,000, sales 16,000.
    i 5%: loan back 8,400, hour 21, cup 2.10, phi .525 (without loan 2, .5). i 1% -> 2%: 2.02 -> 2.04, +1%. Shares .5, .025, .475."""
    TITLE = "The bank in the coffee cup"
    REF = "3.1 c1"
    STEPS = [
        "Puzzle: same wage, same machine. Can a cup get dearer to make?",
        "Part 2: a cup costs the wage, divided by productivity.",
        "Wages come first, sales come later.",
        "The loan: what goes back for each euro.",
        "One hour of work, paid with a loan.",
        "Pause: what does one more cup cost now?",
        "The new cost of a cup.",
        "Slide 7: the same with a Lagrangian.",
        "What if the café forgets the loan?",
        "In percent: dearer loans are like a higher wage.",
        "Wages are no longer the whole cost.",
        "Two roads from the bank to the cost.",
        "Now you know what the cost channel is.",
    ]
    SAY = [
        "A barista earns twenty euros an hour, and makes ten cups of coffee in that hour. The wage stays the same. The machine stays the same. But in the capital, the central bank has just raised its interest rate. Can that make a cup of coffee dearer to produce?",
        "In part two, the answer was no. An hour costs twenty euros, and makes ten cups. So one more cup costs two euros. A cup sells for four euros. So counted in cups, it costs one half. That's real marginal cost: the real wage, divided by productivity. The slides now write productivity as a capital ay. And there's no interest rate in this formula.",
        "But look at when the money moves. This is one quarter of a year. The staff wants its wages at the start: eight thousand euros. The customers bring sixteen thousand, so there's plenty of money. But it's in the account only at the end. So the café has a gap to bridge. It takes a loan. This is the one new assumption of part three.",
        "Say the bank asks for five percent for this quarter. That's a lot, but it's easy to see. Five percent of eight thousand is four hundred euros of interest. So eight thousand four hundred go back. In other words: for each borrowed euro, one euro and five cents. This number is called the gross interest rate, R. It's one, plus the interest rate.",
        "Now take a single hour. The barista gets twenty euros. But the café has borrowed them. So it pays back twenty, times one point oh five. That's twenty-one euros. The barista gets twenty, the café pays twenty-one. The difference, one euro, goes to the bank.",
        "So here's the question. An hour now costs twenty-one euros. It still makes ten cups, and a cup still sells for four euros. What does one more cup cost, in euros, and in cups? Pause, and think.",
        "Twenty-one over ten: two euros and ten cents. Divide by the price, four, and you get zero point five two five. Before, it was one half. So yes, the cup has become dearer to make, although nothing in the café has changed. In letters: the gross rate, times the real wage, divided by productivity. The new part is R.",
        "Slide seven finds the same with a Lagrangian. The goal: make the cost of the hours small. An hour costs R, times the real wage. The rule: all ordered cups must be made. This bracket counts the cups that are missing, and fie is the price of a missing cup. Now one hour more. The first part rises by R, times the real wage. The second part falls by fie, times ay. At the lowest cost the sum is zero. Move one term over, divide by ay, and there is our formula again.",
        "What if the café still believes in one half? An hour costs one point oh five, times the real wage of five cups. That's five point two five. It makes ten cups, each worth one half. That's only five. Every hour would lose a quarter of a cup. So it would be cheaper to leave the cups missing than to make them. But they are ordered! So one half is the wrong price. With zero point five two five, the ten cups are worth five point two five. Now it fits.",
        "Five percent for a quarter is not normal. Say the rate goes from one percent to two. A cup costs two euros and two cents before, and two euros and four cents after. That's about one percent more. So one point on the rate works like one percent on the wage. With hats, for percent from normal: the hat of fie is the hat of R, plus the hat of the real wage, minus the hat of productivity. The first term is new.",
        "Here's the price of a cup, four euros, cut into shares. The barista gets two euros: one half. The bank gets ten cents: zero point zero two five. The rest, zero point four seven five, stays with the café. In part two, real marginal cost was the same as the share of wages, S. Now it's R times S. One point oh five, times one half, is zero point five two five. So if you look only at wages, you miss a part of the cost.",
        "So a higher rate now reaches a firm on two roads. The old one goes through the customers. They shop less, firms need less work, and the real wage falls. That pushes costs down. The new one goes through the loan, and it pushes costs up. Which one wins? That depends on how far the wage falls. And we may not simply choose that. The model has to tell us. We'll work it out in topic three point two.",
        "Back to the puzzle. The wage and the machine stay the same. Can a higher rate make a cup of coffee dearer to produce? Yes, if the café must pay its staff before it sells. Then the interest rate is a cost, like the wage. This is the cost channel. Next: what does it do to output, when all prices are free?",
    ]

    def phi(self, size, loan=True):
        e = M("\\varphi_t", "=", "\\frac{R_t\\,(W_t/P_t)}{A_t}" if loan else "\\frac{W_t/P_t}{A_t}", size=size); e[0].set_color(WARM)
        if loan: e[2][:2].set_color(RED_)
        return e

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        w1 = at(VGroup(T("€20", 60), T("an hour", 28, SOFT)).arrange(DOWN, buff=.15), -4.8, 1.0); z1 = at(VGroup(T("10 cups", 60, BLUE_), T("an hour", 28, SOFT)).arrange(DOWN, buff=.15), -.5, 1.0)
        i1 = at(VGroup(T("rate ↑", 60, RED_), T("central bank", 28, SOFT)).arrange(DOWN, buff=.15), 4.5, 1.0); s1 = at(T("no change", 30, OK), -4.8, -.1); s2 = at(T("no change", 30, OK), -.5, -.1); q1 = at(T("one more cup: dearer to make?", 44, WARM), 0, -2.0)
        self.play(*self.step(1), run_time=.4)
        self.cue("twenty", show=(w1,), pt=w1[0]); self.cue("ten", show=(z1,), pt=z1[0]); self.cue("wage", show=(s1,), pt=s1); self.cue("machine", show=(s2,), pt=s2); self.cue("central", show=(i1,), pt=i1[0]); self.cue("cup", show=(q1,), pt=q1)
        self.hold()

        # ---- 2. part 2 ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        a2 = [at(T(s, 34, c), x, 1.6) for s, c, x in (("an hour: €20", INK, -4.6), ("10 cups an hour", BLUE_, 0), ("a cup sells for €4", INK, 4.6))]
        e2 = at(M("\\text{one more cup}", "=", "\\frac{20}{10}", "=", "2", "\\text{ euros}", size=54), 0, .35); e2[4].set_color(WARM); g2 = at(M("\\varphi", "=", "\\frac{2}{4}", "=", "0.5", "\\text{ cups}", size=54), -3.6, -1.35); g2[4].set_color(WARM)
        f2 = at(self.phi(60, False), 3.2, -1.35); l2 = at(T("real wage ÷ productivity", 28, SOFT), 3.2, -2.5); n2 = at(T("no interest rate in it", 32, RED_), -3.6, -2.5)
        self.cue("twenty", show=(a2[0],), pt=a2[0]); self.cue("ten", show=(a2[1],), pt=a2[1]); self.cue("two", 2, show=(e2,), pt=e2[4], inputs=(a2[0], a2[1])); self.cue("four", show=(a2[2],), pt=a2[2]); self.cue("half", show=(g2,), pt=g2[4], inputs=(e2[4], a2[2])); self.cue("marginal", pt=g2[0]); self.cue("wage", show=(f2, l2), pt=f2[2][:5]); self.cue("productivity", pt=f2[2][6:]); self.cue("no", 2, show=(n2,), pt=n2)
        self.hold()

        # ---- 3. timeline ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        ln = Arrow([-6.0, -.6, 0], [6.2, -.6, 0], color=SOFT, buff=0, stroke_width=5, max_tip_length_to_length_ratio=.03); tk = [Line([x, -.8, 0], [x, -.4, 0], color=SOFT, stroke_width=4) for x in (-4.6, 4.6)]
        tl = [at(T("start of the quarter", 28, SOFT), -4.4, -1.2), at(T("end of the quarter", 28, SOFT), 4.4, -1.2)]; wg = at(T("wages  −8,000", 40, ORANGE_), -4.2, .3); sl = at(T("sales  +16,000", 40, BLUE_), 4.2, .3)
        gp = BraceBetweenPoints([-4.6, 1.0, 0], [4.6, 1.0, 0], direction=UP, color=WARM); gt = T("a gap to bridge", 30, WARM).next_to(gp, UP, buff=.08); lo = at(T("a loan of 8,000 euros", 40, RED_), 0, -2.5)
        self.cue("quarter", show=(ln, *tk)); self.cue("staff", show=(tl[0],)); self.cue("thousand", show=(wg,), pt=wg); self.cue("sixteen", show=(sl,), pt=sl); self.cue("end", show=(tl[1],), pt=tl[1]); self.until("gap", offset=-.2); self.unpoint(.1); self.play(FadeIn(gp), FadeIn(gt), run_time=.3); self.cue("loan", show=(lo,), pt=lo, inputs=(wg,))
        self.hold()

        # ---- 4. gross rate ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        t = Table([["", "\\text{euros}"], ["\\text{loan}", "8{,}000"], ["\\text{interest, }5\\%", "400"], ["\\text{goes back}", "8{,}400"]], widths=[3.4, 2.2], row_h=.9, size=50, head_size=38); at(t, -3.7, -.1); K = t.cells; self.rows(t, 1, 2, 3)
        c4 = at(M("0.05\\times8{,}000", "=", "400", size=46), 3.4, 1.4); d4 = at(M("8{,}400", "=", "8{,}000", "\\times", "1.05", size=46), 3.4, .1); d4[4].set_color(RED_); r4 = at(M("R", "=", "1", "+", "i", size=72), 3.4, -1.5); r4[0].set_color(RED_); k4 = at(T("gross rate = the euro itself + interest", 27, SOFT), 3.4, -2.5)
        self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.2); self.add(t); self.lit(*K[1]); self.cue("five", pt=K[1][1]); self.until("four", offset=-.1); self.lit(*K[2]); self.play(FadeIn(c4), run_time=.15); self.point(K[2][1], inputs=(K[1][1], c4)); self.until("back", offset=-.6); self.lit(*K[3]); self.point(K[3][1], inputs=(K[1][1], K[2][1])); self.cue("each", show=(d4,), pt=d4[4], inputs=(d4[0], d4[2])); self.cue("gross", show=(r4[0], k4), pt=r4[0]); self.cue("one", 2, show=(r4[1:],), pt=r4[2:])
        self.hold()

        # ---- 5. one hour ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        p5 = [at(VGroup(T(a, 30, SOFT), T(b, 60, c)).arrange(DOWN, buff=.2), x, .9) for a, b, c, x in (("the barista gets", "€20", ORANGE_, -4.6), ("the bank gets", "€1", RED_, 0), ("the café pays", "€21", BLUE_, 4.6))]
        e5 = at(M("R", "\\times", "W", "=", "1.05", "\\times", "20", "=", "21", size=62), 0, -1.6); e5[0].set_color(RED_); e5[4].set_color(RED_); e5[8].set_color(BLUE_); k5 = at(T("R: gross rate     W: wage for an hour", 27, SOFT), 0, -2.6)
        self.cue("twenty", show=(p5[0],), pt=p5[0][1]); self.cue("back", show=(e5[:7], k5), pt=e5[4:7], inputs=(p5[0][1],)); self.cue("twenty-one", show=(e5[7:],), pt=e5[8], inputs=(e5[4], e5[6])); self.cue("pays", 2, show=(p5[2],), pt=p5[2][1], inputs=(e5[8],)); m5 = at(M("21-20=1", size=44, color=RED_), 0, -.35); self.cue("difference", show=(p5[1], m5), pt=p5[1][1], inputs=(p5[2][1], p5[0][1]))
        self.hold()

        # ---- 6. pause ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        a6 = [at(T(s, 34, c), x, 1.6) for s, c, x in (("an hour: €21", INK, -4.6), ("10 cups an hour", BLUE_, 0), ("a cup sells for €4", INK, 4.6))]; q6 = at(T("one more cup:  € ?   =  ? cups", 46, WARM), 0, -.4)
        self.cue("twenty-one", show=(a6[0],), pt=a6[0]); self.cue("ten", show=(a6[1],), pt=a6[1]); self.cue("four", show=(a6[2],), pt=a6[2]); self.cue("one", show=(q6,), pt=q6); self.hold(-.3); self.unpoint(.1); self.countdown(3, [0, -2.2, 0])

        # ---- 7. answer ----
        self.play(*self.step(7), FadeOut(q6), run_time=.4)
        e7 = at(M("\\text{one more cup}", "=", "\\frac{21}{10}", "=", "2.10", "\\text{ euros}", size=46), -3.2, .4); e7[4].set_color(WARM); g7 = at(M("\\varphi", "=", "\\frac{2.10}{4}", "=", "0.525", size=50), 3.9, .4); g7[4].set_color(WARM); b7 = at(T("before: 0.5", 28, SOFT), 5.3, -.55)
        f7 = at(self.phi(70), 0, -1.75); l7 = [at(T("gross rate", 28, RED_), -4.4, -1.5), at(T("× real wage", 28), 4.3, -1.35), at(T("÷ productivity", 28), 4.45, -2.2)]
        self.cue("ten", show=(e7,), pt=e7[4], inputs=(a6[0], a6[1])); self.cue("zero", show=(g7,), pt=g7[4], inputs=(e7[4], a6[2])); self.cue("half", show=(b7,), pt=b7); self.cue("gross", show=(f7, l7[0]), pt=f7[2][:2]); self.cue("wage", show=(l7[1],), pt=f7[2][2:9]); self.cue("productivity", show=(l7[2],), pt=f7[2][10:]); self.cue("R", pt=f7[2][:2])
        self.hold()

        # ---- 8. Lagrangian ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        L = at(M("\\min_{N_{jt}}", "\\Big(R_t\\frac{W_t}{P_t}\\Big)", "N_{jt}", "+", "\\varphi_t", "\\left(y_{jt}-A_tN_{jt}\\right)", size=60), 0, .9); L[1][1:3].set_color(RED_); L[4].set_color(WARM); L[5].set_color(BLUE_)
        k = [VGroup(T("cost of an hour", 26, SOFT).next_to(L[1], UP, buff=.25), T("hours", 26, SOFT).next_to(L[2], UP, buff=.12).shift(RIGHT * .2)), T("cups missing: ordered − made", 26, BLUE_).next_to(L[5], UP, buff=.3), T("price of a missing cup", 26, WARM).next_to(L[4], DOWN, buff=.45)]
        s8 = at(M("R_t\\frac{W_t}{P_t}", "-", "\\varphi_t", "A_t", "=", "0", size=48), -4.2, -1.1); u8 = at(M("\\varphi_t", "A_t", "=", "R_t\\frac{W_t}{P_t}", size=48), -4.2, -2.6); f8 = at(self.phi(64), 3.2, -1.95)
        s8[0][:2].set_color(RED_); u8[3][:2].set_color(RED_); s8[2].set_color(WARM); u8[0].set_color(WARM)
        self.cue("goal", show=(L[0],)); self.cue("R", show=(L[1:3], k[0]), pt=L[1]); self.cue("bracket", show=(L[3], L[5], k[1]), pt=L[5]); self.cue("fie", show=(L[4], k[2]), pt=L[4]); self.cue("rises", show=(s8[0],), pt=s8[0], inputs=(L[1],)); self.cue("falls", show=(s8[1:4],), pt=s8[1:4], inputs=(L[4], L[5])); self.cue("zero", show=(s8[4:],), pt=s8[5])
        self.until("Move", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(s8[2], u8[0]), TransformFromCopy(s8[3], u8[1]), TransformFromCopy(s8[4], u8[2]), TransformFromCopy(s8[0], u8[3]), run_time=.8); self.until("divide", offset=-.1); self.play(TransformFromCopy(u8[0], f8[0]), TransformFromCopy(u8[2], f8[1]), TransformFromCopy(VGroup(u8[3], u8[1]), f8[2]), run_time=.8); self.cue("formula", pt=f8)
        self.hold()

        # ---- 9. forget the loan ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        r9 = at(T("real wage: 20 / 4 = 5 cups an hour", 30, SOFT), 0, 1.75); h9 = at(M("\\text{an hour costs}", "\\quad 1.05\\times5", "=", "5.25", size=52), 0, .85); h9[3].set_color(RED_)
        x9 = at(M("\\varphi=0.5:", "\\quad 10\\times0.5", "=", "5", size=52), -2.0, -.55); x9[3].set_color(BAD); y9 = left(T("5 − 5.25 = −0.25 cups", 30, BAD), 2.0, -.55); z9 = at(M("\\varphi=0.525:", "\\quad 10\\times0.525", "=", "5.25", size=52), -1.55, -1.9); z9[3].set_color(OK); v9 = left(T("fits", 34, OK), 3.2, -1.9); n9 = at(T("what an hour makes: 10 cups × the value of a cup", 27, SOFT), 0, -3.0)
        self.cue("half", show=(x9[0],), pt=x9[0]); self.cue("oh", show=(r9, h9[:2]), pt=h9[1], inputs=(r9,)); self.cue("five", 3, show=(h9[2:],), pt=h9[3], inputs=(h9[1],)); self.cue("ten", show=(x9[1], n9), pt=x9[1]); self.cue("only", show=(x9[2:],), pt=x9[3], inputs=(x9[1],)); self.cue("quarter", show=(y9,), pt=y9, inputs=(h9[3], x9[3])); self.cue("zero", show=(z9[0],), pt=z9[0]); self.cue("ten", 2, show=(z9[1:],), pt=z9[3], inputs=(z9[1],)); self.cue("fits", show=(v9,), pt=z9[3], inputs=(h9[3],))
        self.hold()

        # ---- 10. percent ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        t = Table([["\\text{rate}", "R", "\\text{a cup, euros}"], ["1\\%", "1.01", "2.02"], ["2\\%", "1.02", "2.04"]], widths=[1.8, 1.8, 3.0], row_h=.85, size=50, head_size=38); at(t, -3.4, .9); K = t.cells; self.rows(t, 1, 2); c10 = at(M("\\frac{2.04}{2.02}=1.0099:", "+1\\%", size=48), 3.7, 1.1); c10[1].set_color(RED_); m10 = at(T("a cup = R × 20 / 10", 27, SOFT), 3.7, .1)
        h10 = at(M("\\hat\\varphi_t", "=", "\\hat R_t", "+", "\\hat w_t", "-", "\\hat A_t", size=72), 0, -1.55); h10[0].set_color(WARM); h10[2].set_color(RED_); h10[4].set_color(ORANGE_); h10[6].set_color(OK); lb = [T(s, 26, c).next_to(h10[j], DOWN, buff=.35) for s, c, j in (("loans", RED_, 2), ("real wage", ORANGE_, 4), ("productivity", OK, 6))]; lb[1].shift(LEFT * .1); lb[2].shift(RIGHT * .55); p10 = at(T("hat: percent from normal", 26, SOFT), 0, -3.2)
        self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.2); self.add(t); self.until("one", offset=-.1); self.lit(K[1][0], K[1][1]); self.until("two", offset=-.1); self.lit(K[2][0], K[2][1]); self.point(VGroup(K[1][0], K[2][0])); self.until("cup", offset=-.1); self.lit(K[1][2]); self.play(FadeIn(m10), run_time=.1); self.point(K[1][2], inputs=(K[1][1],)); self.until("after", offset=-.9); self.lit(K[2][2]); self.point(K[2][2], inputs=(K[2][1],)); self.cue("percent", 3, show=(c10,), pt=c10[1], inputs=(K[1][2], K[2][2])); self.cue("wage", show=())
        self.cue("hats", show=(p10,), pt=p10); self.cue("fie", show=(h10[:2],), pt=h10[0]); self.cue("R", show=(h10[2], lb[0]), pt=h10[2]); self.cue("plus", show=(h10[3:5], lb[1]), pt=h10[4]); self.cue("minus", show=(h10[5:], lb[2]), pt=h10[6]); self.cue("new", pt=h10[2])
        self.hold()

        # ---- 11. shares ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        u, x0, yb = 11.6, -5.8, .7
        def seg(a, b, c): return Rectangle(width=u * (b - a), height=1.0, fill_color=c, fill_opacity=.9, stroke_width=0).move_to([x0 + u * (a + b) / 2, yb, 0]).set_z_index(-1)
        S = [seg(0, .5, ORANGE_), seg(.5, .525, RED_), seg(.525, 1, BLUE_)]; tx = [at(T("barista 0.5", 32, "#0d0e12"), x0 + u * .25, yb), T("bank 0.025", 28, RED_).next_to(S[1], UP, buff=.15), at(T("café 0.475", 32, "#0d0e12"), x0 + u * .7625, yb)]; pr = at(T("the price of a cup, €4 = 1", 28, SOFT), -3.6, 1.75)
        o11 = at(M("\\text{Part 2:}\\quad\\varphi=S", size=46, color=SOFT), -3.9, -1.0); q11 = at(M("\\varphi_t", "=", "R_t", "\\,S_t", size=66), 2.6, -1.0); q11[0].set_color(WARM); q11[2].set_color(RED_); q11[3].set_color(ORANGE_); r11 = at(M("1.05", "\\times", "0.5", "=", "0.525", size=52), 2.6, -2.1); r11[4].set_color(WARM); z11 = [at(T(s, 27, c), x0 + u * a, -.2) for s, c, a in (("2 / 4 = 0.5", ORANGE_, .22), ("0.10 / 4 = 0.025", RED_, .5125), ("1 − 0.5 − 0.025 = 0.475", BLUE_, .82))]; s11 = at(T("S: share of wages in sales", 27, SOFT), 0, -3.1)
        self.cue("price", show=(pr,)); self.cue("barista", show=(S[0], tx[0], z11[0]), pt=tx[0], inputs=(z11[0],)); self.cue("bank", show=(S[1], tx[1], z11[1]), pt=tx[1], inputs=(z11[1],)); self.cue("rest", show=(S[2], tx[2], z11[2]), pt=tx[2], inputs=(z11[2],)); self.cue("marginal", show=(o11, s11), pt=o11); self.cue("R", show=(q11,), pt=q11); self.cue("oh", show=(r11[:3],), pt=r11[:3], inputs=(q11[2], q11[3])); self.cue("zero", 4, show=(r11[3:],), pt=r11[4], inputs=(r11[0], r11[2])); self.cue("miss", pt=tx[1])
        self.hold()

        # ---- 12. two roads ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        def box(s, c, x, y, w=2.5): r = RoundedRectangle(width=w, height=.95, corner_radius=.12, fill_color=PANEL, fill_opacity=1, stroke_color=c, stroke_width=3); return VGroup(r, T(s, 28, c)).move_to([x, y, 0])
        ba = box("rate ↑", RED_, -5.5, -.4, 2.1); d1, d2, d3 = box("shop less", BLUE_, -2.7, 1.0, 2.1), box("less work", BLUE_, .5, 1.0, 2.1), box("real wage ↓", ORANGE_, 3.9, 1.0, 2.5); lo = box("loans for wages dearer", RED_, .8, -1.8, 5.0); co = box("cost ?", WARM, 5.6, -.4, 2.0)
        def ar(a, b): return Arrow(a, b, color=SOFT, buff=.1, stroke_width=5, max_tip_length_to_length_ratio=.2)
        A = [ar(ba[0].get_top(), d1[0].get_left()), ar(d1[0].get_right(), d2[0].get_left()), ar(d2[0].get_right(), d3[0].get_left()), ar(d3[0].get_bottom() + RIGHT * .6, co[0].get_top()), ar(ba[0].get_bottom(), lo[0].get_left()), ar(lo[0].get_right(), co[0].get_bottom())]
        dn, up = at(T("down", 28, OK), 6.1, .55), at(T("up", 28, BAD), 5.6, -1.75); q12 = at(T("Which road wins? How far does the wage fall?  →  topic 3.2", 30, WARM), 0, -3.0)
        self.cue("rate", show=(ba,), pt=ba); self.cue("customers", show=(A[0], d1), pt=d1); self.cue("firms", show=(A[1], d2), pt=d2); self.cue("wage", show=(A[2], d3), pt=d3); self.cue("costs", show=(A[3], co, dn), pt=dn); self.cue("loan", show=(A[4], lo), pt=lo); self.cue("up", show=(A[5], up), pt=up); self.cue("wins", show=(q12,), pt=q12)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        a13 = at(T("wages first, sales later", 34), -4.0, 1.3); b13 = at(T("→  interest is a cost, like the wage", 34, RED_), 2.6, 1.3); f13 = at(self.phi(80), 0, -.4); n13 = at(T("R: the bank's part in the cost of a cup", 32, RED_), 0, -2.0); m13 = at(T("Next: what does it do to output, when all prices are free?", 28, SOFT), 0, -2.9)
        p13 = at(T("same wage, same machine, higher rate: is a cup dearer to make?", 30, WARM), 0, 2.0); self.cue("puzzle", show=(p13,), pt=p13)
        self.cue("before", show=(a13,), pt=a13); self.cue("cost", show=(b13,), pt=b13, inputs=(a13,)); self.cue("channel", show=(f13, n13), pt=f13); self.cue("Next", show=(m13,)); self.unpoint(.2)
        self.hold(.6)


class Free(Loan):
    """C2 (note 3; lab lesson 2 Watch screen; lecture 3.1 clip 2). Town A 20, Phi 2, chi 2, sigma = eta = 1: pay 10/R, ask 40 N^2 gamma/xi.
    R 1.05: 9.52, N .488, Y 9.76. gamma .64: N .625, Y 12.5, C 8. xi 1.21: N .55, Y 11. Hats: -1/2 per 1% on R."""
    TITLE = "Free prices: is the central bank powerless?"
    REF = "3.1 c2"
    STEPS = [
        "Puzzle: every price is free. Can the bank still change output?",
        "The town of Part 2: what firms pay, what people ask.",
        "Slide 8: the wage and the interest share the same 10 baskets.",
        "But prices are free! Why not just charge more?",
        "Pause: the town is offered less for its work.",
        "The labour market finds a new balance.",
        "So what does the town make?",
        "Slide 9: a part of output goes to the state.",
        "A cheerful quarter: the taste shock.",
        "Slides 10 and 11: solve for output.",
        "Slide 11 in percent: four forces.",
        "Is money still neutral?",
        "Now you know what a rate does when prices are free.",
    ]
    SAY = [
        "In this town, every price is free. A café can change its price every minute. In part two we found that here, the central bank is powerless. It can move prices, but not output. But now, firms borrow the money for wages. And the interest rate goes up. Is the bank still powerless?",
        "Here's the town of part two. Working all of the time would make twenty baskets. Firms want a markup of two. So they can hand out half of it: ten baskets. And the people? The more they work and eat, the more they ask for. With our numbers, it's forty, times N squared. N is the share of their time that they work. At one half, that's forty times one quarter: ten. Both sides agree. So the town works half of its time, and makes ten baskets.",
        "Now the loan. Firms still hand out ten baskets. But these ten must pay for the wage, and for the interest on the wage. So R, the gross rate, times the real wage, is ten. At five percent, the real wage is ten, divided by one point oh five. That's nine point five two. The rest, zero point four eight, goes to the bank. So the interest comes out of the worker's pay.",
        "But wait. Prices are free! Can't the firms just charge more? They can, and they do. Look at one café. It pays twenty euros an hour, and a cup sells for four. With the loan, it wants five percent more: four euros and twenty cents. But all firms do the same. So everything gets dearer. And twenty euros now buy only four point seven six cups. Before, they bought five. So yes, the firms pass the interest on. But their customers are the workers.",
        "So now the town is offered nine point five two, instead of ten. What will it do? Work more, to make up for the loss? Work less? Or just as much as before? Pause, and think.",
        "Here's the labour market. Along the bottom, the share of time that people work. The orange curve is what they ask: forty, times N squared. The blue line is what firms pay. They used to meet at one half. Now the blue line sinks to nine point five two. At one half, people still ask for ten. But nobody pays that. So they work less, until both sides agree again. That's at zero point four eight eight.",
        "And output? All of the time makes twenty. Times zero point four eight eight, that's nine point seven six baskets. Before, it was ten. Every price is free, no machine is broken, and still, output falls. Slide eleven says it as a chain. The rate goes up. Work gets dearer for the firms. They want less of it. And output goes down.",
        "The slides bring in two more forces. First, the state. It takes a part of output, and the households keep the share gamma. Say they keep sixty-four percent, and the rate is zero again. With fewer baskets, each one is worth more to them. So they ask for less. This time, the orange curve moves. People work zero point six two five of their time. Forty, times this number squared, times zero point six four, is ten: what firms pay. So how much do they make? Zero point six two five, times twenty: that's twelve point five baskets. But the households get only sixty-four percent of them: eight. More work, and less to eat.",
        "Second, tastes. In a cheerful quarter, every basket gives more joy. Say, twenty-one percent more. So people ask for less again, and the orange curve moves. They work zero point five five of their time. Forty, times this number squared, divided by one point two one, is ten again. And the town makes eleven baskets. So remember the difference. The interest rate changes what firms pay. The state and the tastes change what people ask.",
        "Now for any town. On the left, what firms pay. On the right, what people ask. Here, eta says how fast work gets harder. And sigma says how fast a basket loses its worth. Now, work is output, divided by productivity. And consumption is gamma, times output. Put both in. The powers of output add up. Then bring everything else to the other side, and take the root. This is the formula of slide eleven. On top, there are tastes, gamma with a negative power, and productivity. Below, there's the weight of work, and the markup. And there's something new: the gross interest rate, R.",
        "In percent, it gets simpler. Powers come down, and constants drop out. Productivity: plus. The households' share: minus. Tastes: plus. And the interest rate: minus. In our town, sigma and eta are both one, so the fraction is one half. So one percent more on the gross rate takes half a percent off output. Part two had only the first of these four terms.",
        "So is money still neutral? Take the town with a rate of five percent. Say the central bank doubles the amount of money, once. The wage doubles, from twenty euros to forty. The price of a cup doubles, from four euros twenty, to eight euros forty. So the real wage is still four point seven six cups. And the interest rate is what it was. So output stays. In this sense, money is still neutral. But the interest rate itself is in the formula. And the interest rate isn't neutral.",
        "Back to the puzzle. Every price is free. Is the central bank powerless? No. If firms must borrow their wages, a higher rate makes work dearer. People are paid less, they work less, and the town makes less. Next: what if prices are sticky? And from which output do we measure the gap, if the bank itself can move it?",
    ]

    def market(self, cx=-2.9, cy=-.85, w=6.2, h=4.0):
        """Labour market: N from .3 to .7, real wage 0 to 16. Returns axes group and point function."""
        x0, y0 = cx - w / 2, cy - h / 2
        def p(n, v): return np.array([x0 + (n - .3) / .4 * w, y0 + v / 16 * h, 0])
        ax = VGroup(Line(p(.3, 0), p(.7, 0), color=SOFT, stroke_width=3), Line(p(.3, 0), p(.3, 16), color=SOFT, stroke_width=3), T("share of time worked, N", 26, SOFT).move_to([cx + .9, y0 - .72, 0]), T("real wage", 26, SOFT).move_to([x0 + .95, y0 + h + .1, 0]))
        for n in (.4, .5, .6): ax.add(Line(p(n, 0), p(n, 0) + DOWN * .1, color=SOFT, stroke_width=3), T(f"{n:.1f}", 24, SOFT).move_to(p(n, 0) + DOWN * .32))
        return ax, p

    def ask(self, p, k=1.0, color=ORANGE_):
        ns = np.linspace(.3, min(.7, (16 / 40 / k) ** .5), 60)
        m = VMobject(color=color, stroke_width=6); m.set_points_smoothly([p(n, 40 * k * n * n) for n in ns]); return m

    def pay(self, p, v, color=BLUE_):
        return Line(p(.3, v), p(.7, v), color=color, stroke_width=6)

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        a1 = at(VGroup(T("all prices free", 44, OK), T("the town of Part 2", 28, SOFT)).arrange(DOWN, buff=.15), -4.0, 1.2); b1 = at(VGroup(T("central bank: powerless", 44), T("moves prices, not output", 28, SOFT)).arrange(DOWN, buff=.15), 3.3, 1.2)
        c1 = at(T("new: firms borrow the wages", 40, RED_), -3.0, -.7); r1 = at(T("rate ↑", 54, RED_), 4.0, -.7); q1 = at(T("still powerless?", 54, WARM), 0, -2.4)
        self.play(*self.step(1), run_time=.4)
        self.cue("free", show=(a1,), pt=a1[0]); self.cue("powerless", show=(b1[0],), pt=b1[0]); self.cue("prices", show=(b1[1],), pt=b1[1]); self.cue("borrow", show=(c1,), pt=c1); self.cue("rate", show=(r1,), pt=r1); self.cue("still", show=(q1,), pt=q1)
        self.hold()

        # ---- 2. the town ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        hf = at(T("firms pay", 32, BLUE_), -4.0, 1.75); hp = at(T("people ask", 32, ORANGE_), 3.2, 1.75)
        f2 = at(M("\\frac{20}{2}", "=", "10", size=60), -4.0, .5); f2[2].set_color(BLUE_); k2 = at(T("all of the time makes 20, markup 2", 26, SOFT), -4.0, -.5)
        p2 = at(M("40", "\\times", "N^2", size=60), 3.2, .7); p2.set_color(ORANGE_); l2 = at(T("N: share of time worked", 26, SOFT), 3.2, -.05); v2 = at(M("40", "\\times", "0.25", "=", "10", size=52), 3.2, -.85); v2[4].set_color(ORANGE_); n2 = at(T("at N = 0.5", 26, SOFT), 3.2, -1.5)
        y2 = at(M("Y", "=", "20", "\\times", "0.5", "=", "10", "\\text{ baskets}", size=56), 0, -2.6); y2[6].set_color(WARM)
        self.cue("twenty", show=(hf, k2), pt=k2); self.cue("ten", show=(f2,), pt=f2[2], inputs=(f2[0],)); self.cue("people", show=(hp,), pt=hp); self.cue("forty", show=(p2,), pt=p2); self.cue("N", 2, show=(l2,), pt=p2[2]); self.cue("half", 2, show=(n2,), pt=n2); self.cue("forty", 2, show=(v2,), pt=v2[:3]); self.cue("ten", 2, pt=v2[4], inputs=(v2[0], v2[2])); self.cue("agree", pt=f2[2], inputs=(v2[4],)); self.cue("town", 2, show=(y2[:5],), pt=y2[4]); self.cue("ten", 3, show=(y2[5:],), pt=y2[6], inputs=(y2[2], y2[4]))
        self.hold()

        # ---- 3. the loan ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        u, x0, yb = 1.1, -5.5, 1.1
        def seg(a, b, c): return Rectangle(width=u * (b - a), height=.9, fill_color=c, fill_opacity=.9, stroke_width=0).move_to([x0 + u * (a + b) / 2, yb, 0]).set_z_index(-1)
        full = seg(0, 10, BLUE_); ft = at(T("handed out: 10 baskets", 32, "#0d0e12"), x0 + u * 5, yb); sw, sb = seg(0, 9.52, ORANGE_), seg(9.52, 10, RED_); tw = at(T("wage", 32, "#0d0e12"), x0 + u * 4.76, yb); tb = T("interest", 28, RED_).next_to(sb, UP, buff=.12)
        e3 = at(M("R_t", "\\,w_t", "=", "\\frac{A_t}{\\Phi}", "=", "\\frac{20}{2}", "=", "10", size=54), -3.5, -.95); e3[0].set_color(RED_); e3[1].set_color(ORANGE_); g3 = at(M("w", "=", "\\frac{10}{1.05}", "=", "9.52", size=60), 3.2, -.95); g3[0].set_color(ORANGE_); g3[4].set_color(ORANGE_)
        k3 = at(T("R: gross rate   w: real wage   A: productivity   Φ: markup", 26, SOFT), 0, -2.1); m3 = at(M("10-9.52", "=", "0.48", "\\text{ for the bank}", size=46), 0, -2.9); m3[2].set_color(RED_)
        self.cue("ten", show=(full, ft), pt=full); self.until("wage", offset=-.1); self.unpoint(.1); self.play(FadeOut(full), FadeOut(ft), FadeIn(sw), FadeIn(tw), run_time=.25); self.cue("interest", show=(sb, tb), pt=tb); self.cue("R", show=(e3, k3), pt=e3[0]); self.cue("wage", 3, pt=e3[1]); self.cue("ten", 3, pt=e3[7]); self.cue("five", show=(g3[:3],), pt=g3[2], inputs=(e3[7],)); self.cue("nine", show=(g3[3:],), pt=g3[4], inputs=(g3[2],)); self.cue("zero", show=(m3,), pt=m3[2], inputs=(m3[0],)); self.cue("comes", pt=tb)
        self.hold()

        # ---- 4. charge more ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        t = Table([["", "\\text{before}", "\\text{after}"], ["\\text{wage, euros}", "20", "20"], ["\\text{a cup, euros}", "4.00", "4.20"], ["\\text{wage in cups}", "5", "4.76"]], widths=[3.4, 2.1, 2.1], row_h=.9, size=50, head_size=38); at(t, -3.0, .1); K = t.cells; self.rows(t, 1, 2, 3)
        c4 = [at(M("4\\times1.05", "=", "4.20", size=46), 4.2, .95), at(M("20\\,/\\,4", "=", "5", size=46), 4.2, .05), at(M("20\\,/\\,4.20", "=", "4.76", size=46), 4.2, -.85)]; z4 = at(T("the customers are the workers", 36, WARM), 0, -2.7)
        self.cue("charge", show=()); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.2); self.add(t); self.cue("twenty"); self.lit(K[1][0], K[1][1]); self.point(K[1][1]); self.until("four", offset=-.1); self.lit(K[2][0], K[2][1]); self.point(K[2][1]); self.cue("five", show=(c4[0],), pt=c4[0][0], inputs=(K[2][1],)); self.until("four", 2, offset=-.1); self.lit(K[2][2]); self.point(K[2][2], inputs=(c4[0],))
        self.until("twenty", 3, offset=-.1); self.lit(K[1][2]); self.point(K[1][2]); self.until("four", 3, offset=-.1); self.lit(K[3][0], K[3][2]); self.play(FadeIn(c4[2]), run_time=.1); self.point(K[3][2], inputs=(K[1][2], K[2][2])); self.until("five", 2, offset=-.3); self.lit(K[3][1]); self.play(FadeIn(c4[1]), run_time=.1); self.point(K[3][1], inputs=(K[1][1], K[2][1])); self.cue("customers", show=(z4,), pt=z4)
        self.hold()

        # ---- 5. pause ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        o5 = at(M("\\text{offered: }", "10", "\\;\\rightarrow\\;", "9.52", "\\text{ baskets}", size=60), 0, 1.3); o5[3].set_color(WARM); q5 = [at(T(s, 42, c), x, -.5) for s, c, x in (("work more?", OK, -4.4), ("work less?", RED_, 0), ("the same?", BLUE_, 4.4))]
        self.cue("nine", show=(o5,), pt=o5[3], inputs=(o5[1],)); self.cue("more", show=(q5[0],), pt=q5[0]); self.cue("less", show=(q5[1],), pt=q5[1]); self.cue("just", show=(q5[2],), pt=q5[2]); self.hold(-.3); self.unpoint(.1); self.countdown(3, [0, -2.2, 0])

        # ---- 6. graph ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        ax, p = self.market(); oc = self.ask(p); bl = self.pay(p, 10); ol = T("people ask: 40 N²", 28, ORANGE_).move_to([2.6, 1.55, 0]); pl = T("firms pay: 10", 28, BLUE_).move_to([2.2, p(.5, 10)[1] + .05, 0]); d0 = Dot(p(.5, 10), radius=.11, color=INK)
        b2 = self.pay(p, 9.52); pl2 = T("firms pay: 9.52", 28, BLUE_).move_to([2.35, p(.5, 9.52)[1] - .1, 0]); d1 = Dot(p(.488, 9.52), radius=.12, color=OK); s6 = at(M("N=0.5:", "\\;40\\times0.25", "=", "10", size=42), 3.6, -1.3); w6 = at(M("N=0.488:", "\\;40\\times0.238", "=", "9.52", size=42), 3.6, -2.2); w6[3].set_color(OK); q6 = at(M("0.488\\times0.488=0.238", size=34, color=SOFT), 3.6, -2.85); ghost = DashedLine(p(.3, 10), p(.7, 10), color=SOFT, stroke_width=3)
        self.cue("labour", show=(ax,)); self.cue("bottom", pt=ax[2]); self.cue("orange", show=(oc, ol), pt=ol); self.cue("blue", show=(bl, pl), pt=pl); self.cue("half", show=(d0,), pt=d0); self.until("sinks", offset=-.1); self.unpoint(.1); self.add(ghost); self.play(Transform(bl, b2), FadeOut(pl), FadeIn(pl2), run_time=.8); self.point(pl2); self.cue("half", 2, show=(s6,), pt=s6[3], inputs=(s6[1],)); self.until("less", offset=-.1); self.unpoint(.1); mv = Dot(p(.5, 10), radius=.12, color=OK); self.play(MoveAlongPath(mv, Line(p(.5, 10), p(.488, 9.52))), run_time=.8); self.cue("zero", show=(w6, q6), pt=w6[0], inputs=(w6[3],))
        self.hold()

        # ---- 7. output ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        y7 = at(M("Y", "=", "20", "\\times", "0.488", "=", "9.76", size=68), -1.6, 1.2); y7[6].set_color(WARM); b7 = at(T("before: 10", 34, SOFT), 4.6, 1.2)
        ch = [("rate ↑", RED_), ("work dearer", RED_), ("less work wanted", ORANGE_), ("output ↓", WARM)]; xs = (-5.6, -2.55, 1.35, 5.35); ws = (2.0, 2.7, 3.7, 2.5); bx = []
        for (s, c), x, w in zip(ch, xs, ws): r = RoundedRectangle(width=w, height=.95, corner_radius=.12, fill_color=PANEL, fill_opacity=1, stroke_color=c, stroke_width=3); bx.append(VGroup(r, T(s, 28, c)).move_to([x, -1.2, 0]))
        ar = [Arrow(bx[i][0].get_right(), bx[i + 1][0].get_left(), color=SOFT, buff=.06, stroke_width=5, max_tip_length_to_length_ratio=.35) for i in range(3)]; k7 = at(T("slide 11", 26, SOFT), 0, -2.2)
        self.cue("twenty", show=(y7[:3],), pt=y7[2]); self.cue("zero", show=(y7[3:5],), pt=y7[4]); self.cue("nine", show=(y7[5:],), pt=y7[6], inputs=(y7[2], y7[4])); self.cue("ten", show=(b7,), pt=b7); self.cue("chain", show=(k7,)); self.cue("rate", show=(bx[0],), pt=bx[0]); self.cue("dearer", show=(ar[0], bx[1]), pt=bx[1]); self.cue("less", show=(ar[1], bx[2]), pt=bx[2]); self.cue("output", 3, show=(ar[2], bx[3]), pt=bx[3])
        self.hold()

        # ---- 8. the state ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        ax, p = self.market(); oc = self.ask(p); bl = self.pay(p, 10); d0 = Dot(p(.5, 10), radius=.11, color=INK); pl = T("pay: 10", 28, BLUE_).move_to([1.1, p(.5, 10)[1] + .05, 0]); go = self.ask(p, 1.0, SOFT).set_stroke(opacity=.5)
        c8 = at(M("C", "=", "\\gamma", "\\,Y", size=54), 4.5, 1.6); c8[2].set_color(OK); g8 = at(M("\\gamma", "=", "0.64", size=46), 4.5, .85); g8[2].set_color(OK); a8 = at(M("\\text{ask: }", "40N^2", "\\times0.64", size=42), 4.5, .15); a8[1:].set_color(ORANGE_); n8 = at(M("N", "=", "0.625", size=46), 4.5, -.5); k8 = at(M("40\\times0.625^2\\times0.64", "=", "10", size=38), 4.4, -1.15); k8[2].set_color(BLUE_); y8 = at(M("Y", "=", "20\\times0.625", "=", "12.5", size=44), 4.3, -1.85); y8[4].set_color(WARM); z8 = at(M("C", "=", "0.64\\times12.5", "=", "8", size=44), 4.3, -2.6); z8[4].set_color(OK)
        self.cue("state", show=(ax, oc, bl, pl, d0)); self.cue("gamma", show=(c8,), pt=c8[2]); self.cue("sixty-four", show=(g8,), pt=g8[2]); self.cue("less", show=(a8,), pt=a8[1:]); self.until("orange", offset=-.1); self.unpoint(.1); self.add(go); self.play(Transform(oc, self.ask(p, .64)), run_time=.8); d1 = Dot(p(.625, 10), radius=.12, color=OK); self.cue("zero", 2, show=(d1, n8), pt=n8[2]); self.cue("Forty", show=(k8[:2],), pt=k8[0], inputs=(n8[2],)); self.cue("ten", show=(k8[2],), pt=k8[2], inputs=(k8[0],)); self.cue("twelve", show=(y8,), pt=y8[4], inputs=(y8[2], n8[2])); self.cue("eight", show=(z8,), pt=z8[4], inputs=(z8[2],)); self.cue("more", 3, pt=n8[2]); self.cue("less", 2, pt=z8[4])
        self.hold()

        # ---- 9. tastes ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        oc = self.ask(p); bl = self.pay(p, 10); d0 = Dot(p(.5, 10), radius=.11, color=INK); ax, _ = self.market(); pl = T("pay: 10", 28, BLUE_).move_to([1.1, p(.5, 10)[1] + .05, 0]); go = self.ask(p, 1.0, SOFT).set_stroke(opacity=.5)
        x9 = at(M("\\xi", "=", "1.21", size=54), 4.5, 1.6); x9[2].set_color(ORANGE_); j9 = at(T("joy of a basket (normal: 1)", 26, SOFT), 4.5, 1.0); a9 = at(M("\\text{ask: }", "40N^2", "/\\,1.21", size=42), 4.5, .35); a9[1:].set_color(ORANGE_); n9 = at(M("N", "=", "0.55", size=46), 4.5, -.35); k9 = at(M("40\\times0.55^2/\\,1.21", "=", "10", size=38), 4.4, -1.0); k9[2].set_color(BLUE_); y9 = at(M("Y", "=", "20\\times0.55", "=", "11", size=44), 4.4, -1.7); y9[4].set_color(WARM)
        e9 = [at(T("rate: what firms pay", 28, BLUE_), 4.5, -2.45), at(T("state, tastes: what people ask", 26, ORANGE_), 4.2, -3.0)]
        self.cue("joy", show=(ax, oc, bl, pl, d0, j9)); self.cue("twenty-one", show=(x9,), pt=x9[2]); self.cue("less", show=(a9,), pt=a9[1:]); self.until("moves", offset=-.3); self.unpoint(.1); self.add(go); self.play(Transform(oc, self.ask(p, 1 / 1.21)), run_time=.7); d1 = Dot(p(.55, 10), radius=.12, color=OK); self.cue("zero", show=(d1, n9), pt=n9[2]); self.cue("Forty", show=(k9[:2],), pt=k9[0], inputs=(n9[2],)); self.cue("ten", show=(k9[2],), pt=k9[2], inputs=(k9[0],)); self.cue("eleven", show=(y9,), pt=y9[4], inputs=(y9[2],)); self.cue("interest", show=(e9[0],), pt=e9[0]); self.cue("state", show=(e9[1],), pt=e9[1])
        self.hold()

        # ---- 10. solve ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        L = at(M("\\frac{A}{\\Phi R}", "=", "\\frac{\\chi N^{\\eta}}{\\xi\\,C^{-\\sigma}}", size=50), -4.3, 1.4); L[0].set_color(BLUE_); L[2].set_color(ORANGE_); f10 = [at(M("N=Y/A", size=46), 1.5, 1.7), at(M("C=\\gamma\\,Y", size=46), 4.9, 1.7)]; g10 = [at(T("η: how fast work gets harder   χ: weight of work", 26, SOFT), 2.7, 1.05), at(T("σ: how fast a basket loses its worth", 26, SOFT), 2.7, .6)]
        L2 = at(M("\\frac{A}{\\Phi R}", "=", "\\frac{\\chi (Y/A)^{\\eta}}{\\xi\\,(\\gamma Y)^{-\\sigma}}", size=44), -5.0, -.4); L2b = at(M("\\frac{A}{\\Phi R}", "=", "\\frac{\\chi A^{-\\eta}}{\\xi\\,\\gamma^{-\\sigma}}", "\\,Y^{\\sigma+\\eta}", size=44), -.45, -.4); L2b[0].set_color(BLUE_); L2b[3].set_color(WARM); L2[0].set_color(BLUE_); L2[2].set_color(ORANGE_); L3 = at(M("Y^{\\sigma+\\eta}", "=", "\\frac{\\xi\\,\\gamma^{-\\sigma}A^{1+\\eta}}{\\chi\\,\\Phi\\,R}", size=44), 4.5, -.4); L3[0].set_color(WARM)
        L4 = at(VGroup(M("Y^f", "=", size=60), M("\\Bigg[", size=60), VGroup(M("\\xi", "\\,\\gamma^{-\\sigma}", "A^{1+\\eta}", size=54), Line(LEFT * 1.45, RIGHT * 1.45, color=INK, stroke_width=3), M("\\chi", "\\,\\Phi", "\\,R", size=54)).arrange(DOWN, buff=.14), M("\\Bigg]", size=60), M("\\frac{1}{\\sigma+\\eta}", size=40)).arrange(RIGHT, buff=.14), 0, -2.35); L4[4].shift(UP * .55); L4[0][0].set_color(WARM); tp, bt = L4[2][0], L4[2][2]
        self.cue("left", show=(L[0],), pt=L[0]); self.cue("right", show=(L[1:],), pt=L[2]); self.cue("eta", show=(g10[0],), pt=g10[0]); self.cue("sigma", show=(g10[1],), pt=g10[1]); self.cue("output", show=(f10[0],), pt=f10[0]); self.cue("consumption", show=(f10[1],), pt=f10[1]); self.until("Put", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(L[0], L2[0]), TransformFromCopy(L[1], L2[1]), TransformFromCopy(VGroup(L[2], *f10), L2[2]), run_time=.9); self.until("powers", offset=-.1); self.play(TransformFromCopy(L2, L2b), run_time=.9); self.until("everything", offset=-.1); self.play(TransformFromCopy(L2b, L3), run_time=.9); self.until("root", offset=-.1); self.play(TransformFromCopy(L3, L4), run_time=.9); self.point(L4)
        self.cue("tastes", pt=tp[0]); self.cue("gamma", 2, pt=tp[1]); self.cue("productivity", 2, pt=tp[2]); self.cue("weight", pt=bt[0]); self.cue("markup", pt=bt[1]); self.until("new", offset=-.1); bt[2].set_color(RED_); self.point(bt[2])
        self.hold()

        # ---- 11. hats ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        h = at(M("\\hat Y^f", "=", "\\frac{1}{\\sigma+\\eta}", "\\Big[", "(1+\\eta)\\hat A", "-\\sigma\\hat\\gamma", "+\\hat\\xi", "-\\hat R", "\\Big]", size=66), 0, .9); h[0].set_color(WARM); h[7].set_color(RED_)
        lb = [T(s, 26, c).next_to(h[j], DOWN, buff=.45) for s, c, j in (("machines", OK, 4), ("share", SOFT, 5), ("tastes", ORANGE_, 6), ("loans", RED_, 7))]; lb[1].shift(LEFT * .05); lb[3].shift(RIGHT * .2); [l.set_y(-.25) for l in lb]; g11 = at(T("σ: how fast a basket loses its worth     η: how fast work gets harder", 26, SOFT), 0, -2.2)
        k11 = at(M("\\sigma=\\eta=1:", "\\quad\\tfrac{1}{1+1}=\\tfrac12", size=46), -3.6, -1.25); r11 = at(M("\\hat R=+1", "\\;\\rightarrow\\;", "\\hat Y^f=", "\\tfrac12\\times(-1)", "=", "-0.5", size=46), 3.0, -1.3); r11[5].set_color(WARM); p11 = at(T("in percent from normal     Part 2: only the first term", 26, SOFT), 0, -2.95)
        self.cue("down", show=(h[:4], h[8])); self.cue("productivity", show=(h[4], lb[0]), pt=h[4]); self.cue("share", show=(h[5], lb[1]), pt=h[5]); self.cue("tastes", show=(h[6], lb[2]), pt=h[6]); self.cue("rate", show=(h[7], lb[3]), pt=h[7]); self.cue("sigma", show=(k11, g11), pt=k11[0]); self.cue("fraction", pt=k11[1], inputs=(h[2],)); self.cue("percent", 2, show=(r11[0],), pt=r11[0]); self.cue("half", 2, show=(r11[1:],), pt=r11[5], inputs=(r11[0], r11[3], k11[1])); self.cue("two", show=(p11,), pt=h[4])
        self.hold()

        # ---- 12. neutral ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        t = Table([["", "\\text{before}", "\\text{after}"], ["\\text{wage, euros}", "20", "40"], ["\\text{a cup, euros}", "4.20", "8.40"], ["\\text{real wage, cups}", "4.76", "4.76"], ["\\text{interest rate}", "5\\%", "5\\%"], ["\\text{output}", "9.76", "9.76"]], widths=[3.8, 1.9, 1.9], row_h=.78, size=46, head_size=36); at(t, -2.9, -.2); K = t.cells; self.rows(t, 1, 2, 3, 4, 5)
        m12 = at(T("money × 2, once", 34, WARM), 4.2, 1.5); n12 = at(T("money: neutral", 36, OK), 4.2, -.3); i12 = at(T("interest rate: not", 36, RED_), 4.2, -1.5); c12 = [at(M("20\\,/\\,4.20=4.76", size=38, color=SOFT), 4.2, .75), at(M("40\\,/\\,8.40=4.76", size=38, color=SOFT), 4.2, .25)]
        c12[1].shift(DOWN * .0); n12.shift(DOWN * .3)
        self.cue("doubles", show=(m12,), pt=m12); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.15); self.add(t); self.until("wage", offset=-.1); self.lit(*K[1]); self.point(K[1][2], inputs=(K[1][1],)); self.until("price", offset=-.1); self.lit(*K[2]); self.point(K[2][2], inputs=(K[2][1],)); self.until("real", offset=-.1); self.lit(*K[3]); self.play(FadeIn(VGroup(*c12)), run_time=.1); self.point(K[3][2], inputs=(K[1][2], K[2][2])); self.until("interest", offset=-.1); self.lit(*K[4]); self.point(K[4][2]); self.until("output", offset=-.1); self.lit(*K[5]); self.point(K[5][2]); self.cue("neutral", 2, show=(n12,), pt=n12); self.cue("interest", 3, show=(i12,), pt=i12)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        p13 = at(T("every price is free: is the central bank powerless?", 34, WARM), 0, 1.9); n13 = at(T("No, if firms borrow their wages", 44, OK), 0, 1.0); bx = []
        for s, c, x, w in (("rate ↑", RED_, -5.4, 2.0), ("work dearer", RED_, -2.4, 2.7), ("real wage ↓", ORANGE_, .85, 2.7), ("work ↓", ORANGE_, 3.55, 1.8), ("output ↓", WARM, 5.9, 2.0)): r = RoundedRectangle(width=w, height=.95, corner_radius=.12, fill_color=PANEL, fill_opacity=1, stroke_color=c, stroke_width=3); bx.append(VGroup(r, T(s, 28, c)).move_to([x, -.6, 0]))
        ar = [Arrow(bx[i][0].get_right(), bx[i + 1][0].get_left(), color=SOFT, buff=.04, stroke_width=5, max_tip_length_to_length_ratio=.4) for i in range(4)]; m13 = [at(T("Next: sticky prices", 30, SOFT), 0, -2.1), at(T("and the gap: measured from which output?", 30, SOFT), 0, -2.8)]
        self.cue("puzzle", show=(p13,), pt=p13); self.cue("No", show=(n13,), pt=n13); self.cue("rate", show=(bx[0],), pt=bx[0]); self.cue("dearer", show=(ar[0], bx[1]), pt=bx[1]); self.cue("paid", show=(ar[1], bx[2]), pt=bx[2]); self.cue("work", 2, show=(ar[2], bx[3]), pt=bx[3]); self.cue("town", show=(ar[3], bx[4]), pt=bx[4]); self.cue("sticky", show=(m13[0],), pt=m13[0]); self.cue("gap", show=(m13[1],), pt=m13[1]); self.unpoint(.2)
        self.hold(.6)


class Curves(Free):
    """C3 (note 4; lab lesson 3 Watch screen; lecture 3.1 clip 3). Town sigma = eta = 1, k 1/12. Y 3, A 2, R 1: n 1, c 3, w 4, s 2, cost 3; yardstick 2 (Ann) or 1.5 (Ben).
    pi = 1/6 + 1/12 = .25. R 3: line up by .25. Joy 2 for one quarter: wanted 2, yardstick 1, natural rate 1. Festival 5.4: r^f 2.7, x 2.1, pi .4, R .6."""
    TITLE = "Sticky prices: count the rate once"
    REF = "3.1 c3"
    STEPS = [
        "Puzzle: one town, one formula, two answers.",
        "Slide 12: prices follow costs, and the loans are a cost.",
        "The cost of this town, calculated by hand.",
        "Pause: what went wrong for Ben?",
        "Ann: the yardstick at the normal interest rate.",
        "Ben: the yardstick at today's interest rate.",
        "For any town: the share of wages and the gap.",
        "Slide 12: the Phillips curve with a cost channel.",
        "The bank moves the curve itself.",
        "Slide 13: the IS curve with tastes and the state.",
        "One cheerful quarter, and the rate it needs.",
        "Slide 14: two equations, three unknowns.",
        "Now you know where the rate belongs.",
    ]
    SAY = [
        "Ann and Ben measure the same town, in the same quarter. They want to know how dear it is to make a cup of coffee. Both use the same formula, from slide twelve. Ann says: costs are three percent above normal. Ben says: four percent. They can't both be right. So who made a mistake? And where?",
        "First, why does it matter? Prices are sticky again. In each quarter, only one café in four may change its price. As in part two, inflation today is expected inflation, plus k, times real marginal cost. In our town, k is one twelfth. New is what's inside the cost. There's the share of wages, as before. And there's the gross interest rate, because firms borrow the wages. So if the cost is wrong, inflation is wrong, too.",
        "So let's find the cost by hand. Output is three percent above normal. The machines are two percent better. So people work one percent more. And they eat three percent more. In our town, they want to be paid for both. One plus three: they ask for four percent more. But each hour also makes two percent more. So the share of wages goes up by four minus two: two percent. And the loans? The gross rate is one percent above normal. Two plus one is three. So the true cost is three percent above normal.",
        "So Ann is right. But Ben looked at the same town. Output three, machines two, rate one. And he used the same formula. Here it is: two times the output gap, plus the gross interest rate. The two is sigma plus eta. Sigma says how fast a basket loses its worth. Eta says how fast work gets harder. Here, both are one. And the gap says how far output is from a yardstick: what the town would make with free prices. And here they differ. Ann measures the yardstick at the normal interest rate. Ben measures it at today's rate. Why does that give him one percent too much? Pause, and think.",
        "Here's Ann. At the normal rate, only the machines count. One half, times two times two. So her yardstick is two percent. Output is three percent. So her gap is one. Two times one is two. Plus one for the loans, and that's three. It fits.",
        "And here's Ben. He takes slide eleven, with today's rate in it. One half, times four minus one. So his yardstick is one point five. Output is three. So his gap is one point five, too. And two times one point five is three. Stop! That's already the true cost. The high rate has lowered his yardstick. So the loans are already in his gap. And now he adds them again. That's four. He has counted the rate twice.",
        "Now for any town. The share of wages is the real wage, minus productivity. And the real wage? People ask for more if they work more. That's eta. And if they eat more. That's sigma. And they ask for less, if baskets give more joy. Work is output, minus productivity. Consumption is output, plus the households' share. Put both in, and collect. First comes output, times sigma plus eta. Then comes a bracket: machines, the state, and tastes. It's the bracket of slide eleven. But look: there's no interest rate in it. So this is the yardstick at the normal rate. And the share of wages is sigma plus eta, times the gap.",
        "Put this into the first line, and you get slide twelve. Expected inflation. Plus k, times sigma plus eta, times the gap. All of this is part two. And then, plus k, times the gross interest rate. That's new. In our town, the gap is one, and the rate is one. So inflation is one sixth, plus one twelfth. That's zero point two five. And by hand? One twelfth of three percent. The same.",
        "Let's draw it. Inflation, against the output gap. In part two, a higher rate moved the town only along this line: less spending, a lower gap, less inflation. Now take a rate three percent above normal. The whole line moves up, by three times one twelfth. That's zero point two five. So even with a gap of zero, prices rise. The bank's own rate pushes the curve.",
        "The other curve is the IS curve. Slide thirteen takes the Euler equation, and adds tastes and the state. Output today is expected output, minus the real rate, divided by sigma. That's part two. Then, plus the joy of today, compared with tomorrow, divided by sigma, too. And minus the households' share, compared with tomorrow. If the state takes more today, this share is low, and output is high. But the loans for wages aren't here. They matter for firms, not for savers.",
        "Take one cheerful quarter. Today, a basket gives two percent more joy. Tomorrow, all is normal again. At a normal real rate, people want to buy two percent more. But they're also ready to work more. So the yardstick goes up by one half of two: one percent. The gap is two minus one. Which real rate closes it? In our town, each point on the rate takes one percent off what people buy. So one point above normal is enough: one minus one is zero. This is the natural rate. In part two, we moved it with machines. Now tastes and the state move it, too.",
        "Now count. There are two equations. But there are three unknowns: the gap, inflation, and the rate. So one line is missing: the rule of the central bank. Say, one point five times inflation. Now the town has an answer. Take a bigger festival, with a natural rate of two point seven. Here's the answer: a gap of two point one, inflation of zero point four, and a rate of zero point six. Let's check. Two point seven, minus zero point six, is two point one. One sixth of two point one, plus one twelfth of zero point six, is zero point four. And one point five times zero point four is zero point six. All three lines fit.",
        "So what was Ben's mistake? He put the rate into the yardstick, and then added it again. Keep the yardstick at the normal rate. Then the rate has its own place in the Phillips curve, with a plus. Now the bank's rate has two effects. It lowers the gap, and that pulls inflation down. And it makes loans dearer, and that pushes inflation up. Which one wins? That's the next topic.",
    ]

    def pc(self, size=56):
        """pi = pi' + k(sigma+eta) x + k R, coloured."""
        m = M("\\pi_t", "=", "\\beta E_t\\pi_{t+1}", "+", "k(\\sigma+\\eta)", "\\,x_t", "+", "k\\hat R_t", size=size)
        m[0].set_color(BLUE_); m[5].set_color(WARM); m[7].set_color(RED_); return m

    def person(self, name, col):
        return VGroup(Circle(radius=.24, color=col, fill_color=col, fill_opacity=1), RoundedRectangle(width=.7, height=.62, corner_radius=.2, color=col, fill_color=col, fill_opacity=1).shift(DOWN * .6), T(name, 30, col).shift(DOWN * 1.25))

    def ledger(self, col, rows, x=-.4):
        """Five lines 'word  sum = result' for Ann's and Ben's way."""
        out = []
        for i, (word, s, r) in enumerate(rows):
            y = 1.35 - .95 * i
            m = M(s, "=", r, size=50); m[2].set_color(col); left(m, x, y); out.append((left(T(word, 30, SOFT), -5.0, y), m))
        return out

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        pa, pb = at(self.person("Ann", OK), -4.6, .6), at(self.person("Ben", ORANGE_), 1.6, .6); va, vb = at(T("+3%", 64, OK), -2.5, .8), at(T("+4%", 64, ORANGE_), 3.7, .8)
        f1 = at(T("cost of a cup, from normal: one town, one formula", 30, SOFT), 0, 1.9); q1 = at(T("Who made a mistake? And where?", 38, WARM), 0, -2.2)
        self.play(*self.step(1), run_time=.4)
        self.cue("Ann", show=(pa,)); self.cue("Ben", show=(pb,)); self.cue("dear", show=(f1,), pt=f1); self.cue("three", show=(va,), pt=va); self.cue("four", show=(vb,), pt=vb); self.cue("mistake", show=(q1,), pt=q1)
        self.hold()

        # ---- 2. prices follow costs ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        s2 = at(T("1 café in 4 may change its price", 30, SOFT), 0, 1.8); e2 = at(M("\\pi_t", "=", "\\beta E_t\\pi_{t+1}", "+", "k", "\\,\\hat\\varphi_t", size=66), 0, .75); e2[0].set_color(BLUE_); e2[5].set_color(WARM)
        k2 = at(M("k=\\tfrac1{12}", size=46), 4.9, .75); h2 = at(M("\\hat\\varphi_t", "=", "\\hat s_t", "+", "\\hat R_t", size=66), 0, -.9); h2[0].set_color(WARM); h2[2].set_color(ORANGE_); h2[4].set_color(RED_)
        l2 = [T("share of wages", 28, ORANGE_).next_to(h2[2], DOWN, buff=.45).shift(LEFT * .8), T("gross rate", 28, RED_).next_to(h2[4], DOWN, buff=.4).shift(RIGHT * .9)]; n2 = at(T("φ: real marginal cost    hat: percent from normal", 26, SOFT), 0, -2.9)
        self.cue("one", show=(s2,), pt=s2); self.cue("inflation", show=(e2[:2],), pt=e2[0]); self.cue("expected", show=(e2[2],), pt=e2[2]); self.cue("k", show=(e2[3:5],), pt=e2[4]); self.cue("cost", show=(e2[5], n2), pt=e2[5]); self.cue("twelfth", show=(k2,), pt=k2); self.cue("inside", show=(h2[:2],), pt=h2[0]); self.cue("share", show=(h2[2], l2[0]), pt=h2[2]); self.cue("gross", show=(h2[3:], l2[1]), pt=h2[4]); self.cue("wrong", pt=h2[0]); self.cue("wrong", 2, pt=e2[0])
        self.hold()

        # ---- 3. by hand ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        g3 = [at(M("\\hat Y=3", size=48), -5.2, 1.75), at(M("\\hat A=2", size=48), -5.2, .95), at(M("\\hat R=1", size=48), -5.2, .15)]; g3[2].set_color(RED_); gl = [T(s, 24, SOFT).next_to(m, DOWN, buff=.2) for s, m in zip(("output", "machines", "gross rate"), g3)]
        for j, (m, l) in enumerate(zip(g3, gl)): VGroup(m, l).move_to([-5.3, 1.45 - 1.35 * j, 0])
        R3 = []
        for i, (w, s, r, c) in enumerate((("work", "3-2", "1", INK), ("baskets eaten", "\\hat C=\\hat Y", "3", INK), ("wage they ask", "1+3", "4", ORANGE_), ("share of wages", "4-2", "2", ORANGE_), ("cost", "2+1", "3", WARM))):
            y = 1.6 - .9 * i; m = M(s, "=", r, size=52); left(m, 2.2, y); m[2].set_color(c); R3.append((left(T(w, 32, SOFT if i < 4 else WARM), -2.6, y), m))
        self.cue("three", show=(g3[0], gl[0]), pt=g3[0]); self.cue("two", show=(g3[1], gl[1]), pt=g3[1]); self.cue("one", show=R3[0], pt=R3[0][1][2], inputs=(g3[0], g3[1])); self.cue("eat", show=R3[1], pt=R3[1][1][2], inputs=(g3[0],)); self.cue("One", 2, show=(R3[2][0], R3[2][1][:1]), pt=R3[2][1][0], inputs=(R3[0][1][2], R3[1][1][2])); self.cue("four", show=(R3[2][1][1:],), pt=R3[2][1][2], inputs=(R3[2][1][0],)); self.cue("hour", pt=g3[1])
        self.cue("share", show=(R3[3][0],)); self.cue("four", 2, show=(R3[3][1],), pt=R3[3][1][2], inputs=(R3[2][1][2], g3[1])); self.cue("gross", show=(g3[2], gl[2]), pt=g3[2]); self.cue("Two", 5, show=R3[4], pt=R3[4][1][2], inputs=(R3[3][1][2], g3[2])); self.cue("true", pt=R3[4][1][2])
        self.hold()

        # ---- 4. pause ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        v4 = VGroup(M("\\hat Y=3", size=46), M("\\hat A=2", size=46), M("\\hat R=1", size=46, color=RED_)).arrange(DOWN, buff=.4); at(v4, -6.0, .75); t4 = [T(w, 24, SOFT).next_to(m, DOWN, buff=.06) for w, m in zip(("output", "machines", "gross rate"), v4)]
        for k, (m, l) in enumerate(zip(v4, t4)): VGroup(m, l).move_to([-5.9, 1.65 - 1.1 * k, 0])
        f4 = at(M("\\hat\\varphi", "=", "2", "\\times\\,\\text{gap}", "+", "\\hat R", size=60), -1.5, 1.6); f4[0].set_color(WARM); f4[5].set_color(RED_); g4 = at(M("\\text{gap}", "=", "\\hat Y", "-", "\\hat Y^f", size=54), -1.5, .6); g4[4].set_color(BLUE_); y4 = at(T("yardstick: output with free prices", 27, BLUE_), -1.5, -.15)
        z4 = [left(T("2 = σ + η", 30, INK), 1.9, 1.65), left(T("σ = 1: a basket loses its worth", 25, SOFT), 1.9, .95), left(T("η = 1: work gets harder", 25, SOFT), 1.9, .4)]
        a4 = at(VGroup(T("Ann: yardstick at", 31, OK), T("the normal rate (rate 0)", 31, OK)).arrange(DOWN, buff=.1), -3.3, -1.45); b4 = at(VGroup(T("Ben: yardstick at", 31, ORANGE_), T("today's rate (rate 1)", 31, ORANGE_)).arrange(DOWN, buff=.1), 3.3, -1.45)
        self.cue("Output", show=(v4[0], t4[0]), pt=v4[0]); self.cue("machines", show=(v4[1], t4[1]), pt=v4[1]); self.cue("rate", show=(v4[2], t4[2]), pt=v4[2]); self.cue("two", 2, show=(f4[:4],), pt=f4[2:4]); self.cue("interest", show=(f4[4:],), pt=f4[5]); self.cue("sigma", show=(z4[0],), pt=f4[2], inputs=(z4[0],)); self.cue("sigma", 2, show=(z4[1],), pt=z4[1]); self.cue("eta", 2, show=(z4[2],), pt=z4[2])
        self.cue("gap", 2, show=(g4[:4],), pt=g4[0]); self.cue("yardstick", show=(g4[4], y4), pt=g4[4]); self.cue("Ann", 2, show=(a4,), pt=a4); self.cue("Ben", 2, show=(b4,), pt=b4); self.hold(-.3); self.unpoint(.1); self.countdown(3, [0, -2.85, 0])

        # ---- 5. Ann ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        who = at(self.person("Ann", OK), -6.1, .9); gv = at(VGroup(M("\\hat Y=3", size=44), M("\\hat A=2", size=44), M("\\hat R=1", size=44, color=RED_)).arrange(DOWN, buff=.35), 5.7, .7); tr = at(T("by hand: 3", 30, WARM), 5.6, -1.5)
        A5 = self.ledger(OK, (("yardstick", "\\tfrac12\\,(2\\times2)", "2"), ("gap", "3-2", "1"), ("2 × gap", "2\\times1", "2"), ("plus the rate", "2+1", "3"))); key = at(M("\\text{yardstick}=(1+\\eta)\\hat A/(\\sigma+\\eta),\\quad\\sigma=\\eta=1", size=34, color=SOFT), -.3, -3.2)
        self.cue("Ann", show=(who, gv, tr), pt=who); self.cue("machines", pt=gv[1]); self.cue("half", show=(A5[0][0], A5[0][1][0], key), pt=A5[0][1][0], inputs=(gv[1],)); self.cue("yardstick", show=(A5[0][1][1:],), pt=A5[0][1][2], inputs=(A5[0][1][0],)); self.cue("three", pt=gv[0]); self.cue("gap", show=A5[1], pt=A5[1][1][2], inputs=(gv[0], A5[0][1][2])); self.cue("Two", 4, show=A5[2], pt=A5[2][1][2], inputs=(A5[1][1][2],)); self.cue("loans", show=A5[3], pt=A5[3][1][0], inputs=(gv[2],)); self.cue("three", 2, pt=A5[3][1][2], inputs=(A5[3][1][0],)); self.cue("fits", pt=A5[3][1][2], inputs=(tr,))
        self.hold()

        # ---- 6. Ben ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        who = at(self.person("Ben", ORANGE_), -6.1, .9); gv = at(VGroup(M("\\hat Y=3", size=44), M("\\hat A=2", size=44), M("\\hat R=1", size=44, color=RED_)).arrange(DOWN, buff=.35), 5.7, .7); tr = at(T("by hand: 3", 30, WARM), 5.6, -1.5)
        B6 = self.ledger(ORANGE_, (("yardstick", "\\tfrac12\\,(2\\times2-1)", "1.5"), ("gap", "3-1.5", "1.5"), ("2 × gap", "2\\times1.5", "3"), ("plus the rate", "3+1", "4"))); B6[3][1][2].set_color(BAD); key = at(M("\\text{yardstick}=\\big[(1+\\eta)\\hat A-\\hat R\\big]/(\\sigma+\\eta),\\quad\\sigma=\\eta=1", size=34, color=SOFT), -.3, -3.2)
        w6 = at(T("the rate is in the yardstick, and it is added again", 30, BAD), 0, -2.5)
        self.cue("Ben", show=(who, gv, tr), pt=who); self.cue("rate", pt=gv[2]); self.cue("half", show=(B6[0][0], B6[0][1][0], key), pt=B6[0][1][0], inputs=(gv[1], gv[2])); self.cue("yardstick", show=(B6[0][1][1:],), pt=B6[0][1][2], inputs=(B6[0][1][0],)); self.cue("three", pt=gv[0]); self.cue("gap", show=B6[1], pt=B6[1][1][2], inputs=(gv[0], B6[0][1][2])); self.cue("two", show=B6[2], pt=B6[2][1][2], inputs=(B6[1][1][2],)); self.cue("true", pt=B6[2][1][2], inputs=(tr,)); self.cue("lowered", pt=B6[0][1][2], inputs=(gv[2],)); self.cue("already", 2, pt=B6[1][1][2]); self.cue("adds", show=(B6[3][0], B6[3][1][0]), pt=B6[3][1][0], inputs=(gv[2],)); self.cue("four", 2, show=(B6[3][1][1:],), pt=B6[3][1][2], inputs=(B6[3][1][0],)); self.cue("twice", show=(w6,), pt=w6)
        self.hold()

        # ---- 7. letters ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        a7 = left(M("\\hat s", "=", "\\hat w", "-", "\\hat A", size=52), -6.4, 1.75); b7 = left(M("\\hat w", "=", "\\eta\\hat N", "+\\sigma\\hat C", "-\\hat\\xi", size=52), -2.4, 1.75); c7 = [left(M("\\hat N=\\hat Y-\\hat A", size=44), 3.2, 1.95), left(M("\\hat C=\\hat Y+\\hat\\gamma", size=44), 3.2, 1.3)]
        d7 = left(M("\\hat s", "=", "\\eta(\\hat Y-\\hat A)", "+\\sigma(\\hat Y+\\hat\\gamma)", "-\\hat\\xi", "-\\hat A", size=50), -6.4, .5); e7 = left(M("\\hat s", "=", "(\\sigma+\\eta)\\hat Y", "-", "\\big[(1+\\eta)\\hat A-\\sigma\\hat\\gamma+\\hat\\xi\\big]", size=50), -6.4, -.6)
        for m in (a7, b7, d7, e7): m[0].set_color(ORANGE_)
        e7[2].set_color(WARM); e7[4].set_color(BLUE_); n7 = T("slide 11's bracket, but no rate", 27, BLUE_).next_to(e7[4], DOWN, buff=.18); f7 = at(M("\\hat s", "=", "(\\sigma+\\eta)", "\\big(\\hat Y-\\hat Y^f\\big)", size=58), -1.2, -2.35); f7[0].set_color(ORANGE_); f7[3].set_color(WARM); m7 = left(T("at the normal rate", 27, BLUE_), 2.5, -2.35)
        k7 = VGroup(T("s: share of wages   w: real wage   A: machines   N: work   C: baskets eaten   Y: output", 24, SOFT), T("ξ: joy   γ: households' share   η: work gets harder   σ: a basket loses its worth", 24, SOFT)).arrange(DOWN, buff=.1); at(k7, 0, -3.3)
        self.cue("share", show=(a7, k7), pt=a7[0]); self.cue("wage", 2, show=(b7[0], b7[1]), pt=b7[0]); self.cue("work", show=(b7[2],), pt=b7[2]); self.cue("eta", pt=b7[2][0]); self.cue("eat", show=(b7[3],), pt=b7[3]); self.cue("sigma", pt=b7[3][1]); self.cue("less", show=(b7[4],), pt=b7[4]); self.cue("Work", 2, show=(c7[0],), pt=c7[0]); self.cue("Consumption", show=(c7[1],), pt=c7[1]); self.until("Put", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(VGroup(a7, b7, *c7), d7), run_time=.8); self.until("First", offset=-.1); self.play(TransformFromCopy(VGroup(d7[0], d7[1]), VGroup(e7[0], e7[1])), TransformFromCopy(VGroup(d7[2], d7[3]), e7[2]), run_time=.7); self.point(e7[2]); self.until("bracket", offset=-.3); self.play(FadeIn(e7[3]), TransformFromCopy(VGroup(d7[4], d7[5]), e7[4]), run_time=.6); self.point(e7[4]); self.cue("no", show=(n7,), pt=n7); self.cue("normal", show=(m7,), pt=m7); self.until("share", 3, offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(e7, f7), run_time=.7); self.point(f7)
        self.hold()

        # ---- 8. slide 12 ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        o8 = at(M("\\pi_t", "=", "\\beta E_t\\pi_{t+1}", "+", "k", "\\big(", "\\hat s_t", "+", "\\hat R_t", "\\big)", size=52), -1.7, 1.7); o8[0].set_color(BLUE_); o8[6].set_color(ORANGE_); o8[8].set_color(RED_); u8 = at(M("\\hat s_t=(\\sigma+\\eta)x_t", size=44, color=ORANGE_), 4.8, 1.7); p8 = at(self.pc(64), 0, .3); b8 = [T("Part 2", 28, SOFT).next_to(p8[2:6], DOWN, buff=.35), T("new", 30, RED_).next_to(p8[7], DOWN, buff=.3)]
        g8 = at(M("x=1,\\quad\\hat R=1", size=44, color=SOFT), -4.8, -1.75); r8 = at(M("\\pi", "=", "\\tfrac16\\times1", "+", "\\tfrac1{12}\\times1", "=", "0.25", size=54), 1.2, -1.75); r8[0].set_color(BLUE_); r8[2].set_color(WARM); r8[4].set_color(RED_); r8[6].set_color(BLUE_); h8 = at(M("\\text{by hand: }", "\\tfrac1{12}\\times3", "=", "0.25", size=46), 1.2, -2.75); k8 = at(M("k(\\sigma+\\eta)=\\tfrac{2}{12}=\\tfrac16", size=38, color=SOFT), -4.8, -2.6)
        self.cue("first", show=(o8,), pt=o8); self.play(FadeIn(u8), run_time=.15); self.until("Expected", offset=-.2); self.unpoint(.1); self.play(TransformFromCopy(o8[:3], p8[:3]), run_time=.4); self.point(p8[2], run_time=.2); self.until("k", offset=-.1); self.play(FadeIn(p8[3]), TransformFromCopy(VGroup(o8[4], u8), p8[4:6]), run_time=.5); self.point(p8[4:6]); self.cue("part", show=(b8[0],), pt=p8[2:6]); self.until("k", 2, offset=-.3); self.play(FadeIn(p8[6]), TransformFromCopy(o8[8], p8[7]), run_time=.4); self.point(p8[7]); self.cue("new", show=(b8[1],)); self.cue("one", show=(g8, k8), pt=g8); self.cue("sixth", show=(r8[:3],), pt=r8[2], inputs=(g8,)); self.cue("twelfth", show=(r8[3:5],), pt=r8[4], inputs=(g8,)); self.cue("zero", show=(r8[5:],), pt=r8[6], inputs=(r8[2], r8[4])); self.cue("twelfth", 2, show=(h8,), pt=h8[1]); self.cue("same", pt=h8[3], inputs=(r8[6],))
        self.hold()

        # ---- 9. graph ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        cx, cy, ux, uy = -2.4, -1.15, .95, 2.6
        def p(x, v): return np.array([cx + ux * x, cy + uy * v, 0])
        ax = VGroup(Line(p(-3.9, 0), p(3.9, 0), color=SOFT, stroke_width=3), Line(p(0, -.72), p(0, 1.05), color=SOFT, stroke_width=3)); al = [T("output gap", 26, SOFT).move_to(p(3.1, -.16)), T("inflation", 26, SOFT).move_to(p(-.85, .98))]
        L0 = Line(p(-3.6, -.6), p(3.6, .6), color=BLUE_, stroke_width=6); L1 = Line(p(-3.6, -.35), p(3.6, .85), color=RED_, stroke_width=6); gh = DashedLine(p(-3.6, -.6), p(3.6, .6), color=BLUE_, stroke_width=4); n0 = T("rate normal", 27, BLUE_).move_to(p(3.45, .16)); n1 = T("rate +3", 27, RED_).move_to(p(2.5, .92)); d = Dot(p(2, 1 / 3), radius=.11, color=WARM); d0 = Dot(p(0, .25), radius=.12, color=WARM)
        v9 = at(M("\\tfrac1{12}\\times3", "=", "0.25", size=50), 4.9, .2); v9[2].set_color(RED_); g9 = at(T("gap 0, prices rise", 30, WARM), 4.7, -.9); z9 = at(M("x=0,\\ \\ \\pi=0.25", size=42, color=WARM), 4.7, -1.6)
        self.cue("draw", show=(ax, *al)); self.cue("gap", pt=al[0]); self.cue("line", show=(L0, n0, d), pt=n0); self.until("less", offset=-.1); self.unpoint(.1); self.play(MoveAlongPath(d, Line(p(2, 1 / 3), p(-1.5, -.25))), run_time=1.3); self.until("three", offset=-.1); self.play(FadeOut(d), FadeOut(n0), run_time=.2); self.until("whole", offset=-.1); self.add(gh); self.play(Transform(L0, L1), FadeIn(n1), run_time=.8); self.cue("twelfth", show=(v9[0],), pt=v9[0]); self.cue("zero", show=(v9[1:],), pt=v9[2], inputs=(v9[0],)); self.cue("even", show=(d0, g9, z9), pt=d0); self.cue("rise", pt=z9); self.cue("pushes", pt=n1)
        self.hold()

        # ---- 10. IS ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        y10 = left(M("\\hat Y_t", "=", "E_t\\hat Y_{t+1}", "-\\tfrac1\\sigma", "\\big(\\hat R_t-E_t\\pi_{t+1}\\big)", size=54), -5.6, 1.4); z10 = left(M("+\\tfrac1\\sigma\\big(\\hat\\xi_t-E_t\\hat\\xi_{t+1}\\big)", "-\\big(\\hat\\gamma_t-E_t\\hat\\gamma_{t+1}\\big)", size=54), -4.3, -.1); y10[0].set_color(WARM); z10[0].set_color(ORANGE_); z10[1].set_color(OK)
        l10 = [left(T("Part 2", 30, SOFT), 4.6, 1.4), T("joy: today against tomorrow", 27, ORANGE_).next_to(z10[0], DOWN, buff=.25), T("households' share", 27, OK).next_to(z10[1], DOWN, buff=.25)]; s10 = at(M("\\text{the state takes more today: }", "\\hat\\gamma_t\\downarrow", "\\;\\Rightarrow\\;", "\\hat Y_t\\uparrow", size=44), 0, -1.95); s10[1].set_color(OK); s10[3].set_color(WARM); n10 = at(T("no loans for wages here: they are a cost of firms", 30, RED_), 0, -2.75); k10 = at(T("σ: how fast a basket loses its worth   R − Eπ: real rate", 26, SOFT), 0, -3.35)
        self.cue("Output", show=(y10[:2],), pt=y10[0]); self.cue("expected", show=(y10[2],), pt=y10[2]); self.cue("real", show=(y10[3:],), pt=y10[4]); self.cue("sigma", show=(k10,), pt=y10[3]); self.cue("part", show=(l10[0],)); self.cue("joy", show=(z10[0], l10[1]), pt=z10[0]); self.cue("households'", show=(z10[1], l10[2]), pt=z10[1]); self.cue("state", 2, show=(s10[:2],), pt=s10[1]); self.cue("high", show=(s10[2:],), pt=s10[3], inputs=(s10[1],)); self.cue("loans", show=(n10,), pt=n10)
        self.hold()

        # ---- 11. cheerful quarter ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        x0, u = -2.5, 2.1
        j11 = at(M("\\hat\\xi=2", "\\text{ today,}", "\\quad0\\text{ tomorrow}", size=46), 0, 1.75); j11[0].set_color(ORANGE_)
        def b11(y, v, c): return Rectangle(width=u * v, height=.72, fill_color=c, fill_opacity=.9, stroke_width=0).move_to([x0 + u * v / 2, y, 0]).set_z_index(-1)
        ro = []
        for y, w, v, c, s in ((.8, "people want to buy", 2, ORANGE_, "\\tfrac1\\sigma\\times2=2"), (-.15, "yardstick", 1, BLUE_, "\\tfrac12\\times2=1"), (-1.1, "gap", 1, WARM, "2-1=1")): bb = b11(y, v, c); ro.append((left(T(w, 30, SOFT), -6.4, y), bb, M(s, size=46).next_to(bb, RIGHT, buff=.3)))
        e11 = at(T("σ = 1, so 1 point on the real rate: people buy 1% less", 28, INK), 0, -2.05)
        r11 = at(M("\\hat r^f", "=", "+1", "\\text{ point}", size=54), -3.6, -2.9); r11[0].set_color(OK); r11[2].set_color(OK); z11 = at(M("1-1", "=", "0", size=50), .2, -2.9); c11 = at(T("natural rate: gap = 0", 28, OK), 3.9, -2.9)
        self.cue("two", show=(j11[:2],), pt=j11[0]); self.cue("Tomorrow", show=(j11[2],), pt=j11[2]); self.cue("buy", show=ro[0], pt=ro[0][2], inputs=(j11[0],)); self.cue("yardstick", show=ro[1], pt=ro[1][2], inputs=(j11[0],)); self.cue("gap", show=ro[2], pt=ro[2][2], inputs=(ro[0][2], ro[1][2])); self.cue("each", show=(e11,), pt=e11); self.cue("point", 2, show=(r11,), pt=r11[2], inputs=(ro[2][2],)); self.cue("minus", 2, show=(z11[0],), pt=z11[0], inputs=(ro[2][2], r11[2])); self.cue("zero", show=(z11[1:],), pt=z11[2], inputs=(z11[0],)); self.cue("natural", show=(c11,), pt=c11, inputs=(r11[2],))
        self.hold()

        # ---- 12. closed ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        E12 = [left(M("x", "=", "-(", "\\hat R", "-", "\\hat r^f", ")", size=50), -4.3, 1.55), left(M("\\pi", "=", "\\tfrac16", "x", "+\\tfrac1{12}", "\\hat R", size=50), -4.3, .6), left(M("\\hat R", "=", "1.5", "\\,\\pi", size=50), -4.3, -.35)]; CO = {"x": WARM, "\\pi": BLUE_, "\\,\\pi": BLUE_, "\\hat R": RED_, "\\hat r^f": OK}
        for m in E12:
            for q in m:
                if q.get_tex_string() in CO: q.set_color(CO[q.get_tex_string()])
        N12 = [left(T(s, 28, SOFT), -6.5, y) for s, y in (("IS curve", 1.55), ("Phillips", .6), ("the bank", -.35))]; A12 = [at(M(a, b, size=54), x, -2.3) for a, b, x in (("x=", "2.1", -1.4), ("\\pi=", "0.4", 1.8), ("\\hat R=", "0.6", 5.0))]; r12 = at(M("\\hat r^f=", "2.7", size=54), -4.8, -2.3); r12.set_color(OK); [a.set_color(c) for a, c in zip(A12, (WARM, BLUE_, RED_))]; n12 = at(T("σ = 1; tomorrow everything is normal; 3 unknowns: x, π, R", 26, SOFT), 0, -3.15)
        C12 = [left(M("2.7-0.6", "=", "2.1", size=46), 1.0, 1.55), left(M("\\tfrac16\\times2.1+\\tfrac1{12}\\times0.6", "=", "0.4", size=46), 1.0, .6), left(M("1.5\\times0.4", "=", "0.6", size=46), 1.0, -.35)]
        self.cue("two", show=(E12[0], E12[1], N12[0], N12[1])); self.cue("three", show=(n12,)); self.cue("gap", pt=E12[0][0]); self.cue("inflation", pt=E12[1][0]); self.cue("rate", pt=E12[1][5]); self.cue("rule", show=(E12[2], N12[2]), pt=E12[2]); self.cue("seven", show=(r12,), pt=r12); self.cue("gap", 2, show=(A12[0],), pt=A12[0]); self.cue("inflation", 3, show=(A12[1],), pt=A12[1]); self.cue("rate", 3, show=(A12[2],), pt=A12[2])
        self.cue("seven", 2, show=(C12[0][0],), pt=C12[0][0], inputs=(r12[1], A12[2][1])); self.cue("two", 5, show=(C12[0][1:],), pt=C12[0][2], inputs=(A12[0][1],)); self.cue("sixth", show=(C12[1][0],), pt=C12[1][0], inputs=(A12[0][1], A12[2][1]))
        self.cue("four", 2, show=(C12[1][1:],), pt=C12[1][2], inputs=(A12[1][1],)); self.cue("five", 2, show=(C12[2][0],), pt=C12[2][0], inputs=(A12[1][1],)); self.cue("six", 4, show=(C12[2][1:],), pt=C12[2][2], inputs=(A12[2][1],)); self.cue("fit", pt=VGroup(*C12))
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        b13 = at(T("Ben: the rate in the yardstick, and added again", 32, ORANGE_), 0, 1.9); p13 = at(self.pc(62), 0, .85); k13 = at(T("x: gap from the yardstick at the normal rate", 27, SOFT), 0, .05)
        g13 = [at(T("rate ↑   gap ↓", 32, WARM), -3.6, -1.1), at(T("inflation ↓", 36, OK), -3.6, -1.75), at(T("rate ↑   loans dearer", 32, RED_), 3.6, -1.1), at(T("inflation ↑", 36, BAD), 3.6, -1.75)]; q13 = at(T("Which one wins? Next: topic 3.2", 32, WARM), 0, -2.9)
        self.cue("Ben's", show=(b13,), pt=b13); self.cue("yardstick", 2, show=(p13[:7], k13), pt=p13[5]); self.cue("place", show=(p13[7],), pt=p13[7]); self.cue("gap", show=(g13[0],), pt=g13[0]); self.cue("down", show=(g13[1],), pt=g13[1]); self.cue("dearer", show=(g13[2],), pt=g13[2]); self.cue("up", show=(g13[3],), pt=g13[3]); self.cue("wins", show=(q13,), pt=q13); self.unpoint(.2)
        self.hold(.6)
