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


class Phillips(Lesson):
    """C2 (note §3, lab lesson 3 Watch screen, lecture 1.2 clip 2). Illustrative, log points ≈ %.
    Supply p = Ep + λx (clip 1, λ = 2/3) → subtract p₋₁ → π = πᵉ + λx → + εˢ (slide 16). πᵉ = 2:
    x = −3, 0, 3 → π = 0, 2, 4. πᵉ = 4 shifts the line up 2. Puzzle: πᵉ 2, x 3, εˢ 3 → 7 (x = 0: 5).
    Okun in gaps x = −2(u − uⁿ), uⁿ = 5: u = 6.5, 5, 3.5 → π = 0, 2, 4; b = 2λ = 4/3.
    The lab's tasks use other numbers; its Watch question asks the clip's 'no boom' inflation with the shock, 5."""
    TITLE = "The Phillips curve"
    REF = "1.2 c2"
    STEPS = [
        "Puzzle: πᵉ = 2%, output 3% above natural, oil jumps. Inflation?",
        "From clip 1: supply p = Ep + λx, with λ = 2/3.",
        "Subtract last period's price level: π = πᵉ + λx.",
        "Add a supply shock: the Phillips curve, with three forces.",
        "Tempting: gap 3 → π = 2? No: expected inflation adds 2 → 4.",
        "Draw it: a line with slope 2/3, through 2 at gap 0.",
        "Expected inflation 4: the whole line shifts up by 2.",
        "Pause: πᵉ = 2, gap 3, oil shock 3. What is π?",
        "2 + 2/3 × 3 + 3 = 7: the shock shifts the line up by 3.",
        "Okun in gaps: x = −2(u − uⁿ). Gap 3 ↔ u = 3.5.",
        "Against unemployment the curve slopes down: Phillips (1958).",
        "Now you can find inflation from its three forces.",
    ]
    SAY = [
        "Here's a puzzle. People expect two percent inflation this year. Output is three percent above its natural level, "
        "and then the price of oil jumps. What will inflation be?",
        "Start from clip one. The sticky price model gave a supply curve: prices equal expected prices, plus lambda times the output gap. "
        "With sixty percent of firms sticky, lambda was two thirds.",
        "Now subtract last period's price level from both sides. On the left, the change in prices is inflation. "
        "On the right, the expected change in prices is expected inflation. So inflation equals expected inflation, plus lambda times the gap.",
        "Add one more term: a supply shock, like a jump in oil prices. This is the Phillips curve on slide sixteen. "
        "It has three forces: expected inflation, demand pull from the gap, and cost push from the shock.",
        "A tempting shortcut: clip one said inflation is two thirds of the gap. So a gap of three gives two percent? "
        "No. In clip one, firms expected zero inflation. Here they expect two. So inflation is two, plus two: four.",
        "Draw it. Put the gap across, and inflation up. With expected inflation at two: a gap of minus three gives zero, "
        "a gap of zero gives two, and a gap of three gives four. A straight line, with slope two thirds. "
        "Demand moves the economy along this line.",
        "What if people expected four percent instead? Every point rises by two. The whole line shifts up. "
        "Expectations shift the curve; they don't turn it.",
        "Back to the puzzle. Expected inflation two, a gap of three, and the oil shock adds three. What is inflation? "
        "Think for three seconds.",
        "Two, plus two thirds of three, plus three: seven percent. The shock shifts the whole line up by three. "
        "Even with no boom at all, inflation would be five.",
        "Phillips drew his curve with unemployment. Okun's law links the two: the gap is minus two times unemployment above its "
        "natural rate. With a natural rate of five, a gap of three means unemployment of three point five.",
        "So put unemployment across. Three point five gives four, five gives two, and six point five gives zero. "
        "The line slopes down, with slope minus two lambda: minus four thirds. High unemployment, low inflation. "
        "That's the curve Phillips found in British data in nineteen fifty eight.",
        "Now you can solve the puzzle: expected inflation, plus demand pull, plus cost push. Two, plus two, plus three: seven. "
        "Next: can a central bank keep output above natural for years? Only until expectations catch up.",
    ]

    def construct(self):
        self.begin()
        lam = 2 / 3
        pi = lambda pe, x, e=0: pe + lam * x + e  # noqa: E731
        assert [round(pi(2, x), 9) for x in (-3, 0, 3)] == [0, 2, 4]
        assert round(pi(2, 3, 3), 9) == 7 and round(pi(2, 0, 3), 9) == 5
        assert [round(2 - 2 * lam * (u - 5), 9) for u in (6.5, 5, 3.5)] == [0, 2, 4]
        BLUE, ORANGE = ACCENT, WARM

        # ---- 1. puzzle ----
        big = VGroup(T("People expect 2% inflation", 38),
                     T("Output 3% above natural", 38),
                     T("Then oil prices jump", 38),
                     T("Inflation = ?", 40, WARM)).arrange(DOWN, buff=0.4).move_to(DOWN * 0.4)
        self.play(*self.step(1), run_time=0.6)
        self.until("expect"); self.play(FadeIn(big[0]), run_time=0.4)
        self.until("Output"); self.play(FadeIn(big[1]), run_time=0.4)
        self.until("oil"); self.play(FadeIn(big[2]), run_time=0.4)
        self.until("What"); self.play(FadeIn(big[3]), run_time=0.4)
        self.hold()

        # ---- 2. recall the supply curve ----
        CARD_C = np.array([-3.55, 1.45, 0])
        bg = RoundedRectangle(width=6.5, height=2.1, corner_radius=0.12, fill_color=PANEL, fill_opacity=1,
                              stroke_color=SOFT, stroke_width=1.5).move_to(CARD_C).set_z_index(-1)
        head = T("supply curve (clip 1: sticky-price model)", 22, SOFT).move_to(bg.get_corner(UL) + np.array([0.25, -0.3, 0]), aligned_edge=LEFT)
        EQ_C = CARD_C + np.array([0, 0.05, 0])
        q1 = M(r"p_t", "=", r"Ep_t", r"+\lambda x_t", size=48).move_to(EQ_C)
        lamnote = T("λ = 2/3 (60% of firms sticky)", 22, WARM).move_to(CARD_C + np.array([0, -0.65, 0]))
        self.play(*self.step(2), FadeOut(big), run_time=0.4)
        self.until("supply"); self.play(FadeIn(bg), FadeIn(head), FadeIn(q1), run_time=0.5); self.point(q1)
        self.until("expected"); self.point(q1[2])
        self.until("lambda"); self.point(q1[3])
        self.until("two"); self.play(FadeIn(lamnote), run_time=0.4); self.point(lamnote)
        self.hold()

        # ---- 3. subtract p_{t-1} ----
        self.unpoint()
        self.play(*self.step(3), FadeOut(lamnote), run_time=0.3)
        q2 = M(r"p_t - p_{t-1}", "=", r"(Ep_t - p_{t-1})", r"+\lambda x_t", size=44).move_to(EQ_C)
        self.until("subtract"); self.play(TransformMatchingTex(q1, q2), run_time=0.9)
        self.until("left"); self.point(q2[0])
        lab_l = T("inflation", 20, SOFT).next_to(q2[0], DOWN, buff=0.15)
        lab_r = T("expected inflation", 20, SOFT).next_to(q2[2], DOWN, buff=0.15)
        self.until("inflation", 1); self.play(FadeIn(lab_l), run_time=0.3)
        self.until("right"); self.point(q2[2])
        self.until("inflation", 2); self.play(FadeIn(lab_r), run_time=0.3)
        q3 = M(r"\pi_t", "=", r"\pi^e_t", r"+\lambda x_t", size=48).move_to(EQ_C)
        self.until("So"); self.unpoint()
        self.play(TransformMatchingTex(q2, q3), FadeOut(lab_l), FadeOut(lab_r), run_time=0.8); self.point(q3)
        self.hold()

        # ---- 4. add the supply shock: three forces ----
        self.unpoint()
        self.play(*self.step(4), run_time=0.3)
        q4 = M(r"\pi_t", "=", r"\pi^e_t", r"+\lambda x_t", r"+\varepsilon^s_t", size=48).move_to(EQ_C)
        self.until("shock"); self.play(TransformMatchingTex(q3, q4), run_time=0.7); self.point(q4[4])
        head2 = T("the Phillips curve (slide 16)", 22, SOFT).move_to(head, aligned_edge=LEFT)
        self.until("Phillips"); self.play(Transform(head, head2), run_time=0.4); self.point(q4)
        fl = VGroup(T("expected", 20, SOFT), T("demand-pull", 20, SOFT), T("cost-push", 20, SOFT)).arrange(RIGHT, buff=0.3)
        fl.next_to(q4[2:], DOWN, buff=0.3)
        f1, f2, f3 = fl
        self.until("expected"); self.play(FadeIn(f1), run_time=0.3); self.point(q4[2])
        self.until("demand"); self.play(FadeIn(f2), run_time=0.3); self.point(q4[3])
        self.until("cost"); self.play(FadeIn(f3), run_time=0.3); self.point(q4[4])
        self.hold()

        # ---- 5. wrong answer first ----
        self.unpoint()
        self.play(*self.step(5), run_time=0.3)
        w1 = M(r"\text{clip 1: }\ \pi_t = \tfrac{2}{3}x_t", size=40).move_to(np.array([-3.55, -0.55, 0]))
        w2 = M(r"x_t = 3 \;\Rightarrow\; \pi_t = 2\ ?", size=40).next_to(w1, DOWN, buff=0.3)
        self.until("clip"); self.play(FadeIn(w1), run_time=0.4); self.point(w1)
        self.until("gap"); self.play(FadeIn(w2), run_time=0.4); self.point(w2)
        cross = T("✗", 40, BAD).next_to(w2, RIGHT, buff=0.25)
        self.until("No"); self.play(FadeIn(cross), w2.animate.set_color(SOFT), run_time=0.3)
        pe0 = T("clip 1: firms expected πᵉ = 0", 22, SOFT).next_to(w2, DOWN, buff=0.3)
        self.until("zero"); self.play(FadeIn(pe0), run_time=0.3); self.point(pe0)
        w3 = M(r"\pi_t", "=", "2", "+", r"\tfrac{2}{3}\times 3", "=", "4", size=40).move_to(pe0).shift(DOWN * 0.7)
        self.until("two", 3); self.play(FadeIn(w3), run_time=0.4); self.point(w3[2], inputs=[q4[2]])
        self.until("four"); self.point(w3[6], inputs=[w3[2], w3[4]])
        self.hold()

        # ---- 6. draw the line ----
        self.unpoint()
        self.play(*self.step(6), FadeOut(VGroup(w1, w2, cross, pe0, w3)), run_time=0.4)
        RC = np.array([3.3, -0.85, 0])
        sp, sc = panel((-4, 4), (-2, 8), (-4, -3, -2, -1, 0, 1, 2, 3, 4), (-2, 0, 2, 4, 6, 8),
                       "output gap x (log points)", "inflation π (%)", RC, w=5.0, h=4.2)
        rows = [["x_t", r"\lambda x_t", r"\pi_t", "u_t"]] + [["", "", "", ""] for _ in range(3)]
        tb = Table(rows, widths=[1.25, 1.25, 1.25, 1.25], row_h=0.55, size=32, head_size=30)
        tb.shift(UP * (-0.3 - tb.cells[0][0].get_y()) + RIGHT * (-3.55 - tb.get_x()))
        tb.cells[0][3].set_opacity(0)
        tnote = T("πᵉ = 2, λ = 2/3, no shock", 20, SOFT).next_to(tb, DOWN, buff=0.5)
        self.until("Draw"); self.play(FadeIn(sp), FadeIn(tb), FadeIn(tnote), run_time=0.6)
        data = [(-3, "-3", "-2", "0"), (0, "0", "0", "2"), (3, "3", "2", "4")]
        dots = []
        for i, (x, sx, sl, sp_) in enumerate(data):
            word, occ = [("minus", 1), ("zero", 2), ("three", 2)][i]
            self.until(word, occ)
            cells = [tb.make(i + 1, c, v) for c, v in enumerate((sx, sl, sp_))]
            d = Dot(sc(x, pi(2, x)), color=ORANGE, radius=0.1)
            self.play(FadeIn(VGroup(*cells)), FadeIn(d, scale=1.5), run_time=0.4)
            for c, m in enumerate(cells):
                tb.put(i + 1, c, m)
            self.point(tb.cells[i + 1][2], inputs=[tb.cells[i + 1][1]])
            dots.append(d)
        line = Line(sc(-4, pi(2, -4)), sc(4, pi(2, 4)), color=ORANGE, stroke_width=4)
        ll = T("πᵉ = 2", 22, ORANGE).next_to(sc(3.6, pi(2, 3.6)), DOWN, buff=0.3)
        self.until("straight"); self.unpoint(); self.play(Create(line), FadeIn(ll), run_time=0.7)
        self.until("slope"); self.point(line)
        mover = Dot(sc(-2, pi(2, -2)), color=INK, radius=0.09)
        self.until("Demand"); self.play(FadeIn(mover), run_time=0.2)
        self.play(mover.animate.move_to(sc(2.5, pi(2, 2.5))), run_time=1.2)
        self.play(FadeOut(mover), run_time=0.2)
        self.hold()

        # ---- 7. expectations shift the line ----
        self.unpoint()
        self.play(*self.step(7), run_time=0.3)
        line4 = Line(sc(-4, pi(4, -4)), sc(4, pi(4, 4)), color=BLUE, stroke_width=4)
        l4 = T("πᵉ = 4", 22, BLUE).next_to(sc(-2.2, pi(4, -2.2)), UP, buff=0.35)
        arrows = VGroup(*[Arrow(sc(x, pi(2, x)), sc(x, pi(4, x)), buff=0.08, color=BLUE, stroke_width=4,
                                max_tip_length_to_length_ratio=0.3) for x in (-3, 0, 3)])
        self.until("four"); self.play(FadeIn(l4), run_time=0.3)
        self.until("rises"); self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2), run_time=0.8)
        self.until("shifts"); self.play(Create(line4), run_time=0.6); self.point(line4)
        self.until("turn"); self.point(VGroup(line, line4))
        self.hold()

        # ---- 8. pause and predict ----
        self.unpoint()
        self.play(*self.step(8), FadeOut(VGroup(line4, l4, arrows)), run_time=0.4)
        given = T("πᵉ = 2,  gap x = 3,  oil shock εˢ = 3", 24, WARM).move_to(np.array([-3.55, -2.95, 0]))
        self.until("Expected"); self.play(FadeOut(tnote), FadeIn(given), run_time=0.4); self.point(given)
        qm = T("π = ?", 28, WARM).next_to(sc(3, 7), LEFT, buff=0.2)
        self.until("What"); self.play(FadeIn(qm), run_time=0.3)
        self.hold(-0.3)
        self.unpoint()
        self.countdown(3, where=RC + np.array([-1.2, 1.6, 0]))

        # ---- 9. answer: 7 ----
        self.play(*self.step(9), FadeOut(qm), run_time=0.3)
        a = M(r"\pi_t", "=", "2", r"+\tfrac{2}{3}\times 3", "+3", "=", "7", size=40)
        a.move_to(given).shift(UP * 0.05)
        self.until("Two"); self.play(FadeOut(given), FadeIn(a[:3]), run_time=0.3)
        self.until("plus", 1); self.play(FadeIn(a[3]), run_time=0.3)
        self.until("plus", 2); self.play(FadeIn(a[4]), run_time=0.3)
        self.until("seven"); self.play(FadeIn(a[5:]), run_time=0.3); self.point(a[6], inputs=[a[2], a[3], a[4]])
        line7 = Line(sc(-4, pi(2, -4, 3)), sc(4, pi(2, 4, 3)), color=WARM, stroke_width=4)
        l7 = T("with oil shock", 22, WARM).next_to(sc(2.4, pi(2, 2.4, 3)), UL, buff=0.1)  # above the line it names, clear of the y ticks (Tier 2, R33)
        up3 = Arrow(sc(1.5, pi(2, 1.5)), sc(1.5, pi(2, 1.5, 3)), buff=0.08, color=WARM, stroke_width=4, max_tip_length_to_length_ratio=0.3)
        self.until("shifts"); self.play(GrowArrow(up3), Create(line7), FadeIn(l7), run_time=0.7)
        P7 = Dot(sc(3, 7), color=WARM, radius=0.12)
        p7l = T("7", 24, WARM).next_to(P7, UP, buff=0.35)  # above the pointer box, off the line (Tier 2, R33)
        self.play(FadeIn(P7, scale=1.5), FadeIn(p7l), run_time=0.3); self.point(P7, inputs=[a[6]])
        P5 = Dot(sc(0, 5), color=WARM, radius=0.1)
        p5l = T("no boom: 5", 22, WARM).next_to(P5, UL, buff=0.3)  # above the line, clear of the pointer box (Tier 2, R33)
        self.until("five"); self.play(FadeIn(P5, scale=1.5), FadeIn(p5l), run_time=0.3); self.point(P5)
        self.hold()

        # ---- 10. Okun in gaps ----
        self.unpoint()
        self.play(*self.step(10), FadeOut(VGroup(a, up3, line7, l7, P7, p7l, P5, p5l)), run_time=0.4)
        ok_eq = M(r"x_t", "=", r"-2\,(u_t - u^n)", size=36)
        un = T("uⁿ = 5", 22, WARM)
        okc = self.card("Okun's law in gaps (section 3.3)", VGroup(ok_eq, un).arrange(RIGHT, buff=0.6), width=6.5)
        okc.move_to(np.array([-3.55, -3.1, 0]))
        un.set_opacity(0)
        self.until("Okun's"); self.play(FadeIn(okc), run_time=0.4); un.set_opacity(0); self.point(ok_eq)
        self.until("five"); self.play(un.animate.set_opacity(1), tb.cells[0][3].animate.set_opacity(1), run_time=0.4)
        us = ["6.5", "5", "3.5"]
        ucells = [tb.make(i + 1, 3, us[i], BLUE) for i in range(3)]
        self.until("three", 2)
        self.play(FadeIn(ucells[2]), run_time=0.3); tb.put(3, 3, ucells[2])
        self.point(tb.cells[3][3], inputs=[tb.cells[3][0], un])
        self.play(FadeIn(ucells[0]), FadeIn(ucells[1]), run_time=0.4)
        tb.put(1, 3, ucells[0]); tb.put(2, 3, ucells[1])
        self.hold()

        # ---- 11. against unemployment ----
        self.unpoint()
        self.play(*self.step(11), FadeOut(VGroup(sp, line, ll, *dots)), run_time=0.4)
        sp2, sc2 = panel((3, 7), (-2, 8), (3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7), (-2, 0, 2, 4, 6, 8),
                         "unemployment u (%)", "inflation π (%)", RC, w=5.0, h=4.2)
        self.play(FadeIn(sp2), run_time=0.4)
        pts = [(3.5, 4, 3), (5, 2, 2), (6.5, 0, 1)]
        udots = []
        for k, (u, p, r) in enumerate(pts):
            word, occ = [("three", 1), ("five", 1), ("six", 1)][k]
            self.until(word, occ)
            d = Dot(sc2(u, p), color=BLUE, radius=0.1)
            self.play(FadeIn(d, scale=1.5), run_time=0.3)
            self.point(VGroup(tb.cells[r][3], tb.cells[r][2]))
            udots.append(d)
        uline = Line(sc2(3, 2 - 2 * lam * (3 - 5)), sc2(7, 2 - 2 * lam * (7 - 5)), color=BLUE, stroke_width=4)
        self.until("slopes"); self.unpoint(); self.play(Create(uline), run_time=0.6); self.point(uline)
        bl = M(r"\text{slope } -b = -2\lambda = -\tfrac{4}{3}", size=32, color=BLUE).next_to(sc2(7, 7), LEFT, buff=0.1)
        self.until("minus", 1); self.play(FadeIn(bl), run_time=0.4); self.point(bl)
        ph = T("Phillips (1958): UK data", 22, SOFT).next_to(bl, DOWN, buff=0.25).align_to(bl, RIGHT)
        self.until("Phillips"); self.play(FadeIn(ph), run_time=0.4); self.point(ph)
        self.hold()

        # ---- 12. payoff ----
        self.unpoint()
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        pay = VGroup(T("Now you can find inflation from its three forces:", 32),
                     M(r"\pi_t", "=", r"\pi^e_t", r"+\lambda x_t", r"+\varepsilon^s_t", "=", "2", "+2", "+3", "=", "7", size=48))
        pay.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        nxt = T("Next: can a central bank keep output above natural for years?", 28, SOFT)
        end = VGroup(pay, nxt).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(DOWN * 0.4)
        self.play(FadeIn(pay[0], shift=UP * 0.1), run_time=0.5)
        self.until("expected"); self.play(FadeIn(pay[1][:3]), run_time=0.3)
        self.until("demand"); self.play(FadeIn(pay[1][3]), run_time=0.3)
        self.until("cost"); self.play(FadeIn(pay[1][4]), run_time=0.3)
        self.until("Two"); self.play(FadeIn(pay[1][5:]), run_time=0.5); self.point(pay[1][10], inputs=[pay[1][6], pay[1][7], pay[1][8]])
        self.until("Next"); self.unpoint(); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)


