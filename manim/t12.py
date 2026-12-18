"""Clips for topic 1.2 Money, output and the Phillips curve. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t12.py ShortRun
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t12/1080p30/ShortRun.mp4 \
      manim/_build/audio/ShortRun.json manim/_build/t12-short-run-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t12-short-run-narrated.mp4 site/media/t12-short-run.mp4 \
      site/media/t12-short-run-poster.jpg <t>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t11 import panel  # noqa: E402


class ShortRun(Lesson):
    """C1 (note §2.3–2.4, lab lesson 2 Watch screen, lecture 1.2 clip 1). Illustrative, log points.
    Money +5 once and for all; AD p + x = 5. LRAS: x = 0, p = 5. Flat SRAS: p = 0, x = 5.
    Sticky-price model (Mankiw ch. 14): p = Ep + λx, λ = (1−s)a/s; s = 0.6, a = 1 → λ = 2/3 → x = 3, p = 2.
    Ep_t = p_{t−1}: x = 3, 1.8, 1.08, 0.648 → 0; p = 2, 3.2, 3.92, 4.352 → 5; π = λx = 2, 1.2, 0.72, 0.432.
    The lab's tasks use s = 0.5 (λ = 1: 2.5, 1.25); its Watch question asks the clip's period-2 gap, 1.8."""
    TITLE = "Where does extra money go?"
    REF = "1.2 c1"
    STEPS = [
        "Puzzle: money rises 5%, once and for all. Prices, or goods?",
        "MV = PY in logs: price change + output gap = 5.",
        "Long run, prices flexible: output stays at natural. All 5 go to prices.",
        "Extreme short run, all prices stuck: all 5 go to output.",
        "Some firms sticky (share s), some flexible: p = Ep + λx.",
        "Pause: 60% of firms sticky, a = 1. How much goes into output?",
        "λ = 0.4/0.6 = 2/3. Solve: output gap 3, prices 2.",
        "Next period, sticky firms expect 2: the gap shrinks to 1.8.",
        "Again and again: the gap → 0, prices → 5. The long run.",
        "Inflation = 2/3 × gap: output and inflation move together.",
        "Now you can say where money goes, short run and long run.",
    ]
    SAY = [
        "Here's a puzzle. The central bank adds five percent more money, once and for all. Where does it go? "
        "Into higher prices, or into more goods?",
        "Start from topic one point one: M V equals P Y. Take logs, and the products become sums. Velocity stays put, and output starts "
        "at its natural level. So, in log points, the price change plus the output gap equals five. The gap is how far output is above "
        "natural output. Every split of the five points lies on this demand line.",
        "In the long run, prices are flexible, and output is set by labour, capital and technology, not by money. "
        "Supply is vertical at natural output. So the gap is zero, and all five points go into prices. Money is neutral.",
        "So money never moves output? Not so fast. In the extreme short run, every price is stuck. Supply is flat. "
        "Prices don't move, so all five points go into output. Neither extreme is realistic.",
        "In reality, some firms set their prices in advance, at the price level they expect. Call their share ess. "
        "The others are flexible, and charge more when output is high. Together: prices equal expected prices, plus a slope "
        "times the gap. The slope is one minus ess, times ay, over ess.",
        "Suppose sixty percent of firms are sticky, and ay is one. How many of the five points go into output? "
        "Think for three seconds.",
        "The slope is zero point four over zero point six: two thirds. Put the supply line into demand: two thirds of the gap, "
        "plus the gap, equals five. So the gap is three, and prices rise two. Three points into goods, two into prices.",
        "But firms notice. Next period, the sticky firms expect the price level of two. Supply shifts up. Solve again: "
        "the gap is one point eight, and prices reach three point two. The gap shrank to sixty percent of three.",
        "Each period the gap shrinks to sixty percent: one point oh eight, then zero point six four eight. "
        "Prices climb: three point nine two, four point three five two. In the long run the gap is zero, and prices are up the full five.",
        "Now read inflation, the change in prices each period: two, one point two, zero point seven two. "
        "Each is two thirds of that period's gap. High output goes with high inflation, and both fade together.",
        "Now you can solve the puzzle: in the short run, extra money raises output and prices; in the long run, only prices. "
        "Next: inflation and the output gap, the Phillips curve.",
    ]

    def construct(self):
        self.begin()
        phi = 2 / 3
        xs, ps, pis = [], [], []
        p = 0.0
        for _ in range(4):
            x = (5 - p) / (1 + phi)
            pn = p + phi * x
            xs.append(x); ps.append(pn); pis.append(pn - p); p = pn
        assert [round(v, 4) for v in xs] == [3, 1.8, 1.08, 0.648]
        assert [round(v, 4) for v in ps] == [2, 3.2, 3.92, 4.352]
        assert [round(v, 4) for v in pis] == [2, 1.2, 0.72, 0.432]
        BLUE, ORANGE = ACCENT, WARM

        # ---- 1. puzzle ----
        big = VGroup(T("Money: +5%, once and for all", 40),
                     T("Into higher prices, or into more goods?", 34, WARM)).arrange(DOWN, buff=0.5).move_to(DOWN * 0.3)
        self.play(*self.step(1), run_time=0.6)
        self.until("adds"); self.play(FadeIn(big[0]), run_time=0.5)
        self.until("Into"); self.play(FadeIn(big[1]), run_time=0.5)
        self.hold()

        # ---- 2. AD in logs ----
        RC = np.array([3.2, -0.75, 0])
        sp, sc = panel((-1, 6), (-1, 6), (0, 1, 2, 3, 4, 5, 6), (0, 1, 2, 3, 4, 5, 6),
                       "output gap x (log points)", "prices p (log points)", RC, w=5.0, h=4.2)
        q1 = M(r"M", r"V", "=", r"P", r"Y", size=44)
        ad_card = self.card("demand: the quantity equation (topic 1.1)", q1, width=6.2)
        ad_card.move_to(np.array([-3.6, 1.55, 0]))
        q1.move_to(ad_card[0]).shift(DOWN * 0.15)
        self.play(*self.step(2), FadeOut(big), run_time=0.4)
        self.until("M"); self.play(FadeIn(ad_card), run_time=0.5); self.point(q1)
        q2 = M(r"\ln M", r"+\ln V", "=", r"\ln P", r"+\ln Y", size=44).move_to(q1)
        self.until("logs"); self.play(TransformMatchingTex(q1, q2), run_time=0.7)
        q3 = M(r"p", r"+x", "=", r"5", size=48).move_to(q1)
        self.until("Velocity"); self.point(q2[1])
        self.until("log", 1); self.play(TransformMatchingShapes(q2, q3), run_time=0.8); self.point(q3)
        gapdef = T("x = 100(ln Y − ln Ȳ): output above natural output", 22, SOFT).next_to(ad_card, DOWN, buff=0.2).align_to(ad_card, LEFT)
        self.until("gap", 2); self.play(FadeIn(gapdef), run_time=0.4); self.point(gapdef)
        # blocks: the 5 points to split
        blocks = VGroup(*[Square(0.62, stroke_color=SOFT, stroke_width=2, fill_color=PANEL, fill_opacity=1) for _ in range(5)])
        blocks.arrange(RIGHT, buff=0.08).move_to(np.array([-3.9, -2.25, 0]))
        blab = T("5 points of new money", 22, SOFT).next_to(blocks, UP, buff=0.15)
        key = VGroup(VGroup(Square(0.25, fill_color=BLUE, fill_opacity=1, stroke_width=0), T("output", 20, SOFT)).arrange(RIGHT, buff=0.1),
                     VGroup(Square(0.25, fill_color=ORANGE, fill_opacity=1, stroke_width=0), T("prices", 20, SOFT)).arrange(RIGHT, buff=0.1)
                     ).arrange(RIGHT, buff=0.5).next_to(blocks, DOWN, buff=0.2)
        self.play(FadeIn(blab), FadeIn(blocks), FadeIn(key), run_time=0.5)
        newAD = Line(sc(-1, 6), sc(6, -1), color=BLUE, stroke_width=4)
        adl = T("demand: p + x = 5", 20, BLUE).next_to(sc(4.3, 0.7), RIGHT, buff=0.2)
        A = Dot(sc(0, 0), color=INK, radius=0.08)
        al = T("start", 18, SOFT).next_to(A, DL, buff=0.08)
        self.until("Every"); self.play(FadeIn(sp), FadeIn(A), FadeIn(al), run_time=0.5)
        self.play(Create(newAD), FadeIn(adl), run_time=0.7); self.point(newAD)
        self.hold()

        def fill(n_out):
            return [b.animate.set_fill(BLUE if i < n_out else ORANGE, opacity=1) for i, b in enumerate(blocks)]

        # ---- 3. long run: vertical supply ----
        self.unpoint()
        self.play(*self.step(3), run_time=0.3)
        lras = Line(sc(0, -1), sc(0, 6), color=INK, stroke_width=4)
        lrl = T("long-run supply", 20, INK).next_to(sc(0, 6), UP, buff=0.08)
        self.until("vertical"); self.play(Create(lras), FadeIn(lrl), run_time=0.6); self.point(lras)
        LR = Dot(sc(0, 5), color=ORANGE, radius=0.11)
        lrlab = T("x = 0, p = 5", 22, ORANGE).next_to(LR, RIGHT, buff=0.2).shift(UP * 0.22)
        self.until("zero"); self.play(FadeIn(LR, scale=1.5), FadeIn(lrlab), run_time=0.4); self.point(LR, inputs=[newAD, lras])
        self.until("all"); self.play(*fill(0), run_time=0.6); self.point(blocks)
        neu = T("money is neutral", 24, ORANGE).next_to(key, DOWN, buff=0.25)
        self.until("neutral"); self.play(FadeIn(neu), run_time=0.4); self.point(neu)
        self.hold()

        # ---- 4. extreme short run: flat supply ----
        self.unpoint()
        self.play(*self.step(4), run_time=0.3)
        claim = T("“money never moves output”?", 24).move_to(neu)
        self.until("never"); self.play(ReplacementTransform(neu, claim), run_time=0.4)
        flat = Line(sc(-1, 0), sc(6, 0), color=SOFT, stroke_width=4)
        fl = T("flat supply (all prices stuck)", 20, SOFT).next_to(sc(2.3, 0), UP, buff=0.1)
        self.until("Supply"); self.play(Create(flat), FadeIn(fl), run_time=0.6); self.point(flat)
        SR = Dot(sc(5, 0), color=BLUE, radius=0.11)
        srl = T("x = 5, p = 0", 22, BLUE).next_to(SR, DL, buff=0.08)
        self.until("output", 2); self.play(FadeIn(SR, scale=1.5), FadeIn(srl), *fill(5), run_time=0.6)
        self.point(SR, inputs=[newAD, flat])
        cross = T("✗", 34, BAD).next_to(claim, LEFT, buff=0.12)
        self.play(FadeIn(cross), claim.animate.set_color(SOFT), run_time=0.3)
        self.until("Neither"); self.point(VGroup(LR, SR))
        self.hold()

        # ---- 5. the sticky-price model ----
        self.unpoint()
        self.play(*self.step(5), FadeOut(VGroup(claim, cross, gapdef)), run_time=0.3)
        s1 = M(r"p", "=", r"Ep", r"+\lambda x", size=44)
        s2 = M(r"\lambda", "=", r"\frac{(1-s)\,a}{s}", size=40)
        sbody = VGroup(s1, s2).arrange(RIGHT, buff=0.7)
        sr_card = self.card("supply: the sticky-price model (Mankiw ch. 14)", sbody, width=6.2)
        sr_card.next_to(ad_card, DOWN, buff=0.25).align_to(ad_card, LEFT)
        share = T("s = share of sticky firms; a = how much flexible firms add", 18, SOFT).next_to(sr_card, DOWN, buff=0.12).align_to(sr_card, LEFT)
        self.until("advance"); self.play(FadeIn(sr_card[0]), FadeIn(sr_card[1][0]), run_time=0.4)
        self.until("share"); self.play(FadeIn(share), run_time=0.3); self.point(share)
        self.until("Together"); self.play(FadeIn(s1), run_time=0.4); self.point(s1)
        self.until("expected"); self.point(s1[2])
        self.until("slope", 1); self.point(s1[3])
        self.until("slope", 2); self.play(FadeIn(s2), run_time=0.4); self.point(s2)
        self.hold()

        # ---- 6. pause and predict ----
        self.unpoint()
        self.play(*self.step(6), run_time=0.3)
        given = T("s = 0.6, a = 1", 24, WARM).next_to(blocks, RIGHT, buff=0.35)
        self.until("sixty"); self.play(FadeIn(given), *[b.animate.set_fill(PANEL, opacity=1) for b in blocks], run_time=0.4)
        self.point(given)
        qm = T("x = ?", 30, WARM).move_to(sc(3, 2.3))
        self.until("output"); self.play(FadeIn(qm), run_time=0.3)
        self.hold(-0.3)
        self.unpoint()
        self.countdown(3, where=RC + np.array([2.2, 1.4, 0]))

        # ---- 7. solve ----
        self.play(*self.step(7), FadeOut(qm), run_time=0.3)
        s2b = M(r"\lambda", "=", r"\frac{0.4}{0.6}", "=", r"\tfrac{2}{3}", size=36).move_to(s2, aligned_edge=LEFT)
        self.until("zero"); self.play(TransformMatchingTex(s2, s2b), run_time=0.7)
        self.point(s2b[-1], inputs=[given])
        sras = Line(sc(-1, -phi), sc(6, 6 * phi), color=ORANGE, stroke_width=4)
        srasl = T("supply: p = ⅔x", 20, ORANGE).next_to(sc(5.6, 5.6 * phi), DOWN, buff=0.15).shift(RIGHT * 0.1)
        self.play(Create(sras), FadeIn(srasl), run_time=0.6)
        e1 = M(r"\tfrac{2}{3}x", r"+x", "=", "5", size=44).move_to(q3)
        self.until("Put"); self.play(TransformMatchingShapes(q3, e1), run_time=0.8); self.point(e1)
        e2 = M(r"x", "=", "3", size=44).move_to(e1)
        e3 = M(r"x = 3,", r"\quad p = 2", size=44).move_to(e1)
        self.until("three"); self.play(TransformMatchingShapes(e1, e2), run_time=0.6)
        P1 = Dot(sc(3, 2), color=WARM, radius=0.12)
        p1l = T("period 1", 20, WARM).next_to(P1, RIGHT, buff=0.15)
        self.play(FadeIn(P1, scale=1.5), FadeIn(p1l), run_time=0.4); self.point(e2, inputs=[newAD, sras])
        self.until("two", 3); self.play(TransformMatchingShapes(e2, e3), run_time=0.5); self.point(e3[1])
        self.until("goods"); self.play(*fill(3), run_time=0.6); self.point(blocks, inputs=[e3])
        self.hold()

        # ---- 8. period 2: expectations catch up ----
        self.unpoint()
        self.play(*self.step(8), FadeOut(VGroup(sr_card, s1, s2b, share, blab, blocks, key, given)),
                  FadeOut(VGroup(LR, lrlab, SR, srl, flat, fl)), run_time=0.5)
        rows = [["t", r"Ep_t", r"x_t", r"p_t", r"\pi_t"]]
        vals = [["1", "0", "3", "2", "2"], ["2", "2", "1.8", "3.2", "1.2"], ["3", "3.2", "1.08", "3.92", "0.72"],
                ["4", "3.92", "0.648", "4.352", "0.432"], [r"\dots", "", r"\to 0", r"\to 5", r"\to 0"]]
        rows += [["", "", "", "", ""] for _ in vals]
        tb = Table(rows, widths=[0.7, 1.15, 1.2, 1.25, 1.2], row_h=0.52, size=32, head_size=30)
        tb.shift(UP * (0.75 - tb.cells[0][0].get_y()) + RIGHT * (-6.8 + tb.get_width() / 2 - tb.get_x()))
        tb.cells[0][4].set_opacity(0)
        q4 = M(r"p", r"+x", "=", r"5", size=48).move_to(e3)
        self.play(FadeIn(tb), FadeOut(e3), FadeIn(q4), run_time=0.4)
        r1 = [tb.make(1, c, vals[0][c]) for c in range(4)]
        self.play(FadeIn(VGroup(*r1)), run_time=0.4)
        for c in range(4):
            tb.put(1, c, r1[c])
        self.until("expect")
        r2 = [tb.make(2, c, vals[1][c]) for c in range(2)]
        self.play(FadeIn(VGroup(*r2)), run_time=0.4)
        for c in range(2):
            tb.put(2, c, r2[c])
        self.point(r2[1], inputs=[r1[3]])
        sras2 = Line(sc(-1, 2 - phi), sc(4.5, 2 + 4.5 * phi), color=ORANGE, stroke_width=4)
        s2l = T("p = 2 + ⅔x", 20, ORANGE).next_to(sc(3.6, 2 + 3.6 * phi), DR, buff=0.1)
        self.until("shifts"); self.play(sras.animate.set_opacity(0.25), srasl.animate.set_opacity(0.25), Create(sras2), FadeIn(s2l), run_time=0.6)
        self.point(sras2)
        rr = [tb.make(2, c, vals[1][c]) for c in (2, 3)]
        P2 = Dot(sc(1.8, 3.2), color=WARM, radius=0.11)
        self.until("one"); self.play(FadeIn(rr[0]), FadeIn(P2, scale=1.5), run_time=0.4)
        tb.put(2, 2, rr[0]); self.point(rr[0])
        self.until("three"); self.play(FadeIn(rr[1]), run_time=0.4); tb.put(2, 3, rr[1]); self.point(rr[1])
        shr = T("× 0.6", 24, WARM).next_to(tb.cells[2][2], RIGHT, buff=0.05).shift(UP * 0.26 + RIGHT * 0.05)
        self.until("sixty"); self.play(FadeIn(shr), run_time=0.3)
        self.point(tb.cells[2][2], inputs=[tb.cells[1][2]])
        self.hold()

        # ---- 9. on to the long run ----
        self.unpoint()
        self.play(*self.step(9), FadeOut(shr), run_time=0.3)
        r3 = [tb.make(3, c, vals[2][c]) for c in range(4)]
        r4 = [tb.make(4, c, vals[3][c]) for c in range(4)]
        P3, P4 = Dot(sc(1.08, 3.92), color=WARM, radius=0.1), Dot(sc(0.648, 4.352), color=WARM, radius=0.1)
        self.until("one"); self.play(FadeIn(VGroup(*r3[:2])), FadeIn(r3[2]), FadeIn(P3), run_time=0.4)
        for c in range(3):
            tb.put(3, c, r3[c])
        self.point(r3[2])
        self.until("zero"); self.play(FadeIn(VGroup(*r4[:2])), FadeIn(r4[2]), FadeIn(P4), run_time=0.4)
        for c in range(3):
            tb.put(4, c, r4[c])
        self.point(r4[2])
        self.until("Prices"); self.play(FadeIn(r3[3]), run_time=0.3); tb.put(3, 3, r3[3])
        self.until("four", 2); self.play(FadeIn(r4[3]), run_time=0.3); tb.put(4, 3, r4[3])
        self.point(tb.column(3, range(1, 5)))
        r5 = [tb.make(5, c, vals[4][c]) for c in (0, 2, 3)]
        LR2 = Dot(sc(0, 5), color=ORANGE, radius=0.12)
        lr2l = T("long run", 20, ORANGE).next_to(LR2, RIGHT, buff=0.15).shift(UP * 0.1)
        self.until("long"); self.play(FadeIn(VGroup(*r5)), FadeIn(LR2, scale=1.5), FadeIn(lr2l), run_time=0.5)
        for c, m in zip((0, 2, 3), r5):
            tb.put(5, c, m)
        self.point(VGroup(r5[1], r5[2]))
        self.hold()

        # ---- 10. inflation moves with the gap ----
        self.unpoint()
        self.play(*self.step(10), run_time=0.3)
        self.until("inflation"); self.play(tb.cells[0][4].animate.set_opacity(1), run_time=0.3)
        rp = [tb.make(i + 1, 4, vals[i][4], WARM) for i in range(5)]
        self.until("two"); self.play(LaggedStart(*[FadeIn(m) for m in rp], lag_ratio=0.3), run_time=1.2)
        for i, m in enumerate(rp):
            tb.put(i + 1, 4, m)
        self.point(tb.column(4, range(1, 5)), inputs=[tb.column(3, range(1, 5))])
        rule = M(r"\pi_t", "=", r"p_t - p_{t-1}", "=", r"\tfrac{2}{3}\,x_t", size=40)
        rc = self.card("inflation and the gap", rule)
        rc.next_to(tb, DOWN, buff=0.3).align_to(tb, LEFT)
        self.until("thirds"); self.play(FadeIn(rc), run_time=0.4)
        self.point(rule[-1], inputs=[tb.column(2, range(1, 5)), tb.column(4, range(1, 5))])
        self.until("together"); self.point(VGroup(tb.column(2, range(1, 6)), tb.column(4, range(1, 6))))
        self.hold()

        # ---- 11. payoff ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        pay = VGroup(T("Now you can say where extra money goes:", 32),
                     T("in the short run into output and prices,", 32),
                     T("in the long run only into prices.", 32)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        nxt = T("Next: inflation and the output gap, the Phillips curve.", 28, SOFT)
        end = VGroup(pay, nxt).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(DOWN * 0.4)
        self.play(FadeIn(pay, shift=UP * 0.1), run_time=0.6)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)
