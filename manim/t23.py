"""Clips for topic 2.3 The household. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t23.py Household
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t23/1080p30/Household.mp4 \
      manim/_build/audio/Household.json manim/_build/t23-household-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t23-household-narrated.mp4 site/media/t23-household.mp4 \
      site/media/t23-household-poster.jpg <t>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t21 import at, left, BLUE_, ORANGE_  # noqa: E402


class Household(Lesson):
    """C1 (note §2-3; lab lesson 2 Watch screen; lecture 2.3 clip 1). Income 14, 5; r 25%, beta 0.8, U = ln C; plans 14/5, 12/7.5, 10/10, 8/12.5.
    Cost 1/C1, gain 0.8 x 1.25 / C2. r 50%: ratio 1.2 (sigma 1), 1.10 (sigma 2). C2 held at 10: C1 = 8.33."""
    TITLE = "Today or later?"
    REF = "2.3 c1"
    STEPS = [
        "Puzzle: rich now, poorer later. How much do you spend now?",
        "Utility: a score for spending.",
        "Marginal utility: what one more basket is worth.",
        "σ says how fast that value falls.",
        "What Rita can afford.",
        "Pause: move one more basket to later?",
        "Compare the cost with the gain.",
        "She moves baskets until cost and gain are equal.",
        "The rule: the Euler equation.",
        "A higher interest rate moves spending to later.",
        "If tomorrow is given, spending today falls.",
        "Now you know why Rita saves.",
    ]
    SAY = [
        "Rita is a singer, and she's famous right now. For ten years, she'll earn fourteen baskets of goods a month. After that, only five. If you were Rita, how much would you spend now? And how much would you keep for later?",
        "First, how good is a basket? Give spending a score. Economists call it utility. Here, it's the logarithm. Two baskets: zero point six nine. Three: one point one. Four: one point three nine. More is better. But look at the gains. From two to three, zero point four one. From three to four, zero point two nine. Each extra basket adds less than the one before.",
        "For a very small step, the gain per basket is the slope of the curve. It's called marginal utility. For the logarithm, it's one over C. With four baskets, one more is worth zero point two five. With five, zero point two. With ten, only zero point one. The more you have, the less one more is worth.",
        "People differ, so slide eleven has a dial: sigma. Marginal utility is C, to the power minus sigma. Say your consumption doubles. If sigma is one, marginal utility falls to one half. If sigma is two, it falls to one fourth. In general, one percent more consumption means about sigma percent less marginal utility.",
        "Back to Rita. For every basket she saves, the bank gives her one point two five baskets later. If she spends all fourteen now, she has five later. If she spends twelve, she saves two. With interest, that's two point five. Plus her income of five: seven point five later.",
        "So here's the question. Her plan is twelve now, and seven point five later. Should she move one more small basket to later? Pause, and think.",
        "Giving up a basket has a cost: one over twelve, or zero point zero eight three. And there's a gain. One point two five baskets come back. Rita is a bit impatient, so later utility counts only zero point eight. The two multiply to exactly one. So the gain is one over seven point five. That's zero point one three three. The gain is larger. She should save more. And spending all fourteen? There, the cost is zero point zero seven one, and the gain zero point two. Even further from equal.",
        "So she goes on. At ten, she saves four. That becomes five, plus her income of five: ten later. Now the cost is zero point one. And the gain is zero point one. Equal! What if she goes on to eight? The cost is zero point one two five, the gain only zero point zero eight. Too far. So she stops at ten now, and ten later.",
        "Let's write this down for everybody. On the left, the value of a basket now. On the right, beta: how much later utility counts. Times one plus r: the baskets that come back. Times the value of each basket later. This is the Euler equation. At the best plan, moving a basket costs exactly what it brings.",
        "Let's solve this rule for the ratio: consumption later, over consumption now. Then the interest rate rises to fifty percent. Beta times one plus r is zero point eight, times one point five. That's one point two. With sigma equal to one, later consumption is twenty percent above consumption now. With sigma equal to two, it's only ten percent. A large sigma means: she wants a smooth path, whatever the bank pays.",
        "And what does that do to spending today? Suppose consumption tomorrow stays at ten. With sigma equal to one, consumption today is ten, divided by the one point two from before. That's eight point three three. Before, it was ten. So a higher real rate cuts spending today. This is how a central bank cools demand in our model.",
        "So, back at twenty-five percent interest: what does Rita do? She doesn't spend fourteen. She spends ten now, and ten later, because then no basket is worth moving. Now you can explain why people save, and what interest has to do with it. Next: a household that lives for ever, with money, bonds, and work.",
    ]

    def cue(self, w, o=1, show=(), pt=None, inputs=(), off=-.1, rt=.2):
        """At the o-th `w`: fade in `show`, box `pt`."""
        self.until(w, o, offset=off)
        if show: self.play(*[FadeIn(m) for m in show], run_time=rt)
        if pt is not None: self.point(pt, inputs=inputs, run_time=.25)

    def rows(self, tb, *rs):
        for r in rs: tb.row(r).set_opacity(0)

    def lit(self, *ms, rt=.15):
        self.play(*[m.animate.set_opacity(1) for m in ms], run_time=rt)

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        base, u = -2.3, .24
        def bar(x, h, col, w=1.5): return Rectangle(width=w, height=u * h, color=col, fill_color=col, fill_opacity=.9, stroke_width=0).move_to([x, base + u * h / 2, 0]).set_z_index(-1)
        b1, b2 = bar(-4.2, 14, BLUE_), bar(-1.4, 5, BLUE_)
        n1, n2 = T("14", 40).next_to(b1, UP, buff=.12), T("5", 40).next_to(b2, UP, buff=.12)
        ln = Line([-5.6, base, 0], [0, base, 0], color=SOFT, stroke_width=2); l1, l2 = at(T("now", 30, SOFT), -4.2, base - .35), at(T("later", 30, SOFT), -1.4, base - .35)
        inc = at(T("income, baskets a month", 28, SOFT), -2.8, base - .9); rita = at(T("Rita, a singer", 38, WARM), 3.4, 1.4)
        q1, q2 = at(T("spend now: ?", 38), 3.4, .1), at(T("keep for later: ?", 38), 3.4, -.9)
        self.play(*self.step(1), FadeIn(rita), FadeIn(ln), run_time=.4)
        self.cue("fourteen", show=(b1, n1, l1, inc), pt=n1); self.cue("five", show=(b2, n2, l2), pt=n2); self.cue("spend", show=(q1,), pt=q1); self.cue("keep", show=(q2,), pt=q2)
        self.hold()

        # ---- 2. utility ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        t2 = Table([["\\text{baskets } C", "\\text{utility } \\ln C", "\\text{gain}"], ["1", "0", ""], ["2", "0.69", "0.69"], ["3", "1.10", "0.41"], ["4", "1.39", "0.29"]], widths=[2.8, 3.4, 2.4], row_h=.85, size=50, head_size=38); at(t2, -1.6, -.45); K = t2.cells; self.rows(t2, 1, 2, 3, 4)
        w2 = at(T("less and less", 32, WARM), 4.9, -1.0)
        self.until("score", offset=-.1); self.play(FadeIn(t2.rule), *[FadeIn(m) for m in K[0]], run_time=.3); self.add(t2); self.cue("utility", pt=K[0][1])
        self.until("Two", offset=-.1); self.lit(*K[1][:2], *K[2][:2]); self.point(K[2][1]); self.until("Three", offset=-.1); self.lit(*K[3][:2]); self.point(K[3][1]); self.until("Four", offset=-.1); self.lit(*K[4][:2]); self.point(K[4][1])
        self.until("gains", offset=-.1); self.lit(K[2][2]); self.point(K[0][2]); self.until("zero", 2, offset=-.1); self.lit(K[3][2]); self.point(K[3][2], inputs=(K[2][1], K[3][1])); self.until("zero", 3, offset=-.1); self.lit(K[4][2]); self.point(K[4][2], inputs=(K[3][1], K[4][1]))
        self.cue("less", show=(w2,), pt=VGroup(K[2][2], K[3][2], K[4][2]))
        self.hold()

        # ---- 3. marginal utility ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        ax = Axes(x_range=[0, 11, 1], y_range=[0, 2.6, 1], x_length=6.6, y_length=3.7, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -3.1, -.7)
        cu = ax.plot(np.log, x_range=[1, 10.6], color=BLUE_, stroke_width=5); lu = T("utility ln C", 28, BLUE_).move_to(ax.c2p(3.0, 2.25)); xl = T("baskets C", 24, SOFT).next_to(ax, DOWN, buff=.45)
        def tan(c): d = 1.5; return Line(ax.c2p(c - d, np.log(c) - d / c), ax.c2p(c + d, np.log(c) + d / c), color=WARM, stroke_width=6)
        tk = {c: VGroup(Dot(ax.c2p(c, np.log(c)), color=WARM, radius=.09), T(str(c), 26, SOFT).next_to(ax.c2p(c, 0), DOWN, buff=.12)) for c in (4, 5, 10)}
        f3 = at(M("U'(C)", "=", "\\frac{1}{C}", size=60), 4.0, 1.15); t3 = Table([["C", "1/C"], ["4", "0.25"], ["5", "0.2"], ["10", "0.1"]], widths=[1.6, 2.2], row_h=.75, size=50, head_size=40); at(t3, 4.0, -1.45); K = t3.cells; self.rows(t3, 1, 2, 3)
        self.play(FadeIn(ax), Create(cu), FadeIn(lu), FadeIn(xl), run_time=.7); tg = tan(4); self.until("slope", offset=-.1); self.play(Create(tg), FadeIn(tk[4]), run_time=.3); self.cue("marginal", show=(f3[0],), pt=f3[0]); self.cue("one", show=(f3[1:],), pt=f3[2])
        self.until("four", offset=-.2); self.play(FadeIn(t3.rule), *[FadeIn(m) for m in K[0]], run_time=.15); self.add(t3); self.lit(K[1][0]); self.until("zero", offset=-.1); self.lit(K[1][1]); self.point(K[1][1], inputs=(K[1][0],))
        self.until("five", 2, offset=-.2); self.lit(K[2][0]); self.play(Transform(tg, tan(5)), FadeIn(tk[5]), run_time=.25); self.until("zero", 2, offset=-.1); self.lit(K[2][1]); self.point(K[2][1], inputs=(K[2][0],))
        self.until("ten", offset=-.2); self.lit(K[3][0]); self.play(Transform(tg, Line(ax.c2p(8.6, np.log(10) - .14), ax.c2p(10.9, np.log(10) + .09), color=WARM, stroke_width=6)), FadeIn(tk[10]), run_time=.25); self.until("zero", 3, offset=-.1); self.lit(K[3][1]); self.point(K[3][1], inputs=(K[3][0],))
        self.until("more", 2, offset=-.1); self.point(t3.column(0, [1, 2, 3])); self.until("less", offset=-.1); self.point(t3.column(1, [1, 2, 3]))
        self.hold()

        # ---- 4. sigma ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        ax4 = Axes(x_range=[1, 5, 1], y_range=[0, 1.05, .5], x_length=5.6, y_length=3.6, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax4, -3.5, -.75)
        c1, c2 = ax4.plot(lambda c: 1 / c, x_range=[1, 5], color=BLUE_, stroke_width=5), ax4.plot(lambda c: c ** -2, x_range=[1, 5], color=ORANGE_, stroke_width=5)
        s1, s2 = T("σ = 1", 28, BLUE_).move_to(ax4.c2p(3.6, .43)), T("σ = 2", 28, ORANGE_).move_to(ax4.c2p(1.45, .12)); xt = VGroup(*[T(str(k), 24, SOFT).next_to(ax4.c2p(k, 0), DOWN, buff=.12) for k in (1, 2, 3, 4, 5)]); x4 = T("consumption C", 24, SOFT).next_to(xt, DOWN, buff=.1); y4 = T("marginal utility", 24, SOFT).move_to(ax4.c2p(2.7, .98))
        d1, d2 = Dot(ax4.c2p(2, .5), color=BLUE_, radius=.1), Dot(ax4.c2p(2, .25), color=ORANGE_, radius=.1)
        f4 = at(M("U'(C)", "=", "C^{-\\sigma}", size=66), 3.6, 1.1); f4[2][1:].set_color(WARM)
        a4 = at(VGroup(T("C doubles", 30, SOFT), M("\\sigma=1:\\ \\times\\tfrac12", size=48, color=BLUE_), M("\\sigma=2:\\ \\times\\tfrac14", size=48, color=ORANGE_)).arrange(DOWN, buff=.25), 3.6, -.75); g4 = at(VGroup(T("C up 1%:", 30, OK), T("marginal utility down about σ%", 30, OK)).arrange(DOWN, buff=.15), 3.55, -2.65)
        self.cue("sigma", show=(f4,), pt=f4[2][1:]); self.cue("Marginal", pt=f4); self.until("consumption", offset=-.3); self.unpoint(.1); self.play(FadeIn(ax4), FadeIn(xt), FadeIn(x4), FadeIn(y4), Create(c1), FadeIn(s1), FadeIn(a4[0]), run_time=.4)
        self.cue("half", show=(a4[1], d1), pt=a4[1]); self.until("two", offset=-.2); self.play(Create(c2), FadeIn(s2), run_time=.3); self.cue("fourth", show=(a4[2], d2), pt=a4[2]); self.cue("percent", show=(g4,), pt=g4)
        self.hold()

        # ---- 5. budget (the table stays until step 8) ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        t5 = Table([["\\text{now}", "\\text{saved}", "\\times 1.25", "\\text{later}", "\\text{cost}", "\\text{gain}"], ["14", "0", "0", "5", "0.071", "0.200"], ["12", "2", "2.5", "7.5", "0.083", "0.133"], ["10", "4", "5", "10", "0.100", "0.100"], ["8", "6", "7.5", "12.5", "0.125", "0.080"]], widths=[1.7, 1.7, 1.9, 1.9, 2.1, 2.1], row_h=.8, size=48, head_size=36); at(t5, 0, -.5); K = t5.cells; self.rows(t5, 1, 2, 3, 4); K[0][4].set_opacity(0); K[0][5].set_opacity(0)
        r5 = at(VGroup(T("income: 14 now, 5 later", 28, SOFT), T("1 saved → 1.25 later", 28, OK)).arrange(RIGHT, buff=1.0), 0, 2.0)
        self.play(FadeIn(r5[0]), run_time=.3); self.cue("one", show=(r5[1],), pt=r5[1]); self.until("spends", offset=-.2); self.add(t5); self.play(FadeIn(t5.rule), *[FadeIn(m) for m in K[0][:4]], run_time=.2); self.until("fourteen", offset=-.1); self.lit(*K[1][:3]); self.point(K[1][0]); self.until("five", 2, offset=-.1); self.lit(K[1][3]); self.point(K[1][3])
        self.until("twelve", offset=-.1); self.lit(K[2][0]); self.point(K[2][0]); self.until("two", 2, offset=-.1); self.lit(K[2][1]); self.point(K[2][1]); self.until("two", 3, offset=-.1); self.lit(K[2][2]); self.point(K[2][2], inputs=(K[2][1], r5[1])); self.until("seven", offset=-.1); self.lit(K[2][3]); self.point(K[2][3], inputs=(K[2][2], r5[0]))
        self.hold()

        # ---- 6. pause ----
        keep = VGroup(t5, r5); self.add(keep)
        self.play(*self.step(6), *([FadeOut(self.ptr)] if self.ptr else []), *self._drop_inputs(), run_time=.4); self.ptr = None
        q6 = at(T("one more basket to later: better or worse?", 34, WARM), -.6, -3.15)
        self.cue("twelve", pt=K[2][0]); self.cue("seven", pt=K[2][3]); self.cue("move", show=(q6,), pt=q6); self.hold(-.3); self.unpoint(.1); self.countdown(3, [5.9, -3.0, 0])

        # ---- 7. cost and gain ----
        self.play(*self.step(7), FadeOut(q6), run_time=.4)
        e7 = at(M("\\text{cost}=\\tfrac{1}{12}", size=44), -4.6, -3.2); g7 = at(M("\\text{gain}=", "0.8\\times 1.25", "\\times\\tfrac{1}{7.5}", "=\\ \\tfrac{1}{7.5}", size=44), 1.6, -3.2)
        self.until("cost", offset=-.1); self.lit(K[0][4]); self.play(FadeIn(e7), run_time=.15); self.point(e7, inputs=(K[2][0],)); self.until("zero", offset=-.1); self.lit(K[2][4]); self.point(K[2][4], inputs=(K[2][0], e7)); self.until("gain", offset=-.1); self.lit(K[0][5]); self.point(K[0][5]); self.cue("One", 2, pt=r5[1])
        self.until("zero", 3, offset=-.2); self.play(FadeIn(g7[:2]), run_time=.2); self.point(g7[1][:3]); self.cue("multiply", pt=g7[1]); self.until("gain", 2, offset=-.1); self.play(FadeIn(g7[2:]), run_time=.2); self.point(g7[3], inputs=(K[2][3],)); self.until("zero", 4, offset=-.1); self.lit(K[2][5]); self.point(K[2][5], inputs=(g7[3],)); self.cue("larger", pt=K[2][5], inputs=(K[2][4],))
        e14, g14 = at(M("\\text{cost}=\\tfrac{1}{14}", size=44), -4.6, -3.2), at(M("\\text{gain}=0.8\\times 1.25\\times\\tfrac{1}{5}=\\tfrac{1}{5}", size=44), 1.6, -3.2); self.until("fourteen", offset=-.2); self.play(FadeOut(e7), FadeOut(g7), FadeIn(e14), run_time=.2); self.point(K[1][0]); self.until("zero", 5, offset=-.1); self.lit(K[1][4]); self.point(K[1][4], inputs=(K[1][0],)); self.until("zero", 7, offset=-.1); self.play(FadeIn(g14), run_time=.1); self.lit(K[1][5]); self.point(K[1][5], inputs=(K[1][3],))
        self.hold()

        # ---- 8. stop ----
        self.play(*self.step(8), FadeOut(e14), FadeOut(g14), FadeOut(self.ptr), *self._drop_inputs(), run_time=.4); self.ptr = None
        n8 = at(T("cost = 1 / now        gain = 0.8 × 1.25 / later = 1 / later", 28, SOFT), 0, -3.2); self.play(FadeIn(n8), run_time=.2)
        self.until("ten", offset=-.1); self.lit(K[3][0]); self.point(K[3][0]); self.until("four", offset=-.1); self.lit(K[3][1]); self.point(K[3][1]); self.until("five", offset=-.1); self.lit(K[3][2]); self.point(K[3][2], inputs=(K[3][1],)); self.until("ten", 2, offset=-.1); self.lit(K[3][3]); self.point(K[3][3], inputs=(K[3][2], r5[0]))
        self.until("zero", offset=-.1); self.lit(K[3][4]); self.point(K[3][4], inputs=(K[3][0],)); self.until("zero", 2, offset=-.1); self.lit(K[3][5]); self.point(K[3][5], inputs=(K[3][3],)); self.cue("Equal", pt=VGroup(K[3][4], K[3][5]))
        self.until("eight", offset=-.1); self.lit(*K[4][:4]); self.point(K[4][0]); self.until("zero", 3, offset=-.1); self.lit(K[4][4]); self.point(K[4][4], inputs=(K[4][0],)); self.until("zero", 4, offset=-.1); self.lit(K[4][5]); self.point(K[4][5], inputs=(K[4][3],))
        self.until("stops", offset=-.1); self.play(t5.row(3).animate.set_color(OK), run_time=.2); self.point(t5.row(3))
        self.hold()

        # ---- 9. Euler ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        nb = at(M("\\tfrac{1}{C_1}", "=", "0.8", "\\times", "1.25", "\\times", "\\tfrac{1}{C_2}", size=54, color=SOFT), 0, 1.45)
        F = at(M("C_1^{-\\sigma}", "=", "\\beta", "\\,(1+r)\\,", "C_2^{-\\sigma}", size=92), 0, -.1); F[0].set_color(WARM); F[2].set_color(ACCENT); F[3].set_color(OK); F[4].set_color(BLUE_)
        L = [T("a basket now", 28, WARM), T("patience", 28, ACCENT), T("what comes back", 28, OK), T("a basket later", 28, BLUE_)]
        for d, k, y in zip(L, (0, 2, 3, 4), (-1.35, -1.35, -1.95, -1.35)): d.move_to([F[k].get_x(), y, 0])
        L[3].shift(RIGHT * .5); e9 = at(T("Euler equation: cost of moving a basket = gain", 34), 0, -2.95)
        self.play(FadeIn(nb), run_time=.3); self.until("left", offset=-.1); self.play(TransformFromCopy(nb[0], F[0]), FadeIn(F[1]), FadeIn(L[0]), run_time=.4); self.point(F[0]); self.until("beta", offset=-.1); self.play(TransformFromCopy(nb[2], F[2]), FadeIn(L[1]), run_time=.35); self.point(F[2])
        self.until("Times", offset=-.1); self.play(TransformFromCopy(nb[4], F[3]), FadeIn(L[2]), run_time=.35); self.point(F[3]); self.until("Times", 2, offset=-.1); self.play(TransformFromCopy(nb[6], F[4]), FadeIn(L[3]), run_time=.35); self.point(F[4]); self.cue("Euler", show=(e9,), pt=F); self.cue("costs", pt=e9)
        self.hold()

        # ---- 10. ratio ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        f10 = at(M("\\frac{C_2}{C_1}", "=", "\\big[\\beta(1+r)\\big]^{1/\\sigma}", size=60), -3.5, 1.05); n10 = at(M("0.8", "\\times", "1.5", "=", "1.2", size=60), 3.4, 1.05); n10[4].set_color(WARM)
        def pair(x, h, col, s, g):
            y0, v = -2.35, 1.9
            A = Rectangle(width=1.1, height=v, color=col, fill_color=col, fill_opacity=.45, stroke_width=0).move_to([x - .75, y0 + v / 2, 0]).set_z_index(-1); B = Rectangle(width=1.1, height=v * h, color=col, fill_color=col, fill_opacity=.95, stroke_width=0).move_to([x + .75, y0 + v * h / 2, 0]).set_z_index(-1)
            return VGroup(A, B, T("now", 26, SOFT).move_to([x - .75, y0 - .28, 0]), T("later", 26, SOFT).move_to([x + .75, y0 - .28, 0])), T(s, 34, col).move_to([x, y0 - .75, 0]), T(g, 34, WARM).next_to(B, RIGHT, buff=.4)
        P1, S1, G1 = pair(-3.6, 1.2, BLUE_, "σ = 1", "+20%"); P2, S2, G2 = pair(2.6, 1.2 ** .5, ORANGE_, "σ = 2", "+10%"); r10 = M("1.2^{1/2}\\approx 1.10", size=40, color=SOFT).next_to(G2, UP, buff=.35).shift(RIGHT * .5)
        r0 = at(T("β = 0.8,   r: 25% → 50%", 30, OK), 3.4, 1.9)
        self.cue("ratio", show=(f10,), pt=f10[0]); self.cue("interest", show=(r0,), pt=r0); self.cue("Beta", pt=f10[2][1:7]); self.cue("zero", show=(n10[:3],), pt=n10[:3]); self.cue("one", 3, show=(n10[3:],), pt=n10[4], inputs=(n10[0], n10[2]))
        self.cue("sigma", show=(P1, S1), pt=S1); self.cue("twenty", show=(G1,), pt=G1, inputs=(n10[4],)); self.cue("sigma", 2, show=(P2, S2), pt=S2); self.cue("ten", show=(G2, r10), pt=G2, inputs=(r10,)); self.cue("smooth", pt=P2[:2])
        self.hold()

        # ---- 11. today ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        base, u = -2.2, .3
        a0, a1 = bar(-5.0, 10, BLUE_, 1.2), bar(-3.5, 10, BLUE_, 1.2); z0, z1 = bar(-1.0, 10 / 1.2, WARM, 1.2), bar(.5, 10, BLUE_, 1.2)
        for g, h in ((a0, 10), (a1, 10), (z0, 10 / 1.2), (z1, 10)): g.stretch_to_fit_height(u * h).move_to([g.get_x(), base + u * h / 2, 0])
        num = [T(s, 30, c).next_to(g, UP, buff=.1) for g, s, c in ((a0, "10", INK), (a1, "10", INK), (z0, "8.33", WARM), (z1, "10", INK))]; dn = [T(s, 24, SOFT).move_to([g.get_x(), base - .28, 0]) for g, s in ((a0, "today"), (a1, "tomorrow"), (z0, "today"), (z1, "tomorrow"))]
        h1, h2 = at(T("r = 25%", 32), -4.25, base - .8), at(T("r = 50%", 32, WARM), -.25, base - .8)
        f11 = at(M("C_1", "=", "\\frac{C_2}{\\beta(1+r)}", size=56), 4.3, .7); m11 = at(M("\\frac{10}{1.2}", "=", "8.33", size=56), 4.3, -.85); m11[2].set_color(WARM); s11 = at(T("with σ = 1", 28, SOFT), 4.3, 1.75); k11 = at(T("β(1 + r) = 0.8 × 1.5 = 1.2", 26, SOFT), 4.3, -1.95); w11 = at(VGroup(T("higher real rate:", 30, OK), T("spend less today", 30, OK)).arrange(DOWN, buff=.15), 4.6, -2.95)
        self.play(FadeIn(a0), FadeIn(a1), FadeIn(num[0]), FadeIn(num[1]), FadeIn(dn[0]), FadeIn(dn[1]), FadeIn(h1), run_time=.4); self.cue("tomorrow", show=(z1, num[3], dn[3], h2), pt=num[3]); self.cue("sigma", show=(s11, f11), pt=s11); self.cue("ten", 2, show=(m11[0], k11), pt=m11[0], inputs=(num[3],))
        self.cue("eight", show=(m11[1:], z0, num[2], dn[2]), pt=num[2], inputs=(m11[0],)); self.cue("ten", 3, pt=num[0]); self.cue("cuts", show=(w11,), pt=w11)
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        o14 = at(T("spend 14 now", 40, SOFT), -3.6, 1.0); x14 = Cross(o14, stroke_color=BAD, stroke_width=5); o10 = at(T("10 now, 10 later", 46, OK), 3.0, 1.0); r12 = at(T("r = 25%", 28, SOFT), 3.0, .3); f12 = at(M("C_1^{-\\sigma}", "=", "\\beta(1+r)\\,C_2^{-\\sigma}", size=64), 0, -.6)
        fi = at(T("Now you can say why people save, and what interest has to do with it.", 29), 0, -1.75); nx = at(T("Next: a household that lives for ever, with money, bonds and work.", 30, SOFT), 0, -2.75)
        self.cue("interest", show=(r12,), pt=r12); self.cue("fourteen", show=(o14,)); self.play(Create(x14), run_time=.25); self.cue("ten", show=(o10,), pt=o10); self.cue("because", show=(f12,), pt=f12); self.cue("Now", 2, show=(fi,), pt=fi); self.cue("Next", show=(nx,), pt=nx)
        self.hold(.8)


class Doors(Household):
    """C2 (note §4; lab lesson 3 Watch screen; lecture 2.3 clip 2). Rita: P 10, W 160, N .5, M 20, B 40, i 25%, profits 1 basket, C 10, lambda .1.
    Hugo: w 50, C 10, V = 5 ln 10 = 11.51. One euro is worth 0.010 in goods, less work, bonds and cash."""
    TITLE = "One euro, four doors"
    REF = "2.3 c2"
    STEPS = [
        "Puzzle: where is one more euro worth the most?",
        "Rita's account for one period, in euros.",
        "The same account in baskets: slide 14.",
        "An endless plan. Start with somebody simpler: Hugo.",
        "One number for his whole future: the value V.",
        "The trick: everything after today is V again.",
        "Pause: would 12 baskets today be better than 10?",
        "He would lose more tomorrow than he wins today.",
        "Rita's value function, with her budget: slide 16.",
        "Two doors for today: goods and less work.",
        "Two doors into tomorrow: bonds and cash.",
        "At the best plan, all four doors are equal.",
    ]
    SAY = [
        "Rita has a job, some cash, and some bonds. And in her hand, she has one more euro. There are four doors. She can buy goods. She can buy a bond. She can keep the euro as cash. Or she can do without it, and work a tiny bit less. Her plan is already the best one. So behind which door is the euro worth the most?",
        "Let's look at her account for one period. Eighty euros of wages come in. Twenty euros of old cash. Fifty euros from old bonds, with interest. And ten euros of profits. Together, one hundred sixty. Now, what goes out? Ten baskets of goods, for one hundred euros. Twenty euros of new cash. And forty euros of new bonds. Again, one hundred sixty.",
        "But utility depends on baskets, not on euros. A basket costs ten euros, so divide everything by ten. Sixteen baskets come in, and sixteen go out. With letters, this is slide fourteen. Goods, new cash, and new bonds, on the left. Wages, old cash, old bonds, and profits, on the right. And look at the interest rate on the old bonds. It has a small t minus one. It was fixed last period. A new rate pays only next period.",
        "Now, the hard part. Rita plans for this period, and for all later ones. That's an endless list of choices. So let's start with somebody simpler. Hugo is retired. He has fifty baskets in the bank, and nothing else. If he spends ten, forty are left. With twenty-five percent interest, they grow back to fifty. So he can spend ten, for ever. And later utility counts zero point eight for him. That's beta. Times one point two five, that's exactly one. So the same amount every time is his best plan.",
        "What is this plan worth to him? In each period, he gets the logarithm of ten. But later periods count less: zero point eight, then zero point six four, and so on. These weights add up to five. So the whole future is worth five, times two point three zero three. That's eleven point five one. We call this number V of fifty. V is the value function: the score of the best plan, for a given start.",
        "And here's the trick. Take zero point eight out of everything that comes later. What's left in the bracket is the same problem again, only with tomorrow's savings. So the bracket is just V of tomorrow's savings. His score is the utility of today, plus zero point eight times V of tomorrow. That's called the Bellman equation. He no longer chooses an endless list. He chooses one number: how much to spend today.",
        "Let's test it. Today, Hugo could spend twelve baskets, instead of ten. That's more utility today. But he leaves less for tomorrow. Would this raise his score? Pause, and think.",
        "With ten, today gives two point three zero three, and tomorrow nine point two one. Together, eleven point five one three. With twelve, today gives two point four eight five. That's more. But tomorrow, he starts with forty-seven point five. Again he spends one fifth of it each time: nine point five. So tomorrow gives only nine point zero zero five. Together, eleven point four nine. That's less. He loses more tomorrow than he wins today. So ten is the best.",
        "Back to Rita. She carries two things into tomorrow: bonds and cash. So her value function has two slots. What she brought along from last period is given. These are the state variables. What she decides now are the choice variables: goods, work, new bonds, and new cash. And her choices have to fit the budget. So we add the budget, with its price, lambda. That's slide sixteen. Now we can move each choice a little, and ask what it's worth.",
        "First door: goods. In her account, she buys ten baskets, at ten euros each. One more basket is worth one over C. That's zero point one. This is lambda. But a euro buys only one tenth of a basket. So in goods, a euro is worth zero point zero one. Second door: less work. The last bit of work costs her chi, times N. Chi says how much effort hurts: three point two. And N is one half, because she works half of her time. That makes one point six utils, per unit of time. Her wage for all of her time is one hundred sixty euros. So a euro less saves her one point six over one hundred sixty. Zero point zero one again.",
        "Third door: a bond. It pays twenty-five percent, so the euro becomes one euro twenty-five tomorrow. A basket still costs ten euros. So that buys zero point one two five baskets, each still worth zero point one. This is V one, the slope for bonds. And tomorrow counts zero point eight. That makes zero point zero one. Last door: cash. Tomorrow, it's still one euro. Seen from today, that's worth zero point zero zero eight. But cash also helps with the shopping today. With her twenty euros of cash, that adds zero point zero zero two. Together: zero point zero one.",
        "So, behind which door is the euro worth the most? You might say: the bond, because it pays interest. But at the best plan, all four are worth the same. If one were worth more, she'd move a euro there. That's what the four equations on slide seventeen say, and now you can read them. Next: we followed the euro into tomorrow with a story. The envelope theorem shows that the story is right.",
    ]

    def door(self, x, name, col):
        d = RoundedRectangle(width=2.5, height=3.0, corner_radius=.1, color=col, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([x, -1.0, 0]).set_z_index(-2)
        k = Dot([x + .95, -1.1, 0], radius=.08, color=col); n = T(name, 32, col).move_to([x, .95, 0])
        return VGroup(d, k, n)

    def construct(self):
        self.begin()
        X, NM, CO = (-4.8, -1.6, 1.6, 4.8), ("goods", "a bond", "cash", "less work"), (BLUE_, OK, WARM, ORANGE_)
        # ---- 1. puzzle ----
        D = [self.door(x, n, c) for x, n, c in zip(X, NM, CO)]
        eu = VGroup(Circle(radius=.36, color=WARM, stroke_width=5), T("€1", 28, WARM)).move_to([0, 1.75, 0])
        qs = [T("?", 60, SOFT).move_to([x, -1.0, 0]) for x in X]
        self.play(*self.step(1), run_time=.4)
        self.cue("euro", show=(eu,), pt=eu)
        for w, o, d in (("goods", 1, D[0]), ("bond", 1, D[1]), ("cash", 2, D[2]), ("work", 1, D[3])): self.cue(w, o, show=(d,), pt=d[2])
        self.until("which", offset=-.1); self.unpoint(.1); self.play(*[FadeIn(q) for q in qs], run_time=.3)
        self.hold()

        # ---- 2. account in euros (stays for step 3) ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        def acc(rows, x, head):
            t = Table([["\\text{" + head + "}", "\\text{euros}", "\\text{baskets}"]] + [["\\text{" + a + "}", b, c] for a, b, c in rows], widths=[3.7, 1.2, 1.5], row_h=.62, size=38, head_size=32)
            for r in t.cells[1:]: r[0].align_to([x - 3.1, 0, 0], LEFT)
            t.shift([x, 1.35, 0]); 
            for r in t.cells[1:]: r[0].align_to([x - 3.1, 0, 0], LEFT)
            t.set_opacity(0); return t
        ti = acc([("wages", "80", "8"), ("old cash", "20", "2"), ("old bonds + interest", "50", "5"), ("profits", "10", "1"), ("sum", "160", "16")], -3.4, "comes in")
        to = acc([("goods", "100", "10"), ("new cash", "20", "2"), ("new bonds", "40", "4"), ("sum", "160", "16")], 3.4, "goes out")
        I, O = ti.cells, to.cells
        for r in O[4]: r.shift(DOWN * .62)
        self.add(ti, to)
        def on(r, *cs): self.lit(*[r[c] for c in cs])
        self.until("Eighty", offset=-.15); self.lit(I[0][0], I[0][1], ti.rule); on(I[1], 0, 1); self.point(I[1][1]); self.until("Twenty", offset=-.1); on(I[2], 0, 1); self.point(I[2][1]); self.until("Fifty", offset=-.1); on(I[3], 0, 1); self.point(I[3][1]); self.until("ten", offset=-.1); on(I[4], 0, 1); self.point(I[4][1])
        self.until("one", 2, offset=-.1); on(I[5], 0, 1); self.point(I[5][1], inputs=[I[k][1] for k in (1, 2, 3, 4)]); self.until("Ten", 2, offset=-.2); self.lit(O[0][0], O[0][1], to.rule); on(O[1], 0); self.point(O[1][0]); self.until("one", 3, offset=-.1); on(O[1], 1); self.point(O[1][1])
        self.until("Twenty", 2, offset=-.1); on(O[2], 0, 1); self.point(O[2][1]); self.until("forty", offset=-.1); on(O[3], 0, 1); self.point(O[3][1]); self.until("one", 4, offset=-.1); on(O[4], 0, 1); self.point(O[4][1], inputs=[O[k][1] for k in (1, 2, 3)])
        self.hold()

        # ---- 3. baskets, slide 14 ----
        self.play(*self.step(3), FadeOut(self.ptr), *self._drop_inputs(), run_time=.4); self.ptr = None
        pr = at(T("a basket costs €10", 28, OK), 0, 2.0)
        self.cue("basket", show=(pr,), pt=pr); self.until("divide", offset=-.1); self.lit(I[0][2], O[0][2], *[I[k][2] for k in (1, 2, 3, 4)], *[O[k][2] for k in (1, 2, 3)], rt=.3); self.point(I[1][2], inputs=(I[1][1], pr))
        self.until("Sixteen", offset=-.1); self.lit(I[5][2]); self.point(I[5][2], inputs=[I[k][2] for k in (1, 2, 3, 4)]); self.until("sixteen", 2, offset=-.1); self.lit(O[4][2]); self.point(O[4][2], inputs=[O[k][2] for k in (1, 2, 3)])
        f3 = at(M("C_t", "+\\frac{M_t}{P_t}", "+\\frac{B_t}{P_t}", "=", "\\frac{W_t}{P_t}N_t", "+\\frac{M_{t-1}}{P_t}", "+", "(1+i_{t-1})", "\\frac{B_{t-1}}{P_t}", "+\\,\\Pi_t", size=44), 0, -2.6)
        self.cue("Goods", show=(f3[0],), pt=f3[0]); self.cue("cash", show=(f3[1],), pt=f3[1]); self.cue("bonds", show=(f3[2],), pt=f3[2]); self.cue("Wages", show=(f3[3], f3[4]), pt=f3[4]); self.cue("cash", 2, show=(f3[5],), pt=f3[5]); self.cue("bonds", 2, show=(f3[6:9],), pt=f3[7:9]); self.cue("profits", show=(f3[9],), pt=f3[9])
        self.cue("interest", pt=f3[7]); self.cue("small", pt=f3[7][3:7]); n3 = at(T("a new rate pays next period", 26, OK).set_opacity(1), 0, -3.55); self.cue("new", 3, show=(n3,), pt=n3)
        self.hold()

        # ---- 4. Hugo ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        li = VGroup(*[T(s, 34, SOFT) for s in ("now", "next", "then", "then", "…")]).arrange(RIGHT, buff=.9); at(li, 0, 1.55)
        self.cue("this", show=(li[0],)); self.cue("all", show=(li[1:],)); self.cue("endless", pt=li)
        hu = at(T("Hugo, retired", 36, WARM), 0, 1.55)
        def node(s, sub, x, col=INK): return VGroup(T(s, 54, col), T(sub, 25, SOFT)).arrange(DOWN, buff=.18).move_to([x, .05, 0])
        a, b, c = node("50", "savings", -5.0), node("40", "left in the bank", 0), node("50", "savings next time", 5.0)
        r1, r2 = Arrow([-4.2, .25, 0], [-1.0, .25, 0], color=SOFT, buff=.1), Arrow([1.0, .25, 0], [4.2, .25, 0], color=SOFT, buff=.1); l1, l2 = T("spends 10", 28, BLUE_).next_to(r1, UP, buff=.12), T("× 1.25", 28, OK).next_to(r2, UP, buff=.12)
        self.until("Hugo", offset=-.3); self.unpoint(.1); self.play(FadeOut(li), FadeIn(hu), run_time=.2); self.point(hu); self.cue("fifty", show=(a,), pt=a[0]); self.cue("ten", show=(r1, l1), pt=l1); self.cue("forty", show=(b,), pt=b[0], inputs=(a[0], l1)); self.cue("twenty-five", show=(r2, l2), pt=l2); self.cue("fifty", 2, show=(c,), pt=c[0], inputs=(b[0], l2))
        k4 = at(M("\\beta(1+r)", "=", "0.8", "\\times", "1.25", "=", "1", size=52), 0, -1.75); g4 = at(T("β: how much later utility counts, r: the interest rate", 26, SOFT), 0, -.95); w4 = at(T("the same amount in every period is best", 30, OK), 0, -2.75)
        self.cue("spend", pt=l1); self.cue("zero", show=(k4[:3],), pt=k4[2]); self.cue("beta", show=(g4,), pt=k4[0][:1]); self.cue("Times", show=(k4[3:5],), pt=k4[4]); self.cue("exactly", show=(k4[5:],), pt=k4[6], inputs=(k4[2], k4[4])); self.cue("same", show=(w4,), pt=w4)
        self.hold()

        # ---- 5. V ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        s5 = at(M("\\ln 10", "+", "0.8", "\\ln 10", "+", "0.64", "\\ln 10", "+\\dots", size=56), 0, 1.35)
        h5 = at(T("50 baskets, spends 10 each time", 26, SOFT), 0, 2.05)
        t5 = at(M("1+0.8+0.64+\\dots", "=", "\\frac{1}{1-0.8}", "=", "5", size=50), 0, .05); m5 = at(M("5", "\\times", "2.303", "=", "11.51", size=60), 0, -1.35); m5[4].set_color(WARM); v5 = at(M("V(50)", "=", "11.51", size=60), -3.6, -2.75); v5[2].set_color(WARM); e5 = T("the score of the best plan,", 28, OK), T("for a given start", 28, OK); g5 = at(VGroup(*e5).arrange(DOWN, buff=.12), 2.6, -2.75)
        self.play(FadeIn(h5), run_time=.2); self.cue("logarithm", show=(s5[0],), pt=s5[0]); self.cue("zero", show=(s5[1:4],), pt=s5[2]); self.cue("zero", 2, show=(s5[4:7],), pt=s5[5]); self.cue("on", show=(s5[7],)); self.cue("weights", show=(t5[:3],), pt=t5[0]); self.cue("five", show=(t5[3:],), pt=t5[4], inputs=(t5[0],))
        self.cue("five", 2, show=(m5[0],), pt=m5[0]); self.cue("two", show=(m5[1:3],), pt=m5[2], inputs=(s5[0],)); self.cue("eleven", show=(m5[3:],), pt=m5[4], inputs=(m5[0], m5[2])); self.cue("V", show=(v5,), pt=v5); self.cue("score", show=(g5,), pt=g5)
        self.hold()

        # ---- 6. Bellman ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        A = at(M("\\ln C_0", "+", "0.8", "\\ln C_1", "+", "0.64", "\\ln C_2", "+\\dots", size=54), 0, 1.35)
        B = at(M("\\ln C_0", "+", "0.8", "\\big[", "\\ln C_1", "+", "0.8", "\\ln C_2", "+\\dots", "\\big]", size=54), 0, .2)
        E = at(M("V(w)", "=", "\\max_C", "\\{", "\\ln C", "+", "0.8", "V(w')", "\\}", size=66), 0, -1.55); E[4].set_color(BLUE_); E[6:8].set_color(OK)
        lb = T("today", 28, BLUE_).next_to(E[4], DOWN, buff=.35), T("best plan from w′", 28, OK).next_to(E[6:8], DOWN, buff=.35)
        lb[1].set_x(3.3); be = at(T("Bellman equation: one choice instead of an endless list", 32), 0, -3.15)
        self.play(FadeIn(A), run_time=.3); self.cue("zero", pt=A[2]); self.until("everything", offset=-.1); self.play(TransformFromCopy(A[0], B[0]), TransformFromCopy(A[1:3], B[1:3]), TransformFromCopy(A[3:], B[3:]), run_time=.6); self.cue("bracket", pt=B[3:]); self.until("bracket", 2, offset=-.1); self.play(TransformFromCopy(B[3:], E[7]), run_time=.5); self.point(E[7])
        self.until("utility", offset=-.1); self.play(TransformFromCopy(B[0], E[4]), FadeIn(E[:4]), FadeIn(lb[0]), run_time=.35); self.point(E[4]); self.until("plus", offset=-.1); self.play(FadeIn(E[5:7]), FadeIn(E[8]), FadeIn(lb[1]), run_time=.25); self.point(E[6:8]); self.cue("Bellman", show=(be,), pt=VGroup(E, *lb)); self.cue("one", pt=E[4])
        self.hold()

        # ---- 7. pause (table stays for 8) ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        f7 = at(M("\\ln C", "+", "0.8\\,V(w')", size=46, color=SOFT), 0, 1.75); w7 = at(T("w′ = 1.25 × (50 − C)", 26, SOFT), 0, 1.1)
        t7 = Table([["\\text{today } C", "\\text{tomorrow } w'", "\\ln C", "0.8\\,V(w')", "\\text{score}"], ["10", "50", "2.303", "9.210", "11.513"], ["12", "47.5", "2.485", "9.005", "11.490"]], widths=[2.2, 2.9, 2.1, 2.5, 2.3], row_h=.95, size=52, head_size=36); at(t7, 0, -.85); K = t7.cells; self.rows(t7, 1, 2)
        self.play(FadeIn(f7), FadeIn(w7), FadeIn(t7.rule), *[FadeIn(m) for m in K[0]], run_time=.3); self.add(t7); self.lit(K[1][0], K[1][1])
        self.until("twelve", offset=-.1); self.lit(K[2][0]); self.point(K[2][0]); self.cue("utility", pt=K[0][2]); self.until("less", offset=-.1); self.lit(K[2][1]); self.point(K[2][1], inputs=(K[2][0], w7)); q7 = at(T("a higher score?", 34, WARM), 0, -3.0); self.cue("raise", show=(q7,), pt=q7); self.hold(-.3); self.unpoint(.1); self.countdown(3, [5.9, -3.0, 0])

        # ---- 8. answer ----
        self.play(*self.step(8), FadeOut(q7), run_time=.4)
        def cell(w, o, r, c, inp=()): self.until(w, o, offset=-.1); self.lit(K[r][c]); self.point(K[r][c], inputs=inp)
        cell("two", 1, 1, 2, (K[1][0],)); cell("nine", 1, 1, 3, (K[1][1],)); cell("eleven", 1, 1, 4, (K[1][2], K[1][3])); cell("two", 3, 2, 2, (K[2][0],)); n8 = at(M("\\text{one fifth of }47.5:\\ ", "9.5", "\\qquad 0.8\\times 5\\times\\ln 9.5", "=9.005", size=38), 0, -2.5); self.cue("starts", pt=K[2][1]); self.cue("fifth", show=(n8[:2],), pt=n8[1], inputs=(K[2][1],)); self.until("nine", 3, offset=-.1); self.lit(K[2][3]); self.play(FadeIn(n8[2:]), run_time=.15); self.point(K[2][3], inputs=(n8[2],)); cell("eleven", 2, 2, 4, (K[2][2], K[2][3])); self.cue("less", pt=K[2][4], inputs=(K[1][4],))
        d8 = at(T("today: +0.182        tomorrow: −0.205", 32, BAD), 0, -3.2); self.cue("loses", show=(d8,), pt=d8); self.until("ten", 2, offset=-.1); self.play(t7.row(1).animate.set_color(OK), run_time=.2); self.point(t7.row(1))
        self.hold()

        # ---- 9. Rita's value function ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        F = at(M("V(", "B_{t-1},M_{t-1}", ")", "=", "\\max\\{", "U_t", "+", "\\beta E_t", "V(B_t,M_t)", size=54), 0, 1.3); G = at(M("+\\ ", "\\lambda_t", "\\,(\\text{comes in}-\\text{goes out})", "\\}", size=50), 1.2, .25); G[1].set_color(WARM)
        st = VGroup(T("state: given", 30, ACCENT), M("B_{t-1},\\ M_{t-1}", size=48)).arrange(DOWN, buff=.25); ch = VGroup(T("choice: decided now", 30, OK), M("C_t,\\ N_t,\\ B_t,\\ M_t", size=48)).arrange(DOWN, buff=.25); at(st, -3.6, -1.6); at(ch, 2.8, -1.6); nn = at(T("C goods, N work, B bonds, M cash, λ price of the budget", 26, SOFT), 0, -3.0)
        self.cue("bonds", show=(F[8], nn), pt=F[8]); self.cue("value", show=(F[:3],), pt=F[:3]); self.cue("given", show=(st[1],), pt=st[1]); self.cue("state", show=(st[0],), pt=st[0]); self.cue("choice", show=(ch,), pt=ch[1]); self.cue("fit", show=(F[3:8],), pt=F[4:9]); self.cue("add", show=(G,), pt=G[2]); self.cue("lambda", pt=G[1])
        self.hold()

        # ---- 10. goods, less work ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        def col(x, n, c): return at(T(n, 38, c), x, 1.6)
        h1, h2 = col(-3.6, "goods", BLUE_), col(3.4, "less work", ORANGE_); sep = Line([0, 1.8, 0], [0, -3.1, 0], color=SOFT, stroke_width=1.5)
        a1 = at(M("\\text{one basket: }", "\\frac{1}{C}=\\frac{1}{10}=", "0.1", "=\\lambda", size=42), -3.6, .55); a2 = at(M("\\text{one euro: }", "\\frac{1}{10}", "\\text{ basket}", size=42), -3.6, -.75); a3 = at(M("\\tfrac{1}{10}", "\\times", "0.1", "=", "0.010", size=52), -3.6, -2.2); a3[4].set_color(WARM)
        b1 = at(M("\\text{effort: }", "\\chi", "N", "=", "3.2", "\\times", "0.5", "=", "1.6", size=42), 3.4, .55); g10 = at(T("χ: how much effort hurts, N: time at work", 24, SOFT), 3.4, -.1); c10 = at(T("from before: she buys C = 10 baskets, and a basket costs €10", 26, SOFT), 0, 2.15); b2 = at(M("\\text{wage, all her time: }", "160", size=42), 3.4, -.75); b3 = at(M("\\frac{1.6}{160}", "=", "0.010", size=52), 3.4, -2.2); b3[2].set_color(WARM)
        self.cue("goods", show=(h1, sep), pt=h1); self.cue("account", show=(c10,), pt=c10); self.cue("one", 2, show=(a1[:2],), pt=a1[1]); self.cue("zero", show=(a1[2],), pt=a1[2]); self.cue("lambda", show=(a1[3],), pt=a1[2:4]); self.cue("tenth", show=(a2,), pt=a2[1]); self.cue("zero", 2, show=(a3,), pt=a3[4], inputs=(a2[1], a1[2]))
        self.cue("less", show=(h2,), pt=h2); self.cue("costs", show=(b1[:3],), pt=b1[1:3]); self.cue("effort", show=(g10,), pt=b1[1]); self.cue("three", show=(b1[3:5],), pt=b1[4]); self.cue("half", show=(b1[5:7],), pt=b1[6]); self.cue("one", 7, show=(b1[7:],), pt=b1[8], inputs=(b1[4], b1[6])); self.cue("wage", show=(b2,), pt=b2[1]); self.cue("saves", show=(b3[0],), pt=b3[0], inputs=(b1[8], b2[1])); self.cue("zero", 4, show=(b3[1:],), pt=b3[2], inputs=(b3[0],))
        self.hold()

        # ---- 11. bond, cash ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        h1, h2 = col(-3.6, "a bond", OK), col(3.4, "cash", WARM); sep = Line([0, 1.8, 0], [0, -3.1, 0], color=SOFT, stroke_width=1.5)
        c1 = at(M("\\text{tomorrow: }", "1.25", "\\text{ euros}", size=42), -3.6, .75); c2 = at(M("\\text{buys }", "0.125", "\\text{ baskets, each worth }", "0.1", size=42), -3.6, -.15); c3 = at(M("V_1=0.125\\times 0.1=", "0.0125", size=42), -3.6, -.95); c11 = at(T("from before: a basket costs €10 and is worth 0.1, bonds pay 25%, β = 0.8", 26, SOFT), 0, 2.15); c4 = at(M("0.8", "\\times", "0.0125", "=", "0.010", size=50), -3.6, -2.2); c4[4].set_color(WARM)
        e1 = at(M("\\text{tomorrow: }", "1", "\\text{ euro}", size=42), 3.4, .75); e2 = at(M("0.8\\times 0.1\\times 0.1=", "0.008", size=42), 3.4, -.15); e3 = at(M("\\text{shopping today: }", "\\tfrac{0.04}{20}=", "0.002", size=42), 3.4, -.95); g11 = at(T("γ/M: weight of money 0.04, cash €20", 26, SOFT), 3.4, -1.5); e4 = at(M("0.008+0.002", "=", "0.010", size=50), 3.4, -2.2); e4[2].set_color(WARM)
        self.cue("bond", show=(h1, sep), pt=h1); self.cue("pays", show=(c11,), pt=c11); self.cue("becomes", show=(c1,), pt=c1[1]); self.cue("zero", show=(c2[:2],), pt=c2[1], inputs=(c1[1],)); self.cue("zero", 2, show=(c2[2:],), pt=c2[3]); self.cue("V", show=(c3,), pt=c3[1], inputs=(c2[1], c2[3])); self.cue("zero", 3, show=(c4[:3],), pt=c4[0], inputs=(c3[1],)); self.cue("zero", 4, show=(c4[3:],), pt=c4[4], inputs=(c4[0], c4[2]))
        self.cue("cash", show=(h2,), pt=h2); self.cue("still", 3, show=(e1,), pt=e1[1]); self.cue("zero", 6, show=(e2,), pt=e2[1], inputs=(e2[0],)); self.cue("shopping", show=(e3[0],), pt=e3[0]); self.cue("With", 2, show=(e3[1], g11), pt=e3[1]); self.cue("zero", 9, show=(e3[2],), pt=e3[2], inputs=(e3[1],)); self.cue("Together", show=(e4,), pt=e4[2], inputs=(e2[1], e3[2]))
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        D = [self.door(x, n, c) for x, n, c in zip(X, NM, CO)]; vs = [T("0.010", 38, INK).move_to([x - .05, -.7, 0]) for x in X]
        eu = VGroup(Circle(radius=.36, color=WARM, stroke_width=5), T("€1", 28, WARM)).move_to([0, 1.75, 0]); fs = [M(s, size=38).move_to([x, -1.85, 0]) for s, x in zip(("\\frac{1}{P}C^{-\\sigma}", "\\beta E V_1", "\\begin{gathered}\\text{shopping}\\\\{}+\\beta E V_2\\end{gathered}", "\\chi N^{\\eta}/W"), X)]
        for f in fs:
            if f.width > 2.3: f.scale_to_fit_width(2.3)
        self.play(*[FadeIn(d) for d in D], FadeIn(eu), run_time=.4); self.cue("bond", pt=D[1][2]); xx = Cross(D[1][2], stroke_color=BAD, stroke_width=5)
        self.until("But", offset=-.1); self.unpoint(.1); self.play(Create(xx), run_time=.2); self.until("four", offset=-.1); self.play(FadeOut(xx), *[FadeIn(v) for v in vs], run_time=.3); self.point(VGroup(*vs)); self.until("equations", offset=-.1); self.play(*[FadeIn(f) for f in fs], run_time=.3); self.point(VGroup(*fs))
        fi = at(T("Now you can read the four equations of slide 17 (Rita has σ = 1 and η = 1).", 26), 0, -2.95); nx = at(T("Next: why the story about tomorrow is right (envelope theorem).", 28, SOFT), 0, -3.5); self.cue("now", show=(fi,), pt=fi); self.cue("Next", show=(nx,)); self.cue("envelope", pt=nx)
        self.hold(.8)