class Vertical(Lesson):
    """C3 (note §4, lab lesson 4 Watch screen, lecture 1.2 clip 3). Illustrative. λ = 2/3, π₀ = 2, gap held at x = 3:
    adaptive expectations πᵉₜ = πₜ₋₁ → π = 4, 6, 8, 10 (π_t = 2 + 2t); gap 0 keeps π at 10. Long run πᵉ = π → x = 0 at any π
    (points 2, 6, 10). Slide 9: AD π = μ + ΔlnV − Δy (slope −1), AS vertical at g = 3; μ = 5, ΔlnV = 0 → π = 2; μ = 8 → π = 5.
    The lab's tasks use other numbers; its Watch question asks the boom's inflation after 5 years, 12 (the clip stops at 4 years)."""
    TITLE = "Why the long-run Phillips curve is vertical"
    REF = "1.2 c3"
    STEPS = [
        "Puzzle: output held 3% above natural. Inflation in years 1, 2, 3?",
        "Adaptive expectations: πᵉ = last year's π, so π = π₋₁ + λx.",
        "Tempting: year 1 is 4, so it stays at 4? No: year 2 is 6.",
        "Fill the table: 4, 6, 8, 10. Inflation accelerates.",
        "The curve shifts up 2 each year; the economy rides it up.",
        "Pause: π has reached 10. Which gap stops it rising?",
        "Gap 0: π stays at 10. Not accelerating, not back at 2.",
        "Long run: expectations right (πᵉ = π), so x = 0.",
        "At any inflation rate x = 0: the long-run curve is vertical.",
        "Slide 9 in growth rates: AD slopes down, AS vertical at g.",
        "Money growth 5 → 8: AD up 3, π 2 → 5, output growth stays 3.",
        "Now you can say why there is no long-run menu.",
    ]
    SAY = [
        "Here's a puzzle. Last year inflation was two percent. Now the central bank keeps output three percent above its natural "
        "level, every year. What happens to inflation in year one, year two, year three?",
        "Last clip, expected inflation was given. Now we need a rule for it. The simplest rule: people expect this year's inflation "
        "to equal last year's. Put that into the Phillips curve, and inflation equals last year's inflation, plus lambda times the gap.",
        "A tempting answer. In year one, inflation is two plus two: four. So it settles at four? No. Next year people expect four, "
        "and the same boom adds two again: six.",
        "So fill the table. Year one: expected two, the boom adds two: four. Year two: expected four, plus two: six. Year three: "
        "eight. Year four: ten. Inflation keeps accelerating.",
        "Draw it, with the gap across. Each year the short run curve shifts up by two, and the economy, held at a gap of three, "
        "rides it upward.",
        "Now pause and predict. Inflation has reached ten. What output gap would stop it rising any further? "
        "Think for three seconds.",
        "A gap of zero. Then lambda times the gap is zero, and inflation equals last year's: ten, year after year. "
        "It stops accelerating, but it doesn't go back to two.",
        "Now the long run. Expectations have caught up, so expected inflation equals actual inflation. Put that into the Phillips "
        "curve: inflation equals inflation, plus lambda times the gap. Inflation cancels from both sides, and the gap is zero. "
        "Whatever the inflation rate.",
        "So plot the long run points: inflation two, six and ten, each with a gap of zero. They line up on a vertical line. "
        "That is the long run Phillips curve: any inflation rate, the same output, the same unemployment.",
        "Slide nine draws the same idea in growth rates. Topic one point one gave us: money growth plus velocity growth equals "
        "inflation plus output growth. So demand slopes down: inflation equals mew, plus velocity growth, minus output growth. "
        "Take money growth five, velocity growth zero. Supply is vertical at natural growth, which is three. They meet at inflation two.",
        "Now raise money growth from five to eight. Demand shifts up by three. Supply is vertical, so output growth stays at three, "
        "and inflation rises from two to five. More money growth only buys more inflation.",
        "Now you can answer the puzzle. Hold output above natural, and inflation doesn't settle: it climbs two points every year. "
        "Only a zero gap stops it, and in the long run any inflation rate comes with the same output. That is Taylor's summary: "
        "no long run trade off. Next: what does the data say?",
    ]

    def construct(self):
        self.begin()
        lam = 2 / 3
        assert [round(2 + 2 * t, 9) for t in (1, 2, 3, 4)] == [4, 6, 8, 10] and round(lam * 3, 9) == 2
        assert 5 + 0 - 3 == 2 and 8 + 0 - 3 == 5
        BLUE, ORANGE = ACCENT, WARM
        pe_line = lambda sc, pe, x0=-4, x1=4: Line(sc(x0, pe + lam * x0), sc(x1, pe + lam * x1))  # noqa: E731
        LEFT_C = np.array([-3.55, 1.45, 0])
        RC = np.array([3.3, -0.85, 0])

        # ---- 1. puzzle ----
        big = VGroup(T("Last year: inflation 2%", 38),
                     T("Output 3% above natural, every year", 38),
                     T("Inflation in years 1, 2, 3 = ?", 40, WARM)).arrange(DOWN, buff=0.45).move_to(DOWN * 0.4)
        self.play(*self.step(1), run_time=0.6)
        self.until("Last"); self.play(FadeIn(big[0]), run_time=0.4)
        self.until("output"); self.play(FadeIn(big[1]), run_time=0.4)
        self.until("What"); self.play(FadeIn(big[2]), run_time=0.4)
        self.hold()

        # ---- 2. adaptive expectations ----
        bg = RoundedRectangle(width=6.5, height=2.2, corner_radius=0.12, fill_color=PANEL, fill_opacity=1,
                              stroke_color=SOFT, stroke_width=1.5).move_to(LEFT_C + np.array([0, -0.15, 0])).set_z_index(-1)
        head = T("Phillips curve (clip 2)", 22, SOFT).move_to(bg.get_corner(UL) + np.array([0.25, -0.3, 0]), aligned_edge=LEFT)
        EQ_C = LEFT_C + np.array([0, 0.0, 0])
        q1 = M(r"\pi_t", "=", r"\pi^e_t", r"+\lambda x_t", size=48).move_to(EQ_C)
        rule = M(r"\pi^e_t", "=", r"\pi_{t-1}", size=40, color=WARM).move_to(LEFT_C + np.array([0, -0.75, 0]))
        rname = T("adaptive expectations", 20, WARM).next_to(rule, RIGHT, buff=0.35)
        VGroup(rule, rname).move_to(LEFT_C + np.array([0, -0.75, 0]))   # centred inside the card
        self.play(*self.step(2), FadeOut(big), run_time=0.4)
        self.until("Last"); self.play(FadeIn(bg), FadeIn(head), FadeIn(q1), run_time=0.5); self.point(q1[2])
        self.until("rule", 2); self.play(FadeIn(rule), FadeIn(rname), run_time=0.4); self.point(rule)
        self.until("Put"); self.unpoint()
        q2 = M(r"\pi_t", "=", r"\pi_{t-1}", r"+\lambda x_t", size=48).move_to(EQ_C)
        self.play(TransformMatchingTex(q1, q2), run_time=0.9)
        self.until("lambda"); self.point(q2[3])
        self.hold()

        # ---- 3. wrong answer first ----
        self.unpoint()
        self.play(*self.step(3), run_time=0.3)
        R = np.array([3.3, 0.9, 0])
        r1 = M(r"\text{year 1: }", "2", "+", "2", "=", "4", size=44).move_to(R)
        s1 = T("so it settles at 4 ?", 32, WARM).next_to(r1, DOWN, buff=0.4)
        r2 = M(r"\text{year 2: }", "4", "+", "2", "=", "6", size=44).next_to(s1, DOWN, buff=0.5).align_to(r1, LEFT)
        self.until("tempting"); self.play(FadeIn(r1), run_time=0.4)
        self.until("four"); self.point(r1[5], inputs=[r1[1], r1[3]])
        self.until("settles"); self.unpoint(); self.play(FadeIn(s1), run_time=0.4)
        cross = T("✗", 40, BAD).next_to(s1, RIGHT, buff=0.25)
        self.until("No"); self.play(FadeIn(cross), s1.animate.set_color(SOFT), run_time=0.3)
        self.until("expect"); self.play(FadeIn(r2[:2]), run_time=0.4); self.point(r2[1], inputs=[r1[5]])
        self.until("adds"); self.play(FadeIn(r2[2:4]), run_time=0.3)
        self.until("six"); self.play(FadeIn(r2[4:]), run_time=0.3); self.point(r2[5], inputs=[r2[1], r2[3]])
        self.hold()

        # ---- 4. the table ----
        self.unpoint()
        self.play(*self.step(4), FadeOut(VGroup(r1, s1, cross, r2)), FadeOut(VGroup(bg, head, rule, rname)),
                  q2.animate.move_to(np.array([-3.55, 1.95, 0])).scale(0.62), run_time=0.5)
        rows = [["t", r"\pi^e_t", r"\lambda x_t", r"\pi_t"]] + [["", "", "", ""] for _ in range(5)]
        tb = Table(rows, widths=[1.0, 1.25, 1.25, 1.25], row_h=0.55, size=34, head_size=32)
        tb.shift(UP * (0.8 - tb.cells[0][0].get_y()) + RIGHT * (-3.55 - tb.get_x()))
        tnote = T("λ = 2/3, gap x = 3 every year", 20, SOFT).next_to(tb, DOWN, buff=1.05)
        self.until("fill"); self.play(FadeIn(tb), FadeIn(tnote), run_time=0.5)
        for r in range(1, 6):
            tb.put(r, 0, tb.make(r, 0, str(r), SOFT)) if r <= 4 else None
        self.play(FadeIn(VGroup(*[tb.cells[r][0] for r in range(1, 5)])), run_time=0.3)

        def fill(r, vals, colors=(INK, INK, INK)):
            cells = [tb.make(r, c + 1, v, colors[c]) for c, v in enumerate(vals)]
            return cells

        c1 = fill(1, ("2", "2", "4"))
        self.until("expected"); self.play(FadeIn(c1[0]), run_time=0.3); tb.put(1, 1, c1[0]); self.point(c1[0])
        self.until("adds"); self.play(FadeIn(c1[1]), run_time=0.3); tb.put(1, 2, c1[1]); self.point(c1[1])
        self.until("four"); self.play(FadeIn(c1[2]), run_time=0.3); tb.put(1, 3, c1[2]); self.point(c1[2], inputs=[c1[0], c1[1]])
        c2 = fill(2, ("4", "2", "6"))
        self.until("expected", 2); self.play(FadeIn(c2[0]), run_time=0.3); tb.put(2, 1, c2[0]); self.point(c2[0], inputs=[c1[2]])
        self.until("plus"); self.play(FadeIn(c2[1]), run_time=0.3); tb.put(2, 2, c2[1]); self.point(c2[1])
        self.until("six"); self.play(FadeIn(c2[2]), run_time=0.3); tb.put(2, 3, c2[2]); self.point(c2[2], inputs=[c2[0], c2[1]])
        c3 = fill(3, ("6", "2", "8"))
        self.until("eight"); self.play(FadeIn(VGroup(*c3)), run_time=0.4)
        for i, m in enumerate(c3): tb.put(3, i + 1, m)
        self.point(c3[2], inputs=[c3[0], c3[1]])
        c4 = fill(4, ("8", "2", "10"))
        self.until("ten"); self.play(FadeIn(VGroup(*c4)), run_time=0.4)
        for i, m in enumerate(c4): tb.put(4, i + 1, m)
        self.point(c4[2], inputs=[c4[0], c4[1]])
        self.until("accelerating"); self.unpoint()
        pibr = self.brace(list(tb.column(3, range(1, 5))), RIGHT, label=T("rising", 22, WARM))
        self.hold()

        # ---- 5. draw it ----
        self.play(*self.step(5), FadeOut(pibr), run_time=0.4)
        sp, sc = panel((-4, 4), (-2, 12), (-4, -2, 0, 2, 4), (0, 2, 4, 6, 8, 10, 12),
                       "output gap x (log points)", "inflation π (%)", RC, w=5.0, h=4.4)
        self.until("Draw"); self.play(FadeIn(sp), run_time=0.5)
        lines, labs = {}, {}
        cols = {2: SOFT, 4: BLUE, 6: BLUE, 8: BLUE}
        for pe in (2, 4, 6, 8):
            lines[pe] = pe_line(sc, pe).set_color(ORANGE if pe == 2 else BLUE).set_stroke(width=4)
            labs[pe] = T(f"πᵉ = {pe}", 20, ORANGE if pe == 2 else BLUE).next_to(sc(-1.6, pe + lam * -1.6), UL, buff=0.04)
        self.play(Create(lines[2]), FadeIn(labs[2]), run_time=0.5)
        self.until("shifts")
        for pe in (4, 6, 8):
            self.play(Create(lines[pe]), FadeIn(labs[pe]), run_time=0.5)
        dots = []
        d = Dot(sc(3, 4), color=ORANGE, radius=0.1); dots.append(d)
        self.until("economy"); self.play(FadeIn(d, scale=1.5), run_time=0.3); self.point(d)
        self.until("three")
        for yv in (6, 8, 10):
            d = Dot(sc(3, yv), color=ORANGE, radius=0.1); dots.append(d)
            self.play(FadeIn(d, scale=1.5), run_time=0.3); self.point(d)
        self.until("upward"); self.unpoint()
        climb = Arrow(sc(3.5, 3.6), sc(3.5, 9.6), buff=0, color=ORANGE, stroke_width=4, max_tip_length_to_length_ratio=0.12)
        self.play(GrowArrow(climb), run_time=0.5)
        self.hold()

        # ---- 6. pause and predict ----
        self.unpoint()
        self.play(*self.step(6), FadeOut(climb), run_time=0.3)
        q = T("gap x = ?", 28, WARM).next_to(sc(3, 10), LEFT, buff=0.35)
        self.until("ten"); self.point(dots[3])
        self.until("What"); self.play(FadeIn(q), run_time=0.3)
        self.hold(-0.3)
        self.unpoint()
        self.countdown(3, where=np.array([-3.55, -3.35, 0]))

        # ---- 7. gap zero ----
        self.play(*self.step(7), FadeOut(q), run_time=0.3)
        row5 = [tb.make(5, 0, "5", SOFT), tb.make(5, 1, "10"), tb.make(5, 2, "0", WARM), tb.make(5, 3, "10")]
        l10 = pe_line(sc, 10, -4, 3).set_color(BLUE).set_stroke(width=4)
        t10 = T("πᵉ = 10", 20, BLUE).next_to(sc(-1.6, 10 + lam * -1.6), UL, buff=0.04)
        d0 = Dot(sc(0, 10), color=WARM, radius=0.12)
        self.until("zero"); self.play(FadeIn(row5[0]), FadeIn(row5[2]), Create(l10), FadeIn(t10), FadeIn(d0, scale=1.5), run_time=0.5)
        tb.put(5, 0, row5[0]); tb.put(5, 2, row5[2]); self.point(row5[2])
        self.until("ten"); self.play(FadeIn(row5[1]), FadeIn(row5[3]), run_time=0.3)
        tb.put(5, 1, row5[1]); tb.put(5, 3, row5[3]); self.point(row5[3], inputs=[row5[1], row5[2]])
        self.until("two"); self.point(c1[0])
        self.hold()

        # ---- 8. long run: x = 0 ----
        self.unpoint()
        self.play(*self.step(8), FadeOut(Group(tb, tnote, q2, *dots, *lines.values(), *labs.values(), l10, t10, d0, sp)), run_time=0.5)
        lr = T("long run: πᵉ = π", 28, WARM).move_to(np.array([-3.55, 2.0, 0]))
        e1 = M(r"\pi_t", "=", r"\pi^e_t", r"+\lambda x_t", size=56).move_to(np.array([0, 0.3, 0]))
        self.until("Now"); self.play(FadeIn(lr), FadeIn(e1), run_time=0.5)
        self.until("actual"); self.point(lr)
        e2 = M(r"\pi_t", "=", r"\pi_t", r"+\lambda x_t", size=56).move_to(e1)
        self.until("Put"); self.unpoint(); self.play(TransformMatchingTex(e1, e2), run_time=0.9)
        e3 = M("0", "=", r"\lambda x_t", size=56).move_to(e1)
        self.until("cancels"); self.play(TransformMatchingTex(e2, e3), run_time=0.9)
        e4 = M(r"x_t", "=", "0", size=56, color=WARM).move_to(e1)
        self.until("zero"); self.play(TransformMatchingTex(e3, e4), run_time=0.8); self.point(e4)
        any_ = T("whatever the inflation rate", 28, SOFT).next_to(e4, DOWN, buff=0.5)
        self.until("Whatever"); self.play(FadeIn(any_), run_time=0.4)
        self.hold()

        # ---- 9. vertical ----
        self.unpoint()
        self.play(*self.step(9), FadeOut(Group(any_, lr)), e4.animate.scale(0.7).move_to(np.array([-3.55, 1.6, 0])), run_time=0.5)
        sp2, sc2 = panel((-4, 4), (-2, 12), (-4, -2, 0, 2, 4), (0, 2, 4, 6, 8, 10, 12),
                         "output gap x (log points)", "inflation π (%)", RC, w=5.0, h=4.4)
        self.play(FadeIn(sp2), run_time=0.4)
        grey = []
        for pe in (2, 6, 10):
            ln = pe_line(sc2, pe, -4, 3 if pe == 10 else 4).set_color(SOFT).set_stroke(width=3)
            grey.append(ln)
        self.play(*[Create(g) for g in grey], run_time=0.6)
        pts = []
        for word, pe in (("two", 2), ("six", 6), ("ten", 10)):
            d = Dot(sc2(0, pe), color=WARM, radius=0.1); pts.append(d)
            self.until(word); self.play(FadeIn(d, scale=1.5), run_time=0.3); self.point(d)
        vline = Line(sc2(0, -2), sc2(0, 12), color=BLUE, stroke_width=5)
        self.until("vertical"); self.unpoint(); self.play(Create(vline), run_time=0.6)
        vl = T("long-run curve", 22, BLUE).next_to(sc2(0, 11.5), RIGHT, buff=0.4)
        self.until("That"); self.play(FadeIn(vl), run_time=0.3); self.point(vline)
        self.hold()

        # ---- 10. slide 9: AD / AS in growth rates ----
        self.unpoint()
        self.play(*self.step(10), FadeOut(Group(sp2, vline, vl, e4, *grey, *pts)), run_time=0.5)
        card_bg = RoundedRectangle(width=6.5, height=2.3, corner_radius=0.12, fill_color=PANEL, fill_opacity=1,
                                   stroke_color=SOFT, stroke_width=1.5).move_to(np.array([-3.55, 1.0, 0])).set_z_index(-1)
        ch = T("topic 1.1: quantity equation in growth rates", 20, SOFT).move_to(card_bg.get_corner(UL) + np.array([0.25, -0.3, 0]), aligned_edge=LEFT)
        qe = M(r"\mu", "+", r"\Delta\ln V", "=", r"\pi", "+", r"\Delta y", size=44).move_to(np.array([-3.55, 1.3, 0]))
        qd = M(r"\pi", "=", r"\mu", "+", r"\Delta\ln V", "-", r"\Delta y", size=44).move_to(qe)
        sp3, sc3 = panel((-2, 8), (-4, 10), (-2, 0, 2, 4, 6, 8), (-4, -2, 0, 2, 4, 6, 8, 10),
                         "output growth Δy (%)", "inflation π (%)", RC, w=5.0, h=4.4)
        self.until("Slide"); self.play(FadeIn(sp3), run_time=0.4)
        self.until("Topic"); self.play(FadeIn(card_bg), FadeIn(ch), FadeIn(qe), run_time=0.5); self.point(qe)
        self.until("So"); self.unpoint(); self.play(TransformMatchingTex(qe, qd), run_time=0.9)
        ad1 = Line(sc3(-2, 7), sc3(8, -3), color=ORANGE, stroke_width=4)
        adl = T("AD", 24, ORANGE).next_to(sc3(-1.4, 6.4), UR, buff=0.1)
        self.until("slopes"); self.play(Create(ad1), FadeIn(adl), run_time=0.7); self.point(ad1)
        given = T("μ = 5, Δln V = 0, g = 3", 24, WARM).move_to(np.array([-3.55, 0.3, 0]))
        self.until("five"); self.unpoint(); self.play(FadeIn(given), run_time=0.4); self.point(given)
        asl = Line(sc3(3, -4), sc3(3, 10), color=BLUE, stroke_width=4)
        asx = T("AS", 24, BLUE).next_to(sc3(3, 9.4), RIGHT, buff=0.3)
        self.until("vertical"); self.unpoint(); self.play(Create(asl), FadeIn(asx), run_time=0.6)
        self.until("three"); self.point(asl)
        eq1 = Dot(sc3(3, 2), color=WARM, radius=0.12)
        self.until("meet"); self.unpoint(); self.play(FadeIn(eq1, scale=1.5), run_time=0.3); self.point(eq1)
        self.hold()

        # ---- 11. raise money growth ----
        self.unpoint()
        self.play(*self.step(11), run_time=0.3)
        ad2 = Line(sc3(-2, 10), sc3(8, 0), color=WARM, stroke_width=4)
        adl2 = T("μ = 8", 22, WARM).next_to(sc3(6.4, 1.6), UR, buff=0.05)
        self.until("eight"); self.play(Create(ad2), FadeIn(adl2), run_time=0.7)
        up = Arrow(sc3(5, 0), sc3(5, 3), buff=0, color=WARM, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        upl = T("+3", 24, WARM).next_to(up, LEFT, buff=0.1)
        self.until("shifts"); self.play(GrowArrow(up), FadeIn(upl), run_time=0.5)
        eq2 = Dot(sc3(3, 5), color=WARM, radius=0.12)
        calc = M("8", "-", "3", "=", "5", size=40).move_to(np.array([-3.55, -0.5, 0]))
        self.until("stays"); self.point(asl)
        self.until("five", 2); self.play(FadeIn(eq2, scale=1.5), FadeIn(calc), run_time=0.4)
        self.point(calc[4], inputs=[calc[0], calc[2]])
        self.hold()

        # ---- 12. payoff ----
        self.unpoint()
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        p1 = VGroup(T("Boom held, adaptive expectations:", 30), M(r"\pi_t", "=", "2", "+", "2t", r"\quad(4,\ 6,\ 8,\ 10,\ \ldots)", size=44)
                    ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        p2 = VGroup(T("Long run:", 30), M(r"x", "=", "0", r"\ \text{at any inflation rate}", size=44)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        tay = T("Taylor (1996), slide 8: no long-run trade-off between inflation and unemployment", 24, SOFT)
        nxt = T("Next: what does the data say?", 28, SOFT)
        end = VGroup(p1, p2, tay, nxt).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(DOWN * 0.3)
        self.play(FadeIn(p1, shift=UP * 0.1), run_time=0.5)
        self.until("Only"); self.play(FadeIn(p2, shift=UP * 0.1), run_time=0.5)
        self.until("Taylor's"); self.play(FadeIn(tay), run_time=0.4)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)


class Evidence(Lesson):
    """C4 (note §5, lab lesson 5 Watch screen, lecture 1.2 clip 4). Illustrative. π − 3 = d + s, Δy − 3 = d − s. Four quarters
    (π, Δy) = (1,1), (5,5) demand (d = ∓2) and (1,5), (5,1) supply (s = ∓2): products 4, 4, −4, −4, sum 0, ρ = 0.
    Add (5,5) ×2 and (1,1) ×2: Σd² = 6 × 4 = 24, Σs² = 2 × 4 = 8, ρ = (24 − 8)/(24 + 8) = 16/32 = 0.5.
    The cloud is simulated (n = 60, seeded), in the style of Walsh Fig. 1.5. Long-run studies from Walsh ch. 1 p. 7.
    The lab's tasks use other numbers; its Watch question asks ρ for Σd² = 6, Σs² = 18 (−0.5)."""
    TITLE = "The evidence: why the cloud has no slope"
    REF = "1.2 c4"
    STEPS = [
        "Puzzle: US quarters, 1960–2015. High inflation, high output growth?",
        "The answer: a cloud with no slope (simulated, like Walsh Fig. 1.5).",
        "Tempting: no slope, so money does not move output? It doesn't follow.",
        "Two shocks: demand moves π and Δy together, supply apart.",
        "Four quarters, averages 3: demand quarters 1–2, supply quarters 3–4.",
        "The products add up to 0: so ρ = 0, a square of dots.",
        "Pause: add four demand quarters. Does ρ turn positive?",
        "ρ = (Σd² − Σs²)/(Σd² + Σs²) = (24 − 8)/(24 + 8) = 0.5.",
        "The long run: studies disagree.",
        "A positive inflation–unemployment link is not the 1960s menu.",
        "Now you can say why a flat cloud hides a short-run link.",
    ]
    SAY = [
        "Here's a puzzle. Theory says that in the short run, inflation and output growth rise together. Walsh plots two hundred "
        "and twenty four quarters of US data, one dot per quarter. Do high inflation quarters have high output growth?",
        "Here is the answer, in a cloud like Walsh's figure one point five, which is slide ten. Each dot is one quarter: "
        "inflation across, output growth up. The cloud has no slope at all.",
        "A tempting conclusion: no slope, so money does not move output. But that doesn't follow. Look at what moves each dot.",
        "Two kinds of shocks move a quarter's dot. A demand shock, like more money growth, pushes inflation and output growth "
        "up together: up and to the right. A supply shock, like an oil price rise, pushes inflation up and output growth down: "
        "down and to the right.",
        "Take four quarters, with averages of three. Quarter one: inflation one, output growth one, both two below average, "
        "product four. Quarter two: five and five, product four. Quarters one and two are demand quarters. Quarter three: "
        "inflation one, output growth five: minus two and plus two, product minus four. Quarter four: five and one, product "
        "minus four. Quarters three and four are supply quarters.",
        "Now add up the products. Four plus four minus four minus four is zero. So the covariance is zero, and so is the "
        "correlation. The four dots form a square: no slope, even though every demand quarter did move output.",
        "Now pause and predict. Add four more demand quarters: two at five and five, and two at one and one. Does the "
        "correlation turn positive, negative, or stay at zero? Think for three seconds.",
        "Positive. Demand shocks: six quarters, each two squared, which is four, so twenty four. Supply shocks: two quarters, "
        "eight. The correlation is demand squares minus supply squares, over their total: twenty four minus eight, over twenty "
        "four plus eight. That is sixteen over thirty two: zero point five. More demand shocks, a positive slope.",
        "Now the long run. Does a permanent change in money or inflation change output for good? The studies disagree. Some "
        "find no effect. Barro finds a negative link between inflation and growth. Bullard and Keating find that it depends on "
        "how high inflation is. Berentsen, Menzio and Wright find that inflation and unemployment move together, positively.",
        "Does a positive link between inflation and unemployment revive the nineteen sixties menu? No. The menu says lower "
        "unemployment for higher inflation: a negative link. This is the opposite sign. And the consensus, Taylor on slide "
        "eight: no long run trade off.",
        "Now you can answer the puzzle. Quarter by quarter, demand and supply shocks cancel, so the cloud has no slope, yet each "
        "demand quarter moves output. In the long run, no trade off. Next: interest rates and inflation.",
    ]

    def construct(self):
        self.begin()
        BLUE, ORANGE = ACCENT, WARM
        RC = np.array([3.3, -0.85, 0])
        LC = np.array([-3.55, 1.0, 0])
        # numbers (checked)
        quarters = [(1, 1), (5, 5), (1, 5), (5, 1)]
        prods = [(p - 3) * (y - 3) for p, y in quarters]
        assert prods == [4, 4, -4, -4] and sum(prods) == 0
        sd2, ss2 = 6 * 4, 2 * 4
        assert (sd2 - ss2, sd2 + ss2) == (16, 32) and (sd2 - ss2) / (sd2 + ss2) == 0.5
        # simulated cloud: pi = 3 + d + s, dy = 3 + d - s, equal demand and supply variance, seeded, small |rho|
        rs = np.random.RandomState(4)
        d, s = rs.randn(60), rs.randn(60)
        cp, cy = 3 + d + s, 3 + d - s
        rho0 = float(np.corrcoef(cp, cy)[0, 1])
        assert abs(rho0) < 0.05 and cp.min() > -0.5 and cp.max() < 6.5 and cy.min() > -0.5 and cy.max() < 6.5, rho0

        sp, sc = panel((-1, 7), (-1, 7), (0, 2, 4, 6), (0, 2, 4, 6), "inflation π (%)", "output growth Δy (%)", RC, w=5.0, h=4.4)

        # ---- 1. puzzle ----
        big = VGroup(T("Theory: in the short run, inflation and output growth rise together", 32),
                     T("US data: 224 quarters, 1960:1–2015:4, one dot per quarter", 32),
                     T("High-inflation quarters = high output growth ?", 38, WARM)).arrange(DOWN, buff=0.5).move_to(DOWN * 0.4)
        self.play(*self.step(1), run_time=0.6)
        self.until("Theory"); self.play(FadeIn(big[0]), run_time=0.4)
        self.until("Walsh"); self.play(FadeIn(big[1]), run_time=0.4)
        self.until("Do"); self.play(FadeIn(big[2]), run_time=0.4)
        self.hold()

        # ---- 2. the cloud ----
        self.play(*self.step(2), FadeOut(big), run_time=0.4)
        note = VGroup(T("simulated cloud, in the style of", 24, SOFT), T("Walsh Fig. 1.5 (slide 10)", 24, SOFT),
                      T("US 1960:1–2015:4: no slope", 30, WARM)).arrange(DOWN, buff=0.25).move_to(LC)
        cloud = VGroup(*[Dot(sc(float(a), float(b)), radius=0.06, color=BLUE).set_opacity(0.8) for a, b in zip(cp, cy)])
        self.until("answer"); self.play(FadeIn(sp), FadeIn(note[:2]), run_time=0.5)
        self.until("Each"); self.play(FadeIn(cloud, lag_ratio=0.03), run_time=1.6)
        self.until("slope"); self.play(FadeIn(note[2]), run_time=0.4)
        flat = Line(sc(-0.6, 3), sc(6.6, 3), color=OK, stroke_width=4)
        self.play(Create(flat), run_time=0.5); self.point(flat)
        self.hold()

        # ---- 3. wrong conclusion ----
        self.unpoint()
        self.play(*self.step(3), FadeOut(flat), run_time=0.3)
        wr = VGroup(T("no slope", 32), T("so money does not move output ?", 32, WARM)).arrange(DOWN, buff=0.3).move_to(LC + np.array([0, -0.2, 0]))
        wr.scale_to_fit_width(5.6)
        cross = T("✗", 44, BAD).next_to(wr, DOWN, buff=0.3)
        self.until("tempting"); self.play(FadeOut(note), FadeIn(wr), run_time=0.4)
        self.until("But"); self.play(FadeIn(cross), wr[1].animate.set_color(SOFT), run_time=0.4)
        self.hold()

        # ---- 4. two shocks ----
        self.play(*self.step(4), FadeOut(VGroup(wr, cross)), cloud.animate.set_opacity(0.15), run_time=0.5)
        e1 = M(r"\pi-3", "=", "d", "+", "s", size=42)
        e2 = M(r"\Delta y-3", "=", "d", "-", "s", size=42)
        cd = self.card("each quarter, deviation from average 3", VGroup(e1, e2).arrange(DOWN, buff=0.3, aligned_edge=LEFT), width=6.4)
        cd.move_to(LC)
        c0 = Dot(sc(3, 3), radius=0.1, color=INK)
        a1 = Arrow(sc(3, 3), sc(5, 5), buff=0.08, color=ORANGE, stroke_width=6, max_tip_length_to_length_ratio=0.18)
        a2 = Arrow(sc(3, 3), sc(5, 1), buff=0.08, color=OK, stroke_width=6, max_tip_length_to_length_ratio=0.18)
        l1 = T("demand", 24, ORANGE).next_to(a1.get_end(), UL, buff=0.05)
        l2 = T("supply", 24, OK).next_to(a2.get_end(), DL, buff=0.05)
        self.until("Two"); self.play(FadeIn(cd), FadeIn(c0), run_time=0.5)
        self.until("demand"); self.play(GrowArrow(a1), FadeIn(l1), run_time=0.5); self.point(e1[2])
        self.until("supply"); self.play(GrowArrow(a2), FadeIn(l2), run_time=0.5); self.point(e1[4])
        self.hold()

        # ---- 5. four quarters ----
        self.unpoint()
        rows = [["q", r"\pi", r"\Delta y", r"\pi-3", r"\Delta y-3", r"\text{prod.}"]] + [["", "", "", "", "", ""] for _ in range(5)]
        tb = Table(rows, widths=[0.6, 0.8, 0.9, 1.0, 1.15, 1.1], row_h=0.55, size=32, head_size=30)
        tb.shift(UP * (2.0 - tb.cells[0][0].get_y()) + RIGHT * (-3.55 - tb.get_x()))
        tnote = T("averages π̄ = 3, ḡ = 3; prod. = (π − 3)(Δy − 3)", 20, SOFT).next_to(tb, DOWN, buff=0.95)
        self.play(*self.step(5), FadeOut(VGroup(cd, a1, a2, l1, l2, c0)), FadeOut(cloud), run_time=0.5)
        self.play(FadeIn(tb), FadeIn(tnote), run_time=0.4)
        dots = []
        for k, (p, y) in enumerate(quarters, start=1):
            col = ORANGE if k <= 2 else OK
            r = k
            q_c = tb.make(r, 0, str(k), SOFT)
            cells = [tb.make(r, 1, str(p)), tb.make(r, 2, str(y)),
                     tb.make(r, 3, str(p - 3).replace("-", "-")), tb.make(r, 4, str(y - 3)), tb.make(r, 5, str(prods[k - 1]), WARM)]
            dt = Dot(sc(p, y), radius=0.12, color=col)
            lab = T(f"q{k}", 20, col).next_to(dt, UR if (p, y) in ((5, 5), (5, 1)) else UL, buff=0.05)
            dots.append(dt)
            self.until("Quarter", k)
            self.play(FadeIn(q_c), FadeIn(cells[0]), FadeIn(cells[1]), FadeIn(dt, scale=1.5), FadeIn(lab), run_time=0.4)
            tb.put(r, 0, q_c); tb.put(r, 1, cells[0]); tb.put(r, 2, cells[1])
            self.point(cells[0], inputs=[cells[1]])
            self.until("product", k)
            self.play(FadeIn(cells[2]), FadeIn(cells[3]), FadeIn(cells[4]), run_time=0.4)
            tb.put(r, 3, cells[2]); tb.put(r, 4, cells[3]); tb.put(r, 5, cells[4])
            self.point(cells[4], inputs=[cells[2], cells[3]])
            if k == 2:
                self.until("demand"); self.unpoint()
                dem = self.brace([tb.cells[1][5], tb.cells[2][5]], RIGHT, label=T("demand", 22, ORANGE))
            if k == 4:
                self.until("supply"); self.unpoint()
                sup = self.brace([tb.cells[3][5], tb.cells[4][5]], RIGHT, label=T("supply", 22, OK))
        self.hold()

        # ---- 6. sum is zero ----
        self.unpoint()
        self.play(*self.step(6), FadeOut(VGroup(dem, sup)), run_time=0.3)
        sumlab = tb.make(5, 0, r"\Sigma", SOFT)
        sumc = tb.make(5, 5, "0", WARM)
        rho0t = M(r"\rho", "=", "0", size=48, color=WARM).move_to(np.array([-3.55, -2.9, 0]))
        sq = Polygon(sc(1, 1), sc(5, 1), sc(5, 5), sc(1, 5), color=SOFT, stroke_width=2).set_stroke(opacity=0.7)
        sq_d = DashedVMobject(sq, num_dashes=28)
        self.until("add"); self.play(FadeIn(sumlab), FadeIn(sumc), run_time=0.4)
        tb.put(5, 0, sumlab); tb.put(5, 5, sumc)
        self.point(sumc, inputs=[tb.cells[r][5] for r in range(1, 5)])
        self.until("correlation"); self.unpoint(); self.play(FadeIn(rho0t), run_time=0.4); self.point(rho0t)
        self.until("square"); self.unpoint(); self.play(Create(sq_d), run_time=0.6)
        self.hold()

        # ---- 7. pause and predict ----
        self.unpoint()
        self.play(*self.step(7), run_time=0.3)
        extra, extra_l = [], []
        for (p, y), n in (((5, 5), 2), ((1, 1), 2)):
            for j in range(n):
                dd = Dot(sc(p, y) + np.array([0.0, 0.0, 0]) + RIGHT * (0.0 if j == 0 else 0.0), radius=0.12 + 0.07 * (j + 1),
                         color=ORANGE, fill_opacity=0.35, stroke_color=ORANGE, stroke_width=3)
                extra.append(dd)
            extra_l.append(T("+2", 22, ORANGE).next_to(sc(p, y), DR if p == 5 else DL, buff=0.22))
        q = M(r"\rho", "=", "?", size=48, color=WARM).move_to(np.array([-3.55, -2.9, 0]))
        self.until("Add"); self.play(FadeIn(VGroup(*extra), scale=1.4), FadeIn(VGroup(*extra_l)), run_time=0.5)
        self.until("Does"); self.play(FadeOut(rho0t), FadeIn(q), run_time=0.3)
        self.hold(-0.3)
        self.countdown(3, where=np.array([-3.55, -3.55, 0]))

        # ---- 8. the sums and rho = 0.5 ----
        self.play(*self.step(8), FadeOut(Group(tb, tnote, q)), run_time=0.5)
        h1 = M(r"\Sigma d^2", "=", "6", r"\times", "4", "=", "24", size=44, color=ORANGE).move_to(np.array([-3.55, 2.2, 0]))
        h2 = M(r"\Sigma s^2", "=", "2", r"\times", "4", "=", "8", size=44, color=OK).move_to(np.array([-3.55, 1.3, 0]))
        f1 = M(r"\rho", "=", r"\frac{\Sigma d^2-\Sigma s^2}{\Sigma d^2+\Sigma s^2}", size=48).move_to(np.array([-3.55, -0.3, 0]))
        f2 = M(r"\rho", "=", r"\frac{24-8}{24+8}", size=48).move_to(f1)
        f3 = M(r"\rho", "=", r"\frac{16}{32}", size=48).move_to(f1)
        f4 = M(r"\rho", "=", "0.5", size=56, color=WARM).move_to(f1)
        self.until("Demand"); self.play(FadeIn(h1), run_time=0.4); self.point(h1[6], inputs=[h1[2], h1[4]])
        self.until("Supply"); self.play(FadeIn(h2), run_time=0.4); self.point(h2[6], inputs=[h2[2], h2[4]])
        self.until("correlation"); self.unpoint(); self.play(FadeIn(f1), run_time=0.5)
        self.until("minus", 2); self.play(TransformMatchingTex(f1, f2), run_time=0.8)
        self.until("sixteen"); self.play(TransformMatchingTex(f2, f3), run_time=0.8)
        self.until("zero"); self.play(TransformMatchingTex(f3, f4), run_time=0.8); self.point(f4)
        pos = T("slope 0.5", 24, OK).move_to(sc(2.3, 4.1))
        reg = Line(sc(-0.4, 1.3), sc(6.4, 4.7), color=OK, stroke_width=4)   # OLS line: slope cov/var(π) = 16/32, through (3, 3)
        self.until("positive", 2); self.play(Create(reg), FadeIn(pos), run_time=0.6)
        self.hold()

        # ---- 9. the long run ----
        self.unpoint()
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        rows9 = [("Kormendi–Meguire, Geweke, …", "no long-run effect of money on output"),
                 ("Barro", "inflation and growth: negative"),
                 ("Bullard–Keating", "depends on the inflation level"),
                 ("Berentsen–Menzio–Wright", "inflation and unemployment: positive")]
        names = VGroup(*[T(a, 28, ACCENT) for a, _ in rows9]).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        finds = VGroup(*[T(b, 28) for _, b in rows9])
        for n_, f_ in zip(names, finds):
            f_.move_to(n_).align_to(n_, UP)
        board = VGroup(names, finds)
        for i in range(4):
            finds[i].next_to(names[i], RIGHT, buff=0.5)
        board.arrange(DOWN, buff=0)   # placeholder to keep a single group; re-lay below
        names.arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        for i in range(4):
            finds[i].next_to(names[i], RIGHT, buff=0.5, aligned_edge=DOWN)
        grp = VGroup(names, finds)
        # align finds in one column
        xcol = max(n_.get_right()[0] for n_ in names) + 0.5
        for i in range(4):
            finds[i].move_to([xcol, names[i].get_y(), 0], aligned_edge=LEFT)
        grp = VGroup(names, finds).move_to(DOWN * 0.7)
        hdr = T("Long run: does a permanent change in money or inflation change output?", 28, SOFT).next_to(grp, UP, buff=0.6)
        self.until("Now"); self.play(FadeIn(hdr), run_time=0.4)
        for i, w in enumerate(("Some", "Barro", "Bullard", "Berentsen")):
            self.until(w); self.play(FadeIn(names[i]), FadeIn(finds[i]), run_time=0.4); self.point(finds[i])
        self.hold()

        # ---- 10. menu vs positive; Taylor ----
        self.unpoint()
        self.play(*self.step(10), FadeOut(Group(grp, hdr)), run_time=0.5)

        def mini(center, title, down, col):
            frame = RoundedRectangle(width=4.6, height=3.0, corner_radius=0.12, fill_color=PANEL, fill_opacity=1,
                                     stroke_color=SOFT, stroke_width=1.5).move_to(center)
            ax = VGroup(Line(center + np.array([-1.7, -1.0, 0]), center + np.array([1.9, -1.0, 0]), color=SOFT, stroke_width=2),
                        Line(center + np.array([-1.7, -1.0, 0]), center + np.array([-1.7, 1.0, 0]), color=SOFT, stroke_width=2))
            a, b = (np.array([-1.2, 0.7, 0]), np.array([1.5, -0.6, 0])) if down else (np.array([-1.2, -0.6, 0]), np.array([1.5, 0.7, 0]))
            ln = Line(center + a, center + b, color=col, stroke_width=6)
            tl = T(title, 22, col).move_to(center + np.array([0, 1.2, 0]))
            xl = T("inflation", 18, SOFT).move_to(center + np.array([0.1, -1.3, 0]))
            yl = T("unemployment", 18, SOFT).rotate(PI / 2).move_to(center + np.array([-2.0, 0, 0]))
            return VGroup(frame, ax, ln, tl, xl, yl), ln

        m1, ln1 = mini(np.array([-3.4, 0.6, 0]), "1960s menu: negative", True, ORANGE)
        m2, ln2 = mini(np.array([3.4, 0.6, 0]), "Berentsen et al.: positive", False, BLUE)
        tay = T("Taylor (1996): no long-run trade-off between inflation and unemployment", 26, SOFT).move_to(DOWN * 1.9)
        self.until("menu"); self.play(FadeIn(m1), run_time=0.5); self.point(ln1)
        self.until("opposite"); self.play(FadeIn(m2), run_time=0.5); self.point(ln2)
        self.until("Taylor"); self.unpoint(); self.play(FadeIn(tay), run_time=0.5)
        self.hold()

        # ---- 11. payoff ----
        self.unpoint()
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        p1 = VGroup(T("Quarter by quarter:", 30), M(r"\rho", "=", "2w-1", r"\ \ (w:\ \text{share of demand shocks})", size=44)
                    ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        p1b = T("shocks cancel: no slope, yet every demand quarter moves output", 26, SOFT)
        p2 = VGroup(T("Long run:", 30), T("studies mixed; consensus: no long-run trade-off", 30)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        nxt = T("Next: interest rates and inflation", 28, SOFT)
        end = VGroup(p1, p1b, p2, nxt).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(DOWN * 0.3)
        self.until("Quarter"); self.play(FadeIn(VGroup(p1, p1b), shift=UP * 0.1), run_time=0.5)
        self.until("long"); self.play(FadeIn(p2, shift=UP * 0.1), run_time=0.5)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)


class Fisher(Lesson):
    """C5 (note §6, lab lesson 6 Watch screen, lecture 1.2 clip 5). Illustrative. Mankiw's 8% deposit with 5% inflation: 100 loaves at €1,
    €108 at €1.05 → 102.86 loaves (+2.86%); exact 1.08 = (1+r)(1.05); i ≈ r + π (π 0, 5, 10 → r ≈ 8, 3, −2; exact 8.00, 2.86, −1.82).
    μ 5 → 8 with g = 3, r = 2: π 2 → 5, i 4 → 7 (wrong answer 'i stays 4': real rate 4 − 5 = −1). Ex ante: i = 4 expecting π = 2, actual 5 → −1.
    Clouds are simulated (n = 60, seeded) in the style of Walsh Figs 1.3 and 1.4 (slope 1, intercept 2; then slope 1.5, more noise).
    Monnet–Weber 0.87 / 0.70 / 0.84 (Walsh pp. 7–8), Mankiw 0.77 / 0.76 (p. 112). Liquidity vs Fisher path 4 → 3 → 7 (invented dip, slide 28).
    The lab's tasks use other numbers; its Watch question asks i for μ = 9 (g = 3, r = 2 → 8)."""
    TITLE = "Interest rates and inflation: the Fisher equation"
    REF = "1.2 c5"
    STEPS = [
        "Puzzle: deposit at 8%, prices up 5%. How much richer?",
        "A loaf story: €108 buys 102.86 loaves, not 108.",
        "The exact rule: 1 + i = (1 + r)(1 + π).",
        "Drop the small cross term: i ≈ r + π.",
        "Pause: money growth rises from 5 to 8. What happens to i?",
        "Tempting: i stays 4? Then the real rate is −1.",
        "The rate follows expected inflation, not actual.",
        "The data: funds rate and inflation, 1960–2015 (simulated).",
        "After 1985: weaker, and a slope above 1.",
        "Across countries: money growth and long rates.",
        "In the short run money lowers i; in the long run it raises it.",
        "Now you can answer: about 3% real, and i up one-for-one.",
    ]
    SAY = [
        "Here's a puzzle. You deposit your savings at eight percent, and prices rise five percent. How much richer are you, in "
        "what you can buy? And if the central bank raises money growth by three points, what happens to the interest rate?",
        "Say you have a hundred euros, and a loaf costs one euro: a hundred loaves. After a year the bank pays eight percent: "
        "one hundred and eight euros. But a loaf now costs one euro five. One hundred and eight divided by one point oh five "
        "is one hundred and two point eight six loaves. Two point eight six percent more bread, not eight.",
        "Here is the rule behind it. One plus the nominal rate equals one plus the real rate, times one plus inflation. Here, "
        "one point oh eight equals one plus the real rate, times one point oh five. So one plus the real rate is one point oh two "
        "eight six, and the real rate is two point eight six percent.",
        "For small rates, multiply out and drop the tiny cross term, real rate times inflation. What is left is the Fisher "
        "equation: the nominal rate is about the real rate plus inflation. At eight percent: no inflation, real rate eight, "
        "exactly eight. Inflation five: about three, exactly two point eight six. Inflation ten: about minus two, exactly minus "
        "one point eight two.",
        "Now pause and predict. Real growth is three, and the real rate is two. Money growth is five, so inflation is two, and "
        "the nominal rate is four. Now money growth rises for good to eight. What happens to the nominal rate? Think for three seconds.",
        "A tempting answer: the nominal rate stays at four, since the real rate has not changed. But then lenders earn four minus "
        "five: minus one percent. Instead: inflation is mew minus g, eight minus three, five. The nominal rate is two plus five: "
        "seven. Money growth up three, the nominal rate up three: the Fisher effect.",
        "One more detail. The lender sets the rate before inflation is known. At four percent she expected inflation of two, so "
        "the expected real rate was two. If inflation turns out five, the real rate she earned is four minus five: minus one. "
        "The rate follows expected inflation.",
        "Does the data show it? Here is a cloud like Walsh's figure one point three: the US federal funds rate against inflation, "
        "nineteen sixty to twenty fifteen. The dots follow the forty five degree line shifted up by two, the average real rate. "
        "The fitted line sits on top of it.",
        "After nineteen eighty five, the picture changes. The correlation is much weaker, and the fitted line is steeper than one. "
        "The Fed raised the funds rate by more than the rise in inflation. That is policy at work, not just the Fisher effect.",
        "Across countries: Monnet and Weber, thirty one countries, nineteen sixty one to ninety eight. Money growth and long term "
        "interest rates correlate at zero point eight seven. Developed countries, zero point seven oh. Developing, zero point "
        "eight four. Mankiw finds similar numbers, zero point seven seven and zero point seven six.",
        "One last thing, from slide twenty eight. In the short run, prices fixed, more money lowers the nominal rate: the "
        "liquidity effect. In the long run, higher money growth raises expected inflation and the rate climbs: the Fisher "
        "effect. Four, then three, then seven.",
        "Now you can answer the puzzle. Eight percent with five percent inflation is about three percent real. And three points "
        "more money growth means three points more nominal interest, the real rate unchanged. Next: the exam link, then timing "
        "and causality.",
    ]

    def construct(self):
        self.begin()
        RC = np.array([3.3, -0.85, 0])
        LX = -3.55
        # numbers (checked)
        assert round(108 / 1.05, 2) == 102.86 and round((1.08 / 1.05 - 1) * 100, 2) == 2.86
        assert [round(8 - p) for p in (0, 5, 10)] == [8, 3, -2]
        assert [round((1.08 / (1 + p / 100) - 1) * 100, 2) for p in (0, 5, 10)] == [8.0, 2.86, -1.82]
        assert (5 - 3, 8 - 3) == (2, 5) and (2 + 2, 2 + 5) == (4, 7) and 4 - 5 == -1

        # ---- 1. puzzle ----
        big = VGroup(T("Deposit at 8% a year; prices rise 5%", 34),
                     T("How much richer, in what you can buy?", 34, WARM),
                     T("Money growth up 3 points: the interest rate ?", 34, WARM)).arrange(DOWN, buff=0.55).move_to(DOWN * 0.4)
        self.play(*self.step(1), run_time=0.6)
        self.until("deposit"); self.play(FadeIn(big[0]), run_time=0.4)
        self.until("How"); self.play(FadeIn(big[1]), run_time=0.4)
        self.until("central"); self.play(FadeIn(big[2]), run_time=0.4)
        self.hold()

        # ---- 2. loaf story ----
        self.play(*self.step(2), FadeOut(big), run_time=0.4)
        r1 = VGroup(T("Today", 28, SOFT), T("€100", 30), T("loaf €1", 30), T("= 100 loaves", 30)).arrange(RIGHT, buff=0.4)
        r2 = VGroup(T("A year on", 28, SOFT), T("€108", 30, ACCENT), T("loaf €1.05", 30, ACCENT)).arrange(RIGHT, buff=0.4)
        r3 = VGroup(T("€108 ÷ €1.05 =", 30), T("102.86 loaves", 30, WARM)).arrange(RIGHT, buff=0.4)
        rows = VGroup(r1, r2, r3).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(np.array([LX, 0.9, 0]))
        verdict = VGroup(T("+2.86% more bread", 34, WARM), T("(not +8%)", 26, SOFT)).arrange(RIGHT, buff=0.3).move_to(np.array([LX, -1.7, 0]))
        self.until("hundred"); self.play(FadeIn(r1), run_time=0.5)
        self.until("After"); self.play(FadeIn(r2), run_time=0.5)
        self.until("divided"); self.play(FadeIn(r3), run_time=0.5); self.point(r3[1], inputs=[r2[1], r2[2]])
        self.until("Two", 2); self.unpoint(); self.play(FadeIn(verdict), run_time=0.5); self.point(verdict[0])
        self.hold()

        # ---- 3. exact rule ----
        self.unpoint()
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        f1 = M("1+i", "=", r"(1+r)(1+\pi)", size=54).move_to(np.array([LX, 1.2, 0]))
        f2 = M("1.08", "=", r"(1+r)", r"\times", "1.05", size=54).move_to(f1)
        f3 = M("1+r", "=", "1.0286", size=54).move_to(f1)
        f4 = M("r", "=", r"2.86\%", size=60, color=WARM).move_to(f1)
        self.until("rule"); self.play(FadeIn(f1), run_time=0.5); self.point(f1)
        self.until("Here"); self.unpoint(); self.play(TransformMatchingTex(f1, f2), run_time=0.8)
        self.until("So"); self.play(TransformMatchingTex(f2, f3), run_time=0.8)
        self.until("percent"); self.play(TransformMatchingTex(f3, f4), run_time=0.8); self.point(f4)
        self.hold()

        # ---- 4. approximate Fisher equation and table ----
        self.unpoint()
        self.play(*self.step(4), FadeOut(f3 if False else f4), run_time=0.4)
        exp_ = M(r"1+i", "=", "1", "+", "r", "+", r"\pi", "+", r"r\pi", size=44).move_to(np.array([LX, 2.0, 0]))
        self.until("multiply"); self.play(FadeIn(exp_), run_time=0.5)
        self.until("drop"); self.point(exp_[8])
        fish = M("i", r"\approx", "r", "+", r"\pi", size=50)
        cd = self.card("Fisher equation", fish, width=4.6).move_to(np.array([LX, -2.7, 0]))
        self.until("Fisher"); self.unpoint(); self.play(FadeOut(exp_), FadeIn(cd), run_time=0.5); self.point(fish)
        rows4 = [[r"\pi", r"r\approx i-\pi", r"r\ \text{exact}"]] + [["", "", ""] for _ in range(3)]
        tb = Table(rows4, widths=[1.2, 2.3, 2.1], row_h=0.62, size=32, head_size=28)
        tb.shift(UP * (1.9 - tb.cells[0][0].get_y()) + RIGHT * (LX - tb.get_x()))
        tn = T("nominal rate i = 8% in every row", 22, SOFT).next_to(tb, DOWN, buff=0.75)
        self.until("At"); self.unpoint(); self.play(FadeIn(tb), FadeIn(tn), run_time=0.5)
        data4 = [(r"0\%", r"8\%", r"8.00\%"), (r"5\%", r"3\%", r"2.86\%"), (r"10\%", r"-2\%", r"-1.82\%")]
        cue4 = [("no", 1), ("five", 1), ("ten", 1)]
        for k, ((a, b, c), (w, o)) in enumerate(zip(data4, cue4), start=1):
            ca, cb, cc = tb.make(k, 0, a, SOFT), tb.make(k, 1, b, WARM), tb.make(k, 2, c)
            self.until(w, o); self.play(FadeIn(ca), FadeIn(cb), run_time=0.4)
            tb.put(k, 0, ca); tb.put(k, 1, cb)
            self.point(cb, inputs=[ca])
            self.until("exactly", k)
            self.play(FadeIn(cc), run_time=0.4); tb.put(k, 2, cc)
            self.point(cc)
        self.hold()

        # ---- 5. pause and predict ----
        self.unpoint()
        self.play(*self.step(5), FadeOut(Group(tb, tn)), run_time=0.4)
        rows5 = [[r"\mu", "g", r"\pi", "r", "i"], ["", "", "", "", ""], ["", "", "", "", ""]]
        t5 = Table(rows5, widths=[0.95] * 5, row_h=0.7, size=36, head_size=32)
        t5.shift(UP * (1.7 - t5.cells[0][0].get_y()) + RIGHT * (LX - t5.get_x()))
        note5 = T("% a year; illustrative", 22, SOFT).next_to(t5, DOWN, buff=0.7)
        self.play(FadeIn(t5), FadeIn(note5), run_time=0.4)
        vals1 = ["5", "3", "2", "2", "4"]
        cells1 = [t5.make(1, c, v, WARM if c == 4 else INK) for c, v in enumerate(vals1)]
        self.until("Real"); self.play(FadeIn(cells1[1]), FadeIn(cells1[3]), run_time=0.4)
        self.until("five"); self.play(FadeIn(cells1[0]), run_time=0.4)
        self.until("inflation", 1); self.play(FadeIn(cells1[2]), run_time=0.4); self.point(cells1[2], inputs=[cells1[0], cells1[1]])
        self.until("nominal", 2); self.play(FadeIn(cells1[4]), run_time=0.4); self.point(cells1[4], inputs=[cells1[2], cells1[3]])
        for c in range(5):
            t5.put(1, c, cells1[c])
        c8 = t5.make(2, 0, "8")
        self.until("rises"); self.unpoint(); self.play(FadeIn(c8), run_time=0.4); t5.put(2, 0, c8)
        qs = [t5.make(2, c, v, WARM) for c, v in ((2, "?"), (4, "?"))]
        g2, r2c = t5.make(2, 1, "3"), t5.make(2, 3, "2")
        self.play(FadeIn(g2), FadeIn(r2c), FadeIn(qs[0]), FadeIn(qs[1]), run_time=0.4)
        t5.put(2, 1, g2); t5.put(2, 3, r2c)
        self.until("What"); self.point(qs[1])
        self.hold(-0.3)
        self.countdown(3, where=np.array([LX, -2.2, 0]))

        # ---- 6. tempting answer, then the Fisher effect ----
        self.unpoint()
        self.play(*self.step(6), run_time=0.3)
        wr = T("i stays 4 ?", 34).move_to(np.array([LX + 0.0, -1.0, 0]))
        wr2 = M("4", "-", "5", "=", "-1", size=44, color=BAD).next_to(wr, DOWN, buff=0.3)
        cr = T("✗", 44, BAD).next_to(wr2, RIGHT, buff=0.4)
        self.until("tempting"); self.play(FadeIn(wr), run_time=0.4)
        self.until("But"); self.play(FadeIn(wr2), FadeIn(cr), run_time=0.5)
        pi8 = t5.make(2, 2, "5", WARM)
        i8 = t5.make(2, 4, "7", WARM)
        self.until("Instead")
        self.play(FadeOut(Group(wr, wr2, cr)), FadeOut(qs[0]), FadeOut(qs[1]), run_time=0.4)
        self.until("inflation", 1); self.play(FadeIn(pi8), run_time=0.4); t5.put(2, 2, pi8)
        self.point(pi8, inputs=[c8, g2])
        self.until("seven"); self.play(FadeIn(i8), run_time=0.4); t5.put(2, 4, i8)
        self.point(i8, inputs=[pi8, r2c])
        self.until("Fisher"); self.unpoint(); self.point(fish)
        self.hold()

        # ---- 7. ex ante / ex post ----
        self.unpoint()
        self.play(*self.step(7), FadeOut(note5), run_time=0.3)
        e1 = T("set at i = 4: expected π = 2, expected real rate 2", 24, SOFT).move_to(np.array([LX, -0.6, 0]))
        e2 = M("4", "-", "5", "=", "-1", size=42, color=WARM)
        e2t = T("actual π = 5: real rate earned", 24, SOFT)
        e3 = VGroup(e2t, e2).arrange(RIGHT, buff=0.3).move_to(np.array([LX, -1.4, 0]))
        e1.scale_to_fit_width(min(e1.width, 6.2))
        self.until("sets"); self.play(FadeIn(e1), run_time=0.5)
        self.until("turns"); self.play(FadeIn(e3), run_time=0.5); self.point(e2)
        self.until("expected", 3); self.unpoint(); self.point(e1)
        self.hold()

        # ---- 8. US cloud 1960-2015 ----
        self.unpoint()
        xs_, ys_ = (-1, 9), (0, 14)
        sp, sc = panel(xs_, ys_, (0, 2, 4, 6, 8), (0, 4, 8, 12), "inflation π (%)", "funds rate i (%)", RC, w=5.0, h=4.4)
        rs = np.random.RandomState(11)
        pi_c = np.clip(3 + 1.9 * rs.randn(60), -0.5, 8.5)
        i_c = 2 + pi_c + 0.8 * rs.randn(60)
        b1, a1 = np.polyfit(pi_c, i_c, 1)
        assert abs(b1 - 1) < 0.12 and abs(a1 - 2) < 0.5 and i_c.min() > 0 and i_c.max() < 13.5, (b1, a1)
        cloud1 = VGroup(*[Dot(sc(float(a), float(b)), radius=0.06, color=ACCENT).set_opacity(0.8) for a, b in zip(pi_c, i_c)])
        line45 = DashedVMobject(Line(sc(-0.6, 1.4), sc(8.6, 10.6), color=SOFT, stroke_width=3), num_dashes=22)
        fit1 = Line(sc(-0.6, a1 - 0.6 * b1), sc(8.6, a1 + 8.6 * b1), color=OK, stroke_width=4)
        self.play(*self.step(8), FadeOut(Group(e1, e3, t5, note5)), run_time=0.5)
        n8 = VGroup(T("simulated, in the style of", 24, SOFT), T("Walsh Fig. 1.3 (US 1960:1–2015:4)", 24, SOFT),
                    T("line: i = 2 + π", 30, WARM)).arrange(DOWN, buff=0.25).move_to(np.array([LX, 0.9, 0]))
        self.until("Here"); self.play(FadeIn(sp), FadeIn(n8[:2]), run_time=0.5)
        self.until("dots"); self.play(FadeIn(cloud1, lag_ratio=0.03), run_time=1.5)
        self.until("forty"); self.play(Create(line45), FadeIn(n8[2]), run_time=0.6); self.point(n8[2])
        self.until("fitted"); self.unpoint(); self.play(Create(fit1), run_time=0.5)
        self.hold()

        # ---- 9. after 1985 ----
        rs2 = np.random.RandomState(5)
        pi_d = np.clip(2.4 + 0.8 * rs2.randn(60), 0.8, 4.2)
        i_d = 0.5 + 1.5 * pi_d + 1.1 * rs2.randn(60)
        b2, a2 = np.polyfit(pi_d, i_d, 1)
        rho2 = float(np.corrcoef(pi_d, i_d)[0, 1])
        assert b2 > 1.2 and rho2 < 0.85 and i_d.min() > 0 and i_d.max() < 13.5, (b2, a2, rho2)
        cloud2 = VGroup(*[Dot(sc(float(a), float(b)), radius=0.06, color=WARM).set_opacity(0.8) for a, b in zip(pi_d, i_d)])
        x0, x1 = 0.5, 4.6
        fit2 = Line(sc(x0, a2 + b2 * x0), sc(x1, a2 + b2 * x1), color=OK, stroke_width=4)
        n9 = VGroup(T("simulated, in the style of", 24, SOFT), T("Walsh Fig. 1.4 (1985:1–2015:4)", 24, SOFT),
                    T("slope above 1 (here 1.5)", 30, WARM), T("the Fed reacts more than one-for-one", 24, SOFT)
                    ).arrange(DOWN, buff=0.25).move_to(np.array([LX, 0.9, 0]))
        self.play(*self.step(9), FadeOut(Group(cloud1, fit1, n8)), run_time=0.5)
        self.play(FadeIn(n9[:2]), run_time=0.4)
        self.until("picture"); self.play(FadeIn(cloud2, lag_ratio=0.03), run_time=1.2)
        self.until("steeper"); self.play(Create(fit2), FadeIn(n9[2]), run_time=0.6); self.point(n9[2])
        self.until("Fed"); self.unpoint(); self.play(FadeIn(n9[3]), run_time=0.4)
        self.hold()

        # ---- 10. across countries ----
        self.unpoint()
        self.play(*self.step(10), *self.clear_but(cd), run_time=0.5)
        rows10 = [("Monnet–Weber: 31 countries, 1961–98", "0.87"), ("developed countries", "0.70"), ("developing countries", "0.84"),
                  ("Mankiw: US over time / 100 countries", "0.77 / 0.76")]
        nm = VGroup(*[T(a, 28, ACCENT if k == 0 else INK) for k, (a, _) in enumerate(rows10)]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        vv = VGroup(*[T(b, 30, WARM) for _, b in rows10])
        for n_, v_ in zip(nm, vv):
            v_.move_to([nm.get_right()[0] + 2.0, n_.get_y(), 0], aligned_edge=LEFT)
        grp = VGroup(nm, vv).move_to(UP * 0.05)
        hdr = T("correlation: money growth (or inflation) and long-term interest rates", 26, SOFT).next_to(grp, UP, buff=0.5)
        self.until("Across"); self.play(FadeIn(hdr), run_time=0.4)
        self.until("thirty"); self.play(FadeIn(nm[0]), FadeIn(vv[0]), run_time=0.4); self.point(vv[0])
        self.until("developed"); self.play(FadeIn(nm[1]), FadeIn(vv[1]), run_time=0.4); self.point(vv[1])
        self.until("developing"); self.play(FadeIn(nm[2]), FadeIn(vv[2]), run_time=0.4); self.point(vv[2])
        self.until("Mankiw"); self.play(FadeIn(nm[3]), FadeIn(vv[3]), run_time=0.4); self.point(vv[3])
        self.hold()

        # ---- 11. liquidity vs Fisher ----
        self.unpoint()
        self.play(*self.step(11), *self.clear_but(cd), run_time=0.5)
        sp3_full, sc3 = panel((0, 4), (0, 8), (), (0, 2, 4, 6), "time", "nominal rate i (%)", RC, w=5.0, h=4.2)
        sp3 = VGroup(sp3_full[0], sp3_full[1], sp3_full[3], sp3_full[5])
        cats = VGroup(*[T(w_, 22, SOFT).move_to(sc3(x_, 0) + DOWN * 0.45) for x_, w_ in ((1, "before"), (2, "impact"), (3, "long run"))])
        pts = [sc3(1, 4), sc3(2, 3), sc3(3, 7)]
        d3 = [Dot(p_, radius=0.12, color=c_) for p_, c_ in zip(pts, (INK, ACCENT, WARM))]
        path = VGroup(Line(pts[0], pts[1], color=SOFT, stroke_width=4), Line(pts[1], pts[2], color=SOFT, stroke_width=4))
        v3 = VGroup(T("4", 26).next_to(pts[0], UP, buff=0.15), T("3", 26, ACCENT).next_to(pts[1], DOWN, buff=0.15),
                    T("7", 26, WARM).next_to(pts[2], UP, buff=0.15))
        l1 = T("liquidity effect: prices fixed, i falls", 26, ACCENT)
        l2 = T("Fisher effect: money growth up for good, i rises", 26, WARM)
        l3 = T("illustrative path (numbers of the table)", 22, SOFT)
        txt = VGroup(l1, l2, l3).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(np.array([LX, 0.6, 0]))
        for t_ in txt:
            t_.scale_to_fit_width(min(t_.width, 5.6))
        txt.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        txt.move_to(np.array([LX - 0.2, 0.6, 0]))
        for t_ in txt:
            t_.align_to(np.array([-6.5, 0, 0]), LEFT)
        self.play(FadeIn(sp3), FadeIn(cats), run_time=0.4)
        self.until("short"); self.play(FadeIn(d3[0]), FadeIn(v3[0]), run_time=0.4)
        self.play(FadeIn(l1), FadeIn(d3[1]), FadeIn(v3[1]), Create(path[0]), run_time=0.6); self.point(l1)
        self.until("long"); self.unpoint(); self.play(FadeIn(l2), FadeIn(d3[2]), FadeIn(v3[2]), Create(path[1]), run_time=0.6); self.point(l2)
        self.until("four"); self.unpoint(); self.play(FadeIn(l3), run_time=0.4)
        self.hold()

        # ---- 12. payoff ----
        self.unpoint()
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        p1 = VGroup(T("8% deposit, 5% inflation:", 30), M(r"r\approx 3\%", r"\ \ (\text{exact } 2.86\%)", size=44)
                    ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        p2 = VGroup(T("Money growth +3 (g, r fixed):", 30), M(r"\pi:\ 2\to 5,\ \ i:\ 4\to 7", size=44)
                    ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        nxt = T("Next: the exam link, then timing and causality", 28, SOFT)
        end = VGroup(p1, p2, nxt).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(DOWN * 0.3)
        self.until("Eight"); self.play(FadeIn(p1, shift=UP * 0.1), run_time=0.5)
        self.until("three", 2); self.play(FadeIn(p2, shift=UP * 0.1), run_time=0.5)
        self.until("Next"); self.play(FadeIn(nxt), run_time=0.5)
        self.hold(1.0)
