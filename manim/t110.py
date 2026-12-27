"""Clips for topic 1.10 Summary and exercises. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t110.py Story
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t110/1080p30/Story.mp4 \
      manim/_build/audio/Story.json manim/_build/t110-story-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t110-story-narrated.mp4 site/media/t110-story.mp4 \
      site/media/t110-story-poster.jpg <t>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t18 import at, BLUE_, ORANGE_  # noqa: E402


def path(target, n, c=0.0, lam=2 / 3, p0=2.0):
    r = [(p0, 0.0)]
    for _ in range(n):
        p, x = r[-1]
        q = (c * target + (1 - c) * p + lam * (x + target)) / (1 + lam)
        r.append((q, x + target - q))
    return r


class Story(Lesson):
    """C1 (note §2.2–2.8, 2.11; lab lesson 1 Watch screen; lecture 1.10 clip 1). Money growth 5 → 8, g 3, λ 2/3: inflation 2, 3.20, 4.64, 5.65, 5.99, 5.80, gap 0, 1.80,
    2.16, 1.51, 0.52, −0.29. Announced and believed: 5 and 0. Correlation of inflation with the gap, years 0–10: lag 0 −0.14, lag 1 0.39, lag 2 0.95. Illustrative."""
    TITLE = "One decision, followed for ten years"
    REF = "1.10 c1"
    STEPS = [
        "Puzzle: one decision, two opposite reports.",
        "Start at the end: the long run.",
        "Rule 1: money that prices don't use up goes into output.",
        "Rule 2: prices speed up only in a boom.",
        "Year 1: both rules at the same time.",
        "Pause: what happens to output in year 2?",
        "Year 2: output is at its peak, but inflation is not.",
        "Years 3 and 4: inflation overshoots, and the boom ends.",
        "Output first, prices later, and in the end only prices.",
        "The same decision, but announced and believed.",
        "Would you find the link in the data?",
        "Now you can read the summary slide as one story.",
    ]
    SAY = [
        "A central bank lets money grow faster, for good, and tells nobody. Two years later Ana writes: it created output. Thirty years later Ben writes: it created nothing but inflation. They studied the same decision. So who is right?",
        "Let's start at the end. Money used to grow by five percent a year. Normal output growth took three, so inflation was two. Now money grows by eight. Output still takes three, so in the long run inflation is five. That is Ben's report. But how does the economy get there?",
        "Here is the first rule. Of the eight percent, three go into normal growth. That leaves five. Whatever prices don't use up goes into extra output. So the output gap, which is how far output is above normal, is last year's gap, plus five, minus inflation.",
        "And the second rule, the Phillips curve. Nobody knows about the new policy, so people expect last year's inflation. Prices go up faster than that only when the gap is positive. Here, by two thirds of the gap. So inflation can't jump. It has to climb, and it needs a boom to climb.",
        "Year one. We need two numbers that fit both rules. Inflation three point two, and a gap of one point eight. Check the first rule: zero plus five minus three point two is one point eight. Check the second: two plus two thirds of one point eight is three point two. Both fit.",
        "Now year two. Inflation has gone up from two to three point two. Does the boom already shrink, or does it still grow? Take a guess.",
        "It still grows. Inflation is now four point six four. That is less than five, so there is still money left for output. The gap goes up to two point one six. The second rule fits, too: three point two, plus two thirds of two point one six. This is the moment when Ana writes her report. But look at inflation. Is it finished? No. There is a boom, and in a boom prices speed up.",
        "Year three. Inflation is five point six five. Now prices use up more than five, and the gap falls to one point five one. Again, both rules fit. Year four: inflation peaks at five point nine nine, and the gap is down to zero point five two. Inflation has to go above five. That's the only way to bring output back.",
        "Let the years run. There are small waves, and then the gap is zero and inflation is five. So output comes first, in a hump, with its peak in year two. Prices come later, with their peak in year four. And in the end only prices are left. Ana and Ben are both right. They just looked at different years.",
        "Now play it again. But this time the bank announces its plan, and everybody believes it. People expect five percent at once. Then inflation is five at once, and zero plus five minus five is zero. No boom at all. The same money, a different effect. So Ana's two point one six was never a constant. It was true for people who did not know.",
        "Suppose you only had the numbers of the first story. Compare inflation with the gap of the same year. The correlation is minus zero point one four. It looks as if there were no link! But the boom comes first. Compare inflation with the gap two years earlier, and the correlation is zero point nine five. And real data also have other shocks, and banks that react.",
        "So this is the summary slide. In the short run, output, in a hump. Prices later. In the long run, only prices. And if the policy itself changes, old numbers can fail. Then you need to know how people decide. That's why the slide ends with: we need theory. Next come the exercises, and then the New Keynesian model.",
    ]

    def construct(self):
        P = path(5, 14)
        PI, X = [p for p, _ in P], [x for _, x in P]
        assert [f"{v:.2f}" for v in PI[:6]] == ["2.00", "3.20", "4.64", "5.65", "5.99", "5.80"] and [f"{v:.2f}" for v in X[:5]] == ["0.00", "1.80", "2.16", "1.51", "0.52"]
        r = [np.corrcoef(PI[k:11], X[:11 - k])[0, 1] for k in range(3)]
        assert [f"{v:.2f}" for v in r] == ["-0.14", "0.39", "0.95"]
        PC, XC = BLUE_, ORANGE_
        sh = lambda *c_: [m.animate.set_opacity(1) for m in c_]
        self.begin()

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        dec = at(T("The bank lets money grow faster, for good.", 34), 0, 1.35)
        def report(name, when, what, x, col):
            box = RoundedRectangle(width=5.9, height=3.0, corner_radius=0.2, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3).set_z_index(-1)
            return VGroup(box, T(name, 36, col).move_to([0, 0.95, 0]), T(when, 28, SOFT).move_to([0, 0.3, 0]), T(what, 32).move_to([0, -0.55, 0])).move_to([x, -1.1, 0])
        A = report("Ana", "after 2 years", "“It created output.”", -3.3, XC); B = report("Ben", "after 30 years", "“Nothing but inflation.”", 3.3, PC)
        self.until("central", offset=-0.1); self.play(FadeIn(dec), run_time=0.3)
        self.until("Two", offset=-0.1); self.play(FadeIn(A[0]), FadeIn(A[1]), FadeIn(A[2]), run_time=0.25); self.until("created", offset=-0.2); self.play(FadeIn(A[3]), run_time=0.2); self.point(A[3])
        self.until("Thirty", offset=-0.1); self.play(FadeIn(B[0]), FadeIn(B[1]), FadeIn(B[2]), run_time=0.25); self.until("created", 2, offset=-0.2); self.play(FadeIn(B[3]), run_time=0.2); self.point(B[3])
        self.until("same", offset=-0.1); self.point(dec); self.until("who", offset=-0.1); self.unpoint(); self.hold()

        # ---- 2. long run ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        t = Table([["", "\\text{money growth}", "\\text{normal output growth}", "\\text{inflation}"], ["\\text{before}", "5", "3", "2"], ["\\text{after}", "8", "3", "5"]], widths=[2.2, 3.3, 4.4, 2.6], row_h=1.1, size=54, head_size=38); at(t, 0, -0.1); K = t.cells
        for i in (1, 2): t.row(i).set_opacity(0)
        fm = at(T("inflation = money growth − normal output growth", 30, SOFT), 0, -2.3); ill = at(T("% a year; illustrative numbers", 24, SOFT), 0, -3.1)
        self.play(FadeIn(t), FadeIn(ill), run_time=0.3)
        self.until("five", offset=-0.1); self.play(*sh(K[1][0], K[1][1]), run_time=0.15); self.point(K[1][1]); self.until("three", offset=-0.1); self.play(*sh(K[1][2]), run_time=0.15); self.point(K[1][2])
        self.until("two", offset=-0.1); self.play(*sh(K[1][3]), FadeIn(fm), run_time=0.15); self.point(K[1][3], inputs=(K[1][1], K[1][2]))
        self.until("eight", offset=-0.1); self.play(*sh(K[2][0], K[2][1]), run_time=0.15); self.point(K[2][1]); self.until("three", 2, offset=-0.1); self.play(*sh(K[2][2]), run_time=0.15); self.point(K[2][2])
        self.until("five", 2, offset=-0.1); self.play(*sh(K[2][3]), run_time=0.15); self.point(K[2][3], inputs=(K[2][1], K[2][2])); self.hold()

        # ---- 3. rule 1 ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        u = 1.25
        bar = lambda w, x0, col: Rectangle(width=w * u, height=0.95, stroke_width=2, color=col, fill_color=col, fill_opacity=0.35).move_to([(-5 + (x0 + w / 2) * u), 0.75, 0]).set_z_index(-1)
        b3, b5 = bar(3, 0, SOFT), bar(5, 3, WARM)
        l3 = T("3: normal growth", 28).move_to(b3); l5 = T("5: what is left", 28).move_to(b5)
        whole = BraceBetweenPoints([-5, 1.3, 0], [5, 1.3, 0], direction=UP, color=INK); lw = T("8% money growth", 28).next_to(whole, UP, buff=0.08); VGroup(whole, lw).shift(DOWN * 0.05)
        bp, bx = bar(3.2, 3, PC).shift(DOWN * 1.45), bar(1.8, 6.2, XC).shift(DOWN * 1.45)
        lp = T("prices", 28, PC).move_to(bp); lx = T("extra output", 26, XC).move_to(bx)
        eq1 = M("\\text{gap}", "=", "\\text{last gap}", "+", "5", "-", "\\text{inflation}", size=56); eq1[0].set_color(XC); eq1[2].set_color(XC); eq1[6].set_color(PC); at(eq1, 0, -2.2)
        gapn = at(T("gap: how many % output is above normal", 26, SOFT), 0, -3.05)
        self.until("eight", offset=-0.1); self.play(FadeIn(whole), FadeIn(lw), run_time=0.2); self.until("three", offset=-0.1); self.play(FadeIn(b3), FadeIn(l3), run_time=0.2); self.point(l3)
        self.until("five", offset=-0.1); self.play(FadeIn(b5), FadeIn(l5), run_time=0.2); self.point(l5); self.until("prices", offset=-0.1); self.play(FadeIn(bp), FadeIn(lp), run_time=0.2); self.point(lp); self.until("extra", offset=-0.1); self.play(FadeIn(bx), FadeIn(lx), run_time=0.2); self.point(lx)
        self.until("gap", offset=-0.1); self.play(FadeIn(eq1[0]), FadeIn(gapn), run_time=0.2); self.point(eq1[0]); self.until("last", offset=-0.1); self.play(FadeIn(eq1[1:3]), run_time=0.15); self.point(eq1[2])
        self.until("five", 2, offset=-0.1); self.play(FadeIn(eq1[3:5]), run_time=0.15); self.point(eq1[4], inputs=(l5,)); self.until("minus", offset=-0.1); self.play(FadeIn(eq1[5:]), run_time=0.15); self.point(eq1[6], inputs=(lp,)); self.hold()

        # ---- 4. rule 2 ----
        self.unpoint(); self.play(*self.step(4), *self.clear_but(eq1, *eq1), run_time=0.5)
        rule1 = M("\\text{gap}", "=", "\\text{last gap}", "+", "5", "-", "\\text{inflation}", size=42); rule1[0].set_color(XC); rule1[2].set_color(XC); rule1[6].set_color(PC); at(rule1, -3.55, 1.6)
        self.play(ReplacementTransform(eq1, rule1), run_time=0.6)
        eq2 = M("\\text{inflation}", "=", "\\text{last inflation}", "+", "\\tfrac23", "\\times", "\\text{gap}", size=56); eq2[0].set_color(PC); eq2[2].set_color(PC); eq2[6].set_color(XC); at(eq2, 0, -0.2)
        e1 = at(T("what people expect", 26, SOFT), eq2[2].get_x(), 0.6)
        no = at(T("no boom: inflation stays where it is", 30, WARM), 0, -1.9)
        self.until("Phillips", offset=-0.1); self.play(FadeIn(eq2[0:2]), run_time=0.2); self.until("last", offset=-0.1); self.play(FadeIn(eq2[2]), FadeIn(e1), run_time=0.2); self.point(eq2[2])
        self.until("gap", offset=-0.1); self.play(FadeIn(eq2[3]), FadeIn(eq2[6]), run_time=0.2); self.point(eq2[6]); self.until("two", offset=-0.1); self.play(FadeIn(eq2[4:6]), run_time=0.15); self.point(eq2[4])
        self.until("jump", offset=-0.1); self.point(eq2[0]); self.until("boom", offset=-0.2); self.play(FadeIn(no), run_time=0.2); self.point(no); self.hold()

        # ---- 5. year 1 ----
        self.unpoint(); self.play(*self.step(5), *self.clear_but(rule1, *rule1, eq2, *eq2), run_time=0.5)
        rule2 = M("\\text{inflation}", "=", "\\text{last inflation}", "+", "\\tfrac23", "\\times", "\\text{gap}", size=42); rule2[0].set_color(PC); rule2[2].set_color(PC); rule2[6].set_color(XC); at(rule2, 3.55, 1.6)
        self.play(ReplacementTransform(eq2, rule2), run_time=0.5)
        rows = [["\\text{year}", "\\text{inflation}", "\\text{gap}"], ["0", "2.00", "0.00"], ["1", "3.20", "1.80"], ["2", "4.64", "2.16"], ["3", "5.65", "1.51"], ["4", "5.99", "0.52"]]
        tb = Table(rows, widths=[1.1, 1.9, 1.5], row_h=0.66, size=42, head_size=34); at(tb, -4.5, -1.5); C = tb.cells
        for i in range(1, 6): C[i][1].set_color(PC); C[i][2].set_color(XC)
        for i in range(2, 6): tb.row(i).set_opacity(0)
        ax = Axes(x_range=[0, 12.4, 1], y_range=[-1, 6.6, 1], x_length=7.4, y_length=4.0, tips=False, axis_config={"color": SOFT, "include_ticks": True, "tick_size": 0.05}); at(ax, 2.9, -1.2)
        labs = VGroup(*[T(str(v), 22, SOFT).next_to(ax.c2p(v, -1), DOWN, buff=0.1) for v in (2, 4, 6, 8, 10, 12)], *[T(str(v), 22, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.12) for v in (0, 2, 5)], T("year", 22, SOFT).next_to(ax.c2p(0.4, -1), DOWN, buff=0.1))
        leg = VGroup(T("inflation", 24, PC), T("output gap", 24, XC)).arrange(RIGHT, buff=0.6).move_to(ax.c2p(9.2, 3.1))
        five = DashedLine(ax.c2p(0, 5), ax.c2p(12.4, 5), color=PC, stroke_width=2, stroke_opacity=0.7)
        dp = [Dot(ax.c2p(i, PI[i]), radius=0.08, color=PC) for i in range(13)]; dx = [Dot(ax.c2p(i, X[i]), radius=0.08, color=XC) for i in range(13)]
        sp = [Line(ax.c2p(i, PI[i]), ax.c2p(i + 1, PI[i + 1]), color=PC, stroke_width=4) for i in range(12)]; sx = [Line(ax.c2p(i, X[i]), ax.c2p(i + 1, X[i + 1]), color=XC, stroke_width=4) for i in range(12)]
        self.play(FadeIn(tb), FadeIn(ax), FadeIn(labs), FadeIn(five), FadeIn(leg), FadeIn(dp[0]), FadeIn(dx[0]), run_time=0.4)
        self.until("three", offset=-0.1); self.play(*sh(C[2][0], C[2][1]), Create(sp[0]), FadeIn(dp[1]), run_time=0.25); self.point(C[2][1])
        self.until("one", 2, offset=-0.1); self.play(*sh(C[2][2]), Create(sx[0]), FadeIn(dx[1]), run_time=0.25); self.point(C[2][2])
        ck1 = VGroup(M("0 + 5 - 3.20 = 1.80", size=36, color=XC), M("2 + \\tfrac23 \\times 1.80 = 3.20", size=36, color=PC))
        ck1[0].next_to(rule1, DOWN, buff=0.16); ck1[1].next_to(rule2, DOWN, buff=0.12)
        self.until("zero", offset=-0.1); self.play(FadeIn(ck1[0]), run_time=0.2); self.point(ck1[0], inputs=(C[1][2], C[2][1], C[2][2])); self.until("second", 1, offset=-0.1); self.point(rule2); self.until("two", 4, offset=-0.1)
        self.play(FadeIn(ck1[1]), run_time=0.2); self.point(ck1[1], inputs=(C[1][1], C[2][2], C[2][1])); self.hold()

        # ---- 6. pause ----
        self.unpoint(); self.play(*self.step(6), FadeOut(ck1), run_time=0.5)
        q = at(T("?", 60, WARM), 0, 0); q.move_to(ax.c2p(2, 2.0))
        self.until("three", offset=-0.1); self.point(C[2][1], inputs=(C[1][1],)); self.until("boom", offset=-0.1); self.point(C[2][2]); self.until("guess", offset=-0.1); self.unpoint(); self.play(FadeIn(q), run_time=0.2); self.hold(); self.countdown(where=ax.c2p(6.5, 1.4))

        # ---- 7. year 2 ----
        self.play(*self.step(7), FadeOut(q), run_time=0.5)
        self.until("four", offset=-0.1); self.play(*sh(C[3][0], C[3][1]), Create(sp[1]), FadeIn(dp[2]), run_time=0.25); self.point(C[3][1])
        c2 = M("1.80 + 5 - 4.64 = 2.16", size=36, color=XC).next_to(rule1, DOWN, buff=0.16)
        self.until("less", offset=-0.1); self.point(five); self.until("gap", offset=-0.1); self.play(FadeIn(c2), run_time=0.15); self.play(*sh(C[3][2]), Create(sx[1]), FadeIn(dx[2]), run_time=0.2); self.point(C[3][2], inputs=(c2, C[2][2], C[3][1]))
        d2 = M("3.20 + \\tfrac23 \\times 2.16 = 4.64", size=36, color=PC).next_to(rule2, DOWN, buff=0.12)
        self.until("second", offset=-0.1); self.play(FadeIn(d2), run_time=0.2); self.point(d2, inputs=(C[2][1], C[3][2], C[3][1]))
        an = T("Ana", 26, XC).next_to(dx[2], UP, buff=0.12); self.until("Ana", offset=-0.1); self.play(FadeIn(an), run_time=0.2); self.point(an)
        self.until("inflation", 2, offset=-0.1); self.point(C[3][1]); self.until("boom", offset=-0.1); self.point(C[3][2]); self.until("speed", offset=-0.1); self.point(rule2); self.hold()

        # ---- 8. years 3, 4 ----
        self.unpoint(); self.play(*self.step(8), FadeOut(c2), FadeOut(d2), run_time=0.5)
        self.until("five", offset=-0.1); self.play(*sh(C[4][0], C[4][1]), Create(sp[2]), FadeIn(dp[3]), run_time=0.25); self.point(C[4][1])
        c3 = M("2.16 + 5 - 5.65 = 1.51", size=36, color=XC).next_to(rule1, DOWN, buff=0.16)
        self.until("more", offset=-0.1); self.point(five); self.until("gap", offset=-0.1); self.play(FadeIn(c3), run_time=0.15); self.play(*sh(C[4][2]), Create(sx[2]), FadeIn(dx[3]), run_time=0.2); self.point(C[4][2], inputs=(c3, C[3][2], C[4][1]))
        d3 = M("4.64 + \\tfrac23 \\times 1.51 = 5.65", size=36, color=PC).next_to(rule2, DOWN, buff=0.12)
        self.until("both", offset=-0.1); self.play(FadeIn(d3), run_time=0.2); self.point(d3, inputs=(C[3][1], C[4][2], C[4][1]))
        self.until("four", offset=-0.1); self.unpoint(); self.play(*sh(C[5][0]), FadeOut(c3), FadeOut(d3), run_time=0.15); self.until("five", 5, offset=-0.1); self.play(*sh(C[5][1]), Create(sp[3]), FadeIn(dp[4]), run_time=0.25); self.point(C[5][1])
        c4 = M("1.51 + 5 - 5.99 = 0.52", size=36, color=XC).next_to(rule1, DOWN, buff=0.16)
        self.until("gap", 2, offset=-0.1); self.play(FadeIn(c4), run_time=0.15); self.play(*sh(C[5][2]), Create(sx[3]), FadeIn(dx[4]), run_time=0.2); self.point(C[5][2], inputs=(c4, C[4][2], C[5][1]))
        self.until("above", offset=-0.1); self.point(VGroup(dp[3], dp[4])); self.until("only", offset=-0.1); self.point(rule1); self.hold()

        # ---- 9. ten years ----
        self.unpoint(); self.play(*self.step(9), FadeOut(c4), run_time=0.5)
        self.until("years", offset=0.0)
        for i in range(4, 12): self.play(Create(sp[i]), FadeIn(dp[i + 1]), Create(sx[i]), FadeIn(dx[i + 1]), run_time=0.22)
        px = T("peak: year 2", 24, XC).next_to(ax.c2p(2, 2.16), RIGHT, buff=0.75).shift(UP * 0.12); pp = T("peak: year 4", 24, PC).next_to(ax.c2p(4, 5.99), UP, buff=0.12).shift(RIGHT * 0.6)
        self.until("zero", offset=-0.1); self.point(dx[12]); self.until("five", offset=-0.1); self.point(dp[12]); self.until("hump", offset=-0.1); self.play(FadeIn(px), run_time=0.2); self.point(px)
        self.until("later", offset=-0.1); self.play(FadeIn(pp), run_time=0.2); self.point(pp); self.until("end", offset=-0.1); self.point(VGroup(dp[11], dp[12]))
        be = T("Ben: year 30 →", 26, PC).next_to(dp[12], DOWN, buff=0.18, aligned_edge=RIGHT); self.until("Ana", offset=-0.1); self.point(an); self.until("Ben", offset=-0.1); self.play(FadeIn(be), run_time=0.15); self.point(be); self.hold()

        # ---- 10. announced ----
        self.unpoint(); old = VGroup(*sp, *sx, *dp[1:], *dx[1:])
        self.play(*self.step(10), FadeOut(tb), FadeOut(px), FadeOut(pp), FadeOut(be), FadeOut(an), FadeOut(old), run_time=0.5)
        news = at(T("announced and believed", 32, OK), -4.4, -0.05)
        r2n = M("\\text{inflation}", "=", "5", "+", "\\tfrac23", "\\times", "\\text{gap}", size=42); r2n[0].set_color(PC); r2n[2].set_color(OK); r2n[6].set_color(XC); at(r2n, 3.55, 1.6)
        ex = at(T("people expect 5 at once", 28, OK), -4.4, -0.75)
        np_ = [Dot(ax.c2p(i, 5), radius=0.08, color=PC) for i in range(1, 13)]; nx = [Dot(ax.c2p(i, 0), radius=0.08, color=XC) for i in range(1, 13)]
        lp_ = VGroup(Line(ax.c2p(0, 2), ax.c2p(1, 5), color=PC, stroke_width=4), Line(ax.c2p(1, 5), ax.c2p(12, 5), color=PC, stroke_width=4)); lx_ = Line(ax.c2p(0, 0), ax.c2p(12, 0), color=XC, stroke_width=4)
        self.until("announces", offset=-0.1); self.play(FadeIn(news), run_time=0.2); self.until("expect", offset=-0.1); self.play(FadeIn(ex), TransformMatchingTex(rule2, r2n), run_time=0.5); self.point(r2n[2])
        self.until("inflation", offset=-0.1); self.play(Create(lp_), *[FadeIn(d) for d in np_], run_time=0.4); self.point(np_[0]); c5 = at(M("0 + 5 - 5 = 0", size=44, color=XC), -4.4, -1.6)
        self.until("zero", offset=-0.1); self.play(FadeIn(c5), run_time=0.2); self.point(c5, inputs=(rule1,)); self.until("No", offset=-0.1); self.play(Create(lx_), *[FadeIn(d) for d in nx], run_time=0.3); self.point(VGroup(nx[0], nx[-1]))
        ac = VGroup(T("Ana's 2.16", 30, XC), T("only if nobody knows", 26, SOFT)).arrange(DOWN, buff=0.32); at(ac, -4.4, -2.75); self.until("Ana's", offset=-0.1); self.play(FadeIn(ac), run_time=0.2); self.point(ac[0]); self.until("know", offset=-0.2); self.point(ac[1]); self.hold()

        # ---- 11. data ----
        self.unpoint(); self.play(*self.step(11), *self.clear_but(ax, labs, *labs, dp[0], dx[0]), run_time=0.5)
        self.play(*[FadeIn(m) for m in (*sp, *sx, *dp[1:], *dx[1:])], run_time=0.4)
        lb = VGroup(T("inflation", 24, PC).next_to(ax.c2p(4.2, 6.0), UP, buff=0.12), T("gap", 24, XC).next_to(ax.c2p(2.2, 2.2), UR, buff=0.08)); self.play(FadeIn(lb), run_time=0.2)
        tc = Table([["\\text{inflation and the gap of}", "\\text{correlation}"], ["\\text{the same year}", "-0.14"], ["\\text{2 years earlier}", "0.95"]], widths=[3.7, 1.9], row_h=0.85, size=36, head_size=27); at(tc, -4.0, -0.5); D = tc.cells
        for i in (1, 2): tc.row(i).set_opacity(0)
        self.play(FadeIn(tc), run_time=0.2)
        self.until("same", offset=-0.1); self.play(*sh(D[1][0]), run_time=0.15); self.point(D[1][0]); self.until("minus", offset=-0.1); self.play(*sh(D[1][1]), run_time=0.15); self.point(D[1][1])
        gh = VGroup(*[Line(ax.c2p(i + 2, X[i]), ax.c2p(i + 3, X[i + 1]), color=WARM, stroke_width=4) for i in range(10)])
        gl = T("gap, moved 2 years", 24, WARM).next_to(ax.c2p(8.3, 0.4), UP, buff=0.3)
        self.until("two", offset=-0.1); self.play(*sh(D[2][0]), run_time=0.15); self.point(D[2][0]); self.play(FadeIn(gh), FadeIn(gl), run_time=0.3); self.until("nine", offset=-0.5); self.play(*sh(D[2][1]), run_time=0.15); self.point(D[2][1])
        yr = at(T("years 0 to 10", 22, SOFT), -4.0, -2.05); rd = at(VGroup(T("real data: other shocks,", 25, SOFT), T("and a bank that reacts", 25, SOFT)).arrange(DOWN, buff=0.12), -4.0, -2.95); self.play(FadeIn(yr), run_time=0.1); self.until("real", offset=-0.1); self.play(FadeIn(rd), run_time=0.2); self.point(rd); self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        L = VGroup(T("Short run: output, in a hump", 36, XC), T("Prices later", 36, PC), T("Long run: only prices", 36, PC), T("New policy: old numbers can fail", 36, WARM), T("“We need theory”", 42, OK)).arrange(DOWN, buff=0.38); at(L, 0, -0.55)
        nxt = at(T("Next: the exercises, then the New Keynesian model", 26, SOFT), 0, -3.35)
        for w, o, m in (("short", 1, L[0]), ("later", 1, L[1]), ("long", 1, L[2]), ("policy", 1, L[3]), ("theory", 1, L[4])):
            self.until(w, o, offset=-0.3); self.play(FadeIn(m), run_time=0.2); self.point(m)
        self.until("Next", offset=-0.1); self.unpoint(); self.play(FadeIn(nxt), run_time=0.2); self.hold(1.2)


class Break(Lesson):
    """C2 (note §3.2–3.6, 3.10; lab lesson 2 Watch screen; lecture 1.10 clip 2). Effect of money 1.0 before 1999, 0.4 after; 9 old and 24 new years: mix 18.6/33 = 0.56, bias 0.16;
    se 1/√33 = 0.17, 1/√24 = 0.20; typical miss 0.24 vs 0.20; Chow (60 − 36)/3 / (36/27) = 6 > 2.96; power 18%; −d₀π₁: −1 → −1.8. Illustrative."""
    TITLE = "Start in 1990 or in 1999?"
    REF = "1.10 c2"
    STEPS = [
        "Puzzle: 33 years of data, or only 24?",
        "In 1999 the rule changed.",
        "Suppose the effect of money fell from 1.0 to 0.4.",
        "Ana's mix: an average of two worlds.",
        "Ben's problem: fewer years, more luck.",
        "Pause: who is typically closer to 0.4?",
        "Bias and luck in one number: the typical miss.",
        "But without a break, Ana wins.",
        "The Chow test: one line for all years, or two?",
        "Compare the gain with pure luck.",
        "Careful: “not rejected” is not “no break”.",
        "A break is also information.",
        "Now you can defend your start year.",
    ]
    SAY = [
        "Ana and Ben study what money does to output in Portugal today. Their data end in twenty twenty-two. Ana starts in nineteen ninety, so she has thirty-three years. Ben starts in nineteen ninety-nine, when the euro began. He has only twenty-four. Who gets the better answer?",
        "What happened in nineteen ninety-nine? Before, Portugal's own central bank decided about money in Portugal. Since then, the European Central Bank decides, and it looks at the whole euro area. New rule, new expectations. And when the rule changes, the numbers in an estimated equation can change, too.",
        "Let's imagine we knew the truth. Before the euro, one more point of money growth raised output growth by one point. Today it raises it by only zero point four. That is the number both of them want to find.",
        "Ana's regression knows nothing about the change. It takes the average over all her years. Nine old years times one, plus twenty-four new years times zero point four, makes eighteen point six. Divide by thirty-three, and you get zero point five six. That is zero point one six too high. A miss like this stays, no matter how often you repeat the study. It is called a bias.",
        "Ben uses only new years, so on average he hits zero point four. But he has fewer years, so luck moves his estimate more. In our example, the standard error is one over the square root of the number of years. For Ana that is zero point one seven. For Ben, zero point two. So Ben aims at the right place, but Ana has the steadier hand.",
        "So Ana has a bias, and Ben has more luck in his estimate. Who is typically closer to the truth? Take a guess.",
        "We put both into one number, the typical miss. Square the bias, square the standard error, add them, and take the root. For Ana, the squares are zero point zero two seven and zero point zero three. The root of the sum is zero point two four. Ben has no bias, so his typical miss is just zero point two. Ben wins, with nine years less.",
        "But now suppose the euro had changed nothing. Then the old years are as good as the new ones. Ana has no bias, and her typical miss is only zero point one seven. Ben's is still zero point two. So everything depends on the size of the break. And in real life, nobody tells you that.",
        "So Ana has to test. This is the Chow test. Run the regression for all years, and add up the squared errors: sixty. Then run it for the old years alone: eight. And for the new years alone: twenty-eight. Together, thirty-six. So two separate lines fit better. But is that more than luck?",
        "Compute F. The errors fell from sixty to thirty-six, so by twenty-four. That took three extra coefficients, which makes eight for each. And how much is pure luck? Thirty-three years minus six coefficients leaves twenty-seven. Thirty-six over twenty-seven is one point three three. And eight over one point three three is six. The critical value is two point nine six. So Ana rejects. There is a break.",
        "What if the test had not rejected? Then it's tempting to say: no break, so start in nineteen ninety. Careful! Take our break, from one to zero point four, and repeat the study a hundred times. The test finds the break in only eighteen of them. Nine old years are too few. The break is there, and the test does not see it.",
        "And a break can even help you. Suppose money is significant in your regression. Does anticipated policy work? Take a country with its own central bank. Its rule says: money is a number times last year's money, plus a surprise. And suppose that only surprises matter. One point of surprise raises output growth by two points. The surprise is this year's money, minus the part from last year. So in the regression, last year's money gets minus two times the number in the rule. Now the rule changes. The number goes from zero point five to zero point nine. So the coefficient goes from minus one to minus one point eight. But if all money matters, the coefficient is minus one under both rules. Now you can tell the two stories apart.",
        "Now you can answer the question. Start where today's rule starts. If you go back further, test for a break. And if the test finds nothing, remember how little it can see with a few old years. Next: Portugal's inflation and growth in one graph.",
    ]

    def construct(self):
        from math import sqrt
        assert f"{18.6 / 33:.2f}" == "0.56" and f"{9 / 33 * .6:.2f}" == "0.16" and f"{1 / sqrt(33):.2f}" == "0.17" and f"{1 / sqrt(24):.2f}" == "0.20"
        assert f"{(9 / 33 * .6) ** 2:.3f}" == "0.027" and f"{1 / 33:.3f}" == "0.030" and f"{sqrt((9 / 33 * .6) ** 2 + 1 / 33):.2f}" == "0.24"
        AC, BC = ORANGE_, BLUE_
        show = lambda *m, rt=0.2: self.play(*[FadeIn(x) for x in m], run_time=rt)
        self.begin()

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        X = lambda y: -5.6 + (y - 1990) * 11.2 / 32.5
        line = Line([X(1990), -2.3, 0], [X(2022.5), -2.3, 0], color=SOFT, stroke_width=3)
        tick = lambda y, col=SOFT: VGroup(Line([X(y), -2.42, 0], [X(y), -2.18, 0], color=col, stroke_width=3), T(str(y), 26, col).move_to([X(y), -2.75, 0]))
        t90, t99, t22 = tick(1990), tick(1999, WARM), tick(2022)
        def bar(a, y, col, name, n):
            r = Rectangle(width=X(2022.5) - X(a), height=0.85, color=col, fill_color=col, fill_opacity=0.3, stroke_width=2).move_to([(X(a) + X(2022.5)) / 2, y, 0]).set_z_index(-1)
            return VGroup(r, T(name, 32, col).move_to([X(a) + 0.75, y, 0]), T(n, 32).move_to([X(2022.5) - 1.2, y, 0]))
        A, B = bar(1990, 0.4, AC, "Ana", "33 years"), bar(1999, -0.9, BC, "Ben", "24 years")
        q = at(T("What does money do to output today?", 32), 0, 1.45)
        self.until("money", offset=-0.1); show(q, line, t22); self.until("Ana", 2, offset=-0.1); show(A[0], A[1], t90); self.until("nineteen", offset=-0.1); self.point(t90[1])
        self.until("years", offset=-0.6); show(A[2]); self.point(A[2]); self.until("Ben", 2, offset=-0.1); show(B[0], B[1], t99); self.until("nineteen", 2, offset=-0.1); self.point(t99[1])
        self.until("only", offset=-0.1); show(B[2]); self.point(B[2]); self.until("Who", offset=-0.1); self.unpoint(); self.hold()

        # ---- 2. the rule ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        def box(head, l1, l2, x, col):
            r = RoundedRectangle(width=5.6, height=2.9, corner_radius=0.2, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3).set_z_index(-1)
            return VGroup(r, T(head, 30, col).move_to([0, 0.95, 0]), T(l1, 32).move_to([0, 0.1, 0]), T(l2, 28, SOFT).move_to([0, -0.75, 0])).move_to([x, -0.35, 0])
        P, E = box("before 1999", "Portugal's central bank", "decides for Portugal", -3.3, AC), box("from 1999 on", "European Central Bank", "looks at the whole euro area", 3.3, BC)
        ch = at(T("new rule → the numbers in the equation can change", 32, WARM), 0, -2.7)
        self.until("Before", offset=-0.1); show(P[0], P[1]); self.until("own", offset=-0.1); show(P[2], P[3]); self.point(P[2]); self.until("Since", offset=-0.1); show(E[0], E[1]); self.until("European", offset=-0.1); show(E[2]); self.point(E[2])
        self.until("whole", offset=-0.1); show(E[3]); self.point(E[3]); self.until("numbers", offset=-0.4); show(ch); self.point(ch); self.hold()

        # ---- 3. the truth ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        t = Table([["\\text{years}", "\\text{number}", "\\text{effect of money}"], ["\\text{1990 to 1998}", "9", "1.0"], ["\\text{1999 to 2022}", "24", "0.4"]], widths=[3.4, 2.2, 3.6], row_h=1.0, size=52, head_size=38); at(t, 0, 0.0); K = t.cells
        K[1][2].set_color(AC); K[2][2].set_color(BC); t.row(1).set_opacity(0); t.row(2).set_opacity(0)
        ill = at(T("effect: extra output growth from 1 point more money growth. Illustrative numbers", 24, SOFT), 0, -2.1); goal = at(T("goal: find 0.4", 34, OK), 0, -2.85)
        show(t, ill); sh = lambda *c_: self.play(*[m.animate.set_opacity(1) for m in c_], run_time=0.15)
        self.until("Before", offset=-0.1); sh(K[1][0], K[1][1], K[1][2]); self.until("one", 2, offset=-0.1); self.point(K[1][2]); self.until("Today", offset=-0.1); sh(K[2][0], K[2][1], K[2][2]); self.until("zero", offset=-0.1); self.point(K[2][2])
        self.until("number", offset=-0.1); show(goal); self.point(goal); self.hold()

        # ---- 4. Ana's mix ----
        self.unpoint(); self.play(*self.step(4), FadeOut(ill), FadeOut(goal), t.animate.scale(0.58).move_to([-4.05, 1.05, 0]), run_time=0.6)
        ax = Axes(x_range=[-0.2, 1.21, 0.2], y_range=[0, 2.5, 1], x_length=7.4, y_length=3.7, tips=False, axis_config={"color": SOFT, "include_ticks": False}, y_axis_config={"stroke_opacity": 0}); at(ax, 3.0, -1.0)
        lab = VGroup(*[T(s_, 24, SOFT).next_to(ax.c2p(v, 0), DOWN, buff=0.12) for v, s_ in ((0, "0"), (1.0, "1.0"))], T("estimate of the effect", 24, SOFT).move_to(ax.c2p(0.5, -0.5)))
        tru = VGroup(DashedLine(ax.c2p(0.4, 0), ax.c2p(0.4, 2.35), color=OK, stroke_width=3), T("today: 0.4", 26, OK).next_to(ax.c2p(0.4, 2.35), UP, buff=0.08))
        bell = lambda m, s_, col: ax.plot(lambda x: 0.4 * np.exp(-(x - m) ** 2 / (2 * s_ * s_)) / s_, x_range=[-0.2, 1.2, 0.01], color=col, stroke_width=5)
        ba, bb = bell(18.6 / 33, 1 / sqrt(33), AC), bell(0.4, 1 / sqrt(24), BC)
        f1 = at(M("9 \\times 1.0", "+", "24 \\times 0.4", "= 18.6", size=40), -4.1, -0.5); f1[0].set_color(AC); f1[2].set_color(BC)
        f2 = at(M("18.6 / 33 =", "0.56", size=40), -4.1, -1.3); f2[1].set_color(AC); f3 = at(M("0.56 - 0.4 =", "0.16", size=40), -4.1, -2.1); f3[1].set_color(WARM); f4 = f3.copy()
        bl = T("the bias", 28, WARM).next_to(f3, DOWN, buff=0.2)
        self.until("average", offset=-0.1); show(ax, lab, tru, rt=0.4); self.until("Nine", offset=-0.1); show(f1[0]); self.point(f1[0], inputs=(K[1][1], K[1][2])); self.until("plus", offset=-0.1); show(f1[1], f1[2]); self.point(f1[2], inputs=(K[2][1], K[2][2]))
        self.until("eighteen", offset=-0.1); show(f1[3]); self.point(f1[3], inputs=(f1[0], f1[2])); self.until("Divide", offset=-0.1); show(f2); self.until("five", offset=-0.3); self.point(f2[1]); self.play(Create(ba), run_time=0.8)
        an = T("Ana", 28, AC).move_to(ax.c2p(0.92, 0.85)); show(an); self.until("high", offset=-1.3); show(f3); arr = DoubleArrow(ax.c2p(0.4, 0.12), ax.c2p(18.6 / 33, 0.12), color=WARM, buff=0, stroke_width=5, tip_length=0.13); show(arr); self.point(f3[1], inputs=(f2[1], K[2][2]))
        self.until("called", offset=-0.1); show(bl); self.point(bl); self.hold()

        # ---- 5. Ben's luck ----
        self.unpoint(); self.play(*self.step(5), FadeOut(f1), FadeOut(f2), FadeOut(f3), FadeOut(bl), run_time=0.5)
        be = T("Ben", 28, BC).move_to(ax.c2p(-0.05, 0.6))
        s = Table([["", "\\text{years}", "\\text{bias}", "\\text{se}", "\\text{miss}"], ["\\text{Ana}", "33", "0.16", "0.17", "0.24"], ["\\text{Ben}", "24", "0", "0.20", "0.20"]], widths=[1.1, 1.1, 1.1, 1.1, 1.1], row_h=0.8, size=40, head_size=32); at(s, -4.0, -2.0); S = s.cells
        for c_ in S[1]: c_.set_color(AC)
        for c_ in S[2]: c_.set_color(BC)
        for c_ in (S[0][3], S[0][4], S[1][3], S[1][4], S[2][3], S[2][4]): c_.set_opacity(0)
        fse = at(M("\\text{se} = 1/\\sqrt{\\text{years}}", size=40), -4.1, -0.45)
        self.until("average", offset=-0.1); self.play(Create(bb), FadeIn(be), run_time=0.7); self.point(tru[1]); self.until("fewer", offset=-0.1); show(s); self.point(S[2][1]); self.until("standard", offset=-0.1); show(fse); self.point(fse)
        self.until("Ana", offset=-0.1); sh(S[0][3], S[1][3]); self.point(S[1][3], inputs=(S[1][1],)); self.until("Ben", 2, offset=-0.1); sh(S[2][3]); self.point(S[2][3], inputs=(S[2][1],))
        self.until("aims", offset=-0.1); self.point(tru[1]); self.until("steadier", offset=-0.1); self.point(S[1][3]); self.hold()

        # ---- 6. pause ----
        self.unpoint(); self.play(*self.step(6), run_time=0.5)
        self.until("bias", offset=-0.1); self.point(S[1][2]); self.until("luck", offset=-0.1); self.point(S[2][3]); self.until("Who", offset=-0.1); self.unpoint(); self.hold(); self.countdown(where=ax.c2p(1.05, 1.9))

        # ---- 7. typical miss ----
        self.play(*self.step(7), FadeOut(fse), run_time=0.5)
        fm = at(M("\\text{miss} = \\sqrt{\\text{bias}^2 + \\text{se}^2}", size=40), -4.1, -0.45)
        fa = at(M("\\sqrt{", "0.027", "+", "0.030", "}", "=", "0.24", size=40, color=AC), -4.1, -3.45)
        self.until("typical", offset=-0.1); sh(S[0][4]); self.point(S[0][4]); self.until("Square", offset=-0.1); show(fm); self.point(fm)
        self.until("squares", offset=-0.1); show(fa[0:5]); self.point(fa[0:5], inputs=(S[1][2], S[1][3])); self.until("root", 2, offset=-0.1); show(fa[5:]); sh(S[1][4]); self.point(S[1][4], inputs=(fa[0:5],))
        self.until("just", offset=-0.1); sh(S[2][4]); self.point(S[2][4], inputs=(S[2][2], S[2][3])); self.until("wins", offset=-0.1); self.point(S[2][0]); self.until("nine", offset=-0.1); self.point(S[2][1], inputs=(S[1][1],)); self.hold()

        # ---- 8. no break ----
        self.unpoint(); self.play(*self.step(8), FadeOut(fa), FadeOut(arr), run_time=0.5)
        k12 = t.make(1, 2, "0.4", BC, 30); b0 = bell(0.4, 1 / sqrt(33), AC)
        n = [MathTex(v, font_size=40, color=AC).move_to(S[1][c_]) for v, c_ in (("0", 2), ("0.17", 4))]
        self.until("nothing", offset=-0.1); self.play(FadeOut(K[1][2]), FadeIn(k12), run_time=0.3); self.point(k12); self.until("no", offset=-0.1); self.play(FadeOut(S[1][2]), FadeIn(n[0]), Transform(ba, b0), an.animate.move_to(ax.c2p(0.75, 1.55)), run_time=0.6); self.point(n[0])
        self.until("typical", offset=-0.1); self.play(FadeOut(S[1][4]), FadeIn(n[1]), run_time=0.2); self.point(n[1], inputs=(n[0], S[1][3])); self.until("still", offset=-0.1); self.point(S[2][4]); self.until("break", offset=-0.1); self.point(VGroup(k12, K[2][2])); self.hold()

        # ---- 9. Chow ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        c = Table([["\\text{regression}", "\\text{years}", "\\text{squared errors}"], ["\\text{all years}", "33", "60"], ["\\text{old years alone}", "9", "8"], ["\\text{new years alone}", "24", "28"], ["\\text{old + new}", "", "36"]], widths=[4.2, 2.0, 3.6], row_h=0.82, size=46, head_size=36); at(c, 0, -0.35); C = c.cells
        C[2][2].set_color(AC); C[3][2].set_color(BC); C[4][2].set_color(WARM)
        for i in range(1, 5): c.row(i).set_opacity(0)
        H = at(T("no break = the same coefficients in both periods", 28, SOFT), 0, -3.0)
        self.until("Chow", offset=-0.1); show(c, H); self.until("all", offset=-0.1); sh(C[1][0], C[1][1]); self.until("sixty", offset=-0.1); sh(C[1][2]); self.point(C[1][2]); self.until("old", offset=-0.1); sh(C[2][0], C[2][1]); self.until("eight", offset=-0.1); sh(C[2][2]); self.point(C[2][2])
        self.until("new", offset=-0.1); sh(C[3][0], C[3][1]); self.until("alone", 2, offset=0.3); sh(C[3][2]); self.point(C[3][2]); self.until("Together", offset=-0.1); sh(C[4][0], C[4][2]); self.point(C[4][2], inputs=(C[2][2], C[3][2])); self.until("better", offset=-0.1); self.point(C[4][2], inputs=(C[1][2],)); self.hold()

        # ---- 10. F ----
        self.unpoint(); self.play(*self.step(10), FadeOut(H), c.animate.scale(0.62).move_to([-3.8, 0.35, 0]), run_time=0.6)
        top = VGroup(M("60 - 36 =", "24", size=44), M("24 / 3 =", "8", size=44)); bot = VGroup(M("33 - 6 =", "27", size=44), M("36 / 27 =", "1.33", size=44))
        at(top[0], 2.1, 1.0); at(top[1], 5.2, 1.0); at(bot[0], 2.1, -0.3); at(bot[1], 5.2, -0.3); top[1][1].set_color(WARM); bot[1][1].set_color(WARM)
        l1, l2 = at(T("gain for each extra coefficient", 25, SOFT), 3.65, 1.55), at(T("luck for each year left (6 = 2 × 3)", 25, SOFT), 3.65, 0.25)
        F = at(M("F = {8 \\over 1.33} =", "6", size=56), -1.6, -2.2); F[1].set_color(WARM); cr = at(M(">", "2.96", size=56), 1.35, -2.2); crl = T("critical value", 24, SOFT).next_to(cr[1], DOWN, buff=0.25); rej = at(T("→ a break", 38, OK), 4.6, -2.2)
        self.until("sixty", offset=-0.1); self.point(C[1][2]); self.until("by", offset=-0.1); show(top[0], l1); self.point(top[0][1], inputs=(C[1][2], C[4][2])); self.until("three", offset=-0.1); show(top[1]); self.until("eight", offset=-0.1); self.point(top[1][1], inputs=(top[0][1],))
        self.until("luck", offset=-0.1); show(l2); self.until("minus", offset=-0.1); show(bot[0]); self.until("leaves", offset=-0.1); self.point(bot[0][1], inputs=(C[1][1],)); self.until("over", offset=-0.1); show(bot[1]); self.point(bot[1][1], inputs=(C[4][2], bot[0][1]))
        self.until("eight", 2, offset=-0.1); show(F); self.point(F[1], inputs=(top[1][1], bot[1][1])); self.until("critical", offset=-0.1); show(cr, crl); self.point(cr[1]); self.until("rejects", offset=-0.1); show(rej); self.point(rej); self.hold()

        # ---- 11. power ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        wr = at(T("“Not rejected, so there was no break.”", 34, BAD), 0, 1.3)
        dots = VGroup(*[Dot(radius=0.13, color=SOFT, fill_opacity=0.45) for _ in range(100)]).arrange_in_grid(rows=5, cols=20, buff=0.24); at(dots, 0, -0.75)
        brk = at(T("true break: 1.0 → 0.4, 9 old and 24 new years", 27, SOFT), 0, 0.72); cap = at(T("found in 18 of 100 studies", 34, OK), 0, -2.45); mi = at(T("overlooked in 82", 30, BAD), 0, -3.1)
        self.until("tempting", offset=0.2); show(wr); self.point(wr); self.until("Careful", offset=-0.1); self.unpoint(); self.play(FadeIn(Cross(wr, stroke_color=BAD, stroke_width=4)), run_time=0.2); self.until("Take", offset=-0.1); show(brk); self.until("hundred", offset=-0.2); self.play(FadeIn(dots), run_time=0.6)
        rng = np.random.default_rng(4); hit = sorted(rng.choice(100, 18, replace=False)); self.until("only", offset=-0.1); self.play(*[dots[i].animate.set_color(OK).set_opacity(1) for i in hit], FadeIn(cap), run_time=0.4); self.point(cap)
        self.until("Nine", offset=-0.1); self.point(brk); self.until("see", offset=-0.5); show(mi); self.point(mi); self.hold()

        # ---- 12. information ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        qn = at(T("Money is significant. Does anticipated policy work?", 31), 0, 1.55)
        ru = at(M("\\text{rule:}\\quad \\text{money} =", "\\pi_1", "\\times \\text{last year's money} +", "\\text{surprise}", size=38), 0, 0.85); ru[1].set_color(WARM); ru[3].set_color(BC)
        o1 = at(M("\\text{only surprises matter:}\\quad \\text{output growth} =", "2", "\\times", "\\text{surprise}", size=38), 0, 0.15); o1[3].set_color(BC)
        o2 = at(M("= 2 \\times \\text{money}", "-\\,2 \\times \\pi_1", "\\times \\text{last year's money}", size=38), 0, -0.5); o2[1].set_color(WARM)
        g = Table([["\\text{coefficient on last year's money}", "\\text{old rule: } \\pi_1 = 0.5", "\\text{new rule: } \\pi_1 = 0.9"], ["\\text{only surprises matter: } -2 \\times \\pi_1", "-1", "-1.8"], ["\\text{all money matters}", "-1", "-1"]], widths=[6.0, 3.4, 3.4], row_h=0.72, size=40, head_size=34); at(g, 0, -2.1); G = g.cells
        for i in (1, 2): g.row(i).set_opacity(0)
        for c_ in (G[0][1], G[0][2]): c_.set_color(WARM).set_opacity(0)
        G[0][0].set_opacity(0); g.rule.set_opacity(0)
        fin = at(T("same under the old rule, different under the new one", 28, OK), 0, -3.5)
        self.until("significant", offset=-0.1); show(qn); self.until("rule", offset=-0.1); show(ru); self.until("number", offset=-0.1); self.point(ru[1]); self.until("surprise", offset=-0.1); self.point(ru[3])
        self.until("only", offset=-0.1); show(o1); self.until("two", offset=-0.1); self.point(o1[1]); self.until("minus", offset=-0.3); show(o2); self.point(o2, inputs=(ru[1], ru[3]))
        self.until("minus", 2, offset=-0.1); self.point(o2[1], inputs=(o1[1], ru[1])); self.until("changes", offset=-0.2); g.rule.set_opacity(1); sh(G[0][0]); self.until("five", offset=-0.3); sh(G[0][1]); self.point(G[0][1]); self.until("nine", offset=-0.3); sh(G[0][2]); self.point(G[0][2])
        self.until("coefficient", offset=-0.1); sh(G[1][0]); self.until("minus", 3, offset=-0.1); sh(G[1][1]); self.point(G[1][1], inputs=(o2[1], G[0][1])); self.until("minus", 4, offset=-0.1); sh(G[1][2]); self.point(G[1][2], inputs=(o2[1], G[0][2]))
        self.until("all", offset=-0.1); sh(G[2][0]); self.point(G[2][0]); self.until("minus", 5, offset=-0.1); sh(G[2][1], G[2][2]); self.point(VGroup(G[2][1], G[2][2])); self.until("tell", offset=-0.1); show(fin); self.point(VGroup(G[1][2], G[2][2])); self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        L = VGroup(T("Start where today's rule starts", 36, OK), T("Going back further? Test for a break", 36, WARM), T("Few old years: the test sees little", 36, BC)).arrange(DOWN, buff=0.55); at(L, 0, -0.5)
        nxt = at(T("Next: Portugal's inflation and growth in one graph", 26, SOFT), 0, -3.2)
        for w, m in (("Start", L[0]), ("back", L[1]), ("remember", L[2])):
            self.until(w, offset=-0.2); show(m); self.point(m)
        self.until("Next", offset=-0.1); self.unpoint(); show(nxt); self.hold(1.2)


DOTS = [[-8.3,2.0],[-4.1,-0.4],[-3.3,19.3],[-3.1,1.1],[-1.7,-0.3],[-1.7,6.0],[-1.3,24.2],[-0.9,3.4],[-0.9,2.2],[0.1,18.5],[0.3,1.7],[0.8,4.2],[0.8,3.3],[0.8,0.7],[0.9,21.3],[1.3,19.1],[1.5,1.9],[1.6,3.2],[1.7,18.0],[1.7,10.3],[1.7,0.6],[1.8,2.0],[1.8,6.4],[1.8,2.4],[1.9,3.7],[2.0,1.7],[2.3,4.6],[2.4,5.4],[2.5,17.3],[2.5,2.9],[2.7,1.7],[2.8,1.7],[2.9,1.8],[2.9,11.3],[2.9,4.1],[3.1,18.2],[3.4,19.5],[3.5,2.4],[3.5,2.5],[3.5,1.5],[3.5,4.3],[3.8,1.9],[3.8,3.4],[3.9,2.8],[3.9,3.4],[4.4,3.9],[4.4,0.1],[4.8,1.6],[4.8,3.8],[5.0,6.5],[5.3,0.6],[5.4,20.5],[5.4,3.1],[5.5,0.7],[5.5,1.4],[5.6,11.8],[5.7,11.5],[6.2,13.0],[6.3,9.1],[6.4,12.3],[6.7,4.4],[6.8,10.6],[6.8,22.0],[7.3,5.4],[9.5,6.3],[9.7,7.5],[10.2,1.5]]


class Cloud(Lesson):
    """C3 (note §4.1, 4.3–4.6; lab lesson 3 Watch screen; lecture 1.10 clip 3). Slide 45: 0.0617x + 7.046, R² 0.0007, n 69 → t 0.22. Real dots read off the slide's vector graph (67 of 69).
    Four years (1,1) (5,5) (5,1) (1,5): products 4 + 4 − 4 − 4 = 0. Two periods A (1,1) (4,4) (7,7), B (−1,13) (2,16) (5,19): slope 1 in each, 0 together; with equal growth slope 1, R² 0.14."""
    TITLE = "Portugal in one graph"
    REF = "1.10 c3"
    STEPS = [
        "Puzzle: does a boom bring inflation?",
        "The line on the slide is almost flat.",
        "And the dots do not follow it.",
        "Is that as expected?",
        "Two parts of inflation are not on the axes.",
        "Reason 1: demand shocks draw a rising line …",
        "… and supply shocks a falling one.",
        "Pause: two periods, a slope of 1 in each. And together?",
        "Reason 2: expected inflation moved.",
        "Careful: a jump alone does not remove the slope.",
        "Back to Portugal: what the dots suggest.",
        "Now you can answer the question on the slide.",
    ]
    SAY = [
        "Here is Portugal, from nineteen fifty-four to twenty twenty-two. Every dot is one year. To the right, the economy grows faster. Up, inflation is higher. You have learned that a boom brings inflation. So the dots should climb from left to right. Do they?",
        "The slide draws a line through all the years. In a year without growth, it gives about seven percent inflation. With ten percent growth, it gives seven point seven. And in a deep slump, minus eight, it gives six point six. So from the worst slump to the best boom, the line climbs by about one point.",
        "The slide also prints R squared: zero point zero zero zero seven. That is the share of the ups and downs in inflation that growth explains. Less than one tenth of a percent! From this number, and the sixty-nine years, you can compute t: the slope, divided by its typical error. It is zero point two two. To be more than luck, it should be above two.",
        "Is that what theory says? It depends on the horizon. In the short run, prices are sticky, and more demand raises output and inflation together. That is a rising line. In the long run, money moves only prices, and growth goes its own way. That is a flat line. The dots are single years, so the flat line is a surprise. We need reasons.",
        "Remember the Phillips curve. Inflation is expected inflation, plus the push of a boom, plus supply shocks. The graph shows inflation, and growth stands in for the boom. The other two parts are not on the axes. If they stood still, you would see the slope. So these two are our two reasons.",
        "Four invented years. In year one demand is weak: growth one, inflation one. In year two demand is strong: growth five, inflation five. On average, growth is three and inflation is three. So both years are two below or two above in both directions. Each product is plus four. The line rises.",
        "Now oil. In year three oil is cheap: growth five, inflation only one. In year four oil is dear: growth one, inflation five. Now the products are minus four. Four plus four, minus four, minus four, is zero. So the line through all four years is flat. The boom did bring inflation in year two. But the oil years hide it.",
        "The second reason. In period A, people expect four percent inflation. In period B, they expect sixteen. Inside each period, one more point of growth brings one more point of inflation. The slope is one. Now draw one line through all six dots. What is its slope? Take a guess.",
        "It is zero! Inside the periods, the dots climb. But from A to B, the economy jumps up and to the left: more expected inflation, and less growth. Average growth is four in A, and only two in B. The climb and the jump cancel exactly.",
        "So is it enough that expected inflation jumps? Many answers say so. Let's test it. Give both periods the same average growth, three. The jump is as high as before. But look: the slope of the line is one again. Only R squared is low, zero point one four. So a jump alone hides the slope in noise. To make the line flat, growth must also be lower when expected inflation is high.",
        "Back to Portugal. Most years lie below eight percent, but eleven of the dots lie above seventeen. That could be two different periods, with different expectations. But the graph has no dates. And don't just fit a line through the high dots. Then you would choose the years by their inflation, the very thing you want to explain. Get the dates, and split by time.",
        "Now you can answer the slide. For the short run, the graph is not as expected. Reason one: supply shocks push growth and inflation in opposite directions. Reason two: expected inflation moved, and the whole curve moved with it. A flat line does not mean that nothing is going on. Next: money and inflation in Mozambique.",
    ]

    def construct(self):
        import numpy as np
        L_ = lambda x: 7.046 + 0.0617 * x
        assert f"{L_(-8):.1f} {L_(0):.0f} {L_(10):.1f}" == "6.6 7 7.7" and f"{(0.0007 * 67 / 0.9993) ** 0.5:.2f}" == "0.22" and len(DOTS) == 67 and sum(v[1] > 17 for v in DOTS) == 11 and sum(v[1] < 8 for v in DOTS) == 48
        show = lambda *m, rt=0.2: self.play(*[FadeIn(x) for x in m], run_time=rt)
        A_, B_ = BLUE_, ORANGE_
        def pax(xr, yr, xl, yl, pos, xt, yt, xs="growth, %", ys="inflation, %"):
            """axes drawn along the lower left edge"""
            f = Axes(x_range=xr, y_range=yr, x_length=xl, y_length=yl, tips=False, axis_config={"stroke_opacity": 0, "include_ticks": False}); at(f, *pos)
            fr = VGroup(Line(f.c2p(xr[0], yr[0]), f.c2p(xr[1], yr[0]), color=SOFT, stroke_width=2.5), Line(f.c2p(xr[0], yr[0]), f.c2p(xr[0], yr[1]), color=SOFT, stroke_width=2.5))
            lab = VGroup(*[T(str(v).replace("-", "−"), 22, SOFT).move_to(f.c2p(v, yr[0]) + DOWN * 0.25) for v in xt], *[T(str(v), 22, SOFT).move_to(f.c2p(xr[0], v) + LEFT * 0.35) for v in yt])
            nx = T(xs, 24, SOFT); nx.move_to(f.c2p(xr[1], yr[0]) + DOWN * 0.6 + LEFT * nx.width / 2)
            ny = T(ys, 24, SOFT); ny.move_to(f.c2p(xr[0], yr[1]) + UP * 0.22 + RIGHT * (ny.width / 2 - 0.5))
            return f, VGroup(fr, lab, nx, ny)
        self.begin()

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        ax, G = pax([-10, 12, 5], [-2, 26, 5], 8.6, 4.0, (-1.9, -0.75), (-10, -5, 0, 5, 10), (0, 5, 10, 15, 20, 25))
        dots = VGroup(*[Dot(ax.c2p(*v), radius=0.065, color=A_, fill_opacity=0.85) for v in DOTS])
        src = VGroup(T("Portugal, 1954–2022", 26), T("real data, read off slide 45", 22, SOFT), T("67 of 69 years visible", 22, SOFT)).arrange(DOWN, buff=0.14, aligned_edge=LEFT); at(src, 4.8, 1.2)
        exp = Arrow(ax.c2p(-7, 1), ax.c2p(9, 17), color=WARM, stroke_width=6, buff=0); exl = T("expected?", 28, WARM).next_to(ax.c2p(9, 17), RIGHT, buff=0.2)
        show(G, src, rt=0.4); self.until("dot", offset=-0.2); self.play(LaggedStart(*[FadeIn(q, scale=0.4) for q in dots], lag_ratio=0.02), run_time=1.6)
        self.until("right", offset=-0.1); self.point(G[2]); self.until("Up", offset=-0.1); self.point(G[3]); self.until("climb", offset=-0.3); self.unpoint(); self.play(GrowArrow(exp), FadeIn(exl), run_time=0.7); self.hold()

        # ---- 2. the line ----
        self.play(*self.step(2), FadeOut(exp), FadeOut(exl), run_time=0.5)
        ln = Line(ax.c2p(-8.3, L_(-8.3)), ax.c2p(10.2, L_(10.2)), color=B_, stroke_width=6)
        t = Table([["\\text{growth}", "\\text{line}"], ["-8", "6.6"], ["0", "7.0"], ["10", "7.7"]], widths=[1.6, 1.6], row_h=0.7, size=42, head_size=32); at(t, 4.95, -0.75); K = t.cells
        for i in (1, 2, 3): t.row(i).set_opacity(0)
        eq = at(M("0.0617 \\times \\text{growth} + 7.046", size=32), 4.95, -2.65)
        mk = [Dot(ax.c2p(x, L_(x)), radius=0.12, color=WARM) for x in (0, 10, -8)]
        sh = lambda *c_: self.play(*[m.animate.set_opacity(1) for m in c_], run_time=0.15)
        self.until("line", offset=-0.1); self.play(Create(ln), run_time=0.8); show(t, eq); self.until("without", offset=-0.1); sh(K[2][0]); show(mk[0]); self.until("seven", offset=-0.1); sh(K[2][1]); self.point(K[2][1], inputs=(K[2][0],))
        self.until("ten", offset=-0.1); sh(K[3][0]); show(mk[1]); self.until("seven", 2, offset=-0.1); sh(K[3][1]); self.point(K[3][1], inputs=(K[3][0],)); self.until("minus", offset=-0.1); sh(K[1][0]); show(mk[2]); self.until("six", offset=-0.1); sh(K[1][1]); self.point(K[1][1], inputs=(K[1][0],))
        self.until("climbs", offset=-0.1); self.point(K[3][1], inputs=(K[1][1],)); self.hold()

        # ---- 3. R² and t ----
        self.unpoint(); self.play(*self.step(3), FadeOut(t), FadeOut(eq), *[FadeOut(m) for m in mk], run_time=0.5)
        r2 = at(M("R^2 =", "0.0007", size=46), 4.95, 0.3); r2l = at(T("growth explains 0.07%", 26, SOFT), 4.95, -0.25); td = at(T("t = slope / typical error", 26), 4.95, -0.82)
        f1 = at(M("t = \\sqrt{\\frac{0.0007}{0.9993 / 67}}", "= 0.22", size=34), 4.95, -1.72); f1l = at(T("67 = 69 years − 2 coefficients", 22, SOFT), 4.95, -2.5); cr = at(T("luck, unless above 2", 27, BAD), 4.95, -3.0)
        self.until("R", offset=-0.1); show(r2); self.until("zero", offset=-0.1); self.point(r2[1]); self.until("share", offset=-0.1); show(r2l); self.until("Less", offset=-0.1); self.point(r2l); self.until("compute", offset=-0.2); show(f1[0], f1l); self.point(f1[0], inputs=(r2[1],)); self.until("slope", offset=-0.1); show(td); self.point(td)
        self.until("zero", 5, offset=-0.1); show(f1[1]); self.point(f1[1], inputs=(f1[0],)); self.until("luck", offset=-0.1); show(cr); self.point(cr, inputs=(f1[1],)); self.hold()

        # ---- 4. expected? ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        def mini(x, name, sub, d, col):
            f, g = pax([0, 6, 1], [0, 6, 1], 4.0, 2.6, (x, -0.55), (), ())
            l = Line(f.c2p(0.7, 3 - 2.3 * d), f.c2p(5.4, 3 + 2.4 * d), color=col, stroke_width=7)
            return VGroup(g, T(name, 32, col).move_to([x, 1.75, 0]), l, T(sub, 26, SOFT).move_to([x, -2.95, 0]))
        S_, Lr = mini(-3.5, "short run", "more demand: output and prices up", 1, WARM), mini(3.5, "long run", "money moves only prices", 0, OK)
        self.until("short", offset=-0.1); show(S_[0], S_[1]); self.until("demand", offset=-0.1); show(S_[3]); self.until("rising", offset=-0.2); self.play(Create(S_[2]), run_time=0.5); self.until("long", offset=-0.1); show(Lr[0], Lr[1]); self.until("prices", 2, offset=-0.1); show(Lr[3]); self.until("flat", offset=-0.2); self.play(Create(Lr[2]), run_time=0.5)
        single = at(T("the dots are single years: we expected the left one", 28, WARM), 0, -3.55); self.until("single", offset=-0.1); show(single); self.point(S_[1]); self.hold()

        # ---- 5. Phillips curve ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        P = M("\\pi_t", "=", "\\pi^e_t", "+", "\\lambda x_t", "+", "\\varepsilon^s_t", size=84); at(P, 0, 0.7)
        nm = [T(s_, 27, SOFT) for s_ in ("inflation", "expected inflation", "push of a boom", "supply shocks")]
        for q, i, dy in zip(nm, (0, 2, 4, 6), (0.55, 1.05, 0.55, 1.05)): q.move_to([P[i].get_x(), P.get_bottom()[1] - dy, 0])
        inn = at(T("on the axes (growth stands in for the boom)", 30, OK), 0, -1.9); out = at(T("not on the axes: reason 1 and reason 2", 30, WARM), 0, -2.7)
        self.until("Inflation", offset=-0.1); show(P[0], nm[0]); self.until("expected", offset=-0.1); show(P[1], P[2], nm[1]); self.until("push", offset=-0.1); show(P[3], P[4], nm[2]); self.until("supply", offset=-0.1); show(P[5], P[6], nm[3])
        self.until("graph", offset=-0.1); show(inn); self.play(P[0].animate.set_color(OK), P[4].animate.set_color(OK), run_time=0.3); self.until("other", offset=-0.1); show(out); self.play(P[2].animate.set_color(WARM), P[6].animate.set_color(WARM), run_time=0.3); self.point(P[6]); self.until("stood", offset=-0.1); self.point(P[2]); self.until("reasons", offset=-0.2); self.point(out); self.hold()

        # ---- 6. demand shocks ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        ax4, G4 = pax([0, 6, 1], [0, 6, 1], 5.0, 3.9, (-3.6, -0.8), (1, 3, 5), (1, 3, 5))
        u = Table([["\\text{year}", "\\text{shock}", "\\text{growth}", "\\text{inflation}", "\\text{product}"], ["1", "\\text{weak demand}", "1", "1", "4"], ["2", "\\text{strong demand}", "5", "5", "4"], ["3", "\\text{cheap oil}", "5", "1", "-4"], ["4", "\\text{dear oil}", "1", "5", "-4"]], widths=[0.9, 2.4, 1.3, 1.5, 1.4], row_h=0.72, size=36, head_size=29); at(u, 3.05, 0.0); U = u.cells
        for i in range(1, 5): u.row(i).set_opacity(0)
        U[0][4].set_opacity(0)
        pt = {1: (1, 1, A_), 2: (5, 5, A_), 3: (5, 1, B_), 4: (1, 5, B_)}
        D4 = {k: VGroup(Dot(ax4.c2p(a, b), radius=0.13, color=c), T(f"year {k}", 24, c).next_to(ax4.c2p(a, b), RIGHT if a < 3 else LEFT, buff=0.3)) for k, (a, b, c) in pt.items()}
        av = VGroup(DashedLine(ax4.c2p(3, 0), ax4.c2p(3, 5.8), color=SOFT, stroke_width=2), DashedLine(ax4.c2p(0, 3), ax4.c2p(5.8, 3), color=SOFT, stroke_width=2))
        pn = at(T("product: (growth − 3) × (inflation − 3)", 25, SOFT), 3.05, -2.15); ill = at(T("illustrative numbers", 22, SOFT), 3.05, -3.3)
        self.until("invented", offset=-0.1); show(G4, u, ill); self.until("weak", offset=-0.1); sh(U[1][0], U[1][1]); self.until("one", 2, offset=-0.1); sh(U[1][2], U[1][3]); show(D4[1]); self.point(VGroup(U[1][2], U[1][3])); self.until("strong", offset=-0.1); sh(U[2][0], U[2][1]); self.until("five", offset=-0.1); sh(U[2][2], U[2][3]); show(D4[2]); self.point(VGroup(U[2][2], U[2][3]))
        self.until("average", offset=-0.1); show(av); self.point(av); self.until("product", offset=-0.2); show(pn); sh(U[0][4], U[1][4], U[2][4]); self.point(VGroup(U[1][4], U[2][4]), inputs=(VGroup(U[1][2], U[1][3]), VGroup(U[2][2], U[2][3]))); up = Line(ax4.c2p(0.4, 0.4), ax4.c2p(5.6, 5.6), color=A_, stroke_width=5).set_z_index(-1); self.until("rises", offset=-0.3); self.play(Create(up), run_time=0.5); self.hold()

        # ---- 7. supply shocks ----
        self.unpoint(); self.play(*self.step(7), run_time=0.5)
        self.until("cheap", offset=-0.1); sh(U[3][0], U[3][1]); self.until("five", offset=-0.1); sh(U[3][2], U[3][3]); show(D4[3]); self.point(VGroup(U[3][2], U[3][3])); self.until("dear", offset=-0.1); sh(U[4][0], U[4][1]); self.until("one", 2, offset=-0.1); sh(U[4][2], U[4][3]); show(D4[4]); self.point(VGroup(U[4][2], U[4][3]))
        self.until("products", offset=-0.1); sh(U[3][4], U[4][4]); self.point(VGroup(U[3][4], U[4][4]), inputs=(VGroup(U[3][2], U[3][3]), VGroup(U[4][2], U[4][3]))); dn = Line(ax4.c2p(0.4, 5.6), ax4.c2p(5.6, 0.4), color=B_, stroke_width=5).set_z_index(-1); self.play(Create(dn), run_time=0.4)
        su = at(M("4 + 4 - 4 - 4 =", "0", size=44), 3.05, -2.7); su[1].set_color(WARM); self.until("plus", offset=-0.35); show(su[0]); self.until("zero", offset=-0.1); show(su[1]); self.point(su[1], inputs=(u.column(4, range(1, 5)),))
        fl = Line(ax4.c2p(0.2, 3), ax4.c2p(5.8, 3), color=WARM, stroke_width=8); self.until("flat", offset=-0.3); self.play(Create(fl), up.animate.set_stroke(opacity=0.35), dn.animate.set_stroke(opacity=0.35), run_time=0.5); self.until("year", 3, offset=-0.1); self.point(D4[2]); self.until("oil", 4, offset=-0.1); self.point(VGroup(U[3][1], U[4][1])); self.hold()

        # ---- 8. two periods ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        ax6, G6 = pax([-3, 9, 1], [0, 22, 5], 6.4, 3.9, (-2.9, -0.8), (-1, 2, 4, 7), (0, 5, 10, 15, 20))
        def per(rows, col):
            return VGroup(Line(ax6.c2p(*rows[0]), ax6.c2p(*rows[-1]), color=col, stroke_width=5), *[Dot(ax6.c2p(*r_), radius=0.12, color=col) for r_ in rows])
        pa, pb = per([(1, 1), (4, 4), (7, 7)], A_), per([(-1, 13), (2, 16), (5, 19)], B_); la, lb = T("A", 34, A_).next_to(ax6.c2p(7, 7), RIGHT, buff=0.2), T("B", 34, B_).next_to(ax6.c2p(5, 19), RIGHT, buff=0.2)
        w = Table([["", "\\text{expected inflation}", "\\text{average growth}"], ["A", "4", "4"], ["B", "16", "2"]], widths=[0.7, 2.9, 2.5], row_h=0.78, size=42, head_size=29); at(w, 4.0, 0.7); W = w.cells
        for c_ in W[1][:1]: c_.set_color(A_)
        W[2][0].set_color(B_); w.row(1).set_opacity(0); w.row(2).set_opacity(0); W[0][2].set_opacity(0); ill2 = at(T("illustrative numbers", 22, SOFT), 4.0, -3.45)
        s1 = at(T("slope 1 in each period", 30), 4.0, -0.8); q = at(T("slope of one line: ?", 32, WARM), 4.0, -1.4)
        show(G6, ill2, rt=0.3); self.until("A", offset=-0.1); show(w, pa, la); self.until("four", offset=-0.1); sh(W[1][0], W[1][1]); self.point(W[1][1]); self.until("B", offset=-0.1); show(pb, lb); self.until("sixteen", offset=-0.1); sh(W[2][0], W[2][1]); self.point(W[2][1])
        self.until("Inside", offset=-0.1); self.point(VGroup(pa, pb)); self.until("slope", offset=-0.1); show(s1); self.point(s1); self.until("What", offset=-0.1); show(q); self.unpoint(); self.hold(); self.countdown(where=[4.0, -2.55, 0])

        # ---- 9. zero ----
        self.play(*self.step(9), FadeOut(q), run_time=0.5)
        al = DashedLine(ax6.c2p(-2.6, 10), ax6.c2p(8.6, 10), color=WARM, stroke_width=7); q0 = at(T("slope of one line: 0", 32, WARM), 4.0, -1.4)
        self.until("zero", offset=-0.2); self.play(Create(al), FadeIn(q0), run_time=0.5); self.point(q0); self.until("Inside", offset=-0.1); self.point(VGroup(pa, pb)); jump = Arrow(ax6.c2p(4, 4), ax6.c2p(2, 16), color=INK, stroke_width=5, buff=0.18)
        self.until("jumps", offset=-0.2); self.unpoint(); self.play(GrowArrow(jump), run_time=0.5); self.until("more", offset=-0.1); self.point(W[2][1], inputs=(W[1][1],)); self.until("Average", offset=-0.1); sh(W[0][2]); self.until("four", offset=-0.1); sh(W[1][2]); self.point(W[1][2]); self.until("two", offset=-0.1); sh(W[2][2]); self.point(W[2][2])
        self.until("cancel", offset=-0.2); self.point(q0); self.hold()

        # ---- 10. a jump alone ----
        self.unpoint(); self.play(*self.step(10), run_time=0.5)
        wr = at(VGroup(T("“expected inflation jumped,", 27, BAD), T("so the slope is gone”", 27, BAD)).arrange(DOWN, buff=0.13), 4.0, -2.4)
        self.until("enough", offset=-0.1); show(wr); self.point(wr); self.until("Give", offset=-0.1); self.unpoint()
        ux = ax6.c2p(1, 0)[0] - ax6.c2p(0, 0)[0]; n1, n2 = w.make(1, 2, "3"), w.make(2, 2, "3")
        a1 = Line(ax6.c2p(-2.6, 10 - 5.6), ax6.c2p(8.6, 10 + 5.6), color=WARM, stroke_width=7); q1 = at(T("slope of one line: 1", 32, WARM), 4.0, -1.4)
        self.play(FadeOut(jump), FadeOut(al), FadeOut(q0), VGroup(pa, la).animate.shift(LEFT * ux), VGroup(pb, lb).animate.shift(RIGHT * ux), FadeOut(W[1][2]), FadeOut(W[2][2]), FadeIn(n1), FadeIn(n2), run_time=0.9); self.point(VGroup(n1, n2)); self.until("jump", offset=-0.1); self.point(VGroup(W[1][1], W[2][1]))
        self.until("look", offset=-0.1); self.unpoint(); self.play(Create(a1), run_time=0.5); self.until("one", offset=-0.1); show(q1); self.point(q1); cx = Cross(wr, stroke_color=BAD, stroke_width=4); self.play(FadeIn(cx), run_time=0.2); rr = at(M("R^2 = 0.14", size=40), 4.0, -1.98); self.until("Only", offset=-0.1); self.play(FadeOut(wr), FadeOut(cx), FadeIn(rr), run_time=0.25); self.point(rr)
        ned = at(VGroup(T("a flat line needs both:", 26, OK), T("more expected inflation, less growth", 26, OK)).arrange(DOWN, buff=0.12), 3.8, -2.78); self.until("flat", offset=-0.2); show(ned); self.point(ned); self.hold()

        # ---- 11. Portugal again ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        hi = VGroup(*[d_ for d_, v in zip(dots, DOTS) if v[1] > 17]); lo = VGroup(*[d_ for d_, v in zip(dots, DOTS) if v[1] < 8]); 
        c1, c2 = at(T("48 years below 8%", 28, OK), 4.95, -1.5), at(T("11 years above 17%", 28, B_), 4.95, 1.2); nd = at(T("dates? not on the graph", 25, WARM), 4.95, 0.3); ds = at(T("not by height: by time", 28, OK), 4.95, -0.5)
        self.play(FadeIn(G), FadeIn(dots), run_time=0.4); self.until("eight", offset=-0.3); self.play(lo.animate.set_color(OK), FadeIn(c1), run_time=0.4); self.until("eleven", offset=-0.1); self.play(hi.animate.set_color(B_), FadeIn(c2), run_time=0.4); self.point(hi)
        self.until("dates", offset=-0.2); show(nd); self.point(nd); self.until("line", offset=-0.2); hl = Line(ax.c2p(-4.5, 19.7), ax.c2p(8, 19.9), color=BAD, stroke_width=6); self.unpoint(); self.play(Create(hl), run_time=0.4); self.until("choose", offset=-0.1); self.play(FadeIn(Cross(Square(0.7), stroke_color=BAD, stroke_width=8).move_to(hl)), run_time=0.2)
        self.until("split", offset=-0.2); show(ds); self.point(ds); self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        Z = VGroup(T("Short run: not as expected", 36), T("Reason 1: supply shocks push the other way", 36, WARM), T("Reason 2: expected inflation moved", 36, B_), T("A flat line can hide a lot", 36, OK)).arrange(DOWN, buff=0.5); at(Z, 0, -0.55)
        nxt = at(T("Next: money and inflation in Mozambique", 26, SOFT), 0, -3.3)
        for w_, oc, m in (("short", 1, Z[0]), ("supply", 1, Z[1]), ("expected", 2, Z[2]), ("flat", 1, Z[3])):
            self.until(w_, oc, offset=-0.2); show(m); self.point(m)
        self.until("Next", offset=-0.1); self.unpoint(); show(nxt); self.hold(1.2)
