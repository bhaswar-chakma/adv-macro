"""Clips for topic 2.4 Marginal cost and flexible-price output. Kit: manim/kit.py (rules: _manim-rules.md). Render: see manim/t23.py.
C1 Cost -> site/media/t24-cost.mp4; C2 Hats -> site/media/t24-hats.mp4; C3 Gap -> site/media/t24-gap.mp4"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t21 import at, left, BLUE_, ORANGE_  # noqa: E402
from t23 import Household  # noqa: E402


class Cost(Household):
    """C1 (note 2-3; lab lesson 2 Watch screen; lecture 2.4 clip 1). Cafe W 20, Z 10, P 4: MC 2, phi .5; W 22 .55; Z 12 .42.
    Town Z 20, mu 2, chi 2, sigma = eta = 1: pays 10, asks 40 N^2 = 6.4, 10, 14.4; N .5. Z 24: pays 12, N .5, Y 12."""
    TITLE = "From one cup to a whole town"
    REF = "2.4 c1"
    STEPS = [
        "Puzzle: better machines everywhere. Does the town work more?",
        "Hours go in, cups come out: the production function.",
        "One more cup: what an hour costs, over what it makes.",
        "Slide 24: the cheapest way to make the cups.",
        "The multiplier φ is the real marginal cost.",
        "What moves φ, and what does not.",
        "If all prices are free, the markup fixes the real wage.",
        "The town: what firms pay, what people ask.",
        "Pause: how much will this town work?",
        "Slide 25: what firms pay equals what people ask.",
        "The new machines arrive.",
        "Now you know what decides output when prices are free.",
    ]
    SAY = [
        "A barista earns twenty euros an hour, and makes ten cups of coffee in that hour. Now a better machine arrives, everywhere in town. The same hour makes twenty percent more. Here's the question. When all prices have settled, will the people in this town work more? And how much more will they produce?",
        "Start with one cafe. Hours go in, cups come out. One hour makes ten cups. Two hours, twenty. Four hours, forty. Twice the work, twice the cups. Slide twenty-four writes it in one line: output equals Z, times N. N is the hours of work. And Z is productivity: cups per hour.",
        "So what does one more cup cost? An hour makes ten cups, so one cup takes a tenth of an hour. And an hour costs twenty euros. So one more cup costs twenty over ten: two euros. Now count in cups, instead of euros. A cup sells for four euros. So one more cup costs two over four: half a cup. This is real marginal cost. The slides call it fie.",
        "Slide twenty-four gets there with a Lagrangian. The goal: make the wage bill small. That's the real wage, times the hours. The rule: the cups must be made. This bracket holds the cups that are still missing. And each missing cup is charged at the price fie.",
        "Now change the hours a little. The first part has the slope W over P. The second part has the slope minus fie, times Z. At the lowest cost, the sum is zero. Move fie Z to the other side. Then divide by Z. So fie is the real wage, divided by productivity. Check it with the cafe. The real wage is twenty over four: five cups. And five over ten is one half, as before.",
        "What moves it? Take the cost of a cup in euros: W over Z. Divide it by the price, and you have fie. Now raise the wage to twenty-two euros, and fie goes up, to zero point five five. Or bring in the new machine, with twelve cups an hour. Then fie falls, to zero point four two. But look at what's missing: the number of cups. For one small cafe, the first cup and the last cup cost the same.",
        "Now let every firm in town change its price at any time. They're all alike, so they all charge the same price. The relative price is one. And from topic two point one, the best relative price is the markup, times fie. So fie must be one over the markup. Now put in what fie is. Multiply by Z. The real wage is Z, divided by the markup. With a markup of two, the worker gets half of what the hour makes.",
        "Now the whole town. If people worked all of their time, they would make twenty baskets. So firms pay twenty over two: ten baskets. And what do people ask? The harm of a bit more work, two times N, divided by the worth of a basket, one over C. But they consume what they make. So C is twenty times N. Put it in. They ask for forty, times N squared.",
        "Let's try some numbers. If they work forty percent of their time, they ask for six point four baskets, and the firms pay ten. If they work sixty percent, they ask for fourteen point four. The firms still pay ten. So how much will this town work? Pause, and think.",
        "One half. There, they ask for ten, and the firms pay ten. This is slide twenty-five. What firms pay equals what people ask. But why not zero point six? Then fie would be fourteen point four, over twenty: zero point seven two. That's above one half. So every firm raises its price. The real wage shrinks, and people work less, until fie is back at one half.",
        "And now, the new machines. Productivity goes from twenty to twenty-four. So firms pay twelve baskets, instead of ten. Do people work more? Test one half again. They make twelve baskets, and consume them. They ask for two, times zero point five, times twelve: twelve. That's exactly what the firms pay. So work stays at one half, and output is twelve, instead of ten.",
        "So the town doesn't work more. Higher pay pulls people to work, and being richer pulls them back. With sigma equal to one, the two cancel. But the town makes twenty percent more, because every hour makes more. And did you notice? Money and the interest rate were nowhere in these equations. Next: how to say all this in percent.",
    ]

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        w1 = at(VGroup(T("€20", 60), T("an hour", 26, SOFT)).arrange(DOWN, buff=.15), -4.8, 1.0); z1 = at(VGroup(T("10 cups", 60, BLUE_), T("an hour", 26, SOFT)).arrange(DOWN, buff=.15), -.6, 1.0)
        m1 = at(VGroup(T("+20%", 60, OK), T("everywhere in town", 26, SOFT)).arrange(DOWN, buff=.15), 4.3, 1.0); ar = Arrow([1.3, 1.25, 0], [2.7, 1.25, 0], color=SOFT, buff=.05)
        q1 = at(T("more work: ?", 42, WARM), -3.0, -1.6); q2 = at(T("more output: ?", 42, WARM), 3.0, -1.6)
        self.play(*self.step(1), run_time=.4)
        self.cue("twenty", show=(w1,), pt=w1[0]); self.cue("ten", show=(z1,), pt=z1[0]); self.cue("machine", show=(ar,)); self.cue("percent", show=(m1,), pt=m1[0]); self.cue("work", show=(q1,), pt=q1); self.cue("produce", show=(q2,), pt=q2)
        self.hold()

        # ---- 2. production function ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        t = Table([["\\text{hours}", "\\text{cups}"], ["1", "10"], ["2", "20"], ["4", "40"]], widths=[2.4, 2.4], row_h=.95, size=56, head_size=40); at(t, -3.6, -.5); K = t.cells; self.rows(t, 1, 2, 3)
        f2 = at(M("c_{jt}", "=", "Z_t", "\\times", "N_{jt}", size=72), 3.0, .6); f2[2].set_color(OK); f2[4].set_color(BLUE_)
        l2 = [T("cups", 28, SOFT), T("cups per hour", 28, OK), T("hours", 28, BLUE_)]; l2[0].next_to(f2[0], DOWN, buff=.5); l2[1].next_to(f2[2], DOWN, buff=1.05); l2[2].next_to(f2[4], DOWN, buff=.5)
        self.cue("Hours", rt=.1); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.2); self.add(t)
        for r, (w, o) in enumerate((("One", 2), ("Two", 1), ("Four", 1)), 1):
            self.until(w, o, offset=-.1); self.lit(K[r][0], K[r][1]); self.point(K[r][1], inputs=(K[r][0],))
        self.cue("Twice", pt=VGroup(K[2][0], K[3][0])); self.cue("twice", 2, pt=VGroup(K[2][1], K[3][1])); self.cue("output", show=(f2[:2], l2[0]), pt=f2[0]); self.cue("Z", show=(f2[2:],), pt=f2[2]); self.cue("N", 2, show=(l2[2],), pt=f2[4]); self.cue("Z", 2, show=(l2[1],), pt=f2[2], inputs=(K[1][1],))
        self.hold()

        # ---- 3. one more cup ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        a3 = at(T("10 cups an hour", 32, BLUE_), -4.6, 1.6); b3 = at(T("€20 an hour", 32), 0, 1.6); c3 = at(T("a cup sells for €4", 32), 4.6, 1.6); a4 = at(M("\\text{one cup}=\\frac{1}{10}\\text{ hour}", size=40), -4.6, .7)
        e3 = at(M("\\text{one more cup}", "=", "\\frac{20}{10}", "=", "2", "\\text{ euros}", size=58), 0, -.6); e3[4].set_color(WARM); g3 = at(M("\\varphi", "=", "\\frac{2}{4}", "=", "0.5", "\\text{ cups}", size=58), 0, -2.2); g3[4].set_color(WARM); n3 = at(T("φ: real marginal cost", 28, SOFT), 0, -3.2)
        self.cue("ten", show=(a3,), pt=a3); self.cue("tenth", show=(a4,), pt=a4, inputs=(a3,)); self.cue("twenty", show=(b3,), pt=b3); self.cue("twenty", 2, show=(e3[:3],), pt=e3[2], inputs=(b3, a3)); self.cue("two", show=(e3[3:],), pt=e3[4], inputs=(e3[2],)); self.cue("four", show=(c3,), pt=c3); self.cue("two", 2, show=(g3[2],), pt=g3[2], inputs=(e3[4], c3)); self.cue("half", show=(g3[3:],), pt=g3[4], inputs=(g3[2],)); self.cue("real", show=(n3,), pt=n3); self.cue("fie", show=(g3[:2],), pt=g3[0])
        self.hold()

        # ---- 4. Lagrangian ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        L = at(M("\\min_{N_{jt}}", "\\frac{W_t}{P_t}", "N_{jt}", "+", "\\varphi_t", "\\left(c_{jt}-Z_tN_{jt}\\right)", size=66), 0, .5); L[4].set_color(WARM); L[5].set_color(BLUE_)
        k1 = T("real wage", 26, SOFT).next_to(L[1], UP, buff=.25); k2 = T("hours", 26, SOFT).next_to(L[2], DOWN, buff=.55); k3 = T("cups still missing", 28, BLUE_).next_to(L[5], DOWN, buff=.4); k4 = T("price of a missing cup", 28, WARM).next_to(L[4], DOWN, buff=1.35)
        go = at(T("goal: a small wage bill", 32), -3.3, -2.5); ru = at(T("rule: make the cups", 32), 3.3, -2.5)
        self.cue("goal", show=(go, L[0]), pt=go); self.cue("real", show=(L[1], k1), pt=L[1]); self.cue("hours", show=(L[2], k2), pt=L[2]); self.cue("rule", show=(ru,), pt=ru); self.cue("bracket", show=(L[3], L[5]), pt=L[5]); self.cue("missing", show=(k3,), pt=k3); self.cue("charged", show=(L[4], k4), pt=L[4])
        self.hold()

        # ---- 5. first-order condition ----
        self.play(*self.step(5), FadeOut(VGroup(k1, k2, k3, k4, go, ru)), *([FadeOut(self.ptr)] if self.ptr else []), L.animate.scale(.72).move_to([0, 1.65, 0]), run_time=.6); self.ptr = None
        s1 = at(M("\\frac{W_t}{P_t}", "-", "\\varphi_t", "Z_t", "=", "0", size=52), -3.7, .2); s2 = at(M("\\varphi_t", "Z_t", "=", "\\frac{W_t}{P_t}", size=52), -3.7, -1.35); s3 = at(M("\\varphi_t", "=", "\\frac{W_t/P_t}{Z_t}", size=66), 2.4, .1); s3[2].set_color(INK)
        for m in (s1[2], s2[0], s3[0]): m.set_color(WARM)
        c5 = at(M("\\frac{20}{4}", "=", "5", size=48), .7, -1.9); d5 = at(M("\\varphi", "=", "\\frac{5}{10}", "=", "0.5", size=48), 4.1, -1.9); d5[4].set_color(WARM); r5 = at(T("café: wage €20, a cup €4, 10 cups an hour", 26, SOFT), 0, -3.15)
        self.cue("slope", show=(s1[0],), pt=s1[0], inputs=(L[1],)); self.cue("minus", show=(s1[1:4],), pt=s1[1:4], inputs=(L[4], L[5])); self.cue("sum", show=(s1[4:],), pt=s1[5]); self.until("Move", offset=-.1); self.unpoint(.1)
        self.play(TransformFromCopy(s1[2], s2[0]), TransformFromCopy(s1[3], s2[1]), TransformFromCopy(s1[4], s2[2]), TransformFromCopy(s1[0], s2[3]), run_time=.8); self.point(s2[:2]); self.until("divide", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(s2[0], s3[0]), TransformFromCopy(s2[2], s3[1]), TransformFromCopy(VGroup(s2[3], s2[1]), s3[2]), run_time=.8); self.cue("fie", 3, pt=s3[0]); self.cue("real", pt=s3[2][:5]); self.cue("productivity", pt=s3[2][6:])
        self.cue("cafe", show=(r5,), pt=r5); self.cue("twenty", show=(c5[0],), pt=c5[0]); self.cue("five", show=(c5[1:],), pt=c5[2], inputs=(c5[0],)); self.cue("five", 2, show=(d5[:3],), pt=d5[2], inputs=(c5[2],)); self.cue("half", show=(d5[3:],), pt=d5[4], inputs=(d5[2],))
        self.hold()

        # ---- 6. what moves it ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        f6 = at(M("\\varphi_t", "=", "\\frac{W_t/P_t}{Z_t}", size=54), -4.6, .2); f6[0].set_color(WARM)
        t = Table([["", "W", "P", "Z", "W/Z", "\\varphi"], ["\\text{normal}", "20", "4", "10", "2.00", "0.50"], ["\\text{wage up}", "22", "4", "10", "2.20", "0.55"], ["\\text{machine}", "20", "4", "12", "1.67", "0.42"]], widths=[2.3, 1.2, 1.0, 1.2, 1.5, 1.6], row_h=.95, size=50, head_size=40); at(t, 2.1, -.1); K = t.cells; self.rows(t, 2, 3)
        n6 = at(T("not in it: the number of cups", 34, BLUE_), 0, -3.05); u6 = at(T("W/Z: a cup in euros.   Divided by P: φ, a cup in cups.", 26, SOFT), 2.1, -2.3)
        self.play(FadeIn(f6), FadeIn(t.rule), *[FadeIn(m) for m in K[0]], *[FadeIn(m) for m in K[1]], run_time=.3); self.add(t); self.cue("euros", show=(u6,), pt=K[1][4], inputs=(K[1][1], K[1][3])); self.cue("Divide", pt=K[1][5], inputs=(K[1][4], K[1][2])); self.cue("wage", pt=K[1][1]); self.until("twenty-two", offset=-.1); self.lit(K[2][0], K[2][1], K[2][2], K[2][3]); self.point(K[2][1], inputs=(K[1][1],)); self.until("up", offset=-.1); self.lit(K[2][4]); self.point(K[2][4], inputs=(K[2][1], K[2][3])); self.until("zero", offset=-.1); self.lit(K[2][5]); self.point(K[2][5], inputs=(K[2][4], K[2][2]))
        self.until("machine", offset=-.1); self.lit(K[3][0], K[3][1], K[3][2]); self.point(K[3][0]); self.until("twelve", offset=-.1); self.lit(K[3][3]); self.point(K[3][3], inputs=(K[1][3],)); self.until("falls", offset=-.1); self.lit(K[3][4]); self.point(K[3][4], inputs=(K[3][1], K[3][3])); self.until("zero", 2, offset=-.1); self.lit(K[3][5]); self.point(K[3][5], inputs=(K[3][4], K[3][2])); self.cue("number", show=(n6,), pt=n6)
        self.hold()

        # ---- 7. all prices free ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        a7 = at(M("1", "=", "\\mu", "\\times", "\\varphi_t", size=56), -3.8, 1.3); b7 = at(M("\\varphi_t", "=", "\\frac{1}{\\mu}", size=56), 3.4, 1.3); c7 = at(M("\\frac{W_t/P_t}{Z_t}", "=", "\\frac{1}{\\mu}", size=54), -3.8, -1.35); d7 = at(M("\\frac{W_t}{P_t}", "=", "\\frac{Z_t}{\\mu}", size=64), 3.4, -1.35)
        for m in (a7[4], b7[0]): m.set_color(WARM)
        l7 = T("same price for all: relative price 1", 26, SOFT).next_to(a7, DOWN, buff=.35); o7 = T("best relative price: μ × φ (topic 2.1)", 26, SOFT).next_to(l7, DOWN, buff=.18); m7 = T("μ: markup", 26, SOFT).next_to(b7, RIGHT, buff=.45); e7 = at(T("μ = 2: half of what the hour makes", 34, OK), 0, -3.0)
        self.cue("same", show=(l7,), pt=l7); self.cue("one", show=(a7[0],), pt=a7[0]); self.cue("best", show=(o7,), pt=o7); self.cue("markup", show=(a7[1:4], m7), pt=a7[2]); self.cue("fie", show=(a7[4],), pt=a7[4]); self.until("must", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(a7[4], b7[0]), TransformFromCopy(a7[1], b7[1]), TransformFromCopy(VGroup(a7[0], a7[2]), b7[2]), run_time=.7); self.point(b7)
        self.until("put", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(b7[0], c7[0]), TransformFromCopy(b7[1], c7[1]), TransformFromCopy(b7[2], c7[2]), run_time=.7); self.point(c7[0], inputs=(b7[0],)); self.until("Multiply", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(c7[0], VGroup(d7[0], d7[2][0:2])), TransformFromCopy(c7[1], d7[1]), TransformFromCopy(c7[2], d7[2][2:]), run_time=.7); self.cue("real", pt=d7[0]); self.cue("Z", 2, pt=d7[2]); self.cue("half", show=(e7,), pt=e7, inputs=(d7[2],))
        self.hold()

        # ---- 8. the town ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        r8 = at(T("Z = 20 baskets for all of the time,  μ = 2", 32, SOFT), 0, 1.75); p8 = at(M("\\text{firms pay}", "=", "\\frac{Z}{\\mu}", "=", "\\frac{20}{2}", "=", "10", size=52), -.2, .7); p8[0].set_color(BLUE_); p8[6].set_color(BLUE_)
        a8 = at(M("\\text{people ask}", "=", "\\frac{2\\times N}{1/C}", "=", "2N\\times C", size=52), -.9, -.75); a8[0].set_color(ORANGE_); c8 = at(M("C", "=", "20\\times N", size=44), 5.1, -.75); g8 = at(M("\\text{people ask}", "=", "2N\\times 20N", "=", "40\\,N^2", size=52), -.2, -2.15); g8[0].set_color(ORANGE_); g8[4].set_color(ORANGE_)
        n8 = at(T("N share of time worked, C baskets consumed, weight of effort χ = 2, σ = η = 1", 24, SOFT), 0, -3.25)
        self.cue("twenty", show=(r8,), pt=r8); self.cue("firms", show=(p8[:3],), pt=p8[0]); self.cue("twenty", 2, show=(p8[3:5],), pt=p8[4]); self.cue("ten", show=(p8[5:],), pt=p8[6], inputs=(p8[4],)); self.cue("ask", show=(a8[:2], n8), pt=a8[0]); bar = max(range(len(a8[2])), key=lambda k: a8[2][k].width)
        self.cue("harm", show=(a8[2],), pt=a8[2][:bar]); self.cue("worth", pt=a8[2][bar + 1:]); self.cue("consume", show=(a8[3:],), pt=a8[4]); self.cue("C", 2, show=(c8,), pt=c8); self.until("Put", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(VGroup(a8[4], c8[2]), g8[2]), FadeIn(g8[:2]), run_time=.7); self.cue("forty", show=(g8[3:],), pt=g8[4], inputs=(g8[2],))
        self.hold()

        # ---- 9. pause (table and chart stay for 10) ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        t = Table([["N", "\\text{ask}", "\\text{pay}"], ["0.4", "6.4", "10"], ["0.5", "10", "10"], ["0.6", "14.4", "10"]], widths=[1.6, 1.8, 1.8], row_h=.9, size=50, head_size=38); at(t, -4.0, -.3); K = t.cells; self.rows(t, 1, 2, 3); [m.shift(UP * .9) for m in K[3]]; f9 = at(T("ask: 40 N²     pay: 20/2", 28, SOFT), -4.0, 1.9)
        ax = Axes(x_range=[0, .8, .2], y_range=[0, 22, 5], x_length=5.8, y_length=4.1, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, 3.4, -.45)
        cv = ax.plot(lambda n: 40 * n * n, x_range=[0, .72], color=ORANGE_, stroke_width=5); fl = Line(ax.c2p(0, 10), ax.c2p(.8, 10), color=BLUE_, stroke_width=5); la = T("people ask", 28, ORANGE_).next_to(ax.c2p(.6, 14.4), UL, buff=.12); lp = T("firms pay", 28, BLUE_).next_to(ax.c2p(.02, 10), UR, buff=.12)
        xl = T("share of time worked, N", 26, SOFT).next_to(ax, DOWN, buff=.5); yl = T("real wage", 26, SOFT).next_to(ax.c2p(0, 22), RIGHT, buff=.15); tk = [T(s, 26).next_to(ax.c2p(x, 0), DOWN, buff=.1) for x, s in ((.4, "0.4"), (.6, "0.6"))]; ds = [Dot(ax.c2p(x, 40 * x * x), radius=.12, color=ORANGE_) for x in (.4, .6)]; q9 = at(T("N = ?", 40, WARM), -4.0, -2.75)
        self.play(FadeIn(f9), FadeIn(ax), FadeIn(xl), FadeIn(yl), Create(fl), FadeIn(lp), FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.8); self.add(t)
        self.until("forty", offset=-.1); self.lit(K[1][0]); self.play(FadeIn(tk[0]), FadeIn(ds[0]), run_time=.15); self.point(K[1][0], inputs=(tk[0],)); self.until("six", offset=-.1); self.lit(K[1][1]); self.point(K[1][1], inputs=(K[1][0], ds[0])); self.until("ten", offset=-.1); self.lit(K[1][2]); self.point(K[1][2]); self.until("sixty", offset=-.1); self.lit(K[3][0]); self.play(FadeIn(tk[1]), FadeIn(ds[1]), FadeIn(la), run_time=.15); self.point(K[3][0], inputs=(tk[1],)); self.until("fourteen", offset=-.1); self.lit(K[3][1]); self.point(K[3][1], inputs=(K[3][0], ds[1])); self.until("ten", 2, offset=-.1); self.lit(K[3][2]); self.point(K[3][2]); self.cue("much", show=(q9,), pt=q9); self.hold(-.3); self.unpoint(.1); self.countdown(3, [-1.2, -2.9, 0])

        # ---- 10. slide 25 ----
        self.play(*self.step(10), FadeOut(q9), *[m.animate.shift(DOWN * .9) for m in K[3]], run_time=.4)   # room for the row 0.5; the curve is drawn only now
        d10 = Dot(ax.c2p(.5, 10), radius=.13, color=WARM); k10 = T("0.5", 26, WARM).next_to(ax.c2p(.5, 0), DOWN, buff=.1); s10 = at(M("\\frac{Z_t}{\\mu}", "=", "\\frac{\\chi N_t^{\\eta}}{C_t^{-\\sigma}}", size=46), -5.0, -2.75); s10[0].set_color(BLUE_); s10[2].set_color(ORANGE_)
        x10 = at(M("\\varphi", "=", "\\frac{14.4}{20}", "=", "0.72", size=40), -1.7, -2.5); x10[4].set_color(BAD); y10 = T("above 1/μ = 0.5", 24, SOFT).next_to(x10, DOWN, buff=.27)
        self.until("half", offset=-.1); self.lit(K[2][0]); self.play(Create(cv), FadeIn(d10), FadeIn(k10), run_time=.4); self.point(K[2][0], inputs=(k10,)); self.until("ten", offset=-.1); self.lit(K[2][1]); self.point(K[2][1], inputs=(K[2][0],)); self.until("ten", 2, offset=-.1); self.lit(K[2][2]); self.point(VGroup(K[2][1], K[2][2])); self.cue("slide", show=(s10,), pt=s10); self.cue("pay", 2, pt=s10[0]); self.cue("people", pt=s10[2])
        self.cue("zero", pt=K[3][0]); self.cue("fourteen", show=(x10[:3],), pt=x10[2], inputs=(K[3][1],)); self.cue("zero", 2, show=(x10[3:],), pt=x10[4], inputs=(x10[2],)); self.cue("above", show=(y10,), pt=y10, inputs=(x10[4],)); ar10 = Arrow(ax.c2p(.6, 14.4), ax.c2p(.51, 10.3), color=WARM, buff=.12, stroke_width=6)
        self.cue("shrinks", show=(ar10,), pt=ds[1]); self.cue("back", pt=d10)
        self.hold()

        # ---- 11. new machines ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        t = Table([["", "Z", "\\text{firms pay}", "N", "C=Y", "\\text{people ask}"], ["\\text{before}", "20", "10", "0.5", "10", "10"], ["\\text{after}", "24", "12", "0.5", "12", "12"]], widths=[1.9, 1.5, 2.5, 1.6, 1.9, 2.8], row_h=1.0, size=54, head_size=38); at(t, 0, .9); K = t.cells; self.rows(t, 2)
        a11 = at(M("\\text{firms pay}=\\frac{24}{2}=12", size=42), -4.6, -1.7); b11 = at(M("\\text{people ask}", "=2N\\times C=", "2\\times 0.5\\times 12", "=", "12", size=42), 2.2, -1.7); c11 = at(T("same work, 20% more output", 36, OK), 0, -2.95)
        self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], *[FadeIn(m) for m in K[1]], run_time=.3); self.add(t); self.cue("twenty", pt=K[1][1]); self.until("twenty-four", offset=-.1); self.lit(K[2][0], K[2][1]); self.point(K[2][1], inputs=(K[1][1],)); self.until("twelve", offset=-.1); self.lit(K[2][2]); self.play(FadeIn(a11), run_time=.15); self.point(K[2][2], inputs=(K[2][1], a11)); self.until("half", offset=-.1); self.lit(K[2][3]); self.point(K[2][3]); self.until("twelve", 2, offset=-.1); self.lit(K[2][4]); self.point(K[2][4], inputs=(K[2][1], K[2][3]))
        self.cue("two", show=(b11[:3],), pt=b11[2], inputs=(K[2][3], K[2][4])); self.until("twelve", 4, offset=-.1); self.lit(K[2][5]); self.play(FadeIn(b11[3:]), run_time=.15); self.point(K[2][5], inputs=(b11[2],)); self.cue("exactly", pt=K[2][2], inputs=(K[2][5],)); self.cue("work", 2, show=(c11,), pt=VGroup(K[1][3], K[2][3])); self.cue("output", pt=VGroup(K[1][4], K[2][4]))
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        a = at(T("more work: no", 40, BAD), -3.4, 1.5); b = at(T("more output: +20%", 40, OK), 3.4, 1.5); p1 = at(T("higher pay: work more", 26, SOFT), -3.4, .85); p2 = at(T("richer: work less", 26, SOFT), -3.4, .4); p3 = at(T("every hour makes more", 26, SOFT), 3.4, .85)
        e = at(M("\\frac{W_t}{P_t}", "=", "\\frac{Z_t}{\\mu}", "=", "\\frac{\\chi N_t^{\\eta}}{C_t^{-\\sigma}}", size=60), 0, -.85); e[2].set_color(BLUE_); e[4].set_color(ORANGE_); no = at(T("not in it: money M, interest rate i", 32, WARM), 0, -2.05)
        fi = at(T("Now you can say what decides output when all prices are free.", 30), 0, -2.8); nx = at(T("Next: how to say all this in percent.", 28, SOFT), 0, -3.35)
        self.cue("more", show=(a,), pt=a); self.cue("Higher", show=(p1,), pt=p1); self.cue("richer", show=(p2,), pt=p2); self.cue("sigma", pt=VGroup(p1, p2)); self.cue("percent", show=(b,), pt=b); self.cue("hour", show=(p3,), pt=p3); self.cue("notice", show=(e,), pt=e); self.cue("Money", show=(no,), pt=no); self.cue("Next", show=(fi, nx), pt=nx)
        self.hold(.8)


class Hats(Household):
    """C2 (note 4; lab lesson 3 Watch screen; lecture 2.4 clip 2). Town Z 20, N .5, Y 10: Z +2%, N +3% -> 20.4 x .515 = 10.506, 5.06%.
    1.05/1.03 = 1.0194; 1.03^-2 = -5.74%; both +100% -> 300, +10% -> 21, +1% -> 2.01. sigma 2, eta 1, Z +2%: n -.66, c 1.33 (exact) -> 2.00."""
    TITLE = "From slide 25 to slide 26: the hats"
    REF = "2.4 c2"
    STEPS = [
        "Puzzle: how does this equation become a simple sum?",
        "The hat: how far from normal, in percent.",
        "Rule 1: output is a product. Draw it as a rectangle.",
        "The corner is tiny. We drop it.",
        "Rule 2: a ratio.",
        "Rule 3: a power.",
        "A constant has no hat.",
        "Pause: when does the rule go wrong?",
        "Hats are for small changes.",
        "Now use the rules on slide 25.",
        "Read equation (12), term by term.",
        "Test it: machines get 2% better.",
        "Now you can put such equations into percent.",
    ]
    SAY = [
        "Here is slide twenty-five. What firms pay equals what people ask. Z is productivity, N is work, and C is consumption. The other letters are fixed numbers. It's a correct equation, but not a friendly one. There's a ratio, a product, and two powers. And here is what slide twenty-six makes of it. Just a sum. The slide only says: it can be shown. So how do you get from the first line to the second?",
        "First, the hat. Take the output of our town. Normally, it's ten baskets. This normal level is called the steady state. Today, output is ten point three. That's zero point three more. Divide it by the normal ten, and you have three percent. This is the hat: how far from normal, in percent. Or read it backwards. Today's value is the normal value, times one plus the hat.",
        "Rule one is about products. Output is productivity times work. Normally that's twenty, times one half: ten. Draw it as a rectangle. Now the machines get two percent better. The rectangle becomes wider, by a strip of two percent. And people work three percent more. It becomes higher, by a strip of three percent. Two plus three is five percent.",
        "But look at the corner. It's two percent of three percent. That's only zero point zero six percent. So the exact answer is five point zero six. Now the same in symbols. Each side is one plus its hat. Multiply out: one, plus the first hat, plus the second hat, plus the corner. The corner is tiny, so we drop it. The hat of a product is the sum of the hats.",
        "Rule two: a ratio. Wages are five percent above normal, and prices three percent. What about the real wage? Give the ratio a name: Q equals X over Y. Multiply by Y. Now X is a product, so rule one works. The hat of X is the hat of Q, plus the hat of Y. Solve it: the hat of the top, minus the hat of the bottom. So the real wage is up by five minus three: about two percent. The exact number is one point nine four.",
        "Rule three: a power. X squared is X times X. So its hat is one hat, plus one hat: two hats. The exponent comes down. This works for every exponent, also for a negative one. Take marginal utility: C, to the power minus sigma. Say sigma is two, and consumption rises by three percent. The rule says minus two, times three: minus six percent. The exact number is minus five point seven four.",
        "And a number that never changes, like the markup? It's always at its normal value. So its hat is zero. Firms pay Z over the markup: twenty over two is ten. If Z rises to twenty point four, they pay ten point two. Both are up by two percent. So a constant sets the level. But in percent, it disappears.",
        "When does all this go wrong? Go back to the rectangle, and let both sides double. Each side is up by one hundred percent. The rule says: two hundred percent more. What's the truth? Pause, and think.",
        "The area is four times as large. That's three hundred percent more. The corner is now as big as the normal rectangle itself. Now try ten percent each. The rule says twenty, and the truth is twenty-one. And one percent each? Two, against two point zero one. So don't use hats for a hyperinflation. For a normal recession, they're excellent.",
        "Now slide twenty-five. On the left, a ratio. The markup is a constant, so only the hat of Z is left. On the right, a ratio again. On top, a constant, and a power of N. The exponent comes down: eta, times the hat of N. Below, C to the power minus sigma. That gives minus sigma, times the hat of C. Now top minus bottom. Minus times minus is plus. The two sides are always equal, so they move by the same percentage. And that's equation twelve of slide twenty-six.",
        "What does it say? On the left, how much more the firms can pay. On the right, how much more people ask: because they work more, and because they're richer. Both parts have a plus. And together, they must be as large as the left side.",
        "Let's test it, with eta equal to one, and sigma equal to two. Machines get two percent better. Here is the exact formula for output, from the note. The markup and chi don't move, so only Z counts. It's squared, and then comes the power one third. One point zero two squared, to the power one third, is one point zero one three three. So output rises by one point three three percent. Consumption does the same, because people consume what they make. Work is output over Z. Divide by one point zero two. Work falls by zero point six six percent. Now equation twelve. Minus zero point six six, plus two times one point three three. That's two percent. It fits.",
        "So this is how slide twenty-five becomes slide twenty-six. Products add. Ratios subtract. Exponents come down. And constants disappear. Now you can put any such equation into percent. But there's one thing left. This is one equation, with two unknowns: work, and consumption. Next: we add the production function, and solve for output.",
    ]

    def eq25(self, size): e = M("\\frac{Z_t}{\\mu}", "=", "\\frac{\\chi N_t^{\\eta}}{C_t^{-\\sigma}}", size=size); e[0].set_color(BLUE_); e[2].set_color(ORANGE_); return e

    def eq26(self, size): e = M("\\hat z_t", "=", "\\eta\\,\\hat n_t^f", "+", "\\sigma\\,\\hat c_t^f", size=size); e[0].set_color(BLUE_); e[2].set_color(ORANGE_); e[4].set_color(ORANGE_); return e

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        e1 = at(self.eq25(76), 1.2, 1.1); e2 = at(self.eq26(76), 1.2, -1.9); s25, s26 = at(T("slide 25", 30, SOFT), -4.8, 1.1), at(T("slide 26", 30, SOFT), -4.8, -1.9); ar = Arrow([1.2, .1, 0], [1.2, -1.2, 0], color=WARM, buff=.05); q = T("?", 56, WARM).next_to(ar, RIGHT, buff=.25)
        ky = [left(T(s, 27, c), 3.75, y) for s, c, y in (("Z: productivity", BLUE_, 1.9), ("N: work", ORANGE_, 1.35), ("C: consumption", ORANGE_, .8), ("μ, χ, η, σ: fixed", SOFT, .25))]
        self.play(*self.step(1), run_time=.4)
        self.cue("slide", show=(s25, e1), pt=s25); self.cue("firms", pt=e1[0]); self.cue("people", pt=e1[2]); self.cue("productivity", show=(ky[0],), pt=ky[0]); self.cue("work", show=(ky[1],), pt=ky[1]); self.cue("consumption", show=(ky[2],), pt=ky[2]); self.cue("other", show=(ky[3],), pt=ky[3]); self.cue("ratio", pt=e1); self.cue("slide", 2, show=(s26, e2), pt=s26); self.cue("sum", pt=e2); self.cue("how", show=(ar, q), pt=q)
        self.hold()

        # ---- 2. the hat ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        a2 = at(T("normal output", 28, SOFT), -5.0, 1.55); n2 = at(T("10", 60, BLUE_), -5.0, .8); k2 = at(T("steady state, ss", 26, SOFT), -5.0, .1); b2 = at(T("today", 28, SOFT), -1.6, 1.55); t2 = at(T("10.3", 60), -1.6, .8)
        d2 = at(M("\\hat y_t", "=", "\\frac{10.3-10}{10}", "=", "\\frac{0.3}{10}", "=", "3\\%", size=52), 3.4, .8); d2[0].set_color(WARM); d2[6].set_color(WARM)
        f2 = at(M("\\hat x_t", "=", "\\frac{x_t-x^{ss}}{x^{ss}}", size=58), -3.4, -1.6); f2[0].set_color(WARM); g2 = at(M("x_t", "=", "x^{ss}", "\\,(1+", "\\hat x_t", ")", size=58), 3.4, -1.6); g2[4].set_color(WARM); h2 = at(M("10.3=10\\times(1+0.03)", size=40, color=SOFT), 3.4, -2.6)
        self.cue("ten", show=(a2, n2), pt=n2); self.cue("steady", show=(k2,), pt=k2); self.cue("ten", 2, show=(b2, t2), pt=t2); self.cue("three", 2, show=(d2[2:5],), pt=d2[4], inputs=(t2, n2)); self.cue("three", 3, show=(d2[5:],), pt=d2[6], inputs=(d2[4],)); self.cue("hat", 2, show=(d2[:2], f2), pt=f2[0]); self.cue("far", pt=f2[2]); self.cue("backwards", show=(g2,), pt=g2); self.cue("value", pt=g2[0]); self.cue("normal", 4, pt=g2[2]); self.cue("one", show=(h2,), pt=g2[3:])
        self.hold()

        # ---- 3. rectangle ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        L, B, W, H, dw, dh = -6.1, -2.75, 4.4, 3.1, .5, .65
        def box(x, y, w, h, col, op=.85): return Rectangle(width=w, height=h, color=col, fill_color=col, fill_opacity=op, stroke_width=0).move_to([x + w / 2, y + h / 2, 0]).set_z_index(-1)
        r0 = box(L, B, W, H, SOFT, .35); rx = box(L + W, B, dw, H, BLUE_); ry = box(L, B + H, W, dh, ORANGE_); rc = box(L + W, B + H, dw, dh, OK)
        c0 = T("normal: 10", 32).move_to(r0); lz = T("Z = 20", 30, BLUE_).next_to(r0, DOWN, buff=.18); ln = T("N = 0.5", 30, ORANGE_).rotate(PI / 2).next_to(r0, LEFT, buff=.26); px = T("2%", 30, BLUE_).next_to(rx, RIGHT, buff=.15); py = T("3%", 28).move_to(ry); note = at(T("strips drawn larger than they are", 24, SOFT), 3.0, -3.2)
        e3 = at(M("Y", "=", "Z", "\\times", "N", size=62), 3.0, 1.5); e3[2].set_color(BLUE_); e3[4].set_color(ORANGE_); g3 = at(M("20", "\\times", "0.5", "=", "10", size=50), 3.0, .45); s3 = at(M("2\\%", "+", "3\\%", "=", "5\\%", size=60), 3.0, -1.1); s3[0].set_color(BLUE_); s3[2].set_color(ORANGE_)
        self.cue("Output", show=(e3,), pt=e3); self.cue("twenty", show=(g3[:3],), pt=g3[0]); self.cue("half", pt=g3[2]); self.cue("ten", show=(g3[3:],), pt=g3[4], inputs=(g3[0], g3[2])); self.cue("rectangle", show=(r0, c0, lz, ln), pt=r0); self.cue("wider", show=(rx, note), pt=rx); self.cue("two", 2, show=(px,), pt=px); self.cue("higher", show=(ry,), pt=ry); self.cue("three", 2, show=(py,), pt=py); self.cue("Two", 3, show=(s3[:3],), pt=s3[:3], inputs=(px, py)); self.cue("five", show=(s3[3:],), pt=s3[4], inputs=(s3[0], s3[2]))
        self.hold()

        # ---- 4. corner ----
        self.play(*self.step(4), FadeOut(VGroup(e3, g3)), *([FadeOut(self.ptr)] if self.ptr else []), *self._drop_inputs(), s3.animate.scale(.8).move_to([3.0, 1.55, 0]), run_time=.5); self.ptr = None
        k4 = at(M("0.02\\times 0.03", "=", "0.0006", "=", "0.06\\%", size=42), 3.0, .8); k4[4].set_color(OK); x4 = at(M("\\text{exact: }", "\\frac{20.4\\times 0.515}{10}", "=", "1.0506", "\\;\\to\\;", "+5.06\\%", size=38), 3.0, -.1); x4[5].set_color(WARM)
        m4 = at(M("(1+\\hat x_t)(1+\\hat y_t)", size=46), 3.0, -1.1); o4 = at(M("=1", "+\\hat x_t", "+\\hat y_t", "+\\hat x_t\\hat y_t", size=46), 3.0, -1.75); o4[1].set_color(BLUE_); o4[2].set_color(ORANGE_); o4[3].set_color(OK); u4 = at(M("\\widehat{X_tY_t}", "=", "\\hat x_t+\\hat y_t", size=54), 3.0, -2.75); u4[0].set_color(WARM)
        self.cue("corner", show=(rc,), pt=rc); self.cue("two", show=(k4[0],), pt=k4[0], inputs=(px, py)); self.cue("zero", show=(k4[1:],), pt=k4[4], inputs=(k4[0],)); self.cue("exact", show=(x4,), pt=x4[5], inputs=(x4[3],)); self.play(FadeOut(note), run_time=.15); self.cue("side", show=(m4,), pt=m4); self.cue("Multiply", show=(o4[0],), pt=o4[0]); self.cue("first", show=(o4[1],), pt=o4[1], inputs=(rx,)); self.cue("second", show=(o4[2],), pt=o4[2], inputs=(ry,)); self.cue("corner", 2, show=(o4[3],), pt=o4[3], inputs=(rc,))
        self.until("drop", offset=-.1); cr = Line(o4[3].get_corner(DL), o4[3].get_corner(UR), color=BAD, stroke_width=6); self.play(Create(cr), run_time=.25); self.cue("product", show=(u4[:2],), pt=u4[0]); self.cue("sum", show=(u4[2],), pt=u4[2])
        self.hold()

        # ---- 5. ratio ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        w5 = at(T("wages W: +5%", 32, BLUE_), -4.8, 1.6); p5 = at(T("prices P: +3%", 32, ORANGE_), -4.8, .9); q5 = at(T("real wage W/P: ?", 32, WARM), -4.8, -.1); r5 = at(M("5\\%", "-", "3\\%", "=", "2\\%", size=52), -4.8, -1.2); r5[4].set_color(WARM); x5 = at(M("\\text{exact: }\\frac{1.05}{1.03}=", "1.0194", "\\;\\to\\;", "+1.94\\%", size=36), -3.95, -2.4)
        a5 = at(M("Q_t", "=", "\\frac{X_t}{Y_t}", size=50), 2.6, 1.45); b5 = at(M("X_t", "=", "Q_t\\times Y_t", size=50), 2.6, .3); c5 = at(M("\\hat x_t", "=", "\\hat q_t", "+", "\\hat y_t", size=50), 2.6, -.7); d5 = at(M("\\hat q_t", "=", "\\hat x_t", "-", "\\hat y_t", size=50), 2.6, -1.65); u5 = at(M("\\widehat{X_t/Y_t}", "=", "\\hat x_t-\\hat y_t", size=54), 2.6, -2.75); u5[0].set_color(WARM); n5 = T("rule 1", 26, SOFT).next_to(c5, RIGHT, buff=.5)
        self.cue("Wages", show=(w5,), pt=w5); self.cue("prices", show=(p5,), pt=p5); self.cue("real", show=(q5,), pt=q5); self.cue("Q", show=(a5,), pt=a5); self.until("Multiply", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(a5[2][0:2], b5[0]), TransformFromCopy(a5[1], b5[1]), TransformFromCopy(VGroup(a5[0], a5[2][3:]), b5[2]), run_time=.7); self.point(b5)
        self.cue("one", show=(n5,), pt=n5); self.until("hat", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(b5[0], c5[0]), TransformFromCopy(b5[1], c5[1]), TransformFromCopy(b5[2], c5[2:]), run_time=.7); self.cue("hat", 2, pt=c5[2]); self.cue("hat", 3, pt=c5[4]); self.until("Solve", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(c5[2], d5[0]), TransformFromCopy(c5[1], d5[1]), TransformFromCopy(c5[0], d5[2]), TransformFromCopy(c5[3:], d5[3:]), run_time=.7)
        self.cue("top", show=(u5,), pt=d5[2]); self.cue("bottom", pt=d5[4]); self.cue("five", 2, show=(r5[:3],), pt=r5[:3], inputs=(w5, p5)); self.cue("two", 2, show=(r5[3:],), pt=r5[4], inputs=(r5[0], r5[2])); self.cue("exact", show=(x5,), pt=x5[3], inputs=(x5[1],))
        self.hold()

        # ---- 6. power ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        a6 = at(M("X_t^2", "=", "X_t\\times X_t", size=54), -3.6, 1.4); b6 = at(M("\\widehat{X_t^2}", "=", "\\hat x_t", "+", "\\hat x_t", "=", "2\\,\\hat x_t", size=54), -3.6, .3); u6 = at(M("\\widehat{X_t^{\\,a}}", "=", "a\\,\\hat x_t", size=64), -3.6, -1.6); u6[0].set_color(WARM); n6 = at(T("for every exponent a", 26, SOFT), -3.6, -2.5)
        c6 = at(M("C_t^{-\\sigma}", size=60, color=ORANGE_), 3.4, 1.4); l6 = at(T("marginal utility", 26, SOFT), 3.4, .7); g6 = at(T("σ = 2,  consumption +3%", 30), 3.4, -.1); d6 = at(M("-2", "\\times", "3\\%", "=", "-6\\%", size=54), 3.4, -1.2); d6[4].set_color(WARM); x6 = at(M("\\text{exact: }1.03^{-2}-1=", "-5.74\\%", size=40), 3.4, -2.4)
        self.cue("squared", show=(a6,), pt=a6); self.cue("one", show=(b6[:5],), pt=b6[2:5]); self.cue("two", show=(b6[5:],), pt=b6[6], inputs=(b6[2], b6[4])); self.cue("exponent", show=(u6,), pt=u6[2]); self.cue("every", show=(n6,), pt=n6); self.cue("marginal", show=(l6, c6), pt=c6); self.cue("sigma", 2, show=(g6,), pt=g6); self.cue("minus", 2, show=(d6[:3],), pt=d6[:3], inputs=(g6,)); self.cue("minus", 3, show=(d6[3:],), pt=d6[4], inputs=(d6[0], d6[2])); self.cue("exact", show=(x6,), pt=x6[1])
        self.hold()

        # ---- 7. constants ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        a7 = at(M("\\mu=2", "\\quad\\text{always, so}\\quad", "\\hat\\mu=0", size=52), 0, 1.5); a7[2].set_color(WARM)
        t = Table([["", "Z", "Z/\\mu"], ["\\text{normal}", "20", "10"], ["\\text{today}", "20.4", "10.2"], ["\\text{hat}", "2\\%", "2\\%"]], widths=[2.4, 2.2, 2.2], row_h=.8, size=50, head_size=40); at(t, -2.8, -1.1); K = t.cells; self.rows(t, 1, 2, 3); d7 = at(M("\\widehat{Z_t/\\mu}", "=", "\\hat z_t-0", "=", "\\hat z_t", size=52), 3.6, -.6); d7[4].set_color(WARM); n7 = at(T("the constant is gone", 28, SOFT), 3.6, -1.6)
        self.cue("markup", show=(a7[0],), pt=a7[0]); self.cue("zero", show=(a7[1:],), pt=a7[2]); self.until("Firms", offset=-.1); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.2); self.add(t); self.until("twenty", offset=-.1); self.lit(K[1][0], K[1][1]); self.point(K[1][1]); self.until("ten", offset=-.1); self.lit(K[1][2]); self.point(K[1][2], inputs=(K[1][1], a7[0])); self.until("twenty", 2, offset=-.1); self.lit(K[2][0], K[2][1]); self.point(K[2][1]); self.until("ten", 2, offset=-.1); self.lit(K[2][2]); self.point(K[2][2], inputs=(K[2][1], a7[0])); self.until("two", 3, offset=-.1); self.lit(*K[3]); self.point(VGroup(K[3][1], K[3][2])); self.cue("percent", 2, show=(d7, n7), pt=d7[4])
        self.hold()

        # ---- 8. pause ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        u, L8, B8 = 2.0, -5.9, -3.0; q0 = box(L8, B8, u, u, SOFT, .45); qx = box(L8 + u, B8, u, u, BLUE_); qy = box(L8, B8 + u, u, u, ORANGE_); qc = box(L8 + u, B8 + u, u, u, OK); z0 = T("normal", 28).move_to(q0); zx, zy, zc = [T("+100%", 28).move_to(m) for m in (qx, qy, qc)]
        t = Table([["\\text{both sides}", "\\text{rule}", "\\text{truth}"], ["+100\\%", "+200\\%", "+300\\%"], ["+10\\%", "+20\\%", "+21\\%"], ["+1\\%", "+2\\%", "+2.01\\%"]], widths=[2.6, 2.3, 2.5], row_h=.95, size=50, head_size=38); at(t, 2.9, -.6); K = t.cells; self.rows(t, 1, 2, 3); q8 = T("?", 54, WARM).move_to(K[1][2])
        self.cue("rectangle", show=(q0, z0), pt=q0); self.cue("double", show=(qx, qy), pt=VGroup(qx, qy)); self.until("hundred", offset=-.4); self.play(FadeIn(zx), FadeIn(zy), FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.2); self.add(t); self.lit(K[1][0]); self.point(K[1][0], inputs=(zx, zy)); self.until("two", offset=-.1); self.lit(K[1][1]); self.point(K[1][1], inputs=(zx, zy)); self.cue("truth", show=(q8,), pt=q8); self.hold(-.3); self.unpoint(.1); self.countdown(3, [2.9, -3.1, 0])

        # ---- 9. small changes ----
        self.play(*self.step(9), FadeOut(q8), run_time=.4)
        n9 = at(T("large changes: no.   A few percent: yes.", 32, OK), 2.9, -3.0)
        self.cue("four", show=(qc,), pt=VGroup(q0, qx, qy, qc)); self.until("three", offset=-.1); self.lit(K[1][2]); self.point(K[1][2], inputs=(K[1][1],)); self.cue("corner", show=(zc,), pt=qc); self.cue("normal", pt=q0); self.until("ten", offset=-.1); self.lit(K[2][0]); self.point(K[2][0]); self.until("twenty", offset=-.1); self.lit(K[2][1]); self.point(K[2][1], inputs=(K[2][0],)); self.until("twenty-one", offset=-.1); self.lit(K[2][2]); self.point(K[2][2]); self.until("one", offset=-.1); self.lit(K[3][0]); self.point(K[3][0]); self.until("Two", offset=-.1); self.lit(K[3][1]); self.point(K[3][1], inputs=(K[3][0],)); self.until("two", 2, offset=-.1); self.lit(K[3][2]); self.point(K[3][2]); self.cue("hats", show=(n9,), pt=n9)
        self.hold()

        # ---- 10. slide 25 to 26 ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        e = at(self.eq25(60), 0, 1.35); rl = [at(T(s, 25, SOFT), x, -3.3) for s, x in (("products add", -5.0), ("ratios subtract", -1.75), ("exponents come down", 1.75), ("constants: 0", 5.2))]
        lf = at(M("\\hat z_t", "-", "0", "=", "\\hat z_t", size=48, color=BLUE_), -4.7, -.1); tp = at(M("\\text{top: }", "0", "+", "\\eta\\,\\hat n_t^f", size=46), 2.9, .05); bt = at(M("\\text{bottom: }", "-\\sigma\\,\\hat c_t^f", size=46), 2.9, -.7); df = at(M("\\eta\\,\\hat n_t^f", "-", "(-\\sigma\\,\\hat c_t^f)", size=46), 2.9, -1.45); z = at(self.eq26(64), 0, -2.4); nu = T("(12)", 34, SOFT).next_to(z, RIGHT, buff=.7); bar = max(range(len(e[2])), key=lambda k: e[2][k].width)
        self.play(FadeIn(e), *[FadeIn(m) for m in rl], run_time=.3); self.cue("left", pt=e[0]); self.cue("ratio", pt=rl[1]); self.cue("markup", pt=e[0][-1], inputs=(rl[3],)); self.cue("hat", show=(lf,), pt=lf[4], inputs=(e[0],)); self.cue("right", pt=e[2]); self.cue("top", pt=e[2][:bar]); self.cue("exponent", pt=rl[2]); self.cue("eta", show=(tp,), pt=tp[3], inputs=(e[2][:bar],)); self.cue("Below", pt=e[2][bar + 1:]); self.cue("minus", 2, show=(bt,), pt=bt[1], inputs=(e[2][bar + 1:],)); self.cue("top", 2, show=(df,), pt=df, inputs=(tp[3], bt[1], rl[1]))
        self.until("plus", offset=-.5); self.unpoint(.1); self.play(TransformFromCopy(df[0], z[2]), TransformFromCopy(df[1], z[3]), TransformFromCopy(df[2], z[4]), run_time=.6); self.point(z[3]); self.until("equal", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(lf[4], z[0]), FadeIn(z[1]), run_time=.6); self.point(z[1]); self.cue("twelve", show=(nu,), pt=z)
        self.hold()

        # ---- 11. read ----
        self.play(*self.step(11), *self.clear_but(z, nu), run_time=.5); self.play(VGroup(z, nu).animate.move_to([0, .6, 0]), run_time=.4)
        a11 = T("firms can pay", 26, BLUE_).next_to(z[0], DOWN, buff=.45).shift(LEFT * .9); b11 = T("they work more", 26, ORANGE_).next_to(z[2], DOWN, buff=.45).shift(LEFT * .1); c11 = T("they are richer", 26, ORANGE_).next_to(z[4], DOWN, buff=.45).shift(RIGHT * .9)
        p11 = at(T("how much more people ask", 28, SOFT), 1.0, -1.35)
        self.cue("left", pt=z[0]); self.cue("pay", show=(a11,), pt=a11); self.cue("right", pt=z[2:]); self.cue("ask", show=(p11,), pt=p11); self.cue("work", show=(b11,), pt=b11, inputs=(z[2],)); self.cue("richer", show=(c11,), pt=c11, inputs=(z[4],)); self.cue("plus", pt=z[3]); self.cue("together", pt=z[2:]); self.cue("left", 2, pt=z[0], inputs=(z[2:],))
        self.hold()

        # ---- 12. test ----
        self.play(*self.step(12), *self.clear_but(z, nu), run_time=.5); self.play(VGroup(z, nu).animate.move_to([3.2, 1.35, 0]), run_time=.4)
        g12 = at(T("η = 1,  σ = 2,  Z +2%", 32), -3.9, 1.35)
        f12 = at(M("\\text{exact: }", "Y_t^f", "=", "\\left(\\frac{Z_t^{1+\\eta}}{\\chi\\mu}\\right)^{\\frac{1}{\\sigma+\\eta}}", size=46), -3.7, .1); h12 = at(M("=", "\\left(\\frac{Z_t^{2}}{\\chi\\mu}\\right)^{1/3}", size=46), .9, .1)
        y12 = at(M("\\text{output, consumption: }", "(1.02^2)^{1/3}", "=", "1.0133", "\\;\\to\\;", "+1.33\\%", size=42), -.6, -1.15); y12[5].set_color(WARM); n12 = at(M("\\text{work } N=Y/Z\\text{: }", "\\frac{1.0133}{1.02}", "=", "0.9934", "\\;\\to\\;", "-0.66\\%", size=42), -.6, -2.05); n12[5].set_color(WARM)
        n12.shift(RIGHT * (y12[2].get_x() - n12[2].get_x())); r12 = at(M("1\\times(-0.66)", "+", "2\\times 1.33", "=", "2.00", size=50), 0, -3.05); r12[4].set_color(OK)
        self.cue("eta", show=(g12,), pt=g12); self.cue("exact", show=(f12,), pt=f12[1:]); self.cue("markup", pt=f12[3]); self.cue("squared", show=(h12,), pt=h12[1], inputs=(g12,)); self.cue("squared", 2, show=(y12[:2],), pt=y12[1]); self.cue("one", 5, show=(y12[2:4],), pt=y12[3], inputs=(y12[1],)); self.cue("rises", show=(y12[4:],), pt=y12[5], inputs=(y12[3],)); self.cue("Consumption", pt=y12[0])
        self.cue("Work", show=(n12[0],), pt=n12[0]); self.cue("Divide", show=(n12[1:4],), pt=n12[1], inputs=(y12[3],)); self.cue("falls", show=(n12[4:],), pt=n12[5], inputs=(n12[3],)); self.cue("equation", pt=z)
        self.cue("minus", show=(r12[0],), pt=r12[0], inputs=(n12[5],)); self.cue("plus", show=(r12[1:3],), pt=r12[2], inputs=(y12[5],)); self.cue("two", 6, show=(r12[3:],), pt=r12[4], inputs=(r12[0], r12[2])); self.cue("fits", pt=r12[4], inputs=(z[0],))
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        e1 = at(self.eq25(56), -3.6, 1.3); ar = Arrow([-1.7, 1.3, 0], [-.4, 1.3, 0], color=WARM, buff=.05); e2 = at(self.eq26(56), 2.9, 1.3)
        rw = [at(VGroup(T(a, 28, SOFT), M(b, size=44)).arrange(DOWN, buff=.25), x, -.55) for a, b, x in (("products add", "\\hat x+\\hat y", -5.0), ("ratios subtract", "\\hat x-\\hat y", -1.75), ("exponents come down", "a\\,\\hat x", 1.8), ("constants", "0", 5.2))]
        fi = at(T("Now you can turn products, ratios and powers into percent.", 30), 0, -1.95); un = at(T("one equation, two unknowns: work and consumption", 28, WARM), 0, -2.6); nx = at(T("Next: the production function, and output.", 28, SOFT), 0, -3.25)
        self.cue("slide", show=(e1,), pt=e1); self.cue("slide", 2, show=(ar, e2), pt=e2); self.cue("Products", show=(rw[0],), pt=rw[0]); self.cue("Ratios", show=(rw[1],), pt=rw[1]); self.cue("Exponents", show=(rw[2],), pt=rw[2]); self.cue("constants", show=(rw[3],), pt=rw[3]); self.cue("Now", show=(fi,), pt=fi); self.cue("one", 2, show=(un,), pt=un); self.cue("work", pt=e2[2]); self.cue("consumption", pt=e2[4]); self.cue("Next", show=(nx,), pt=nx)
        self.hold(.8)


class Gap(Hats):
    """C3 (note 5; lab lesson 4 Watch screen; lecture 2.4 clip 3). yf = (1+eta)/(sigma+eta) z; phi = (sigma+eta) x. Z +2%, eta 1: sigma 1 -> 2, sigma 2 -> 1.33.
    Towns (sigma = eta = 1): A y 2, z 0 -> x 2, phi 4; B y 2, z 2 -> x 0, phi 0. Scar: h .25, gaps -4, -4, 0 (yf 0, -1, -2, -2, -2)."""
    TITLE = "Same output, different costs"
    REF = "2.4 c3"
    STEPS = [
        "Puzzle: in which town do firms want to raise prices?",
        "Slide 27: the yardstick. Three equations, three unknowns.",
        "Solve for output.",
        "What the fraction does.",
        "No money and no interest rate in it.",
        "Slide 28: can a recession leave a scar?",
        "Sticky prices: output can leave the yardstick.",
        "Slide 29: what does it cost to make more?",
        "Slide 30: only the gap counts.",
        "Pause: by how much do costs rise in each town?",
        "Work it out for both towns.",
        "Costs up, prices up. If wages are flexible.",
        "Now you know why a boom makes things more expensive.",
    ]
    SAY = [
        "Two towns. In both, output is two percent above normal. In town A, people simply want to buy more. In town B, new machines make every hour two percent more productive. In one of them, firms want to raise their prices. In the other one, nobody does. Which is which? And why?",
        "We need a yardstick. How much would a town make, if all prices were free? Slide twenty-six gave us one equation. Productivity equals eta times work, plus sigma times consumption, all in percent from normal. Eta says how fast work gets harder. Sigma says how fast baskets lose their worth. That's two unknowns: work, and consumption. Slide twenty-seven adds two facts. Everything that's made is eaten, so consumption moves like output. And output is productivity times work, so their percentages add.",
        "Now solve it. First, write output instead of consumption. Then, work is output minus productivity. Put that in. Multiply out. Bring the productivity terms to the left, and collect. One plus eta, times productivity, equals sigma plus eta, times output. Divide, and here is the formula of slide twenty-seven.",
        "What does it say? Take machines that are two percent better, and eta equal to one. If sigma is one, the fraction is two over two. Output rises by two percent. Work is output minus productivity: two minus two. So nobody works more. If sigma is two, the fraction is two over three. Output rises by only one point three three percent. Take away two, and work is minus zero point six seven. People are richer, and take part of the gain as free time.",
        "And what's not in the formula? No money. No interest rate. No prices. So if prices are free, the central bank can't change output. And in the long run, all prices have had time to move. That's why money is neutral in the long run.",
        "But slide twenty-eight asks a hard question. Can a recession leave a scar? People without a job lose their skills. Firms cut investment and research. And they lose customers abroad. Then the yardstick itself falls, and output doesn't come back all the way. This is called hysteresis. Economists still argue about how strong it is. Our model leaves it out.",
        "Now make prices sticky. Then output can differ from the yardstick. The difference is the output gap, x. Say sigma and eta are both one. Town A: output is two, but the machines are the old ones. So the yardstick is zero, and the gap is two. Town B: output is two, but the yardstick is also two. The gap is zero. Same output, different gap.",
        "What does this do to costs? People ask for more pay if they work more: eta times work. And they ask for more if they're richer: sigma times output. Together, that's the real wage. Real marginal cost is the real wage over productivity. A ratio, so we subtract. There it is: slide twenty-nine.",
        "Now slide thirty. Work is output minus productivity. Put it in. Now multiply out. Then collect. Sigma plus eta, times output. Minus one plus eta, times productivity. Careful: in this line, the slide prints output minus productivity in the first bracket. That's a misprint. It should be just output. Take sigma plus eta out of both. Now look at the last part. One plus eta, over sigma plus eta, times productivity. You know this one. It's the yardstick! So real marginal cost is sigma plus eta, times the gap.",
        "Back to our two towns, with sigma and eta equal to one. Town A has a gap of two. Town B has a gap of zero. By how much does real marginal cost rise in each? Pause, and think.",
        "Town A: two times two. Costs rise by four percent. Check it. People work two percent more, and they consume two percent more. So they ask for four percent more pay. And an hour makes no more than before. Town B: two times zero. Costs don't rise at all. People consume two percent more, so they ask for two percent more. But each hour also makes two percent more. So a basket costs the same.",
        "So in town A, firms want higher prices, and there's inflation. In town B, nobody wants to change a price. One warning from slide thirty: this needs flexible wages. If pay is fixed in a contract, people don't get what they ask for. Then the gap alone doesn't tell you the cost.",
        "So don't ask: is output high? Ask: is it higher than it would be with free prices? Now you can explain why a boom makes things more expensive, and why better machines don't. Next, we put this into the Phillips curve.",
    ]

    def frac(self, size, *pre):
        e = M(*pre, "\\hat y_t^f", "=", "\\frac{1+\\eta}{\\sigma+\\eta}", "\\,\\hat z_t", size=size); k = len(pre); e[k].set_color(OK); e[k + 3].set_color(BLUE_); return e

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        base, u = -1.6, .8
        def bar(x, h, col, w=1.3): return Rectangle(width=w, height=u * h, color=col, fill_color=col, fill_opacity=.9, stroke_width=0).move_to([x, base + u * h / 2, 0]).set_z_index(-1)
        nA, nB = at(T("Town A", 40, WARM), -3.5, 1.5), at(T("Town B", 40, WARM), 3.5, 1.5); bA, bB = bar(-3.5, 2, SOFT), bar(3.5, 2, SOFT)
        lA, lB = T("+2%", 36).move_to(bA), T("+2%", 36).move_to(bB); ln = Line([-6, base, 0], [6, base, 0], color=SOFT, stroke_width=2); lo = at(T("output, compared with normal", 26, SOFT), 0, base - .35)
        wA, wB = at(T("people want to buy more", 30), -3.5, -2.6), at(T("new machines, +2% an hour", 30, BLUE_), 3.5, -2.6); q = at(T("Who raises prices?", 36, WARM), 0, .4)
        self.play(*self.step(1), run_time=.4)
        self.cue("towns", show=(nA, nB), pt=VGroup(nA, nB)); self.cue("output", show=(ln, lo, bA, bB, lA, lB), pt=VGroup(bA, bB)); self.cue("A", pt=nA); self.cue("buy", show=(wA,), pt=wA); self.cue("B", pt=nB); self.cue("machines", show=(wB,), pt=wB); self.cue("raise", show=(q,), pt=q)
        self.hold()

        # ---- 2. three equations ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        g = at(T("free prices: the yardstick", 32, OK), 0, 1.55); e = at(self.eq26(60), -.6, .6); s26 = at(T("slide 26", 26, SOFT), -5.6, .6); s27 = at(T("slide 27", 26, SOFT), -5.6, -1.2)
        ky = [at(T(s, 25, c), x, -.15) for s, c, x in (("productivity", BLUE_, -3.0), ("work", ORANGE_, -.5), ("consumption", ORANGE_, 2.1))]
        f1 = at(M("\\hat c_t^f", "=", "\\hat y_t^f", size=56), -1.0, -1.2); f2 = at(M("\\hat y_t^f", "=", "\\hat n_t^f", "+", "\\hat z_t", size=56), -.55, -2.4)
        for m, k, c in ((f1, 0, ORANGE_), (f1, 2, OK), (f2, 0, OK), (f2, 2, ORANGE_), (f2, 4, BLUE_)): m[k].set_color(c)
        t1, t2 = left(T("made = eaten", 27, SOFT), 2.0, -1.2), left(T("output = Z × N", 27, SOFT), 2.0, -2.4)
        pk = [left(T(s, 27, SOFT), x, -3.3) for s, x in (("η: how fast work gets harder", -6.2), ("σ: how fast baskets lose their worth", -.3))]
        self.cue("yardstick", show=(g,), pt=g); self.cue("one", show=(s26, e), pt=e); self.cue("Productivity", show=(ky[0],), pt=e[0]); self.cue("work", show=(ky[1],), pt=e[2]); self.cue("consumption", show=(ky[2],), pt=e[4]); self.cue("Eta", 2, show=(pk[0],), pt=pk[0]); self.cue("Sigma", 2, show=(pk[1],), pt=pk[1]); self.cue("unknowns", pt=e[2:]); self.cue("facts", show=(s27,), pt=s27)
        self.cue("eaten", show=(t1,), pt=t1); self.cue("consumption", 3, show=(f1,), pt=f1); self.cue("output", show=(t2,), pt=t2); self.cue("percentages", show=(f2,), pt=f2)
        self.hold()

        # ---- 3. solve ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        def col(m, **c):
            for k, v in c.items(): m[int(k[1:])].set_color(v)
            return m
        a = at(self.eq26(52), 0, 1.6); r1 = at(M("\\hat c_t^f=\\hat y_t^f", size=36, color=SOFT), 5.2, .75); r2 = at(M("\\hat n_t^f=\\hat y_t^f-\\hat z_t", size=36, color=SOFT), 5.2, -.1)
        b = at(M("\\hat z_t", "=", "\\eta", "\\,\\hat n_t^f", "+", "\\sigma", "\\,\\hat y_t^f", size=52), 0, .75); c = at(M("\\hat z_t", "=", "\\eta", "(\\hat y_t^f-\\hat z_t)", "+", "\\sigma", "\\,\\hat y_t^f", size=52), 0, -.1)
        d = at(M("\\hat z_t", "=", "\\eta\\,\\hat y_t^f", "-\\eta\\,\\hat z_t", "+\\sigma\\,\\hat y_t^f", size=52), 0, -.95); h = at(M("(1+\\eta)", "\\,\\hat z_t", "=", "(\\sigma+\\eta)", "\\,\\hat y_t^f", size=52), 0, -1.8); z = at(self.frac(56), 0, -2.95)
        col(b, k0=BLUE_, k3=ORANGE_, k6=OK); col(c, k0=BLUE_, k6=OK); col(h, k1=BLUE_, k4=OK)
        self.play(FadeIn(a), run_time=.2); self.point(a)
        def morph(src, dst, pairs):
            self.unpoint(.1); self.play(*[TransformFromCopy(src[i], dst[j]) for i, j in pairs], run_time=.7)
        self.until("consumption", offset=-.5); self.play(FadeIn(r1), run_time=.15); morph(a, b, ((0, 0), (1, 1), (slice(2, 3), slice(2, 4)), (3, 4), (slice(4, 5), slice(5, 7)))); self.point(b[6], inputs=(r1,))
        self.cue("work", show=(r2,), pt=r2); self.until("Put", offset=-.1); morph(b, c, [(i, i) for i in range(7)]); self.point(c[3], inputs=(r2,))
        self.until("Multiply", offset=-.1); morph(c, d, ((0, 0), (1, 1), (slice(2, 4), slice(2, 4)), (slice(4, 7), 4))); self.point(d[2:4]); self.until("One", offset=-.2); morph(d, h, ((0, slice(0, 2)), (1, 2), (slice(2, 5), slice(3, 5)))); self.point(h[0:2], inputs=(d[0], d[3])); self.cue("sigma", pt=h[3:], inputs=(d[2], d[4]))
        self.until("Divide", offset=-.1); morph(h, z, ((4, 0), (2, 1), (slice(0, 4), 2), (1, 3))); self.point(z)
        self.hold()

        # ---- 4. the fraction ----
        self.play(*self.step(4), *self.clear_but(z), run_time=.5); self.play(z.animate.move_to([0, 1.35, 0]), run_time=.4)
        k4 = at(T("productivity +2%,  η = 1", 30, BLUE_), -3.3, .3); w4 = at(T("work = output − productivity", 30, ORANGE_), 3.2, .3)
        t = Table([["\\sigma", "\\text{fraction}", "\\text{output}", "\\text{work}"], ["1", "\\tfrac{2}{2}=1", "+2\\%", "0"], ["2", "\\tfrac{2}{3}", "+1.33\\%", "-0.67\\%"]], widths=[1.6, 2.8, 2.6, 2.6], row_h=.95, size=48, head_size=38); at(t, 0, -1.7); K = t.cells; self.rows(t, 1, 2)
        self.cue("machines", show=(k4,), pt=k4); self.until("sigma", offset=-.4); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.2); self.add(t); self.lit(K[1][0]); self.point(K[1][0]); self.until("two", 2, offset=-.1); self.lit(K[1][1]); self.point(K[1][1], inputs=(K[1][0], z[2])); self.until("rises", offset=-.1); self.lit(K[1][2]); self.point(K[1][2], inputs=(K[1][1], k4)); self.cue("Work", show=(w4,), pt=w4); self.until("nobody", offset=-.1); self.lit(K[1][3]); self.point(K[1][3], inputs=(K[1][2], k4))
        self.until("sigma", 2, offset=-.1); self.lit(K[2][0]); self.point(K[2][0]); self.until("two", 8, offset=-.1); self.lit(K[2][1]); self.point(K[2][1], inputs=(K[2][0], z[2])); self.until("only", offset=-.1); self.lit(K[2][2]); self.point(K[2][2], inputs=(K[2][1], k4)); self.cue("away", pt=w4); self.until("minus", 3, offset=-.1); self.lit(K[2][3]); self.point(K[2][3], inputs=(K[2][2], k4))
        self.hold()

        # ---- 5. neutral ----
        self.play(*self.step(5), *self.clear_but(z), run_time=.5)
        no = [at(T(s, 36, SOFT), x, -.2) for s, x in (("money", -4.2), ("interest rate", 0), ("prices", 4.2))]; cr = [Line(m.get_corner(DL) + DL * .08, m.get_corner(UR) + UR * .08, color=BAD, stroke_width=6) for m in no]
        l1 = at(T("free prices: the central bank cannot change output", 32), 0, -1.7); l2 = at(T("long run: money is neutral", 36, WARM), 0, -2.7)
        self.cue("formula", pt=z)
        for w, m, c5 in zip(("money", "interest", "prices"), no, cr): self.cue(w, show=(m, c5), pt=m)
        self.cue("central", show=(l1,), pt=l1); self.cue("neutral", show=(l2,), pt=l2)
        self.hold()

        # ---- 6. scar ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        def P(t6, v): return np.array([.7 + 1.15 * (t6 - 1), 1.0 + .62 * v, 0])
        ax = Line(P(0, 0), P(5.6, 0), color=SOFT, stroke_width=2); an = T("old normal", 25, SOFT).next_to(P(4.6, 0), UP, buff=.12)
        yf, yy = [0, 0, -1, -2, -2, -2], [0, -4, -5, -2, -2, -2]
        cf = VMobject(color=OK, stroke_width=6).set_points_as_corners([P(i, v) for i, v in enumerate(yf)]); cy = VMobject(color=INK, stroke_width=5).set_points_as_corners([P(i, v - (.06 if i > 2 else 0)) for i, v in enumerate(yy)])
        nf = T("yardstick", 27, OK).next_to(P(3.9, -2.1), DOWN, buff=.2); ny = T("output", 27).next_to(P(2.35, -4.1), RIGHT, buff=.3); yr = at(T("years →", 24, SOFT), 5.2, -2.95); los = DoubleArrow(P(5.3, 0), P(5.3, -2), color=BAD, buff=.03, stroke_width=5, tip_length=.18)
        w6 = [left(T(s, 30), -6.6, y6) for s, y6 in (("lost skills", 1.0), ("less investment, less research", .1), ("lost customers abroad", -.8))]; hy = left(T("hysteresis", 38, WARM), -6.6, -1.9); nn = left(T("disputed, and not in our model", 27, SOFT), -6.6, -2.7)
        self.cue("scar", show=(ax, an, yr)); self.until("People", offset=-.3); self.play(FadeIn(ny), Create(cy), run_time=.8)
        self.cue("skills", show=(w6[0],), pt=w6[0]); self.cue("investment", show=(w6[1],), pt=w6[1]); self.cue("customers", show=(w6[2],), pt=w6[2]); self.until("yardstick", offset=-.1); self.unpoint(.1); self.play(FadeIn(nf), Create(cf), run_time=.8); self.point(nf); self.cue("back", show=(los,), pt=los); self.cue("hysteresis", show=(hy,), pt=hy); self.cue("argue", show=(nn,), pt=nn)
        self.hold()

        # ---- 7. gap ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        x7 = at(M("x_t", "=", "\\hat y_t", "-", "\\hat y_t^f", size=64), 0, 1.4); x7[0].set_color(WARM); x7[4].set_color(OK); k7 = [T(s, 25, c).next_to(x7[i], DOWN, buff=.25) for s, c, i in (("gap", WARM, 0), ("output", SOFT, 2), ("yardstick", OK, 4))]; k7[2].shift(RIGHT * .3)
        sg = at(M("\\sigma=\\eta=1:\\quad\\hat y_t^f=\\hat z_t", size=40, color=SOFT), 0, -.05)
        t = Table([["\\text{town}", "\\hat y", "\\hat z", "\\hat y^f", "x", "\\hat\\varphi"], ["\\text{A}", "2", "0", "0", "2", "4"], ["\\text{B}", "2", "2", "2", "0", "0"]], widths=[1.7, 1.6, 1.6, 1.6, 1.6, 1.8], row_h=.9, size=50, head_size=42); at(t, 0, -1.9); K = t.cells; self.rows(t, 1, 2); K[0][5].set_opacity(0)
        self.cue("differ", show=(x7[2:],), pt=x7[2:]); self.play(FadeIn(k7[1]), FadeIn(k7[2]), run_time=.2); self.cue("gap", show=(x7[:2], k7[0]), pt=x7[0]); self.cue("sigma", show=(sg,), pt=sg)
        def show(r7, *cs):
            self.lit(*[K[r7][i] for i in cs])
        self.until("A", offset=-.1); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0][:5]], run_time=.2); self.add(t); show(1, 0); self.point(K[1][0]); self.until("two", offset=-.1); show(1, 1); self.point(K[1][1]); self.until("machines", offset=-.1); show(1, 2); self.point(K[1][2]); self.until("zero", offset=-.1); show(1, 3); self.point(K[1][3], inputs=(K[1][2],)); self.until("two", 2, offset=-.1); show(1, 4); self.point(K[1][4], inputs=(K[1][1], K[1][3]))
        self.until("B", offset=-.1); show(2, 0); self.point(K[2][0]); self.until("two", 3, offset=-.1); show(2, 1); self.point(K[2][1]); self.until("two", 4, offset=-.1); show(2, 2, 3); self.point(K[2][3], inputs=(K[2][2],)); self.until("zero", 2, offset=-.1); show(2, 4); self.point(K[2][4], inputs=(K[2][1], K[2][3])); self.cue("Same", 1, pt=VGroup(K[1][1], K[2][1])); self.cue("different", pt=VGroup(K[1][4], K[2][4]))
        self.hold()

        # ---- 8. slide 29 ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        w8 = at(M("\\hat w_t-\\hat p_t", "=", "\\eta\\,\\hat n_t", "+", "\\sigma\\,\\hat y_t", size=60), 0, .9); w8[2].set_color(ORANGE_); w8[4].set_color(ORANGE_)
        k8 = [T(s, 25, SOFT).next_to(w8[i], DOWN, buff=.25) for s, i in (("real wage", 0), ("more work", 2), ("richer", 4))]; k8[2].shift(RIGHT * .2)
        r8 = at(M("\\varphi_t", "=", "\\frac{W_t/P_t}{Z_t}", size=48), -4.6, -1.7); c8 = at(M("\\hat\\varphi_t", "=", "\\eta\\,\\hat n_t+\\sigma\\,\\hat y_t", "-", "\\hat z_t", size=60), 1.9, -1.7); c8[0].set_color(WARM); c8[2].set_color(ORANGE_); c8[4].set_color(BLUE_); n8 = at(T("real marginal cost, slide 29", 27, SOFT), 1.9, -2.7)
        self.cue("work", show=(w8[2], k8[1]), pt=w8[2]); self.cue("richer", show=(w8[3:], k8[2]), pt=w8[4]); self.cue("real", show=(w8[:2], k8[0]), pt=w8[0], inputs=(w8[2], w8[4])); self.cue("marginal", show=(r8,), pt=r8); self.cue("ratio", pt=r8[2]); self.until("subtract", offset=-.3); self.unpoint(.1); self.play(TransformFromCopy(w8[2:], c8[2]), FadeIn(c8[3:]), run_time=.6); self.point(c8[3:]); self.cue("There", show=(c8[:2], n8), pt=c8)
        self.hold()

        # ---- 9. slide 30 ----
        self.play(*self.step(9), *self.clear_but(c8), run_time=.5); self.play(c8.animate.scale(.8).move_to([-1.6, 1.75, 0]), run_time=.4)
        rr = at(M("\\hat n_t=\\hat y_t-\\hat z_t", size=36, color=SOFT), 4.9, 1.75); a9 = at(M("\\hat\\varphi_t", "=", "\\eta\\,(\\hat y_t-\\hat z_t)+\\sigma\\,\\hat y_t", "-", "\\hat z_t", size=48), -1.6, .95)
        e9 = at(M("\\hat\\varphi_t", "=", "\\eta\\,\\hat y_t", "-\\eta\\,\\hat z_t", "+\\sigma\\,\\hat y_t", "-\\hat z_t", size=48), -1.6, .18)
        b9 = at(M("\\hat\\varphi_t", "=", "(\\sigma+\\eta)\\,\\hat y_t", "-", "(1+\\eta)\\,\\hat z_t", size=48), -1.6, -.6); d9 = at(M("\\hat\\varphi_t", "=", "(\\sigma+\\eta)", "\\Big[\\hat y_t-", "\\;\\frac{1+\\eta}{\\sigma+\\eta}\\,\\hat z_t", "\\;\\Big]", size=48), -1.6, -1.65); d9[4].set_color(OK)
        yk = at(self.frac(38), 4.9, -1.85); z9 = at(M("\\hat\\varphi_t", "=", "(\\sigma+\\eta)", "\\,x_t", size=60), -1.6, -2.95); z9[0].set_color(WARM); z9[3].set_color(WARM)
        ms = at(T("the slide prints:", 26, SOFT), 4.9, -.15); mf = at(M("(\\eta+\\sigma)(\\hat y_t-\\hat z_t)", size=38, color=SOFT), 4.9, -.7); mx = Line(mf.get_corner(DL), mf.get_corner(UR), color=BAD, stroke_width=5)
        self.cue("Work", show=(rr,), pt=rr); self.until("Put", offset=-.1); morph(c8, a9, [(i, i) for i in range(5)]); self.point(a9[2], inputs=(rr,)); self.until("Multiply", offset=-.1); morph(a9, e9, ((0, 0), (1, 1), (2, slice(2, 5)), (slice(3, 5), 5))); self.point(e9[2:])
        self.until("Sigma", offset=-.2); morph(e9, b9, ((0, 0), (1, 1), (slice(2, 5), 2), (5, slice(3, 5)))); self.point(b9[2], inputs=(e9[2], e9[4])); self.cue("one", pt=b9[4], inputs=(e9[3], e9[5])); self.cue("prints", show=(ms, mf), pt=mf); self.cue("misprint", show=(mx,)); self.cue("just", pt=b9[2])
        self.until("Take", offset=-.1); morph(b9, d9, ((0, 0), (1, 1), (slice(2, 3), slice(2, 4)), (4, slice(4, 6)))); self.point(d9[2]); self.cue("last", pt=d9[4]); self.cue("yardstick", show=(yk,), pt=yk, inputs=(d9[4],)); self.until("So", offset=-.1); morph(d9, z9, ((0, 0), (1, 1), (2, 2), (slice(3, 6), 3))); self.point(z9)
        self.hold()

        # ---- 10. pause ----
        self.play(*self.step(10), *self.clear_but(z9), run_time=.5); self.play(z9.animate.move_to([0, 1.6, 0]), run_time=.4)
        for r7 in (1, 2):
            for m in K[r7]: m.set_opacity(0)
        K[0][5].set_opacity(1); sg = at(M("\\sigma+\\eta=1+1=2", size=42, color=SOFT), 0, .75); at(t, 0, -.8); qs = [T("?", 46, WARM).move_to(K[i][5]) for i in (1, 2)]
        self.cue("sigma", show=(sg,), pt=sg); self.until("A", offset=-.1); self.play(FadeIn(t.rule), *[FadeIn(m) for m in K[0]], run_time=.2); self.add(t); self.lit(*K[1][:5]); self.point(K[1][0]); self.cue("two", 2, pt=K[1][4]); self.until("B", offset=-.1); self.lit(*K[2][:5]); self.point(K[2][0]); self.cue("zero", pt=K[2][4]); self.cue("marginal", show=qs, pt=VGroup(K[0][5], *qs)); self.hold(-.3); self.unpoint(.1); self.countdown(3, [0, -3.2, 0])

        # ---- 11. both towns ----
        self.play(*self.step(11), run_time=.4)
        cA = [left(T(s, 27), -6.7, y7) for s, y7 in (("A:  work +2, consumption +2: pay +4", -2.6),)]; cA2 = left(T("an hour makes +0:  cost +4", 27, WARM), .6, -2.6); cB = left(T("B:  consumption +2: pay +2", 27), -6.7, -3.2); cB2 = left(T("an hour makes +2:  cost 0", 27, WARM), .6, -3.2)
        self.cue("times", pt=K[1][4], inputs=(sg,)); self.until("four", offset=-.1); self.play(FadeOut(qs[0]), run_time=.1); self.lit(K[1][5]); self.point(K[1][5], inputs=(K[1][4], sg)); self.cue("work", show=(cA[0],), pt=cA[0]); self.cue("four", 2, pt=cA[0][-2:]); self.cue("hour", show=(cA2,), pt=cA2)
        self.until("B", offset=-.1); self.point(K[2][0]); self.cue("times", 2, pt=K[2][4], inputs=(sg,)); self.until("all", offset=-.1); self.play(FadeOut(qs[1]), run_time=.1); self.lit(K[2][5]); self.point(K[2][5], inputs=(K[2][4], sg)); self.cue("consume", 2, show=(cB,), pt=cB); self.cue("hour", 2, show=(cB2,), pt=cB2); self.cue("same", pt=cB2[-1:])
        self.hold()

        # ---- 12. inflation, wages ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        def chain(ws, y8, c9): return [at(T(s, 32, c9), x, y8) for s, x in zip(ws, (-4.7, 0, 4.7))]
        A, B = chain(("A:  gap 2", "costs +4%", "prices rise"), 1.2, INK), chain(("B:  gap 0", "costs 0", "prices stay"), .1, INK); arr = [Arrow([x, y8, 0], [x + 1.1, y8, 0], color=WARM, buff=.02) for y8 in (1.2, .1) for x in (-2.8, 1.85)]
        w1 = at(T("needs flexible wages (slide 30)", 34, WARM), 0, -1.2); w2 = at(T("contract: pay stays → the gap alone does not give the cost", 29, SOFT), 0, -2.2)
        self.cue("A", show=(A[0],), pt=A[0]); self.cue("higher", show=(arr[0], A[1], arr[1], A[2]), pt=A[2], inputs=(A[1],)); self.cue("B", show=(B[0],), pt=B[0]); self.cue("nobody", show=(arr[2], B[1], arr[3], B[2]), pt=B[2], inputs=(B[1],)); self.cue("warning", show=(w1,), pt=w1); self.cue("contract", show=(w2,), pt=w2)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=.5)
        q1 = at(T("Is output high?", 34, SOFT), -3.6, 1.4); c1 = Line(q1.get_corner(DL), q1.get_corner(UR), color=BAD, stroke_width=5); q2 = at(T("Is it above the yardstick?", 34, OK), 3.4, 1.4); y1 = at(self.frac(50), -3.6, .1); y2 = at(M("\\hat\\varphi_t", "=", "(\\sigma+\\eta)", "\\,x_t", size=56), 3.4, .1); y2[0].set_color(WARM); y2[3].set_color(WARM)
        p1 = at(T("a boom: more work, more pay, higher costs", 30), 0, -1.25); p2 = at(T("better machines: more output at the same cost", 30), 0, -2.0); nx = at(T("Next: the Phillips curve with the output gap.", 28, SOFT), 0, -3.0)
        self.cue("high", show=(q1, c1), pt=q1); self.cue("higher", show=(q2,), pt=q2); self.cue("free", show=(y1,), pt=y1); self.cue("Now", show=(y2,), pt=y2); self.cue("boom", show=(p1,), pt=p1); self.cue("better", show=(p2,), pt=p2); self.cue("Next", show=(nx,), pt=nx)
        self.hold(.8)
