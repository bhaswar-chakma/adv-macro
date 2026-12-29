"""Clips for topic 2.1 Firms that set prices. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t21.py Setters
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t21/1080p30/Setters.mp4 \
      manim/_build/audio/Setters.json manim/_build/t21-price-setters-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t21-price-setters-narrated.mp4 site/media/t21-price-setters.mp4 \
      site/media/t21-price-setters-poster.jpg 102.5
  (the same three lines for Basket → t21-basket, poster at 71; Markup → t21-markup, poster at 109)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401

BLUE_, ORANGE_ = "#74a0ff", "#ff922b"


def at(m, px, py):
    return m.move_to(np.array([px, py, 0]))


def left(m, px, py):
    return m.move_to(np.array([px + m.width / 2, py, 0]))


def panel(top, body, col, px, py, w=4.2, h=1.7):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.18, color=col, fill_color=PANEL, fill_opacity=1, stroke_width=3)
    g = VGroup(b, VGroup(top, body).arrange(DOWN, buff=0.22).move_to(b)).set_z_index(-1)
    return at(g, px, py)


def cup(col=WARM, s=1.0):
    """A small coffee cup (line drawing)."""
    b = Polygon([-.42, .32, 0], [.42, .32, 0], [.3, -.34, 0], [-.3, -.34, 0], color=col, stroke_width=5)
    h = Arc(radius=.17, start_angle=-PI / 2, angle=PI, color=col, stroke_width=5).move_to([.5, .04, 0])
    st = VGroup(*[Line([x, .45, 0], [x + .06, .68, 0], color=SOFT, stroke_width=4) for x in (-.18, .1)])
    return VGroup(b, h, st).scale(s)


class Setters(Lesson):
    """C1 (note §2; lab lesson 1 Watch screen; lecture 2.1 clip 1). Café: q = 120 − 20p, MC 2 → p 4, 40 cups, profit 80. Busy day 140 − 20p: keep €4
    → 60 cups, 120; best 4.50 → 50 cups, 125. Money +10%: 4.40, 40 cups. Staggering, +10: Taylor x 7.5, 5, 2.5, 0; Calvo 7.5, 5.63, 4.22, 3.16."""
    TITLE = "The café that kept its price"
    REF = "2.1 c1"
    STEPS = [
        "Puzzle: 20 more cups, at the same price. Why so gladly?",
        "A price setter looks for its best price.",
        "Price taker or price setter: the markup.",
        "Everything 10% dearer: a new number, the same 40 cups.",
        "Pause: the price stays at €4, and more people come.",
        "Each extra cup leaves €2, so the café serves them all.",
        "The farmer earns nothing on one more sack.",
        "The mistake costs only €5 a day: the top of the hill is flat.",
        "A small menu cost is enough to keep the old price.",
        "Taking turns: Taylor.",
        "A lottery: Calvo.",
        "Two ingredients: price setters and sticky prices.",
    ]
    SAY = [
        "A café sells coffee for four euros. One morning, many more people walk in. The café keeps its price, and serves twenty more cups. Gladly. A wheat farmer would never do that. Why does the café? And why does a whole theory of monetary policy rest on it?",
        "A cup costs two euros to make. That's the marginal cost. At a price of three euros, the café sells sixty cups and earns one euro on each. That's sixty. At five euros, it earns three on each, but sells only twenty. Sixty again. At four euros, it sells forty cups, and earns two on each. Eighty. That's the best price.",
        "The farmer can't do this. Wheat is wheat, so the farmer has to take the market price. That's a price taker. The café has its own coffee and its own corner. It's a price setter. It asks four euros for a cup that costs two. Price over marginal cost is called the markup. Here, it's two.",
        "So, does money matter now? Say there is ten percent more money, and in the end, everything in euros rises by ten percent. Wages, beans, all other prices, and what people earn. The café simply prints four euros forty. Compared with other prices, nothing has changed. It still sells forty cups. So setting the price is not enough. Money is neutral.",
        "Now the second ingredient. The menu is printed, and the price stays at four euros. A cup still costs two. More people come. At four euros, they would buy sixty cups, not forty. Will the café make the extra twenty? Take three seconds.",
        "Yes. Each extra cup brings in four, and costs two. That leaves two euros. Times twenty cups, that's forty euros more. The price is above the marginal cost, so the café is glad to sell more. More spending has become more output.",
        "And the farmer? Suppose the price of wheat is stuck at four. The farmer has already grown wheat until one more sack costs four. So an extra sack brings in four, and costs four. Nothing is left. You need both. A firm that sets its price, and a price that stays.",
        "But isn't the café foolish? On the busy day, it could sell twenty cups more at every price, and the best price would be four fifty. With a new menu, it sells fifty cups, and earns two fifty on each. That's one hundred twenty five. With the old menu, it's sixty cups, times two. One hundred twenty. The mistake costs only five euros, because the top of the hill is flat.",
        "So if a new menu costs more than five euros a day, the old one stays. And prices do stay. In a survey of American firms, about half said that they change their prices once a year, or less.",
        "Now many cafés, and ten percent more money. Say they change their menus in turn, one group in four each quarter. Then the price level rises by two and a half each time. The extra money goes into prices, or into output. So the output gap is the rest of the ten. Seven and a half, five, two and a half, zero. That's Taylor's model.",
        "Calvo uses a lottery. Each quarter, every café has a chance of one in four. Some winners have already changed before. So only one quarter of the distance that's left disappears. Output is above normal by seven and a half, then five point six three, then four point two two. And in quarter four, still three point one six. Some cafés are unlucky for a long time.",
        "So the café sells more, because its price is above its cost. And it keeps the price, because a new menu is hardly worth it. Now you can say why the New Keynesian model needs both, price setters and sticky prices. Next, where does the demand curve of the café come from?",
    ]

    def construct(self):
        self.begin()
        sh = lambda *c: [m.animate.set_opacity(1) for m in c]
        pf = lambda p, D=120: (p - 2) * (D - 20 * p)
        assert [pf(3), pf(4), pf(5)] == [60, 80, 60] and pf(4, 140) == 120 and pf(4.5, 140) == 125
        P_, Q_, G_ = WARM, BLUE_, OK

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        c0 = at(cup(P_, 1.5), -4.9, 0.7); pr = at(M("4\\ \\text{euros}", size=54, color=P_), -4.9, -0.7)
        ppl = VGroup(*[VGroup(Circle(radius=.13, color=Q_, fill_opacity=1, stroke_width=0).shift(UP * .3), RoundedRectangle(width=.3, height=.42, corner_radius=.12, color=Q_, fill_opacity=1, stroke_width=0)) for _ in range(9)]).arrange(RIGHT, buff=.22); at(ppl, 0.3, 0.55)
        pk = panel(T("price", 26, SOFT), T("the same", 34, P_), P_, -1.6, -1.45, w=3.4, h=1.4); pm = panel(T("cups", 26, SOFT), T("20 more", 34, G_), G_, 2.1, -1.45, w=3.4, h=1.4)
        fm = panel(T("a wheat farmer", 26, SOFT), T("never", 34, BAD), BAD, 5.3, 0.4, w=2.9, h=1.4)
        self.until("sells", offset=-0.2); self.play(FadeIn(c0), run_time=0.3); self.until("four", offset=-0.1); self.play(FadeIn(pr), run_time=0.2); self.point(pr)
        self.until("many", offset=-0.1); self.play(LaggedStart(*[FadeIn(p, shift=LEFT * .3) for p in ppl], lag_ratio=.12), run_time=1.0)
        self.until("keeps", offset=-0.1); self.play(FadeIn(pk), run_time=0.2); self.point(pk[1][1], inputs=(pr,)); self.until("twenty", offset=-0.2); self.play(FadeIn(pm), run_time=0.2); self.point(pm[1][1])
        self.until("wheat", offset=-0.1); self.play(FadeIn(fm), run_time=0.2); self.point(fm[1][1])
        q1 = at(T("Why? And what has it to do with monetary policy?", 32, INK), 0, -3.0); self.until("Why", offset=-0.1); self.play(FadeIn(q1), run_time=0.2); self.point(q1)
        self.hold()

        # ---- 2. best price ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        mc = at(M("\\text{one more cup costs}\\;\\;", "2", size=44), -3.7, 1.55); mc[1].set_color(ORANGE_); mcn = T("marginal cost", 26, ORANGE_).next_to(mc, DOWN, buff=0.18)
        t2 = Table([["\\text{price}", "\\text{cups}", "\\text{per cup}", "\\text{profit}"], ["3", "60", "1", "60"], ["4", "40", "2", "80"], ["5", "20", "3", "60"]], widths=[1.4, 1.4, 1.7, 1.6], row_h=0.72, size=44, head_size=36); at(t2, -3.7, -1.15); K = t2.cells
        ax = Axes(x_range=[2, 6, 1], y_range=[0, 100, 20], x_length=5.2, y_length=3.6, tips=False, axis_config={"color": SOFT, "include_ticks": True}); at(ax, 3.7, -0.75)
        xl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(v, 0), DOWN, buff=.18) for v in (2, 3, 4, 5, 6)]); xn = T("price, euros", 24, SOFT).next_to(xl, DOWN, buff=.14); yn = T("profit, euros a day", 24, SOFT).next_to(ax.c2p(2, 100), UP, buff=.12).align_to(ax, LEFT)
        yl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(2, v), LEFT, buff=.18) for v in (20, 40, 60, 80)])
        cv = ax.plot(lambda p: pf(p), x_range=[2, 6], color=Q_, stroke_width=5); dt = {p: Dot(ax.c2p(p, pf(p)), radius=.11, color=P_) for p in (3, 4, 5)}
        fq = at(T("cups = 120 − 20 × price", 24, SOFT), -3.7, -3.15)
        for r in range(1, 4): t2.row(r).set_opacity(0)
        self.until("two", offset=-0.2); self.play(FadeIn(mc), run_time=0.2); self.point(mc[1]); self.until("marginal", offset=-0.1); self.play(FadeIn(mcn), run_time=0.2); self.point(mcn)
        self.play(FadeIn(t2), FadeIn(ax), FadeIn(xl), FadeIn(yl), FadeIn(xn), FadeIn(yn), FadeIn(fq), run_time=0.3)
        self.until("sixty", offset=-0.2); self.play(*sh(K[1][0], K[1][1]), run_time=0.15); self.point(K[1][1], inputs=(K[1][0],)); self.until("one", offset=-0.1); self.play(*sh(K[1][2]), run_time=0.15); self.point(K[1][2], inputs=(K[1][0], mc[1]))
        self.until("sixty", 2, offset=-0.2); self.play(*sh(K[1][3]), FadeIn(dt[3]), run_time=0.15); self.point(K[1][3], inputs=(K[1][1], K[1][2]))
        self.until("five", offset=-0.1); self.play(*sh(K[3][0]), run_time=0.15); self.point(K[3][0]); self.until("three", 2, offset=-0.1); self.play(*sh(K[3][2]), run_time=0.15); self.point(K[3][2], inputs=(K[3][0], mc[1])); self.until("twenty", offset=-0.1); self.play(*sh(K[3][1]), run_time=0.15); self.point(K[3][1])
        self.until("sixty", 3, offset=-0.2); self.play(*sh(K[3][3]), FadeIn(dt[5]), run_time=0.15); self.point(K[3][3], inputs=(K[3][1], K[3][2]))
        self.until("four", offset=-0.1); self.play(*sh(K[2][0]), run_time=0.15); self.point(K[2][0]); self.until("forty", offset=-0.1); self.play(*sh(K[2][1]), run_time=0.15); self.point(K[2][1], inputs=(K[2][0],)); self.until("two", 2, offset=-0.1); self.play(*sh(K[2][2]), run_time=0.15); self.point(K[2][2], inputs=(K[2][0], mc[1]))
        self.until("eighty", offset=-0.2); self.play(*sh(K[2][3]), FadeIn(dt[4]), run_time=0.15); self.point(K[2][3], inputs=(K[2][1], K[2][2])); self.play(Create(cv), run_time=0.6)
        self.until("best", offset=-0.1); self.point(dt[4], inputs=(K[2][0],))
        self.hold()

        # ---- 3. taker or setter ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        a = panel(T("wheat farmer", 32, SOFT), T("price taker", 38, SOFT), SOFT, -3.4, 0.75, w=5.4, h=1.7); b = panel(T("café", 32, P_), T("price setter", 38, P_), P_, 3.4, 0.75, w=5.4, h=1.7)
        an = T("wheat is wheat: one market price", 26, SOFT).next_to(a, DOWN, buff=.25); bn = T("its own coffee, its own corner", 26, SOFT).next_to(b, DOWN, buff=.25)
        for g in (a, b): g[1][1].set_opacity(0)
        self.until("farmer", offset=-0.1); self.play(FadeIn(a[0]), FadeIn(a[1][0]), run_time=0.2); self.until("Wheat", offset=-0.1); self.play(FadeIn(an), run_time=0.2); self.point(an)
        self.until("taker", offset=-0.4); self.add(a[1][1]); self.play(*sh(a[1][1]), run_time=0.2); self.point(a[1][1])
        self.until("own", offset=-0.4); self.play(FadeIn(b[0]), FadeIn(b[1][0]), FadeIn(bn), run_time=0.2); self.point(bn); self.until("setter", offset=-0.4); self.add(b[1][1]); self.play(*sh(b[1][1]), run_time=0.2); self.point(b[1][1])
        mk = at(M("\\text{markup} =", "\\frac{\\text{price}}{\\text{marginal cost}}", "=", "\\frac{4}{2}", "=", "2", size=50), 0, -2.2); mk[3][0].set_color(P_); mk[3][2].set_color(ORANGE_); mk[5].set_color(G_)
        self.until("four", offset=-0.1); self.play(FadeIn(mk[3]), run_time=0.2); self.point(mk[3][0]); self.until("two", offset=-0.1); self.point(mk[3][2])
        self.until("price", 4, offset=-0.1); self.play(FadeIn(mk[1:3]), run_time=0.2); self.point(mk[1]); self.until("markup", offset=-0.1); self.play(FadeIn(mk[0]), run_time=0.2); self.point(mk[0]); self.until("two", 2, offset=-0.2); self.play(FadeIn(mk[4:]), run_time=0.2); self.point(mk[5], inputs=(mk[3],))
        self.hold()

        # ---- 4. neutral ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        mt = at(T("10% more money  →  in the end, everything in euros +10%", 30, P_), 0, 1.6)
        qn = at(T("The café sets its price. Does money matter now?", 32, INK), 0, 1.5); self.until("money", offset=-0.2); self.play(FadeIn(qn), run_time=0.2)
        t4 = Table([["", "\\text{before}", "\\text{after}"], ["\\text{all other prices}", "1", "1.10"], ["\\text{cost of a cup}", "2", "2.20"], ["\\text{price of a cup}", "4", "4.40"], ["\\text{relative price}", "4 / 1 = 4", "4.40 / 1.10 = 4"], ["\\text{cups}", "40", "40"]], widths=[3.6, 2.6, 3.8], row_h=0.66, size=40, head_size=36); at(t4, 0, -0.75); K = t4.cells
        for r in range(1, 6): t4.row(r).set_opacity(0)
        K[3][2].set_color(P_); K[5][2].set_color(Q_); K[5][1].set_color(Q_)
        for r in (3, 5): t4.row(r).set_opacity(0)
        self.until("ten", offset=-0.1); self.play(FadeOut(qn), run_time=0.15); self.play(FadeIn(mt), FadeIn(t4), run_time=0.2); self.point(mt)
        self.until("Wages", offset=-0.1); self.play(*sh(*K[2]), run_time=0.15); self.point(K[2][2], inputs=(K[2][1],)); self.until("other", offset=-0.1); self.play(*sh(*K[1]), run_time=0.15); self.point(K[1][2], inputs=(K[1][1],))
        self.until("prints", offset=-0.1); self.play(*sh(*K[3]), run_time=0.15); self.until("four", offset=-0.1); self.point(K[3][2], inputs=(K[3][1],))
        self.until("Compared", offset=-0.1); self.play(*sh(*K[4]), run_time=0.15); self.point(K[4][2], inputs=(K[3][2], K[1][2]))
        self.until("still", offset=-0.1); self.play(*sh(*K[5]), run_time=0.15); self.point(K[5][2], inputs=(K[5][1],))
        nt = at(T("setting the price is not enough: money is neutral", 32, G_), 0, -3.2); self.until("setting", offset=-0.1); self.play(FadeIn(nt), run_time=0.2); self.point(nt)
        self.hold()

        # ---- 5. pause ----
        self.play(*self.step(5), *self.clear_but(), run_time=0.5)
        mn = VGroup(RoundedRectangle(width=3.0, height=3.0, corner_radius=.12, color=P_, fill_color=PANEL, fill_opacity=1, stroke_width=3), at(T("MENU", 30, SOFT), 0, 1.0), at(cup(P_, .85), 0, .1), at(M("4\\ \\text{euros}", size=44, color=P_), 0, -.95)).set_z_index(-1); at(mn, -4.6, -0.2)
        r1 = left(T("a cup costs 2 euros, as before", 30, ORANGE_), -2.3, 1.1)
        r2 = left(VGroup(T("normal day", 30, SOFT), M("40\\ \\text{cups}", size=44, color=Q_)).arrange(RIGHT, buff=.6), -2.3, 0.1); r3 = left(VGroup(T("busy day", 30), M("60\\ \\text{cups wanted}", size=44, color=G_)).arrange(RIGHT, buff=1.0), -2.3, -0.8); r3[1].align_to(r2[1], LEFT)
        qq = left(T("Will the café make the extra 20?", 34, P_), -2.3, -1.9)
        self.until("menu", offset=-0.1); self.play(FadeIn(mn), run_time=0.25); self.until("four", offset=-0.1); self.point(mn[3]); self.until("costs", offset=-0.1); self.play(FadeIn(r1), run_time=0.15); self.point(r1)
        self.until("sixty", offset=-0.3); self.play(FadeIn(r3), run_time=0.15); self.point(r3[1]); self.until("forty", offset=-0.2); self.play(FadeIn(r2), run_time=0.15); self.point(r2[1]); self.until("extra", offset=-0.2); self.play(FadeIn(qq), run_time=0.15); self.point(qq)
        self.hold(-0.3); self.countdown(3, where=np.array([5.7, -2.7, 0]))

        # ---- 6. answer ----
        self.play(*self.step(6), *self.clear_but(mn, r1, r2, r3), run_time=0.4)
        e1 = left(M("4", "-", "2", "=", "2", size=54), -2.3, -1.7); e1[0].set_color(P_); e1[2].set_color(ORANGE_); e1[4].set_color(G_); e1n = T("left on each extra cup", 28, SOFT).next_to(e1, RIGHT, buff=.45)
        e2 = left(M("20", "\\times", "2", "=", "40", size=54), -2.3, -2.45); e2[4].set_color(G_); e2n = T("euros more a day", 28, SOFT).next_to(e2, RIGHT, buff=.45)
        self.until("four", offset=-0.1); self.play(FadeIn(e1[0]), run_time=0.15); self.point(e1[0], inputs=(mn[3],)); self.until("two", offset=-0.1); self.play(FadeIn(e1[1:3]), run_time=0.15); self.point(e1[2], inputs=(r1,)); self.until("leaves", offset=-0.1); self.play(FadeIn(e1[3:]), FadeIn(e1n), run_time=0.15); self.point(e1[4], inputs=(e1[0], e1[2]))
        self.until("twenty", offset=-0.1); self.play(FadeIn(e2[:3]), run_time=0.15); self.point(e2[0], inputs=(r2[1], r3[1])); self.until("forty", offset=-0.1); self.play(FadeIn(e2[3:]), FadeIn(e2n), run_time=0.15); self.point(e2[4], inputs=(e2[0], e2[2]))
        self.until("above", offset=-0.2); self.point(e1[:3]); mo = at(T("more spending → more output", 32, G_), 0, -3.45); self.until("spending", offset=-0.2); self.play(FadeIn(mo), run_time=0.2); self.point(mo)
        self.hold()

        # ---- 7. farmer ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        t7 = Table([["", "\\text{brings in}", "\\text{one more costs}", "\\text{left}"], ["\\text{caf\\'e: a cup}", "4", "2", "2"], ["\\text{farmer: a sack}", "4", "4", "0"]], widths=[3.4, 2.2, 3.2, 1.6], row_h=0.85, size=44, head_size=36); at(t7, 0, 0.55); K = t7.cells
        for r in (1, 2):
            K[r][1].set_color(P_); K[r][2].set_color(ORANGE_)
        K[1][3].set_color(G_); K[2][3].set_color(BAD); [t7.row(2)[c].set_opacity(0) for c in range(4)]
        self.play(FadeIn(t7), run_time=0.2)
        self.until("wheat", offset=-0.2); self.play(*sh(K[2][0]), run_time=0.15); self.until("four", offset=-0.1); self.play(*sh(K[2][1]), run_time=0.15); self.point(K[2][1]); self.until("four", 2, offset=-0.1); self.play(*sh(K[2][2]), run_time=0.15); self.point(K[2][2])
        self.until("extra", offset=-0.1); self.point(VGroup(K[2][1], K[2][2])); self.until("Nothing", offset=-0.1); self.play(*sh(K[2][3]), run_time=0.15); self.point(K[2][3], inputs=(K[2][1], K[2][2]))
        i1 = panel(T("ingredient 1", 26, SOFT), T("a firm that sets its price", 30, P_), P_, -3.3, -2.1, w=6.0, h=1.5); i2 = panel(T("ingredient 2", 26, SOFT), T("a price that stays", 30, G_), G_, 3.3, -2.1, w=6.0, h=1.5)
        self.until("firm", offset=-0.1); self.play(FadeIn(i1), run_time=0.2); self.point(i1[1][1]); self.until("price", 3, offset=-0.1); self.play(FadeIn(i2), run_time=0.2); self.point(i2[1][1])
        self.hold()

        # ---- 8. flat hill ----
        self.play(*self.step(8), *self.clear_but(), run_time=0.5)
        ax = Axes(x_range=[2, 7, 1], y_range=[0, 150, 50], x_length=5.6, y_length=3.7, tips=False, axis_config={"color": SOFT, "include_ticks": True}); at(ax, -3.3, -0.7)
        xl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(v, 0), DOWN, buff=.18) for v in (2, 3, 4, 5, 6, 7)]); xn = T("price, euros", 24, SOFT).next_to(xl, DOWN, buff=.14); yn = T("profit on the busy day, euros", 24, SOFT).next_to(ax.c2p(2, 150), UP, buff=.12).align_to(ax, LEFT)
        yl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(2, v), LEFT, buff=.14) for v in (50, 100)])
        cv = ax.plot(lambda p: pf(p, 140), x_range=[2, 7], color=Q_, stroke_width=5); dn, do = Dot(ax.c2p(4.5, 125), radius=.11, color=G_), Dot(ax.c2p(4, 120), radius=.11, color=ORANGE_)
        t8 = Table([["\\text{menu}", "\\text{price}", "\\text{cups}", "\\text{per cup}", "\\text{profit}"], ["\\text{new}", "4.50", "50", "2.50", "125"], ["\\text{old}", "4", "60", "2", "120"]], widths=[1.15, 1.2, 1.1, 1.45, 1.3], row_h=0.8, size=40, head_size=34); at(t8, 3.65, 0.5); K = t8.cells
        t8.row(1).set_color(G_); t8.row(2).set_color(ORANGE_); [t8.row(r).set_opacity(0) for r in (1, 2)]
        self.play(FadeIn(ax), FadeIn(xl), FadeIn(yl), FadeIn(xn), FadeIn(yn), Create(cv), FadeIn(t8), run_time=0.8)
        fd = at(T("busy day: cups = 140 − 20 × price", 26, SOFT), 3.65, -0.95); self.until("twenty", offset=-0.1); self.play(FadeIn(fd), run_time=0.15); self.point(fd)
        self.until("best", offset=-0.1); self.play(FadeIn(dn), *sh(K[1][0], K[1][1]), run_time=0.15); self.until("fifty", offset=-0.3); self.point(dn, inputs=(K[1][1],))
        self.until("fifty", 2, offset=-0.1); self.play(*sh(K[1][2]), run_time=0.15); self.point(K[1][2]); self.until("two", offset=-0.1); self.play(*sh(K[1][3]), run_time=0.15); self.point(K[1][3], inputs=(K[1][1],)); self.until("hundred", offset=-0.3); self.play(*sh(K[1][4]), run_time=0.15); self.point(K[1][4], inputs=(K[1][2], K[1][3]))
        self.until("old", offset=-0.1); self.play(FadeIn(do), *sh(K[2][0], K[2][1]), run_time=0.15); self.point(do, inputs=(K[2][1],)); self.until("sixty", offset=-0.1); self.play(*sh(K[2][2]), run_time=0.15); self.point(K[2][2]); self.until("two", 2, offset=-0.1); self.play(*sh(K[2][3]), run_time=0.15); self.point(K[2][3]); self.until("hundred", 2, offset=-0.3); self.play(*sh(K[2][4]), run_time=0.15); self.point(K[2][4], inputs=(K[2][2], K[2][3]))
        ls = at(M("125 - 120 =", "5", size=48), 3.65, -1.7); ls[1].set_color(P_); self.until("only", offset=-0.1); self.play(FadeIn(ls), run_time=0.2); self.point(ls[1], inputs=(K[1][4], K[2][4])); self.until("top", offset=-0.1); self.point(VGroup(dn, do))
        self.hold()

        # ---- 9. menu cost, evidence ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        rl = at(T("a new menu costs more than 5 euros a day  →  keep the old one", 32, P_), 0, 1.45)
        self.until("new", offset=-0.1); self.play(FadeIn(rl), run_time=0.2); self.point(rl)
        ch = T("How often do firms change their prices in a year?", 28, SOFT); at(ch, 0, 0.45); src = at(T("US survey by Alan Blinder; percent of firms (Mankiw, ch. 10)", 24, SOFT), 0, -3.35)
        rows = [("less than once", 10.2, G_), ("once", 39.3, G_), ("1 to 2 times", 15.6, SOFT), ("2 to 4 times", 12.9, SOFT), ("more often", 22.0, SOFT)]; bars = VGroup()
        for i, (n, v, c) in enumerate(rows):
            y = -0.2 - i * 0.58; l = T(n, 26, INK); l.move_to([-2.2 - l.width / 2, y, 0]); w = v * 0.13
            b_ = Rectangle(width=w, height=.4, fill_color=c, fill_opacity=.9, stroke_width=0).move_to([-1.9 + w / 2, y, 0]).set_z_index(-1); bars.add(VGroup(l, b_, T(f"{v:.1f}", 26).next_to(b_, RIGHT, buff=.18)))
        self.until("survey", offset=-0.1); self.play(FadeIn(ch), FadeIn(bars), FadeIn(src), run_time=0.4)
        hf = T("10.2 + 39.3 = 49.5", 28, G_); at(hf, 3.4, -1.65); self.until("half", offset=-0.1); self.play(FadeIn(hf), run_time=0.2); self.point(hf, inputs=(bars[0][2], bars[1][2])); self.until("once", offset=-0.1); self.point(VGroup(bars[0][0], bars[1][0]))
        self.hold()

        # ---- 10. Taylor ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        def groups(y): return VGroup(*[at(cup(SOFT, .62), -5.6 + i * 1.25, y) for i in range(4)])
        fx0 = at(M("\\text{prices} + \\text{output gap} = 10", size=40), -3.7, -2.35); fx = at(M("\\text{output gap} = 10 - \\text{prices}", size=40), -3.7, -3.1); m10 = at(T("money: 10% more, for good", 30, P_), -3.7, 1.55)
        g = groups(0.35); gl = at(T("four groups, one changes each quarter", 24, SOFT), -3.7, -0.5)
        t10 = Table([["\\text{quarter}", "\\text{prices}", "\\text{output gap}"]] + [[str(q), v, x] for q, v, x in ((1, "2.5", "7.5"), (2, "5", "5"), (3, "7.5", "2.5"), (4, "10", "0"))], widths=[1.8, 1.7, 2.3], row_h=0.78, size=44, head_size=36); at(t10, 3.4, -0.75); K = t10.cells
        for r in range(1, 5): K[r][1].set_color(P_); K[r][2].set_color(Q_); t10.row(r).set_opacity(0)
        self.until("ten", offset=-0.1); self.play(FadeIn(m10), run_time=0.2); self.point(m10); self.until("turn", offset=-0.2); self.play(FadeIn(g), FadeIn(gl), FadeIn(t10), run_time=0.3); self.until("one", offset=-0.1); self.play(g[0].animate.set_color(P_), run_time=0.2); self.point(g[0])
        wk = at(M("\\tfrac14 \\times 10 = 2.5", size=42, color=P_), -3.7, -1.45)
        self.until("rises", offset=-0.1); self.play(FadeIn(wk), *sh(K[1][0], K[1][1]), run_time=0.2); self.point(K[1][1], inputs=(wk,))
        self.until("time", offset=-0.5); self.play(*sh(*[K[r][c] for r in (2, 3, 4) for c in (0, 1)]), *[g[i].animate.set_color(P_) for i in (1, 2, 3)], run_time=0.4); self.point(t10.column(1, range(1, 5)))
        self.until("extra", offset=-0.1); self.play(FadeIn(fx0), run_time=0.2); self.point(fx0); self.until("gap", offset=-0.2); self.play(FadeIn(fx), run_time=0.2); self.point(fx)
        self.until("Seven", offset=-0.1); self.play(*sh(K[1][2]), run_time=0.12); self.point(K[1][2], inputs=(K[1][1],), run_time=.25); self.until("five", offset=-0.1); self.play(*sh(K[2][2]), run_time=0.12); self.point(K[2][2], inputs=(K[2][1],), run_time=.25)
        self.until("two", 2, offset=-0.1); self.play(*sh(K[3][2]), run_time=0.12); self.point(K[3][2], inputs=(K[3][1],), run_time=.25); self.until("zero", offset=-0.1); self.play(*sh(K[4][2]), run_time=0.12); self.point(K[4][2], inputs=(K[4][1],), run_time=.25)
        self.hold()

        # ---- 11. Calvo ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        ca = [10 * .75 ** q for q in range(1, 5)]; assert [f"{v:.2f}" for v in ca] == ["7.50", "5.62", "4.22", "3.16"] and ca[1] == 5.625
        lt = at(T("each quarter: a chance of 1 in 4", 28, SOFT), -3.55, 1.55)
        w1 = [at(M(f"\\tfrac34 \\times {a} = {b}", size=40), -3.55, y) for a, b, y in (("10", "7.5", 0.65), ("7.5", "5.63", -0.05), ("5.63", "4.22", -0.75), ("4.22", "3.16", -1.45))]
        wn = at(T("three quarters of the distance is left", 24, SOFT), -3.55, -2.2)
        t11 = Table([["\\text{quarter}", "\\text{Taylor}", "\\text{Calvo}"]] + [[str(q), x, c] for q, x, c in zip((1, 2, 3, 4), ("7.5", "5", "2.5", "0"), ("7.5", "5.63", "4.22", "3.16"))], widths=[1.8, 1.9, 1.9], row_h=0.78, size=44, head_size=36); at(t11, 3.4, -0.75); K = t11.cells; th = T("output gap, %", 26, SOFT).next_to(t11, UP, buff=.22)
        for r in range(1, 5): K[r][1].set_color(SOFT); K[r][2].set_color(Q_); K[r][2].set_opacity(0)
        self.until("chance", offset=-0.2); self.play(FadeIn(lt), run_time=0.2); self.point(lt); self.until("disappears", offset=-0.2); self.play(FadeIn(wn), FadeIn(t11), FadeIn(th), run_time=0.2); self.point(wn)
        for r, (w, o) in enumerate((("seven", 1), ("five", 1), ("four", 2), ("three", 2))):
            self.until(w, o, offset=-0.2); self.play(FadeIn(w1[r]), *sh(K[r + 1][2]), run_time=0.15); self.point(K[r + 1][2], inputs=(w1[r],))
        un = at(T("some cafés have not won yet: their old price stays", 28, P_), 0, -3.2); self.until("Some", 2, offset=-0.1); self.play(FadeIn(un), run_time=0.2); self.point(un)
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        f1 = panel(T("sells more, because", 28, SOFT), T("price > marginal cost", 34, P_), P_, -3.4, 0.75, w=6.0, h=1.7); f2 = panel(T("keeps the price, because", 28, SOFT), T("a new menu is hardly worth it", 30, G_), G_, 3.4, 0.75, w=6.2, h=1.7)
        fi = at(T("Now you can say why the model needs both:", 32), 0, -1.0); fj = at(T("price setters + sticky prices", 40, P_), 0, -1.75); nx = at(T("Next: where does the café's demand curve come from?", 28, SOFT), 0, -2.9)
        self.until("sells", offset=-0.1); self.play(FadeIn(f1), run_time=0.2); self.point(f1[1][1]); self.until("keeps", offset=-0.1); self.play(FadeIn(f2), run_time=0.2); self.point(f2[1][1])
        self.until("Now", offset=-0.1); self.play(FadeIn(fi), run_time=0.2); self.until("both", offset=-0.1); self.play(FadeIn(fj), run_time=0.2); self.point(fj); self.until("Next", offset=-0.1); self.play(FadeIn(nx), run_time=0.2); self.point(nx)
        self.hold(0.8)


def glass(col=OK, s=1.0):
    """A glass of juice with a straw (line drawing)."""
    b = Polygon([-.32, .4, 0], [.32, .4, 0], [.22, -.4, 0], [-.22, -.4, 0], color=col, stroke_width=5)
    f = Polygon([-.29, .15, 0], [.29, .15, 0], [.22, -.4, 0], [-.22, -.4, 0], color=col, fill_opacity=.35, stroke_width=0)
    return VGroup(f, b, Line([.05, -.2, 0], [.22, .72, 0], color=SOFT, stroke_width=4)).scale(s)


class Basket(Lesson):
    """C2 (note §3; lab lesson 2 Watch screen; lecture 2.1 clip 2). Coffee 3, juice 6, θ 2, basket 9: 9/9 → 81, 36/0 → 108, 16/4 → 72, 25/1 → 81; ψ = P = 4.
    Café: P 4, C 40, p 4 → 5: 25.6 cups with θ 2, 4.3 with θ 10."""
    TITLE = "Where a demand curve comes from"
    REF = "2.1 c2"
    STEPS = [
        "Puzzle: coffee €3, juice €6. What is the cheapest good mix?",
        "How good is a mix? Take roots, average, square.",
        "Only the cheap one? That costs more, not less.",
        "Pause: 16 cups and 4 glasses. Cheaper than 81 euros?",
        "The cheapest mix: 16 cups and 4 glasses, €72.",
        "Put a price on the rule: the Lagrangian.",
        "Best mix: one more cup costs what it adds, valued at ψ.",
        "Solve for the number of cups.",
        "The rule gives ψ = 4: the price of one unit of basket.",
        "Very many goods, any θ: the demand curve of the model.",
        "θ: how strongly customers react to a price.",
        "Demand: a relative price, a power, and the total basket.",
    ]
    SAY = [
        "Coffee costs three euros a cup. Juice costs six euros a glass. You like both, and you want a mix that is as good as nine of each. What's the cheapest way to get it? Your answer is the café's demand curve. Let's see why.",
        "First, how good is a mix? Each extra cup should add less than the one before. Square roots do that. One cup gives one. Four cups give two. Nine cups give three. So take the root of the cups, and the root of the glasses. Average the two, and square the result. Nine and nine give three, and three squared is nine. Call this number the basket.",
        "Now the bill. Nine cups and nine glasses cost twenty seven plus fifty four. Eighty one euros. Coffee is cheaper, so why not only coffee? Without juice, you need thirty six cups to get the same basket. That's one hundred eight euros. Worse. The mix itself is worth something.",
        "So let's go only part of the way. Sixteen cups, and four glasses. What happens to the basket, and what happens to the bill? Take three seconds.",
        "The roots are four and two. The average is three, so the basket is still nine. And the bill is forty eight plus twenty four. Seventy two euros. Go further, to twenty five cups and one glass, and you pay eighty one again. The bottom of the curve is at sixteen cups.",
        "But we don't want to try numbers forever. We want a formula. The problem has a rule. The basket must be nine. So put a price on the rule. Take the bill, counted per good, and subtract a reward for the basket. The reward per unit is called sigh. This is the Lagrangian. Now you're free to choose.",
        "At the best mix, the slope is zero. For coffee, that gives a simple sentence. One more cup adds half of three to the bill per good. It adds half the root of C over C one to the basket, and each unit of basket is worth sigh. The two must be equal. The one half is on both sides, so it cancels. Three is sigh, times the root. Juice has the same sentence, with a six.",
        "Now solve for the cups. Divide by sigh. Square both sides. And turn it upside down. The number of cups is the price over sigh, to the power minus two, times the basket. A higher price means fewer cups.",
        "And sigh? The basket must come out right, and that fixes it. With prices three and six, sigh is four. Check it. Three over four, to the minus two, times nine, is sixteen cups. Six over four gives four glasses. So one more unit of basket costs four euros, counted per good. That's a price. We call it the price level, P.",
        "The model has very many goods. The average over all of them is written as an integral. And the two becomes a number, theta. That's the demand curve on the slides. The demand for good j is its price over the price level, to the power minus theta, times the size of the basket, C.",
        "What does theta do? Let the price level be four, and the total basket forty. Our café charges four, like everybody else, so it sells forty cups. Now it raises its price to five. If theta is two, it still sells twenty five point six cups. If theta is ten, only four point three. In short, if the price is one percent higher, sales fall by about theta percent. That's the elasticity.",
        "So the café's demand curve is the cheapest mix of all its customers. It needs only the café's relative price, theta, and the total basket that people want. Now you can say where a demand curve comes from. Next, which price should the café choose?",
    ]

    def construct(self):
        self.begin()
        sh = lambda *c: [m.animate.set_opacity(1) for m in c]
        J_ = OK
        bk = lambda a, b: (np.sqrt(a) / 2 + np.sqrt(b) / 2) ** 2
        assert [bk(9, 9), bk(36, 0), bk(16, 4), bk(25, 1)] == [9, 9, 9, 9] and [3 * a + 6 * b for a, b in ((9, 9), (36, 0), (16, 4), (25, 1))] == [81, 108, 72, 81]

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        c0 = at(cup(WARM, 1.5), -4.6, 0.75); c1 = at(M("3\\ \\text{euros}", size=50, color=WARM), -4.6, -0.65)
        g0 = at(glass(J_, 1.45), -1.4, 0.75); g1 = at(M("6\\ \\text{euros}", size=50, color=J_), -1.4, -0.65)
        w = panel(T("as good as", 26, SOFT), T("9 cups and 9 glasses", 32), ACCENT, 3.6, 0.45, w=5.2, h=1.7)
        q = at(T("Cheapest way to get it?", 36, WARM), 0, -2.0); q2 = at(T("your answer = the café's demand curve", 30, SOFT), 0, -2.9)
        self.until("Coffee", offset=-0.1); self.play(FadeIn(c0), run_time=0.2); self.until("three", offset=-0.1); self.play(FadeIn(c1), run_time=0.2); self.point(c1)
        self.until("Juice", offset=-0.1); self.play(FadeIn(g0), run_time=0.2); self.until("six", offset=-0.1); self.play(FadeIn(g1), run_time=0.2); self.point(g1)
        self.until("mix", offset=-0.1); self.play(FadeIn(w), run_time=0.2); self.until("nine", offset=-0.1); self.point(w[1][1])
        self.until("cheapest", offset=-0.1); self.play(FadeIn(q), run_time=0.2); self.point(q); self.until("demand", offset=-0.2); self.play(FadeIn(q2), run_time=0.2); self.point(q2)
        self.hold()

        # ---- 2. basket ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        t2 = Table([["\\text{cups}", "1", "4", "9"], ["\\text{root}", "1", "2", "3"]], widths=[1.6, 1.1, 1.1, 1.1], row_h=0.8, size=46, head_size=46); at(t2, 0, 1.0); K = t2.cells
        for c in range(1, 4): K[0][c].set_color(WARM); K[0][c].set_opacity(0); K[1][c].set_opacity(0)
        ls = at(T("each extra cup adds less", 28, SOFT), 0, -0.25)
        self.until("extra", offset=-0.1); self.play(FadeIn(ls), run_time=0.2); self.point(ls); self.until("roots", offset=-0.1); self.play(FadeIn(K[0][0]), FadeIn(K[1][0]), FadeIn(t2.rule), run_time=0.2); self.add(t2)
        for c, wd, o in ((1, "One", 1), (2, "Four", 1), (3, "Nine", 1)):
            self.until(wd, 2 if c == 1 else 1, offset=-0.1); self.play(*sh(K[0][c], K[1][c]), run_time=0.15); self.point(K[1][c], inputs=(K[0][c],))
        f = at(M("\\text{basket}", "= \\Big(", "\\tfrac12\\sqrt{\\text{cups}}", "+", "\\tfrac12\\sqrt{\\text{glasses}}", "\\Big)^2", size=52), 0, -1.35); f[2].set_color(WARM); f[4].set_color(J_); [f[i].set_opacity(0) for i in range(6)]; self.add(f)
        self.until("cups", 3, offset=-0.2); self.play(*sh(f[2]), run_time=0.15); self.point(f[2]); self.until("glasses", offset=-0.2); self.play(*sh(f[4]), run_time=0.15); self.point(f[4])
        self.until("Average", offset=-0.1); self.play(*sh(f[3]), run_time=0.15); self.point(f[2:5]); self.until("square", 2, offset=-0.1); self.play(*sh(f[5], f[0], f[1]), run_time=0.15); self.point(f[5])
        n = at(M("\\big(", "\\tfrac12 \\times 3 + \\tfrac12 \\times 3", "\\big)^2 =", "3^2", "=", "9", size=50), 0, -2.6); n[5].set_color(ACCENT)
        self.until("nine", 2, offset=-0.2); self.play(FadeIn(n[:3]), run_time=0.2); self.point(n[1], inputs=(K[1][3],)); self.until("three", 3, offset=-0.2); self.play(FadeIn(n[3]), run_time=0.15); self.until("nine", 4, offset=-0.1); self.play(FadeIn(n[4:]), run_time=0.15); self.point(n[5], inputs=(n[3],)); self.until("basket", offset=-0.1); self.point(f[0])
        self.hold()

        # ---- 3. bill ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        def bill(): return Table([["\\text{cups}", "\\text{glasses}", "\\text{basket}", "\\text{coffee}", "\\text{juice}", "\\text{bill}"], ["9", "9", "9", "27", "54", "81"], ["36", "0", "9", "108", "0", "108"], ["16", "4", "9", "48", "24", "72"], ["25", "1", "9", "75", "6", "81"]], widths=[1.4, 1.6, 1.6, 1.6, 1.5, 1.4], row_h=0.8, size=46, head_size=36)
        tb = bill(); at(tb, 0, -0.35); K = tb.cells
        for r in range(1, 5): K[r][0].set_color(WARM); K[r][1].set_color(J_); K[r][3].set_color(WARM); K[r][4].set_color(J_); tb.row(r).set_opacity(0)
        pr = at(VGroup(T("coffee 3 euros", 28, WARM), T("juice 6 euros", 28, J_)).arrange(RIGHT, buff=0.9), 0, -3.0); rb = at(M("\\text{basket} = \\big(\\tfrac12\\sqrt{\\text{cups}} + \\tfrac12\\sqrt{\\text{glasses}}\\big)^2", size=34, color=SOFT), 0, -3.55)
        self.play(FadeIn(tb), FadeIn(pr), FadeIn(rb), run_time=0.3)
        self.until("Nine", offset=-0.1); self.play(*sh(K[1][0], K[1][1], K[1][2]), run_time=0.15); self.point(VGroup(K[1][0], K[1][1])); self.until("twenty", offset=-0.1); self.play(*sh(K[1][3]), run_time=0.15); self.point(K[1][3], inputs=(K[1][0], pr[0])); self.until("fifty", offset=-0.1); self.play(*sh(K[1][4]), run_time=0.15); self.point(K[1][4], inputs=(K[1][1], pr[1]))
        self.until("Eighty", offset=-0.1); self.play(*sh(K[1][5]), run_time=0.15); self.point(K[1][5], inputs=(K[1][3], K[1][4]))
        self.until("thirty", offset=-0.1); self.play(*sh(K[2][0], K[2][1], K[2][2]), run_time=0.15); self.point(K[2][0]); self.until("same", offset=-0.1); self.point(K[2][2], inputs=(K[2][0], K[2][1]))
        self.until("hundred", offset=-0.3); self.play(*sh(K[2][3], K[2][4], K[2][5]), run_time=0.15); self.point(K[2][5], inputs=(K[2][0], pr[0])); self.play(K[2][5].animate.set_color(BAD), run_time=0.2)
        self.hold()

        # ---- 4. pause ----
        self.play(*self.step(4), *self.clear_but(tb, pr, rb), run_time=0.4)
        self.until("Sixteen", offset=-0.1); self.play(*sh(K[3][0]), run_time=0.15); self.point(K[3][0]); self.until("four", offset=-0.1); self.play(*sh(K[3][1]), run_time=0.15); self.point(K[3][1])
        qa = T("?", 40, WARM).move_to(K[3][2]); qb = T("?", 40, WARM).move_to(K[3][5])
        self.until("basket", offset=-0.1); self.play(FadeIn(qa), run_time=0.15); self.point(qa); self.until("bill", offset=-0.1); self.play(FadeIn(qb), run_time=0.15); self.point(qb)
        self.hold(-0.3); self.countdown(3, where=np.array([5.9, -2.9, 0]))

        # ---- 5. answer + curve ----
        self.play(*self.step(5), *self.clear_but(tb, pr, qa, qb), run_time=0.4)
        rt = at(M("\\tfrac12 \\times 4 + \\tfrac12 \\times 2 = 3,\\quad 3^2 = 9", size=42), 0, -3.55)
        self.until("four", offset=-0.1); self.play(FadeIn(rt), run_time=0.2); self.point(rt, inputs=(K[3][0], K[3][1])); self.until("nine", offset=-0.2); self.play(FadeOut(qa), *sh(K[3][2]), run_time=0.15); self.point(K[3][2], inputs=(rt,))
        self.until("forty", offset=-0.1); self.play(*sh(K[3][3]), run_time=0.15); self.point(K[3][3], inputs=(K[3][0], pr[0])); self.until("twenty", offset=-0.1); self.play(*sh(K[3][4]), run_time=0.15); self.point(K[3][4], inputs=(K[3][1], pr[1]))
        self.until("Seventy", offset=-0.1); self.play(FadeOut(qb), *sh(K[3][5]), run_time=0.15); self.play(K[3][5].animate.set_color(ACCENT), run_time=0.1); self.point(K[3][5], inputs=(K[3][3], K[3][4]))
        self.until("twenty", 2, offset=-0.1); self.play(*sh(*K[4]), run_time=0.15); self.point(VGroup(K[4][0], K[4][1])); self.until("eighty", offset=-0.1); self.point(K[4][5], inputs=(K[4][3], K[4][4]))
        ax = Axes(x_range=[0, 40, 10], y_range=[60, 120, 20], x_length=6.4, y_length=3.7, tips=False, axis_config={"color": SOFT, "include_ticks": True}); at(ax, 0.3, -0.7)
        xl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(v, 60), DOWN, buff=.18) for v in (0, 10, 20, 30, 40)]); xn = T("cups of coffee (always a basket of 9)", 24, SOFT).next_to(xl, DOWN, buff=.14)
        yl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(0, v), LEFT, buff=.18) for v in (60, 80, 100, 120)]); yn = T("bill, euros", 24, SOFT).next_to(ax.c2p(0, 120), UP, buff=.12).align_to(ax, LEFT)
        cst = lambda c: 3 * c + 6 * (6 - np.sqrt(c)) ** 2
        cv = ax.plot(cst, x_range=[3.0, 36], color=BLUE_, stroke_width=5); ds = {c: Dot(ax.c2p(c, cst(c)), radius=.11, color=ACCENT if c == 16 else WARM) for c in (9, 16, 25, 36)}
        lb = VGroup(T("9 and 9: 81", 24).next_to(ds[9], UR, buff=.12), T("25 and 1: 81", 24).next_to(ds[25], RIGHT, buff=.2), T("36 and 0: 108", 24).next_to(ds[36], RIGHT, buff=.15), T("16 and 4: 72", 28, ACCENT).next_to(ds[16], DOWN, buff=.18))
        self.until("bottom", offset=-0.7); self.play(*self.clear_but(), run_time=0.25); self.play(FadeIn(ax), FadeIn(xl), FadeIn(yl), FadeIn(xn), FadeIn(yn), Create(cv), *[FadeIn(d) for d in ds.values()], FadeIn(lb), run_time=0.6); self.until("sixteen", offset=-0.1); self.point(ds[16], inputs=(lb[3],))
        self.hold(1.6)

        # ---- 6. Lagrangian ----
        self.play(*self.step(6), *self.clear_but(), run_time=0.5)
        rule = panel(T("the rule", 26, SOFT), T("basket = 9", 36, ACCENT), ACCENT, 0, 1.0, w=4.4, h=1.5)
        L = VGroup(M("\\mathcal L =", size=54), M("\\tfrac12 \\cdot 3\\,C_1 + \\tfrac12 \\cdot 6\\,C_2", size=54, color=WARM), M("-", size=54), M("\\psi", size=60, color=ACCENT), M("\\times(\\text{basket} - 9)", size=54)).arrange(RIGHT, buff=0.2); at(L, 0, -0.9)
        l1 = T("the bill, per good", 28, WARM).next_to(L[1], DOWN, buff=0.35); l2 = T("reward for the basket", 28, ACCENT).next_to(L[3:], DOWN, buff=0.35)
        ln = at(VGroup(M("C_1", size=40, color=WARM), T("cups", 28, SOFT), M("C_2", size=40, color=J_), T("glasses", 28, SOFT), M("\\psi", size=42, color=ACCENT), T("psi", 28, SOFT)).arrange(RIGHT, buff=.3), 0, -2.9)
        self.until("rule", offset=-0.1); self.play(FadeIn(rule), run_time=0.2); self.until("nine", offset=-0.2); self.point(rule[1][1])
        self.until("bill", offset=-0.1); self.play(FadeIn(L[1]), FadeIn(l1), FadeIn(ln[:4]), run_time=0.2); self.point(L[1]); self.until("subtract", offset=-0.1); self.play(FadeIn(L[2:]), FadeIn(l2), run_time=0.2); self.point(L[2:], inputs=(rule[1][1],)); self.until("sigh", offset=-0.2); self.play(FadeIn(ln[4:]), run_time=0.15); self.point(L[3])
        self.until("Lagrangian", offset=-0.2); self.play(FadeIn(L[0]), run_time=0.2); self.point(L); self.add(L, ln)   # whole groups on screen, so clear_but(ln) keeps the legend
        self.hold()

        # ---- 7. FOC ----
        self.play(*self.step(7), *self.clear_but(L, ln), run_time=0.4)
        self.play(L.animate.scale(0.75).move_to([0, 1.8, 0]), run_time=0.4)
        h1 = at(M("\\tfrac12 \\cdot 3", "=", "\\psi", "\\times", "\\tfrac12\\sqrt{\\frac{C}{C_1}}", size=44), 0, 0.7); e1 = at(M("3", "=", "\\psi", "\\times", "\\sqrt{\\frac{C}{C_1}}", size=44), 0, -0.55); e2 = at(M("6", "=", "\\psi", "\\times", "\\sqrt{\\frac{C}{C_2}}", size=44), 0, -1.75)
        for e, c in ((h1, WARM), (e1, WARM), (e2, J_)): e.shift(-e[1].get_center() * RIGHT); e[0].set_color(c); e[2].set_color(ACCENT)
        n1 = VGroup(T("one more cup adds", 24, SOFT), T("to the bill per good", 24, SOFT)).arrange(DOWN, buff=.12).next_to(h1, LEFT, buff=.4); n2 = T("what it adds to the basket", 24, SOFT).next_to(h1, RIGHT, buff=.35); nC = T("C: the basket, 9", 24, SOFT).next_to(n2, DOWN, buff=.2).align_to(n2, LEFT)
        nh = T("the ½ cancels", 24, SOFT).next_to(e1, RIGHT, buff=.5)
        self.until("slope", offset=-0.1); self.point(L); self.until("half", offset=-0.1); self.play(FadeIn(h1[0]), FadeIn(n1), run_time=0.2); self.point(h1[0]); self.until("root", offset=-0.2); self.play(FadeIn(h1[4]), FadeIn(n2), FadeIn(nC), run_time=0.2); self.point(h1[4])
        self.until("sigh", offset=-0.2); self.play(FadeIn(h1[2:4]), run_time=0.2); self.point(h1[2]); self.until("equal", offset=-0.2); self.play(FadeIn(h1[1]), run_time=0.2); self.point(h1[1], inputs=(h1[0], h1[2:])); self.until("cancels", offset=-0.2); self.play(TransformFromCopy(h1, e1), FadeIn(nh), run_time=0.7); self.until("Three", 2, offset=-0.1); self.point(e1)
        self.until("Juice", offset=-0.1); self.play(TransformFromCopy(e1, e2), run_time=0.7); self.until("six", offset=-0.1); self.point(e2[0])
        self.hold()

        # ---- 8. solve ----
        self.play(*self.step(8), *self.clear_but(e1, ln), run_time=0.4)
        a0 = at(MathTex("{{3}}", "=", "{{\\psi}}", "\\sqrt{\\frac{C}{C_1}}", font_size=64), 0, 0.6); a0[0].set_color(WARM); self.play(ReplacementTransform(e1, a0), run_time=0.3)
        a1 = at(M("\\frac{3}{\\psi}", "=", "\\sqrt{\\frac{C}{C_1}}", size=64), 0, 0.6); a2 = at(M("\\left(\\frac{3}{\\psi}\\right)^{2}", "=", "\\frac{C}{C_1}", size=64), 0, 0.6); a3 = at(M("C_1", "=", "\\left(\\frac{3}{\\psi}\\right)^{-2}", "C", size=72), 0, 0.6)
        self.until("Divide", offset=-0.1); self.play(TransformMatchingShapes(a0, a1), run_time=0.8); self.until("Square", offset=-0.1); self.play(TransformMatchingShapes(a1, a2), run_time=0.8); self.until("upside", offset=-0.3); self.play(TransformMatchingShapes(a2, a3), run_time=0.9)
        lab = VGroup(T("cups", 28, SOFT).next_to(a3[0], DOWN, buff=.75), T("price over ψ, power −2", 28, SOFT).next_to(a3[2], DOWN, buff=.55), T("basket", 28, SOFT).next_to(a3[3], RIGHT, buff=.4))
        self.until("number", offset=-0.1); self.play(FadeIn(lab[0]), run_time=0.15); self.point(a3[0]); self.until("price", offset=-0.1); self.play(FadeIn(lab[1]), run_time=0.15); self.point(a3[2]); self.until("basket", offset=-0.1); self.play(FadeIn(lab[2]), run_time=0.15); self.point(a3[3])
        hp = at(T("higher price → fewer cups", 32, OK), 0, -1.85); self.until("higher", offset=-0.1); self.play(FadeIn(hp), run_time=0.2); self.point(hp)
        self.hold()

        # ---- 9. psi = P ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        ru = at(M("\\psi\\left(\\tfrac12\\cdot\\tfrac13 + \\tfrac12\\cdot\\tfrac16\\right) = 1", size=48), -3.4, 1.15); rn = M("\\sqrt{C_1} = \\tfrac{\\psi}{3}\\sqrt{C},\\;\\; \\sqrt{C_2} = \\tfrac{\\psi}{6}\\sqrt{C},\\;\\; \\text{average: } \\sqrt{C}", size=32, color=SOFT).next_to(ru, DOWN, buff=.2).shift(RIGHT*.15); rs = at(M("\\psi \\times \\tfrac14 = 1 \\;\\Rightarrow\\; \\psi =", "4", size=50), 3.6, 1.15); rs[1].set_color(ACCENT)
        k1 = at(M("C_1 = \\left(\\tfrac34\\right)^{-2} \\times 9 =", "16", size=50), -3.4, -0.65); k2 = at(M("C_2 = \\left(\\tfrac64\\right)^{-2} \\times 9 =", "4", size=50), 3.4, -0.65); k1[1].set_color(WARM); k2[1].set_color(J_)
        pl = panel(T("one more unit of basket costs, per good", 26, SOFT), M("\\psi = P = 4", size=54, color=ACCENT), ACCENT, 0, -2.45, w=7.2, h=1.7); pn = T("P: the price level", 28, ACCENT).next_to(pl, RIGHT, buff=.25)
        self.until("right", offset=-0.2); self.play(FadeIn(ru), FadeIn(rn), run_time=0.2); self.point(ru); self.until("four", offset=-0.2); self.play(FadeIn(rs), run_time=0.2); self.point(rs[1], inputs=(ru,))
        self.until("Three", 2, offset=-0.1); self.play(FadeIn(k1[0]), run_time=0.15); self.point(k1[0], inputs=(rs[1],)); self.until("sixteen", offset=-0.1); self.play(FadeIn(k1[1]), run_time=0.15); self.point(k1[1], inputs=(k1[0],)); self.until("Six", 2, offset=-0.1); self.play(FadeIn(k2[0]), run_time=0.15); self.point(k2[0]); self.until("four", 4, offset=-0.1); self.play(FadeIn(k2[1]), run_time=0.15); self.point(k2[1], inputs=(k2[0],))
        self.until("unit", offset=-0.1); self.play(FadeIn(pl), run_time=0.2); self.point(pl[1][1]); self.until("level", offset=-0.2); self.play(FadeIn(pn), run_time=0.2); self.point(pn)
        self.hold()

        # ---- 10. general ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        d0 = at(M("C_1", "=", "\\left(\\frac{3}{\\psi}\\right)^{-2}", "C", size=60), 0, 1.0); d1 = at(M("c_j", "=", "\\Big(", "\\frac{p_j}{P}", "\\Big)", "^{-\\theta}", "C", size=70), 0, 0.95); d1[5].set_color(ACCENT)
        it = at(M("\\tfrac12 p_1 + \\tfrac12 p_2 \\;\\longrightarrow\\; \\int_0^1 p_j\\,dj", size=46), 0, -0.75); ib = T("average over two goods → average over very many goods", 26, SOFT).next_to(it, DOWN, buff=.2)
        pi_ = at(M("P = \\left(\\int_0^1 p_j^{1-\\theta}\\,dj\\right)^{\\frac{1}{1-\\theta}}", size=46), 0, -2.75); pin = T("the price level", 26, SOFT).next_to(pi_, RIGHT, buff=.5)
        self.play(FadeIn(d0), run_time=0.2); self.until("average", offset=-0.1); self.play(FadeIn(it), FadeIn(ib), run_time=0.2); self.point(it); self.until("integral", offset=-0.1); self.point(it, inputs=(ib,))
        self.until("theta", offset=-0.4); self.play(TransformMatchingShapes(d0, d1), run_time=0.7); self.point(d1[5]); self.until("curve", offset=-0.2); self.point(d1)
        self.until("good", offset=-0.1); self.point(d1[0]); self.until("price", offset=-0.1); self.play(FadeIn(pi_), FadeIn(pin), run_time=0.2); self.point(d1[3], inputs=(pi_,)); self.until("minus", offset=-0.1); self.point(d1[5]); self.until("basket", offset=-0.2); self.point(d1[6])
        self.hold()

        # ---- 11. theta ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        qf = lambda th: (lambda p: 40 * (p / 4) ** -th); assert f"{qf(2)(5):.1f}" == "25.6" and f"{qf(10)(5):.1f}" == "4.3"
        ax = Axes(x_range=[3, 6, 1], y_range=[0, 80, 20], x_length=6.0, y_length=3.9, tips=False, axis_config={"color": SOFT, "include_ticks": True}); at(ax, -3.0, -0.75)
        xl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(v, 0), DOWN, buff=.18) for v in (3, 4, 5, 6)]); xn = T("the café's price, euros", 24, SOFT).next_to(xl, DOWN, buff=.14); yl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(3, v), LEFT, buff=.16) for v in (20, 40, 60, 80)]); yn = T("cups a day", 24, SOFT).next_to(ax.c2p(3, 80), UP, buff=.12).align_to(ax, LEFT)
        c2 = ax.plot(qf(2), x_range=[3, 6], color=BLUE_, stroke_width=5); c10 = ax.plot(qf(10), x_range=[3.74, 6], color=ORANGE_, stroke_width=5)
        t2_ = M("\\theta = 2", size=40, color=BLUE_).next_to(ax.c2p(5.55, qf(2)(5.55)), UP, buff=.15); t10 = M("\\theta = 10", size=40, color=ORANGE_).next_to(ax.c2p(5.55, 0), UP, buff=.2)
        dA, dB, dC = Dot(ax.c2p(4, 40), radius=.12, color=WARM), Dot(ax.c2p(5, 25.6), radius=.12, color=BLUE_), Dot(ax.c2p(5, qf(10)(5)), radius=.12, color=ORANGE_)
        t11 = Table([["\\text{price}", "4", "5"], ["\\theta = 2", "40", "25.6"], ["\\theta = 10", "40", "4.3"]], widths=[1.9, 1.3, 1.5], row_h=0.85, size=46, head_size=42); at(t11, 3.9, -0.1); K = t11.cells; K[1][0].set_color(BLUE_); K[2][0].set_color(ORANGE_); K[1][2].set_opacity(0); K[2][2].set_opacity(0)
        fm = at(M("\\left(\\tfrac54\\right)^{-\\theta} \\times 40", size=42, color=SOFT), 3.9, -1.65); gv = panel(T("price level P, total basket C", 24, SOFT), M("P = 4,\\quad C = 40", size=42), ACCENT, 3.9, 1.85, w=4.6, h=1.35)
        self.play(FadeIn(ax), FadeIn(xl), FadeIn(xn), FadeIn(yl), FadeIn(yn), run_time=0.4); self.until("level", offset=-0.1); self.play(FadeIn(gv), run_time=0.2); self.point(gv[1][1])
        self.until("charges", offset=-0.2); self.play(FadeIn(t11), run_time=0.2); self.until("four", 2, offset=-0.1); self.point(K[0][1]); self.until("forty", 2, offset=-0.1); self.play(FadeIn(dA), run_time=0.15); self.point(dA, inputs=(K[1][1], K[2][1]))
        self.until("five", offset=-0.1); self.play(FadeIn(fm), run_time=0.15); self.point(K[0][2], inputs=(fm,)); self.until("two", offset=-0.2); self.play(Create(c2), FadeIn(t2_), run_time=0.5); self.until("twenty", offset=-0.1); self.play(FadeIn(dB), *sh(K[1][2]), run_time=0.15); self.point(K[1][2], inputs=(dB, fm))
        self.until("ten", offset=-0.3); self.play(Create(c10), FadeIn(t10), run_time=0.5); self.until("four", 3, offset=-0.1); self.play(FadeIn(dC), *sh(K[2][2]), run_time=0.15); self.point(K[2][2], inputs=(dC, fm))
        el = at(VGroup(T("price +1%  →  sales about −θ%", 30, OK), T("elasticity of demand", 26, SOFT)).arrange(DOWN, buff=.2), 3.9, -2.85); self.until("one", offset=-0.1); self.play(FadeIn(el[0]), run_time=0.2); self.point(el[0]); self.until("elasticity", offset=-0.2); self.play(FadeIn(el[1]), run_time=0.2); self.point(el[1])
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        z = at(M("c_j", "=", "\\Big(", "\\frac{p_j}{P}", "\\Big)", "^{-\\theta}", "C", size=78), 0, 0.75); z[5].set_color(ACCENT); z[3].set_color(WARM); z[6].set_color(J_)
        zn = at(VGroup(T("relative price", 28, WARM), T("θ, how strongly people react", 28, ACCENT), T("the total basket", 28, J_)).arrange(RIGHT, buff=.8), 0, -0.75)
        fi = at(T("Now you can say where a demand curve comes from:", 30), 0, -1.75); fj = at(T("the cheapest mix of all the customers", 36, WARM), 0, -2.4); nx = at(T("Next: which price should the café choose?", 28, SOFT), 0, -3.3)
        self.until("demand", offset=-0.1); self.play(FadeIn(z), run_time=0.2); self.point(z); self.until("relative", offset=-0.1); self.play(FadeIn(zn[0]), run_time=0.15); self.point(z[3], inputs=(zn[0],)); self.until("theta", offset=-0.1); self.play(FadeIn(zn[1]), run_time=0.15); self.point(z[5], inputs=(zn[1],)); self.until("total", offset=-0.1); self.play(FadeIn(zn[2]), run_time=0.15); self.point(z[6], inputs=(zn[2],))
        self.until("Now", offset=-0.1); self.play(FadeIn(fi), FadeIn(fj), run_time=0.2); self.point(fj); self.until("Next", offset=-0.1); self.play(FadeIn(nx), run_time=0.2); self.point(nx)
        self.hold(0.8)


class Markup(Lesson):
    """C3 (note §4; lab lesson 3 Watch screen; lecture 2.1 clip 3). Café MC 2, P 4, C 40, θ 2: price 3 → 71.1 cups, 71.1; 4 → 40, 80; 5 → 25.6, 76.8.
    One-percent test: lost 1% of revenue, saved 2% of cost. Busy day C 80: still 4. All firms: φ = 1/2; φ 0.6 → 1.2."""
    TITLE = "The best price: markup times marginal cost"
    REF = "2.1 c3"
    STEPS = [
        "Puzzle: twice as many customers. Should the café charge more?",
        "A normal day: €4 gives the highest profit. Why?",
        "One percent dearer: two percent fewer cups.",
        "At €3 the café saves more than it loses. Go up.",
        "Pause: and at €5? Up or down?",
        "At €5 too dear. At €4, lost = saved: the top.",
        "The same test for any θ.",
        "Best price = markup × marginal cost.",
        "The easier to replace, the smaller the markup.",
        "The busy day: twice the cups, the same best price.",
        "If every firm does this, real marginal cost must be ½.",
        "Cost and θ move the best price. More customers alone do not.",
    ]
    SAY = [
        "Our café sells coffee for four euros. One day, twice as many customers come. At every price, it can now sell twice as many cups. A cup still costs two euros to make. What's the best price now? Higher? Lower? Many people get this one wrong.",
        "First, a normal day. The café has the demand curve from the last clip. The price level is four, the total basket is forty, and theta is two. At three euros, it sells seventy one point one cups, and one euro is left on each. That's seventy one point one euros. At five euros, it sells only twenty five point six cups, with three euros left on each. Seventy six point eight. And at four euros, forty cups, times two. Eighty euros. The best of the three. But why four?",
        "Here's a test you can do in your head. Make the coffee one percent dearer. Theta is two, so you sell about two percent fewer cups. Now, revenue is price times cups. The price adds one percent, the cups take away two. So revenue falls by about one percent. And the cost? You make fewer cups, so the cost falls by the full two percent.",
        "Try it at three euros. Revenue is two hundred thirteen point three. One percent of that is lost. Two point one three. The cost is one hundred forty two point two. Two percent of that is saved. Two point eight four. You save more than you lose. So three euros is too cheap. Go up.",
        "Now try five euros. Revenue is one hundred twenty eight. The cost is fifty one point two. One percent of revenue is lost, and two percent of the cost is saved. Should the price go up, or down? Take three seconds.",
        "You lose one point two eight, and you save only one point zero two. So five euros is too dear. Go down. And at four euros? Revenue is one hundred sixty. The cost is eighty. You lose one point six, and you save one point six. Equal. A small step changes nothing. That's the top of the hill.",
        "Now the same for any theta. You lose theta minus one percent of revenue. You save theta percent of the cost. At the best price, the two are equal. Revenue is price times cups. The cost is marginal cost times cups. The cups are on both sides, so they cancel.",
        "Divide by theta minus one. The best price is theta over theta minus one, times marginal cost. This factor is called the markup. For the café, it's two over one. So two, times two euros, is four euros. The slides divide by the price level, P. Then the relative price is the markup times fie. Fie is the real marginal cost. Here, two over four, one half.",
        "And what does theta do? If theta is two, the markup is two. If theta is three, it's one point five. If theta is six, it's one point two. The more easily customers find something else, the less you can add. In the limit, the markup is one. That's the wheat farmer. The price is just the cost.",
        "Back to the puzzle. On the busy day, sales double at every price. So profit doubles at every price. The hill is twice as high, but the top is still at four euros. Look at the rule. The number of customers isn't in it. But the cost is. If a cup costs two euros twenty, that's ten percent more, and the best price is four euros forty. Ten percent more, too.",
        "What if every firm does the same? Then all prices are equal, and every relative price is one. So the markup times fie is one, and fie must be one half. Now suppose that costs rise, and fie is zero point six. Then every firm wants a relative price of one point two. Twenty percent above the average. But not everybody can be above the average. So all prices go up, until fie is back at one half.",
        "So on the busy day the café keeps its four euros. The customers are as sensitive as before, and a cup costs the same. The best price is the markup, times marginal cost. Now you can say what moves a price, and what doesn't. But a printed menu has to last for months. Next, which price do you choose, when you don't know how soon you can change it?",
    ]

    def construct(self):
        self.begin()
        sh = lambda *c: [m.animate.set_opacity(1) for m in c]
        Q = lambda p, C=40: (p / 4) ** -2 * C
        assert [f"{Q(p):.1f}" for p in (3, 4, 5)] == ["71.1", "40.0", "25.6"] and [f"{(p - 2) * Q(p):.1f}" for p in (3, 4, 5)] == ["71.1", "80.0", "76.8"]
        assert [(f"{p * Q(p):.1f}", f"{2 * Q(p):.1f}", f"{.01 * p * Q(p):.2f}", f"{.04 * Q(p):.2f}") for p in (3, 4, 5)] == [("213.3", "142.2", "2.13", "2.84"), ("160.0", "80.0", "1.60", "1.60"), ("128.0", "51.2", "1.28", "1.02")]

        # ---- 1. puzzle ----
        self.play(*self.step(1), run_time=0.6)
        c0 = at(cup(WARM, 1.5), -4.7, 0.9); c1 = at(M("4\\ \\text{euros}", size=50, color=WARM), -4.7, -0.5)
        def crowd(n, x): return at(VGroup(*[VGroup(Circle(radius=.13, color=BLUE_, fill_color=BLUE_, fill_opacity=1), RoundedRectangle(width=.36, height=.42, corner_radius=.12, color=BLUE_, fill_color=BLUE_, fill_opacity=1).shift(DOWN * .36)) for _ in range(n)]).arrange_in_grid(2, n // 2, buff=.22), x, 0.75)
        g1, g2 = crowd(6, -0.9), crowd(6, 0.85); x2 = at(T("twice the customers", 28, BLUE_), 0, -0.5)
        mc = panel(T("one more cup costs", 26, SOFT), M("2\\ \\text{euros}", size=50, color=OK), OK, 4.6, 0.55, w=4.0, h=1.9)
        q = at(T("What is the best price now?", 36, WARM), 0, -2.0); q2 = at(T("higher?     lower?", 32, SOFT), 0, -2.85)
        self.until("café", offset=-0.1); self.play(FadeIn(c0), run_time=0.2); self.until("four", offset=-0.1); self.play(FadeIn(c1), FadeIn(g1), run_time=0.2); self.point(c1)
        self.until("twice", offset=-0.1); self.play(FadeIn(g2, shift=LEFT * .4), FadeIn(x2), run_time=0.4); self.point(x2)
        self.until("costs", offset=-0.1); self.play(FadeIn(mc), run_time=0.2); self.until("two", offset=-0.1); self.point(mc[1][1])
        self.until("best", offset=-0.1); self.play(FadeIn(q), run_time=0.2); self.point(q); self.until("Higher", offset=-0.1); self.play(FadeIn(q2), run_time=0.2); self.point(q2)
        self.hold()

        # ---- 2. three prices ----
        self.play(*self.step(2), *self.clear_but(), run_time=0.5)
        dm = at(M("\\text{cups} = \\Big(\\frac{\\text{price}}{4}\\Big)^{-2} \\times 40", size=46), -3.0, 1.45)
        gv = VGroup(M("P = 4", size=44), M("C = 40", size=44), M("\\theta = 2", size=44, color=ACCENT)).arrange(RIGHT, buff=.55); at(gv, 3.4, 1.65)
        gn = VGroup(T("price level", 24, SOFT), T("basket", 24, SOFT), T("theta", 24, SOFT)); [n.next_to(m, DOWN, buff=.18) for n, m in zip(gn, gv)]
        t2 = Table([["\\text{price}", "\\text{cups}", "\\text{left on each}", "\\text{profit}"], ["3", "71.1", "3 - 2 = 1", "71.1"], ["4", "40", "4 - 2 = 2", "80"], ["5", "25.6", "5 - 2 = 3", "76.8"]], widths=[1.6, 1.8, 2.8, 1.8], row_h=0.8, size=46, head_size=38); at(t2, 0, -1.35); K = t2.cells
        for r in (1, 2, 3): K[r][0].set_color(WARM); t2.row(r).set_opacity(0)
        self.until("curve", offset=-0.1); self.play(FadeIn(dm), run_time=0.2); self.point(dm)
        for i, wd in enumerate(("level", "basket", "theta")): self.until(wd, offset=-0.1); self.play(FadeIn(gv[i]), FadeIn(gn[i]), run_time=0.15); self.point(gv[i])
        self.until("three", offset=-0.15); self.play(FadeIn(t2.rule), *[FadeIn(m) for m in K[0]], *sh(K[1][0]), run_time=0.2); self.add(t2); self.point(K[1][0])
        self.until("seventy", offset=-0.1); self.play(*sh(K[1][1]), run_time=0.15); self.point(K[1][1], inputs=(K[1][0],)); self.until("left", offset=-0.2); self.play(*sh(K[1][2]), run_time=0.15); self.point(K[1][2]); self.until("seventy", 2, offset=-0.1); self.play(*sh(K[1][3]), run_time=0.15); self.point(K[1][3], inputs=(K[1][1], K[1][2]))
        self.until("five", offset=-0.1); self.play(*sh(K[3][0]), run_time=0.15); self.point(K[3][0]); self.until("twenty", offset=-0.1); self.play(*sh(K[3][1]), run_time=0.15); self.point(K[3][1], inputs=(K[3][0],)); self.until("left", 2, offset=-0.2); self.play(*sh(K[3][2]), run_time=0.15); self.point(K[3][2]); self.until("Seventy", 3, offset=-0.1); self.play(*sh(K[3][3]), run_time=0.15); self.point(K[3][3], inputs=(K[3][1], K[3][2]))
        self.until("four", 2, offset=-0.1); self.play(*sh(K[2][0]), run_time=0.15); self.point(K[2][0]); self.until("forty", 2, offset=-0.1); self.play(*sh(K[2][1], K[2][2]), run_time=0.15); self.point(K[2][1]); self.until("Eighty", offset=-0.1); self.play(*sh(K[2][3]), run_time=0.15); self.play(K[2][3].animate.set_color(OK), run_time=0.1); self.point(K[2][3], inputs=(K[2][1], K[2][2])); self.until("why", offset=-0.1); self.point(K[2][0])
        self.hold()

        # ---- 3. one percent ----
        self.play(*self.step(3), *self.clear_but(), run_time=0.5)
        pp = panel(T("price", 28, SOFT), M("+1\\%", size=64, color=WARM), WARM, -4.4, 1.05, w=3.0, h=1.9); pq = panel(T("cups", 28, SOFT), M("-2\\%", size=64, color=BLUE_), BLUE_, 0, 1.05, w=3.0, h=1.9); th = T("because θ = 2", 28, ACCENT).next_to(pq, RIGHT, buff=.4)
        rv = at(VGroup(T("revenue = price × cups", 32), M("+1\\% - 2\\%", "\\;=\\;", "-1\\%", size=54)).arrange(RIGHT, buff=.7), 0, -1.1); rv[1][2].set_color(BAD); cs = at(VGroup(T("cost = 2 euros × cups", 32), M("-2\\%", size=54, color=OK)).arrange(RIGHT, buff=.7), 0, -2.4); cs.align_to(rv, LEFT)
        self.until("one", offset=-0.1); self.play(FadeIn(pp), run_time=0.2); self.point(pp[1][1]); self.until("Theta", offset=-0.1); self.play(FadeIn(th), run_time=0.15); self.point(th); self.until("two", 2, offset=-0.2); self.play(FadeIn(pq), run_time=0.2); self.point(pq[1][1], inputs=(th,))
        self.until("revenue", offset=-0.1); self.play(FadeIn(rv[0]), run_time=0.2); self.point(rv[0]); self.until("adds", offset=-0.1); self.play(FadeIn(rv[1][0]), run_time=0.2); self.point(rv[1][0], inputs=(pp[1][1], pq[1][1])); self.until("falls", offset=-0.1); self.play(FadeIn(rv[1][1:]), run_time=0.15); self.point(rv[1][2], inputs=(rv[1][0],))
        self.until("cost", offset=-0.1); self.play(FadeIn(cs[0]), run_time=0.2); self.point(cs[0]); self.until("full", offset=-0.1); self.play(FadeIn(cs[1]), run_time=0.15); self.point(cs[1], inputs=(pq[1][1],))
        self.hold()

        # ---- 4. at 3 ----
        self.play(*self.step(4), *self.clear_but(), run_time=0.5)
        tb = Table([["\\text{price}", "\\text{cups}", "\\text{revenue}", "\\text{cost}", "\\text{lost}", "\\text{saved}"], ["3", "71.1", "213.3", "142.2", "2.13", "2.84"], ["4", "40", "160", "80", "1.60", "1.60"], ["5", "25.6", "128", "51.2", "1.28", "1.02"]], widths=[1.4, 1.6, 2.0, 1.9, 1.6, 1.6], row_h=0.95, size=50, head_size=42); at(tb, -1.5, -0.1); K = tb.cells
        for r in (1, 2, 3): K[r][0].set_color(WARM); K[r][4].set_color(BAD); K[r][5].set_color(OK); tb.row(r).set_opacity(0)
        nt = at(VGroup(T("lost: 1% of revenue", 28, BAD), T("saved: 2% of cost", 28, OK)).arrange(RIGHT, buff=1.0), -1.5, -2.85)
        src = at(T("revenue = price × cups      cost = 2 × cups", 26, SOFT), -1.5, -3.45); v1 = at(VGroup(Arrow(DOWN * .3, UP * .3, buff=0, color=OK), T("go up", 28, OK)).arrange(RIGHT, buff=.2), 5.45, K[1][0].get_center()[1])
        v3 = at(VGroup(Arrow(UP * .3, DOWN * .3, buff=0, color=BAD), T("go down", 28, BAD)).arrange(RIGHT, buff=.2), 5.45, K[3][0].get_center()[1]); v2 = at(T("the top", 30, WARM), 5.45, K[2][0].get_center()[1])
        self.play(*[FadeIn(m) for m in K[0]], FadeIn(tb.rule), FadeIn(src), run_time=0.3); self.add(tb)
        self.until("three", offset=-0.1); self.play(*sh(K[1][0], K[1][1]), run_time=0.15); self.point(K[1][0]); self.until("two", offset=-0.1); self.play(*sh(K[1][2]), run_time=0.15); self.point(K[1][2], inputs=(K[1][0], K[1][1]))
        self.until("One", offset=-0.1); self.play(FadeIn(nt[0]), run_time=0.15); self.until("Two", 2, offset=-0.1); self.play(*sh(K[1][4]), run_time=0.15); self.point(K[1][4], inputs=(K[1][2], nt[0]))
        self.until("cost", offset=-0.1); self.play(*sh(K[1][3]), run_time=0.15); self.point(K[1][3], inputs=(K[1][1],)); self.until("percent", 2, offset=-0.1); self.play(FadeIn(nt[1]), run_time=0.15); self.until("Two", 6, offset=-0.1); self.play(*sh(K[1][5]), run_time=0.15); self.point(K[1][5], inputs=(K[1][3], nt[1]))
        self.until("save", offset=-0.1); self.point(VGroup(K[1][4], K[1][5])); self.until("Go", offset=-0.1); self.play(FadeIn(v1), run_time=0.2); self.point(v1)
        self.hold(); self.add(nt)

        # ---- 5. pause at 5 ----
        self.play(*self.step(5), *self.clear_but(tb, nt, src, v1), run_time=0.4)
        qa = T("?", 40, WARM).move_to(K[3][4]); qb = T("?", 40, WARM).move_to(K[3][5])
        self.until("five", offset=-0.1); self.play(*sh(K[3][0], K[3][1]), run_time=0.15); self.point(K[3][0]); self.until("one", offset=-0.1); self.play(*sh(K[3][2]), run_time=0.15); self.point(K[3][2], inputs=(K[3][0], K[3][1])); self.until("fifty", offset=-0.1); self.play(*sh(K[3][3]), run_time=0.15); self.point(K[3][3], inputs=(K[3][1],))
        self.until("One", 3, offset=-0.1); self.play(FadeIn(qa), run_time=0.15); self.point(qa, inputs=(nt[0],)); self.until("two", 2, offset=-0.1); self.play(FadeIn(qb), run_time=0.15); self.point(qb, inputs=(nt[1],))
        self.hold(-0.3); self.countdown(3, where=np.array([5.45, K[3][0].get_center()[1], 0]))

        # ---- 6. answer ----
        self.play(*self.step(6), *self.clear_but(tb, nt, src, v1, qa, qb), run_time=0.4)
        self.until("one", offset=-0.1); self.play(FadeOut(qa), *sh(K[3][4]), run_time=0.15); self.point(K[3][4], inputs=(K[3][2], nt[0])); self.until("one", 2, offset=-0.1); self.play(FadeOut(qb), *sh(K[3][5]), run_time=0.15); self.point(K[3][5], inputs=(K[3][3], nt[1]))
        self.until("Go", offset=-0.1); self.play(FadeIn(v3), run_time=0.2); self.point(v3); self.until("four", offset=-0.1); self.play(*sh(K[2][0], K[2][1]), run_time=0.15); self.point(K[2][0]); self.until("one", 3, offset=-0.1); self.play(*sh(K[2][2]), run_time=0.15); self.point(K[2][2], inputs=(K[2][0], K[2][1])); self.until("eighty", offset=-0.1); self.play(*sh(K[2][3]), run_time=0.15); self.point(K[2][3], inputs=(K[2][1],))
        self.until("one", 4, offset=-0.1); self.play(*sh(K[2][4]), run_time=0.15); self.point(K[2][4], inputs=(K[2][2], nt[0])); self.until("one", 5, offset=-0.1); self.play(*sh(K[2][5]), run_time=0.15); self.point(K[2][5], inputs=(K[2][3], nt[1])); self.until("Equal", offset=-0.1); self.point(VGroup(K[2][4], K[2][5])); self.until("top", offset=-0.2); self.play(FadeIn(v2), run_time=0.2); self.point(v2)
        self.hold()

        # ---- 7. any theta ----
        self.play(*self.step(7), *self.clear_but(), run_time=0.5)
        cf = at(VGroup(T("café, θ = 2:", 28, SOFT), T("1% of revenue lost", 28, BAD), T("2% of cost saved", 28, OK)).arrange(RIGHT, buff=.6), 0, 1.75)
        def eq(*p, y=0.4, s=60):
            e = M(*p, size=s); e.shift(-e[2].get_center()); return e.shift(UP * y)
        e1 = eq("(\\theta - 1)", "\\times \\text{revenue}", "=", "\\theta", "\\times \\text{cost}"); e2 = eq("(\\theta - 1)", "\\times \\text{price} \\times \\text{cups}", "=", "\\theta", "\\times \\text{MC} \\times \\text{cups}", y=-1.0, s=54); e3 = eq("(\\theta - 1)", "\\times \\text{price}", "=", "\\theta", "\\times \\text{MC}", y=-2.4)
        for e in (e1, e2, e3): e[:2].set_color(BAD); e[3:].set_color(OK)
        mcn = T("MC: marginal cost, one more cup", 24, SOFT).next_to(e3, DOWN, buff=.35); e1[2].set_opacity(0)
        self.play(FadeIn(cf), run_time=0.2); self.until("lose", offset=-0.1); self.play(FadeIn(e1[:2]), run_time=0.2); self.point(e1[:2], inputs=(cf[1],)); self.until("save", offset=-0.1); self.play(FadeIn(e1[3:]), run_time=0.2); self.point(e1[3:], inputs=(cf[2],)); self.add(e1)
        self.until("equal", offset=-0.2); self.play(*sh(e1[2]), run_time=0.15); self.point(e1[2]); self.until("Revenue", 2, offset=-0.1); self.unpoint(0.1); self.play(TransformFromCopy(e1[:3], e2[:3]), run_time=0.6); self.point(e2[1]); self.until("cost", 2, offset=-0.2); self.play(TransformFromCopy(e1[3:], e2[3:]), FadeIn(mcn), run_time=0.6); self.point(e2[4])
        self.until("both", offset=-0.2); self.unpoint(0.1); self.play(TransformFromCopy(e2, e3), run_time=0.9); self.until("cancel", offset=-0.1); self.point(e3); self.add(e3, mcn)
        self.hold()

        # ---- 8. solve ----
        self.play(*self.step(8), *self.clear_but(e3, mcn), run_time=0.4)
        a0 = eq("(\\theta - 1)", "\\times \\text{price}", "=", "\\theta", "\\times \\text{MC}", y=1.15); a1 = at(M("\\text{price}", "=", "\\frac{\\theta}{\\theta - 1}", "\\times", "\\text{MC}", size=66), 0, 1.15); a1[2].set_color(ACCENT)
        self.play(ReplacementTransform(e3, a0), FadeOut(mcn), run_time=0.4); self.until("Divide", offset=-0.1) if self.word_time("Divide") > self.renderer.time else None
        self.play(TransformMatchingShapes(a0, a1), run_time=0.9); self.until("best", offset=-0.1); self.point(a1); self.until("factor", offset=-0.1); mk = T("the markup μ", 28, ACCENT).next_to(a1[2], DOWN, buff=.25); self.play(FadeIn(mk), run_time=0.15); self.point(a1[2], inputs=(mk,))
        cn = at(M("\\text{caf\\'e, }\\theta = 2,\\ \\text{MC} = 2:\\quad", "\\frac{2}{1}", "\\times", "2", "=", "4\\ \\text{euros}", size=54), 0, -0.85); cn[0].set_color(SOFT); cn[1].set_color(ACCENT); cn[5].set_color(WARM)
        self.until("two", offset=-0.1); self.play(FadeIn(cn[:2]), run_time=0.2); self.point(cn[1]); self.until("times", 2, offset=-0.1); self.play(FadeIn(cn[2:4]), run_time=0.15); self.point(cn[3]); self.until("four", offset=-0.1); self.play(FadeIn(cn[4:]), run_time=0.15); self.point(cn[5], inputs=(cn[1], cn[3]))
        sl = at(M("\\frac{\\text{price}}{P}", "=", "\\frac{\\theta}{\\theta-1}", "\\times", "\\varphi", size=54), -2.9, -2.6); sl[2].set_color(ACCENT); sl[4].set_color(OK); ph = at(M("\\varphi = \\frac{\\text{MC}}{P} = \\frac{2}{4} = \\frac12", size=48, color=OK), 2.9, -2.45); pn = T("real marginal cost (phi), price level P = 4", 24, SOFT).next_to(ph, DOWN, buff=.2)
        self.until("slides", offset=-0.1); self.play(FadeIn(sl), run_time=0.2); self.point(sl[0]); self.until("markup", 2, offset=-0.1); self.point(sl[2:]); self.until("Fie", 2, offset=-0.1); self.play(FadeIn(ph), FadeIn(pn), run_time=0.2); self.point(ph, inputs=(sl[4],))
        self.hold()

        # ---- 9. theta ----
        self.play(*self.step(9), *self.clear_but(), run_time=0.5)
        rl = at(M("\\mu = \\frac{\\theta}{\\theta - 1}", size=50, color=ACCENT), -4.2, 1.35); t9 = Table([["\\theta", "\\text{markup}"], ["2", "2"], ["3", "1.5"], ["6", "1.2"], ["\\infty", "1"]], widths=[1.5, 2.0], row_h=0.8, size=48, head_size=42); at(t9, -4.2, -1.35); K = t9.cells
        for r in range(1, 5): t9.row(r).set_opacity(0)
        ax = Axes(x_range=[1, 12, 1], y_range=[0, 4, 1], x_length=7.2, y_length=4.0, tips=False, axis_config={"color": SOFT, "include_ticks": True}); at(ax, 2.7, -0.75)
        xl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(v, 0), DOWN, buff=.18) for v in (2, 3, 6, 9, 12)]); xn = T("θ: how easily goods replace each other", 24, SOFT).next_to(xl, DOWN, buff=.14); yl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(1, v), LEFT, buff=.16) for v in (1, 2, 3, 4)]); yn = T("markup", 24, SOFT).next_to(ax.c2p(1, 4), UP, buff=.12)
        cv = ax.plot(lambda t: t / (t - 1), x_range=[1.34, 12], color=ACCENT, stroke_width=5); one = DashedLine(ax.c2p(1, 1), ax.c2p(12, 1), color=SOFT, stroke_width=3); wf = T("price = cost: the wheat farmer", 26, WARM).next_to(ax.c2p(7.6, 1), DOWN, buff=.2)
        ds = {t: Dot(ax.c2p(t, t / (t - 1)), radius=.12, color=WARM) for t in (2, 3, 6)}
        self.play(FadeIn(rl), *[FadeIn(m) for m in K[0]], FadeIn(t9.rule), FadeIn(ax), FadeIn(xl), FadeIn(xn), FadeIn(yl), FadeIn(yn), run_time=0.4); self.add(t9)
        for r, t, w, o in ((1, 2, "two", 1), (2, 3, "three", 1), (3, 6, "six", 1)): self.until(w, o, offset=-0.1); self.play(*sh(*K[r]), FadeIn(ds[t]), run_time=0.15); self.point(K[r][1], inputs=(K[r][0], ds[t]))
        self.until("easily", offset=-0.3); self.unpoint(0.1); self.play(Create(cv), run_time=1.0); self.until("limit", offset=-0.1); self.play(*sh(*K[4]), Create(one), run_time=0.3); self.point(K[4][1], inputs=(K[4][0],)); self.until("farmer", offset=-0.2); self.play(FadeIn(wf), run_time=0.2); self.point(wf)
        self.hold()

        # ---- 10. busy day ----
        self.play(*self.step(10), *self.clear_but(), run_time=0.5)
        ax = Axes(x_range=[2, 8, 1], y_range=[0, 180, 40], x_length=6.6, y_length=4.1, tips=False, axis_config={"color": SOFT, "include_ticks": True}); at(ax, -3.0, -0.75)
        xl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(v, 0), DOWN, buff=.18) for v in (2, 4, 6, 8)]); xn = T("price, euros", 24, SOFT).next_to(xl, DOWN, buff=.14); yl = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(2, v), LEFT, buff=.16) for v in (40, 80, 120, 160)]); yn = T("profit, euros", 24, SOFT).next_to(ax.c2p(2, 180), UP, buff=.1).align_to(ax, LEFT)
        h = lambda C: ax.plot(lambda p: (p - 2) * Q(p, C), x_range=[2, 8], color=BLUE_ if C == 40 else ORANGE_, stroke_width=5); h1, h2 = h(40), h(80)
        n1 = T("normal day", 26, BLUE_).next_to(ax.c2p(6.9, (4.9) * Q(6.9)), DOWN, buff=.15); n2 = T("busy day", 26, ORANGE_).next_to(ax.c2p(6.9, 4.9 * Q(6.9, 80)), UP, buff=.15)
        d1, d2 = Dot(ax.c2p(4, 80), radius=.12, color=WARM), Dot(ax.c2p(4, 160), radius=.12, color=WARM); vl = DashedLine(ax.c2p(4, 0), ax.c2p(4, 160), color=WARM, stroke_width=3)
        ru = at(M("\\text{price}", "=", "\\frac{\\theta}{\\theta-1}", "\\times", "\\text{MC}", size=50), 4.1, 1.35); ru[2].set_color(ACCENT); ru[4].set_color(OK); no = at(T("no customers in it", 28, SOFT), 4.1, 0.35)
        t10 = Table([["\\text{MC}", "\\text{best price}"], ["2", "2 \\times 2 = 4"], ["2.20", "2 \\times 2.20 = 4.40"]], widths=[1.4, 3.6], row_h=0.8, size=44, head_size=38); at(t10, 4.1, -1.35); K = t10.cells; t10.row(1).set_opacity(0); t10.row(2).set_opacity(0); pc = at(T("+10%   →   +10%", 30, OK), 4.1, -3.0)
        self.play(FadeIn(ax), FadeIn(xl), FadeIn(xn), FadeIn(yl), FadeIn(yn), Create(h1), FadeIn(n1), FadeIn(d1), run_time=0.6); self.until("profit", offset=-0.2); self.play(TransformFromCopy(h1, h2), FadeIn(n2), run_time=0.8); self.until("high", offset=-0.1); self.point(n2); self.until("top", offset=-0.1); self.play(FadeIn(d2), Create(vl), run_time=0.3); self.point(d2, inputs=(d1, xl[1]))
        self.until("rule", offset=-0.1); self.play(FadeIn(ru), run_time=0.2); self.point(ru); self.until("customers", offset=-0.1); self.play(FadeIn(no), run_time=0.2); self.point(no); self.until("cost", offset=-0.1); self.point(ru[4])
        self.until("costs", offset=-0.1); self.play(*[FadeIn(m) for m in K[0]], FadeIn(t10.rule), *sh(*K[1]), run_time=0.2); self.add(t10); self.until("twenty", offset=-0.3); self.play(*sh(K[2][0]), run_time=0.15); self.point(K[2][0]); self.until("four", 2, offset=-0.1); self.play(*sh(K[2][1]), run_time=0.15); self.point(K[2][1], inputs=(K[2][0], ru[2])); self.until("Ten", 2, offset=-0.1); self.play(FadeIn(pc), run_time=0.2); self.point(pc)
        self.hold()

        # ---- 11. everybody ----
        self.play(*self.step(11), *self.clear_but(), run_time=0.5)
        b1 = at(M("\\frac{\\text{price}}{P}", "=", "\\mu", "\\times", "\\varphi", size=54), -4.3, 1.35); b1[2].set_color(ACCENT); b1[4].set_color(OK); b2 = at(M("1", "=", "2", "\\times", "\\varphi", size=54), 0, 1.35); b2[2].set_color(ACCENT); b2[4].set_color(OK); b3 = at(M("\\varphi = \\tfrac12", size=58, color=OK), 3.9, 1.35); bn = at(VGroup(M("\\mu:\\text{ markup, }2", size=34, color=SOFT), M("\\varphi:\\text{ real marginal cost, MC}/P", size=34, color=SOFT)).arrange(RIGHT, buff=.9), 0, 0.4)
        def bars(hs, col): return VGroup(*[Rectangle(width=.62, height=1.6 * hh, color=col, fill_color=col, fill_opacity=.85, stroke_width=0) for hh in hs]).arrange(RIGHT, buff=.28, aligned_edge=DOWN)
        B = bars([1] * 5, BLUE_); at(B, -2.6, -2.1); base = B.get_bottom()[1]; av = DashedLine([-5.2, base + 1.6, 0], [0.1, base + 1.6, 0], color=WARM, stroke_width=3); al = T("average", 24, WARM).next_to(av, LEFT, buff=.12)
        up = bars([1.2] * 5, ORANGE_).move_to(B, aligned_edge=DOWN); ln = T("five firms, their prices", 24, SOFT).next_to(B, DOWN, buff=.18)
        w1 = at(M("\\varphi = 0.6:", "2 \\times 0.6 = 1.2", size=46), 3.6, -1.0); w1[1].set_color(ORANGE_); w2 = at(T("all 20% above the average?", 28, BAD), 3.6, -1.85); w3 = at(VGroup(T("all prices rise until", 30, OK), M("\\varphi = \\tfrac12", size=44, color=OK)).arrange(RIGHT, buff=.22), 3.6, -2.7)
        self.play(FadeIn(b1), FadeIn(bn), FadeIn(B), FadeIn(ln), run_time=0.3); self.until("equal", offset=-0.1); self.play(Create(av), FadeIn(al), run_time=0.3); self.point(B); self.until("one", offset=-0.1); self.play(TransformFromCopy(b1, b2), run_time=0.6); self.point(b2[0], inputs=(b1[0],)); self.until("half", offset=-0.3); self.play(FadeIn(b3), run_time=0.15); self.point(b3, inputs=(b2,))
        self.until("zero", offset=-0.2); self.play(FadeIn(w1[0]), run_time=0.15); self.point(w1[0]); self.until("one", 4, offset=-0.1); self.play(FadeIn(w1[1]), run_time=0.15); self.point(w1[1], inputs=(w1[0], b1[2])); self.until("Twenty", offset=-0.1); self.play(FadeIn(w2), run_time=0.15); self.point(w2)
        self.until("prices", 2, offset=-0.1); self.play(Transform(B, up), VGroup(av, al).animate.shift(UP * .32), FadeIn(w3), run_time=0.8); self.until("half", 2, offset=-0.2); self.point(w3, inputs=(b3,))
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=0.5)
        z = at(M("\\text{best price}", "=", "\\frac{\\theta}{\\theta-1}", "\\times", "\\text{MC}", size=72), 0, 0.85); z[2].set_color(ACCENT); z[4].set_color(OK); zl = VGroup(T("how sensitive customers are", 26, ACCENT), T("what one more cup costs", 26, OK)); zl[0].next_to(z[2], DOWN, buff=.35).shift(LEFT * 1.6); zl[1].next_to(z[4], DOWN, buff=.75).shift(RIGHT * .9); zl[1].align_to(zl[0], UP)
        by = at(T("busy day: still 4 euros", 32, WARM), 0, -1.35); fi = at(T("Now you can say what moves a price, and what does not.", 30), 0, -2.2); nx = at(T("Next: the best price when you don't know how soon you can change it", 28, SOFT), 0, -3.1)
        self.until("keeps", offset=-0.1); self.play(FadeIn(by), run_time=0.2); self.point(by); self.until("sensitive", offset=-0.2); self.play(FadeIn(z), FadeIn(zl[0]), run_time=0.2); self.point(zl[0]); self.until("costs", offset=-0.1); self.play(FadeIn(zl[1]), run_time=0.15); self.point(zl[1]); self.until("markup", offset=-0.1); self.point(z[2]); self.until("marginal", offset=-0.1); self.point(z[4])
        self.until("Now", offset=-0.1); self.play(FadeIn(fi), run_time=0.2); self.point(fi); self.until("Next", offset=-0.1); self.play(FadeIn(nx), run_time=0.2); self.point(nx)
        self.hold(0.8)
