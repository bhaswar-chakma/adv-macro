"""Clips for topic 2.2 Calvo and the New Keynesian Phillips curve. Kit: manim/kit.py (rules: _manim-rules.md).

Render (repo root):
  export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/t22.py Lottery
  .venv/bin/python checks/lib/narrate.py manim/_build/videos/t22/1080p30/Lottery.mp4 \
      manim/_build/audio/Lottery.json manim/_build/t22-lottery-narrated.mp4
  .venv/bin/python checks/lib/remux.py manim/_build/t22-lottery-narrated.mp4 site/media/t22-lottery.mp4 \
      site/media/t22-lottery-poster.jpg <t>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import *  # noqa: E402,F401
from t21 import cup, at, left, BLUE_, ORANGE_  # noqa: E402


def sh(*ms):
    """Show mobjects that wait at opacity 0."""
    return [m.animate.set_opacity(1) for m in ms]


def marble(col, r=.2):
    return Circle(radius=r, color=INK if col == "w" else OK, fill_color="#d9dbe3" if col == "w" else OK, fill_opacity=1, stroke_width=2)


def marbles(s, r=.2, buff=.14):
    return VGroup(*[marble(c, r) for c in s]).arrange(RIGHT, buff=buff)


def bag():
    b = RoundedRectangle(width=2.5, height=1.7, corner_radius=.45, color=SOFT, fill_color=PANEL, fill_opacity=1, stroke_width=4)
    m = VGroup(marble("w", .26), marble("w", .26), marble("w", .26), marble("g", .26)).arrange_in_grid(2, 2, buff=.16).move_to(b)
    return VGroup(b, m)


class Lottery(Lesson):
    """C1 (note §2; lab lesson 1 Watch screen; lecture 2.2 clip 1). ω 3/4: alive 1, 0.75, 0.56, 0.42, 0.32; average life 4; gone 44% after 2, 58% after 3,
    10% left after 8. Four cafés 3, 4, 4, 5: losers' average 4.33, 4, 4, 3.67 → 4. P 4, p* 4.40 → 4.10, 4.175, 4.23, 4.27; inflation 2.5%."""
    TITLE = "The Calvo lottery"
    REF = "2.2 c1"
    STEPS = [
        "Puzzle: who gets a new menu first, Ana or Rui?",
        "The rule has one number: ω, the chance to keep the price.",
        "Still the same price later on? Chances multiply.",
        "The bag does not know the past: nobody is ever due.",
        "Pause: how long does a menu live, on average?",
        "Count the menus in use, quarter by quarter.",
        "Average life = 1 / (1 − ω).",
        "The average is not the typical menu.",
        "The losers are a random sample of the town.",
        "New price level = ω × old level + (1 − ω) × new price.",
        "Winners jump, the price level creeps.",
        "One number, ω, describes how sticky prices are.",
    ]
    SAY = [
        "Every quarter, each café in town draws a marble from a bag. Green means: print a new menu. White means: keep the old one. Ana drew green last quarter. Rui has drawn white for two years. So, who will change first? And how long does a price live in this town?",
        "There are four marbles in the bag, and three of them are white. So the chance to keep the price is three quarters. We call it omega. The chance to change it is one minus omega: one quarter. And with very many cafés, that's also a share. Each quarter, one café in four prints a new menu. This rule is called Calvo pricing.",
        "Ana has a new menu today. Is it still there next quarter? For that, she must draw white once. The chance is zero point seven five. Two quarters from now? White twice. Zero point seven five, times zero point seven five. That's zero point five six. Three times white: zero point four two. The pattern is simple. After i quarters, it's omega to the power i.",
        "And Rui? His menu is two years old. What's the chance that he keeps it for two more quarters? He also needs white twice. So it's zero point five six. The same as Ana! The bag doesn't know the past. Nobody is ever due. So all cafés that win today see the same future. And they all print the same new price.",
        "Now a guess. The chance to change is one in four, each quarter. How long does a new menu live, on average? Count the quarter when it's printed as the first one. Pause, and think.",
        "Let's print one hundred menus. In quarter one, all hundred are in use. In quarter two, seventy five. Then fifty six, forty two, thirty two, and so on. Add up all these bars, forever, and you get four hundred. That's four hundred, for one hundred menus. Four quarters each.",
        "Here's the general rule. Call the average life D. Every menu lives one quarter for sure. Then, with chance omega, it goes on. And because the bag has no memory, it's as good as new. So D equals one, plus omega times D. Move omega D to the left. Then divide. The average life is one, over one minus omega. For our town, that's one divided by a quarter. Four.",
        "So does the typical menu live four quarters? No! After two quarters, forty four percent are already gone. After three, it's fifty eight percent. More than half. But after eight quarters, two full years, ten percent are still in use. Many short lives, and a few very long ones. The long ones pull the average up.",
        "Now the whole town. The winners all print the same new price. But the losers have many different old prices. Must we remember them all? Take four cafés, with prices three, four, four, and five. The average is four. If the cheapest one wins, the others have an average of four thirty three. If a middle one wins, it's four. If the dearest one wins, it's three sixty seven. Taken together: four again. So the losers' average is simply last quarter's price level.",
        "That gives the new price level. Omega times the old level, plus one minus omega, times the new price. Say every menu shows four euros. Then a cup costs ten percent more to make, so the winners print ten percent more: four forty. Three quarters of four is three. A quarter of four forty is one ten. Together: four ten.",
        "And then? The next quarters give four point one seven five, four point two three, and four point two seven. Every winner jumps to four forty at once. But each quarter, three quarters of the distance is still left. So the price level creeps up. And inflation in the first quarter? One café in four raised its price by ten percent, from four to four forty. A quarter of ten percent is two point five percent.",
        "So, who changes first? Nobody knows. The chance is the same for Ana and for Rui. And a price lives one over one minus omega quarters. Here, four. Now you can explain the Calvo lottery. Next: your new menu must last, and you don't know how long. Which price do you print?",
    ]

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        B = at(bag(), 0, 1.2)
        ana, rui = at(cup(WARM, 1.1), -4.6, -.7), at(cup(BLUE_, 1.1), 4.6, -.7)
        an, rn = at(T("Ana", 32, WARM), -4.6, -1.6), at(T("Rui", 32, BLUE_), 4.6, -1.6)
        am = at(marbles("g", .24), -4.6, -2.2); rm = at(marbles("w" * 8, .17, .1), 4.6, -2.2)
        al, rl = at(T("new menu last quarter", 26, SOFT), -4.6, -2.8), at(T("same menu for two years", 26, SOFT), 4.6, -2.8)
        g = at(VGroup(marble("g", .2), T("new menu", 28, OK)).arrange(RIGHT, buff=.2), 0, -.25); w = at(VGroup(marble("w", .2), T("old menu", 28)).arrange(RIGHT, buff=.2), 0, -.85)
        q1 = at(T("Who changes first?", 32, WARM), 0, -1.75); q2 = at(T("How long does a price live?", 32, WARM), 0, -3.35)
        self.play(*self.step(1), run_time=.4); self.until("marble", offset=-.2); self.play(FadeIn(B), run_time=.4); self.until("Green", offset=-.1); self.play(FadeIn(g), run_time=.2); self.point(g)
        self.until("White", offset=-.1); self.play(FadeIn(w), run_time=.2); self.point(w); self.until("Ana", offset=-.1); self.play(FadeIn(ana), FadeIn(an), FadeIn(am), FadeIn(al), run_time=.3); self.point(am)
        self.until("Rui", offset=-.1); self.play(FadeIn(rui), FadeIn(rn), FadeIn(rm), FadeIn(rl), run_time=.3); self.point(rm); self.until("who", offset=-.1); self.play(FadeIn(q1), run_time=.2); self.point(q1)
        self.until("how", offset=-.1); self.play(FadeIn(q2), run_time=.2); self.point(q2)
        self.hold()

        # ---- 2. rule ----
        self.play(*self.step(2), *self.clear_but(B), run_time=.5)
        self.play(B.animate.move_to([-4.9, .3, 0]).scale(1.25), run_time=.4)
        k1 = M("\\omega", "=", "\\tfrac34", "= 0.75", size=60); k2 = M("1-\\omega", "=", "\\tfrac14", "= 0.25", size=60); k1[0].set_color(BLUE_); k2[0].set_color(OK)
        left(k1, .9, 1.0); left(k2, .9, -.4)
        t1, t2 = left(T("keep the price", 28, BLUE_), -2.7, 1.0), left(T("change the price", 28, OK), -2.7, -.4)
        town = VGroup(*[Square(.36, color=BLUE_, fill_color=BLUE_, fill_opacity=.9, stroke_width=0) for _ in range(40)]).arrange_in_grid(2, 20, buff=.13); at(town, 0, -2.25)
        lucky = [2, 5, 11, 14, 19, 21, 28, 30, 33, 38]; tl = at(T("many cafés: 10 of 40 change", 28, OK), 0, -3.1)
        self.until("three", offset=-.1); self.point(VGroup(*[B[1][i] for i in range(3)]).copy()); self.until("keep", offset=-.1); self.play(FadeIn(t1), run_time=.15); self.until("quarters", offset=-.4); self.play(FadeIn(k1[1:]), run_time=.2); self.point(k1[2:])
        self.until("omega", offset=-.1); self.play(FadeIn(k1[0]), run_time=.15); self.point(k1[0]); self.until("change", offset=-.1); self.play(FadeIn(t2), run_time=.15); self.point(B[1][3]); self.until("minus", offset=-.2); self.play(FadeIn(k2[:1]), run_time=.2); self.point(k2[0], inputs=(k1[0],))
        self.until("one", 2, offset=-.1); self.play(FadeIn(k2[1:]), run_time=.2); self.point(k2[2:]); self.until("many", offset=-.2); self.unpoint(.1); self.play(FadeIn(town), run_time=.4)
        self.until("four", 2, offset=-.4); self.play(*[town[i].animate.set_color(OK) for i in lucky], FadeIn(tl), run_time=.4); self.point(tl); self.until("rule", offset=-.1); self.point(VGroup(k1, t1, k2, t2))
        self.hold()

        # ---- 3. survive ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        hs = [1, .75, .5625, .421875]; base = -2.2; H = 3.2; xs = [-5.2, -2.9, -.6, 1.7]
        bars = VGroup(*[Rectangle(width=1.25, height=H * h, color=BLUE_, fill_color=BLUE_, fill_opacity=.85, stroke_width=0).move_to([x, base + H * h / 2, 0]).set_z_index(-1) for x, h in zip(xs, hs)])
        vals = VGroup(*[T(s, 32).next_to(b, UP, buff=.14) for s, b in zip(["1", "0.75", "0.56", "0.42"], bars)])
        axl = VGroup(*[T(s, 26, SOFT).move_to([x, base - .3, 0]) for s, x in zip(["today", "1 quarter", "2 quarters", "3 quarters"], xs)])
        ms = [marbles("w" * i, .15, .1).move_to([xs[i], base - .75, 0]) for i in (1, 2, 3)]
        ln = Line([-6.2, base, 0], [2.7, base, 0], color=SOFT, stroke_width=2); yn = T("chance that the price is still there", 26, SOFT).move_to([-3.0, 1.85, 0])
        mul = at(M("0.75", "\\times", "0.75", "\\approx", "0.56", size=44), 4.65, .7); pw = at(M("\\omega^i", size=96, color=WARM), 4.9, -.8); pt = at(T("after i quarters", 28, SOFT), 4.9, -1.75)
        self.play(FadeIn(ln), FadeIn(bars[0]), FadeIn(vals[0]), FadeIn(axl[0]), FadeIn(yn), run_time=.3); self.until("next", offset=-.1); self.play(FadeIn(axl[1]), run_time=.15); self.point(axl[1]); self.until("white", offset=-.1); self.play(FadeIn(ms[0]), run_time=.15); self.point(ms[0])
        self.until("zero", offset=-.1); self.play(TransformFromCopy(bars[0], bars[1]), FadeIn(vals[1]), run_time=.4); self.point(vals[1], inputs=(ms[0],)); self.until("Two", offset=-.1); self.play(FadeIn(axl[2]), run_time=.15); self.point(axl[2]); self.until("White", 2, offset=-.1); self.play(FadeIn(ms[1]), run_time=.15); self.point(ms[1])
        self.until("zero", 2, offset=-.1); self.play(FadeIn(mul[0]), run_time=.15); self.point(mul[0]); self.until("times", offset=-.1); self.play(FadeIn(mul[1:3]), run_time=.15); self.point(mul[2]); self.until("zero", 4, offset=-.1)
        self.play(FadeIn(mul[3:]), TransformFromCopy(bars[1], bars[2]), FadeIn(vals[2]), run_time=.4); self.point(mul[4], inputs=(mul[0], mul[2], vals[2])); self.until("Three", offset=-.1); self.play(FadeIn(axl[3]), FadeIn(ms[2]), run_time=.2); self.point(ms[2])
        self.until("zero", 5, offset=-.1); self.play(TransformFromCopy(bars[2], bars[3]), FadeIn(vals[3]), run_time=.4); self.point(vals[3], inputs=(ms[2],)); self.until("omega", offset=-.2); self.play(FadeIn(pw), FadeIn(pt), run_time=.3); self.point(pw)
        self.hold()

        # ---- 4. memory ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        hd = VGroup(at(T("the past", 28, SOFT), -2.3, 1.6), at(T("two more quarters", 28, SOFT), 1.7, 1.6), at(T("chance", 28, SOFT), 5.3, 1.6))
        def row(name, col, past, y):
            return VGroup(at(cup(col, .85), -6.1, y), at(T(name, 32, col), -5.0, y), at(marbles(past, .16, .1), -2.3, y), at(marbles("ww", .24, .2), 1.7, y), at(M("0.75 \\times 0.75", size=38), 4.15, y), at(M("\\approx 0.56", size=44, color=WARM), 6.1, y))
        ra, rr = row("Ana", WARM, "g", .55), row("Rui", BLUE_, "w" * 8, -.85); div = DashedLine([-.35, 1.9, 0], [-.35, -1.5, 0], color=SOFT, stroke_width=3)
        no = at(T("nobody is ever due", 32, WARM), -3.3, -2.4); sm = at(T("same future, so the same new price", 32, OK), 2.9, -2.4)
        self.play(FadeIn(hd), FadeIn(div), FadeIn(rr[:3]), FadeIn(ra), run_time=.4); self.until("two", offset=-.1); self.point(rr[2]); self.until("white", offset=-.1); self.play(FadeIn(rr[3]), run_time=.2); self.point(rr[3])
        self.until("zero", offset=-.1); self.play(FadeIn(rr[4:]), run_time=.2); self.point(rr[5], inputs=(rr[4],)); self.until("Ana", offset=-.2); self.point(ra[5], inputs=(ra[4],)); self.until("bag", offset=-.1); self.unpoint(.1)
        self.play(rr[2].animate.set_opacity(.2), ra[2].animate.set_opacity(.2), run_time=.4); self.until("Nobody", offset=-.1); self.play(FadeIn(no), run_time=.2); self.point(no); self.until("future", offset=-.3); self.play(FadeIn(sm), run_time=.2); self.point(sm)
        self.hold()

        # ---- 5. pause ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        b5 = at(bag(), -3.6, .2).scale(1.2); c5 = at(M("1-\\omega = \\tfrac14", size=64, color=OK), 1.9, .75); q5 = at(T("average life of a new menu = ?", 38, WARM), 1.9, -.6); n5 = at(T("the first quarter counts", 28, SOFT), 1.9, -1.4)
        self.play(FadeIn(b5), run_time=.3); self.until("chance", offset=-.1); self.play(FadeIn(c5), run_time=.2); self.point(c5, inputs=(b5[1][3],)); self.until("long", offset=-.1); self.play(FadeIn(q5), run_time=.2); self.point(q5)
        self.until("Count", offset=-.1); self.play(FadeIn(n5), run_time=.2); self.point(n5); self.until("Pause", offset=-.1); self.unpoint(.1)
        self.hold(-.3); self.countdown(3, RIGHT * 1.9 + DOWN * 2.6)

        # ---- 6. count ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        n = 14; W = .72; hh = [.75 ** i for i in range(n)]; x0 = -6.0; base = -2.35; H = 3.4
        bs = VGroup(*[Rectangle(width=.56, height=H * h, color=BLUE_, fill_color=BLUE_, fill_opacity=.85, stroke_width=0).move_to([x0 + i * W, base + H * h / 2, 0]).set_z_index(-1) for i, h in enumerate(hh)])
        lab = VGroup(*[T(s, 26).next_to(b, UP, buff=.1) for s, b in zip(["100", "75", "56", "42", "32"], bs)]); ql = VGroup(*[T(str(i + 1), 24, SOFT).move_to([x0 + i * W, base - .28, 0]) for i in range(n)]); qn = T("quarter", 24, SOFT).move_to([x0 + 6.5 * W, base - .68, 0])
        yl = left(T("menus in use, of 100 printed", 26, SOFT), -5.0, 1.65); l6 = Line([-6.4, base, 0], [3.8, base, 0], color=SOFT, stroke_width=2)
        s6 = at(M("100 + 75 + 56 + 42 + \\dots", size=42), 2.1, .75); s6b = at(M("= 400", size=60, color=WARM), 5.8, .75); d6 = at(M("\\frac{400}{100}", "=", "4", size=64), 5.5, -1.0); d6[2].set_color(WARM); d6t = at(T("quarters each", 28, WARM), 5.5, -2.0)
        self.play(FadeIn(yl), FadeIn(l6), FadeIn(ql), FadeIn(qn), run_time=.3); self.until("all", offset=-.1); self.play(GrowFromEdge(bs[0], DOWN), FadeIn(lab[0]), run_time=.3); self.point(lab[0])
        for i, (wd, o) in enumerate([("seventy", 1), ("fifty", 1), ("forty", 1), ("thirty", 1)], 1): self.until(wd, o, offset=-.1); self.play(GrowFromEdge(bs[i], DOWN), FadeIn(lab[i]), run_time=.25); self.point(lab[i], run_time=.2)
        self.until("so", offset=-.1); self.unpoint(.1); self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bs[5:]], lag_ratio=.1), run_time=.8); self.until("Add", offset=-.1); self.play(FadeIn(s6), run_time=.3); self.point(s6)
        self.until("four", offset=-.1); self.play(FadeIn(s6b), run_time=.2); self.point(s6b, inputs=(s6,)); self.until("one", 3, offset=-.4); self.play(FadeIn(d6[0]), run_time=.2); self.point(d6[0]); self.until("Four", 3, offset=-.1); self.play(FadeIn(d6[1:]), FadeIn(d6t), run_time=.2); self.point(d6[2], inputs=(d6[0],))
        self.hold()

        # ---- 7. formula ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        dn = at(T("D: average life of a menu", 28, SOFT), 0, 1.75)
        e1 = at(M("D", "=", "1", "+", "\\omega", "D", size=68), 0, .85); e2 = at(M("D", "-", "\\omega", "D", "=", "1", size=68), 0, -.35); e3 = at(M("D", "=", "\\frac{1}{1-\\omega}", size=68), -2.6, -2.1); e4 = at(M("=", "\\frac{1}{1/4}", "=", "4", size=68), 1.7, -2.1)
        e1[4].set_color(BLUE_); e2[2].set_color(BLUE_); e3[2].set_color(WARM); e4[3].set_color(WARM); tw = at(T("our town", 26, SOFT), 1.7, -3.2)
        n1 = at(T("one quarter for sure", 26, SOFT), -4.7, .85); n2 = at(VGroup(T("chance to go on,", 26, SOFT), T("as good as new", 26, SOFT)).arrange(DOWN, buff=.12), 4.4, .85)
        self.until("D", offset=-.2); self.play(FadeIn(dn), run_time=.2); self.point(dn); self.until("one", offset=-.1); self.play(FadeIn(n1), run_time=.2); self.point(n1); self.until("chance", offset=-.1); self.play(FadeIn(n2), run_time=.2); self.point(n2)
        self.until("equals", offset=-.3); self.play(FadeIn(e1[:2]), run_time=.2); self.point(e1[0]); self.until("one", 2, offset=-.1); self.play(FadeIn(e1[2]), run_time=.15); self.point(e1[2], inputs=(n1,)); self.until("omega", 2, offset=-.2); self.play(FadeIn(e1[3:]), run_time=.2); self.point(e1[4:], inputs=(n2,))
        self.until("Move", offset=-.1); self.unpoint(.1); self.play(TransformMatchingTex(e1.copy(), e2), run_time=.8); self.point(e2[1:4]); self.until("divide", offset=-.2); self.unpoint(.1); self.play(TransformMatchingShapes(e2.copy(), e3), run_time=.8); self.add(e2, e3); self.until("average", 2, offset=-.1); self.point(e3)
        self.until("town", offset=-.1); self.play(FadeIn(tw), run_time=.15); self.until("one", 5, offset=-.1); self.play(FadeIn(e4[:2]), run_time=.2); self.point(e4[1]); self.until("Four", offset=-.1); self.play(FadeIn(e4[2:]), run_time=.2); self.point(e4[3], inputs=(e4[1],))
        self.hold()

        # ---- 8. typical ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        qx = at(VGroup(T("average: 4 quarters", 30, WARM), T("typical: 4 quarters?", 30, BAD)).arrange(RIGHT, buff=1.0), 0, 1.75); base = -2.45; H = 3.3; x0 = -6.0; W = .86
        def two(i): h = .75 ** i; return VGroup(Rectangle(width=.62, height=H * h, color=BLUE_, fill_color=BLUE_, fill_opacity=.85, stroke_width=0).move_to([x0 + i * W, base + H * h / 2, 0]), Rectangle(width=.62, height=max(.001, H * (1 - h)), color=SOFT, fill_color=SOFT, fill_opacity=.22, stroke_width=0).move_to([x0 + i * W, base + H * h + H * (1 - h) / 2, 0])).set_z_index(-1)
        st = VGroup(*[two(i) for i in range(9)]); sl = VGroup(*[T(str(i), 24, SOFT).move_to([x0 + i * W, base - .28, 0]) for i in range(9)]); sn = T("after … quarters", 24, SOFT).move_to([x0 + 4 * W, base - .68, 0])
        t8 = Table([["\\text{after}", "\\text{gone}", "\\text{in use}"], ["2", "44\\%", "56\\%"], ["3", "58\\%", "42\\%"], ["8", "90\\%", "10\\%"]], widths=[1.3, 1.6, 1.6], row_h=.85, size=48, head_size=38); at(t8, 4.4, -.6); K = t8.cells
        for r in (1, 2, 3): t8.row(r).set_opacity(0)
        self.play(FadeIn(qx[0]), FadeIn(st), FadeIn(sl), FadeIn(sn), run_time=.4); self.until("typical", offset=-.1); self.play(FadeIn(qx[1]), run_time=.2); self.point(qx[1]); cr = Cross(qx[1], stroke_color=BAD, stroke_width=5)
        self.until("No", offset=-.1); self.unpoint(.1); self.play(Create(cr), run_time=.3); self.play(*[FadeIn(m) for m in K[0]], FadeIn(t8.rule), run_time=.2); self.add(t8)
        self.until("two", offset=-.1); self.play(*sh(K[1][0]), run_time=.15); self.until("forty", offset=-.1); self.play(*sh(*K[1][1:]), run_time=.15); self.point(K[1][1], inputs=(st[2][1],)); self.until("three", offset=-.1); self.play(*sh(K[2][0]), run_time=.15)
        self.until("fifty", offset=-.1); self.play(*sh(*K[2][1:]), run_time=.15); self.point(K[2][1], inputs=(st[3][1],)); self.until("eight", 2, offset=-.1); self.play(*sh(K[3][0]), run_time=.15); self.point(K[3][0]); self.until("ten", offset=-.1); self.play(*sh(*K[3][1:]), run_time=.15); self.point(K[3][2], inputs=(st[8][0],))
        self.until("long", 2, offset=-.1); self.point(st[8], inputs=(qx[0],))
        self.hold()

        # ---- 9. sample ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        ps = ["3", "4", "4", "5"]; C = VGroup(*[VGroup(cup(BLUE_, .85), T("€" + p, 32)).arrange(DOWN, buff=.18) for p in ps]).arrange(RIGHT, buff=.85); at(C, -3.7, .55); av = at(VGroup(T("average", 28, SOFT), T("€4", 34, WARM)).arrange(RIGHT, buff=.25), -3.7, -.75)
        wn = at(T("winners: one new price", 34, OK), -3.4, .3); ls = at(T("losers: many old prices", 34, BLUE_), 3.4, .3)
        t9 = Table([["\\text{winner}", "\\text{the others}", "\\text{average}"], ["3", "4,\\ 4,\\ 5", "13/3 = 4.33"], ["4", "3,\\ 4,\\ 5", "12/3 = 4"], ["4", "3,\\ 4,\\ 5", "12/3 = 4"], ["5", "3,\\ 4,\\ 4", "11/3 = 3.67"]], widths=[1.5, 2.1, 2.8], row_h=.72, size=44, head_size=36); at(t9, 3.6, -.45); K = t9.cells
        for r in range(1, 5): t9.row(r).set_opacity(0)
        tg = VGroup(T("average of the four:", 28, SOFT), T("4", 36, WARM)).arrange(RIGHT, buff=.25); at(tg, 3.6, -2.55); fin = at(VGroup(T("losers' average", 32, BLUE_), M("=", "P_{t-1}", size=50, color=WARM), T("last quarter's price level", 28, SOFT)).arrange(RIGHT, buff=.3), 0, -3.3)
        self.until("winners", offset=-.1); self.play(FadeIn(wn), run_time=.2); self.point(wn); self.until("losers", offset=-.1); self.play(FadeIn(ls), run_time=.2); self.point(ls); self.until("Take", offset=-.1); self.unpoint(.1); self.play(FadeOut(wn), FadeOut(ls), FadeIn(C), run_time=.4)
        self.until("average", offset=-.1); self.play(FadeIn(av), run_time=.2); self.point(av[1], inputs=[c[1] for c in C]); self.until("cheapest", offset=-.2); self.play(*[FadeIn(m) for m in K[0]], FadeIn(t9.rule), run_time=.2); self.add(t9)
        self.play(*sh(*K[1][:2]), run_time=.15); self.point(C[0]); self.until("four", 5, offset=-.1); self.play(*sh(K[1][2]), run_time=.15); self.point(K[1][2], inputs=(K[1][1],)); self.until("middle", offset=-.2); self.play(*sh(*K[2][:2], *K[3][:2]), run_time=.15); self.point(C[1:3]); self.until("four", 6, offset=-.1); self.play(*sh(K[2][2], K[3][2]), run_time=.15); self.point(VGroup(K[2][2], K[3][2]), inputs=(K[2][1], K[3][1]))
        self.until("dearest", offset=-.2); self.play(*sh(*K[4][:2]), run_time=.15); self.point(C[3]); self.until("three", 3, offset=-.1); self.play(*sh(K[4][2]), run_time=.15); self.point(K[4][2], inputs=(K[4][1],)); self.until("four", 7, offset=-.2); self.play(FadeIn(tg), run_time=.2); self.point(tg[1], inputs=(t9.column(2, [1, 2, 3, 4]),))
        self.until("So", offset=-.1); self.play(FadeIn(fin), run_time=.3); self.point(fin)
        self.hold()

        # ---- 10. level ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        f1 = at(M("P_t", "=", "\\omega", "P_{t-1}", "+", "(1-\\omega)", "p^*_t", size=70), 0, 1.2); f1[2].set_color(BLUE_); f1[3].set_color(BLUE_); f1[5].set_color(OK); f1[6].set_color(OK)
        la = at(T("those who keep: the old level", 26, BLUE_), -2.0, .35); lb = at(T("the new price", 26, OK), 3.2, .35)
        f2 = at(M("P_1", "=", "0.75", "\\times", "4", "+", "0.25", "\\times", "4.40", size=60), 0, -.75); f3 = at(M("P_1", "=", "3", "+", "1.10", "=", "4.10", size=60), 0, -1.95); f3[6].set_color(WARM)
        for a in (2, 3, 4): f2[a].set_color(BLUE_)
        for a in (6, 7, 8): f2[a].set_color(OK)
        f3[2].set_color(BLUE_); f3[4].set_color(OK); nn = at(VGroup(T("old menus: €4", 28, SOFT), T("new menus, 10% dearer: €4.40", 28, SOFT)).arrange(RIGHT, buff=.7), 0, -3.05)
        self.until("Omega", offset=-.1); self.play(FadeIn(f1[:4]), FadeIn(la), run_time=.2); self.point(f1[2:4]); self.until("plus", offset=-.1); self.play(FadeIn(f1[4:]), FadeIn(lb), run_time=.2); self.point(f1[5:]); self.until("Say", offset=-.1); self.unpoint(.1); self.play(FadeIn(nn[0]), run_time=.2); self.until("four", offset=-.1); self.point(nn[0])
        self.until("winners", offset=-.1); self.play(FadeIn(nn[1]), run_time=.2); self.point(nn[1]); self.until("Three", offset=-.1); self.play(FadeIn(f2[:5]), run_time=.2); self.point(f2[2:5]);
        self.until("three", 2, offset=-.1); self.play(FadeIn(f3[:3]), run_time=.2); self.point(f3[2], inputs=(f2[2], f2[4])); self.until("quarter", offset=-.2); self.play(FadeIn(f2[5:]), run_time=.2); self.point(f2[6:]); self.until("ten", 3, offset=-.4); self.play(FadeIn(f3[3:5]), run_time=.2); self.point(f3[4], inputs=(f2[6], f2[8]))
        self.until("Together", offset=-.1); self.play(FadeIn(f3[5:]), run_time=.2); self.point(f3[6], inputs=(f3[2], f3[4]))
        self.hold()

        # ---- 11. path ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        P = [4 + .4 * (1 - .75 ** t) for t in range(9)]; ax = Axes(x_range=[0, 8, 1], y_range=[3.95, 4.45, .1], x_length=7.0, y_length=3.7, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -2.6, -.55)
        xl = VGroup(*[T(str(t), 24, SOFT).next_to(ax.c2p(t, 3.95), DOWN, buff=.16) for t in range(9)]); xn = T("quarter", 24, SOFT).next_to(xl, DOWN, buff=.12); yl = VGroup(*[T(s, 24, SOFT).next_to(ax.c2p(0, v), LEFT, buff=.15) for s, v in (("4.00", 4), ("4.40", 4.4))])
        tp = DashedLine(ax.c2p(0, 4.4), ax.c2p(8, 4.4), color=OK, stroke_width=3); tn = T("new menus: €4.40", 26, OK).next_to(ax.c2p(5.9, 4.4), UP, buff=.12)
        dots = VGroup(*[Dot(ax.c2p(t, p), radius=.1, color=WARM) for t, p in enumerate(P)]); segs = VGroup(*[Line(ax.c2p(t, P[t]), ax.c2p(t + 1, P[t + 1]), color=WARM, stroke_width=5) for t in range(8)])
        t11 = Table([["\\text{quarter}", "P", "\\text{still to go}"], ["1", "4.10", "0.30"], ["2", "4.175", "0.225"], ["3", "4.23", "0.17"], ["4", "4.27", "0.13"]], widths=[1.5, 1.4, 1.9], row_h=.64, size=42, head_size=34); at(t11, 4.35, .55); K = t11.cells
        for r in (2, 3, 4): t11.row(r).set_opacity(0)
        inf = at(M("\\tfrac14", "\\times", "10\\%", "=", "2.5\\%", size=54), 4.35, -2.3); inf[4].set_color(WARM); il = at(T("inflation in quarter 1", 26, SOFT), 4.35, -1.6); up = at(T("€4 → €4.40 is +10%", 26, OK), 4.35, -3.1)
        self.play(FadeIn(ax), FadeIn(xl), FadeIn(xn), FadeIn(yl), FadeIn(dots[:2]), Create(segs[0]), *[FadeIn(m) for m in K[0] + K[1]], FadeIn(t11.rule), run_time=.5); self.add(t11)
        for r, wd, o in ((2, "one", 1), (3, "three", 1), (4, "seven", 2)): self.until(wd, o, offset=-.9); self.play(*sh(*K[r]), Create(segs[r - 1]), FadeIn(dots[r]), run_time=.25); self.point(K[r][1], inputs=(dots[r],))
        self.until("jumps", offset=-.1); self.play(Create(tp), FadeIn(tn), run_time=.4); self.point(tn); self.until("quarters", 2, offset=-.4); self.point(t11.column(2, [1, 2, 3, 4])); self.until("creeps", offset=-.2); self.unpoint(.1); self.play(LaggedStart(*[AnimationGroup(Create(segs[i]), FadeIn(dots[i + 1])) for i in range(4, 8)], lag_ratio=.4), run_time=.9)
        self.until("inflation", offset=-.1); self.play(FadeIn(il), run_time=.2); self.point(il); self.until("four", 5, offset=-.4); self.play(FadeIn(inf[0]), run_time=.15); self.point(inf[0]); self.until("ten", offset=-.1); self.play(FadeIn(inf[1:3]), run_time=.15); self.point(inf[2]); self.until("from", offset=-.1); self.play(FadeIn(up), run_time=.2); self.point(up); self.until("two", 3, offset=-.1); self.play(FadeIn(inf[3:]), run_time=.2); self.point(inf[4], inputs=(inf[0], inf[2]))
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        a12 = VGroup(cup(WARM, .9), T("Ana", 30, WARM), M("\\tfrac14", size=56, color=OK)).arrange(RIGHT, buff=.35); r12 = VGroup(cup(BLUE_, .9), T("Rui", 30, BLUE_), M("\\tfrac14", size=56, color=OK)).arrange(RIGHT, buff=.35); at(a12, -3.4, 1.15); at(r12, 3.4, 1.15)
        z = at(M("\\text{average life}", "=", "\\frac{1}{1-\\omega}", "=", "4", size=66), 0, -.5); z[2].set_color(WARM); z[4].set_color(WARM); fi = at(T("Now you can explain the Calvo lottery.", 32), 0, -2.0); nx = at(T("Next: which price do you print, if it must last for an unknown time?", 28, SOFT), 0, -2.9)
        self.play(FadeIn(a12[:2]), FadeIn(r12[:2]), run_time=.3); self.until("same", offset=-.2); self.play(FadeIn(a12[2]), FadeIn(r12[2]), run_time=.2); self.until("Ana", offset=-.1); self.point(a12[2]); self.until("Rui", offset=-.1); self.point(r12[2])
        self.until("lives", offset=-.1); self.play(FadeIn(z[:3]), run_time=.2); self.point(z[2]); self.until("four", offset=-.1); self.play(FadeIn(z[3:]), run_time=.2); self.point(z[4], inputs=(z[2],)); self.until("Now", offset=-.1); self.play(FadeIn(fi), run_time=.2); self.point(fi)
        self.until("Next", offset=-.1); self.play(FadeIn(nx), run_time=.2); self.point(nx)
        self.hold(.8)
