"""Clips for topic 1.6 Identification. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t16.py Mixture
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t16/1080p30/Mixture.mp4 \
      manim/_build/audio/Mixture.json manim/_build/t16-mixture-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t16-mixture-narrated.mp4 site/media/t16-mixture.mp4 \
      site/media/t16-mixture-poster.jpg <t>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401


def at(m, px, py):
    return m.move_to(np.array([px, py, 0]))


def show(*c):
    return [m.animate.set_opacity(1) for m in c]


class Mixture(Lesson):
    """C1 (note §2.1–2.6 and 2.8, lab lesson 1 Watch screen, lecture 1.6 clip 1). Illustrative: φ = 0.5, θ = −0.5.
    Quarters: e_y 2, 0, 2, −2; e_x 0, 1, −1, 2 → u_y 2, −0.5, 2.5, −3; u_x 1, 1, 0, 1. Undo quarter 4: 1 − θφ = 1.25, e_x = 2.5/1.25 = 2.
    True response −0.5, −0.75, −0.775 against 0, −0.5, −0.65 for the rate surprise (1.5 §4).
    Sources: slide 21; Walsh ch. 1 pp. 17–18 (eqs 1.9, 1.11)."""
    TITLE = "Surprises are mixtures"
    REF = "1.6 c1"
    STEPS = [
        "Puzzle: three times the rate came in 1 point above its forecast.",
        "A surprise is a symptom. A shock is a cause.",
        "An output shock moves output, and the bank answers: φ.",
        "A policy shock moves the rate, and output feels it: θ.",
        "Quarter 1: only an answer.",
        "Quarter 2: only a decision.",
        "Pause: output jumps by 2, and the bank decides on −1. The rate's surprise?",
        "Quarter 3: a hidden decision.",
        "Quarter 4: a decision larger than the surprise.",
        "Slide 21 in one line: surprises = B × shocks.",
        "Undo the mix: take the bank's answer out of the surprise.",
        "\"The rate's surprise is the policy shock\"? Only if φ = 0.",
        "What a policy shock really does: it starts at θ, not at 0.",
        "The answer: 0, 1 and 2. Next: can the data tell us φ and θ?",
    ]
    SAY = [
        "Here are four quarters of surprises from a VAR. Three times, the interest rate came in one point above its forecast. So here's the question. How big was the central bank's own decision each time? One point? Let's find out.",
        "Think of a thermometer. It says thirty nine. That's a symptom. The cause could be a flu, or an infection, and the thermometer doesn't tell you which. The VAR's surprises are symptoms too. "
        "Behind them are two causes. An output shock, say, people suddenly spend more. And a policy shock, the bank's own decision.",
        "Start with an output shock of one. Output jumps by one percent. And in the same quarter, the bank sees it, and answers. It raises the rate by fie, here one half. So one cause shows up in both surprises.",
        "Now a policy shock of one. The rate goes up by one point. And in the same quarter output may already feel it, by theta, here minus one half. So each surprise adds up both shocks. That's slide twenty one.",
        "Now look behind the surprises. In quarter one, output's shock was two, and the bank decided nothing. Its usual answer is half of two. One. So the rate's surprise is one, and the policy shock is zero.",
        "Quarter two. Nothing happens to output by itself. The bank raises the rate by one, on its own. The surprise is one again. And output loses one half. Same surprise in the rate, completely different story.",
        "Your turn. In quarter three, output jumps by two again. But this time the bank decides to go one point lower than usual. What surprise does the VAR see in the rate? Think for three seconds.",
        "Zero. The usual answer is plus one, the decision is minus one, and they cancel. The VAR sees no surprise in the rate at all, and still the bank made a decision.",
        "Quarter four is a slump. Output's shock is minus two, so the usual answer is minus one. But the bank decides on plus two. The surprise is one again. So look at our three ones. Behind them, the policy shock was zero, one, and two.",
        "Slide twenty one packs this into one line. The surprises are a matrix, B, times the shocks. The column says whose shock it is. The row says who moves. So the right column is a policy shock. Output moves by minus one half, the rate by one.",
        "If you know fie and theta, you can go back. Put the first line into the second, and output's shock is gone. Then solve for the policy shock. Now take quarter four. From the rate's surprise, one, subtract half of output's surprise, minus three. That gives two point five. "
        "Then divide by one minus theta times fie, one point two five. And you get two. The policy shock.",
        "So can't we just call the rate's surprise the policy shock? In quarter one that says one. The truth is zero. In quarter three it says zero. The truth is minus one. It only works if fie is zero, if the bank never answers within the quarter.",
        "And what does a policy shock do to output? Here is the VAR from last time. After a surprise in the rate alone, output went zero, minus one half, minus zero point six five. "
        "But a policy shock hits output at once, by theta. So the true path starts at minus one half. "
        "Next quarter, half of that is left, and the rate takes off another half. Minus zero point seven five. And once more, half of the output, minus half of the rate. Minus zero point seven seven five.",
        "So the three surprises of one hid decisions of zero, one, and two. Now you can take a surprise apart, if someone tells you fie and theta. But who tells you? Can the data? That's next: three numbers, four unknowns.",
    ]

    def construct(self):
        self.begin()
        PH, TH = 0.5, -0.5
        EY, EX = [2, 0, 2, -2], [0, 1, -1, 2]
        UY, UX = [a + TH * b for a, b in zip(EY, EX)], [PH * a + b for a, b in zip(EY, EX)]
        assert UY == [2, -0.5, 2.5, -3] and UX == [1, 1, 0, 1]
        D = 1 - TH * PH; assert D == 1.25 and (UX[3] - PH * UY[3]) / D == 2
        A = np.array([[.5, -.5], [0, .8]]); P = [np.linalg.matrix_power(A, h) for h in range(7)]
        true = [(p @ [TH, 1])[0] for p in P]; naive = [(p @ [0, 1])[0] for p in P]
        assert np.allclose(true[:3], [-.5, -.75, -.775]) and np.allclose(naive[:3], [0, -.5, -.65])
        f = lambda v: f"{v:g}"

        def tab(px, py, scale=1.0):
            rows = [[r"\text{quarter}", "e_y", "e_x", "u_y", "u_x"]] + [[str(i + 1), f(EY[i]), f(EX[i]), f(UY[i]), f(UX[i])] for i in range(4)]
            tb = Table(rows, widths=[1.7, 1.45, 1.45, 1.45, 1.45], row_h=0.78, size=46, head_size=42)
            for r in range(5):
                for c, col in ((1, ACCENT), (2, WARM), (3, INK), (4, INK)):
                    tb.cells[r][c].set_color(col)
            h1 = T("shocks", 26, SOFT).next_to(VGroup(tb.cells[0][1], tb.cells[0][2]), UP, buff=0.3)
            h2 = T("surprises", 26, SOFT).next_to(VGroup(tb.cells[0][3], tb.cells[0][4]), UP, buff=0.3)
            h1.set_y(h2.get_y())
            g = VGroup(tb, h1, h2).scale(scale); at(g, px, py)
            return tb, h1, h2, g

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        tb, h1, h2, g = tab(-2.7, -0.6)
        for r in range(5):
            for c in (1, 2):
                tb.cells[r][c].set_opacity(0)
        h1.set_opacity(0)
        def later():   # quarter 3 is held back: it is the prediction of step 7
            for c in (3, 4): tb.cells[3][c].set_opacity(0)
            return T("later", 26, SOFT).move_to((tb.cells[3][3].get_center() + tb.cells[3][4].get_center()) / 2)
        lt = later()
        side = VGroup(T("output's surprise, %", 28), T("the rate's surprise, points", 28), T("the bank's own decision: ?", 28, WARM)).arrange(DOWN, buff=0.45, aligned_edge=LEFT); at(side, 4.1, -0.4)
        self.play(FadeIn(g), FadeIn(lt), FadeIn(side[0]), FadeIn(side[1]), run_time=0.6)
        self.until("Three"); self.point(tb.cells[1][4]); self.wait(0.15); self.point(tb.cells[2][4]); self.wait(0.15); self.point(tb.cells[4][4])
        self.until("decision"); self.unpoint(); self.play(FadeIn(side[2]), run_time=0.3); self.point(side[2])
        self.hold()

        # ---- 2. symptom and cause ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        th = VGroup(RoundedRectangle(width=2.6, height=1.1, corner_radius=0.2, color=SOFT), T("39 °C", 40)); th[1].move_to(th[0]); at(th, 3.6, 1.0)
        ca = VGroup(T("flu?", 34, SOFT), T("infection?", 34, SOFT)).arrange(DOWN, buff=0.45); at(ca, -3.6, 1.0)
        ar = VGroup(*[Arrow(c.get_right(), th.get_left() + LEFT * 0.05, buff=0.25, color=SOFT, stroke_width=4) for c in ca])
        lb = VGroup(at(T("causes", 28, WARM), -3.6, 2.0), at(T("symptom", 28, WARM), 3.6, 2.0))
        self.until("thermometer"); self.play(FadeIn(th), run_time=0.3); self.point(th)
        self.until("symptom"); self.play(FadeIn(lb[1]), run_time=0.2)
        self.until("cause"); self.unpoint(); self.play(FadeIn(lb[0]), FadeIn(ca), FadeIn(ar), run_time=0.4)

        def node(s, sub, col, px, py):
            b = RoundedRectangle(width=3.5, height=1.15, corner_radius=0.15, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3)
            t = VGroup(T(s, 28, col), M(sub, size=40, color=col)).arrange(RIGHT, buff=0.25)
            if t.width > 3.1: t.scale_to_fit_width(3.1)
            t.move_to(b); return at(VGroup(b, t), px, py)
        ney, nex = node("output shock", "e_y", ACCENT, -4.3, -1.1), node("policy shock", "e_x", WARM, -4.3, -2.9)
        nuy, nux = node("output surprise", "u_y", INK, 4.3, -1.1), node("rate surprise", "u_x", INK, 4.3, -2.9)
        self.until("surprises"); self.play(FadeIn(nuy), FadeIn(nux), run_time=0.4); self.point(VGroup(nuy, nux))
        self.until("output"); self.play(FadeIn(ney), run_time=0.3); self.point(ney)
        self.until("policy"); self.play(FadeIn(nex), run_time=0.3); self.point(nex)
        self.hold()

        # ---- 3. output shock ----
        self.unpoint()
        self.play(*self.step(3), FadeOut(VGroup(th, ca, ar, lb)), *[m.animate.shift(UP * 1.9) for m in (ney, nuy)], *[m.animate.shift(UP * 1.1) for m in (nex, nux)], run_time=0.7)

        def arrow(a, b, col, lab, frac, off):
            s, e = a[0].get_right(), b[0].get_left()
            ln = Arrow(s, e, buff=0.12, color=col, stroke_width=6, max_tip_length_to_length_ratio=0.06)
            t = M(lab, size=42, color=col); t.move_to(s + (e - s) * frac + off if frac else off)
            return VGroup(ln, t)
        a11 = arrow(ney, nuy, ACCENT, "1", 0.5, UP * 0.35)
        a21 = arrow(ney, nux, ACCENT, "\\phi = 0.5", 0, np.array([-0.1, 0.3, 0]))
        a22 = arrow(nex, nux, WARM, "1", 0.5, DOWN * 0.35)
        a12 = arrow(nex, nuy, WARM, "\\theta = -0.5", 0, np.array([-0.1, -1.42, 0]))
        q1 = M("u_y", "=", "e_y", "+", "\\theta\\,e_x", size=48); q2 = M("u_x", "=", "\\phi\\,e_y", "+", "e_x", size=48)
        for q in (q1, q2):
            q[2].set_color(ACCENT); q[4].set_color(WARM)
        at(q1, -3.2, -3.1); at(q2, 3.2, -3.1)
        self.until("output"); self.point(ney)
        self.until("jumps"); self.play(GrowArrow(a11[0]), FadeIn(a11[1]), run_time=0.5); self.point(nuy)
        self.until("answers"); self.play(GrowArrow(a21[0]), FadeIn(a21[1]), run_time=0.5); self.point(nux)
        self.until("fie"); self.point(a21[1])
        self.until("both"); self.point(nuy, inputs=()); 
        bx = SurroundingRectangle(nux, color=WARM, buff=0.12, corner_radius=0.08, stroke_width=5); self.play(Create(bx), run_time=0.3)
        self.hold()

        # ---- 4. policy shock ----
        self.unpoint()
        self.play(*self.step(4), FadeOut(bx), a11.animate.set_opacity(0.35), a21.animate.set_opacity(0.35), run_time=0.5)
        self.until("policy"); self.point(nex)
        self.until("up"); self.play(GrowArrow(a22[0]), FadeIn(a22[1]), run_time=0.5); self.point(nux)
        self.until("feel"); self.play(GrowArrow(a12[0]), FadeIn(a12[1]), run_time=0.5); self.point(nuy)
        self.until("theta"); self.point(a12[1])
        self.until("each"); self.unpoint(); self.play(a11.animate.set_opacity(1), a21.animate.set_opacity(1), FadeIn(q1), FadeIn(q2), run_time=0.5)
        self.point(q1, buff=0.15)
        self.until("slide"); self.point(VGroup(q1, q2), buff=0.15)
        self.hold()

        # ---- 5. quarter 1 ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        tb, h1, h2, g = tab(-2.9, -0.7)
        rule = VGroup(M("u_y = e_y - 0.5\\,e_x", size=40), M("u_x = 0.5\\,e_y + e_x", size=40)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        cd = self.card("the mix", rule); at(cd, 4.2, 1.1)
        for r in range(1, 5):
            for c in (1, 2):
                tb.cells[r][c].set_opacity(0)
        lt = later()
        self.play(FadeIn(g), FadeIn(lt), FadeIn(cd), run_time=0.5)

        def words(lines, py=-1.5):
            v = VGroup(*[T(s, 30, c) for s, c in lines]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
            at(v, 4.2, py).align_to(cd, LEFT); return v
        self.until("two"); self.play(*show(tb.cells[1][1]), run_time=0.2); self.point(tb.cells[1][1])
        self.until("nothing"); self.play(*show(tb.cells[1][2]), run_time=0.2); self.point(tb.cells[1][2])
        w1 = words([("answer: 0.5 × 2 = +1", ACCENT), ("decision: 0", WARM), ("rate surprise: 1", INK)])
        self.until("answer"); self.play(FadeIn(w1[0]), run_time=0.2); self.point(w1[0], inputs=(tb.cells[1][1],))
        self.until("surprise"); self.play(FadeIn(w1[1]), FadeIn(w1[2]), run_time=0.2); self.point(tb.cells[1][4], inputs=(tb.cells[1][1], tb.cells[1][2]))
        self.until("policy"); self.point(tb.cells[1][2])
        self.hold()

        # ---- 6. quarter 2 ----
        self.unpoint()
        self.play(*self.step(6), FadeOut(w1), run_time=0.4)
        w2 = words([("answer: 0.5 × 0 = 0", ACCENT), ("decision: +1", WARM), ("rate surprise: 1", INK), ("output: −0.5 × 1 = −0.5", INK)])
        self.until("Nothing"); self.play(*show(tb.cells[2][1]), FadeIn(w2[0]), run_time=0.2); self.point(tb.cells[2][1])
        self.until("raises"); self.play(*show(tb.cells[2][2]), FadeIn(w2[1]), run_time=0.2); self.point(tb.cells[2][2])
        self.until("surprise", 1); self.play(FadeIn(w2[2]), run_time=0.2); self.point(tb.cells[2][4], inputs=(tb.cells[2][1], tb.cells[2][2]))
        self.until("loses"); self.play(FadeIn(w2[3]), run_time=0.2); self.point(tb.cells[2][3], inputs=(tb.cells[2][1], tb.cells[2][2]))
        self.until("Same"); self.point(VGroup(tb.cells[1][4], tb.cells[2][4]))
        self.hold()

        # ---- 7. pause ----
        self.unpoint()
        qm = M("?", size=50, color=WARM).move_to(tb.cells[3][4])
        self.play(*self.step(7), FadeOut(w2), FadeOut(lt), *[tb.cells[4][c].animate.set_opacity(0) for c in (3, 4)], run_time=0.4)
        self.until("two"); self.play(*show(tb.cells[3][1]), run_time=0.2); self.point(tb.cells[3][1])
        self.until("lower"); self.play(*show(tb.cells[3][2]), run_time=0.2); self.point(tb.cells[3][2])
        self.until("What"); self.play(FadeIn(qm), run_time=0.2); self.point(qm)
        self.hold(-0.3)
        self.countdown(3, where=np.array([4.2, -1.5, 0]))

        # ---- 8. hidden decision ----
        self.unpoint()
        self.play(*self.step(8), FadeOut(qm), run_time=0.3)
        w3 = words([("answer: 0.5 × 2 = +1", ACCENT), ("decision: −1", WARM), ("rate surprise: 0", INK)])
        self.play(*show(tb.cells[3][4], tb.cells[3][3]), run_time=0.2); self.point(tb.cells[3][4], inputs=(tb.cells[3][1], tb.cells[3][2]))
        self.until("plus"); self.play(FadeIn(w3[0]), run_time=0.2); self.point(w3[0])
        self.until("minus"); self.play(FadeIn(w3[1]), run_time=0.2); self.point(w3[1])
        self.until("cancel"); self.play(FadeIn(w3[2]), run_time=0.2); self.point(w3[2], inputs=(w3[0], w3[1]))
        self.until("no"); self.point(tb.cells[3][4])
        self.until("still"); self.point(tb.cells[3][2])
        self.hold()

        # ---- 9. quarter 4 ----
        self.unpoint()
        self.play(*self.step(9), FadeOut(w3), run_time=0.4)
        w4 = words([("answer: 0.5 × (−2) = −1", ACCENT), ("decision: +2", WARM), ("rate surprise: 1", INK)])
        self.until("minus", 1); self.play(*show(tb.cells[4][1]), run_time=0.2); self.point(tb.cells[4][1])
        self.until("minus", 2); self.play(FadeIn(w4[0]), run_time=0.2); self.point(w4[0], inputs=(tb.cells[4][1],))
        self.until("plus"); self.play(*show(tb.cells[4][2]), FadeIn(w4[1]), run_time=0.2); self.point(tb.cells[4][2])
        self.until("surprise"); self.play(*show(tb.cells[4][3], tb.cells[4][4]), FadeIn(w4[2]), run_time=0.2); self.point(tb.cells[4][4], inputs=(tb.cells[4][1], tb.cells[4][2]))
        rs = [1, 2, 4]
        self.until("three"); self.unpoint()
        bxs = VGroup(*[SurroundingRectangle(tb.cells[r][4], color=ACCENT, buff=0.1, corner_radius=0.06, stroke_width=3) for r in rs]); self.play(Create(bxs), run_time=0.3)
        for w, occ, r in (("zero", 1, 1), ("one", 3, 2), ("two", 3, 4)):   # "minus one", "is one again", then this "one"
            self.until(w, occ); self.point(tb.cells[r][2], run_time=0.2)
        self.hold()

        # ---- 10. B ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)

        def pmat(r, size=54):
            m = MobjectMatrix([[M(s, size=size) for s in row] for row in r], v_buff=0.95, h_buff=1.75 if len(r[0]) > 1 else 1.0, bracket_h_buff=0.2)
            return m
        mu, mb, me = pmat([["u_y"], ["u_x"]]), pmat([["1", "\\theta"], ["\\phi", "1"]]), pmat([["e_y"], ["e_x"]])
        eq = VGroup(mu, M("=", size=54), mb, me).arrange(RIGHT, buff=0.35); at(eq, 0, 0.3)
        lbB = T("B", 34, OK).next_to(mb, UP, buff=0.3)
        me.get_entries()[0].set_color(ACCENT); me.get_entries()[1].set_color(WARM)
        self.until("surprises"); self.play(FadeIn(mu), FadeIn(eq[1]), run_time=0.3); self.point(mu)
        self.until("matrix"); self.play(FadeIn(mb), FadeIn(lbB), run_time=0.3); self.point(mb)
        self.until("shocks"); self.play(FadeIn(me), run_time=0.3); self.point(me)
        E = mb.get_entries()
        cl = VGroup(T("output shock", 26, ACCENT), T("policy shock", 26, WARM)); cl[0].next_to(mb, DOWN, buff=0.35).set_x(E[0].get_x() - 0.75); cl[1].next_to(mb, DOWN, buff=0.35).set_x(E[1].get_x() + 0.75)
        rl = at(VGroup(T("top row: output moves", 28, SOFT), T("bottom row: the rate moves", 28, SOFT)).arrange(DOWN, buff=0.2), 0, -2.9)
        self.until("column", 1); self.play(FadeIn(cl), run_time=0.3); self.point(VGroup(E[0], E[2]))
        self.until("row"); self.play(FadeIn(rl), run_time=0.3); self.point(VGroup(E[0], E[1]))
        self.until("right"); self.point(VGroup(E[1], E[3]))
        nb = pmat([["1", "-0.5"], ["0.5", "1"]], 48).scale_to_fit_width(mb.width).move_to(mb)
        self.until("Output"); self.play(FadeTransform(mb, nb), run_time=0.4); N = nb.get_entries(); self.point(N[1])
        self.until("rate"); self.point(N[3])
        self.hold()

        # ---- 11. undo ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        l0 = VGroup(M("u_y", "=", "e_y", "+", "\\theta\\,e_x", size=44), M("u_x", "=", "\\phi\\,e_y", "+", "e_x", size=42)).arrange(DOWN, buff=0.16, aligned_edge=LEFT); at(l0, -3.0, 1.62)
        for q in l0: q[2].set_color(ACCENT); q[4].set_color(WARM)
        lm = at(M("u_x", "=", "\\phi\\,(", "u_y - \\theta\\,e_x", ")", "+", "e_x", size=42), -3.0, 0.62); lm[6].set_color(WARM)
        l1 = at(M("e_x", "=", "\\frac{u_x - \\phi\\,u_y}{1 - \\theta\\phi}", size=48), -3.0, -0.35); l1[0].set_color(WARM)
        card4 = self.card("quarter 4", VGroup(M("u_y = -3", size=42), M("u_x = 1", size=42), M("\\phi = 0.5,\\ \\theta = -0.5", size=42)).arrange(DOWN, buff=0.22, aligned_edge=LEFT)); at(card4, 4.0, 0.9)
        self.play(FadeIn(l0), run_time=0.3)
        self.until("first"); self.point(l0[0]); self.until("second"); self.point(l0[1])
        self.until("gone"); self.play(TransformMatchingShapes(l0.copy(), lm), run_time=0.7); self.point(lm[3], inputs=(l0[0],))
        self.until("solve"); self.unpoint(); self.play(TransformMatchingShapes(lm.copy(), l1), run_time=0.7)
        self.until("four"); self.play(FadeIn(card4), run_time=0.3); self.point(card4)
        n1 = M("1", "-", "0.5 \\times (-3)", "=", "2.5", size=46); at(n1, -2.4, -1.75)
        n2 = M("1", "-", "(-0.5) \\times 0.5", "=", "1.25", size=46); at(n2, -2.4, -2.55)
        n3 = M("e_x", "=", "\\frac{2.5}{1.25}", "=", "2", size=50); at(n3, 3.8, -2.1); n3[0].set_color(WARM); n3[4].set_color(OK)
        self.until("one", 1); self.play(FadeIn(n1[0]), run_time=0.2); self.point(n1[0], inputs=(card4[1][1][1],))
        self.until("subtract"); self.play(FadeIn(n1[1]), FadeIn(n1[2]), run_time=0.2); self.point(n1[2], inputs=(card4[1][1][0],))
        self.until("gives"); self.play(FadeIn(n1[3]), FadeIn(n1[4]), run_time=0.2); self.point(n1[4], inputs=(n1[0], n1[2]))
        self.until("divide"); self.play(FadeIn(n2[:3]), run_time=0.2); self.point(n2[2], inputs=(card4[1][1][2],))
        self.until("one", 3); self.play(FadeIn(n2[3:]), run_time=0.2); self.point(n2[4], inputs=(n2[0], n2[2]))
        self.until("get"); self.play(FadeIn(n3), run_time=0.2); self.point(n3[4], inputs=(n1[4], n2[4]))
        self.hold()

        # ---- 12. the trap ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        t12 = Table([[r"\text{quarter}", r"\text{rate surprise}", r"\text{policy shock}"]] + [[str(i + 1), f(UX[i]), f(EX[i])] for i in range(4)], widths=[1.8, 3.0, 3.0], row_h=0.78, size=46, head_size=38)
        at(t12, -2.6, -0.6)
        for r in range(5):
            t12.cells[r][2].set_color(WARM)
        nt = VGroup(M("u_x = \\phi\\,e_y + e_x", size=46), M("\\phi = 0:\\quad u_x = e_x", size=46, color=OK)).arrange(DOWN, buff=0.7, aligned_edge=LEFT); at(nt, 4.4, -0.5)
        self.play(FadeIn(t12), FadeIn(nt[0]), run_time=0.4)
        self.until("quarter", 1); self.point(t12.cells[1][1]); 
        self.until("zero", 1); self.point(t12.cells[1][2])
        self.until("zero", 2); self.point(t12.cells[3][1])
        self.until("minus"); self.point(t12.cells[3][2])
        self.until("only"); self.play(FadeIn(nt[1]), run_time=0.3); self.point(nt[1])
        self.hold()

        # ---- 13. true response ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        ax = Axes(x_range=[0, 6, 1], y_range=[-0.8, 0, 0.2], x_length=5.4, y_length=3.9, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -3.3, -0.75); ax.x_axis.set_opacity(0)
        zero = Line(ax.c2p(0, 0), ax.c2p(6, 0), color=SOFT, stroke_width=2)
        yl = VGroup(*[T(s, 24, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.2) for v, s in ((0, "0"), (-.2, "−0.2"), (-.4, "−0.4"), (-.6, "−0.6"), (-.8, "−0.8"))])
        xl = VGroup(*[T(str(t), 24, SOFT).next_to(ax.c2p(t, -0.8), DOWN, buff=0.18) for t in range(7)])
        gx = VGroup(ax, zero, yl, xl, T("quarters after the shock", 24, SOFT).next_to(xl, DOWN, buff=0.1), T("output, % from normal", 26, SOFT).next_to(ax, UP, buff=0.15))

        def path(v, col):
            return (VMobject(color=col, stroke_width=4).set_points_as_corners([ax.c2p(t, q) for t, q in enumerate(v)]), VGroup(*[Dot(ax.c2p(t, q), radius=0.08, color=col) for t, q in enumerate(v)]))
        ln, dn = path(naive, SOFT); lt, dt = path(true, WARM)
        rate = [0.8 ** h for h in range(3)]
        var = self.card("the VAR of topic 1.5, after the first quarter", VGroup(M("y_t = 0.5\\,y_{t-1} - 0.5\\,x_{t-1}", size=36), M("x_t = 0.8\\,x_{t-1}", size=36)).arrange(DOWN, buff=0.14, aligned_edge=LEFT)); at(var, 3.7, 1.5)
        t13 = Table([[r"\text{quarter}", r"\text{rate}", r"\text{rate surprise}", r"\text{policy shock}"]] + [[str(h), f"{rate[h]:g}", f"{naive[h]:g}", f"{true[h]:g}"] for h in range(3)], widths=[1.3, 1.1, 2.1, 2.1], row_h=0.6, size=40, head_size=32); at(t13, 3.7, -0.98)
        ho = T("output after a", 24, SOFT).next_to(VGroup(t13.cells[0][2], t13.cells[0][3]), UP, buff=0.12)
        for r in range(4):
            t13.cells[r][3].set_color(WARM).set_opacity(0)
            if r: t13.cells[r][2].set_opacity(0)
        s1 = M("0.5 \\times (-0.5)", "-", "0.5 \\times 1", "=", "-0.75", size=40); s2 = M("0.5 \\times (-0.75)", "-", "0.5 \\times 0.8", "=", "-0.775", size=40)
        at(s1, 3.6, -2.55); at(s2, 3.6, -3.15)
        for q in (s1, s2): q[4].set_color(WARM)
        self.play(FadeIn(gx), FadeIn(t13), FadeIn(ho), run_time=0.5)
        self.until("VAR"); self.play(FadeIn(var), run_time=0.3); self.point(var)
        for w, occ, r in (("zero", 1, 1), ("minus", 1, 2), ("minus", 2, 3)):
            self.until(w, occ); self.play(*show(t13.cells[r][2]), FadeIn(dn[r - 1]), run_time=0.15); self.point(t13.cells[r][2], run_time=0.2, inputs=(dn[r - 1],))
        self.until("But"); self.unpoint(); self.play(Create(ln), FadeIn(dn[3:]), run_time=0.6)
        self.until("theta"); self.play(*show(t13.cells[0][3]), FadeIn(dt[0]), run_time=0.2); self.point(dt[0])
        self.until("minus", 3); self.play(*show(t13.cells[1][3]), run_time=0.15); self.point(t13.cells[1][3], run_time=0.2, inputs=(dt[0],))
        self.until("half", 3); self.play(FadeIn(s1[0]), run_time=0.2); self.point(s1[0], inputs=(t13.cells[1][3],))
        self.until("rate", 2); self.play(FadeIn(s1[1:3]), run_time=0.2); self.point(s1[2], inputs=(t13.cells[1][1],))
        self.until("minus", 4); self.play(FadeIn(s1[3:]), *show(t13.cells[2][3]), FadeIn(dt[1]), run_time=0.2); self.point(t13.cells[2][3], inputs=(s1[0], s1[2], dt[1]))
        self.until("half", 5); self.play(FadeIn(s2[0]), run_time=0.2); self.point(s2[0], inputs=(t13.cells[2][3],))
        self.until("half", 6); self.play(FadeIn(s2[1:3]), run_time=0.2); self.point(s2[2], inputs=(t13.cells[2][1],))
        self.until("minus", 6); self.play(FadeIn(s2[3:]), *show(t13.cells[3][3]), FadeIn(dt[2]), run_time=0.2); self.point(t13.cells[3][3], inputs=(s2[0], s2[2], dt[2]))
        self.play(Create(lt), FadeIn(dt[3:]), run_time=0.7)
        self.hold()

        # ---- 14. payoff ----
        self.play(*self.step(14), *self.clear_but(), run_time=0.5)
        t14 = Table([[r"\text{quarter}", r"\text{rate surprise}", r"\text{policy shock}"]] + [[str(i + 1), f(UX[i]), f(EX[i])] for i in (0, 1, 3)], widths=[1.8, 3.0, 3.0], row_h=0.8, size=46, head_size=38); at(t14, 0, 0.55)
        for r in range(4):
            t14.cells[r][2].set_color(WARM)
        self.play(FadeIn(t14), run_time=0.4)
        self.until("decisions"); self.point(t14.column(2, range(1, 4)), inputs=(t14.column(1, range(1, 4)),))
        p1 = at(T("Now you can take a surprise apart, if you know φ and θ.", 32, OK), 0, -1.7)
        self.until("Now"); self.play(FadeIn(p1), run_time=0.3)
        p2 = at(T("Next: can the data tell us? Three numbers, four unknowns.", 32, ACCENT), 0, -2.6)
        self.until("data"); self.play(FadeIn(p2), run_time=0.3)
        self.hold(0.8)


class Counting(Lesson):
    """C2 (note §3 without the derivation of 3.5's one line and the formula of 3.8, lab lesson 2 Watch screen, lecture 1.6 clip 2). Illustrative.
    u_y 2,2,2,2,−2,−2,−2,−2; u_x 4,0,0,0,2,−2,−2,−2 → V 4, V 4, cov 2 (÷ 8). Stories (φ, θ, V{e_y}, V{e_x}):
    Ann (0, 0.5, 3, 4), Ben (0.5, 0, 4, 3), Carla (1, −1, 3, 1). Sources: slides 21–22; Walsh ch. 1 pp. 18–19."""
    TITLE = "Three numbers, four unknowns"
    REF = "1.6 c2"
    STEPS = [
        "Puzzle: three answers that contradict each other, one data set.",
        "Averages do not help: surprises are 0 on average.",
        "How much do they vary? The variances: 4 and 4.",
        "Do they move together? The covariance: 2.",
        "Where output's variance comes from.",
        "The same for all three numbers.",
        "Pause: three equations, four unknowns. How many solutions?",
        "Many: like two numbers that add up to 10.",
        "Ann: the bank never answers within the quarter, φ = 0.",
        "Ben: output never reacts within the quarter, θ = 0.",
        "Carla: both react at once.",
        "Three perfect fits, three different answers about policy.",
        "Three numbers cannot pin down four unknowns.",
    ]
    SAY = [
        "Three economists, one data set. After a policy shock of one point, Ann says output goes up at once, by one half. Ben says nothing happens this quarter. Carla says output falls by one. And here's the strange part. All three fit the data perfectly. How can that be?",
        "Here's the data. Eight quarters of surprises from a VAR, for output, and for the rate. We're looking for fie and theta. So let's boil this list down to a few numbers. Try the averages. Both columns add up to zero. And surprises always do, in every country. So the averages tell us nothing.",
        "Then measure how much they vary. Square output's surprises. It's always four, so the average is four. That's the variance. Now the rate. Sixteen, three zeros, and four fours. That adds up to thirty two. Divide by eight quarters, and the variance is four again.",
        "And do they move together? Multiply the two. Eight, three zeros, minus four, and three fours. That adds up to sixteen. Divide by eight, and the covariance is two. Put them all in one matrix, sigma. The two stands there twice. So it has four cells, but only three numbers.",
        "Where do these numbers come from? Output's surprise is output's shock, plus theta times the policy shock. Square it, and take the average. The first square gives the variance of output's shock. The last one gives theta squared, times the variance of the policy shock. And the middle one? It's zero, because the two shocks are independent.",
        "Now the rate's surprise. It works the same way. Fie squared times the variance of output's shock, plus the variance of the policy shock. For the covariance, multiply the two surprises. The products of different shocks average out to zero again. What's left is fie times one variance, plus theta times the other. So we have three equations. Slide twenty two packs them into one line. On the left is what we know: four, four, and two. On the right is what we're looking for.",
        "Your turn. Count what we don't know. Fie. Theta. And the two variances. So we have three equations, and four unknowns. How many solutions are there? None, one, or many? Think for three seconds.",
        "Many. Here's a smaller case. Two numbers add up to ten. Five and five works. So does two and eight. So does eleven and minus one. There's no end to it, until somebody tells you one of the numbers.",
        "That's what Ann does. She assumes that the bank never answers within the quarter, so fie is zero. Then the second equation gives the variance of the policy shock, four. The third says theta times four is two, so theta is one half. And the first leaves four minus one, three. Everything fits.",
        "Ben assumes that output never reacts within the quarter, so theta is zero. The first equation gives the variance of output's shock, four. The third says fie times four is two, so fie is one half. And the second leaves four minus one, three. Everything fits again.",
        "And Carla? She says both react at once. Fie is one, theta is minus one, and the variances are three and one. Check it. Three plus one is four. Three plus one is four. Three minus one is two. Another perfect fit.",
        "But look at what they say about policy. It's the same VAR, with a different start. Ann's path starts at plus one half. Ben's starts at zero. Carla's starts at minus one. Would more data help? No. You'd know the three numbers more precisely. But they'd still be three.",
        "So here's the answer to the puzzle. Three numbers can't pin down four unknowns. Now you can say why a VAR alone doesn't find the policy shock. What's missing is one more piece of information, from outside the data. Which one should you believe? That's next.",
    ]

    def construct(self):
        self.begin()
        UY, UX = [2] * 4 + [-2] * 4, [4, 0, 0, 0, 2, -2, -2, -2]
        assert sum(UY) == 0 == sum(UX) and [sum(a * b for a, b in zip(p, q)) for p, q in ((UY, UY), (UX, UX), (UY, UX))] == [32, 32, 16]
        ST = [("Ann", 0, .5, 3, 4, ACCENT), ("Ben", .5, 0, 4, 3, OK), ("Carla", 1, -1, 3, 1, WARM)]
        for _, p, t, a, b, _c in ST:
            assert (a + t * t * b, p * p * a + b, p * a + t * b) == (4, 4, 2)
        f = lambda v: f"{v:g}"

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        def who(n, big, small, col, px):
            b = RoundedRectangle(width=3.7, height=2.9, corner_radius=0.18, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3)
            t = VGroup(T(n, 34, col), T(big, 54), T(small, 26, SOFT)).arrange(DOWN, buff=0.35).move_to(b)
            return at(VGroup(b, t), px, 0.1)
        cs = [who("Ann", "+0.5", "output rises", ACCENT, -4.3), who("Ben", "0", "nothing yet", OK, 0), who("Carla", "−1", "output falls", WARM, 4.3)]
        hd = at(T("output, in %, in the quarter of a policy shock of 1 point", 28, SOFT), 0, 2.0)
        self.until("After"); self.play(FadeIn(hd), run_time=0.3)
        for w, c in zip(("Ann", "Ben", "Carla"), cs):
            self.until(w); self.play(FadeIn(c), run_time=0.3); self.point(c[1][1])
        ft = VGroup(*[T("fits the data: yes", 28, OK).next_to(c, DOWN, buff=0.35) for c in cs])
        self.until("All"); self.unpoint(); self.play(FadeIn(ft), run_time=0.4)
        self.until("perfectly"); self.point(ft)
        self.hold()

        # ---- 2. averages ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        rows = [[r"\text{quarter}", "u_y", "u_x", "u_y^2", "u_x^2", "u_y u_x"]] + [[str(i + 1), f(a), f(b), f(a * a), f(b * b), f(a * b)] for i, (a, b) in enumerate(zip(UY, UX))]
        rows += [[r"\text{sum}", "0", "0", "32", "32", "16"], [r"\div\, 8", "0", "0", "4", "4", "2"]]
        tb = Table(rows, widths=[1.5, 1.15, 1.15, 1.15, 1.15, 1.35], row_h=0.475, size=34, head_size=30); at(tb, -2.9, -0.8)
        for c in range(6): tb.cells[0][c].shift(UP * 0.06)
        ln = Line(tb.rule.get_left(), tb.rule.get_right(), color=SOFT, stroke_width=2).set_y((tb.cells[8][0].get_y() + tb.cells[9][0].get_y()) / 2); tb.add(ln)
        for r in range(11):
            for c in range(6):
                if c > 2 or r > 8: tb.cells[r][c].set_opacity(0)
        s1 = VGroup(T("output's surprise, %", 28), T("the rate's surprise, points", 28), M("\\text{looking for: }\\ \\phi,\\ \\theta", size=40, color=WARM)).arrange(DOWN, buff=0.4, aligned_edge=LEFT); at(s1, 4.1, 0.6)
        self.play(FadeIn(tb), run_time=0.5)
        self.until("output"); self.play(FadeIn(s1[0]), run_time=0.2); self.point(tb.column(1, range(9)))
        self.until("rate"); self.play(FadeIn(s1[1]), run_time=0.2); self.point(tb.column(2, range(9)))
        self.until("fie"); self.play(FadeIn(s1[2]), run_time=0.2); self.point(s1[2])
        self.until("averages", 1); self.unpoint(); self.play(*show(tb.cells[9][0], tb.cells[10][0]), run_time=0.2)
        self.until("zero"); self.play(*show(*[tb.cells[r][c] for r in (9, 10) for c in (1, 2)]), run_time=0.2)
        self.point(VGroup(tb.cells[9][1], tb.cells[9][2]), inputs=(tb.column(1, range(1, 9)), tb.column(2, range(1, 9))))
        n0 = at(T("average 0 in every country", 30, BAD), 4.1, -1.4)
        self.until("every"); self.play(FadeIn(n0), run_time=0.2)
        self.until("nothing"); self.point(VGroup(tb.cells[10][1], tb.cells[10][2]))
        self.hold()

        # ---- 3. variances ----
        self.unpoint()
        self.play(*self.step(3), FadeOut(s1), FadeOut(n0), run_time=0.4)
        v1 = M("V\\{u_y\\} = \\tfrac{32}{8} = 4", size=46); v2 = M("V\\{u_x\\} = \\tfrac{32}{8} = 4", size=46); v3 = M("\\text{cov}\\{u_y,u_x\\} = \\tfrac{16}{8} = 2", size=46)
        for v, y in ((v1, 1.3), (v2, 0.3), (v3, -0.7)): at(v, 4.2, y)
        col = lambda c: show(*[tb.cells[r][c] for r in range(9)])
        self.until("Square"); self.play(*col(3), run_time=0.3); self.point(tb.column(3, range(1, 9)), inputs=(tb.column(1, range(1, 9)),))
        self.until("average"); self.play(*show(tb.cells[9][3], tb.cells[10][3]), run_time=0.2); self.point(tb.cells[10][3], inputs=(tb.cells[9][3],))
        self.until("variance", 1); self.play(FadeIn(v1), run_time=0.2); self.point(v1)
        self.until("rate"); self.play(*col(4), run_time=0.3); self.point(tb.column(4, range(1, 9)), inputs=(tb.column(2, range(1, 9)),))
        self.until("Sixteen"); self.point(tb.cells[1][4])
        self.until("zeros"); self.point(tb.column(4, range(2, 5)))
        self.until("fours"); self.point(tb.column(4, range(5, 9)))
        self.until("thirty"); self.play(*show(tb.cells[9][4]), run_time=0.2); self.point(tb.cells[9][4], inputs=(tb.column(4, range(1, 9)),))
        self.until("Divide"); self.play(*show(tb.cells[10][4]), run_time=0.2); self.point(tb.cells[10][4], inputs=(tb.cells[9][4],))
        self.until("variance", 2); self.play(FadeIn(v2), run_time=0.2); self.point(v2)
        self.hold()

        # ---- 4. covariance ----
        self.unpoint()
        self.play(*self.step(4), run_time=0.4)
        self.until("Multiply"); self.play(*col(5), run_time=0.3); self.point(tb.column(5, range(1, 9)), inputs=(tb.column(1, range(1, 9)), tb.column(2, range(1, 9))))
        self.until("Eight", 1); self.point(tb.cells[1][5], inputs=(tb.cells[1][1], tb.cells[1][2]))
        self.until("zeros"); self.point(tb.column(5, range(2, 5)))
        self.until("minus"); self.point(tb.cells[5][5], inputs=(tb.cells[5][1], tb.cells[5][2]))
        self.until("fours"); self.point(tb.column(5, range(6, 9)))
        self.until("sixteen"); self.play(*show(tb.cells[9][5]), run_time=0.2); self.point(tb.cells[9][5], inputs=(tb.column(5, range(1, 9)),))
        self.until("covariance"); self.play(*show(tb.cells[10][5]), FadeIn(v3), run_time=0.2); self.point(v3, inputs=(tb.cells[10][5],))
        mt = MobjectMatrix([[M("4", size=48), M("2", size=48)], [M("2", size=48), M("4", size=48)]], v_buff=0.75, h_buff=1.1, bracket_h_buff=0.2)
        sg = VGroup(M("\\Sigma_u =", size=48), mt).arrange(RIGHT, buff=0.25); at(sg, 4.2, -2.2)
        self.until("matrix"); self.play(FadeIn(sg), run_time=0.3); self.point(sg)
        E = mt.get_entries()
        self.until("twice"); self.point(E[1], inputs=(E[2],))
        self.until("three", 3); self.point(VGroup(tb.cells[10][3], tb.cells[10][5]))
        self.hold()

        # ---- 5. where it comes from ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        q1 = at(M("u_y", "=", "e_y", "+", "\\theta\\,e_x", size=54), 0, 1.65)
        q2 = at(M("u_y^2", "=", "e_y^2", "+", "2\\theta\\,e_y e_x", "+", "\\theta^2 e_x^2", size=54), 0, 0.45)
        q3 = at(M("V\\{u_y\\}", "=", "V\\{e_y\\}", "+", "0", "+", "\\theta^2\\,V\\{e_x\\}", size=54), 0, -1.35)
        for q, a, b in ((q1, 2, 4), (q2, 2, 6), (q3, 2, 6)): q[a].set_color(ACCENT); q[b].set_color(WARM)
        q2[4].set_color(SOFT); q3[4].set_color(SOFT)
        av = at(T("average over the quarters", 26, SOFT), 0, -0.45)
        self.until("Output's", 1); self.play(FadeIn(q1[:2]), run_time=0.2); self.point(q1[0])
        self.until("output's", 2); self.play(FadeIn(q1[2]), run_time=0.2); self.point(q1[2])
        self.until("theta", 1); self.play(FadeIn(q1[3:]), run_time=0.2); self.point(q1[4])
        self.until("Square"); self.unpoint(); self.play(TransformMatchingTex(q1.copy(), q2), run_time=0.8)
        self.until("average"); self.play(FadeIn(av), run_time=0.2); self.play(FadeIn(q3[:2]), run_time=0.2)
        self.until("first"); self.play(TransformFromCopy(q2[2], q3[2]), run_time=0.4); self.point(q3[2], inputs=(q2[2],))
        self.until("last"); self.play(FadeIn(q3[5]), TransformFromCopy(q2[6], q3[6]), run_time=0.4); self.point(q3[6], inputs=(q2[6],))
        self.until("middle"); self.point(q2[4])
        self.until("zero"); self.play(FadeIn(q3[3]), TransformFromCopy(q2[4], q3[4]), run_time=0.4); self.point(q3[4], inputs=(q2[4],))
        nt = at(T("independent shocks: the products average out to 0", 28, OK), 0, -2.6)
        self.until("independent"); self.play(FadeIn(nt), run_time=0.2)
        self.hold()

        # ---- 6. three equations ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        L = [("V\\{u_y\\}", "V\\{e_y\\}", "\\theta^2\\,V\\{e_x\\}"), ("V\\{u_x\\}", "\\phi^2\\,V\\{e_y\\}", "V\\{e_x\\}"), ("\\text{cov}", "\\phi\\,V\\{e_y\\}", "\\theta\\,V\\{e_x\\}")]
        def eqs(px, py, left=None, size=50, dy=0.85):
            g = VGroup()
            for i, (l, a, b) in enumerate(L):
                q = VGroup(M(left[i] if left else l, size=size), M("=", size=size), M(a, size=size, color=ACCENT), M("+", size=size), M(b, size=size, color=WARM))
                k = size / 50
                for m, x in zip(q, (-2.7, -1.65, -0.15, 1.15, 2.55)): m.move_to([x * k, -i * dy, 0])
                g.add(q)
            return at(g, px, py)
        g6 = eqs(-1.0, 0.7)
        self.play(FadeIn(g6[0]), run_time=0.3)
        def tint(q, a, b, *mid):
            q[a].set_color(ACCENT); q[b].set_color(WARM)
            for m in mid: q[m].set_color(SOFT)
            return q
        r1 = tint(at(M("u_x", "=", "\\phi\\,e_y", "+", "e_x", size=46), -1.0, -1.5), 2, 4)
        r2 = tint(at(M("u_x^2", "=", "\\phi^2 e_y^2", "+", "2\\phi\\,e_y e_x", "+", "e_x^2", size=46), -1.0, -2.4), 2, 6, 4)
        self.until("rate's"); self.play(FadeIn(r1), run_time=0.2); self.point(r1[0])
        self.until("same"); self.unpoint(); self.play(TransformMatchingTex(r1.copy(), r2), run_time=0.7)
        self.until("Fie", 1); self.play(FadeIn(g6[1][:2]), TransformFromCopy(r2[2], g6[1][2]), run_time=0.4); self.point(g6[1][2], inputs=(r2[2],))
        self.until("plus", 1); self.play(FadeIn(g6[1][3]), TransformFromCopy(r2[6], g6[1][4]), run_time=0.4); self.point(g6[1][4], inputs=(r2[6],))
        self.until("covariance"); self.unpoint(run_time=0.15); self.play(FadeOut(r1), FadeOut(r2), FadeIn(g6[2][:2]), run_time=0.25); self.point(g6[2][0])
        p1 = at(M("u_y\\,u_x", "=", "(e_y + \\theta\\,e_x)", "(\\phi\\,e_y + e_x)", size=46), -1.0, -1.5)
        p2 = tint(at(M("=", "\\phi\\,e_y^2", "+", "e_y e_x", "+", "\\theta\\phi\\,e_x e_y", "+", "\\theta\\,e_x^2", size=46), -1.0, -2.4), 1, 7, 3, 5)
        self.until("multiply"); self.play(FadeIn(p1), run_time=0.2); self.point(p1[2:])
        self.until("products", offset=-0.5); self.unpoint(run_time=0.15); self.play(TransformFromCopy(p1[2:], p2), run_time=0.6)
        self.until("different"); self.point(p2[3:6])
        z = VGroup(*[T("→ 0", 28, SOFT).next_to(p2[i], DOWN, buff=0.22) for i in (3, 5)])
        self.until("zero"); self.play(FadeIn(z), run_time=0.2)
        self.until("fie", 2); self.play(TransformFromCopy(p2[1], g6[2][2]), run_time=0.4); self.point(g6[2][2], inputs=(p2[1],))
        self.until("plus", 2); self.play(FadeIn(g6[2][3]), TransformFromCopy(p2[7], g6[2][4]), run_time=0.4); self.point(g6[2][4], inputs=(p2[7],))
        self.until("three"); self.play(FadeOut(p1), FadeOut(p2), FadeOut(z), run_time=0.2); self.point(g6)
        sl = VGroup(T("slide 22:", 28, SOFT), M("\\Sigma_u = B\\,\\Sigma_e\\,B'", size=54, color=OK)).arrange(RIGHT, buff=0.4); at(sl, 0, -2.2)
        self.until("Slide"); self.play(FadeIn(sl), run_time=0.3); self.point(sl[1])
        nl = VGroup(*[M(s, size=50).move_to(q[0]) for s, q in zip("442", g6)])
        self.until("left", 2); self.point(VGroup(*[q[0] for q in g6]), buff=0.08)
        self.until("four", 1); self.play(*[FadeOut(q[0]) for q in g6], FadeIn(nl), run_time=0.4); self.point(nl, run_time=0.2)
        self.until("right"); self.point(VGroup(*[VGroup(q[2], q[4]) for q in g6]))
        self.hold()

        # ---- 7. pause ----
        self.unpoint()
        self.play(*self.step(7), FadeOut(sl), run_time=0.4)
        uk = VGroup(*[M(s, size=56, color=WARM) for s in ("\\phi", "\\theta", "V\\{e_y\\}", "V\\{e_x\\}")]).arrange(RIGHT, buff=0.9); at(uk, -1.0, -2.2)
        cnt = at(VGroup(T("3 equations", 32), T("4 unknowns", 32, WARM)).arrange(DOWN, buff=0.3), 5.0, -0.2)
        self.until("Fie"); self.play(FadeIn(uk[0]), run_time=0.15); self.point(uk[0], inputs=(g6[1][2],))
        self.until("Theta"); self.play(FadeIn(uk[1]), run_time=0.15); self.point(uk[1], inputs=(g6[0][4],))
        self.until("two"); self.play(FadeIn(uk[2:]), run_time=0.15); self.point(uk[2:], inputs=(g6[0][2], g6[1][4]))
        self.until("three", 1); self.play(FadeIn(cnt[0]), run_time=0.2); self.point(cnt[0])
        self.until("four", 1); self.play(FadeIn(cnt[1]), run_time=0.2); self.point(cnt[1])
        ch = at(T("none?   one?   many?", 28, SOFT), 5.0, -1.45)
        self.until("None"); self.play(FadeIn(ch), run_time=0.2)
        self.hold(-0.3)
        self.countdown(3, where=np.array([5.0, -2.7, 0]))

        # ---- 8. ten ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        qa = at(M("a + b = 10", size=72), 0, 1.4)
        ps = VGroup(*[M(s, size=54) for s in ("5 + 5", "2 + 8", "11 + (-1)", "\\dots")]).arrange(RIGHT, buff=1.1); at(ps, 0, -0.1)
        self.until("Two", 1); self.play(FadeIn(qa), run_time=0.3); self.point(qa)
        self.until("Five", 1); self.play(FadeIn(ps[0]), run_time=0.2); self.point(ps[0])
        self.until("two", 2); self.play(FadeIn(ps[1]), run_time=0.2); self.point(ps[1])
        self.until("eleven"); self.play(FadeIn(ps[2]), run_time=0.2); self.point(ps[2])
        self.until("end"); self.unpoint(); self.play(FadeIn(ps[3]), run_time=0.2)
        tl = at(M("a = 3", "\\;\\Rightarrow\\;", "b = 7", size=54, color=OK), 0, -1.9)
        self.until("tells"); self.play(FadeIn(tl), run_time=0.3); self.point(tl)
        self.hold()

        # ---- 9–11. stories ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        g9 = eqs(-3.2, 1.0, left=["4", "4", "2"], size=44, dy=0.68)
        t9 = Table([[r"\text{story}", "\\phi", "\\theta", "V\\{e_y\\}", "V\\{e_x\\}"]] + [[f"\\text{{{n}}}", f(p), f(t), f(a), f(b)] for n, p, t, a, b, _ in ST], widths=[1.5, 1.1, 1.1, 1.5, 1.5], row_h=0.66, size=42, head_size=38); at(t9, -3.2, -1.95)
        for r, s in enumerate(ST, 1):
            t9.cells[r][0].set_color(s[5])
            for c in range(5): t9.cells[r][c].set_opacity(0)
        self.play(FadeIn(g9), FadeIn(t9), run_time=0.4)
        C = t9.cells

        def work(lines):
            v = VGroup(*[M(*s, size=36) for s in lines]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
            v.align_to(np.array([0.95, 0, 0]), LEFT).set_y(-0.6); return v
        def fits(): return at(T("fits: 4, 4, 2", 32, OK), 5.6, -2.95)
        w = work([("\\phi", "=", "0"), ("4 = 0 + V\\{e_x\\}", "\\Rightarrow", "V\\{e_x\\} = 4"), ("2 = 0 + \\theta \\times 4", "\\Rightarrow", "\\theta = 0.5"), ("4 = V\\{e_y\\} + 0.25 \\times 4", "\\Rightarrow", "V\\{e_y\\} = 3")])
        self.play(*show(C[1][0]), run_time=0.2); self.point(C[1][0])
        self.until("fie"); self.play(FadeIn(w[0]), *show(C[1][1]), run_time=0.2); self.point(C[1][1], inputs=(w[0],))
        self.until("second"); self.play(FadeIn(w[1]), run_time=0.2); self.point(w[1], inputs=(g9[1],))
        self.until("four", 1); self.play(*show(C[1][4]), run_time=0.15); self.point(C[1][4], inputs=(w[1][2],))
        self.until("third"); self.play(FadeIn(w[2]), run_time=0.2); self.point(w[2], inputs=(g9[2],))
        self.until("half"); self.play(*show(C[1][2]), run_time=0.15); self.point(C[1][2], inputs=(w[2][2],))
        self.until("first"); self.play(FadeIn(w[3]), run_time=0.2); self.point(w[3], inputs=(g9[0],))
        self.until("three"); self.play(*show(C[1][3]), run_time=0.15); self.point(C[1][3], inputs=(w[3][2],))
        ff = fits(); self.until("fits"); self.play(FadeIn(ff), run_time=0.2); self.point(ff)
        self.hold()

        self.unpoint()
        self.play(*self.step(10), FadeOut(w), FadeOut(ff), run_time=0.4)
        w = work([("\\theta", "=", "0"), ("4 = V\\{e_y\\} + 0", "\\Rightarrow", "V\\{e_y\\} = 4"), ("2 = \\phi \\times 4 + 0", "\\Rightarrow", "\\phi = 0.5"), ("4 = 0.25 \\times 4 + V\\{e_x\\}", "\\Rightarrow", "V\\{e_x\\} = 3")])
        self.play(*show(C[2][0]), run_time=0.2); self.point(C[2][0])
        self.until("theta"); self.play(FadeIn(w[0]), *show(C[2][2]), run_time=0.2); self.point(C[2][2], inputs=(w[0],))
        self.until("first"); self.play(FadeIn(w[1]), run_time=0.2); self.point(w[1], inputs=(g9[0],))
        self.until("four", 1); self.play(*show(C[2][3]), run_time=0.15); self.point(C[2][3], inputs=(w[1][2],))
        self.until("third"); self.play(FadeIn(w[2]), run_time=0.2); self.point(w[2], inputs=(g9[2],))
        self.until("half"); self.play(*show(C[2][1]), run_time=0.15); self.point(C[2][1], inputs=(w[2][2],))
        self.until("second"); self.play(FadeIn(w[3]), run_time=0.2); self.point(w[3], inputs=(g9[1],))
        self.until("three"); self.play(*show(C[2][4]), run_time=0.15); self.point(C[2][4], inputs=(w[3][2],))
        ff = fits(); self.until("fits"); self.play(FadeIn(ff), run_time=0.2); self.point(ff)
        self.hold()

        self.unpoint()
        self.play(*self.step(11), FadeOut(w), FadeOut(ff), run_time=0.4)
        w = work([("1 \\times 3", "=", "3"), ("3 + (-1)^2 \\times 1", "=", "4"), ("1^2 \\times 3 + 1", "=", "4"), ("1 \\times 3 + (-1) \\times 1", "=", "2")])[1:]
        w.set_y(-0.5)
        self.play(*show(C[3][0]), run_time=0.2); self.point(C[3][0])
        self.until("Fie"); self.play(*show(C[3][1]), run_time=0.15); self.point(C[3][1])
        self.until("theta"); self.play(*show(C[3][2]), run_time=0.15); self.point(C[3][2])
        self.until("variances"); self.play(*show(C[3][3], C[3][4]), run_time=0.15); self.point(VGroup(C[3][3], C[3][4]))
        for occ, i in ((1, 0), (2, 1)):
            self.until("plus", occ, offset=-0.35); self.play(FadeIn(w[i]), run_time=0.2); self.point(w[i], inputs=(g9[i],))
        self.until("minus", 2, offset=-0.35); self.play(FadeIn(w[2]), run_time=0.2); self.point(w[2], inputs=(g9[2],))
        ff = fits(); self.until("perfect"); self.play(FadeIn(ff), run_time=0.2); self.point(ff)
        self.hold()

        # ---- 12. opposite answers ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        A = np.array([[.5, -.5], [0, .8]])
        pth = lambda th: [(np.linalg.matrix_power(A, h) @ [th, 1])[0] for h in range(7)]
        assert np.allclose(pth(.5)[:3], [.5, -.25, -.525]) and np.allclose(pth(-1)[:3], [-1, -1, -.9])
        ax = Axes(x_range=[0, 6, 1], y_range=[-1.2, 0.6, 0.2], x_length=6.6, y_length=4.1, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -2.7, -0.75); ax.x_axis.set_opacity(0)
        zero = Line(ax.c2p(0, 0), ax.c2p(6, 0), color=SOFT, stroke_width=2)
        yl = VGroup(*[T(s, 24, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.2) for v, s in ((.5, "0.5"), (0, "0"), (-.5, "−0.5"), (-1, "−1"))])
        xl = VGroup(*[T(str(t), 24, SOFT).next_to(ax.c2p(t, -1.2), DOWN, buff=0.15) for t in range(7)])
        gx = VGroup(ax, zero, yl, xl, T("quarters after the policy shock", 24, SOFT).next_to(xl, DOWN, buff=0.1), T("output, % from normal", 26, SOFT).next_to(ax, UP, buff=0.12).align_to(ax, RIGHT))
        var = self.card("the same VAR for all three", VGroup(M("y_t = 0.5\\,y_{t-1} - 0.5\\,x_{t-1}", size=36), M("x_t = 0.8\\,x_{t-1}", size=36)).arrange(DOWN, buff=0.14, aligned_edge=LEFT)); at(var, 4.3, 1.3)
        self.play(FadeIn(gx), run_time=0.4)
        self.until("VAR"); self.play(FadeIn(var), run_time=0.3); self.point(var)
        for (n, p, t, a, b, c), w_, lab, off in zip(ST, ("Ann's", "Ben's", "Carla's"), ("Ann: +0.5", "Ben: 0", "Carla: −1"), (UR, UR, DR)):
            v = pth(t); line = VMobject(color=c, stroke_width=4).set_points_as_corners([ax.c2p(h, q) for h, q in enumerate(v)])
            ds = VGroup(*[Dot(ax.c2p(h, q), radius=0.08, color=c) for h, q in enumerate(v)])
            lb = T(lab, 26, c).next_to(ds[0] if n != "Ben" else ax.c2p(0.75, 0), off, buff=0.12)
            self.until(w_); self.play(FadeIn(ds[0]), FadeIn(lb), run_time=0.2); self.point(ds[0]); self.play(Create(line), FadeIn(ds[1:]), run_time=0.8)
        md = VGroup(T("more data?", 32, WARM), M("4,\\ 4,\\ 2 \\;\\to\\; 4.00,\\ 4.00,\\ 2.00", size=36), T("more precise, but still three", 28)).arrange(DOWN, buff=0.35); at(md, 4.3, -1.5)
        self.until("data"); self.play(FadeIn(md[0]), run_time=0.2); self.point(md[0])
        self.until("precisely"); self.play(FadeIn(md[1]), run_time=0.2); self.point(md[1])
        self.until("still"); self.play(FadeIn(md[2]), run_time=0.2); self.point(md[2])
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        k = VGroup(T("known", 28, SOFT), M("4,\\ 4,\\ 2", size=60)).arrange(DOWN, buff=0.35); u = VGroup(T("unknown", 28, SOFT), M("\\phi,\\ \\theta,\\ V\\{e_y\\},\\ V\\{e_x\\}", size=60, color=WARM)).arrange(DOWN, buff=0.35)
        ku = VGroup(k, u).arrange(RIGHT, buff=1.6, aligned_edge=UP); at(ku, 0, 0.8)
        self.until("Three", 1); self.play(FadeIn(k), run_time=0.2); self.point(k[1])
        self.until("four"); self.play(FadeIn(u), run_time=0.2); self.point(u[1])
        p1 = at(T("Now you can say why a VAR alone does not find the policy shock.", 32, OK), 0, -1.4)
        self.until("Now"); self.unpoint(); self.play(FadeIn(p1), run_time=0.3)
        p2 = at(T("Next: one restriction from outside. φ = 0, or θ = 0?", 32, ACCENT), 0, -2.4)
        self.until("missing"); self.play(FadeIn(p2), run_time=0.3)
        self.hold(0.8)


class Ordering(Lesson):
    """C3 (note §4 without the general solution of 4.2, the three-variable order of 4.4 and the horizons beyond 4 and the small-share warning of 4.9; lab lesson 3 Watch screen,
    lecture 1.6 clip 3). Illustrative: Σ_u (4, 2; 2, 4); Ben θ = 0 → φ 0.5, V 4 and 3, e_x 3, −1, −1, −1, 3, −1, −1, −1; Ann φ = 0 → θ 0.5.
    Policy share of output's forecast error variance for Ben, h = 1–4: 0, 15, 32, 42 %. Sources: slides 21, 23; Walsh ch. 1 pp. 19–20;
    Mankiw ch. 18 p. 523 (lags); Hansen ch. 15 pp. 527–531."""
    TITLE = "One restriction from outside"
    REF = "1.6 c3"
    STEPS = [
        "Puzzle: the same data, one assumption each, two answers.",
        "Slide 23: set φ = 0, or set θ = 0.",
        "\"θ = 0 means policy is powerless\"? No: it is about one quarter.",
        "Ben's recipe: a regression of one surprise on the other.",
        "What the regression leaves over is the policy shock.",
        "Ann: the same regression, the other way round.",
        "In the software it is an order: who comes first?",
        "Pause: the covariance is 0 instead of 2. How far apart are they?",
        "Not at all: without common movement, the order does not matter.",
        "Which one? Compare the lags with the length of a period.",
        "Whose fault are the forecast errors? One quarter ahead.",
        "Two quarters ahead: now policy has had time to work.",
        "The answer needs an argument about time, not more data.",
    ]
    SAY = [
        "Ann and Ben have the same eight quarters of surprises. Ann says a higher rate raises output at once, by one half. Ben says nothing happens this quarter. And both fit the data perfectly. Each of them added just one assumption. So which one would you believe?",
        "Here's the mix again. Fie is the bank's answer to output in the same quarter. Theta is what policy does to output in the same quarter. Ann sets fie to zero. The bank doesn't answer in time. Ben sets theta to zero. Output doesn't react in time. Those are the two examples on slide twenty three.",
        "Does theta equals zero mean that policy is powerless? That's a common mistake. It's only about one quarter. Look at Ben's path after a policy shock of one. Output is zero, then minus one half, then minus zero point six five. The effect is there. It just starts one quarter late.",
        "So what does Ben do with the data? With theta at zero, output's surprise is output's shock. So the rate's surprise is fie times output's surprise, plus the policy shock. That's a regression line, and a leftover. The slope is the covariance, divided by the variance of output's surprise. Two divided by four. One half.",
        "Now the leftovers. In quarter one, the usual answer is half of two. One. But the rate came in four points above its forecast. So three is left, the bank's own decision. In quarter two, the usual answer is one again, but the rate's surprise is zero. So minus one is left. Do this for all eight quarters, and you have Ben's policy shocks.",
        "And Ann? She turns it around. With fie at zero, the rate's surprise is the policy shock. So she explains output's surprise with the rate's surprise. Two divided by four is again one half. But now it's theta. It's the same number, and a different story. Ben says the bank follows output. Ann says output follows the bank.",
        "In the software you don't type theta equals zero. You put the variables in an order. And the rule is this. A variable can react at once to the ones before it, and never to the ones after it. Ben puts output first, and then the rate. So the rate can answer, but output has to wait. Ann puts the rate first.",
        "Your turn. Suppose the two surprises didn't move together at all. The covariance is zero, instead of two. How far apart would Ann and Ben be then? Think for three seconds.",
        "They'd agree. Zero divided by four is zero. So Ann's theta is zero, and Ben's fie is zero, and both get the same path. What they argue about is who caused the common movement. If there isn't any, the order doesn't matter. So always try both orders.",
        "But here the covariance is two. So you need an argument about time. A central bank first has to notice the shock, and output figures come out late. But then it can decide in less than a day. That's a short inside lag. Firms plan far ahead, so policy takes about six months to reach the economy. That's a long outside lag. So within a quarter, the bank can probably answer, but output can hardly react. That speaks for Ben. Within a whole year, both can react, and neither assumption is easy to believe.",
        "Now the shocks are apart, so we can ask a new question. When a forecast of output goes wrong, whose fault is it? One quarter ahead, Ben says the variance is four. All of it comes from output's own shocks. Policy's share is zero, because he assumed that policy can't reach output yet.",
        "Now forecast two quarters ahead. The first quarter's policy shock has had time to work. Its effect is minus one half, as on Ben's path. Square it, and multiply by the variance of policy shocks, three. That's zero point seven five. Output's own shocks work the same way. A shock of one moves output by one at once. A quarter later, half of that is left, minus half of the bank's answer. Zero point two five. Square both, and multiply by the variance of output's shocks, four. That's four point two five. The total is five. So policy's share is fifteen percent. Three quarters ahead it's thirty two. Four quarters ahead, forty two. That's a variance decomposition.",
        "So, Ann or Ben? The data can't tell you. An argument about time can, and with quarterly data it speaks for Ben. Now you can open any paper with a VAR, and ask the first question. What's the order, and why? Next: what if you don't want to set anything to zero?",
    ]

    def construct(self):
        self.begin()
        UY, UX = [2] * 4 + [-2] * 4, [4, 0, 0, 0, 2, -2, -2, -2]
        EX = [b - .5 * a for a, b in zip(UY, UX)]
        assert EX == [3, -1, -1, -1, 3, -1, -1, -1] and sum(e * e for e in EX) / 8 == 3 and sum(a * e for a, e in zip(UY, EX)) == 0
        A = np.array([[.5, -.5], [0, .8]])
        pth = lambda th, n=7: [(np.linalg.matrix_power(A, h) @ [th, 1])[0] for h in range(n)]
        own = [(np.linalg.matrix_power(A, h) @ [1, .5])[0] for h in range(4)]
        P, O = np.cumsum([3 * v * v for v in pth(0, 4)]), np.cumsum([4 * v * v for v in own])
        assert np.allclose(pth(0, 3), [0, -.5, -.65]) and np.allclose([P[1], O[1]], [.75, 4.25]) and [round(100 * p / (p + o)) for p, o in zip(P, O)] == [0, 15, 32, 42]
        f = lambda v: f"{v:g}"

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        def who(n, big, small, asm, col, px):
            b = RoundedRectangle(width=5.0, height=2.6, corner_radius=0.18, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3)
            t = VGroup(T(n, 34, col), T(big, 54), T(small, 26, SOFT)).arrange(DOWN, buff=0.28).move_to(b)
            g = at(VGroup(b, t), px, 0.45)
            return g, T(asm, 28, WARM).next_to(b, DOWN, buff=1.05)
        (a, aa), (b, ba) = who("Ann", "+0.5", "output rises at once", "assumes: φ = 0", ACCENT, -3.2), who("Ben", "0", "nothing yet", "assumes: θ = 0", OK, 3.2)
        dt = at(T("the same eight quarters", 28, SOFT), 0, 2.15)
        self.until("same"); self.play(FadeIn(dt), run_time=0.3)
        self.until("higher"); self.play(FadeIn(a), run_time=0.3); self.point(a[1][1])
        self.until("Ben", 2); self.play(FadeIn(b), run_time=0.3); self.point(b[1][1])
        ft = VGroup(*[T("fits the data: yes", 28, OK).next_to(c, DOWN, buff=0.3) for c in (a, b)])
        self.until("both"); self.unpoint(); self.play(FadeIn(ft), run_time=0.3)
        self.until("assumption"); self.play(FadeIn(aa), FadeIn(ba), run_time=0.3); self.point(VGroup(aa, ba))
        self.hold()

        # ---- 2. two candidates ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        m1 = at(M("u_y", "=", "e_y", "+", "\\theta", "\\,e_x", size=58), -3.2, 1.55)
        m2 = at(M("u_x", "=", "\\phi", "\\,e_y", "+", "e_x", size=58), -3.2, 0.6); m2.align_to(m1, LEFT)
        for m, i in ((m1, 4), (m2, 2)): m[i].set_color(WARM)
        self.play(FadeIn(m1), FadeIn(m2), run_time=0.4)
        l1 = T("the bank's answer, same quarter", 26, SOFT).next_to(m2, RIGHT, buff=0.6); l2 = T("policy's effect, same quarter", 26, SOFT).next_to(m1, RIGHT, buff=0.6)
        self.until("Fie", 1); self.point(m2[2]); self.play(FadeIn(l1), run_time=0.2)
        self.until("Theta", 1); self.point(m1[4]); self.play(FadeIn(l2), run_time=0.2)
        def box(n, r, w, col, px):
            t = VGroup(VGroup(T(n, 32, col), M(r, size=52, color=WARM)).arrange(RIGHT, buff=0.5), T(w, 27)).arrange(DOWN, buff=0.3)
            bb = RoundedRectangle(width=6.0, height=1.9, corner_radius=0.15, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3); t.move_to(bb)
            return at(VGroup(bb, t), px, -1.6)
        ca, cb = box("Ann", "\\phi = 0", "the bank answers next quarter", ACCENT, -3.3), box("Ben", "\\theta = 0", "output reacts next quarter", OK, 3.3)
        self.until("Ann"); self.play(FadeIn(ca[0]), FadeIn(ca[1][0]), run_time=0.3); self.point(ca[1][0][1], inputs=(m2[2],))
        self.until("answer", 2); self.play(FadeIn(ca[1][1]), run_time=0.2)
        self.until("Ben"); self.play(FadeIn(cb[0]), FadeIn(cb[1][0]), run_time=0.3); self.point(cb[1][0][1], inputs=(m1[4],))
        self.until("react"); self.play(FadeIn(cb[1][1]), run_time=0.2)
        self.hold()

        # ---- 3. powerless? ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        def chart(y0, y1, ticks, wx=6.8, hy=4.1, n=6):
            ax = Axes(x_range=[0, n, 1], y_range=[y0, y1, 0.2], x_length=wx, y_length=hy, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -2.6, -0.7); ax.x_axis.set_opacity(0)
            z = Line(ax.c2p(0, 0), ax.c2p(n, 0), color=SOFT, stroke_width=2)
            yl = VGroup(*[T(s, 24, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.2) for v, s in ticks]); xl = VGroup(*[T(str(t), 24, SOFT).next_to(ax.c2p(t, y0), DOWN, buff=0.15) for t in range(n + 1)])
            return ax, VGroup(ax, z, yl, xl, T("quarters after the policy shock", 24, SOFT).next_to(xl, DOWN, buff=0.1), T("output, % from normal", 26, SOFT).next_to(ax, UP, buff=0.12).align_to(ax, RIGHT))
        def path(ax, v, c, dash=False):
            ln = VMobject(color=c, stroke_width=4).set_points_as_corners([ax.c2p(h, q) for h, q in enumerate(v)])
            return (DashedVMobject(ln, num_dashes=40) if dash else ln), VGroup(*[Dot(ax.c2p(h, q), radius=0.08, color=c) for h, q in enumerate(v)])
        cl = at(T("θ = 0: \"policy is powerless\"", 32, BAD), 0, 1.0)
        self.until("theta"); self.play(FadeIn(cl), run_time=0.2)
        ax, gx = chart(-1.0, 0.4, ((0, "0"), (-.5, "−0.5"), (-1, "−1")))
        self.until("mistake"); self.point(cl, color=BAD)
        self.until("Look"); self.unpoint(run_time=0.15); self.play(FadeOut(cl), FadeIn(gx), run_time=0.3)
        ln, ds = path(ax, pth(0), OK)
        vr = self.card("the VAR", VGroup(M("y_t = 0.5\\,y_{t-1} - 0.5\\,x_{t-1}", size=36), M("x_t = 0.8\\,x_{t-1}", size=36)).arrange(DOWN, buff=0.14, aligned_edge=LEFT)); at(vr, 4.4, 1.3)
        cc = VGroup(M("0", size=36), M("0.5 \\times 0 - 0.5 \\times 1 = -0.5", size=34), M("0.5 \\times (-0.5) - 0.5 \\times 0.8 = -0.65", size=34)).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        cc = VGroup(*[VGroup(T(f"quarter {i}", 24, SOFT), c).arrange(DOWN, buff=0.12, aligned_edge=LEFT) for i, c in enumerate(cc)]).arrange(DOWN, buff=0.3, aligned_edge=LEFT); at(cc, 4.15, -1.35)
        self.play(FadeIn(vr), run_time=0.2)
        for w_, oc, i in (("zero", 2, 0), ("half", 1, 1), ("six", 1, 2)):
            self.until(w_, oc, offset=-0.2); self.play(FadeIn(ds[i]), FadeIn(cc[i]), run_time=0.2); self.point(ds[i], inputs=(cc[i][1],), run_time=0.25)
        self.until("effect"); self.unpoint(run_time=0.15); self.play(Create(ln), FadeIn(ds[3:]), run_time=0.8)
        lt = BraceBetweenPoints(ax.c2p(0, 0.05), ax.c2p(1, 0.05), UP, color=WARM)
        self.until("late", offset=-0.9); self.play(FadeIn(lt), FadeIn(T("one quarter", 24, WARM).next_to(lt, UP, buff=0.08).align_to(ax.c2p(0, 0), LEFT).shift(RIGHT * 0.14)), run_time=0.3)
        self.hold()

        # ---- 4. Ben's regression ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        kn = self.card("from the data (clip 2)", VGroup(M("V\\{u_y\\} = 4", size=38), M("V\\{u_x\\} = 4", size=38), M("\\text{cov} = 2", size=38)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)); at(kn, 5.1, 0.9)
        q1 = at(M("u_y", "=", "e_y", "+", "\\theta\\,e_x", size=52), -2.2, 1.5); q2 = M("u_x", "=", "\\phi\\,", "e_y", "+", "e_x", size=52); at(q2, -2.2, 0.6).align_to(q1, LEFT)
        self.play(FadeIn(q1), FadeIn(q2), FadeIn(kn), run_time=0.4)
        q1b = M("u_y", "=", "e_y", size=52).align_to(q1, LEFT).set_y(q1.get_y()); q2b = M("u_x", "=", "\\phi\\,", "u_y", "+", "e_x", size=52).align_to(q2, LEFT).set_y(q2.get_y()); q2b[2].set_color(WARM); q2b[5].set_color(OK)
        self.until("theta"); self.point(q1[4])
        self.until("shock", 1, offset=-0.9); self.unpoint(run_time=0.15); self.play(TransformMatchingTex(q1, q1b), run_time=0.5); self.point(q1b)
        self.until("rate's"); self.unpoint(run_time=0.15); self.play(TransformMatchingTex(q2, q2b), run_time=0.6); self.point(q2b[0], inputs=(q1b,))
        self.until("fie"); self.point(q2b[2:4]); self.until("policy"); self.point(q2b[5])
        b1 = T("the line", 26, WARM).next_to(q2b[2:4], DOWN, buff=0.35); b2 = T("leftover", 26, OK).next_to(q2b[5], DOWN, buff=0.35).shift(RIGHT * 0.35)
        self.until("regression"); self.play(FadeIn(b1), run_time=0.2); self.point(q2b[2:4]); self.until("leftover"); self.play(FadeIn(b2), run_time=0.2); self.point(q2b[5])
        sl = at(M("\\phi", "=", "\\frac{\\text{cov}}{V\\{u_y\\}}", "=", "\\frac{2}{4}", "=", "0.5", size=56), -1.6, -1.8); sl[0].set_color(WARM); sl[6].set_color(WARM)
        self.until("slope"); self.play(FadeIn(sl[0]), run_time=0.2); self.point(sl[0])
        self.until("covariance"); self.play(FadeIn(sl[1:3]), run_time=0.2); self.point(sl[2], inputs=(kn[1][1][2], kn[1][1][0]))
        self.until("Two"); self.play(FadeIn(sl[3:5]), run_time=0.2); self.point(sl[4], inputs=(kn[1][1][2], kn[1][1][0]))
        self.until("half"); self.play(FadeIn(sl[5:]), run_time=0.2); self.point(sl[6], inputs=(sl[4],))
        self.hold()

        # ---- 5. leftovers ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        rows = [[r"\text{quarter}", "u_y", "u_x", "0.5\\,u_y", "e_x"]] + [[str(i + 1), f(a_), f(b_), f(.5 * a_), f(e)] for i, (a_, b_, e) in enumerate(zip(UY, UX, EX))]
        tb = Table(rows, widths=[1.6, 1.2, 1.2, 1.5, 1.4], row_h=0.53, size=38, head_size=34); at(tb, -2.6, -0.75)
        for r in range(9): tb.cells[r][3].set_opacity(0); tb.cells[r][4].set_opacity(0).set_color(OK)
        rl = VGroup(M("e_x = u_x - 0.5\\,u_y", size=46), T("policy shock =", 26, SOFT), T("surprise − usual answer", 26, SOFT)).arrange(DOWN, buff=0.2); at(rl, 4.2, 1.1)
        self.play(FadeIn(tb), FadeIn(rl), run_time=0.4)
        C = tb.cells
        self.until("leftovers"); self.point(rl[0])
        self.until("usual", 1); self.play(*show(C[0][3], C[1][3]), run_time=0.2); self.point(C[1][3], inputs=(C[1][1],))
        self.until("four"); self.point(C[1][2])
        self.until("three"); w1 = at(M("4 - 1 = 3", size=48, color=OK), 4.2, -0.4); self.play(*show(C[0][4], C[1][4]), FadeIn(w1), run_time=0.2); self.point(C[1][4], inputs=(C[1][2], C[1][3]))
        self.until("usual", 2); self.play(*show(C[2][3]), run_time=0.2); self.point(C[2][3], inputs=(C[2][1],))
        self.until("zero"); self.point(C[2][2])
        self.until("minus"); w2 = at(M("0 - 1 = -1", size=48, color=OK), 4.2, -1.3); self.play(*show(C[2][4]), FadeIn(w2), run_time=0.2); self.point(C[2][4], inputs=(C[2][2], C[2][3]))
        self.until("Do"); self.unpoint(run_time=0.15); self.play(LaggedStart(*[AnimationGroup(*show(C[r][3], C[r][4])) for r in range(3, 9)], lag_ratio=0.25), run_time=1.3)
        self.until("Ben's"); self.point(tb.column(4, range(1, 9)))
        self.hold()

        # ---- 6. Ann ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        def side(n, col, rst, eq, slp, say, px):
            v = VGroup(T(n, 34, col), M(rst, size=46, color=WARM), M(*eq, size=50), M(*slp, size=48), T(say, 28, col)).arrange(DOWN, buff=0.42)
            return at(v, px, -0.75)
        sb = side("Ben", OK, "\\theta = 0", ("u_x", "=", "\\phi\\,u_y", "+", "e_x"), ("\\phi", "=", "\\tfrac{2}{4}", "=", "0.5"), "the bank follows output", -3.4)
        sa = side("Ann", ACCENT, "\\phi = 0", ("u_y", "=", "\\theta\\,u_x", "+", "e_y"), ("\\theta", "=", "\\tfrac{2}{4}", "=", "0.5"), "output follows the bank", 3.4)
        dv = Line([0, 1.8, 0], [0, -3.2, 0], color=SOFT, stroke_width=2); fr = at(T("cov = 2, both variances 4", 26, SOFT), 0, 2.05)
        self.play(FadeIn(sb[:4]), FadeIn(dv), FadeIn(sa[0]), FadeIn(fr), run_time=0.4)
        self.until("fie"); self.play(FadeIn(sa[1]), run_time=0.2); self.point(sa[1])
        nt = M("u_x = e_x", size=40, color=SOFT).next_to(sa[1], RIGHT, buff=0.6)
        self.until("policy"); self.play(FadeIn(nt), run_time=0.2); self.point(nt)
        self.until("explains"); self.play(FadeIn(sa[2]), run_time=0.2); self.point(sa[2])
        self.until("Two"); self.play(FadeIn(sa[3][:3]), run_time=0.2); self.point(sa[3][2], inputs=(fr,))
        self.until("half"); self.play(FadeIn(sa[3][3:]), run_time=0.2); self.point(sa[3][4], inputs=(sa[3][2],))
        self.until("theta"); self.point(sa[3][0])
        self.until("same"); self.point(sa[3][4], inputs=(sb[3][4],))
        self.until("Ben"); self.play(FadeIn(sb[4]), run_time=0.2); self.point(sb[4])
        self.until("Ann", 2); self.play(FadeIn(sa[4]), run_time=0.2); self.point(sa[4])
        self.hold()

        # ---- 7. ordering ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        ru = VGroup(T("Rule: within the quarter, a variable can react to the ones before it,", 28), T("never to the ones after it.", 28)).arrange(DOWN, buff=0.15); at(ru, 0, 1.55)
        def pill(s, col): t = T(s, 32); r = RoundedRectangle(width=2.3, height=0.95, corner_radius=0.2, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3); t.move_to(r); return VGroup(r, t)
        def line(n, col, s1, s2, y, rst):
            p1, p2 = at(pill(s1, col), -1.7, y), at(pill(s2, col), 2.4, y)
            fw = Arrow(p1.get_right() + UP * 0.22, p2.get_left() + UP * 0.22, buff=0.1, color=OK, stroke_width=5); bw = Arrow(p2.get_left() + DOWN * 0.24, p1.get_right() + DOWN * 0.24, buff=0.1, color=BAD, stroke_width=5)
            x = Cross(stroke_color=BAD, stroke_width=6).scale(0.17).move_to(bw)
            nm = at(T(n, 34, col), -5.2, y); o = VGroup(T("1st", 24, SOFT).next_to(p1, UP, buff=0.1), T("2nd", 24, SOFT).next_to(p2, UP, buff=0.1)); rs = at(M(rst, size=48, color=WARM), 5.2, y)
            return nm, VGroup(p1, o[0]), VGroup(p2, o[1]), fw, VGroup(bw, x), rs
        B_, A_ = line("Ben", OK, "output", "rate", -0.5, "\\theta = 0"), line("Ann", ACCENT, "rate", "output", -2.35, "\\phi = 0")
        tz = at(M("\\theta = 0", size=60, color=WARM), 0, 0.0); tx = Cross(tz, stroke_color=BAD, stroke_width=5)
        self.until("type"); self.play(FadeIn(tz), run_time=0.2); self.until("zero"); self.play(Create(tx), run_time=0.3)
        self.until("order"); self.play(FadeOut(tz), FadeOut(tx), run_time=0.15); oo = at(T("a list: 1st, 2nd, …", 30, SOFT), 0, 0.0); self.play(FadeIn(oo), run_time=0.2)
        self.until("rule"); self.play(FadeOut(oo), run_time=0.15); self.until("A", 1); self.play(FadeIn(ru), run_time=0.3); self.point(ru[0]); self.until("never"); self.point(ru[1])
        self.until("Ben"); self.unpoint(run_time=0.15); self.play(FadeIn(B_[0]), FadeIn(B_[1]), run_time=0.2); self.point(B_[1][0])
        self.until("then"); self.play(FadeIn(B_[2]), run_time=0.2); self.point(B_[2][0])
        self.until("answer"); self.play(GrowArrow(B_[3]), run_time=0.3); self.point(B_[3])
        self.until("wait", offset=-0.5); self.play(FadeIn(B_[4]), FadeIn(B_[5]), run_time=0.3); self.point(B_[4], inputs=(B_[5],))
        self.until("Ann"); self.play(*[FadeIn(m) for m in A_], run_time=0.4); self.point(A_[1][0], buff=0.05, inputs=(A_[5],))
        self.hold()

        # ---- 8. pause ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        cv = at(M("\\text{cov}", "=", "2", size=76), 0, 1.0); c0 = at(M("\\text{cov}", "=", "0", size=76), 0, 1.0); c0[2].set_color(WARM)
        th = VGroup(M("\\text{Ann: } \\theta = \\text{cov}/4", size=48, color=ACCENT), M("\\text{Ben: } \\phi = \\text{cov}/4", size=48, color=OK)).arrange(RIGHT, buff=1.5); at(th, 0, -0.6)
        self.play(FadeIn(cv), FadeIn(th), run_time=0.3)
        self.until("zero"); self.play(ReplacementTransform(cv, c0), run_time=0.4); self.point(c0[2])
        self.until("apart"); self.point(th)
        self.hold(-0.3)
        self.countdown(3, where=np.array([0, -2.3, 0]))

        # ---- 9. agree ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        ax, gx = chart(-1.0, 0.6, ((.5, "0.5"), (0, "0"), (-.5, "−0.5"), (-1, "−1")))
        la, da = path(ax, pth(.5), ACCENT); lb, db = path(ax, pth(0), OK)
        na = T("Ann, cov = 2", 24, ACCENT).next_to(da[0], UR, buff=0.1); nb = T("Ben", 26, OK).next_to(db[1], DL, buff=0.08)
        self.play(FadeIn(gx), FadeIn(la), FadeIn(da), FadeIn(na), FadeIn(lb), FadeIn(db), FadeIn(nb), run_time=0.4)
        z = VGroup(M("\\tfrac{0}{4} = 0", size=48), M("\\text{Ann: } \\theta = 0", size=46, color=ACCENT), M("\\text{Ben: } \\phi = 0", size=46, color=OK)).arrange(DOWN, buff=0.4, aligned_edge=LEFT); at(z, 4.4, 0.9)
        self.until("Zero"); self.play(FadeIn(z[0]), run_time=0.2); self.point(z[0])
        self.until("theta"); self.play(FadeIn(z[1]), run_time=0.2); self.point(z[1]); self.until("fie"); self.play(FadeIn(z[2]), run_time=0.2); self.point(z[2])
        la2, da2 = path(ax, pth(0), ACCENT); bo = T("Ann and Ben, cov = 0", 26, WARM).next_to(ax.c2p(1.2, 0), UR, buff=0.12)
        self.until("path", offset=-0.8); self.unpoint(run_time=0.15); self.play(FadeOut(na), FadeOut(nb), Transform(la, la2), Transform(da, da2), run_time=0.7); self.play(FadeIn(bo), run_time=0.2)
        t1 = at(VGroup(T("no common movement:", 28), T("nothing to argue about", 28)).arrange(DOWN, buff=0.12), 4.4, -1.1); t2 = at(T("always try both orders", 30, OK), 4.4, -2.3)
        self.until("common"); self.play(FadeIn(t1), run_time=0.2); self.point(t1)
        self.until("always"); self.play(FadeIn(t2), run_time=0.2); self.point(t2)
        self.hold()

        # ---- 10. time ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        X = lambda m: -5.0 + m * 10 / 12
        tl = Line([X(0), 0, 0], [X(12) + 0.4, 0, 0], color=INK, stroke_width=4); tk = VGroup(*[VGroup(Line([X(m), -0.1, 0], [X(m), 0.1, 0], color=INK, stroke_width=3), T(str(m), 24, SOFT).move_to([X(m), -0.36, 0])) for m in (0, 3, 6, 9, 12)])
        tm = T("months after the event", 24, SOFT).move_to([X(10.4), -0.8, 0])
        self.play(FadeIn(tl), FadeIn(tk), FadeIn(tm), run_time=0.4)
        ii = VGroup(Dot([X(0.06), 0.55, 0], radius=0.11, color=ACCENT), T("inside lag: notice the shock, then decide in less than a day", 26, ACCENT)); ii[1].next_to(ii[0], RIGHT, buff=0.2)
        ob = Rectangle(width=X(6) - X(0), height=0.26, stroke_width=0, fill_color=OK, fill_opacity=0.9).move_to([(X(0) + X(6)) / 2, 1.2, 0]); ot = T("outside lag: policy reaches output after about 6 months", 26, OK).next_to(ob, UP, buff=0.12).align_to(ob, LEFT)
        self.until("bank"); self.play(FadeIn(ii), run_time=0.3); self.point(ii[0]); self.until("inside"); self.point(ii[1])
        self.until("six"); self.play(GrowFromEdge(ob, LEFT), run_time=0.6); self.point(ob); self.until("outside"); self.play(FadeIn(ot), run_time=0.2); self.point(ot)
        def per(w_, x1, y, l1, l2, c2):
            br = BraceBetweenPoints([X(0), y, 0], [X(x1), y, 0], DOWN, color=WARM); t0 = T(w_, 27, WARM); a1, a2 = T(l1, 26, INK), T(l2, 26, c2)
            return br, VGroup(t0, a1, a2)
        bq, tq = per("within a quarter", 3, -1.0, "bank answers: probably, so φ = 0 is doubtful", "output reacts: hardly, so θ = 0 is arguable", OK)
        by, ty = per("within a year", 12, -2.2, "both can react: neither φ = 0 nor θ = 0 is easy to believe", "", BAD)
        tq.arrange(DOWN, buff=0.13, aligned_edge=LEFT).next_to(bq, RIGHT, buff=0.35).set_y(-1.55); 
        yy = VGroup(ty[0], ty[1]).arrange(RIGHT, buff=0.35); at(yy, 0, -3.05)
        self.until("quarter"); self.play(FadeOut(tm), FadeIn(bq), FadeIn(tq[0]), run_time=0.3)
        self.until("answer"); self.play(FadeIn(tq[1]), run_time=0.2); self.point(tq[1]); self.until("hardly"); self.play(FadeIn(tq[2]), run_time=0.2); self.point(tq[2])
        self.until("year"); self.unpoint(run_time=0.15); self.play(FadeIn(by), FadeIn(yy[0]), run_time=0.3); self.until("neither"); self.play(FadeIn(yy[1]), run_time=0.2); self.point(yy[1])
        self.hold()

        # ---- 11. forecast errors ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        Y0, U = -2.75, 0.5
        def bar(px, o, p, lab, w_=1.25):
            bo_ = Rectangle(width=w_, height=o * U, stroke_width=0, fill_color=ACCENT, fill_opacity=0.9).move_to([px, Y0 + o * U / 2, 0])
            bp = Rectangle(width=w_, height=max(p * U, 0.001), stroke_width=0, fill_color=WARM, fill_opacity=0.95).move_to([px, Y0 + o * U + p * U / 2, 0])
            return VGroup(bo_, bp, T(lab, 24, SOFT).move_to([px, Y0 - 0.3, 0]))
        base = Line([-6.6, Y0, 0], [0.2, Y0, 0], color=SOFT, stroke_width=2); hd = at(T("variance of the forecast error of output (Ben)", 26, SOFT), -3.2, 1.85)
        xs = [-5.6, -4.0, -2.4, -0.8]; B1 = bar(xs[0], 4, 0, "1 ahead")
        lg = VGroup(VGroup(Square(0.25, stroke_width=0, fill_color=WARM, fill_opacity=1), T("policy shocks", 26)).arrange(RIGHT, buff=0.2), VGroup(Square(0.25, stroke_width=0, fill_color=ACCENT, fill_opacity=1), T("output's own shocks", 26)).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.2, aligned_edge=LEFT); at(lg, 3.6, 1.8)
        self.until("forecast"); self.play(FadeIn(base), FadeIn(hd), FadeIn(lg), run_time=0.3)
        e1 = at(M("V\\{u_y\\}", "=", "V\\{e_y\\}", "+", "\\theta^2\\,V\\{e_x\\}", size=44), 3.6, 0.2); e2 = at(M("4", "=", "4", "+", "0 \\times 3", size=44), 3.6, -0.65)
        for e in (e1, e2): e[2].set_color(ACCENT); e[4].set_color(WARM)
        for i in range(5): e2[i].set_x(e1[i].get_x())
        self.until("One"); self.play(GrowFromEdge(B1[0], DOWN), FadeIn(B1[2]), FadeIn(e1), run_time=0.5)
        self.until("four"); self.play(FadeIn(e2[:2]), run_time=0.2); self.point(e2[0], inputs=(e1[0],))
        self.until("output's"); self.play(FadeIn(e2[2]), run_time=0.2); self.point(e2[2], inputs=(e1[2], B1[0]))
        s1 = T("0%", 30, WARM).next_to(B1[0], UP, buff=0.12)
        self.until("Policy's"); self.play(FadeIn(e2[3:]), FadeIn(s1), run_time=0.2); self.point(s1, inputs=(e2[4],))
        ot = at(T("Ben assumed θ = 0", 28, OK), 3.6, -1.6); self.until("assumed"); self.play(FadeIn(ot), run_time=0.2); self.point(ot)
        self.hold()

        # ---- 12. two ahead ----
        self.unpoint()
        def kl(c, t, v): return VGroup(Square(0.25, stroke_width=0, fill_color=c, fill_opacity=1), T(t, 26), M(v, size=34, color=c)).arrange(RIGHT, buff=0.2)
        ky, kx = kl(ACCENT, "output's own shocks:", "V\\{e_y\\} = 4"), kl(WARM, "policy shocks:", "V\\{e_x\\} = 3")
        kr = VGroup(M("\\phi = 0.5", size=34), M("y_t = 0.5\\,y_{t-1} - 0.5\\,x_{t-1}", size=34)).arrange(RIGHT, buff=0.7)
        kb = self.card("from before (Ben)", VGroup(kx, ky, kr).arrange(DOWN, buff=0.13, aligned_edge=LEFT)); at(kb, 3.75, 1.38)
        self.play(*self.step(12), FadeOut(e1), FadeOut(e2), FadeOut(ot), FadeOut(lg), FadeIn(kb), run_time=0.4)
        rt = Table([[r"\text{response of output}", "0", "1"], [r"\text{to a policy shock}", "0", "-0.5"], [r"\text{to an output shock}", "1", "0.25"]], widths=[3.5, 0.9, 1.1], row_h=0.44, size=32, head_size=28); at(rt, 3.7, -0.85); rh = T("quarters later", 22, SOFT).next_to(VGroup(rt.cells[0][1], rt.cells[0][2]), UP, buff=0.1)
        for c in rt.cells[2]: c.set_opacity(0)
        self.play(FadeIn(rt), FadeIn(rh), run_time=0.3)
        p = VGroup(M("(0^2 + 0.5^2) \\times 3", "=", "0.75", size=38, color=WARM), M("(1^2 + 0.25^2) \\times 4", "=", "4.25", size=38, color=ACCENT), M("0.75 + 4.25", "=", "5", size=38), M("0.75 / 5", "=", "15\\%", size=38, color=WARM))
        for i, q in enumerate(p): q.shift(np.array([4.0, -1.82 - 0.5 * i, 0]) - q[1].get_center())
        B2, B3, B4 = bar(xs[1], O[1], P[1], "2"), bar(xs[2], O[2], P[2], "3"), bar(xs[3], O[3], P[3], "4")
        self.until("minus"); self.point(rt.cells[1][2])
        self.until("Square"); self.play(FadeIn(p[0][0]), run_time=0.2); self.point(p[0][0], buff=0.06, inputs=(rt.cells[1][1], rt.cells[1][2]))
        self.until("three"); self.point(kx[2], buff=0.06)
        self.until("seven", offset=-0.4); self.play(FadeIn(p[0][1:]), run_time=0.2); self.point(p[0][2], buff=0.06, inputs=(p[0][0], kx[2]))
        self.until("Output's"); self.play(*show(rt.cells[2][0]), run_time=0.2); self.point(rt.cells[2][0], buff=0.06)
        self.until("once"); self.play(*show(rt.cells[2][1]), run_time=0.2); self.point(rt.cells[2][1], buff=0.06)
        w = M("0.5 \\times 1", "-", "0.5 \\times 0.5", "=", "0.25", size=38); w.shift(np.array([4.0, -2.45, 0]) - w.get_center())
        self.until("half", 2); self.play(FadeIn(w[0]), run_time=0.2); self.point(w[0], buff=0.06, inputs=(rt.cells[2][1], kr[1]))
        self.until("half", 3); self.play(FadeIn(w[1:3]), run_time=0.2); self.point(w[2], buff=0.06, inputs=(kr[0], kr[1]))
        self.until("Zero", 2); self.play(FadeIn(w[3:]), *show(rt.cells[2][2]), run_time=0.2); self.point(rt.cells[2][2], buff=0.06, inputs=(w[0], w[2]))
        self.until("both"); self.play(FadeOut(w), FadeIn(p[1][0]), run_time=0.2); self.point(p[1][0], buff=0.06, inputs=(rt.cells[2][1], rt.cells[2][2]))
        self.until("four"); self.point(ky[2], buff=0.06)
        self.until("four", 2); self.play(FadeIn(p[1][1:]), GrowFromEdge(B2[0], DOWN), FadeIn(B2[2]), run_time=0.3); self.point(p[1][2], buff=0.06, inputs=(p[1][0], ky[2]))
        self.until("total"); self.play(FadeIn(p[2]), FadeIn(B2[1]), run_time=0.2); self.point(p[2][2], buff=0.06, inputs=(p[0][2], p[1][2]))
        ss = [T(s, 30, WARM).next_to(b_[1], UP, buff=0.12) for s, b_ in (("15%", B2), ("32%", B3), ("42%", B4))]
        self.until("fifteen", offset=-0.5); self.play(FadeIn(p[3]), FadeIn(ss[0]), run_time=0.2); self.point(ss[0], inputs=(p[3], B2[1]))
        self.until("thirty"); self.play(FadeIn(B3), FadeIn(ss[1]), run_time=0.2); self.point(ss[1], inputs=(B3[1],))
        self.until("forty"); self.play(FadeIn(B4), FadeIn(ss[2]), run_time=0.2); self.point(ss[2], inputs=(B4[1],))
        self.until("variance", 3); self.point(VGroup(B1, B2, B3, B4, s1, *ss), run_time=0.3)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        r = VGroup(M("\\text{Ann: } \\phi = 0", size=56, color=ACCENT), M("\\text{Ben: } \\theta = 0", size=56, color=OK)).arrange(RIGHT, buff=2.2); at(r, 0, 1.0)
        self.play(FadeIn(r), run_time=0.3)
        tt = T("quarterly data: the bank is fast, output is slow", 28).next_to(r, DOWN, buff=0.45)
        self.until("time", offset=-0.5); self.play(FadeIn(tt), run_time=0.2); self.until("Ben", 2); self.point(r[1])
        p1 = at(T("Now you can ask of any VAR: what is the order, and why?", 32, OK), 0, -1.4); self.until("Now"); self.unpoint(); self.play(FadeIn(p1), run_time=0.3)
        p2 = at(T("Next: nothing set to zero, only signs.", 32, ACCENT), 0, -2.4); self.until("Next"); self.play(FadeIn(p2), run_time=0.3)
        self.hold(0.8)


class SignsBayes(Lesson):
    """C4 (note §5.1, 5.3–5.7, 5.9; lab lesson 4 Watch screen, lecture 1.6 clip 4). Illustrative: Σ_u (4, 2; 2, 4); stories φ 0, .25, .5, .75, 1 →
    θ .5, .29, 0, −.4, −1; next quarter .5θ − .5. 100 quarters: A 20, B 35, both 15. β: prior N(1, .5), estimate .6 (variance .5) → N(.8, .25);
    variance .125 → N(.68, .1). Sources: slide 25; Walsh ch. 1 p. 19 (Uhlig 2005)."""
    TITLE = "Only signs, only beliefs"
    REF = "1.6 c4"
    STEPS = [
        "Puzzle: you only know a direction. How far does that get you?",
        "Propose: five stories that all fit the data exactly.",
        "Check the sign: keep θ ≤ 0, throw the rest away.",
        "What is left is a range, not a number.",
        "\"We find that output does not rise\"? No: that was assumed.",
        "Uhlig (2005): signs on the other variables, output left free.",
        "The other way: start from a belief, and let the data update it.",
        "Bayes' theorem: count only the quarters in which output fell.",
        "The same for a coefficient: a prior bell and a data bell.",
        "Pause: both are equally sure. Where does the new belief sit?",
        "In the middle: each side counts by its precision.",
        "Better data pull the belief towards the estimate.",
        "But where the data are silent, the prior is the answer.",
    ]
    SAY = [
        "Ann set one effect to exactly zero. Ben set another one to exactly zero. That's a lot to claim. Suppose you only want to say this. A higher rate doesn't raise output at once. Theta is zero or negative. That's a direction, not a number. How far does it get you?",
        "First, propose some stories. Here are five. Each picks a value for fie, the bank's answer in the same quarter. Then the data tell us which theta goes with it. You know Ann, Ben and Carla from before, and two more stand in between. All five fit the data exactly. The last column shows output one quarter after a policy shock of one. It comes from the VAR you know. Half of output the quarter before, minus half of the rate the quarter before. So half of theta, minus one half.",
        "Now check the sign. Ann says plus one half. That's positive, so she's out. The next one is positive too. Out. Ben says zero. That's allowed. And the last two are negative. So three stories stay. That's a sign restriction. You keep what goes in the right direction.",
        "So what do you report? Let the same VAR carry each story forward. You get not one line, but a band. At once, output changes by something between zero and minus one. One quarter later, it's down by one half to one. More data won't make this band narrower. All three stories fit exactly.",
        "Now be careful. Can you announce that a higher rate doesn't raise output? No. You assumed it. You threw away every story that said otherwise. So the data had no chance to disagree.",
        "Harald Uhlig found a way out. Put the signs on the other variables. After a tightening, the interest rate doesn't fall. Prices don't rise. And nonborrowed reserves, the reserves that banks haven't borrowed from the central bank, don't rise either. But output is left free, because output is the question. And his answer? The effect on output was ambiguous. It could go either way.",
        "Slide twenty five has a second idea. Start from a belief. Take one hundred quarters. In twenty of them, the bank tightened by its own decision. Call that ay. So before you look at output, you believe in a tightening with probability zero point two. That's called the prior.",
        "Now you see that output fell. Call that bee. That happened in thirty five quarters. Only these still count. In fifteen of them, the bank had tightened. So fifteen divided by thirty five. Zero point four three. That's the probability of ay given bee. The bar means given. And the general rule is Bayes' theorem. The probability of ay and bee together, divided by the probability of bee. The new belief is called the posterior.",
        "The same works for a coefficient. Slide twenty five takes beta, the weight on expected inflation. The prior is a bell around one, with variance one half. Then the data come in. Least squares says zero point six, also with variance one half.",
        "Your turn. The prior says one. The data say zero point six. And both are equally sure. Where will the posterior sit? Think for three seconds.",
        "In the middle. Zero point eight. Here's the rule. Precision is one divided by the variance. Two for the prior, and two for the data. The posterior mean is the average, weighted by these precisions. Two times one, plus two times zero point six, divided by four. And the precisions add up to four. So the variance is one quarter. The new bell is narrower than both.",
        "Now suppose the data get better. Same estimate, but its variance is only one eighth. So its precision is eight. The posterior moves to zero point six eight. Much closer to the data. With enough data, the prior hardly matters.",
        "With one big exception. Take Ann, Ben and Carla again. All three fit the data equally well. So the data favor nobody, and your belief stays exactly where it was. That's why every VAR needs something from outside. A zero, a sign, or a belief. Now you can say how much each of them claims, and what it buys. Next: what do VARs find about monetary policy?",
    ]

    def construct(self):
        self.begin()
        PH = [0, .25, .5, .75, 1]; TH = [(2 - 4 * p) / (4 - 2 * p) for p in PH]; NX = [.5 * t - .5 for t in TH]
        assert np.allclose(TH, [.5, 2 / 7, 0, -.4, -1]) and np.allclose(NX, [-.25, -.357, -.5, -.7, -1], atol=1e-3)
        post = lambda m0, v0, b, v1: ((m0 / v0 + b / v1) / (1 / v0 + 1 / v1), 1 / (1 / v0 + 1 / v1))
        assert np.allclose(post(1, .5, .6, .5), (.8, .25)) and np.allclose(post(1, .5, .6, .125), (.68, .1)) and round(15 / 35, 2) == .43
        A = np.array([[.5, -.5], [0, .8]])
        pth = lambda th, n=7: [(np.linalg.matrix_power(A, h) @ [th, 1])[0] for h in range(n)]

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        def who(n, r, col, px):
            b = RoundedRectangle(width=4.4, height=1.9, corner_radius=0.18, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3)
            return at(VGroup(b, VGroup(T(n, 32, col), M(r, size=60)).arrange(DOWN, buff=0.28).move_to(b)), px, 0.9)
        a, b = who("Ann", "\\phi = 0", ACCENT, -3.2), who("Ben", "\\theta = 0", OK, 3.2)
        self.until("Ann"); self.play(FadeIn(a), run_time=0.3); self.point(a[1][1])
        self.until("Ben"); self.play(FadeIn(b), run_time=0.3); self.point(b[1][1])
        y = VGroup(T("you", 32, WARM), M("\\theta \\le 0", size=72, color=WARM)).arrange(RIGHT, buff=0.7); at(y, 0, -1.3)
        w = T("a higher rate does not raise output at once", 28, SOFT).next_to(y, DOWN, buff=0.35)
        self.until("higher", offset=-0.2); self.unpoint(run_time=0.15); self.play(FadeIn(y[0]), FadeIn(w), run_time=0.3)
        self.until("Theta"); self.play(FadeIn(y[1]), run_time=0.3); self.point(y[1])
        self.hold()

        # ---- 2. five stories ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        g = lambda v: f"{v:.2f}".rstrip("0").rstrip(".") if abs(v) > 1e-9 else "0"
        rows = [["", "\\phi", "\\theta", "\\text{output, next quarter}"]] + [["", g(p), g(t), g(n)] for p, t, n in zip(PH, TH, NX)]
        tb = Table(rows, widths=[1.4, 1.3, 1.4, 3.6], row_h=0.68, size=42, head_size=34); at(tb, -2.75, -0.75)
        C = tb.cells
        nm = VGroup(*[T(s, 30, c).move_to([C[r][0].get_x(), C[r][1].get_y(), 0]) for s, r, c in (("Ann", 1, ACCENT), ("Ben", 3, OK), ("Carla", 5, WARM))])
        for r in range(6):
            for c in (2, 3): C[r][c].set_opacity(0)
        rec = self.card("theta that fits (clip 2's data)", M("\\theta = \\frac{2 - 4\\phi}{4 - 2\\phi}", size=46)); at(rec, 4.1, 1.15)
        self.until("five", offset=-0.2); self.play(FadeIn(tb), run_time=0.3)
        self.until("fie"); self.point(tb.column(1, range(1, 6)))
        self.until("theta"); self.play(FadeIn(rec), *show(*[C[r][2] for r in range(6)]), run_time=0.3); self.point(tb.column(2, range(1, 6)), inputs=(rec[1][1],))
        for i, n_ in enumerate(("Ann", "Ben", "Carla")): self.until(n_); self.play(FadeIn(nm[i]), run_time=0.15); self.point(nm[i], run_time=0.2)
        fit = at(T("all five fit the data exactly", 28, OK), 4.1, -0.12)
        self.until("All"); self.unpoint(run_time=0.15); self.play(FadeIn(fit), run_time=0.2)
        var = lambda: self.card("the VAR from before: y output, x rate", VGroup(M("y_t = 0.5\\,y_{t-1} - 0.5\\,x_{t-1}", size=36), M("x_t = 0.8\\,x_{t-1}", size=36)).arrange(DOWN, buff=0.15, aligned_edge=LEFT))
        vc = at(var(), 4.1, -1.3)
        eq = VGroup(M("y_1 = 0.5\\,\\theta - 0.5 \\times 1", size=40), T("at once: output θ, rate 1", 24, SOFT)).arrange(DOWN, buff=0.18); at(eq, 4.1, -2.85)
        self.until("last"); self.play(*show(*[C[r][3] for r in range(6)]), run_time=0.3); self.point(tb.column(3, range(1, 6)))
        self.until("comes"); self.play(FadeIn(vc), run_time=0.2); self.until("half"); self.point(vc[1][1][0])
        self.until("half", 3); self.play(FadeIn(eq), run_time=0.2); self.point(eq[0], inputs=(tb.column(2, range(1, 6)), vc[1][1][0]))
        self.hold()

        # ---- 3. check ----
        self.unpoint(run_time=0.15)
        rl = at(M("\\theta \\le 0\\;?", size=64, color=WARM), 4.1, 0.9)
        self.play(*self.step(3), FadeOut(rec), FadeOut(fit), FadeOut(eq), FadeOut(vc), FadeIn(rl), run_time=0.4)
        def out(r):
            ln = Line([C[r][0].get_x() - 0.7, C[r][1].get_y(), 0], [C[r][3].get_x() + 0.6, C[r][1].get_y(), 0], color=BAD, stroke_width=5)
            grp = [C[r][c] for c in (1, 2, 3)] + ([nm[0]] if r == 1 else [])
            self.play(Create(ln), *[m.animate.set_opacity(0.35) for m in grp], run_time=0.3); return ln
        self.until("half"); self.point(C[1][2]); self.until("out"); l1 = out(1)
        self.until("next"); self.point(C[2][2]); self.until("Out", 2); l2 = out(2)
        self.until("zero"); self.point(C[3][2], color=OK)
        self.until("last"); self.point(VGroup(C[4][2], C[5][2]), color=OK)
        kp = VGroup(T("3 stories stay", 32, OK), T("a sign restriction", 30, INK), T("keep what has the right sign", 26, SOFT)).arrange(DOWN, buff=0.25); at(kp, 4.1, -0.9)
        self.until("three"); self.play(FadeIn(kp[0]), run_time=0.2); self.point(VGroup(*[C[r][2] for r in (3, 4, 5)]), color=OK, inputs=(kp[0],))
        self.until("sign", 2); self.play(FadeIn(kp[1]), run_time=0.2); self.until("keep"); self.play(FadeIn(kp[2]), run_time=0.2); self.point(kp[1:], run_time=0.3)
        self.hold()

        # ---- 4. a range ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        ax = Axes(x_range=[0, 6, 1], y_range=[-1.2, 0.6, 0.2], x_length=6.8, y_length=4.1, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -2.6, -0.7); ax.x_axis.set_opacity(0)
        z = Line(ax.c2p(0, 0), ax.c2p(6, 0), color=SOFT, stroke_width=2)
        yl = VGroup(*[T(s, 24, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.2) for v, s in ((.5, "0.5"), (0, "0"), (-.5, "−0.5"), (-1, "−1"))]); xl = VGroup(*[T(str(t), 24, SOFT).next_to(ax.c2p(t, -1.2), DOWN, buff=0.15) for t in range(7)])
        gx = VGroup(ax, z, yl, xl, T("quarters after the policy shock", 24, SOFT).next_to(xl, DOWN, buff=0.1), T("output, % from normal", 26, SOFT).next_to(ax, UP, buff=0.12).align_to(ax, RIGHT))
        def ln(v, c, w_=4, o=1): return VMobject(color=c, stroke_width=w_, stroke_opacity=o).set_points_as_corners([ax.c2p(h, q) for h, q in enumerate(v)])
        Ls = [ln(pth(t), SOFT, 3, 0.35) for t in TH[:2]] + [ln(pth(t), c) for t, c in zip(TH[2:], (OK, ACCENT, WARM))]
        band = Polygon(*[ax.c2p(h, q) for h, q in enumerate(pth(0))], *[ax.c2p(h, q) for h, q in reversed(list(enumerate(pth(-1))))], stroke_width=0, fill_color=ACCENT, fill_opacity=0.22)
        lb = VGroup(T("Ben", 24, OK).next_to(ax.c2p(0, 0), UR, buff=0.08).shift(RIGHT * 0.95), T("Carla", 24, WARM).next_to(ax.c2p(0.1, -1.0), DR, buff=0.08))
        self.play(FadeIn(gx), run_time=0.3)
        v4 = at(var(), 4.2, -2.5)
        self.until("same", offset=-0.2); self.play(FadeIn(v4), run_time=0.2); self.point(v4)
        self.until("carry"); self.unpoint(run_time=0.1); self.play(*[Create(l) for l in Ls], FadeIn(lb), run_time=1.2)
        self.until("band"); self.play(FadeIn(band), run_time=0.4)
        def rng(h): return Line(ax.c2p(h, pth(0)[h]), ax.c2p(h, pth(-1)[h]), color=WARM, stroke_width=9)
        r0, r1 = rng(0), rng(1)
        c0 = VGroup(T("at once", 26, SOFT), M("-1 \\;\\text{ to }\\; 0", size=48)).arrange(DOWN, buff=0.28); c1 = VGroup(T("one quarter later", 26, SOFT), M("-1", "\\;\\text{ to }\\;", "-0.5", size=48)).arrange(DOWN, buff=0.28)
        at(c0, 4.2, 1.65); at(c1, 4.2, 0.45)
        self.until("zero"); self.play(Create(r0), FadeIn(c0), run_time=0.3); self.point(c0[1], inputs=(r0,))
        self.until("later"); self.play(Create(r1), FadeIn(c1), run_time=0.3); self.point(c1[1], inputs=(r1,))
        nd = at(VGroup(T("more data:", 28), T("the same band", 28)).arrange(DOWN, buff=0.12), 4.2, -0.75)
        self.until("More"); self.play(FadeIn(nd), run_time=0.2); self.point(nd)
        self.hold()

        # ---- 5. circular ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        q1 = at(T("\"We find: a higher rate does not raise output.\"", 34), 0, 1.2)
        self.until("announce"); self.play(FadeIn(q1), run_time=0.3); self.point(q1)
        cr = Cross(q1, stroke_color=BAD, stroke_width=6); self.until("No"); self.unpoint(run_time=0.1); self.play(Create(cr), run_time=0.3)
        q2 = VGroup(T("assumed:", 30, SOFT), M("\\theta \\le 0", size=54, color=WARM)).arrange(RIGHT, buff=0.4); at(q2, 0, -0.3)
        self.until("assumed"); self.play(FadeIn(q2), run_time=0.2); self.point(q2[1])
        q3 = at(T("thrown away: every story with θ above 0", 30, BAD), 0, -1.4); self.until("threw"); self.play(FadeIn(q3), run_time=0.2); self.point(q3)
        q4 = at(T("the data had no chance to disagree", 30), 0, -2.4); self.until("chance", offset=-0.6); self.play(FadeIn(q4), run_time=0.2); self.point(q4)
        self.hold()

        # ---- 6. Uhlig ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        hd = at(T("after a tightening (Uhlig 2005)", 28, SOFT), 0, 1.75)
        L = [("interest rate", "does not fall", ACCENT), ("prices", "do not rise", ACCENT), ("nonborrowed reserves", "do not rise", ACCENT), ("output", "free: no restriction", OK)]
        R = VGroup()
        for i, (n_, s_, c_) in enumerate(L):
            t1 = T(n_, 32); t2 = T(s_, 32, c_); yy = 0.95 - 0.8 * i
            t1.move_to([0, yy, 0]).align_to([-4.8, 0, 0], LEFT); t2.move_to([0, yy, 0]).align_to([0.6, 0, 0], LEFT); R.add(VGroup(t1, t2))
        self.until("signs"); self.play(FadeIn(hd), run_time=0.2)
        for w_, oc, i in (("interest", 1, 0), ("Prices", 1, 1), ("nonborrowed", 1, 2), ("output", 1, 3)):
            self.until(w_, oc); self.play(FadeIn(R[i][0]), run_time=0.15); self.point(R[i][0], run_time=0.25)
            self.until({0: "fall", 1: "rise", 2: "rise", 3: "free"}[i], 2 if i == 2 else 1, offset=-0.2); self.play(FadeIn(R[i][1]), run_time=0.15); self.point(R[i][1], run_time=0.25)
        an = at(T("his result for output: ambiguous", 34, WARM), 0, -2.75)
        self.until("ambiguous", offset=-1.0); self.play(FadeIn(an), run_time=0.2); self.point(an)
        self.hold()

        # ---- 7. belief ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        sq = VGroup()
        for i in range(100):
            r, c = divmod(i, 20); sq.add(Square(0.3, stroke_width=0, fill_color="#3a3d49", fill_opacity=1).move_to([-6.0 + c * 0.36, 0.85 - r * 0.36, 0]))
        # columns = quarters; A (tightened): first 4 columns × 5 rows = 20; both: 15 of them; B without A: 20 more
        Aset = [r * 20 + c for c in range(4) for r in range(5)]; both = Aset[:15]; Bonly = [r * 20 + c for c in range(4, 8) for r in range(5)]
        lg = at(T("100 quarters (illustrative)", 26, SOFT), -2.6, 1.45)
        self.until("hundred", offset=-0.3); self.play(FadeIn(sq), FadeIn(lg), run_time=0.4)
        brA = Brace(VGroup(*[sq[i] for i in Aset]), DOWN, color=ACCENT); tA = T("A, the bank tightened: 20", 26, ACCENT).next_to(brA, DOWN, buff=0.12).align_to(sq, LEFT)
        self.until("twenty", 2); self.play(*[sq[i].animate.set_fill(ACCENT) for i in Aset], FadeIn(brA), FadeIn(tA), run_time=0.4)
        pr = VGroup(T("prior", 32, ACCENT), M("\\Pr(A) = \\tfrac{20}{100} = 0.20", size=44), T("A: the bank tightened", 24, SOFT)).arrange(DOWN, buff=0.2); at(pr, 4.4, 1.0)
        self.until("believe"); self.play(FadeIn(pr[1:]), run_time=0.2); self.point(pr[1], inputs=(tA,))
        self.until("prior"); self.play(FadeIn(pr[0]), run_time=0.2); self.point(pr[0])
        self.hold()

        # ---- 8. Bayes ----
        self.unpoint(run_time=0.15)
        self.play(*self.step(8), run_time=0.4)
        B = both + Bonly; rest = [i for i in range(100) if i not in B]
        self.until("fell"); self.play(*[sq[i].animate.set_stroke(WARM, 3) for i in B], run_time=0.4)
        tB = T("B, output fell: 35 (yellow frames)", 26, WARM).next_to(tA, DOWN, buff=0.22).align_to(sq, LEFT)
        self.until("thirty"); self.play(FadeIn(tB), run_time=0.2); self.point(tB)
        self.until("Only"); self.play(*[sq[i].animate.set_opacity(0.15) for i in rest], FadeOut(brA), run_time=0.4)
        tC = T("A and B, both: 15", 26, OK).next_to(tB, DOWN, buff=0.22).align_to(sq, LEFT)
        self.until("fifteen"); self.play(FadeIn(tC), *[sq[i].animate.set_fill(OK) for i in both], run_time=0.3); self.point(VGroup(*[sq[i] for i in both]), color=OK, inputs=(tC,))
        e1 = M("\\Pr(A|B)", "=", "\\frac{15}{35}", "=", "0.43", size=44); at(e1, 4.4, -0.55)
        self.until("fifteen", 2); self.play(FadeIn(e1[2]), run_time=0.2); self.point(e1[2], inputs=(tC, tB))
        self.until("three"); self.play(FadeIn(e1[3:]), run_time=0.2); self.point(e1[4], inputs=(e1[2],))
        self.until("probability"); self.play(FadeIn(e1[:2]), run_time=0.2); self.point(e1[0], inputs=(e1[4],))
        e2 = M("\\Pr(A|B)", "=", "{\\Pr(A \\cap B)", "\\over", "\\Pr(B)}", size=42); rd = VGroup(M("|", size=34, color=WARM), T("given", 24, SOFT), M("\\cap", size=34, color=WARM), T("and", 24, SOFT)).arrange(RIGHT, buff=0.18); rd[2:].shift(RIGHT * 0.3)
        cd = self.card("Bayes' theorem (slide 25)", VGroup(e2, rd).arrange(DOWN, buff=0.15, aligned_edge=LEFT)); at(cd, 4.35, -2.35)
        rd.set_opacity(0); self.until("bar"); self.point(e1[0][3], buff=0.06)
        self.until("general"); self.play(FadeIn(cd[0]), FadeIn(cd[1][0]), FadeIn(e2), run_time=0.2); self.play(rd.animate.set_opacity(1), run_time=0.2); self.point(cd)
        self.until("together", offset=-0.8); self.point(e2[2]); self.until("divided", 2); self.point(e2[4], buff=0.07)
        po = T("posterior: 0.20 → 0.43", 28, OK).next_to(tC, DOWN, buff=0.35).align_to(sq, LEFT)
        self.until("new"); self.play(FadeIn(po), run_time=0.2); self.point(po, inputs=(pr[1], e1[4]))
        self.hold()

        # ---- 9. bells ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        bx = Axes(x_range=[-1.2, 3.0, 0.5], y_range=[0, 1.4, 0.5], x_length=7.6, y_length=3.9, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(bx, -2.7, -0.85); bx.y_axis.set_opacity(0)
        bl = VGroup(*[T(s, 24, SOFT).next_to(bx.c2p(v, 0), DOWN, buff=0.15) for v, s in ((-1, "−1"), (0, "0"), (1, "1"), (2, "2"), (3, "3"))], T("β", 28, SOFT).next_to(bx.c2p(3, 0), UR, buff=0.12))
        pdf = lambda m, v: (lambda x: np.exp(-(x - m) ** 2 / (2 * v)) / np.sqrt(2 * np.pi * v))
        def bell(m, v, c, w_=5): return bx.plot(pdf(m, v), x_range=[-1.2, 3.0, 0.02], color=c, stroke_width=w_)
        def mark(m, v, c): return DashedLine(bx.c2p(m, 0), bx.c2p(m, pdf(m, v)(m)), color=c, stroke_width=3)
        P, D = bell(1, .5, WARM), bell(.6, .5, OK); mP, mD = mark(1, .5, WARM), mark(.6, .5, OK)
        tP = VGroup(T("prior", 30, WARM), M("N(1;\\ 0.5)", size=44)).arrange(RIGHT, buff=0.35); tD = VGroup(T("data", 30, OK), M("0.6,\\ \\text{variance } 0.5", size=44)).arrange(RIGHT, buff=0.35)
        at(tP, 4.4, 1.55); at(tD, 4.4, 0.8); tD.align_to(tP, LEFT).shift(LEFT * 0.5); tP.align_to(tD, LEFT)
        sl = at(M("\\pi_t = \\beta\\,E_t\\pi_{t+1} + \\dots", size=44), -2.7, 1.55); 
        self.until("beta", offset=-0.2); self.play(FadeIn(bx), FadeIn(bl), FadeIn(sl), run_time=0.3); self.point(sl)
        self.until("prior"); self.unpoint(run_time=0.1); self.play(FadeOut(sl), Create(P), FadeIn(tP), run_time=0.7)
        self.until("one", offset=-0.1); self.play(Create(mP), run_time=0.2); self.point(tP[1])
        self.until("Least"); self.unpoint(run_time=0.1); self.play(Create(D), Create(mD), FadeIn(tD), run_time=0.7); self.point(tD[1])
        self.hold()

        # ---- 10. pause ----
        self.play(*self.step(10), run_time=0.4)
        self.until("prior"); self.point(tP); self.until("data"); self.point(tD)
        qm = T("?", 64, WARM).move_to([4.4, -0.9, 0]); self.until("posterior"); self.unpoint(run_time=0.1); self.play(FadeIn(qm), run_time=0.2)
        self.hold(-0.3)
        self.countdown(3, where=np.array([4.4, -2.3, 0]))

        # ---- 11. middle ----
        self.play(*self.step(11), FadeOut(qm), run_time=0.4)
        Q, mQ = bell(.8, .25, ACCENT, 7), mark(.8, .25, ACCENT); t8 = T("posterior", 28, ACCENT).next_to(bx.c2p(.8, pdf(.8, .25)(.8)), UP, buff=0.1)
        self.until("Zero", offset=-0.2); self.play(Create(Q), Create(mQ), FadeIn(t8), run_time=0.6)
        pt = Table([["", "\\text{precision}", "\\text{mean}"], ["", "2", "1"], ["", "2", "0.6"], ["", "4", "0.8"]], widths=[1.7, 1.7, 1.4], row_h=0.5, size=38, head_size=30); at(pt, 4.4, -0.75)
        PC = pt.cells; pn = VGroup(*[T(s, 26, c).move_to([PC[r][0].get_x(), PC[r][1].get_y(), 0]) for r, s, c in ((1, "prior", WARM), (2, "data", OK), (3, "posterior", ACCENT))])
        for r in (1, 2, 3): PC[r][1].set_opacity(0)
        PC[3][2].set_opacity(0); pn[2].set_opacity(0)
        pr_ = M("\\text{precision} = 1/\\text{variance}", size=34, color=SOFT); at(pr_, 4.4, -2.05)
        self.until("Precision"); self.play(FadeIn(pt), FadeIn(pn), FadeIn(pr_), run_time=0.3); self.point(pr_)
        self.until("Two"); self.play(*show(PC[1][1]), run_time=0.2); self.point(PC[1][1], inputs=(tP[1],))
        self.until("two", 2); self.play(*show(PC[2][1]), run_time=0.2); self.point(PC[2][1], inputs=(tD[1],))
        ws = M("\\frac{2 \\times 1 + 2 \\times 0.6}{4}", "=", "\\frac{3.2}{4}", "=", "0.8", size=38); at(ws, 4.5, -2.95)
        self.until("Two", 3); self.play(FadeIn(ws[0]), run_time=0.2); self.point(ws[0], buff=0.07, inputs=(VGroup(PC[1][1], PC[1][2]), VGroup(PC[2][1], PC[2][2])))
        self.until("divided", 2); self.play(FadeIn(ws[1:]), *show(PC[3][2], pn[2]), run_time=0.2)
        self.until("add"); self.play(*show(PC[3][1]), run_time=0.2); self.point(PC[3][1], inputs=(PC[1][1], PC[2][1]))
        vq = T("variance 1/4", 26, ACCENT); vq.next_to(t8, RIGHT, buff=0.35)
        self.until("quarter"); self.play(FadeIn(vq), run_time=0.2); self.point(vq, inputs=(PC[3][1],))
        self.until("narrower"); self.unpoint(run_time=0.1); self.play(Q.animate.set_stroke(width=11), run_time=0.3); self.play(Q.animate.set_stroke(width=7), run_time=0.3)
        self.hold()

        # ---- 12. better data ----
        self.unpoint(run_time=0.1)
        self.play(*self.step(12), FadeOut(ws), FadeOut(vq), FadeOut(Q), FadeOut(mQ), FadeOut(t8), FadeOut(PC[3][1]), FadeOut(PC[3][2]), run_time=0.4)
        D2, mD2 = bell(.6, .125, OK), mark(.6, .125, OK); nd_ = M("0.6,\\ \\text{variance } \\tfrac18", size=44).move_to(tD[1]).align_to(tD[1], LEFT)
        self.until("eighth", offset=-0.4); self.play(Transform(D, D2), Transform(mD, mD2), Transform(tD[1], nd_), run_time=0.7); self.point(tD[1])
        n8 = M("8", size=38).move_to(PC[2][1]); self.until("eight"); self.play(FadeOut(PC[2][1]), FadeIn(n8), run_time=0.2); self.point(n8, inputs=(tD[1],))
        n10, n68 = M("10", size=38).move_to(PC[3][1]), M("0.68", size=38).move_to(PC[3][2]); w2 = M("\\frac{2 \\times 1 + 8 \\times 0.6}{10}", "=", "0.68", size=42); at(w2, 4.3, -2.95)
        Q2, mQ2 = bell(.68, .1, ACCENT, 7), mark(.68, .1, ACCENT)
        self.until("moves"); self.play(Create(Q2), Create(mQ2), FadeIn(n10), FadeIn(n68), FadeIn(w2), run_time=0.5); self.point(n68, inputs=(w2[0],))
        self.until("enough"); self.unpoint(run_time=0.1)
        e = at(T("more data: the prior matters less", 26, OK), -2.7, 1.62)
        self.play(FadeIn(e), run_time=0.2); self.point(e)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        ft = Table([["", "\\text{prior}", "\\text{fit}", "\\text{posterior}"], ["", "0.2", "\\text{same}", "0.2"], ["", "0.6", "\\text{same}", "0.6"], ["", "0.2", "\\text{same}", "0.2"]], widths=[1.5, 1.6, 1.6, 2.0], row_h=0.6, size=40, head_size=32); at(ft, 0, 0.75)
        F = ft.cells; fn = VGroup(*[T(s, 30, c).move_to([F[r][0].get_x(), F[r][1].get_y(), 0]) for r, s, c in ((1, "Ann", ACCENT), (2, "Ben", OK), (3, "Carla", WARM))])
        for r in range(4): F[r][3].set_opacity(0); F[r][2].set_opacity(0)
        self.until("Ann", offset=-0.2); self.play(FadeIn(ft), FadeIn(fn), run_time=0.3)
        self.until("equally"); self.play(*show(*[F[r][2] for r in range(4)]), run_time=0.2); self.point(ft.column(2, range(1, 4)))
        self.until("stays"); self.play(*show(*[F[r][3] for r in range(4)]), run_time=0.2); self.point(ft.column(3, range(1, 4)), inputs=(ft.column(1, range(1, 4)),))
        k3 = VGroup(*[VGroup(M(m_, size=44, color=WARM), T(s_, 26)).arrange(DOWN, buff=0.15) for m_, s_ in (("\\theta = 0", "a zero: one number"), ("\\theta \\le 0", "a sign: a range"), ("\\theta \\approx 0", "a belief: a bell"))]).arrange(RIGHT, buff=1.1); at(k3, 0, -1.5)
        for w_, i in (("zero", 0), ("sign", 1), ("belief", 2)): self.until(w_, 2 if w_ == "belief" else 1, offset=-0.1); self.play(FadeIn(k3[i]), run_time=0.15); self.point(k3[i], run_time=0.2)
        p1 = at(T("Now you can say what each restriction claims, and what it buys.", 30, OK), 0, -2.6); self.until("Now"); self.unpoint(run_time=0.1); self.play(FadeIn(p1), run_time=0.3)
        p2 = at(T("Next: what do VARs find about monetary policy?", 30, ACCENT), 0, -3.25); self.until("Next"); self.play(FadeIn(p2), run_time=0.3)
        self.hold(0.8)
