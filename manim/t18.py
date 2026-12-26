"""Clips for topic 1.8 Structural models and DSGE. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t18.py Dsge
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t18/1080p30/Dsge.mp4 \
      manim/_build/audio/Dsge.json manim/_build/t18-dsge-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t18-dsge-narrated.mp4 site/media/t18-dsge.mp4 \
      site/media/t18-dsge-poster.jpg <t>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401

BLUE_, ORANGE_ = "#74a0ff", "#ff922b"


def at(m, px, py):
    return m.move_to(np.array([px, py, 0]))


def panel(top, body, col, px, py, w=4.2, h=1.7):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.18, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3)
    g = VGroup(b, VGroup(top, body).arrange(DOWN, buff=0.22).move_to(b)).set_z_index(-1)  # else a later panel hides the pointer box
    return at(g, px, py)


class Dsge(Lesson):
    """C1 (note §2.1–2.8; lab lesson 1 Watch screen; lecture 1.8 clip 1). C = 20 + 0.6Y, I = 30 − 2i → Y = 125 − 5i. Old formula φ = 0.8 = 1 − k
    with k = 0.2; new rule k = 0.7: inflation 5 → 1.5, formula 4, gap (1.5 − 4)·3/2 = −3.75. Firm: 15I − I²/4 − iI → I = 30 − 2i.
    Money +5: x = 5/(1 + λ), λ = 2/3 (a = 1, as in topic 1.2) → 3 and 2. All illustrative."""
    TITLE = "The model that cannot hear"
    REF = "1.8 c1"
    STEPS = [
        "Puzzle: a new rule, and a forecast that goes wrong.",
        "The old model: one equation for each behaviour.",
        "Solved together: a cut of 1 point brings 5 more income.",
        "Expectations: a fixed share of last year's inflation.",
        "Where did the 0.8 come from? From the bank's old rule.",
        "Pause: the bank announces a tougher rule.",
        "The formula says 4. People who listen say 1.5.",
        "One line differs, and the forecast changes completely.",
        "The remedy: derive each equation from a choice.",
        "D, S, G, E: four letters.",
        "Sticky prices: why money still moves output.",
        "A model with people who react can compare rules.",
    ]
    SAY = [
        "Imagine a central bank with a big model of the economy. It has worked well for decades. Now the bank wants a new rule. It will fight inflation much harder. The model warns of a deep slump. The bank does it anyway, everybody believes it, and the slump never comes. What did the model miss?",
        "Here is a tiny model of the old kind. Households spend twenty, plus zero point six of their income. Firms invest thirty, minus two for each point of the interest rate. And income is what is spent. One equation for each behaviour. Real models had up to several hundred.",
        "Put the first two lines into the third, and solve for income. It's one hundred twenty five, minus five times the rate. At five percent, income is one hundred. At four percent, it's one hundred five. Investment rose by only two. The rest is people spending what they earn.",
        "The model also needs the inflation that people expect. The old answer was a formula. Take last year's inflation, times a fixed number, phi. Say inflation was five points above the goal, and phi is zero point eight. Then people expect four. The bank can announce anything it likes. The formula cannot hear it.",
        "But phi was estimated, and it worked. Why? Under the old rule, the bank removed one fifth of last year's excess inflation. So four fifths stayed, plus some news. Look at four years. Multiply and add up. That's eighty, over one hundred. Phi is zero point eight. It looks like a habit of the people. But it's the rule of the bank.",
        "Now the bank announces the new rule. From today, it removes zero point seven, not zero point two. Last year, excess inflation was five. What does the formula expect? And what do people expect, who know the new rule? Take three seconds.",
        "The formula still says zero point eight times five. That's four. But people who know the rule say, only zero point three will stay. Zero point three times five is one point five. And one point five is what the bank delivers.",
        "Now output. The bank delivers its one point five. The Phillips curve says, output falls when inflation is lower than expected. The old model takes one point five minus four, and divides by two thirds. That's a slump of three point seven five percent. For people who listened, it's one point five minus one point five. Zero. That's the Lucas critique.",
        "So how do we get equations that don't move with the rule? Start from a choice. A firm's machines bring in fifteen I, minus a quarter of I squared. Each machine costs i in interest. The firm buys until one more machine brings in what it costs. Solve for I, and you get thirty minus two i. It's the old equation. But now we know that its numbers are technology, not policy.",
        "Models like this are called D S G E. Dynamic, they follow the economy over time. Stochastic, there are random shocks. And general equilibrium, all markets at once. Everything depends on everything else. That's why our rate cut brought five, and not only two. The real news is the people inside. They choose, and they know the rule.",
        "But if everybody is so clever, does money still matter? Yes, because many prices are fixed for a while. Say spending unexpectedly rises by five percent. With free prices, all five go into prices. With sixty percent of prices fixed, output gets three, and prices get two.",
        "So the old model missed the people who listen. Now you can say why a new rule needs a model whose people react to it. Next, we take one model, and give it two different rules.",
    ]

    def construct(self):
        self.begin()
        sh = lambda *c: [m.animate.set_opacity(1) for m in c]
        assert (50 - 2 * 5) / .4 == 100 and round((50 - 2 * 4) / .4, 9) == 105 and round((1.5 - 4) * 1.5, 9) == -3.75 and round(5 / (1 + .4 / .6), 9) == 3
        C_, I_, Y_, R_, F_ = BLUE_, ORANGE_, INK, WARM, OK

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        ax = Axes(x_range=[0, 6, 1], y_range=[-4.5, 1.5, 1], x_length=6.6, y_length=3.6, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -3.1, -0.9)
        yl = T("output, % from normal", 24, SOFT).next_to(ax.c2p(0, 1.5), UP, buff=0.12).align_to(ax, LEFT)
        x0 = T("normal", 24, SOFT).next_to(ax.c2p(6, 0), UP, buff=0.1).shift(LEFT * 0.4)
        nl = Line(ax.c2p(0, 0), ax.c2p(1.5, 0), color=C_, stroke_width=7)
        fc = VMobject(color=BAD, stroke_width=5).set_points_as_corners([ax.c2p(a, b) for a, b in ((1.5, 0), (2.5, -3.75), (3.5, -1.1), (4.5, -.34), (6, -.1))]); fc = DashedVMobject(fc, num_dashes=34)
        ac = Line(ax.c2p(1.5, 0), ax.c2p(6, 0), color=C_, stroke_width=7)
        a1 = panel(T("the bank", 26, SOFT), T("a much tougher rule", 32, R_), R_, 3.9, 1.0, w=5.4, h=1.4)
        a2 = panel(T("the old model", 26, SOFT), T("a deep slump", 32, BAD), BAD, 3.9, -0.75, w=5.4, h=1.4); a3 = panel(T("what happened", 26, SOFT), T("no slump", 32, C_), C_, 3.9, -2.5, w=5.4, h=1.4)
        im = at(T("an imagined story", 24, SOFT), -3.1, -3.15)
        self.play(FadeIn(ax), FadeIn(yl), FadeIn(x0), FadeIn(im), run_time=0.3); self.until("worked", offset=-0.1); self.play(Create(nl), run_time=0.5)
        self.until("rule", offset=-0.2); self.play(FadeIn(a1), run_time=0.2); self.point(a1[1][1])
        self.until("warns", offset=-0.1); self.play(FadeIn(a2), run_time=0.2); self.play(Create(fc), run_time=0.7); self.point(a2[1][1], inputs=())
        self.until("never", offset=-0.2); self.play(FadeIn(a3), Create(ac), run_time=0.6); self.point(a3[1][1])
        self.hold()

        # ---- 2. old model ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        l1 = M("C", "=", "20", "+", "0.6\\,Y", size=54); l2 = M("I", "=", "30", "-", "2\\,i", size=54); l3 = M("Y", "=", "C", "+", "I", size=54)
        l1[0].set_color(C_); l3[2].set_color(C_); l2[0].set_color(I_); l3[4].set_color(I_)
        eqs = VGroup(l1, l2, l3).arrange(DOWN, buff=0.62, aligned_edge=LEFT); at(eqs, -3.2, -0.15)
        w1 = T("households: consumption C", 28, C_); w2 = T("firms: investment I (i: the rate, %)", 28, I_); w3 = T("income Y is what is spent", 28, SOFT)
        for w, l in ((w1, l1), (w2, l2), (w3, l3)): w.move_to([0.4 + w.width / 2, l.get_y(), 0])
        ill = at(T("illustrative numbers", 24, SOFT), -3.2, -2.6)
        self.play(FadeIn(ill), run_time=0.2)
        self.until("Households", offset=-0.1); self.play(FadeIn(l1), FadeIn(w1), run_time=0.2); self.until("twenty", offset=-0.1); self.point(l1[2]); self.until("zero", offset=-0.1); self.point(l1[4])
        self.until("Firms", offset=-0.1); self.play(FadeIn(l2), FadeIn(w2), run_time=0.2); self.until("thirty", offset=-0.1); self.point(l2[2]); self.until("two", offset=-0.1); self.point(l2[4])
        self.until("income", 2, offset=-0.1); self.play(FadeIn(l3), FadeIn(w3), run_time=0.2); self.point(l3)
        self.until("One", offset=-0.1); self.point(VGroup(w1, w2)); hn = at(T("real models: up to several hundred equations", 28, R_), 2.9, -2.5); self.until("several", offset=-0.2); self.play(FadeIn(hn), run_time=0.2); self.point(hn)
        self.hold()

        # ---- 3. solve ----
        self.play(*self.step(3), *self.clear_but(eqs), run_time=0.4)
        sm = eqs.copy().scale(0.68); at(sm, -5.1, 0.35); self.play(Transform(eqs, sm), run_time=0.4)
        d = [M("Y = (20 + 0.6\\,Y) + (30 - 2\\,i)", size=42), M("Y - 0.6\\,Y = 50 - 2\\,i", size=42), M("0.4\\,Y = 50 - 2\\,i", size=42), M("Y = 125 - 5\\,i", size=50, color=R_)]
        ys = (1.45, 0.75, 0.05, -0.7)
        for m, yy in zip(d, ys): m.move_to([-2.6 + m.width / 2, yy, 0])
        nt = T("divide by 0.4", 24, SOFT).next_to(d[2], RIGHT, buff=0.4)
        self.until("Put", offset=0.1); self.point(VGroup(eqs[0], eqs[1])); self.play(FadeIn(d[0]), run_time=0.3)
        self.until("solve", offset=-0.1); self.play(TransformMatchingShapes(d[0].copy(), d[1]), run_time=0.5); self.play(TransformMatchingShapes(d[1].copy(), d[2]), run_time=0.5)
        self.until("hundred", offset=-0.3); self.play(TransformMatchingShapes(d[2].copy(), d[3]), FadeIn(nt), run_time=0.4); self.point(d[3], inputs=(d[2],))
        t3 = Table([["\\text{rate } i", "I", "Y"], ["5", "20", "100"], ["4", "22", "105"], ["\\text{change}", "+2", "+5"]], widths=[1.9, 1.5, 1.7], row_h=0.62, size=42, head_size=38); at(t3, 4.5, -1.7); K = t3.cells
        for r in range(1, 4): K[r][1].set_color(I_)
        [t3.row(r).set_opacity(0) for r in range(1, 4)]; self.play(FadeIn(t3), run_time=0.2)
        c5 = M("125 - 5 \\times 5 = 100", size=36, color=SOFT); c4 = M("125 - 5 \\times 4 = 105", size=36, color=SOFT); at(c5, -1.0, -1.65); at(c4, -1.0, -2.25)
        self.until("At", offset=-0.1); self.play(*sh(K[1][0], K[1][1], K[1][2]), FadeIn(c5), run_time=0.2); self.point(K[1][2], inputs=(K[1][0], c5))
        self.until("four", offset=-0.2); self.play(*sh(K[2][0], K[2][1], K[2][2]), FadeIn(c4), run_time=0.2); self.point(K[2][2], inputs=(K[2][0], c4))
        self.until("Investment", offset=-0.1); self.play(*sh(*K[3]), run_time=0.2); self.point(K[3][1], inputs=(K[1][1], K[2][1])); self.until("rest", offset=-0.1); self.point(K[3][2], inputs=(K[1][2], K[2][2]))
        self.hold()

        # ---- 4. formula ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        f = at(M("E\\,\\pi_t", "=", "\\phi", "\\,\\pi_{t-1}", size=68), 0, 1.0); f[2].set_color(F_)
        g1 = T("expected inflation", 26, SOFT).next_to(f[0], DOWN, buff=0.35).shift(LEFT * 1.4); g2 = T("last year's inflation", 26, SOFT).next_to(f[3], DOWN, buff=0.35).shift(RIGHT * 1.7); g3 = T("fixed number", 26, F_).next_to(f[2], UP, buff=0.25)
        qe = at(T("What inflation do people expect?", 34, C_), 0, 1.0); self.until("inflation", offset=-0.1); self.play(FadeIn(qe), run_time=0.2)
        self.until("formula", offset=-0.1); self.play(FadeOut(qe), run_time=0.15); self.play(FadeIn(f), FadeIn(g1), run_time=0.2); self.point(f[0]); self.until("last", offset=-0.1); self.play(FadeIn(g2), run_time=0.15); self.point(f[3]); self.until("phi", offset=-0.3); self.play(FadeIn(g3), run_time=0.15); self.point(f[2])
        n = at(M("4", "=", "0.8", "\\times", "5", size=60), 0, -0.85); n[2].set_color(F_); n[0].set_color(R_); nn = T("points above the bank's goal", 24, SOFT).next_to(n, DOWN, buff=0.25)
        self.until("five", offset=-0.1); self.play(FadeIn(n[4]), FadeIn(nn), run_time=0.15); self.point(n[4]); self.until("eight", offset=-0.4); self.play(FadeIn(n[2]), FadeIn(n[3]), run_time=0.15); self.point(n[2]); self.until("four", offset=-0.2); self.play(FadeIn(n[0]), FadeIn(n[1]), run_time=0.15); self.point(n[0], inputs=(n[2], n[4]))
        an = at(T("“From today we fight inflation much harder!”", 30, C_), 0, -2.35); no = at(T("no place for it in the formula", 28, BAD), 0, -3.0)
        self.until("announce", offset=-0.2); self.play(FadeIn(an), run_time=0.2); self.point(an); self.until("cannot", offset=-0.1); self.play(FadeIn(no), run_time=0.2); self.point(no)
        self.hold()

        # ---- 5. where phi came from ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        h = at(M("\\pi_t", "=", "(1 - k)", "\\,\\pi_{t-1}", "+", "\\varepsilon_t", size=50), -3.4, 1.35); h[2].set_color(F_); h[5].set_color(SOFT)
        hk = at(VGroup(T("k: share the bank removes", 26, F_), T("ε: news nobody can foresee", 26, SOFT)).arrange(DOWN, buff=0.18, aligned_edge=LEFT), 3.7, 1.35)
        ok_ = at(M("\\text{old rule: } k = 0.2", "\\;\\Rightarrow\\;", "1 - k = 0.8", size=42), -3.4, 0.45); ok_[2].set_color(F_)
        qw = at(T("φ = 0.8 was estimated, and it worked. Why?", 34, F_), 0, 1.0); self.until("phi", offset=-0.1); self.play(FadeIn(qw), run_time=0.2)
        self.until("Under", offset=-0.1); self.play(FadeOut(qw), run_time=0.2)
        self.until("removed", offset=-0.1); self.play(FadeIn(h), FadeIn(hk), run_time=0.2); self.point(hk[0]); self.until("fifth", offset=-0.2); self.play(FadeIn(ok_[0]), run_time=0.15); self.point(ok_[0]); self.until("fifths", offset=-0.3); self.play(FadeIn(ok_[1:]), run_time=0.15); self.point(ok_[2], inputs=(ok_[0],)); self.until("news", offset=-0.1); self.point(h[5])
        x = [5, 5, -5, -5]; e = [1, -1, 1, -1]; y = [round(.8 * a + b) for a, b in zip(x, e)]; pr = [a * b for a, b in zip(x, y)]; assert pr == [25, 15, 15, 25]
        t5 = Table([["\\pi_{t-1}", "\\varepsilon_t", "\\pi_t", "\\pi_{t-1}\\times\\pi_t"]] + [[str(a), f"{b:+d}", str(c), str(q)] for a, b, c, q in zip(x, e, y, pr)], widths=[1.5, 1.4, 1.5, 2.5], row_h=0.55, size=38, head_size=36); at(t5, -3.4, -1.75); K = t5.cells
        for r in range(1, 5): K[r][3].set_opacity(0)
        self.until("Look", offset=-0.1); self.play(FadeIn(t5), run_time=0.2); self.point(VGroup(*[K[r][c] for r in range(1, 5) for c in (0, 2)]))
        self.until("Multiply", offset=-0.1); self.play(*sh(*[K[r][3] for r in range(1, 5)]), run_time=0.2); self.point(t5.column(3, range(1, 5)), inputs=(t5.column(0, range(1, 5)), t5.column(2, range(1, 5))))
        s1 = at(M("25 + 15 + 15 + 25 = 80", size=38), 3.7, -0.3); s2 = at(M("4 \\times 5^2 = 100", size=38), 3.7, -1.0); s2n = T("squares of last year", 22, SOFT).next_to(s2, DOWN, buff=0.1); s3 = at(M("\\hat\\phi = \\frac{80}{100} = 0.8", "= 1 - k", size=46, color=F_), 3.7, -2.25)
        self.until("eighty", offset=-0.2); self.play(FadeIn(s1), run_time=0.15); self.point(s1, inputs=(t5.column(3, range(1, 5)),)); self.until("hundred", offset=-0.3); self.play(FadeIn(s2), FadeIn(s2n), run_time=0.15); self.point(s2, inputs=(t5.column(0, range(1, 5)),))
        self.until("Phi", 2, offset=-0.1); self.play(FadeIn(s3[0]), run_time=0.15); self.point(s3[0], inputs=(s1, s2)); self.until("rule", 2, offset=-0.2); self.play(FadeIn(s3[1]), run_time=0.15); self.point(s3[1], inputs=(ok_[2],))
        self.hold()

        # ---- 6. pause ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        r1 = panel(T("old rule", 26, SOFT), M("k = 0.2", size=44, color=F_), SOFT, -3.3, 1.0, w=4.0, h=1.5); r2 = panel(T("new rule, announced", 26, SOFT), M("k = 0.7", size=44, color=R_), R_, 3.3, 1.0, w=4.0, h=1.5); ar = Arrow(r1.get_right(), r2.get_left(), color=SOFT, buff=0.2)
        ly = at(M("\\text{last year: }", "\\pi_{t-1} = 5", size=44), -2.0, -0.55)
        q1 = at(VGroup(T("the formula, φ = 0.8, expects", 30, F_), T("?", 44, R_)).arrange(RIGHT, buff=0.4), 0, -1.55); q2 = at(VGroup(T("people who know the new rule expect", 30, C_), T("?", 44, R_)).arrange(RIGHT, buff=0.4), 0, -2.4)
        self.until("new", offset=-0.1); self.play(FadeIn(r1), FadeIn(r2), GrowArrow(ar), run_time=0.3); self.until("seven", offset=-0.3); self.point(r2[1][1]); self.until("two", offset=-0.3); self.point(r1[1][1])
        self.until("Last", offset=-0.1); self.play(FadeIn(ly), run_time=0.15); self.point(ly[1]); self.until("formula", offset=-0.1); self.play(FadeIn(q1), run_time=0.15); self.point(q1[1]); self.until("people", offset=-0.1); self.play(FadeIn(q2), run_time=0.15); self.point(q2[1])
        self.hold(-0.3); self.countdown(3, where=np.array([5.9, -1.9, 0]))

        # ---- 7. answers ----
        self.play(*self.step(7), FadeOut(self.ptr), run_time=0.3); self.ptr = None
        b1 = VGroup(T("the formula expects", 30, F_), M("0.8 \\times 5 = ", "4", size=46, color=F_)).arrange(RIGHT, buff=0.4); b2 = VGroup(T("people who know the rule expect", 30, C_), M("0.3 \\times 5 = ", "1.5", size=46, color=C_)).arrange(RIGHT, buff=0.4); at(b1, 0, -1.55); at(b2, 0, -2.4)
        self.until("eight", offset=-0.4); self.play(FadeOut(q1), FadeIn(b1), run_time=0.2); self.point(b1[1][0]); self.until("four", offset=-0.2); self.point(b1[1][1], inputs=(b1[1][0], ly[1]))
        kn = T("1 − 0.7 = 0.3 stays", 26, R_).next_to(r2, DOWN, buff=0.2); self.until("three", offset=-0.4); self.play(FadeIn(kn), run_time=0.15); self.point(kn, inputs=(r2[1][1],))
        self.until("three", 2, offset=-0.4); self.play(FadeOut(q2), FadeIn(b2), run_time=0.2); self.point(b2[1][0]); self.until("one", offset=-0.1); self.point(b2[1][1], inputs=(b2[1][0], ly[1]))
        dl = at(T("the bank delivers 1.5", 28, R_), 0, -3.15); self.until("delivers", offset=-0.3); self.play(FadeIn(dl), run_time=0.15); self.point(dl)
        self.hold()

        # ---- 8. output ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        pc = at(M("\\text{output gap}", "=", "\\frac{\\text{inflation} - \\text{expected inflation}}{2/3}", size=44), 0, 1.35)
        bd = at(M("\\text{inflation, new rule: } 0.3 \\times 5 =", "1.5", size=40), 0, 0.35); bd[1].set_color(R_)
        self.until("one", offset=-0.2); self.play(FadeIn(bd), run_time=0.2); self.point(bd[1])
        self.until("Phillips", offset=-0.1); self.play(FadeIn(pc), run_time=0.2); self.point(pc)
        o1 = M("(", "1.5", "-", "4", ") / \\tfrac23 =", "-3.75", size=48); o2 = M("(", "1.5", "-", "1.5", ") / \\tfrac23 =", "0", size=48); o1[3].set_color(F_); o2[3].set_color(C_); o1[5].set_color(BAD); o2[5].set_color(OK)
        n1 = T("old model: people expect 4", 28, F_); n2 = T("people who know the rule: 1.5", 28, C_)
        n1.move_to([-6.3 + n1.width / 2, -0.7, 0]); n2.move_to([-6.3 + n2.width / 2, -1.7, 0]); o1.move_to([0.6 + o1.width / 2, -0.7, 0]); o2.move_to([0.6 + o2.width / 2, -1.7, 0])
        self.until("old", offset=-0.1); self.play(FadeIn(n1), run_time=0.15); self.play(FadeIn(o1[:5]), run_time=0.15); self.point(o1[1:4]); self.until("slump", offset=-0.2); self.play(FadeIn(o1[5]), run_time=0.15); self.point(o1[5], inputs=(o1[1], o1[3]))
        self.until("listened", offset=-0.4); self.play(FadeIn(n2), FadeIn(o2[:5]), run_time=0.15); self.point(o2[1:4]); self.until("Zero", offset=-0.2); self.play(FadeIn(o2[5]), run_time=0.15); self.point(o2[5], inputs=(o2[1], o2[3]))
        lc = at(T("Lucas critique: φ was the old rule. New rule, new φ.", 32, R_), 0, -2.85); self.until("Lucas", offset=-0.3); self.play(FadeIn(lc), run_time=0.2); self.point(lc)
        self.hold()

        # ---- 9. choice ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        p0 = at(M("\\text{profit} =", "15\\,I - \\tfrac14 I^2", "-", "i\\,I", size=50), 0, 1.35); p0[1].set_color(C_); p0[3].set_color(I_)
        pl = at(VGroup(T("machines bring in", 26, C_), T("interest", 26, I_)).arrange(RIGHT, buff=1.0), 1.0, 0.65)
        p1 = at(M("15 - \\tfrac12 I", "=", "i", size=50), 0, -0.25); p1[0].set_color(C_); p1[2].set_color(I_); p1n = T("one more machine: brings in = costs", 26, SOFT).next_to(p1, RIGHT, buff=0.5); VGroup(p1, p1n).set_x(0)
        p2 = at(M("\\tfrac12 I", "=", "15 - i", size=50), 0, -1.1); p3 = at(M("I", "=", "30 - 2\\,i", size=56, color=R_), 0, -1.95)
        p2.shift(RIGHT * (p1[1].get_x() - p2[1].get_x())); p3.shift(RIGHT * (p1[1].get_x() - p3[1].get_x()))
        fm = at(T("a firm buys machines: how many?", 32, C_), 0, 2.1).set_y(1.35); self.until("choice", offset=-0.1); self.play(FadeIn(fm), run_time=0.2)
        self.until("bring", offset=-0.3); self.play(FadeOut(fm), run_time=0.15); self.play(FadeIn(p0[:2]), FadeIn(pl[0]), run_time=0.2); self.point(p0[1]); self.until("costs", offset=-0.1); self.play(FadeIn(p0[2:]), FadeIn(pl[1]), run_time=0.2); self.point(p0[3])
        self.until("until", offset=-0.1); self.play(TransformMatchingShapes(p0[1:].copy(), p1), FadeIn(p1n), run_time=0.5); self.point(p1, inputs=(p0[1], p0[3]))
        self.until("Solve", offset=-0.1); self.play(TransformMatchingShapes(p1.copy(), p2), run_time=0.4); self.until("thirty", offset=-0.2); self.play(TransformMatchingShapes(p2.copy(), p3), run_time=0.4); self.point(p3, inputs=(p2,))
        tk = at(T("30 and 2 come from 15 and ¼: technology, not policy", 30, OK), 0, -2.85); self.until("technology", offset=-0.5); self.play(FadeIn(tk), run_time=0.2); self.point(tk, inputs=(p0[1],))
        self.hold()

        # ---- 10. letters ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        L = [("D", "dynamic", "follows the economy over time"), ("S", "stochastic", "random shocks"), ("GE", "general equilibrium", "all markets at once")]
        rows = VGroup(*[VGroup(at(T(a, 54, R_), -5.6, yy), (lambda m: m.move_to([-4.3 + m.width / 2, yy, 0]))(T(b, 34)), (lambda m: m.move_to([0.3 + m.width / 2, yy, 0]))(T(c, 28, SOFT))) for (a, b, c), yy in zip(L, (1.25, 0.3, -0.65))])
        for r_, w in zip(rows, ("Dynamic", "Stochastic", "general")):
            self.until(w, offset=-0.1); self.play(FadeIn(r_), run_time=0.2); self.point(r_[1])
        ge = at(T("everything depends on everything else", 26, SOFT), 0, 0).move_to([0.3, -1.2, 0], aligned_edge=LEFT)
        self.until("Everything", offset=-0.1); self.play(FadeIn(ge), run_time=0.2); self.point(ge)
        rc = at(T("rate cut 5% → 4%: investment +2, income +5", 28, C_), 0, -1.95)
        self.until("rate", offset=-0.2); self.play(FadeIn(rc), run_time=0.2); self.point(rc)
        pe = panel(T("what is really new: the people inside", 28, SOFT), T("they choose, and they know the rule", 34, OK), OK, 0, -3.1, w=8.4, h=1.3); self.until("people", offset=-0.2); self.play(FadeIn(pe), run_time=0.2); self.point(pe[1][1])
        self.hold()

        # ---- 11. sticky ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        tt = at(T("spending rises by 5% (a surprise)", 30), 0, 1.35); mq = at(T("Does money still move output?", 34, C_), 0, 1.35); mf = at(T("Yes: many prices are fixed for a while.", 32, OK), 0, 0.5)
        self.until("money", offset=-0.1); self.play(FadeIn(mq), run_time=0.2); self.until("many", offset=-0.1); self.play(FadeIn(mf), run_time=0.2); self.point(mf)
        u, h_ = 1.35, 0.85
        def bar(yy, x_, name):
            g = VGroup(); left = -2.6
            if x_ > 0: g.add(Rectangle(width=x_ * u, height=h_, fill_color=C_, fill_opacity=.9, stroke_width=0).move_to([left + x_ * u / 2, yy, 0]))
            g.add(Rectangle(width=(5 - x_) * u, height=h_, fill_color=I_, fill_opacity=.9, stroke_width=0).move_to([left + (x_ + 5) * u / 2, yy, 0]))
            t_ = [T(f"output +{x_}", 28, "#0d0e12").move_to(g[0])] if x_ > 0 else []; t_.append(T(f"prices +{5 - x_}", 28, "#0d0e12").move_to(g[-1]))
            g.set_z_index(-1)  # the pointer box was created earlier: keep the bars under it
            return T(name, 28).move_to([-4.7, yy, 0]), g, VGroup(*t_)
        f0, s0, v0 = bar(0.1, 0, "all prices free"); f1, s1_, v1 = bar(-1.3, 3, "60% are fixed")
        self.until("spending", offset=-0.3); self.unpoint(run_time=0.1); self.play(FadeOut(mq), FadeOut(mf), run_time=0.15); self.play(FadeIn(tt), run_time=0.2); self.point(tt)
        self.until("free", offset=-0.1); self.play(FadeIn(f0), FadeIn(s0), FadeIn(v0), run_time=0.3); self.point(v0[0], color="#ffffff", inputs=(f0,))
        self.until("sixty", offset=-0.1); self.play(FadeIn(f1), FadeIn(s1_), run_time=0.3); self.until("three", offset=-0.2); self.play(FadeIn(v1[0]), run_time=0.15); self.point(v1[0], color="#ffffff", inputs=(f1,)); self.until("two", offset=-0.2); self.play(FadeIn(v1[1]), run_time=0.15); self.point(v1[1], color="#ffffff", inputs=(f1,))
        st = at(T("the numbers of topic 1.2: p + x = 5 and p = (2/3) x, so x = 3, p = 2", 26, SOFT), 0, -2.6); self.play(FadeIn(st), run_time=0.2)
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        z1 = panel(T("old model", 28, SOFT), T("a formula that cannot hear", 32, BAD), BAD, -3.4, 0.7, w=6.0); z2 = panel(T("DSGE model", 28, SOFT), T("people who know the rule", 32, OK), OK, 3.4, 0.7, w=6.0)
        self.until("missed", offset=-0.1); self.play(FadeIn(z1), run_time=0.2); self.point(z1[1][1]); self.until("listen", offset=-0.3); self.play(FadeIn(z2), run_time=0.2); self.point(z2[1][1])
        nw = at(T("Now you can say why a new rule needs people who react to it.", 32, OK), 0, -1.2); self.until("Now", offset=-0.1); self.unpoint(run_time=0.1); self.play(FadeIn(nw), run_time=0.2)
        p2_ = at(T("Next: one model, two rules", 30, ACCENT), 0, -2.2); self.until("Next", offset=-0.1); self.play(FadeIn(p2_), run_time=0.3)
        self.hold(0.8)


class TwoRules(Lesson):
    """C2 (note §3.1–3.10; lab lesson 2 Watch screen; lecture 1.8 clip 2). E π₊₁ = i − r, i = βπ, r = 0.5 r₋₁ + e → π = M r, M = 1/(β − 0.5).
    β 1.5: π 1, i 1.5; β 1.3: π 1.25, i 1.625. Shock of 2: old M forecasts 2.5, actual 2. No shock: 1, 1.5, 2.25 … or 1, 0.8, 0.64 …
    Fed 0.86 / 1.72 (Mankiw p. 459). Points from normal, illustrative."""
    TITLE = "One model, two rules"
    REF = "1.8 c2"
    STEPS = [
        "Puzzle: which bank ends up with the higher rate?",
        "Slide 35: the people, the bank, the outside world.",
        "The smallest example: one variable in each place.",
        "Today depends on tomorrow. So start with a guess.",
        "Only one guess comes true.",
        "Pause: whose rate is higher?",
        "The tough bank has the lower rate.",
        "Why? People expect less inflation.",
        "Some numbers stay. Others have the rule inside.",
        "New rule: solve again, do not reuse the old answer.",
        "No shock at all: can inflation move anyway?",
        "The Taylor principle, and the Fed before and after 1979.",
        "One model can test many rules.",
    ]
    SAY = [
        "Two countries are alike in everything but the bank's rule. When inflation is one point higher, the mild bank raises its rate by one point three. The tough bank raises it by one point five. Now the same shock hits both. Which bank ends up with the higher interest rate? It sounds easy. Let's solve it.",
        "A modern model has three parts. First, the people. What they expect for tomorrow fits together with today's economy, the outside forces, and the bank's rate. Second, the bank's rule. Third, the outside world, which nobody controls. The numbers A and B belong to the people. The numbers C belong to the bank.",
        "Take the smallest example. The people: expected inflation is the interest rate minus the real rate. That's the Fisher equation. The bank: its rate is beta times inflation. The outside world: the real rate jumps, and then half of it is left each year. We count everything in points from normal.",
        "Put the rule into the first line. Now look. Inflation today depends on inflation tomorrow. So where do we start? With a guess. Inflation is always M times the real rate. Try M equals two, with the tough bank, and a real rate of one. People expect half of two next year. That's one. But the equation needs one point five times two, minus one. That's two. The guess fails.",
        "So let's find the M that works. Next year the real rate is half of r. So people expect M times half of r. The equation needs beta M r, minus r. Divide by r, and half of M equals beta M minus one. Solve it, and M is one, over beta minus zero point five. For the tough bank, M is one. For the mild bank, it's one point two five. The tougher the rule, the less inflation moves.",
        "Now back to the puzzle. The real rate rises by one point. With the tough bank, inflation rises by one. With the mild bank, by one point two five. The rate is beta times inflation. So whose rate is higher? Take three seconds.",
        "Tough bank: one point five times one. That's one point five. Mild bank: one point three times one point two five. That's one point six two five. The mild bank ends up with the higher rate.",
        "Why? The interest rate has two parts. The real rate, plus the inflation people expect. The real rate rises by one in both countries. But next year's inflation is zero point five with the tough bank, and zero point six two five with the mild one. People trust the tough rule, so they ask for less. The promise does part of the work.",
        "Now the main point. The numbers A and B describe people. The rule is not in there, so they stay. But look at M. Beta is inside. So M moves whenever the rule moves. Structural numbers stay. Solutions move.",
        "For forty years the bank was mild, and a statistician measured an M of one point two five. Now the bank turns tough, and the real rate rises by two. The statistician says two point five. The economist solves the model again, with the new rule, and says two. And two is what happens.",
        "Here is one more test. Take away every shock. Inflation is one, only because people believe it. Next year they must expect beta times one. With one point five, inflation has to explode. Nobody believes that, so it cannot start. With zero point eight, it calms down nicely. So nothing rules it out. Inflation can move just because people think it will.",
        "So beta should be above one. That's the Taylor principle. When inflation rises, raise the rate by more. Did it matter? Mankiw reports estimates for the United States. Before nineteen seventy nine, beta was zero point eight six. Too weak. After that, it was one point seven two. And inflation came down.",
        "So the tough bank had the lower rate, because people believed its rule. Now you can test two rules in one model. Keep the numbers of the people, change the rule, and solve again. Next, where do those numbers come from?",
    ]

    def construct(self):
        self.begin()
        sh = lambda *c: [m.animate.set_opacity(1) for m in c]
        left = lambda m, x, y: m.move_to([x + m.width / 2, y, 0])
        Mt, Mm = 1 / (1.5 - .5), 1 / (1.3 - .5)
        assert Mt == 1 and round(Mm, 9) == 1.25 and round(1.3 * Mm, 9) == 1.625 and round(1.3 * Mm - 1, 9) == .625 and 1.5 * 2 - 1 == 2
        TOUGH, MILD, OUT = BLUE_, ORANGE_, OK

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        m1 = panel(T("the mild bank", 30, MILD), T("inflation +1  →  rate +1.3", 32), MILD, -3.4, 0.6, w=6.0, h=1.9)
        t1 = panel(T("the tough bank", 30, TOUGH), T("inflation +1  →  rate +1.5", 32), TOUGH, 3.4, 0.6, w=6.0, h=1.9)
        self.until("mild", offset=-0.1); self.play(FadeIn(m1), run_time=0.2); self.until("three", offset=-0.3); self.point(m1[1][1])
        self.until("tough", offset=-0.1); self.play(FadeIn(t1), run_time=0.2); self.until("five", offset=-0.3); self.point(t1[1][1])
        sk = at(T("the same shock hits both", 32, OUT), 0, -1.2); a1 = Arrow([-0.8, -1.0, 0], [-2.6, -0.42, 0], color=OUT, buff=0.05); a2 = Arrow([0.8, -1.0, 0], [2.6, -0.42, 0], color=OUT, buff=0.05)
        self.until("shock", offset=-0.2); self.play(FadeIn(sk), GrowArrow(a1), GrowArrow(a2), run_time=0.3); self.point(sk)
        q = at(T("Which bank ends up with the higher interest rate?", 34, WARM), 0, -2.4)
        self.until("Which", offset=-0.1); self.play(FadeIn(q), run_time=0.2); self.point(q)
        self.hold()

        # ---- 2. structure ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        s1 = M("E_t Y_{t+1}", "=", "A_1", "Y_t", "+", "A_2", "X_t", "+", "B", "\\,i_t", "+ u_t", size=50)
        s2 = M("i_t", "=", "C_1", "Y_t", "+", "C_2", "X_t", "+ v_t", size=50)
        s3 = M("X_t", "=", "\\Gamma", "X_{t-1}", "+ e_t", size=50)
        for k in (2, 5, 8): s1[k].set_color(TOUGH)
        for k in (2, 5): s2[k].set_color(WARM)
        s3[2].set_color(OUT)
        for m, y in ((s1, 1.1), (s2, -0.25), (s3, -1.6)): left(m, -2.6, y)
        n1, n2, n3 = left(T("the people", 32, TOUGH), -6.4, 1.1), left(T("the bank's rule", 32, WARM), -6.4, -0.25), left(T("the outside world", 32, OUT), -6.4, -1.6)
        self.until("people", offset=-0.1); self.play(FadeIn(n1), FadeIn(s1), run_time=0.3); self.until("expect", offset=-0.1); self.point(s1[0]); self.until("today's", offset=-0.1); self.point(s1[3], buff=0.05); self.until("outside", offset=-0.1); self.point(s1[6], buff=0.05); self.until("rate", offset=-0.2); self.point(s1[9])
        self.until("Second", offset=-0.1); self.play(FadeIn(n2), FadeIn(s2), run_time=0.2); self.point(s2)
        self.until("Third", offset=-0.1); self.play(FadeIn(n3), FadeIn(s3), run_time=0.2); self.point(s3)
        nb = at(T("Y: what the model explains     X: outside forces     u, v, e: shocks", 26, SOFT), 0, -2.9); self.play(FadeIn(nb), run_time=0.2)
        self.until("numbers", offset=-0.1); self.point(s1[2], buff=0.05, inputs=(s1[5], s1[8])); self.until("numbers", 2, offset=-0.1); self.point(s2[2], buff=0.05, inputs=(s2[5],))
        self.hold()

        # ---- 3. smallest ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        f1 = M("E_t\\,\\pi_{t+1}", "=", "i_t", "-", "r_t", size=54); f2 = M("i_t", "=", "\\beta", "\\,\\pi_t", size=54); f3 = M("r_t", "=", "0.5", "\\,r_{t-1}", "+ e_t", size=54)
        f2[2].set_color(WARM); f3[2].set_color(OUT)
        for m, y in ((f1, 1.1), (f2, -0.15), (f3, -1.4)): left(m, -2.6, y)
        n1, n2, n3 = left(T("the people", 32, TOUGH), -6.4, 1.1), left(T("the bank's rule", 32, WARM), -6.4, -0.15), left(T("the outside world", 32, OUT), -6.4, -1.4)
        w1, w2, w3 = left(T("Fisher equation", 28, SOFT), 2.6, 1.1), left(T("β = 1.3 or 1.5", 28, SOFT), 2.6, -0.15), left(T("real rate: 1, 0.5, 0.25, …", 28, SOFT), 2.6, -1.4)
        self.until("people", offset=-0.1); self.play(FadeIn(n1), FadeIn(f1), run_time=0.2); self.until("inflation", offset=-0.1); self.point(f1[0]); self.until("interest", offset=-0.1); self.point(f1[2]); self.until("real", offset=-0.1); self.point(f1[4], buff=0.05); self.until("Fisher", offset=-0.1); self.play(FadeIn(w1), run_time=0.15); self.point(w1)
        self.until("bank", offset=-0.1); self.play(FadeIn(n2), FadeIn(f2), run_time=0.2); self.until("beta", offset=-0.1); self.play(FadeIn(w2), run_time=0.15); self.point(f2[2], buff=0.05)
        self.until("outside", offset=-0.1); self.play(FadeIn(n3), FadeIn(f3), run_time=0.2); self.until("half", offset=-0.1); self.play(FadeIn(w3), run_time=0.15); self.point(f3[2], buff=0.05, inputs=(w3,))
        nb = at(T("everything in points from normal (illustrative)", 28, WARM), 0, -2.6); self.until("points", offset=-0.2); self.play(FadeIn(nb), run_time=0.2); self.point(nb)
        self.hold()

        # ---- 4. a guess that fails ----
        self.play(*self.step(4), *self.clear_but(f1, f2), run_time=0.4)
        self.play(f1.animate.scale(0.8).move_to([-4.4, 1.45, 0]), f2.animate.scale(0.8).move_to([-0.4, 1.45, 0]), run_time=0.4)
        cb = at(M("E_t\\,\\pi_{t+1}", "=", "\\beta\\,\\pi_t", "-", "r_t", size=54), 0, 0.45); cb[2].set_color(WARM)
        self.play(TransformMatchingShapes(VGroup(f1, f2).copy(), cb), run_time=0.6)
        self.until("today", offset=-0.1); self.point(cb[2]); self.until("tomorrow", offset=-0.1); self.point(cb[0])
        gs = at(M("\\text{guess: }", "\\pi_t = M\\, r_t", size=50), 0, -0.55); gs[1].set_color(OUT)
        self.until("guess", offset=-0.1); self.play(FadeIn(gs), run_time=0.2); self.point(gs[1])
        nm = at(T("M: a number, not money", 26, SOFT), 4.5, -0.55); self.until("M", offset=-0.1); self.play(FadeIn(nm), run_time=0.15)
        h = at(T("try M = 2, tough bank (β = 1.5), r = 1, so inflation is 2", 28, SOFT), 0, -1.35); self.until("Try", offset=-0.1); self.play(FadeIn(h), run_time=0.2); self.point(h)
        e1 = VGroup(T("people expect", 30), M("0.5 \\times 2 =", "1", size=46)).arrange(RIGHT, buff=0.35); e2 = VGroup(T("the equation needs", 30), M("1.5 \\times 2 - 1 =", "2", size=46)).arrange(RIGHT, buff=0.35)
        at(e1, -3.6, -2.25); at(e2, 3.0, -2.25); e1[1][1].set_color(BAD); e2[1][1].set_color(BAD)
        self.until("expect", offset=-0.1); self.play(FadeIn(e1[0]), FadeIn(e1[1][0]), run_time=0.2); self.point(e1[1][0]); self.until("one", 2, offset=-0.2); self.play(FadeIn(e1[1][1]), run_time=0.15); self.point(e1[1][1], inputs=(e1[1][0],))
        self.until("needs", offset=-0.1); self.play(FadeIn(e2[0]), FadeIn(e2[1][0]), run_time=0.2); self.point(e2[1][0], inputs=(cb[2:],)); self.until("two", 4, offset=-0.2); self.play(FadeIn(e2[1][1]), run_time=0.15); self.point(e2[1][1], inputs=(e2[1][0],))
        no = at(T("1 is not 2: the guess fails", 30, BAD), 0, -3.1); self.until("fails", offset=-0.4); self.play(FadeIn(no), run_time=0.15); self.point(no)
        self.hold()

        # ---- 5. solve for M ----
        self.play(*self.step(5), *self.clear_but(cb, gs), run_time=0.4)
        self.play(cb.animate.scale(0.75).move_to([-4.2, 1.45, 0]), gs.animate.scale(0.85).move_to([2.8, 1.45, 0]), run_time=0.4)
        d0 = M("0.5\\,M\\,r_t", "=", "\\beta\\,M\\,r_t - r_t", size=48)
        d1 = M("0.5\\,M", "=", "\\beta\\,M - 1", size=52); d2 = M("1", "=", "(\\beta - 0.5)\\,M", size=52); d3 = M("M", "=", "\\frac{1}{\\beta - 0.5}", size=56, color=WARM)
        for m, y in ((d0, 0.65), (d1, -0.15), (d2, -0.95), (d3, -1.95)): m.move_to([0, y, 0]); m.shift(RIGHT * (-3.6 - m[1].get_x()))
        dn = T("divide by r", 26, SOFT).next_to(d1, RIGHT, buff=0.4)
        self.until("people", offset=-0.1); self.play(TransformMatchingShapes(VGroup(cb, gs).copy(), d0), run_time=0.5); self.point(d0[0], inputs=(cb[0],)); self.until("needs", offset=-0.2); self.point(d0[2], inputs=(cb[2:],))
        self.until("Divide", offset=-0.1); self.play(TransformMatchingShapes(d0.copy(), d1), FadeIn(dn), run_time=0.5); self.point(d1, inputs=(d0,))
        self.until("Solve", offset=-0.1); self.play(TransformMatchingShapes(d1.copy(), d2), run_time=0.4); self.until("over", offset=-0.4); self.play(TransformMatchingShapes(d2.copy(), d3), run_time=0.4); self.point(d3, inputs=(d2,))
        k1 = VGroup(T("tough", 30, TOUGH), M("\\frac{1}{1.5 - 0.5} =", "1", size=48)).arrange(RIGHT, buff=0.4); k2 = VGroup(T("mild", 30, MILD), M("\\frac{1}{1.3 - 0.5} =", "1.25", size=48)).arrange(RIGHT, buff=0.4); left(k1, 1.2, -0.2); left(k2, 1.2, -1.6)
        self.until("tough", offset=-0.1); self.play(FadeIn(k1), run_time=0.2); self.point(k1[1][1], inputs=(k1[1][0],)); self.until("mild", offset=-0.1); self.play(FadeIn(k2), run_time=0.2); self.until("five", 2, offset=-0.6); self.point(k2[1][1], inputs=(k2[1][0],))
        ls = at(T("tougher rule, smaller M: inflation moves less", 30, OUT), 0, -3.3); self.until("tougher", offset=-0.1); self.play(FadeIn(ls), run_time=0.2); self.point(ls)
        self.hold()

        # ---- 6. pause ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        rc = at(M("\\pi = M\\,r", ",\\qquad", "i = \\beta\\,\\pi", size=46), 0, 1.45); rc[2].set_color(WARM)
        tb = Table([["", "\\beta", "M", "r", "\\pi", "i"], ["\\text{tough}", "1.5", "1", "1", "1", "?"], ["\\text{mild}", "1.3", "1.25", "1", "1.25", "?"]], widths=[2.0, 1.5, 1.6, 1.4, 1.7, 1.8], row_h=0.95, size=48, head_size=44); at(tb, 0, -0.55); K = tb.cells
        for c in range(6): K[1][c].set_color(TOUGH); K[2][c].set_color(MILD)
        K[1][5].set_color(WARM); K[2][5].set_color(WARM)
        for r in (1, 2): K[r][4].set_opacity(0); K[r][5].set_opacity(0)
        self.play(FadeIn(rc), FadeIn(tb), run_time=0.3); self.until("real", offset=-0.1); self.point(tb.column(3, (1, 2)))
        self.until("one", 2, offset=-0.2); self.play(*sh(K[1][4]), run_time=0.15); self.point(K[1][4], inputs=(K[1][2], K[1][3])); self.until("mild", offset=-0.1); self.play(*sh(K[2][4]), run_time=0.15); self.point(K[2][4], inputs=(K[2][2], K[2][3]))
        self.until("beta", offset=-0.2); self.point(rc[2]); self.until("whose", offset=-0.1); self.play(*sh(K[1][5], K[2][5]), run_time=0.15); self.point(tb.column(5, (1, 2)))
        self.hold(-0.3); self.countdown(3, where=np.array([5.9, -2.4, 0]))

        # ---- 7. answer ----
        self.play(*self.step(7), FadeOut(self.ptr), run_time=0.3); self.ptr = None
        a_ = M("1.5 \\times 1 =", "1.5", size=44, color=TOUGH); b_ = M("1.3 \\times 1.25 =", "1.625", size=44, color=MILD); at(a_, -3.2, -2.35); at(b_, 2.6, -2.35)
        self.until("five", offset=-0.4); self.play(FadeIn(a_[0]), run_time=0.15); self.point(a_[0], inputs=(K[1][1], K[1][4]))
        v1 = tb.make(1, 5, "1.5", TOUGH); v2 = tb.make(2, 5, "1.625", MILD)
        self.until("five", 2, offset=-0.4); self.remove(K[1][5]); tb.put(1, 5, v1); self.add(v1); self.play(FadeIn(a_[1]), run_time=0.15); self.point(v1, inputs=(a_,))
        self.until("three", offset=-0.4); self.play(FadeIn(b_[0]), run_time=0.15); self.point(b_[0], inputs=(K[2][1], K[2][4]))
        self.until("six", offset=-0.4); self.remove(K[2][5]); tb.put(2, 5, v2); self.add(v2); self.play(FadeIn(b_[1]), run_time=0.15); self.point(v2, inputs=(b_,))
        hi = at(T("the mild bank has the higher rate", 32, WARM), 0, -3.15); self.until("higher", offset=-0.4); self.play(FadeIn(hi), run_time=0.15); self.point(hi)
        self.hold()

        # ---- 8. why ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        fe = at(M("i_0", "=", "r_0", "+", "E_0\\,\\pi_1", size=56), 0, 1.35); fe[2].set_color(OUT); fe[4].set_color(WARM)
        x0, u = -3.6, 4.4
        def bar(y, exp, name, col, tot):
            b1 = Rectangle(width=u, height=0.85, fill_color=OUT, fill_opacity=.9, stroke_width=0).move_to([x0 + u / 2, y, 0]).set_z_index(-1)
            b2 = Rectangle(width=exp * u, height=0.85, fill_color=WARM, fill_opacity=.9, stroke_width=0).move_to([x0 + u + exp * u / 2, y, 0]).set_z_index(-1)
            return left(T(name, 30, col), -5.9, y), b1, b2, T("real rate 1", 28, "#0d0e12").move_to(b1), T(f"{exp}", 28, "#0d0e12").move_to(b2), T(f"= {tot}", 32, col).next_to(b2, RIGHT, buff=0.3)
        B1, B2 = bar(0.0, 0.5, "tough", TOUGH, "1.5"), bar(-1.3, 0.625, "mild", MILD, "1.625")
        self.until("two", offset=-0.1); self.play(FadeIn(fe), run_time=0.2); self.until("real", offset=-0.1); self.point(fe[2]); self.until("inflation", offset=-0.1); self.point(fe[4])
        self.until("real", 2, offset=-0.1); self.play(*[FadeIn(z) for b in (B1, B2) for z in (b[0], b[1], b[3])], run_time=0.2); self.point(VGroup(B1[1], B2[1]), color="#ffffff")
        xl = T("expected inflation = next year's inflation, half of this year's 1 and 1.25", 26, WARM); at(xl, 0, -2.3); self.until("next", offset=-0.2); self.play(FadeIn(xl), run_time=0.15); self.point(xl)
        self.until("tough", offset=-0.6); self.play(FadeIn(B1[2]), FadeIn(B1[4]), FadeIn(B1[5]), run_time=0.2); self.point(B1[2], color="#ffffff"); self.until("six", offset=-0.4); self.play(FadeIn(B2[2]), FadeIn(B2[4]), FadeIn(B2[5]), run_time=0.2); self.point(B2[2], color="#ffffff")
        pr = at(T("the promise does part of the work", 32, OUT), 0, -3.05); self.until("promise", offset=-0.2); self.play(FadeIn(pr), run_time=0.2); self.point(pr)
        self.hold()

        # ---- 9. stays / moves ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        z1 = panel(T("the numbers of the people", 28, SOFT), M("A_1 = 0", ",\\;\\;", "A_2 = -1", ",\\;\\;", "B = 1", size=42, color=TOUGH), TOUGH, -3.5, 0.55, w=6.4, h=2.0)
        z2 = panel(T("the solution", 28, SOFT), M("M = \\frac{1}{\\beta - 0.5}", size=46, color=MILD), MILD, 3.5, 0.55, w=6.4, h=2.0)
        fr = at(M("E_t\\,\\pi_{t+1} = 0\\cdot\\pi_t + (-1)\\cdot r_t + 1\\cdot i_t", size=36, color=SOFT), -3.5, -1.0)
        v_ = at(M("\\beta = 1.3 \\to 1.25, \\quad \\beta = 1.5 \\to 1", size=36, color=SOFT), 3.5, -1.0)
        self.until("numbers", offset=-0.1); self.play(FadeIn(z1), FadeIn(fr), run_time=0.2); self.point(z1[1][1])
        g1 = at(T("no rule inside: they stay", 32, OUT), -3.5, -2.1); self.until("stay", offset=-0.4); self.play(FadeIn(g1), run_time=0.15); self.point(g1)
        self.until("M", offset=-0.1); self.play(FadeIn(z2), run_time=0.2); self.point(z2[1][1]); self.until("inside", offset=-0.3); self.play(FadeIn(v_), run_time=0.15); self.point(v_)
        g2 = at(T("the rule is inside: they move", 32, BAD), 3.5, -2.1); self.until("moves", offset=-0.2); self.play(FadeIn(g2), run_time=0.15); self.point(g2)
        self.until("Structural", offset=-0.1); self.point(VGroup(z1, g1), buff=0.08); self.until("Solutions", offset=-0.1); self.point(VGroup(z2, g2), buff=0.08)
        self.hold()

        # ---- 10. statistician ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        o1 = at(T("40 years with β = 1.3: measured M = 1.25", 30, MILD), 0, 1.4); self.until("mild", offset=-0.1); self.play(FadeIn(o1), run_time=0.2); self.until("five", offset=-0.5); self.point(o1)
        o2 = at(T("now β = 1.5, and the real rate rises by 2", 30, TOUGH), 0, 0.65); self.until("tough", offset=-0.2); self.play(FadeIn(o2), run_time=0.2); self.point(o2)
        r1 = [left(T("statistician: old M", 32, MILD), -5.6, -0.4), left(M("1.25 \\times 2 =", "2.5", size=48), 1.6, -0.4)]
        r2 = [left(T("economist: solves again, M = 1", 32, TOUGH), -5.6, -1.35), left(M("1 \\times 2 =", "2", size=48), 1.6, -1.35)]
        r3 = [left(T("what happens", 32, OUT), -5.6, -2.3), left(M("2", size=52, color=OUT), 3.6, -2.3)]; r1[1][1].set_color(BAD); r2[1][1].set_color(OK)
        for r_ in (r1, r2): r_[1].shift(RIGHT * (3.6 - r_[1][1].get_left()[0]))
        self.until("statistician", 2, offset=-0.1); self.play(FadeIn(r1[0]), FadeIn(r1[1][0]), run_time=0.2); self.until("five", 2, offset=-0.5); self.play(FadeIn(r1[1][1]), run_time=0.15); self.point(r1[1][1], inputs=(r1[1][0],))
        self.until("economist", offset=-0.1); self.play(FadeIn(r2[0]), FadeIn(r2[1][0]), run_time=0.2); self.point(r2[0]); self.until("two", 4, offset=-0.2); self.play(FadeIn(r2[1][1]), run_time=0.15); self.point(r2[1][1], inputs=(r2[1][0],))
        self.until("happens", offset=-0.5); self.play(FadeIn(VGroup(*r3)), run_time=0.15); self.point(r3[1])
        self.hold()

        # ---- 11. no shock ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 5, 1], x_length=6.0, y_length=3.7, tips=False, axis_config={"color": SOFT, "include_ticks": True}); at(ax, -3.2, -0.75)
        yl = T("inflation, points from normal", 26, SOFT).next_to(ax.c2p(0, 5), UP, buff=0.12).align_to(ax, LEFT); xl = T("year", 26, SOFT).next_to(ax.c2p(5, 0), DOWN, buff=0.18)
        eq = at(M("E_t\\,\\pi_{t+1} = \\beta\\,\\pi_t", size=46), 3.7, 1.4)
        nums = VGroup(*[T(str(k), 26, SOFT).next_to(ax.c2p(0, k), LEFT, buff=0.18) for k in (1, 3, 5)], *[T(str(k), 26, SOFT).next_to(ax.c2p(k, 0), DOWN, buff=0.18) for k in range(5)])
        up = VMobject(color=BAD, stroke_width=6).set_points_as_corners([ax.c2p(t, 1.5 ** t) for t in (0, 1, 2, 3, 3.95)]); dn = VMobject(color=TOUGH, stroke_width=6).set_points_as_corners([ax.c2p(t, .8 ** t) for t in range(6)])
        d0 = Dot(ax.c2p(0, 1), radius=0.12, color=WARM)
        self.until("shock", offset=-0.1); self.play(FadeIn(ax), FadeIn(nums), FadeIn(yl), FadeIn(xl), run_time=0.2); self.until("one", 2, offset=-0.2); self.play(FadeIn(d0), run_time=0.15); self.point(d0); self.until("beta", offset=-0.3); self.play(FadeIn(eq), run_time=0.15); self.point(eq)
        c1 = panel(M("\\beta = 1.5", size=42, color=BAD), T("1,  1.5,  2.25,  3.38, …", 28), BAD, 3.7, -0.05, w=5.6, h=1.5); c2 = panel(M("\\beta = 0.8", size=42, color=TOUGH), T("1,  0.8,  0.64,  0.51, …", 28), TOUGH, 3.7, -2.0, w=5.6, h=1.5)
        self.until("five", offset=-0.5); self.play(FadeIn(c1), Create(up), run_time=0.6); self.point(c1[1][1]); x1 = T("explodes: ruled out", 26, BAD).next_to(c1, DOWN, buff=0.08); self.until("cannot", offset=-0.2); self.play(FadeIn(x1), run_time=0.15); self.point(x1, buff=0.05)
        self.until("eight", offset=-0.5); self.play(FadeIn(c2), Create(dn), run_time=0.6); self.point(c2[1][1]); x2 = T("calms down: nothing rules it out", 26, TOUGH).next_to(c2, DOWN, buff=0.08); self.until("nothing", offset=-0.1); self.play(FadeIn(x2), run_time=0.15); self.point(x2, buff=0.05)
        self.hold()

        # ---- 12. Taylor principle ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        tp = panel(T("Taylor principle", 28, SOFT), M("\\beta > 1", size=60, color=WARM), WARM, 0, 0.95, w=5.2, h=1.9); self.until("above", offset=-0.2); self.play(FadeIn(tp[0]), FadeIn(tp[1][1]), run_time=0.2); self.point(tp[1][1]); self.until("Taylor", offset=-0.1); self.play(FadeIn(tp[1][0]), run_time=0.15); self.point(tp[1][0])
        ws = at(T("inflation +1: raise the rate by more than 1", 28), 0, -0.45); self.until("raise", offset=-0.3); self.play(FadeIn(ws), run_time=0.15); self.point(ws)
        u1 = panel(T("USA 1960–1978", 28, SOFT), M("\\beta = 0.86", size=48, color=BAD), BAD, -3.0, -1.85, w=4.8, h=1.6); u2 = panel(T("USA after 1979", 28, SOFT), M("\\beta = 1.72", size=48, color=OK), OK, 3.0, -1.85, w=4.8, h=1.6)
        sc = at(T("estimates reported by Mankiw, Macroeconomics, ch. 15, p. 459", 26, SOFT), 0, -3.1); self.until("Mankiw", offset=-0.1); self.play(FadeIn(sc), run_time=0.15)
        self.until("Before", offset=-0.1); self.play(FadeIn(u1), run_time=0.2); self.until("eight", offset=-0.4); self.point(u1[1][1]); self.until("After", offset=-0.1); self.play(FadeIn(u2), run_time=0.2); self.until("two", offset=-0.5); self.point(u2[1][1])
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        y1 = panel(T("tough bank", 28, SOFT), T("rate 1.5", 36, TOUGH), TOUGH, -3.2, 1.0, w=5.0); y2 = panel(T("mild bank", 28, SOFT), T("rate 1.625", 36, MILD), MILD, 3.2, 1.0, w=5.0)
        self.until("tough", offset=-0.1); self.play(FadeIn(y1), FadeIn(y2), run_time=0.2); self.until("lower", offset=-0.1); self.point(y1[1][1])
        nw = at(T("Now you can test two rules in one model:", 32, OK), 0, -0.6); st = at(T("keep the people's numbers  →  change the rule  →  solve again", 30), 0, -1.35)
        self.until("Now", offset=-0.1); self.unpoint(run_time=0.1); self.play(FadeIn(nw), run_time=0.2); self.until("Keep", offset=-0.1); self.play(FadeIn(st), run_time=0.2); self.point(st)
        nx = at(T("Next: where do the people's numbers come from?", 30, ACCENT), 0, -2.6); self.until("Next", offset=-0.1); self.play(FadeIn(nx), run_time=0.3)
        self.hold(0.8)


class Estimate(Lesson):
    """C3 (note §4.2–4.8; lab lesson 3 Watch screen; lecture 1.8 clip 3). y = h y₋₁ − 0.5 i₋₁, i 1, .8, .64, .512; VAR 0, −.5, −.65, −.65, −.55.
    Misfit h .25 → .088, .5 → .001, .75 → .225. Bayes σ .4: prior .25/.5/.25, likelihood .76/1/.50 → .23/.61/.15. Draws 100 → 19, 50, 12 of 81. Illustrative."""
    TITLE = "Where do the numbers come from?"
    REF = "1.8 c3"
    STEPS = [
        "Puzzle: how do you find a number nobody can look up?",
        "The VAR has measured what output does.",
        "Let the model run with a trial value.",
        "Measure how badly it fits: gaps, squares, sum.",
        "Pause: which value fits best?",
        "The smallest misfit wins.",
        "Second way: start from a belief.",
        "The better the fit, the more the belief grows.",
        "Many unknowns: draw, keep or drop, count.",
        "Two versions, one path: the data are silent.",
        "Now test a rule nobody has tried.",
        "The answer to the puzzle.",
    ]
    SAY = [
        "To test a new rule, you need the numbers of the people. For example, how slowly do people change their spending? Call that number h. If output is down this quarter, a share h of that gap carries over to the next. But no statistical office publishes h. So how do you find a number that nobody can look up?",
        "Start with what we can see. A V.A.R. has measured what output does after a surprise rate rise of one point. After one quarter, output is down by zero point five percent. Then zero point six five. And again zero point six five. Then it begins to recover.",
        "Now the model. Output is h times last quarter's output, minus half of last quarter's rate. Try h equals one quarter. In quarter one, output is minus zero point five. In quarter two, a quarter of that carries over, and the rate takes off another zero point four. That makes minus zero point five two five. Go on like this, and you get a whole path.",
        "The path is too high. But how bad is it? In each quarter, take the gap, model minus V.A.R. Square it, so that nothing cancels. And add up. The sum is zero point zero eight eight. That's the misfit of h equals one quarter.",
        "With h equal to one quarter, the slump is too shallow. With three quarters, it's too deep, and the misfit is zero point two two five. So what about one half? Will the misfit be about halfway between the two, or much smaller than both? Take three seconds.",
        "Much smaller. It's only zero point zero zero one. The model runs almost exactly through the dots. So the estimate is one half. This is slide thirty seven. Choose the numbers so that the model's response equals the response in the data. Christiano, Eichenbaum and Evans did this in two thousand five.",
        "Slide thirty six has a second way. Smets and Wouters used it in two thousand three. Start with a belief, before you look at the data. Say, a probability of one half that h is one half, and one quarter for each of the others. That's the prior.",
        "Now let the data speak. A small misfit means a high likelihood. One half gets one. The others get zero point seven six, and zero point five. Multiply prior and likelihood, and divide by the sum. The belief in one half grows, from zero point five to zero point six one. The belief in three quarters shrinks most.",
        "A real model has dozens of unknown numbers. No table can hold that. So let the computer draw. Take one hundred draws from the prior. Keep each one with a chance equal to its likelihood. Nineteen stay, fifty stay, and twelve stay. Fifty of eighty one is zero point six two. That's almost the number from the table. Counting has replaced the formula.",
        "Can the data tell us everything? No. Look at the one half in front of the rate. Say that only spending on credit reacts. Maybe all spending is on credit, and it reacts a little. Or maybe only half of it is, and that half reacts twice as strongly. The product is the same, so the path is the same. The data cannot choose. You need another fact, such as a survey, or your prior decides.",
        "Now use the number. With the old rule, the rate stays high for a while, and output in quarter two is minus zero point six five. A new bank goes straight back to normal. Its rate in quarter one is zero. The people are the same, so h is still one half. Output is one half times minus zero point five. That's minus zero point two five.",
        "So how do you find a number nobody can look up? Ask which value would have produced what you measured. Now you can say where the numbers of a D S G E model come from. Next, what happens in the hours after a central bank speaks?",
    ]

    def construct(self):
        self.begin()
        sh = lambda *c: [m.animate.set_opacity(1) for m in c]
        left = lambda m, x, y: m.move_to([x + m.width / 2, y, 0])
        RATE, VAR = [1, .8, .64, .512], [0, -.5, -.65, -.65, -.55]
        def path(h):
            y = [0]
            for i in RATE: y.append(h * y[-1] - .5 * i)
            return y
        S = {h: sum((a - b) ** 2 for a, b in zip(path(h), VAR)) for h in (.25, .5, .75)}
        assert [round(S[h], 3) for h in S] == [.088, .001, .225] and round(path(.25)[2], 9) == -.525 and round(path(.5)[2], 9) == -.65
        L = [np.exp(-S[h] / .32) for h in S]; pr = [.25, .5, .25]; P = [a * b for a, b in zip(L, pr)]
        assert [round(l, 2) for l in L] == [.76, 1, .5] and [round(p / sum(P), 2) for p in P] == [.23, .61, .15] and round(50 / 81, 2) == .62
        MOD, DAT = BLUE_, ORANGE_

        def chart(x, y, w=6.0, h=3.6, lo=-1.0):
            ax = Axes(x_range=[0, 4.3, 1], y_range=[lo, 0.1, 0.25], x_length=w, y_length=h, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, x, y)
            z = ax.c2p(0, 0)[1]
            nm = VGroup(*[T(str(k), 26, SOFT).move_to([ax.c2p(k, 0)[0], z + 0.27, 0]) for k in range(5)], *[T(t, 26, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.15) for v, t in ((0, "0"), (-.5, "−0.5"), (-1, "−1"))])
            nm[0].shift(RIGHT * 0.22)
            lb = T("output, %", 26, SOFT).next_to(ax.c2p(0, 0.1), UP, buff=0.16); xb = T("quarter", 26, SOFT).next_to(nm[4], UP, buff=0.12).shift(LEFT * 0.1)
            return ax, VGroup(ax, nm, lb, xb)
        dots = lambda ax: VGroup(*[Dot(ax.c2p(t, v), radius=0.12, color=DAT) for t, v in enumerate(VAR)])
        line = lambda ax, h, col: VMobject(color=col, stroke_width=6).set_points_as_corners([ax.c2p(t, v) for t, v in enumerate(path(h))])
        gaps = lambda ax, h: VGroup(*[Line(ax.c2p(t, v), ax.c2p(t, VAR[t]), color=BAD, stroke_width=7) for t, v in enumerate(path(h)) if abs(v - VAR[t]) > .001])

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        c1 = panel(T("output now", 28, SOFT), T("−1%", 44), INK, -3.6, 0.6, w=3.6, h=2.0); c2 = panel(T("next quarter, carried over", 28, SOFT), M("h \\times (-1\\%)", size=52, color=MOD), MOD, 3.2, 0.6, w=5.2, h=2.0)
        ar = Arrow([-1.7, 0.6, 0], [0.5, 0.6, 0], color=SOFT, buff=0.05)
        k0 = at(T("h: how slowly people change their spending", 32, MOD), 0, -1.1)
        self.until("slowly", offset=-0.2); self.play(FadeIn(k0), run_time=0.2); self.point(k0)
        self.until("output", offset=-0.1); self.play(FadeIn(c1), run_time=0.2); self.point(c1[1][1]); self.until("share", offset=-0.1); self.play(GrowArrow(ar), FadeIn(c2), run_time=0.3); self.point(c2[1][1], inputs=(c1[1][1],))
        q = at(T("How do you find a number that nobody can look up?", 34, WARM), 0, -2.4); self.until("So", offset=-0.1); self.play(FadeIn(q), run_time=0.2); self.point(q)
        self.hold()

        # ---- 2. the VAR ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        ax, cg = chart(-2.6, -0.9, w=6.4, h=3.9, lo=-0.8); cg[1][-1].set_opacity(0)
        D = dots(ax); vals = VGroup(*[T(s, 28, DAT).next_to(D[k], DOWN, buff=0.18) for k, s in ((1, "−0.5"), (2, "−0.65"), (3, "−0.65"), (4, "−0.55"))])
        kd = left(T("orange: measured by the VAR", 28, DAT), 1.4, 0.7); ki = left(T("after a surprise rate rise of 1 point", 26, SOFT), 1.4, 0.15); ill = left(T("illustrative numbers", 26, SOFT), 1.4, -0.4)
        self.until("measured", offset=-0.2); self.play(FadeIn(cg), FadeIn(kd), FadeIn(D[0]), run_time=0.3); self.point(kd); self.until("surprise", offset=-0.1); self.play(FadeIn(ki), FadeIn(ill), run_time=0.2); self.point(ki)
        self.until("five", offset=-0.6); self.play(FadeIn(D[1]), FadeIn(vals[0]), run_time=0.15); self.point(vals[0]); self.until("six", offset=-0.5); self.play(FadeIn(D[2]), FadeIn(vals[1]), run_time=0.15); self.point(vals[1])
        self.until("six", 2, offset=-0.5); self.play(FadeIn(D[3]), FadeIn(vals[2]), run_time=0.15); self.point(vals[2]); self.until("recover", offset=-0.4); self.play(FadeIn(D[4]), FadeIn(vals[3]), run_time=0.15); self.point(vals[3])
        self.hold()

        # ---- 3. the model runs ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        eq = at(M("y_t", "=", "h", "\\,y_{t-1}", "-", "0.5", "\\,i_{t-1}", size=54), 0, 1.4); eq[2].set_color(MOD)
        self.until("Output", offset=-0.1); self.play(FadeIn(eq), run_time=0.2); self.until("last", offset=-0.2); self.point(eq[2:4]); self.until("half", offset=-0.1); self.point(eq[5:7])
        rt = Table([["\\text{quarter}", "0", "1", "2", "3", "4"], ["\\text{rate } i", "1", "0.8", "0.64", "0.51", ""], ["\\text{model } y", "0", "-0.5", "-0.525", "-0.451", "-0.369"]], widths=[2.4, 1.3, 1.6, 1.8, 1.8, 1.8], row_h=0.75, size=42, head_size=38); at(rt, 0, -2.2); K = rt.cells
        for c in range(1, 6): K[2][c].set_color(MOD).set_opacity(0)
        K[2][1].set_opacity(1)
        hh = at(M("h = 0.25", size=48, color=MOD), -5.4, 0.35); self.until("Try", offset=-0.1); self.play(FadeIn(hh), FadeIn(rt), run_time=0.25); self.point(hh)
        w1 = left(M("y_1 = 0.25 \\times 0 - 0.5 \\times 1 =", "-0.5", size=44), -3.6, 0.6); w2 = left(M("y_2 = 0.25 \\times (-0.5) - 0.5 \\times 0.8 =", "-0.525", size=44), -3.6, -0.2)
        self.until("one", offset=-0.2); self.play(FadeIn(w1[0]), run_time=0.15); self.until("five", offset=-0.5); self.play(FadeIn(w1[1]), *sh(K[2][2]), run_time=0.15); self.point(K[2][2], inputs=(w1[0], K[1][1]))
        self.until("two", offset=-0.2); self.play(FadeIn(w2[0]), run_time=0.15); self.point(w2[0], inputs=(K[2][2], K[1][2])); self.until("five", 2, offset=-0.5); self.play(FadeIn(w2[1]), *sh(K[2][3]), run_time=0.15); self.point(K[2][3], inputs=(w2[0],))
        self.until("Go", offset=-0.1); self.play(*sh(K[2][4], K[2][5]), run_time=0.3); self.until("whole", offset=-0.1); self.point(rt.column(1, (2,)) if False else VGroup(*K[2][1:]))
        self.hold()

        # ---- 4. gaps ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        ax, cg = chart(-3.3, -0.85, w=5.0, h=3.9, lo=-0.8); cg[1][-1].set_opacity(0); D = dots(ax); ln = line(ax, .25, MOD); G = gaps(ax, .25)
        kk = VGroup(T("blue: model, h = 0.25", 26, MOD), T("orange: VAR", 26, DAT)).arrange(RIGHT, buff=0.5); at(kk, -3.6, -3.35)
        self.play(FadeIn(cg), FadeIn(D), Create(ln), FadeIn(kk), run_time=0.4)
        tb = Table([["\\text{quarter}", "\\text{model}", "\\text{VAR}", "\\text{gap}", "\\text{gap}^2"], ["1", "-0.500", "-0.50", "0", "0"], ["2", "-0.525", "-0.65", "0.125", "0.016"], ["3", "-0.451", "-0.65", "0.199", "0.040"], ["4", "-0.369", "-0.55", "0.181", "0.033"], ["", "", "", "\\text{sum}", "0.088"]], widths=[1.25, 1.4, 1.25, 1.25, 1.25], row_h=0.66, size=38, head_size=34); at(tb, 3.4, -0.75); K = tb.cells
        for r in range(1, 6):
            for c in (3, 4): K[r][c].set_opacity(0)
            if r < 5: K[r][1].set_color(MOD); K[r][2].set_color(DAT)
        self.until("In", offset=-0.1); self.play(FadeIn(tb), run_time=0.25); self.until("gap", offset=-0.1); self.play(FadeIn(G), *sh(*[K[r][3] for r in range(1, 5)]), run_time=0.3); self.point(tb.column(3, range(1, 5)), inputs=(tb.column(1, range(1, 5)), tb.column(2, range(1, 5))))
        self.until("Square", offset=-0.1); self.play(*sh(*[K[r][4] for r in range(1, 5)]), run_time=0.2); self.point(tb.column(4, range(1, 5)), inputs=(tb.column(3, range(1, 5)),))
        self.until("sum", offset=-0.2); self.play(*sh(K[5][3], K[5][4]), run_time=0.2); self.point(K[5][4], inputs=(tb.column(4, range(1, 5)),))
        mf = at(T("the misfit of h = 0.25", 30, BAD), 3.5, -3.05); ur = at(T("(summed before rounding)", 26, SOFT), 3.5, -3.6); self.until("misfit", offset=-0.2); self.play(FadeIn(mf), FadeIn(ur), run_time=0.15); self.point(mf)
        self.hold()

        # ---- 5. pause ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        ax, cg = chart(-3.2, -0.9, w=5.2, h=4.1, lo=-1.05); D = dots(ax); la = line(ax, .25, MOD); lc = line(ax, .75, BAD)
        self.play(FadeIn(cg), FadeIn(D), run_time=0.2)
        t2 = Table([["h", "\\text{misfit}", "\\text{slump}"], ["0.25", "0.088", "\\text{too shallow}"], ["0.5", "?", ""], ["0.75", "0.225", "\\text{too deep}"]], widths=[1.4, 1.9, 2.6], row_h=0.9, size=46, head_size=42); at(t2, 3.5, 0.15); K = t2.cells
        for r, col in ((1, MOD), (2, OK), (3, BAD)):
            for c in range(3): K[r][c].set_opacity(0)
            K[r][0].set_color(col)
        self.play(FadeIn(t2), Create(la), *sh(*K[1]), run_time=0.3); self.until("shallow", offset=-0.2); self.point(K[1][2], inputs=(K[1][1],))
        self.until("three", offset=-0.1); self.play(Create(lc), *sh(*K[3]), run_time=0.3); self.until("misfit", offset=-0.1); self.point(K[3][1])
        K[2][1].set_color(WARM); self.until("half", offset=-0.2); self.play(*sh(K[2][0], K[2][1]), run_time=0.15); self.point(K[2][1])
        o = at(T("halfway between, or much smaller?", 30, WARM), 3.4, -2.4); self.until("halfway", offset=-0.1); self.play(FadeIn(o), run_time=0.15)
        self.hold(-0.3); self.countdown(3, where=np.array([6.3, -3.1, 0]) + LEFT * 0.4)

        # ---- 6. answer ----
        self.play(*self.step(6), FadeOut(o), la.animate.set_stroke(opacity=0.35), lc.animate.set_stroke(opacity=0.35), run_time=0.4)
        lb_ = line(ax, .5, OK); v = t2.make(2, 1, "0.001", OK); v3 = t2.make(2, 2, "\\text{about right}", OK)
        self.until("only", offset=-0.1); self.remove(K[2][1]); t2.put(2, 1, v); self.add(v); self.play(Create(lb_), run_time=0.4); self.add(D); self.point(v); self.until("dots", offset=-0.3); t2.put(2, 2, v3); self.play(FadeIn(v3), run_time=0.15)
        self.until("estimate", offset=-0.1); self.point(K[2][0], inputs=(v,))
        sl = panel(T("slide 37", 26, SOFT), T("model  =  data (VAR)", 32, WARM), WARM, 3.4, -2.25, w=5.4, h=1.15); cee = at(T("Christiano, Eichenbaum and Evans (2005)", 26, SOFT), 3.4, -3.2)
        self.until("slide", offset=-0.1); self.play(FadeIn(sl), run_time=0.2); self.until("equals", offset=-0.2); self.point(sl[1][1]); self.until("Christiano", offset=-0.1); self.play(FadeIn(cee), run_time=0.15); self.point(cee)
        self.hold()

        # ---- 7. prior ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        sw = at(T("slide 36: Bayesian estimation, Smets and Wouters (2003)", 28, SOFT), 0, 1.45); self.until("Smets", offset=-0.1); self.play(FadeIn(sw), run_time=0.2); self.point(sw)
        base, X, U = -2.6, (-4.6, -2.9, -1.2), 3.6
        bar = lambda x, v_, col, w=0.95, op=.9: Rectangle(width=w, height=max(v_ * U, .02), fill_color=col, fill_opacity=op, stroke_width=0).move_to([x, base + v_ * U / 2, 0]).set_z_index(-1)
        ground = Line([-5.7, base, 0], [-0.1, base, 0], color=SOFT); xs = VGroup(*[T(f"h = {h}", 26).move_to([x, base - .32, 0]) for x, h in zip(X, S)])
        B = [bar(x, p, SOFT) for x, p in zip(X, pr)]; BL = [T(f"{p}", 28).next_to(b, UP, buff=.1) for b, p in zip(B, pr)]
        tb = Table([["h", "\\text{prior}", "\\text{likel.}", "\\text{product}", "\\text{posterior}"], ["0.25", "0.25", "0.76", "0.190", "0.23"], ["0.5", "0.5", "1.00", "0.499", "0.61"], ["0.75", "0.25", "0.50", "0.124", "0.15"], ["\\text{sum}", "1", "", "0.813", "1"]], widths=[1.0, 1.15, 1.2, 1.5, 1.75], row_h=0.78, size=38, head_size=34); at(tb, 3.4, -0.7); K = tb.cells
        for r in range(5):
            for c in (2, 3, 4): K[r][c].set_opacity(0)
        self.until("belief", offset=-0.2); self.play(FadeIn(ground), FadeIn(xs), FadeIn(tb), run_time=0.25)
        self.until("half", offset=-0.2); self.play(GrowFromEdge(B[1], DOWN), FadeIn(BL[1]), run_time=0.3); self.point(K[2][1]); self.until("quarter", offset=-0.2); self.play(GrowFromEdge(B[0], DOWN), GrowFromEdge(B[2], DOWN), FadeIn(BL[0]), FadeIn(BL[2]), run_time=0.3); self.point(K[1][1], inputs=(K[3][1],))
        self.until("prior", offset=-0.2); self.point(K[0][1])
        self.hold()

        # ---- 8. likelihood, posterior ----
        self.play(*self.step(8), FadeOut(sw), FadeOut(self.ptr), *self._drop_inputs(), run_time=0.4); self.ptr = None
        rc = at(M("\\text{misfit: }\\; 0.088,\\;\\; 0.001,\\;\\; 0.225", size=40, color=BAD), 3.4, 1.55); self.until("small", offset=-0.2); self.play(FadeIn(rc), run_time=0.2); self.point(rc)
        fo = at(T("small misfit → high likelihood (error of the VAR: 0.4)", 26, SOFT), 0, -3.45); self.until("likelihood", offset=-0.2); self.play(FadeIn(fo), *sh(K[0][2]), run_time=0.2)
        self.until("half", offset=-0.1); self.play(*sh(K[2][2]), run_time=0.15); self.point(K[2][2]); self.until("seven", offset=-0.4); self.play(*sh(K[1][2]), run_time=0.15); self.point(K[1][2]); self.until("five", offset=-0.5); self.play(*sh(K[3][2]), run_time=0.15); self.point(K[3][2])
        self.until("Multiply", offset=-0.1); self.play(*sh(*[K[r][3] for r in range(4)]), run_time=0.2); self.point(tb.column(3, (1, 2, 3)), inputs=(tb.column(1, (1, 2, 3)), tb.column(2, (1, 2, 3)))); self.until("divide", offset=-0.1); self.play(*sh(K[4][3]), run_time=0.15); self.point(K[4][3], inputs=(tb.column(3, (1, 2, 3)),))
        self.until("grows", offset=-0.5); self.play(*sh(*[K[r][4] for r in range(5)]), run_time=0.2)
        N = [bar(x + .0, p / sum(P), MOD) for x, p in zip(X, P)]; NL = [T(f"{p / sum(P):.2f}", 28, MOD).next_to(n, UP, buff=.1) for n, p in zip(N, P)]
        self.play(*[Transform(a, b) for a, b in zip(B, N)], *[FadeOut(b) for b in BL], *[FadeIn(b) for b in NL], run_time=0.5); self.point(K[2][4], inputs=(K[2][3], K[4][3]))
        self.until("shrinks", offset=-0.4); self.point(K[3][4], inputs=(K[3][1],))
        self.hold()

        # ---- 9. draws ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        tb = Table([["h", "\\text{drawn}", "\\text{chance to stay}", "\\text{kept}"], ["0.25", "25", "0.76", "19"], ["0.5", "50", "1.00", "50"], ["0.75", "25", "0.50", "12"], ["\\text{sum}", "100", "", "81"]], widths=[1.4, 1.7, 3.2, 1.6], row_h=0.8, size=46, head_size=40); at(tb, -2.4, -0.45); K = tb.cells
        for r in range(5):
            for c in (1, 2, 3): K[r][c].set_opacity(0)
        self.until("draw", offset=-0.1); self.play(FadeIn(tb), run_time=0.2); self.until("hundred", offset=-0.2); self.play(*sh(*[K[r][1] for r in range(5)]), run_time=0.2); self.point(tb.column(1, (1, 2, 3)), inputs=(K[4][1],))
        self.until("chance", offset=-0.1); self.play(*sh(*[K[r][2] for r in range(4)]), run_time=0.2); self.point(tb.column(2, (1, 2, 3)))
        self.play(*sh(K[0][3]), run_time=0.1)
        for w, r in (("Nineteen", 1), ("fifty", 2), ("twelve", 3)): self.until(w, offset=-0.1); self.play(*sh(K[r][3]), run_time=0.12); self.point(K[r][3], inputs=(K[r][1], K[r][2]), run_time=0.25)
        fr = at(M("\\frac{50}{81} =", "0.62", size=54), 4.4, 0.1); fr[1].set_color(OK); cp = at(T("table: 0.61", 30, MOD), 4.4, -1.1); rn = at(T("(the difference is rounding)", 26, SOFT), 4.4, -1.65)
        self.until("Fifty", 2, offset=-0.1); self.play(*sh(K[4][3]), FadeIn(fr[0]), run_time=0.15); self.point(fr[0], inputs=(K[2][3], K[4][3])); self.until("six", offset=-0.4); self.play(FadeIn(fr[1]), run_time=0.15); self.point(fr[1], inputs=(fr[0],)); self.until("almost", offset=-0.1); self.play(FadeIn(cp), FadeIn(rn), run_time=0.15); self.point(cp)
        ck = at(T("drawn × chance to stay  =  prior × likelihood", 30, OK), -0.2, -3.1); self.until("Counting", offset=-0.1); self.play(FadeIn(ck), run_time=0.15); self.point(ck)
        self.hold()

        # ---- 10. silent ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        e2 = at(M("y_t = h\\,y_{t-1} -", "0.5", "\\,i_{t-1}", size=54), 0, 1.35); e2[1].set_color(WARM); self.until("Look", offset=-0.1); self.play(FadeIn(e2), run_time=0.2); self.point(e2[1])
        a1 = panel(T("all on credit, reacts a little", 28, SOFT), M("1 \\times 0.5 =", "0.5", size=48), MOD, -3.4, -0.4, w=5.8, h=1.9); a2 = panel(T("half on credit, double reaction", 28, SOFT), M("0.5 \\times 1 =", "0.5", size=48), DAT, 3.4, -0.4, w=6.2, h=1.9)
        for a in (a1, a2): a[1][1][1].set_color(WARM)
        lg = at(T("share of spending on credit × its reaction", 26, SOFT), 0, -1.7)
        self.until("only", offset=-0.1); self.play(FadeIn(lg), run_time=0.2); self.point(lg); self.until("all", offset=-0.1); self.play(FadeIn(a1), run_time=0.2); self.point(a1[1][1]); self.until("half", 2, offset=-0.1); self.play(FadeIn(a2), run_time=0.2); self.point(a2[1][1])
        self.until("product", offset=-0.1); self.point(VGroup(a1[1][1][1]), inputs=(a2[1][1][1], e2[1])); s_ = at(T("same product → same path → same misfit", 32, BAD), 0, -2.35); self.until("path", offset=-0.2); self.play(FadeIn(s_), run_time=0.15); self.point(s_)
        rm = at(T("add a fact (a survey), or the prior decides", 30, OK), 0, -3.1); self.until("another", offset=-0.2); self.play(FadeIn(rm), run_time=0.15); self.point(rm)
        self.hold()

        # ---- 11. new rule ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        em = at(M("y_2 = h\\,y_1 - 0.5\\,i_1", ",\\qquad h = 0.5,\\quad y_1 = -0.5", size=46), 0, 1.4)
        tb = Table([["", "\\text{rate } i_1", "h \\times y_1", "-\\,0.5 \\times i_1", "\\text{output } y_2"], ["\\text{old rule}", "0.8", "-0.25", "-0.4", "-0.65"], ["\\text{new rule}", "0", "-0.25", "0", "-0.25"]], widths=[2.2, 1.9, 2.1, 2.6, 2.6], row_h=1.0, size=48, head_size=42); at(tb, 0, -0.75); K = tb.cells
        for c in range(5):
            K[1][c].set_color(DAT); K[2][c].set_color(OK).set_opacity(0)
        self.play(FadeIn(em), FadeIn(tb), run_time=0.3); self.until("high", offset=-0.2); self.point(K[1][1]); self.until("six", offset=-0.5); self.point(K[1][4], inputs=(K[1][2], K[1][3]))
        self.until("new", offset=-0.1); self.play(*sh(K[2][0]), run_time=0.15); self.point(K[2][0]); self.until("zero", 2, offset=-0.2); self.play(*sh(K[2][1], K[2][3]), run_time=0.15); self.point(K[2][1])
        self.until("h", offset=-0.1); self.point(em[1]); self.until("times", offset=-0.4); self.play(*sh(K[2][2]), run_time=0.15); self.point(K[2][2]); self.until("two", 2, offset=-0.5); self.play(*sh(K[2][4]), run_time=0.15); self.point(K[2][4], inputs=(K[2][2], K[2][3]))
        nv = at(T("no VAR could say this: the new bank has never existed", 30, WARM), 0, -2.9); self.play(FadeIn(nv), run_time=0.2)
        self.hold(0.8)

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        y1 = at(T("Which value would have produced what we measured?", 34, WARM), 0, 0.9); self.until("Ask", offset=-0.1); self.play(FadeIn(y1), run_time=0.2); self.point(y1)
        z1 = panel(T("match the VAR's path", 28, SOFT), T("smallest misfit: h = 0.5", 32, MOD), MOD, -3.4, -0.75, w=6.0); z2 = panel(T("update a belief", 28, SOFT), T("h = 0.5: from 0.50 to 0.61", 32, DAT), DAT, 3.4, -0.75, w=6.0)
        self.until("Now", offset=-0.1); self.unpoint(run_time=0.1); self.play(FadeIn(z1), FadeIn(z2), run_time=0.25)
        nw = at(T("Now you can say where a DSGE model's numbers come from.", 32, OK), 0, -2.3); self.play(FadeIn(nw), run_time=0.2)
        nx = at(T("Next: what happens in the hours after a central bank speaks?", 30, ACCENT), 0, -3.05); self.until("Next", offset=-0.1); self.play(FadeIn(nx), run_time=0.3)
        self.hold(0.8)
