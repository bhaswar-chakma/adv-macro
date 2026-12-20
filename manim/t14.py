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
