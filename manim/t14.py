"""Clips for topic 1.4 Anticipated policy and the Lucas critique. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t14.py Surprise
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t14/1080p30/Surprise.mp4 \
      manim/_build/audio/Surprise.json manim/_build/t14-surprise-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t14-surprise-narrated.mp4 site/media/t14-surprise.mp4 \
      site/media/t14-surprise-poster.jpg <t>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401

# Note 1.4 §2.2: rule pi1 = 0.5, pi2 = -1, m0 = 2, news z0..z4, surprises v1..v5
PI1, PI2, M0 = 0.5, -1, 2
Z = [0, -2, -1, 1, 2]
V = [1, -1, 2, -1, 0]


def fmt(x):
    x = round(x, 2)
    s = str(int(x)) if x == int(x) else str(x)
    return s.replace("-", "-")


def rule_rows():
    m, rows = M0, []
    for t in range(5):
        e = PI1 * m + PI2 * Z[t]
        new = e + V[t]
        rows.append((t + 1, m, Z[t], e, V[t], new))
        m = new
    return rows


class Surprise(Lesson):
    """C1 (note §2.1–2.4, lab lesson 1 Watch screen, lecture 1.4 clip 1). Illustrative.
    Rule m_t = 0.5 m_{t−1} − z_{t−1} + v_t, m0 = 2, z = 0,−2,−1,1,2, v = 1,−1,2,−1,0 → E = 1,3,2,1,−2, m = 2,2,4,0,−2.
    Bakery Y = 16L − L², MPL = 16 − 2L, W = 10·Pᵉ: before P 2, W 20, W/P 10, L 3, Y 39; surprise P 2.5, W 20, W/P 8, L 4, Y 48;
    anticipated W 25, W/P 10, L 3, Y 39. 1.2 model p + x = 5, p = Ep + (2/3)x: Ep 0 → x 3; Ep 5 → x 0.
    Bank B (π₂ = 0): m = 2, 0, 2, 0, 0; x = v = 1, −1, 2, −1, 0 for both.
    Sources: slide 14; Walsh ch. 1 eq. 1.4 p. 15, ch. 5 pp. 198–199; Mankiw ch. 3 p. 55, ch. 14 pp. 401–402."""
    TITLE = "Anticipated or surprise?"
    REF = "1.4 c1"
    STEPS = [
        "Puzzle: the same 25% more money. Why does output rise only in world A?",
        "Slide 14's rule: last quarter's money, last quarter's news, a surprise.",
        "Split money into the anticipated part and the surprise v.",
        "Rule with π₁ = 0.5, π₂ = −1: in quarter 2 it says 0.5 × 2 + 2 = 3.",
        "Surprise = actual − forecast: 2 − 3 = −1, row by row.",
        "Bakery: P = $2, W = $20, so W/P = 10 loaves: L = 3, Y = 39.",
        "Surprise: bread $2 → $2.50, wage stuck at $20, so W/P = 8.",
        "Pause: at a real wage of 8 loaves, how much labour?",
        "MPL = 8 gives L = 4, Y = 48: slide 14's chain.",
        "Anticipated: wage set at $25, W/P = 10, L = 3, Y = 39. No change.",
        "Lucas: output moves only with the price surprise, P − EP.",
        "Two rules, the same surprises: the same output gap.",
        "Now you can split money into rule and surprise. Next: rules from regressions.",
    ]
    SAY = [
        "Two bakeries, the same twenty five percent more money. In world ay, output rises from thirty nine to forty eight loaves. "
        "In world B, it stays at thirty nine. The only difference: in world B, everyone saw the money coming. Why should that matter?",
        "Start with how a central bank sets money. Slide fourteen's rule: money this quarter is pie one times last quarter's money, "
        "plus pie two times last quarter's news, plus a surprise, vee. Careful: here, pie one and pie two are the rule's "
        "coefficients, not inflation.",
        "Anyone who knows the rule and last quarter's numbers can compute the first two terms. That's the anticipated part, E t "
        "minus one of m t. What's left, vee, is the surprise: actual money minus the forecast.",
        "Take pie one equal to one half, and pie two equal to minus one: bad news brings more money. In quarter two, last "
        "quarter's money was two, and the news was minus two. So the rule says one plus two: three.",
        "Money actually came in at two. So the surprise is two minus three: minus one. Do that in every row, and money splits "
        "into a forecast column and a surprise column.",
        "Now, why could only the surprise matter? Picture a bakery. Bread costs two dollars and the wage is twenty dollars an "
        "hour, so the real wage is ten loaves. The bakery hires until the marginal product of labor equals the real wage. "
        "Sixteen minus two L equals ten, so L is three, and output is thirty nine loaves.",
        "The wage was set at the start of the quarter, for the price people expected: two dollars. Then money rises twenty five "
        "percent by surprise, and bread goes to two fifty. The wage is stuck at twenty, so the real wage falls to twenty over two "
        "point five: eight loaves.",
        "Pause and predict: at a real wage of eight loaves, how much labor does the bakery hire? Think for three seconds.",
        "Sixteen minus two L equals eight gives L equals four, and output forty eight. That's slide fourteen's chain: more money, "
        "higher prices, a lower real wage, more hiring, more output.",
        "So does more money always raise output? Now suppose everyone expected it. The wage is set at ten times two fifty: "
        "twenty five dollars. Twenty five over two point five is ten loaves, as planned. The bakery hires three, and output stays "
        "thirty nine.",
        "Lucas got the same result with free prices. A farmer who didn't expect prices to rise mistakes the general rise for a "
        "better price for her crop, and produces more. Output moves only with the price surprise, P minus E P. In topic one point "
        "two's model, five percent more money gave a gap of three as a surprise, and zero when expected.",
        "So what can a rule do? Bank ay leans against bad news, and bank B ignores it. Their money differs, but with the same "
        "surprises, the output gap is the same: one, minus one, two, minus one, zero. In a Lucas world, a known rule cannot "
        "stabilize output.",
        "Now you can split money into the anticipated part and the surprise, and say why, in Lucas's world, only the surprise "
        "moves output. Next: can a central bank design its rule from a regression?",
    ]

    def construct(self):
        self.begin()
        # ---- numbers (checked) ----
        rows = rule_rows()
        assert [r[3] for r in rows] == [1, 3, 2, 1, -2] and [r[5] for r in rows] == [2, 2, 4, 0, -2]
        Y = lambda L: 16 * L - L * L
        L_of = lambda w: (16 - w) / 2
        cases = []
        for pe, p in [(2, 2), (2, 2.5), (2.5, 2.5)]:
            w = 10 * pe / p
            cases.append((pe, p, 10 * pe, w, L_of(w), Y(L_of(w))))
        assert cases == [(2, 2, 20, 10, 3, 39), (2, 2.5, 20, 8, 4, 48), (2.5, 2.5, 25, 10, 3, 39)]
        mb, mB = M0, []
        for v in V:
            mb = PI1 * mb + v
            mB.append(mb)
        assert mB == [2, 0, 2, 0, 0]
        assert abs(5 / (1 + 2 / 3) - 3) < 1e-9          # 1.2: Ep = 0 → x = 3
        assert abs((5 - 5) / (1 + 2 / 3)) < 1e-9        # Ep = 5 → x = 0

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        head = T("25% more money", 40, ACCENT).move_to(UP * 1.6)
        wa = VGroup(T("World A: nobody expected it", 32), M(r"Y:\ 39 \to 48", size=48, color=OK)).arrange(RIGHT, buff=0.6)
        wb = VGroup(T("World B: everyone expected it", 32), M(r"Y:\ 39 \to 39", size=48, color=BAD)).arrange(RIGHT, buff=0.6)
        VGroup(wa, wb).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(DOWN * 0.2)
        q1 = T("Why should expecting it matter?", 36, WARM).move_to(DOWN * 2.3)
        self.play(FadeIn(head), run_time=0.4)
        self.until("rises"); self.play(FadeIn(wa), run_time=0.4); self.point(wa[1])
        self.until("stays"); self.play(FadeIn(wb), run_time=0.4); self.point(wb[1])
        self.until("everyone"); self.point(wb[0])
        self.until("Why"); self.unpoint(); self.play(FadeIn(q1), run_time=0.4)
        self.hold()

        # ---- 2. the rule ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.4)
        rule = M("m_t", "=", r"\pi_1", "m_{t-1}", "+", r"\pi_2", "z_{t-1}", "+", "v_t", size=60).move_to(UP * 0.9)
        labs = VGroup(
            T("carry-over", 24, SOFT).next_to(VGroup(rule[2], rule[3]), DOWN, buff=0.35),
            T("news", 24, SOFT).next_to(VGroup(rule[5], rule[6]), DOWN, buff=0.35),
            T("surprise", 24, SOFT).next_to(rule[8], DOWN, buff=0.35))
        src = T("Walsh eq. 1.4, slide 14", 22, SOFT).next_to(rule, UP, buff=0.35)
        warn = self.card("careful", T("π₁, π₂ are the rule's coefficients, not inflation", 28, WARM)).move_to(DOWN * 1.9)
        self.until("Slide"); self.play(Write(rule), FadeIn(src), run_time=1.0)
        self.until("times", 1); self.point(VGroup(rule[2], rule[3])); self.play(FadeIn(labs[0]), run_time=0.3)
        self.until("news"); self.point(VGroup(rule[5], rule[6])); self.play(FadeIn(labs[1]), run_time=0.3)
        self.until("surprise"); self.point(rule[8]); self.play(FadeIn(labs[2]), run_time=0.3)
        self.until("Careful"); self.unpoint(); self.play(FadeIn(warn), run_time=0.4)
        self.until("coefficients"); self.point(VGroup(rule[2], rule[5]))
        self.hold()

        # ---- 3. split ----
        self.unpoint()
        self.play(*self.step(3), FadeOut(warn), FadeOut(labs), FadeOut(src), run_time=0.4)
        self.play(rule.animate.scale(0.75).move_to(np.array([2.9, 1.75, 0])), run_time=0.7)
        ant = M(r"E_{t-1}m_t", "=", r"\pi_1", "m_{t-1}", "+", r"\pi_2", "z_{t-1}", size=44)
        sur = M("v_t", "=", "m_t", "-", r"E_{t-1}m_t", size=44)
        ant.next_to(rule, DOWN, buff=0.55).align_to(rule, LEFT)
        sur.next_to(ant, DOWN, buff=0.75).align_to(rule, LEFT)
        tag_a = T("anticipated", 24, ACCENT).next_to(ant, DOWN, buff=0.12).align_to(ant, RIGHT)
        tag_s = T("surprise", 24, WARM).next_to(sur, DOWN, buff=0.12).align_to(sur, RIGHT)
        self.until("compute"); br = self.brace(VGroup(*rule[2:7]), DOWN, color=ACCENT)
        self.until("anticipated")
        srcA = M(r"\pi_1", "m_{t-1}", "+", r"\pi_2", "z_{t-1}", size=60).scale(0.75).move_to(VGroup(*rule[2:7]))
        self.add(srcA)
        self.play(FadeOut(br), TransformMatchingTex(srcA, ant), run_time=1.0)
        self.play(FadeIn(tag_a), run_time=0.3)
        srcV = M("v_t", size=60).scale(0.75).move_to(rule[8])
        self.add(srcV)
        self.until("left"); self.play(TransformMatchingTex(srcV, sur), run_time=0.8)
        self.play(FadeIn(tag_s), run_time=0.3)
        self.until("actual"); self.point(VGroup(sur[2], sur[3], sur[4]))
        self.hold()

        # ---- 4. the table: anticipated column ----
        self.unpoint()
        self.play(*self.step(4), run_time=0.4)
        hdr = [["t", "m_{t-1}", "z_{t-1}", "E_{t-1}m_t", "v_t", "m_t"]]
        body = [[str(r[0]), fmt(r[1]), fmt(r[2]), "", "", fmt(r[5])] for r in rows]
        tb = Table(hdr + body, widths=[0.6, 1.15, 1.15, 1.55, 0.9, 0.9], row_h=0.62, size=36, head_size=30)
        tb.shift(UP * (1.75 - tb.cells[0][0].get_y()) + RIGHT * (-3.55 - tb.get_x()))
        pis = M(r"\pi_1 = 0.5,\ \ \pi_2 = -1", size=40, color=ACCENT).next_to(sur, DOWN, buff=0.75).align_to(sur, LEFT)
        calc = M(r"0.5 \times 2", "-", "(-2)", "=", "1 + 2", "=", "3", size=40).next_to(pis, DOWN, buff=0.5).align_to(pis, LEFT)
        self.until("Take"); self.play(FadeIn(tb), FadeIn(pis), run_time=0.6)
        self.until("was", 1); self.point(tb.cells[2][1])
        self.until("news", 2); self.point(tb.cells[2][2])
        self.until("says"); self.unpoint(); self.play(Write(calc), run_time=1.0)
        self.until("three", 1)
        e2 = tb.make(2, 3, "3", color=ACCENT); self.play(FadeIn(e2), run_time=0.3); tb.put(2, 3, e2); self.add(e2)
        self.point(e2, inputs=(tb.cells[2][1], tb.cells[2][2]))
        self.hold()
        anims = []
        for r in (1, 3, 4, 5):
            c = tb.make(r, 3, fmt(rows[r - 1][3]), color=ACCENT); anims.append(FadeIn(c)); tb.put(r, 3, c); self.add(c)
        self.play(*anims, run_time=0.5)

        # ---- 5. surprises ----
        self.unpoint()
        self.play(*self.step(5), FadeOut(calc), run_time=0.4)
        self.until("actually"); self.point(tb.cells[2][5])
        self.until("surprise", 1)
        s2 = tb.make(2, 4, "-1", color=WARM); self.play(FadeIn(s2), run_time=0.3); tb.put(2, 4, s2); self.add(s2)
        self.point(s2, inputs=(tb.cells[2][5], tb.cells[2][3]))
        self.until("every")
        anims = []
        for r in (1, 3, 4, 5):
            c = tb.make(r, 4, fmt(rows[r - 1][4]), color=WARM); anims.append(FadeIn(c)); tb.put(r, 4, c); self.add(c)
        self.unpoint(); self.play(*anims, run_time=0.6)
        self.until("forecast"); self.point(tb.column(3, range(1, 6)), color=ACCENT)
        self.until("surprise", 2); self.point(tb.column(4, range(1, 6)))
        self.hold()

        # ---- 6. bakery ----
        self.unpoint()
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        ax = Axes(x_range=[0, 8, 1], y_range=[0, 16, 4], x_length=5.2, y_length=4.2,
                  axis_config={"color": SOFT, "include_numbers": True, "font_size": 26}, tips=False)
        ax.move_to(np.array([-4.0, -0.7, 0]))
        xl = T("labour L", 22, SOFT).next_to(ax.x_axis, DOWN, buff=0.45)
        yl = T("loaves", 22, SOFT).next_to(ax.y_axis, UP, buff=0.15)
        mpl = ax.plot(lambda L: 16 - 2 * L, x_range=[0, 8], color=ACCENT, stroke_width=5)
        mpl_lab = M(r"\text{MPL} = 16 - 2L", size=32, color=ACCENT).move_to(ax.c2p(6.0, 12.8))
        hdr = [["", "P^e", "P", "W", "W/P", "L", "Y"]]
        body = [[r"\text{before}", "", "", "", "", "", ""], [r"\text{A: surprise}", "", "", "", "", "", ""],
                [r"\text{B: expected}", "", "", "", "", "", ""]]
        ct = Table(hdr + body, widths=[2.3, 0.75, 0.8, 0.8, 0.95, 0.6, 0.7], row_h=0.7, size=34, head_size=32)
        ct.shift(UP * (1.6 - ct.cells[0][0].get_y()) + RIGHT * (3.15 - ct.get_x()))
        for r in (1, 2, 3):
            ct.cells[r][0].scale(0.9).align_to(ct.cells[0][0].get_center() + LEFT * 1.1, LEFT)
        for r in (2, 3):
            ct.cells[r][0].set_opacity(0)
        rulec = self.card("rules", VGroup(M(r"\text{MPL} = W/P", size=34), M(r"W = 10 \times P^e", size=34)).arrange(DOWN, buff=0.4, aligned_edge=LEFT))
        rulec.move_to(np.array([3.4, -2.35, 0]))

        def fill(r, c, tex, color=INK):
            cell = ct.make(r, c, tex, color=color)
            self.play(FadeIn(cell), run_time=0.3)
            ct.put(r, c, cell); self.add(cell)
            return cell

        self.until("bakery", 1)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(ct), run_time=0.8)
        self.play(Create(mpl), FadeIn(mpl_lab), run_time=0.6)
        self.until("costs"); fill(1, 1, "2"); p0 = fill(1, 2, "2"); self.point(p0)
        self.until("twenty", 1); w0 = fill(1, 3, "20"); self.point(w0)
        self.until("ten", 1); r0 = fill(1, 4, "10", OK); self.point(r0, inputs=(w0, p0))
        self.until("marginal"); self.play(FadeIn(rulec), run_time=0.4); self.point(rulec[1][1][0], buff=0.08)
        wline = DashedLine(ax.c2p(0, 10), ax.c2p(8, 10), color=SOFT, stroke_width=3)
        dot = Dot(ax.c2p(3, 10), radius=0.11, color=WARM)
        self.until("Sixteen"); self.unpoint(); self.play(Create(wline), run_time=0.5); self.play(FadeIn(dot), run_time=0.3)
        self.until("three"); l0 = fill(1, 5, "3"); self.point(VGroup(dot, l0))
        self.until("thirty"); y0 = fill(1, 6, "39"); self.point(y0, inputs=(l0,))
        self.hold()

        # ---- 7. surprise: real wage falls ----
        self.unpoint()
        self.play(*self.step(7), run_time=0.4)
        self.play(ct.cells[2][0].animate.set_opacity(1), run_time=0.3)
        self.until("expected"); pe1 = fill(2, 1, "2"); self.point(pe1)
        self.until("rises"); self.unpoint()
        self.until("fifty"); p1 = fill(2, 2, "2.5", WARM); self.point(p1)
        self.until("stuck"); w1 = fill(2, 3, "20"); self.point(w1)
        wline2 = Line(ax.c2p(0, 8), ax.c2p(8, 8), color=WARM, stroke_width=4)
        self.until("eight"); r1 = fill(2, 4, "8", WARM); self.point(r1, inputs=(w1, p1))
        self.play(Create(wline2), run_time=0.5)
        self.hold()

        # ---- 8. pause ----
        self.unpoint()
        self.play(*self.step(8), run_time=0.4)
        qL = ct.make(2, 5, "?", color=WARM)
        self.until("Pause"); self.play(FadeIn(qL), run_time=0.3); self.point(qL)
        self.hold(-0.3)
        self.countdown(3, where=np.array([6.0, -2.35, 0]))

        # ---- 9. L = 4, Y = 48, the chain ----
        self.unpoint()
        self.play(*self.step(9), FadeOut(qL), run_time=0.4)
        self.until("four")
        l1 = fill(2, 5, "4", OK)
        self.play(dot.animate.move_to(ax.c2p(4, 8)), run_time=0.6)
        self.point(VGroup(dot, l1), inputs=(r1,))
        self.until("forty"); y1 = fill(2, 6, "48", OK); self.point(y1, inputs=(l1,))
        chain = M(r"\uparrow M \Rightarrow \uparrow P \Rightarrow \downarrow W/P \Rightarrow \uparrow L \Rightarrow \uparrow Y",
                  size=36, color=INK).move_to(np.array([3.4, -2.35, 0]))
        self.until("chain"); self.unpoint(); self.play(FadeOut(rulec), FadeIn(chain), run_time=0.5)
        self.point(chain)
        self.hold()

        # ---- 10. anticipated: no change; wrong answer crossed out ----
        self.unpoint()
        self.play(*self.step(10), FadeOut(chain), run_time=0.4)
        tempt = T("Tempting: more money\nalways raises output?", 30, WARM).move_to(np.array([3.4, -2.35, 0]))
        self.until("always"); self.play(FadeIn(tempt), run_time=0.4)
        self.play(ct.cells[3][0].animate.set_opacity(1), run_time=0.3)
        self.until("expected"); pe2 = fill(3, 1, "2.5", WARM); p2 = fill(3, 2, "2.5", WARM); self.point(VGroup(pe2, p2))
        self.until("set"); w2 = fill(3, 3, "25"); self.point(w2, inputs=(pe2,))
        self.until("planned"); r2 = fill(3, 4, "10", OK); self.point(r2, inputs=(w2, p2))
        self.play(dot.animate.move_to(ax.c2p(3, 10)), FadeOut(wline2), run_time=0.6)
        self.until("three"); l2 = fill(3, 5, "3"); self.point(VGroup(dot, l2))
        self.until("stays"); y2 = fill(3, 6, "39", BAD); self.point(y2, inputs=(l2,))
        cross = Line(tempt.get_corner(DL), tempt.get_corner(UR), color=BAD, stroke_width=5)
        self.play(Create(cross), run_time=0.4)
        self.hold()

        # ---- 11. Lucas ----
        self.unpoint()
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        lucas = M("Y", "=", r"\bar Y", "+", r"\alpha \,", "(P - EP)", size=60).move_to(UP * 1.55)
        lsrc = T("imperfect information: Lucas (Mankiw ch. 14, p. 402)", 22, SOFT).next_to(lucas, DOWN, buff=0.25)
        farmer = T("A farmer mistakes a general price rise for a better price for her crop.", 28).next_to(lsrc, DOWN, buff=0.4)
        rec = self.card("from topic 1.2: p + x = 5,  p = Ep + (2/3)x",
                        VGroup(M(r"Ep = 0 \ (\text{surprise}):\ \ x = 3", size=40), M(r"Ep = 5 \ (\text{expected}):\ \ x = 0", size=40)).arrange(DOWN, buff=0.2, aligned_edge=LEFT))
        rec.move_to(DOWN * 2.15)
        self.until("Lucas"); self.play(Write(lucas), FadeIn(lsrc), run_time=0.9)
        self.until("farmer"); self.play(FadeIn(farmer), run_time=0.4)
        self.until("surprise"); self.point(lucas[5], buff=0.08)
        self.until("model"); self.unpoint(); self.play(FadeIn(rec), run_time=0.4)
        self.until("three"); self.point(rec[1][1][0])
        self.until("zero"); self.point(rec[1][1][1])
        self.hold()

        # ---- 12. two banks ----
        self.unpoint()
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        hdr = [["t", "v_t", r"m_t\ (A)", r"m_t\ (B)", r"x_t"]]
        body = [[str(t + 1), fmt(V[t]), fmt(rows[t][5]), fmt(mB[t]), fmt(V[t])] for t in range(5)]
        bt = Table(hdr + body, widths=[0.8, 1.2, 1.7, 1.7, 1.2], row_h=0.62, size=36, head_size=32)
        bt.shift(UP * (1.6 - bt.cells[0][0].get_y()) + RIGHT * (-2.9 - bt.get_x()))
        side = VGroup(M(r"A:\ \pi_2 = -1", size=38, color=ACCENT), M(r"B:\ \pi_2 = 0", size=38, color=ACCENT),
                      M(r"x_t = v_t", size=38)).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(np.array([3.9, 0.9, 0]))
        verdict = T("A known rule cannot stabilise output (slide 14).", 30, WARM).move_to(np.array([0, -3.2, 0]))
        self.play(FadeIn(bt), FadeIn(side[2]), run_time=0.5)
        self.until("leans"); self.play(FadeIn(side[0]), run_time=0.3); self.point(bt.column(2, range(1, 6)))
        self.until("ignores"); self.play(FadeIn(side[1]), run_time=0.3); self.point(bt.column(3, range(1, 6)))
        self.until("surprises"); self.point(bt.column(1, range(1, 6)))
        self.until("gap"); self.point(bt.column(4, range(1, 6)), inputs=(bt.column(1, range(1, 6)),))
        self.until("known"); self.unpoint(); self.play(FadeIn(verdict), run_time=0.4)
        self.hold()

        # ---- 13. payoff ----
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        pay = VGroup(
            T("Now you can:", 32, SOFT),
            M(r"m_t = \underbrace{\pi_1 m_{t-1} + \pi_2 z_{t-1}}_{\text{anticipated}} + \underbrace{v_t}_{\text{surprise}}", size=50),
            T("In Lucas's world only the surprise moves output.", 32, OK),
            T("Next: can a central bank design its rule from a regression?", 30, ACCENT)).arrange(DOWN, buff=0.45)
        pay.move_to(DOWN * 0.5)
        self.play(FadeIn(pay[0]), FadeIn(pay[1]), run_time=0.6)
        self.until("only"); self.play(FadeIn(pay[2]), run_time=0.4)
        self.until("Next"); self.play(FadeIn(pay[3]), run_time=0.4)
        self.hold(0.8)


class Rule(Lesson):
    """C2 (note §3.1–3.4, lab lesson 2 Watch screen, lecture 1.4 clip 2). Illustrative.
    Regression (Walsh eq. 1.3) y = y0 + a0 m + a1 m₋₁ + c1 z + c2 z₋₁ + u with a0 = 2, a1 = −1, c1 = 1, c2 = 2.
    Goal E[(k + e)²] = k² + E[e²], e = ±1: k = 2 → 5, 1 → 2, 0 → 1. Rule π₁ = −a1/a0 = 0.5, π₂ = −c2/a0 = −1 (eq. 1.4).
    Quarter 2: m1 = 2, z1 = −2 → 2m − 6 = 0 → m = 3. Under the rule y − y0 = c1 z + u + a0 v; with z = −2, −1, 1, 2, 0,
    v = 1, −1, 2, −1, 0, u = 0: 0, −3, 5, 0, 0 → 34/5 = 6.8; money held at 2: 0, −3, 1, 6, 6 → 82/5 = 16.4; floor (v = 0) 10/5 = 2.
    Sources: Walsh ch. 1 §1.3.3 pp. 14–15; slide 15; Verbeek app. B p. 460."""
    TITLE = "A rule from a regression"
    REF = "1.4 c2"
    STEPS = [
        "Puzzle: can a bank read its best money rule off a regression, with no theory?",
        "The estimated regression (Walsh eq. 1.3), with illustrative estimates.",
        "Goal: a small average squared miss. Aim the part you control at zero.",
        "Split the miss: what the bank can foresee (k) and what it can't (e).",
        "Set the foreseeable part to zero and solve for money: a feedback rule.",
        "Our estimates give π₁ = 0.5 and π₂ = −1: the rule of clip 1.",
        "Pause: money was 2 and the news −2 last quarter. What money now?",
        "Foreseeable part 2m − 6 = 0 gives m = 3; the rule says 3 too.",
        "Put the rule into the regression: all the history cancels.",
        "Five quarters: miss = news + 2 × control error. Average square 6.8.",
        "Money held at 2 scores 16.4. With perfect control the floor is 2.",
        "No theory needed? Only if the four estimates stay put when the rule changes.",
        "Now you can read a rule off a regression. Next: Sargent's twist.",
    ]
    SAY = [
        "In topic one point three, money helped predict output. So here's a tempting shortcut. Estimate how output responds "
        "to money, and read off the best money rule. No theory of wages, prices or expectations. Can that work?",
        "Here's the estimated regression, Walsh's equation one point three. Output depends on money this quarter, money last "
        "quarter, news this quarter, news last quarter, and a shock, you. Say the estimates are: ay zero is two, ay one is "
        "minus one, see one is one, and see two is two.",
        "The goal: keep output close to normal. Measure the miss by its average square: the variance around why zero. Say the "
        "miss is k, which the bank picks, plus a shock of plus or minus one. Aim at k equals two: the squares are nine and one, "
        "average five. Aim at one: four and zero, average two. Aim at zero: one and one, average one. Best: aim the part you "
        "control at zero, and live with the shock.",
        "The bank sets money at the start of the quarter. Reorder the terms. Last quarter's money and news are known by then, so "
        "together with this quarter's money, this part can be foreseen. That's the bank's k. This quarter's news and the shock "
        "are not known yet. They're the shock part.",
        "So set the foreseeable part to zero. Move the history terms to the right. Divide by ay zero. That's a feedback rule: "
        "pie one is minus ay one over ay zero, and pie two is minus see two over ay zero. Add the control error, vee, and it's "
        "Walsh's equation one point four.",
        "With our estimates, pie one is minus, minus one over two: one half. Pie two is minus two over two: minus one. That's "
        "exactly the rule from the first clip. It leans against bad news.",
        "Pause and predict. Last quarter, money was two, and the news was minus two. What money should the bank set now? "
        "Three seconds.",
        "The foreseeable part is two m, minus two, minus four. That's zero when m is three. And the rule says one plus two: "
        "three. The same answer.",
        "Now put the rule into the regression. Last quarter's money cancels. Last quarter's news cancels. What's left: this "
        "quarter's news, the shock, and the bank's own control error, times ay zero.",
        "Try five quarters, with the shock you set to zero, and the surprises from the first clip. The miss is the news plus two "
        "times the control error: zero, minus three, five, zero, zero. The average square: thirty four over five, six point eight.",
        "Is that good? A bank that just held money at two would miss by zero, minus three, one, six and six: an average square "
        "of sixteen point four. And with no control errors at all, the floor is two: the news nobody sees coming.",
        "Notice what the recipe used: a goal and four estimated numbers. No theory of how money works. The catch: it assumes "
        "these four numbers stay put when the rule changes. In a Lucas world only surprises matter, and what counts as a "
        "surprise depends on the rule. So that assumption is far from safe.",
        "Now you can read a feedback rule off a regression, and say what it quietly assumes. Next: Sargent's twist. A world "
        "where the rule does nothing can produce exactly the same regression.",
    ]

    def construct(self):
        self.begin()
        # ---- numbers (checked) ----
        a0, a1, c1, c2 = 2, -1, 1, 2
        p1, p2 = -a1 / a0, -c2 / a0
        assert (p1, p2) == (0.5, -1)
        assert [((k + 1) ** 2 + (k - 1) ** 2) / 2 for k in (2, 1, 0)] == [5, 2, 1]
        zs = [0, -2, -1, 1, 2, 0]                                   # z0..z5
        ms = [2, 2, 2, 4, 0, -2]                                    # m0..m5 (clip 1)
        vs = [1, -1, 2, -1, 0]
        yr = [a0 * ms[t] + a1 * ms[t - 1] + c1 * zs[t] + c2 * zs[t - 1] for t in range(1, 6)]
        assert yr == [0, -3, 5, 0, 0] and yr == [c1 * zs[t] + a0 * vs[t - 1] for t in range(1, 6)]
        yc = [a0 * 2 + a1 * 2 + c1 * zs[t] + c2 * zs[t - 1] for t in range(1, 6)]
        assert yc == [0, -3, 1, 6, 6]
        assert sum(x * x for x in yr) / 5 == 6.8 and sum(x * x for x in yc) / 5 == 16.4
        assert sum(zs[t] ** 2 for t in range(1, 6)) / 5 == 2
        assert p1 * 2 + p2 * (-2) == 3 and (2 + 4) / 2 == 3

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        rec = self.card("from topic 1.3", T("Money's past helps predict output.", 30))
        rec.move_to(UP * 1.2)
        short = VGroup(T("estimate how output responds to money", 30), M(r"\Downarrow", size=48, color=SOFT),
                       T("read off the best money rule", 30, ACCENT)).arrange(DOWN, buff=0.25).move_to(DOWN * 0.8)
        q1 = T("No theory of wages, prices or expectations. Can that work?", 32, WARM).move_to(DOWN * 2.9)
        self.until("money"); self.play(FadeIn(rec), run_time=0.4); self.point(rec)
        self.until("shortcut"); self.unpoint(); self.play(FadeIn(short[0]), run_time=0.4)
        self.until("rule"); self.play(FadeIn(short[1]), FadeIn(short[2]), run_time=0.4); self.point(short[2])
        self.until("theory"); self.unpoint(); self.play(FadeIn(q1), run_time=0.4)
        self.hold()

        # ---- 2. the regression ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.4)
        REG = ["y_t", "=", "y_0", "+", "a_0 m_t", "+", "a_1 m_{t-1}", "+", "c_1 z_t", "+", "c_2 z_{t-1}", "+", "u_t"]
        reg = M(*REG, size=54).move_to(UP * 1.0)
        rsrc = T("Walsh eq. 1.3 (slide 15 writes a₂, a₃ for c₁, c₂)", 22, SOFT).next_to(reg, UP, buff=0.35)
        est = M(r"a_0 = 2", r",\quad", r"a_1 = -1", r",\quad", r"c_1 = 1", r",\quad", r"c_2 = 2", size=46, color=ACCENT)
        est.move_to(DOWN * 1.2)
        etag = T("illustrative estimates", 24, SOFT).next_to(est, DOWN, buff=0.3)
        self.until("regression"); self.play(Write(reg), FadeIn(rsrc), run_time=1.0)
        self.until("money"); self.point(reg[4])
        self.until("last"); self.point(reg[6])
        self.until("news"); self.point(reg[8])
        self.until("news", 2); self.point(reg[10])
        self.until("shock"); self.point(reg[12])
        self.until("estimates"); self.unpoint(); self.play(FadeIn(est), FadeIn(etag), run_time=0.5)
        self.hold()

        # ---- 3. the goal ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.4)
        goal = M(r"\text{goal: small }", r"E\big[(y_t - y_0)^2\big]", size=46).move_to(UP * 1.75)
        miss = M(r"y_t - y_0 = k + e,\quad e = \pm 1", size=40).move_to(np.array([3.6, 0.5, 0]))
        tb = Table([["k", "(k+1)^2", "(k-1)^2", r"\text{avg}"], ["2", "", "", ""], ["1", "", "", ""], ["0", "", "", ""]],
                   widths=[0.9, 1.7, 1.7, 1.2], row_h=0.75, size=40, head_size=34)
        tb.shift(UP * (0.75 - tb.cells[0][0].get_y()) + RIGHT * (-3.2 - tb.get_x()))
        for r in (1, 2, 3):
            tb.cells[r][0].set_opacity(0)
        law = M(r"E\big[(k+e)^2\big]", "=", "k^2", r"\quad+\quad", r"E[e^2]", size=44).move_to(np.array([3.4, -1.6, 0]))
        lawlab = VGroup(T("you control", 22, ACCENT).next_to(law[2], DOWN, buff=0.3),
                        T("shock: stays", 22, SOFT).next_to(law[4], DOWN, buff=0.3))
        self.play(FadeIn(goal), run_time=0.4)
        self.until("square"); self.point(goal[1])
        self.until("miss", 2); self.unpoint(); self.play(FadeIn(miss), FadeIn(tb), run_time=0.5)

        def put(t, r, c, tex, color=INK):
            cell = t.make(r, c, tex, color=color)
            self.play(FadeIn(cell), run_time=0.25)
            t.put(r, c, cell); self.add(cell)
            return cell

        self.until("Aim"); self.play(tb.cells[1][0].animate.set_opacity(1), run_time=0.25)
        n9 = put(tb, 1, 1, "9"); n1 = put(tb, 1, 2, "1")
        self.until("five"); f5 = put(tb, 1, 3, "5", WARM); self.point(f5, inputs=(n9, n1))
        self.until("Aim", 2); self.unpoint(); self.play(tb.cells[2][0].animate.set_opacity(1), run_time=0.25)
        n4 = put(tb, 2, 1, "4"); n0 = put(tb, 2, 2, "0")
        self.until("average", 3); f2 = put(tb, 2, 3, "2", WARM); self.point(f2, inputs=(n4, n0))
        self.until("Aim", 3); self.unpoint(); self.play(tb.cells[3][0].animate.set_opacity(1), run_time=0.25)
        o1 = put(tb, 3, 1, "1"); o2 = put(tb, 3, 2, "1")
        self.until("average", 4); f1 = put(tb, 3, 3, "1", OK); self.point(f1, inputs=(o1, o2))
        self.until("Best"); self.point(tb.row(3))
        self.play(FadeIn(law), run_time=0.5)
        self.until("control", 1); self.play(FadeIn(lawlab[0]), run_time=0.3); self.point(law[2])
        self.until("live"); self.play(FadeIn(lawlab[1]), run_time=0.3); self.point(law[4])
        self.hold()

        # ---- 4. split the miss ----
        self.unpoint()
        self.play(*self.step(4), *self.clear_but(), run_time=0.4)
        reg = M(*REG, size=50).move_to(UP * 1.2)
        self.play(FadeIn(reg), run_time=0.4)
        SPLIT = ["y_t", "-", "y_0", "=", "a_0 m_t", "+", "a_1 m_{t-1}", "+", "c_2 z_{t-1}", "+", "c_1 z_t", "+", "u_t"]
        spl = M(*SPLIT, size=50).move_to(UP * 1.2)
        self.until("Reorder"); self.play(TransformMatchingTex(reg, spl), run_time=1.2)
        self.until("known"); self.point(VGroup(spl[6], spl[8]))
        self.until("foreseen")
        bk = self.brace(VGroup(*spl[4:9]), DOWN, color=ACCENT, label=T("foreseeable: the bank's k", 26, ACCENT))
        self.until("not"); self.unpoint()
        be = self.brace(VGroup(*spl[10:13]), DOWN, color=SOFT, label=T("e", 30, SOFT))
        self.point(VGroup(*spl[10:13]))
        self.hold()

        # ---- 5. solve for money ----
        self.unpoint()
        self.play(*self.step(5), FadeOut(be), run_time=0.4)
        L1 = M("a_0 m_t", "+", "a_1 m_{t-1}", "+", "c_2 z_{t-1}", "=", "0", size=50).move_to(DOWN * 1.3)
        L2 = M("a_0 m_t", "=", "-", "a_1 m_{t-1}", "-", "c_2 z_{t-1}", size=50).move_to(DOWN * 1.3)
        L3 = M("m_t", "=", "-", r"\frac{a_1}{a_0}", "m_{t-1}", "-", r"\frac{c_2}{a_0}", "z_{t-1}", size=50).move_to(DOWN * 1.3)
        L4 = M("m_t", "=", r"\pi_1", "m_{t-1}", "+", r"\pi_2", "z_{t-1}", "+", "v_t", size=50).move_to(DOWN * 1.3)
        defs = M(r"\pi_1 = -\frac{a_1}{a_0}", r",\qquad", r"\pi_2 = -\frac{c_2}{a_0}", size=46, color=ACCENT).move_to(DOWN * 2.95)
        self.until("Set")
        src = VGroup(*spl[4:9]).copy()
        self.play(FadeOut(bk), TransformMatchingShapes(src, L1), run_time=1.0)
        self.until("Move"); self.play(TransformMatchingTex(L1, L2), run_time=1.0)
        self.until("Divide"); self.play(TransformMatchingTex(L2, L3), run_time=1.0)
        self.until("feedback"); self.point(L3)
        self.until("one", 2); self.play(FadeIn(defs[0]), run_time=0.4); self.point(defs[0])
        self.until("two", 1); self.play(FadeIn(defs[1]), FadeIn(defs[2]), run_time=0.4); self.point(defs[2])
        self.until("Add"); self.unpoint(); self.play(TransformMatchingTex(L3, L4), run_time=1.0)
        w14 = T("Walsh eq. 1.4", 22, SOFT).next_to(L4, RIGHT, buff=0.4)
        self.play(FadeIn(w14), run_time=0.3); self.point(L4[8])
        self.hold()

        # ---- 6. numbers ----
        self.unpoint()
        self.play(*self.step(6), *self.clear_but(L4, defs, w14), run_time=0.4)
        self.play(VGroup(L4, w14).animate.move_to(UP * 1.6), defs.animate.move_to(UP * 0.4), run_time=0.6)
        estc = self.card("estimates", M(r"a_0 = 2,\ \ a_1 = -1,\ \ c_2 = 2", size=38, color=ACCENT)).move_to(np.array([-3.4, -1.3, 0]))
        n1 = M(r"\pi_1 = -\frac{-1}{2} = 0.5", size=46).move_to(np.array([2.9, -0.9, 0]))
        n2 = M(r"\pi_2 = -\frac{2}{2} = -1", size=46).move_to(np.array([2.9, -2.4, 0]))
        clip1 = self.card("clip 1's rule", M(r"\pi_1 = 0.5,\ \ \pi_2 = -1", size=38, color=OK)).move_to(np.array([-3.4, -2.9, 0]))
        self.play(FadeIn(estc), run_time=0.4)
        self.until("half"); self.play(Write(n1), run_time=0.8); self.point(n1, inputs=(estc[1][1],))
        self.until("Pie", 2); self.play(Write(n2), run_time=0.8); self.point(n2, inputs=(estc[1][1],))
        self.until("exactly"); self.unpoint(); self.play(FadeIn(clip1), run_time=0.4); self.point(clip1)
        self.hold()

        # ---- 7. pause ----
        self.unpoint()
        self.play(*self.step(7), *self.clear_but(), run_time=0.4)
        regn = M(r"y_t - y_0 = 2m_t - m_{t-1} + z_t + 2z_{t-1} + u_t", size=44).move_to(UP * 1.6)
        last = self.card("last quarter", M(r"m_{t-1} = 2,\quad z_{t-1} = -2", size=40)).move_to(np.array([-3.3, 0.1, 0]))
        ask = M(r"m_t = \ ?", size=56, color=WARM).move_to(np.array([3.3, 0.1, 0]))
        self.play(FadeIn(regn), run_time=0.4)
        self.until("Last"); self.play(FadeIn(last), run_time=0.4); self.point(last[1][1])
        self.until("What"); self.unpoint(); self.play(FadeIn(ask), run_time=0.3)
        self.hold(-0.3)
        self.countdown(3, where=np.array([6.0, -2.6, 0]))

        # ---- 8. answer ----
        self.play(*self.step(8), FadeOut(ask), run_time=0.4)
        A1 = M("2m_t", "-", "2", "-", "4", "=", "0", size=48).move_to(np.array([0, -1.1, 0]))
        A2 = M("m_t", "=", "3", size=48, color=OK).move_to(np.array([0, -1.1, 0]))
        rr = M(r"\text{rule: } 0.5 \times 2 - (-2) = 1 + 2 = 3", size=44).move_to(np.array([0, -2.4, 0]))
        self.until("foreseeable"); self.play(Write(A1), run_time=0.9); self.point(A1, inputs=(last[1][1],))
        self.until("three"); self.unpoint(); self.play(TransformMatchingTex(A1, A2), run_time=0.8); self.point(A2)
        self.until("rule"); self.play(Write(rr), run_time=0.9); self.point(rr, inputs=(last[1][1],))
        self.until("same"); self.point(VGroup(A2, rr))
        self.hold()

        # ---- 9. substitute ----
        self.unpoint()
        self.play(*self.step(9), *self.clear_but(), run_time=0.4)
        rc = self.card("the rule, times a₀", M(r"a_0 m_t = -a_1 m_{t-1} - c_2 z_{t-1} + a_0 v_t", size=40)).move_to(UP * 1.55)
        S1 = M("y_t", "=", "y_0", "+", "a_0 m_t", "+a_1 m_{t-1}", "+c_1 z_t", "+c_2 z_{t-1}", "+u_t", size=46).move_to(DOWN * 0.4)
        S2 = M("y_t", "=", "y_0", "-a_1 m_{t-1}", "-c_2 z_{t-1}", "+a_0 v_t", "+a_1 m_{t-1}", "+c_1 z_t", "+c_2 z_{t-1}", "+u_t",
               size=46).move_to(DOWN * 0.4)
        if S2.width > 12.6:
            S2.scale_to_fit_width(12.6)
        S3 = M("y_t", "=", "y_0", "+c_1 z_t", "+u_t", "+a_0 v_t", size=54, color=INK).move_to(DOWN * 0.4)
        self.play(FadeIn(rc), FadeIn(S1), run_time=0.5)
        self.until("put"); self.point(S1[4], inputs=(rc[1][1],))
        self.unpoint(); self.play(TransformMatchingTex(S1, S2), run_time=1.1)
        cutA = VGroup(*[Line(S2[i].get_corner(DL), S2[i].get_corner(UR), color=BAD, stroke_width=5) for i in (3, 6)])
        cutB = VGroup(*[Line(S2[i].get_corner(DL), S2[i].get_corner(UR), color=BAD, stroke_width=5) for i in (4, 8)])
        self.until("money"); self.play(Create(cutA), run_time=0.5)
        self.until("news"); self.play(Create(cutB), run_time=0.5)
        self.until("left")
        self.play(FadeOut(cutA), FadeOut(cutB), TransformMatchingTex(S2, S3), run_time=1.1)
        wl = T("Walsh p. 15", 22, SOFT).next_to(S3, DOWN, buff=0.35)
        self.play(FadeIn(wl), run_time=0.3)
        self.until("news", 2); self.point(S3[3])
        self.until("shock"); self.point(S3[4])
        self.until("control"); self.point(S3[5])
        self.hold()

        # ---- 10. five quarters ----
        self.unpoint()
        self.play(*self.step(10), *self.clear_but(), run_time=0.4)
        top = M(r"y_t - y_0 = z_t + 2v_t \quad (u_t = 0)", size=40).move_to(np.array([3.4, 1.6, 0]))
        hdr = [["t", "z_t", "v_t", "2v_t", "y_t - y_0"]]
        body = [[str(t), fmt(zs[t]), fmt(vs[t - 1]), "", ""] for t in range(1, 6)]
        qt = Table(hdr + body, widths=[0.7, 1.1, 1.1, 1.1, 1.7], row_h=0.62, size=36, head_size=32)
        qt.shift(UP * (1.6 - qt.cells[0][0].get_y()) + RIGHT * (-3.3 - qt.get_x()))
        vsrc = T("surprises from clip 1", 22, SOFT).next_to(qt.cells[0][2], UP, buff=0.3)
        self.until("Try"); self.play(FadeIn(top), FadeIn(qt), run_time=0.5)
        self.until("surprises"); self.play(FadeIn(vsrc), run_time=0.3); self.point(qt.column(2, range(1, 6)))
        self.until("plus"); self.point(top)
        anims = []
        for r in range(1, 6):
            c = qt.make(r, 3, fmt(2 * vs[r - 1]), color=ACCENT); anims.append(FadeIn(c)); qt.put(r, 3, c); self.add(c)
        self.play(*anims, run_time=0.5)
        self.until("zero", 2)
        anims = []
        for r in range(1, 6):
            c = qt.make(r, 4, fmt(yr[r - 1]), color=WARM); anims.append(FadeIn(c)); qt.put(r, 4, c); self.add(c)
        self.play(*anims, run_time=0.5)
        self.point(qt.column(4, range(1, 6)), inputs=(qt.column(1, range(1, 6)), qt.column(3, range(1, 6))))
        ms_r = M(r"\frac{0 + 9 + 25 + 0 + 0}{5} = \frac{34}{5} = 6.8", size=42).move_to(np.array([3.4, -0.5, 0]))
        self.until("thirty"); self.play(Write(ms_r), run_time=0.9); self.point(ms_r, inputs=(qt.column(4, range(1, 6)),))
        self.hold()

        # ---- 11. compare ----
        self.unpoint()
        self.play(*self.step(11), *self.clear_but(), run_time=0.4)
        ax0 = np.array([-3.4, -2.6, 0])
        scale = 0.32
        bars, labs = VGroup(), VGroup()
        items = [("money held at 2", 16.4, BAD), ("the rule", 6.8, WARM), ("perfect control (v = 0)", 2.0, OK)]
        for i, (name, val, col) in enumerate(items):
            b = Rectangle(width=val * scale, height=0.6, fill_color=col, fill_opacity=0.85, stroke_width=0)
            b.move_to(ax0 + np.array([val * scale / 2, 3.2 - i * 1.45, 0]))
            l1 = T(name, 26, SOFT).next_to(b, UP, buff=0.12).align_to(b, LEFT)
            l2 = M(fmt(val), size=40, color=col).next_to(b, RIGHT, buff=0.2)
            bars.add(b); labs.add(VGroup(l1, l2))
        held = M(r"y_t - y_0:\ 0, -3, 1, 6, 6", size=34, color=SOFT).move_to(np.array([3.6, 1.0, 0]))
        held.next_to(labs[0][1], RIGHT, buff=0.6)
        ruleb = VGroup(bars[1], labs[1])
        self.add(ruleb)
        self.play(FadeIn(ruleb), run_time=0.3)
        self.until("held"); self.play(GrowFromEdge(bars[0], LEFT), FadeIn(labs[0]), run_time=0.7)
        self.until("zero"); self.play(FadeIn(held), run_time=0.3); self.point(held)
        self.until("sixteen"); self.point(labs[0][1], inputs=(held,))
        self.until("floor"); self.unpoint(); self.play(GrowFromEdge(bars[2], LEFT), FadeIn(labs[2]), run_time=0.7)
        self.point(labs[2][1])
        self.until("nobody"); self.point(labs[2][0])
        self.hold()

        # ---- 12. no theory needed? ----
        self.unpoint()
        self.play(*self.step(12), *self.clear_but(), run_time=0.4)
        used = VGroup(T("The recipe used:", 30, SOFT), M(r"\text{a goal} \ +\ a_0, a_1, c_1, c_2", size=46)).arrange(DOWN, buff=0.25)
        used.move_to(UP * 1.5)
        nothe = T("No theory of how money affects the economy (Walsh p. 15).", 28).next_to(used, DOWN, buff=0.35)
        catch = self.card("the key assumption (Walsh p. 15)",
                          T("a₀, a₁, c₁, c₂ stay the same when the rule changes", 30, WARM)).move_to(DOWN * 1.0)
        lucasc = T("Lucas world: only surprises matter, and a surprise depends on the rule.", 28, ACCENT).move_to(DOWN * 2.7)
        self.until("used"); self.play(FadeIn(used), run_time=0.5); self.point(used[1])
        self.until("theory"); self.unpoint(); self.play(FadeIn(nothe), run_time=0.4)
        self.until("catch"); self.play(FadeIn(catch), run_time=0.4); self.point(catch[1][1])
        self.until("Lucas"); self.unpoint(); self.play(FadeIn(lucasc), run_time=0.4)
        self.until("safe"); self.point(catch)
        self.hold()

        # ---- 13. payoff ----
        self.unpoint()
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        pay = VGroup(
            T("Now you can:", 32, SOFT),
            M(r"\pi_1 = -\frac{a_1}{a_0},\quad \pi_2 = -\frac{c_2}{a_0}\quad \Rightarrow\quad y_t = y_0 + c_1 z_t + u_t + a_0 v_t", size=46),
            T("...if the estimates survive a change of rule.", 30, WARM),
            T("Next: Sargent. A rule that does nothing, the same regression.", 30, ACCENT)).arrange(DOWN, buff=0.45)
        pay.move_to(DOWN * 0.5)
        self.play(FadeIn(pay[0]), FadeIn(pay[1]), run_time=0.6)
        self.until("assumes"); self.play(FadeIn(pay[2]), run_time=0.4)
        self.until("Next"); self.play(FadeIn(pay[3]), run_time=0.4)
        self.hold(0.8)


class Equivalence(Lesson):
    """C3 (note §4.1–4.5, lab lesson 3 Watch screen, lecture 1.4 clip 3). Illustrative.
    World L (Walsh eq. 1.5): y = y0 + d0 v + d1 z + d2 z₋₁ + u with d0 = 2, d1 = 1, d2 = 0. Rule π₁ = 0.5, π₂ = −1:
    v = m − π₁m₋₁ − π₂z₋₁ → eq. 1.6 y = y0 + d0 m − d0π₁ m₋₁ + d1 z + (d2 − d0π₂) z₋₁ + u; map a0 = 2, a1 = −1, c1 = 1, c2 = 2
    (clip 2's estimates). Five quarters (m₋₁ 2,2,2,4,0; m 2,2,4,0,−2; z₋₁ 0,−2,−1,1,2; z −2,−1,1,2,0; v 1,−1,2,−1,0): K = L =
    0, −3, 5, 0, 0. Rule 6.8 in both; money held at 2: K 16.4, L 2. Exam: A 1,1,−1,−1; v 1,−1,1,−1; m 2,0,0,−2; y 2,−2,2,−2
    → Σmy 8, Σm² 8, slope 1. Sources: Walsh ch. 1 pp. 15–16; slide 15; 2018 exam Q1(c)."""
    TITLE = "Two worlds, one regression"
    REF = "1.4 c3"
    STEPS = [
        "Puzzle: could a world where the rule does nothing give the same regression?",
        "World L (Walsh eq. 1.5): only the money surprise moves output.",
        "The data show money, not surprises: v = m − π₁m₋₁ − π₂z₋₁.",
        "Substitute the surprise into world L.",
        "Multiply out and collect: Walsh's eq. 1.6. Money is back in.",
        "Same form as eq. 1.3: read off each coefficient.",
        "Pause: d₀ = 2, d₂ = 0, π₂ = −1. What c₂ will the regression find?",
        "c₂ = 0 − 2 × (−1) = 2. All four match clip 2's estimates.",
        "Five quarters: world K and world L give the same output, row by row.",
        "Tempting: money is significant, so the rule works? Not so fast.",
        "Same past, opposite advice: money held at 2 scores 16.4 in K, 2 in L.",
        "Exam 2018 Q1(c): a significant m is no proof. Slope 8/8 = 1.",
        "Now you can show why the data can't tell the two worlds apart.",
    ]
    SAY = [
        "In the last clip, a regression found ay zero two, ay one minus one, see one one, and see two two. And the recipe said: "
        "follow the rule. Here's the puzzle. Could a world where the rule does nothing at all give exactly the same regression?",
        "Meet world L, Lucas's world: Walsh's equation one point five. Output depends on the money surprise, vee, on news this "
        "quarter and last quarter, and on the shock. There's no money term at all, only the surprise. Say dee zero is two, "
        "dee one is one, and dee two is zero.",
        "But an econometrician can't see surprises. She sees money. The rule from clip one says what the surprise is: money, "
        "minus the rule's part. That's pie one times last quarter's money, and pie two times last quarter's news.",
        "So substitute. Wherever world L has vee, put money minus the rule's part.",
        "Multiply out the bracket: dee zero times each term. Then collect the two terms in last quarter's news. That's Walsh's "
        "equation one point six. Money is back in, this quarter and last quarter, even though only surprises matter.",
        "Put it next to the regression from clip two. Same variables, same shock. So read off each coefficient. Ay zero is "
        "dee zero. Ay one is minus dee zero pie one. See one is dee one. And see two is dee two, minus dee zero pie two.",
        "Pause and predict. Dee zero is two, dee two is zero, and the rule's pie two is minus one. What see two will the "
        "regression find? Three seconds.",
        "See two is zero, minus two times minus one: two. And the rest: ay zero is two, ay one is minus two times a half, "
        "minus one, and see one is one. Exactly the estimates from clip two.",
        "Check it on the five quarters from clips one and two. World K computes output from money: two m, minus last m, plus "
        "z, plus two times last z. World L uses only the surprise: two vee, plus z. Zero, minus three, five, zero, zero, in "
        "both columns. Quarter three: eight minus two plus one minus two is five; two times two plus one is five.",
        "Tempting conclusion: money's coefficients are clearly not zero, so systematic policy works. But world L produced "
        "exactly those coefficients, with the same shock, you. Both equations fit the data equally well. Walsh calls them "
        "observationally equivalent.",
        "Does it matter which world is true? Yes. With the rule, both worlds score six point eight. Now hold money at two, "
        "and everyone knows it. In world K the score jumps to sixteen point four. In world L every surprise is zero, so only "
        "the news is left: two. The rule helps in world K, and hurts in world L.",
        "The twenty eighteen exam asks: if money is significant, does anticipated policy matter? Write the surprise as money "
        "minus its anticipated part, A. Money shows up with coefficient dee zero. Four quarters: the products add to eight, "
        "the squares to eight, so the slope is one. Yet quarters one and three have opposite A, and the same output.",
        "Now you can show why the data can't tell systematic policy from surprises: under one rule, both worlds give the same "
        "numbers. And notice: in world L, ay one and see two contain the rule's pie one and pie two. Change the rule, and "
        "they change. That's the Lucas critique: next.",
    ]

    def construct(self):
        self.begin()
        # ---- numbers (checked) ----
        d0, d1, d2, p1, p2 = 2, 1, 0, 0.5, -1
        a0, a1, c1, c2 = d0, -d0 * p1, d1, d2 - d0 * p2
        assert (a0, a1, c1, c2) == (2, -1, 1, 2)
        zs = [0, -2, -1, 1, 2, 0]
        ms = [2, 2, 2, 4, 0, -2]
        vs = [1, -1, 2, -1, 0]
        yK = [a0 * ms[t] + a1 * ms[t - 1] + c1 * zs[t] + c2 * zs[t - 1] for t in range(1, 6)]
        yL = [d0 * vs[t - 1] + d1 * zs[t] + d2 * zs[t - 1] for t in range(1, 6)]
        assert yK == yL == [0, -3, 5, 0, 0]
        for t in range(1, 6):
            assert ms[t] == p1 * ms[t - 1] + p2 * zs[t - 1] + vs[t - 1]
        assert sum(x * x for x in yK) / 5 == 6.8
        assert sum((2 + zs[t] + 2 * zs[t - 1]) ** 2 for t in range(1, 6)) / 5 == 16.4
        assert sum(zs[t] ** 2 for t in range(1, 6)) / 5 == 2
        A, V = [1, 1, -1, -1], [1, -1, 1, -1]
        mm = [a + b for a, b in zip(A, V)]
        yy = [2 * b for b in V]
        assert sum(a * b for a, b in zip(mm, yy)) == 8 and sum(a * a for a in mm) == 8

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        rec = self.card("from clip 2: the regression found",
                        M(r"a_0 = 2,\ \ a_1 = -1,\ \ c_1 = 1,\ \ c_2 = 2", size=42, color=ACCENT)).move_to(UP * 1.3)
        fol = M(r"\Rightarrow\ \text{follow the rule } \pi_1 = 0.5,\ \pi_2 = -1", size=40).move_to(DOWN * 0.3)
        q1 = T("Could a world where the rule does nothing give the same regression?", 30, WARM).move_to(DOWN * 2.2)
        self.until("regression"); self.play(FadeIn(rec), run_time=0.4); self.point(rec[1][1])
        self.until("follow"); self.unpoint(); self.play(FadeIn(fol), run_time=0.4)
        self.until("puzzle"); self.play(FadeIn(q1), run_time=0.4)
        self.until("nothing"); self.point(q1)
        self.hold()

        # ---- 2. world L ----
        self.unpoint()
        self.play(*self.step(2), *self.clear_but(), run_time=0.4)
        WL = ["y_t", "=", "y_0", "+", "d_0 v_t", "+", "d_1 z_t", "+", "d_2 z_{t-1}", "+", "u_t"]
        wl = M(*WL, size=56).move_to(UP * 1.0)
        wsrc = T("world L: Walsh eq. 1.5 (slide 15)", 24, SOFT).next_to(wl, UP, buff=0.4)
        nom = M(r"\text{no } m_t,\ \text{no } m_{t-1}\text{: only the surprise}", size=40, color=WARM).move_to(DOWN * 0.6)
        dv = M(r"d_0 = 2,\quad d_1 = 1,\quad d_2 = 0", size=46, color=ACCENT).move_to(DOWN * 1.9)
        dtag = T("illustrative", 22, SOFT).next_to(dv, DOWN, buff=0.25)
        self.until("world"); self.play(Write(wl), FadeIn(wsrc), run_time=1.0)
        self.until("surprise"); self.point(wl[4])
        self.until("news"); self.point(wl[6])
        self.until("last"); self.point(wl[8])
        self.until("shock"); self.point(wl[10])
        self.until("only"); self.play(FadeIn(nom), run_time=0.3); self.point(wl[4])
        self.until("Say"); self.unpoint(); self.play(FadeIn(dv), FadeIn(dtag), run_time=0.5)
        self.hold()

        # ---- 3. the surprise in money terms ----
        self.play(*self.step(3), FadeOut(nom), FadeOut(wsrc), FadeOut(dtag), run_time=0.4)
        self.play(wl.animate.move_to(UP * 1.9), dv.animate.scale(0.8).move_to(np.array([0, -3.0, 0])), run_time=0.5)
        rule = self.card("the rule (clip 1)", M(r"m_t = \pi_1 m_{t-1} + \pi_2 z_{t-1} + v_t", size=40)).move_to(np.array([-3.3, 0.1, 0]))
        VV = ["v_t", "=", "m_t", "-", r"\pi_1 m_{t-1}", "-", r"\pi_2 z_{t-1}"]
        vv = M(*VV, size=52).move_to(np.array([0, -1.8, 0]))
        sees = T("the data: m, z, y", 28, SOFT).move_to(np.array([3.4, 0.1, 0]))
        self.until("sees"); self.play(FadeIn(sees), run_time=0.3)
        self.until("rule"); self.play(FadeIn(rule), run_time=0.4); self.point(rule[1][1])
        self.until("minus"); self.unpoint(); self.play(Write(vv), run_time=0.9)
        self.until("pie"); self.point(vv[4])
        self.until("news"); self.point(vv[6])
        self.hold()

        # ---- 4. substitute ----
        self.unpoint()
        self.play(*self.step(4), FadeOut(rule), FadeOut(sees), run_time=0.4)
        S1 = ["y_t", "=", "y_0", "+", "d_0", r"\big[", "m_t", "-", r"\pi_1 m_{t-1}", "-", r"\pi_2 z_{t-1}", r"\big]",
              "+", "d_1 z_t", "+", "d_2 z_{t-1}", "+", "u_t"]
        s1 = M(*S1, size=46).move_to(UP * 0.4)
        if s1.width > 12.8:
            s1.scale_to_fit_width(12.8)
        self.until("substitute")
        self.play(wl.animate.move_to(UP * 0.4), run_time=0.4)
        brk = VGroup(*vv[2:7]).copy()
        self.play(TransformMatchingTex(wl, s1), ReplacementTransform(brk, VGroup(*s1[6:11])), run_time=1.2)
        self.until("money"); self.point(VGroup(*s1[5:12]), inputs=(VGroup(*vv[2:7]),))
        self.hold()

        # ---- 5. multiply out, collect ----
        self.unpoint()
        self.play(*self.step(5), FadeOut(vv), run_time=0.4)
        S2 = ["y_t", "=", "y_0", "+", "d_0 m_t", "-", r"d_0\pi_1 m_{t-1}", "-", r"d_0\pi_2 z_{t-1}", "+", "d_1 z_t", "+",
              "d_2 z_{t-1}", "+", "u_t"]
        s2 = M(*S2, size=46).move_to(UP * 0.4)
        if s2.width > 12.8:
            s2.scale_to_fit_width(12.8)
        S3 = ["y_t", "=", "y_0", "+", "d_0 m_t", "-", r"d_0\pi_1 m_{t-1}", "+", "d_1 z_t", "+", r"(d_2 - d_0\pi_2)\, z_{t-1}",
              "+", "u_t"]
        s3 = M(*S3, size=46).move_to(UP * 0.4)
        if s3.width > 12.8:
            s3.scale_to_fit_width(12.8)
        self.until("Multiply"); self.play(TransformMatchingTex(s1, s2), run_time=1.2)
        self.until("collect"); self.point(VGroup(s2[8], s2[12]))
        self.unpoint(); self.play(TransformMatchingTex(s2, s3), run_time=1.2)
        w16 = T("Walsh eq. 1.6", 24, SOFT).next_to(s3, DOWN, buff=0.4)
        self.until("six"); self.play(FadeIn(w16), run_time=0.3); self.point(s3)
        self.until("Money"); self.point(VGroup(s3[4], s3[6]))
        self.hold()

        # ---- 6. same form: the map ----
        self.unpoint()
        self.play(*self.step(6), FadeOut(w16), FadeOut(dv), run_time=0.4)
        self.play(s3.animate.scale(0.9).move_to(UP * 2.0), run_time=0.5)
        R13 = ["y_t", "=", "y_0", "+", "a_0 m_t", "+", "a_1 m_{t-1}", "+", "c_1 z_t", "+", "c_2 z_{t-1}", "+", "u_t"]
        r13 = M(*R13, size=42).move_to(UP * 0.95)
        r13.align_to(s3, LEFT)
        rlab = T("clip 2 (eq. 1.3)", 20, SOFT).next_to(r13, RIGHT, buff=0.3)
        mt = Table([[r"\text{eq. 1.3}", r"\text{world L gives}", r"\text{numbers}"],
                    ["a_0", "", ""], ["a_1", "", ""], ["c_1", "", ""], ["c_2", "", ""]],
                   widths=[1.8, 3.4, 3.6], row_h=0.62, size=38, head_size=30)
        mt.shift(UP * (-0.1 - mt.cells[0][0].get_y()) + RIGHT * (0 - mt.get_x()))
        for r in range(1, 5):
            mt.cells[r][0].set_opacity(0)
        self.until("Put"); self.play(FadeIn(r13), FadeIn(rlab), run_time=0.5)
        self.until("variables"); self.point(VGroup(r13, s3))
        self.until("shock"); self.point(VGroup(r13[12], s3[11]))
        self.until("read"); self.unpoint(); self.play(FadeIn(mt), run_time=0.4)
        gives = ["d_0", r"-d_0\pi_1", "d_1", r"d_2 - d_0\pi_2"]
        src = [s3[4], s3[6], s3[8], s3[10]]
        cues = [("Ay", 1), ("Ay", 2), ("See", 1), ("See", 2)]
        for r in range(1, 5):
            w, k = cues[r - 1]
            self.until(w, k)
            self.play(mt.cells[r][0].animate.set_opacity(1), run_time=0.2)
            c = mt.make(r, 1, gives[r - 1], color=ACCENT)
            self.play(FadeIn(c), run_time=0.3); mt.put(r, 1, c); self.add(c)
            self.point(c, inputs=(src[r - 1],))
        self.hold()

        # ---- 7. pause ----
        self.unpoint()
        self.play(*self.step(7), FadeOut(r13), FadeOut(rlab), run_time=0.4)
        vals = self.card("world L and the rule", M(r"d_0 = 2,\ d_1 = 1,\ d_2 = 0;\ \ \pi_1 = 0.5,\ \pi_2 = -1", size=34))
        vals.move_to(np.array([-2.3, 0.95, 0]))
        ask = M(r"c_2 = \ ?", size=40, color=WARM).move_to(mt.cells[4][2].get_center())
        self.play(FadeIn(vals), run_time=0.4)
        self.until("Dee"); self.point(vals[1][1])
        self.until("What"); self.unpoint(); self.play(FadeIn(ask), run_time=0.3)
        self.hold(-0.3)
        self.countdown(3, where=np.array([6.0, -2.6, 0]))

        # ---- 8. answer: the map's numbers ----
        self.play(*self.step(8), FadeOut(ask), run_time=0.4)
        nums = ["2", r"-2 \times 0.5 = -1", "1", r"0 - 2 \times (-1) = 2"]
        cells = {}
        for r, cue in ((4, ("See", 1)), (1, ("rest", 1)), (2, ("half", 1)), (3, ("See", 2))):
            self.until(*cue)
            c = mt.make(r, 2, nums[r - 1], color=WARM, size=34); self.play(FadeIn(c), run_time=0.3)
            mt.put(r, 2, c); self.add(c); cells[r] = c
            self.point(c, inputs=(mt.cells[r][1], vals[1][1]))
        est = self.card("clip 2's estimates", M(r"2,\ -1,\ 1,\ 2", size=40, color=OK)).move_to(np.array([4.6, 0.95, 0]))
        self.until("Exactly"); self.unpoint()
        self.play(FadeIn(est), run_time=0.5)
        self.point(mt.column(2, range(1, 5)), inputs=(est[1][1],))
        self.hold()

        # ---- 9. five quarters ----
        self.unpoint()
        self.play(*self.step(9), *self.clear_but(), run_time=0.4)
        hdr = [["t", "m_{t-1}", "m_t", "z_{t-1}", "z_t", "v_t", r"\text{K}", r"\text{L}"]]
        body = [[str(t), fmt(ms[t - 1]), fmt(ms[t]), fmt(zs[t - 1]), fmt(zs[t]), fmt(vs[t - 1]), "", ""] for t in range(1, 6)]
        qt = Table(hdr + body, widths=[0.7, 1.3, 1.1, 1.3, 1.1, 1.1, 1.2, 1.2], row_h=0.6, size=34, head_size=30)
        qt.shift(UP * (1.75 - qt.cells[0][0].get_y()) + RIGHT * (-1.2 - qt.get_x()))
        fK = M(r"\text{K: } 2m_t - m_{t-1} + z_t + 2z_{t-1}", size=34, color=ACCENT).move_to(np.array([0, -2.0, 0]))
        fL = M(r"\text{L: } 2v_t + z_t", size=34, color=WARM).move_to(np.array([0, -2.0, 0]))
        VGroup(fK, fL).arrange(RIGHT, buff=0.8).move_to(np.array([-1.2, -2.0, 0]))
        self.until("Check"); self.play(FadeIn(qt), run_time=0.5)
        self.until("money"); self.play(FadeIn(fK), run_time=0.3); self.point(fK)
        anims = []
        for r in range(1, 6):
            c = qt.make(r, 6, fmt(yK[r - 1]), color=ACCENT); anims.append(FadeIn(c)); qt.put(r, 6, c); self.add(c)
        self.play(*anims, run_time=0.5)
        self.until("surprise"); self.play(FadeIn(fL), run_time=0.3); self.point(fL)
        anims = []
        for r in range(1, 6):
            c = qt.make(r, 7, fmt(yL[r - 1]), color=WARM); anims.append(FadeIn(c)); qt.put(r, 7, c); self.add(c)
        self.play(*anims, run_time=0.5)
        self.until("Zero"); self.point(VGroup(qt.column(6, range(1, 6)), qt.column(7, range(1, 6))))
        r3 = M(r"t = 3:\quad 8 - 2 + 1 - 2 = 5, \qquad 2 \times 2 + 1 = 5", size=34).move_to(np.array([-1.2, -2.8, 0]))
        self.until("three", 2); self.play(FadeIn(r3), run_time=0.4)
        self.point(VGroup(qt.cells[3][6], qt.cells[3][7]), inputs=(qt.row(3),))
        self.hold()

        # ---- 10. tempting conclusion ----
        self.unpoint()
        self.play(*self.step(10), *self.clear_but(), run_time=0.4)
        wrong = T("a₀, a₁ clearly not zero  ⇒  systematic policy works", 32).move_to(UP * 1.5)
        x = Line(wrong.get_left(), wrong.get_right(), color=BAD, stroke_width=6)
        why = M(r"\text{world L: } a_0 = d_0,\quad a_1 = -d_0\pi_1", size=42, color=ACCENT).move_to(UP * 0.2)
        oe = self.card("observationally equivalent (Walsh p. 15)",
                       M(r"\text{same variables, same error } u_t\text{: both fit the data equally well}", size=38)).move_to(DOWN * 1.7)
        self.until("Tempting"); self.play(FadeIn(wrong), run_time=0.4)
        self.until("But"); self.play(Create(x), run_time=0.4); self.play(FadeIn(why), run_time=0.4); self.point(why)
        self.until("shock"); self.unpoint()
        self.until("Both"); self.play(FadeIn(oe), run_time=0.4)
        self.until("observationally"); self.point(oe)
        self.hold()

        # ---- 11. opposite advice ----
        self.unpoint()
        self.play(*self.step(11), *self.clear_but(), run_time=0.4)
        at = Table([[r"\text{policy}", r"\text{world K}", r"\text{world L}"],
                    [r"\text{the rule}", "", ""], [r"\text{money held at 2}", "", ""]],
                   widths=[4.6, 2.6, 2.6], row_h=0.9, size=44, head_size=34)
        at.shift(UP * (1.6 - at.cells[0][0].get_y()) + RIGHT * (0 - at.get_x()))
        held = M(r"\text{L: } v_t = 2 - 2 = 0 \ \Rightarrow\ y_t - y_0 = z_t:\ -2, -1, 1, 2, 0", size=34, color=SOFT)
        held.move_to(DOWN * 1.6)
        self.play(FadeIn(at), run_time=0.4)
        self.until("rule")
        c1_ = at.make(1, 1, "6.8", color=INK); c2_ = at.make(1, 2, "6.8", color=INK)
        self.play(FadeIn(c1_), FadeIn(c2_), run_time=0.3); at.put(1, 1, c1_); at.put(1, 2, c2_); self.add(c1_, c2_)
        self.point(at.row(1))
        self.until("hold"); self.point(at.cells[2][0])
        self.until("K")
        k_ = at.make(2, 1, "16.4", color=BAD); self.play(FadeIn(k_), run_time=0.3); at.put(2, 1, k_); self.add(k_); self.point(k_)
        self.until("surprise"); self.unpoint(); self.play(FadeIn(held), run_time=0.4)
        self.until("news")
        l_ = at.make(2, 2, "2", color=OK); self.play(FadeIn(l_), run_time=0.3); at.put(2, 2, l_); self.add(l_)
        self.point(l_, inputs=(held,))
        self.until("helps"); self.point(VGroup(at.cells[1][1], at.cells[2][1]))
        self.until("hurts"); self.point(VGroup(at.cells[1][2], at.cells[2][2]))
        self.hold()

        # ---- 12. exam ----
        self.unpoint()
        self.play(*self.step(12), *self.clear_but(), run_time=0.4)
        P1 = M("y_t", "=", "y_0", "+", "d_0", "v_t", "+", "u_t", size=42).move_to(np.array([-3.2, 1.7, 0]))
        P2 = M("y_t", "=", "y_0", "+", "d_0", "(m_t - A_t)", "+", "u_t", size=42).move_to(np.array([-3.2, 1.7, 0]))
        P3 = M("y_t", "=", "y_0", "+", "d_0", "m_t", "-", "d_0 A_t", "+", "u_t", size=42).move_to(np.array([-3.2, 1.7, 0]))
        Atag = M(r"A_t = E_{t-1} m_t", size=32, color=SOFT).next_to(P1, DOWN, buff=0.35)
        et = Table([["t", "A_t", "v_t", "m_t", "y_t - y_0"]] + [[str(i + 1), fmt(A[i]), fmt(V[i]), fmt(mm[i]), fmt(yy[i])] for i in range(4)],
                   widths=[0.6, 1.0, 1.0, 1.0, 1.7], row_h=0.58, size=32, head_size=28)
        et.shift(UP * (1.9 - et.cells[0][0].get_y()) + RIGHT * (3.4 - et.get_x()))
        sl = M(r"\text{slope} = \frac{\sum m_t (y_t - y_0)}{\sum m_t^2} = \frac{8}{8} = 1", size=38).move_to(np.array([-3.0, -1.4, 0]))
        q = M(r"\text{exam 2018 Q1(c): } m_t \text{ significant} \Rightarrow \text{anticipated policy matters?}", size=32, color=SOFT).move_to(DOWN * 3.0)
        self.play(FadeIn(q), FadeIn(P1), run_time=0.4)
        self.until("anticipated", 2)
        self.play(TransformMatchingTex(P1, P2), FadeIn(Atag), run_time=1.0)
        self.until("coefficient"); self.play(TransformMatchingTex(P2, P3), run_time=1.0); self.point(VGroup(P3[4], P3[5]))
        self.until("Four"); self.unpoint(); self.play(FadeIn(et), run_time=0.5)
        self.until("products"); self.play(Write(sl), run_time=0.9)
        self.until("one", 2); self.point(sl, inputs=(et.column(3, range(1, 5)), et.column(4, range(1, 5))))
        self.until("opposite"); self.point(et.row(1), inputs=(et.row(3),))
        self.hold()

        # ---- 13. payoff ----
        self.unpoint()
        self.play(*self.step(13), *self.clear_but(), run_time=0.5)
        pay = VGroup(
            T("Now you can:", 32, SOFT),
            T("show that a surprises-only world can give the same regression", 30),
            M(r"a_1 = -d_0\pi_1,\qquad c_2 = d_2 - d_0\pi_2", size=46, color=WARM),
            T("Next: change the rule and these change. The Lucas critique.", 30, ACCENT)).arrange(DOWN, buff=0.45)
        pay.move_to(DOWN * 0.4)
        self.play(FadeIn(pay[0]), FadeIn(pay[1]), run_time=0.6)
        self.until("notice"); self.play(FadeIn(pay[2]), run_time=0.4); self.point(pay[2])
        self.until("Lucas"); self.unpoint(); self.play(FadeIn(pay[3]), run_time=0.4)
        self.hold(0.8)
