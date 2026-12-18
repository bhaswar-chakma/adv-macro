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
