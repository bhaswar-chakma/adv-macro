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


class Reset(Lesson):
    """C2 (note §3; lab lesson 2 Watch screen; lecture 2.2 clip 2). θ 2, markup 2; cost 2 now, 3 from next quarter on; wishes 4, 6; cups 640/p².
    Two quarters: 80 + 40, 77 + 51, 71 + 53. Lottery ω 0.75: 11/4 = 2.75, p 5.50 (expected profit 233, against 200 at 4). Dear today only: 4.50. Inflation 1%: 3% ahead. Rise in two quarters: 5.125."""
    TITLE = "The price that must last"
    REF = "2.2 c2"
    STEPS = [
        "Puzzle: one price, for nobody knows how long.",
        "Easier first: the menu lasts exactly two quarters.",
        "New price = markup × average cost.",
        "With the lottery: count a quarter only if the menu is still there.",
        "Pause: which price is best now?",
        "Average cost, weighted by the chances.",
        "The same thing: an average of wishes.",
        "A short shock hardly moves a price that must last.",
        "Slide 9 says the same for any firm.",
        "When all prices rise, winners print ahead.",
        "The whole future, in two terms.",
        "Sticky prices make firms look ahead.",
    ]
    SAY = [
        "Ana draws the green marble. She may print a new menu. Today, a cup costs her two euros to make. But from next quarter on, it will cost three. If she could change the price every quarter, she'd take four euros now, and six euros later. But she prints one number, and nobody knows how long it must last. Which price should it be?",
        "Let's start with an easier case. The menu lasts exactly two quarters. At a price of four, she earns eighty now, and forty next quarter. Together, that's one hundred twenty. At six, it's seventy one, and fifty three. One hundred twenty four. And at five? Seventy seven, and fifty one. One hundred twenty eight. Five wins, although it's not the best price in either quarter.",
        "Why five? Take the two costs, two and three. Their average is two fifty. And Ana's markup is two, as in topic two point one. Two, times two fifty, is five. So here's the rule. The new price is the markup, times the average cost.",
        "Now the real case, with the lottery. Today, the menu is in use for sure. Next quarter, it's still there with a chance of zero point seven five. Then zero point five six. Then zero point four two, and so on. And if it's gone? Then Ana has another menu, and today's number doesn't matter anymore. So each quarter counts only with its chance.",
        "Here's a tempting answer. Print four: it's right for today. But look at the chances. Today counts one. All later quarters together count three. So, which price is best? Pause, and think.",
        "Let's compute the average cost. Once, a cup costs two. Three times, it costs three. Two plus nine is eleven. Divide by four quarters, and the average cost is two seventy five. Times the markup of two: five fifty. And the tempting answer, four? Eighty today, plus three times forty later. That's two hundred. With five fifty, it's seventy four, plus three times fifty three. Two hundred thirty three.",
        "You can also look at it like this. Today's wish is four euros. The wish of every later quarter is six. Now remember the chances. In total, they add up to four. Today is one of the four, so its weight is one fourth. The other three fourths belong to the future. One fourth of four is one. Three fourths of six is four fifty. Together: five fifty. So the new price is an average of wishes, now and later.",
        "Now turn the story around. A cup is dear today only. The wish is six today, and four in every later quarter. What does Ana print? One fourth of six is one fifty. Three fourths of four is three. Together: four fifty. Her wish jumped by two euros, but her price moves by only fifty cents. The high cost will soon be gone. The menu will not.",
        "On slide nine, you'll find the same idea, for any firm. Omega to the power i is the chance that the price is still there. Delta makes later money worth a bit less. In the bracket, there's revenue, minus cost. And now look at the time index. The price level and the cost move on, with t plus i. But the firm's own price has only a t. That's a sticky price, in one symbol.",
        "What if all prices rise, by one percent every quarter? Then Ana's wish climbs as well. A menu that's right today will be too cheap later on. How far should she print ahead? A menu lives four quarters on average. One of them is today, so three lie ahead. Three quarters, at one percent each. She prints about three percent above today's wish.",
        "One last trick. Suppose the cost goes up only in two quarters. Next quarter, a winner prints five fifty. We've just seen why. So what does Ana print today? One fourth of today's wish, four. Plus three fourths of next quarter's new price, five fifty. That's five point one two five. You need only two terms: today's wish, and the price of the next winners. They hold the whole future.",
        "So, which price does Ana print? Not four, and not six. Five fifty: the markup, times the average cost, now and later. Now you know what a winner does. When prices are sticky, firms must look ahead. Next: we put the winners back into the price level. And out comes the New Keynesian Phillips curve.",
    ]

    def wishes(self, today, later, n=9, x0=-6.0, dx=.82, base=-2.35, u=.62):
        """Bars: the wish of each quarter; the brightness follows the weight."""
        v = [today] + [later] * (n - 1)
        b = VGroup(*[Rectangle(width=.6, height=u * h, color=BLUE_, fill_color=WARM if i == 0 else BLUE_, fill_opacity=.25 + .7 * .75 ** i, stroke_width=0).move_to([x0 + i * dx, base + u * h / 2, 0]).set_z_index(-1) for i, h in enumerate(v)])
        lab = VGroup(*[T(f"€{h}", 26, "#0d0e12" if i == 0 else INK).move_to(r.get_top() + DOWN * .66) for i, (h, r) in enumerate(zip(v, b))])
        ax = VGroup(Line([x0 - .45, base, 0], [x0 + (n - 1) * dx + .45, base, 0], color=SOFT, stroke_width=2), T("today", 24, WARM).move_to([x0, base - .3, 0]), T("later quarters", 24, BLUE_).move_to([x0 + (n / 2) * dx, base - .3, 0]))
        return b, lab, ax

    def construct(self):
        self.begin()
        # ---- 1. puzzle ----
        an = at(cup(WARM, 1.2), -5.4, .9); nm = at(T("Ana", 32, WARM), -5.4, -.1); gm = at(marbles("g", .24), -5.4, -.7)
        tb = Table([["", "\\text{today}", "\\text{later}"], ["\\text{cost of a cup}", "2", "3"], ["\\text{best price}", "4", "6"]], widths=[3.4, 1.8, 1.8], row_h=1.0, size=52, head_size=40); at(tb, 1.4, .55); K = tb.cells
        for r in (1, 2): tb.row(r).set_opacity(0)
        q = at(VGroup(T("one menu, one price:", 34), T("€ ?", 46, WARM)).arrange(RIGHT, buff=.35), 1.4, -1.75); nk = at(T("How long must it last? Nobody knows.", 30, SOFT), 1.4, -2.75)
        self.play(*self.step(1), FadeIn(an), FadeIn(nm), run_time=.4); self.until("green", offset=-.1); self.play(FadeIn(gm), run_time=.2); self.point(gm); self.until("Today", offset=-.1); self.unpoint(.1); self.play(FadeIn(tb.rule), *[FadeIn(m) for m in K[0]], run_time=.2); self.add(tb)
        self.until("two", offset=-.2); self.play(*sh(K[1][0], K[1][1]), run_time=.15); self.point(K[1][1]); self.until("three", offset=-.1); self.play(*sh(K[1][2]), run_time=.15); self.point(K[1][2])
        self.until("four", offset=-.1); self.play(*sh(K[2][0], K[2][1]), run_time=.15); self.point(K[2][1], inputs=(K[1][1],)); self.until("six", offset=-.1); self.play(*sh(K[2][2]), run_time=.15); self.point(K[2][2], inputs=(K[1][2],))
        self.until("one", offset=-.1); self.play(FadeIn(q), run_time=.2); self.point(q[0]); self.until("nobody", offset=-.1); self.play(FadeIn(nk), run_time=.2); self.point(nk); self.until("Which", offset=-.1); self.point(q[1])
        self.hold()

        # ---- 2. two quarters ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        t2 = Table([["\\text{price}", "\\text{now}", "\\text{next}", "\\text{together}"], ["4", "80", "40", "120"], ["6", "71", "53", "124"], ["5", "77", "51", "128"]], widths=[1.8, 1.9, 1.9, 2.4], row_h=.95, size=54, head_size=40); at(t2, 0, .1); K = t2.cells
        for r in (1, 2, 3): t2.row(r).set_opacity(0)
        n2 = at(T("profit in euros: (price − cost) × cups, cost 2 now and 3 next quarter", 26, SOFT), 0, -2.55)
        self.until("two", offset=-.2); self.play(FadeIn(t2.rule), *[FadeIn(m) for m in K[0]], FadeIn(n2), run_time=.3); self.add(t2)
        for r, p, a, b, c, oc in ((1, ("four", 1), ("eighty", 1), ("forty", 1), ("one", 1), 0), (2, ("six", 1), ("seventy", 1), ("fifty", 1), ("one", 3), 0), (3, ("five", 1), ("Seventy", 2), ("fifty", 2), ("One", 5), 0)):
            self.until(*p, offset=-.1); self.play(*sh(K[r][0]), run_time=.12); self.point(K[r][0], run_time=.2); self.until(*a, offset=-.1); self.play(*sh(K[r][1]), run_time=.12); self.point(K[r][1], run_time=.2)
            self.until(*b, offset=-.1); self.play(*sh(K[r][2]), run_time=.12); self.point(K[r][2], run_time=.2); self.until(*c, offset=-.1); self.play(*sh(K[r][3]), run_time=.12); self.point(K[r][3], inputs=(K[r][1], K[r][2]), run_time=.2)
        self.until("Five", 2, offset=-.1); self.play(t2.row(3).animate.set_color(OK), run_time=.2); self.point(t2.row(3)); self.until("either", offset=-.2); self.point(VGroup(K[1][1]), inputs=(K[2][2],))
        self.hold()

        # ---- 3. rule ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        c3 = at(M("\\frac{2+3}{2}", "=", "2.50", size=68), -3.4, .85); c3t = at(T("average cost", 30, BLUE_), -3.4, -.3); c3[2].set_color(BLUE_)
        m3 = at(M("\\mu", "=", "2", size=68), 3.4, .85); m3[2].set_color(OK); m3t = at(T("markup (topic 2.1)", 30, OK), 3.4, -.3)
        e3 = at(M("2", "\\times", "2.50", "=", "5", size=72), 0, -1.35); e3[0].set_color(OK); e3[2].set_color(BLUE_); e3[4].set_color(WARM); r3 = at(VGroup(T("new price  =", 36), T("markup", 36, OK), T("×", 36), T("average cost", 36, BLUE_)).arrange(RIGHT, buff=.25), 0, -2.75)
        self.until("two", 2, offset=-.1); self.play(FadeIn(c3[0]), run_time=.2); self.point(c3[0]); self.until("average", offset=-.1); self.play(FadeIn(c3t), FadeIn(c3[1:]), run_time=.2); self.point(c3[2], inputs=(c3[0],)); self.until("markup", offset=-.1); self.play(FadeIn(m3), FadeIn(m3t), run_time=.2); self.point(m3[2])
        self.until("times", offset=-.4); self.play(TransformFromCopy(m3[2], e3[0]), FadeIn(e3[1]), TransformFromCopy(c3[2], e3[2]), run_time=.4); self.until("five", 2, offset=-.1); self.play(FadeIn(e3[3:]), run_time=.2); self.point(e3[4], inputs=(e3[0], e3[2])); self.until("rule", offset=-.1); self.play(FadeIn(r3), run_time=.2); self.point(r3)
        self.hold()

        # ---- 4. chances ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        x0, dx, base, H = -5.6, 1.35, -2.0, 3.0; hs = [.75 ** i for i in range(9)]
        bs = VGroup(*[Rectangle(width=.95, height=H * h, color=BLUE_, fill_color=WARM if i == 0 else BLUE_, fill_opacity=.85, stroke_width=0).move_to([x0 + i * dx, base + H * h / 2, 0]).set_z_index(-1) for i, h in enumerate(hs)])
        vl = VGroup(*[T(s, 30).next_to(b, UP, buff=.12) for s, b in zip(["1", "0.75", "0.56", "0.42"], bs)]); ln = Line([x0 - .7, base, 0], [x0 + 8 * dx + .7, base, 0], color=SOFT, stroke_width=2)
        cl = VGroup(*[T("€2" if i == 0 else "€3", 28, WARM if i == 0 else BLUE_).move_to([x0 + i * dx, base - .35, 0]) for i in range(9)]); ct = T("cost of a cup, today and in the next quarters", 26, SOFT).move_to([0, base - .85, 0]); yt = T("chance that today's menu is still in use", 28, SOFT).move_to([1.9, 1.55, 0]); gone = at(T("another menu: today's price does not matter", 28, SOFT), 1.9, .75)
        self.play(FadeIn(ln), FadeIn(yt), run_time=.2); self.until("Today", offset=-.1); self.play(GrowFromEdge(bs[0], DOWN), FadeIn(vl[0]), FadeIn(cl[0]), FadeIn(ct), run_time=.3); self.point(vl[0])
        for i, o in ((1, 1), (2, 2), (3, 3)): self.until("zero", o, offset=-.1); self.play(GrowFromEdge(bs[i], DOWN), FadeIn(vl[i]), FadeIn(cl[i]), run_time=.3); self.point(vl[i], run_time=.25)
        self.until("so", offset=-.1); self.unpoint(.1); self.play(LaggedStart(*[AnimationGroup(GrowFromEdge(bs[i], DOWN), FadeIn(cl[i])) for i in range(4, 9)], lag_ratio=.12), run_time=.7); self.until("another", offset=-.2); self.play(FadeIn(gone), run_time=.2); self.point(gone); self.until("counts", offset=-.2); self.play(FadeOut(gone), run_time=.1); self.point(vl[0], inputs=vl[1:])
        self.hold()

        # ---- 5. pause ----
        keep = VGroup(bs, vl, ln, cl, ct); self.add(keep)
        self.play(*self.step(5), *self.clear_but(keep), run_time=.5)
        w5 = at(T("€4: right for today?", 34, BAD), 2.4, 1.45); s1 = at(T("counts 1", 30, WARM), -3.85, 1.45); br = Brace(VGroup(*[bs[i] for i in range(1, 9)]), UP, color=BLUE_, buff=.55); s3 = T("together 0.75 + 0.56 + … = 3", 30, BLUE_).next_to(br, UP, buff=.12)
        self.until("four", offset=-.1); self.play(FadeIn(w5), run_time=.2); self.point(w5); self.until("Today", 2, offset=-.1); self.unpoint(.1); self.play(FadeOut(w5), FadeIn(s1), run_time=.2); self.point(vl[0], inputs=(s1,)); self.until("later", offset=-.1); self.unpoint(.1); self.play(FadeIn(br), FadeIn(s3), run_time=.3); self.until("three", offset=-.1); self.point(s3[-1])
        self.until("which", offset=-.1); self.unpoint(.1); self.hold(-.3); self.countdown(3, [5.9, -.1, 0])

        # ---- 6. average cost ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        a6 = at(M("1\\times 2", "+", "3\\times 3", "=", "11", size=64), -3.6, 1.05); a6[0].set_color(WARM); a6[2].set_color(BLUE_); b6 = at(M("\\frac{11}{4}", "=", "2.75", size=64), -4.6, -.45); b6[2].set_color(BLUE_); bt = at(T("average cost", 28, BLUE_), -1.6, -.45); at6 = at(VGroup(T("today", 26, WARM), T("later", 26, BLUE_)).arrange(RIGHT, buff=1.3), -3.6, 1.7)
        at6[0].set_x(a6[0].get_x()); at6[1].set_x(a6[2].get_x())
        c6 = at(M("2", "\\times", "2.75", "=", "5.50", size=68), -3.6, -1.95); c6[0].set_color(OK); c6[2].set_color(BLUE_); c6[4].set_color(WARM); ctt = at(T("markup × average cost", 28, SOFT), -3.6, -2.75)
        t6 = Table([["\\text{price}", "\\text{today}", "\\text{later}", "\\text{sum}"], ["4", "80", "3\\times 40", "200"], ["5.50", "74", "3\\times 53", "233"]], widths=[1.4, 1.3, 1.9, 1.3], row_h=.95, size=48, head_size=36); at(t6, 3.55, -.35); n6 = at(T("expected profit: later quarters count 3", 26, SOFT), 3.55, -2.25); K = t6.cells
        for r in (1, 2): t6.row(r).set_opacity(0)
        self.until("two", offset=-.4); self.play(FadeIn(a6[0]), FadeIn(at6[0]), run_time=.2); self.point(a6[0]); self.until("Three", offset=-.1); self.play(FadeIn(a6[1:3]), FadeIn(at6[1]), run_time=.2); self.point(a6[2]); self.until("eleven", offset=-.1); self.play(FadeIn(a6[3:]), run_time=.2); self.point(a6[4], inputs=(a6[0], a6[2]))
        self.until("Divide", offset=-.1); self.play(TransformFromCopy(a6[4], b6[0]), run_time=.4); self.until("average", 2, offset=-.1); self.play(FadeIn(b6[1:]), FadeIn(bt), run_time=.2); self.point(b6[2], inputs=(b6[0],)); self.until("markup", offset=-.2); self.play(FadeIn(c6[:3]), FadeIn(ctt), run_time=.2); self.until("five", 2, offset=-.1); self.play(FadeIn(c6[3:]), run_time=.2); self.point(c6[4], inputs=(c6[0], c6[2]))
        self.until("tempting", offset=-.1); self.play(FadeIn(t6.rule), FadeIn(n6), *[FadeIn(m) for m in K[0]], run_time=.2); self.add(t6); self.play(*sh(K[1][0]), run_time=.1); self.point(K[1][0])
        for r, a, b, c in ((1, ("Eighty", 1), ("forty", 1), ("hundred", 1)), (2, ("seventy", 2), ("fifty", 3), ("hundred", 2))):
            if r == 2: self.until("five", 3, offset=-.1); self.play(*sh(K[2][0]), run_time=.12); self.point(K[2][0], run_time=.2)
            self.until(*a, offset=-.1); self.play(*sh(K[r][1]), run_time=.12); self.point(K[r][1], run_time=.2); self.until(*b, offset=-.4); self.play(*sh(K[r][2]), run_time=.12); self.point(K[r][2], run_time=.2)
            self.until(*c, offset=-.2); self.play(*sh(K[r][3]), run_time=.12); self.point(K[r][3], inputs=(K[r][1], K[r][2]), run_time=.2)
        self.hold()

        # ---- 7. wishes / 8. short shock ----
        def avg(today, later, a, b, s):
            B, L, A = self.wishes(today, later); yy = T("wish of each quarter", 26, SOFT).move_to([-4.6, 1.95, 0])
            p1 = at(M("\\tfrac14", "\\times", str(today), "=", a, size=58), 4.3, 1.25); p2 = at(M("\\tfrac34", "\\times", str(later), "=", b, size=58), 4.3, .15); p3 = at(M(a, "+", b, "=", s, size=64), 4.3, -1.15); p1[0].set_color(WARM); p1[2].set_color(WARM); p2[0].set_color(BLUE_); p2[2].set_color(BLUE_); p3[4].set_color(OK)
            line = DashedLine([-6.45, -2.35 + .62 * float(s), 0], [1.0, -2.35 + .62 * float(s), 0], color=OK, stroke_width=4); lt = T(f"€{s}", 28, OK).next_to(line, RIGHT, buff=.12)
            return B, L, A, yy, p1, p2, p3, line, lt
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        B, L, A, yy, p1, p2, p3, line, lt = avg(4, 6, "1", "4.50", "5.50"); f7 = at(T("new price = average of wishes", 30, OK), 4.0, -2.4); w7 = at(VGroup(T("chances: ", 26, SOFT), T("today 1", 26, WARM), T("+", 26, SOFT), T("later 3", 26, BLUE_), T("= 4", 26)).arrange(RIGHT, buff=.18), 4.15, 2.05)
        self.until("wish", offset=-.2); self.play(FadeIn(yy), FadeIn(A[0]), FadeIn(A[1]), GrowFromEdge(B[0], DOWN), run_time=.3); self.until("four", offset=-.1); self.play(FadeIn(L[0]), run_time=.15); self.point(L[0]); self.until("later", offset=-.1); self.play(FadeIn(A[2]), LaggedStart(*[GrowFromEdge(b, DOWN) for b in B[1:]], lag_ratio=.08), run_time=.5); self.until("six", offset=-.1); self.play(FadeIn(L[1:]), run_time=.15); self.point(L[1:])
        self.until("chances", offset=-.2); self.play(FadeIn(w7), run_time=.2); self.point(w7); self.until("one", offset=-.1); self.point(w7[1]); self.until("fourth", offset=-.3); self.play(FadeIn(p1[0]), run_time=.15); self.point(p1[0], inputs=(w7[1], w7[4])); self.until("three", offset=-.2); self.play(FadeIn(p2[0]), run_time=.15); self.point(p2[0], inputs=(w7[3], w7[4])); self.until("One", 3, offset=-.1); self.play(FadeIn(p1[1:3]), run_time=.15); self.until("one", 4, offset=-.1); self.play(FadeIn(p1[3:]), run_time=.15); self.point(p1[4], inputs=(p1[0], p1[2]))
        self.until("Three", 2, offset=-.1); self.play(FadeIn(p2[1:3]), run_time=.15); self.until("four", 5, offset=-.1); self.play(FadeIn(p2[3:]), run_time=.15); self.point(p2[4], inputs=(p2[0], p2[2])); self.until("Together", offset=-.1); self.play(FadeIn(p3), Create(line), FadeIn(lt), run_time=.35); self.point(p3[4], inputs=(p1[4], p2[4])); self.until("average", offset=-.2); self.play(FadeIn(f7), run_time=.2); self.point(f7)
        self.hold()
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        B, L, A, yy, p1, p2, p3, line, lt = avg(6, 4, "1.50", "3", "4.50"); j1 = at(T("wish: 4 → 6, up €2", 30, WARM), 4.1, -2.2); j2 = at(T("price: 4 → 4.50, up €0.50", 30, OK), 4.1, -2.85)
        self.until("dear", offset=-.1); self.play(FadeIn(yy), FadeIn(A[0]), FadeIn(A[1]), GrowFromEdge(B[0], DOWN), run_time=.3); self.until("six", offset=-.1); self.play(FadeIn(L[0]), run_time=.15); self.point(L[0]); self.until("four", offset=-.1); self.play(FadeIn(A[2]), FadeIn(B[1:]), FadeIn(L[1:]), run_time=.3); self.point(L[1:]); self.until("What", offset=-.1); self.unpoint(.1)
        self.until("six", 2, offset=-.3); self.play(FadeIn(p1[:3]), run_time=.15); self.until("one", 2, offset=-.1); self.play(FadeIn(p1[3:]), run_time=.15); self.point(p1[4], inputs=(p1[0], p1[2])); self.until("Three", offset=-.1); self.play(FadeIn(p2[:3]), run_time=.15); self.until("three", 2, offset=-.1); self.play(FadeIn(p2[3:]), run_time=.15); self.point(p2[4], inputs=(p2[0], p2[2]))
        self.until("Together", offset=-.1); self.play(FadeIn(p3), Create(line), FadeIn(lt), run_time=.35); self.point(p3[4], inputs=(p1[4], p2[4])); self.until("jumped", offset=-.2); self.play(FadeIn(j1), run_time=.2); self.point(j1); self.until("price", offset=-.1); self.play(FadeIn(j2), run_time=.2); self.point(j2)
        self.hold()

        # ---- 9. slide 9 ----
        self.play(*self.step(9), *self.clear_but(), run_time=.5)
        F = at(M("E_t\\sum_{i=0}^{\\infty}", "\\omega^i", "\\Delta_{i,t+i}", "\\Big[", "\\frac{p_{jt}}{P_{t+i}}\\,c_{jt+i}", "-", "\\varphi_{t+i}\\,c_{jt+i}", "\\Big]", size=62), 0, .85); F[1].set_color(BLUE_); F[2].set_color(ACCENT); F[4].set_color(OK); F[6].set_color(BAD)
        d1 = T("still in force?", 28, BLUE_); d2 = T("later money", 28, ACCENT); d3 = T("revenue", 28, OK); d4 = T("cost", 28, BAD)
        for d, k, y in ((d1, 1, -.55), (d2, 2, -1.05), (d3, 4, -.55), (d4, 6, -.55)): d.move_to([F[k].get_x(), y, 0])
        big = at(M("p_{jt}", size=80, color=WARM), -3.6, -2.45); bt = left(T("only t: this price does not move", 32, WARM), -2.6, -2.45); mv = at(T("t + i: these move on", 30, SOFT), 3.6, -1.6)
        self.play(FadeIn(F), run_time=.4)
        for wd, d, k in (("Omega", d1, 1), ("Delta", d2, 2), ("revenue", d3, 4), ("cost", d4, 6)): self.until(wd, offset=-.1); self.play(FadeIn(d), run_time=.15); self.point(F[k], run_time=.25)
        pj, Pl = F[4][0:3], F[4][4:8]
        self.until("level", offset=-.3); self.play(FadeIn(mv), run_time=.15); self.point(Pl, inputs=(F[6],)); self.until("own", offset=-.1); self.point(pj); self.play(TransformFromCopy(pj, big), run_time=.4); self.until("only", offset=-.1); self.play(FadeIn(bt), run_time=.2); self.until("sticky", offset=-.1); self.point(VGroup(big, bt))
        self.hold()

        # ---- 10. inflation ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        ax = Axes(x_range=[0, 8, 1], y_range=[0, 8, 1], x_length=7.4, y_length=3.5, tips=False, axis_config={"color": SOFT, "include_ticks": False}); at(ax, -2.5, -.55)
        ds = VGroup(*[Dot(ax.c2p(t, t), radius=.1, color=BLUE_) for t in range(9)]); wl = Line(ax.c2p(0, 0), ax.c2p(8, 8), color=BLUE_, stroke_width=4); wt = T("wish, +1% a quarter", 28, BLUE_).move_to(ax.c2p(2.7, 6.6)); xl = VGroup(*[T(str(t), 24, SOFT).next_to(ax.c2p(t, 0), DOWN, buff=.15) for t in range(9)]); xn = T("quarters from now", 24, SOFT).next_to(xl, DOWN, buff=.1)
        pl = Line(ax.c2p(0, 3), ax.c2p(8, 3), color=OK, stroke_width=5); pt = T("printed price", 28, OK).next_to(ax.c2p(7.1, 3), DOWN, buff=.12); fl = DashedLine(ax.c2p(0, 0), ax.c2p(8, 0), color=BAD, stroke_width=5); ft = T("today's wish", 28, BAD).move_to(ax.c2p(6.6, .75)); yn = T("price, % above today's wish", 24, SOFT).move_to([-4.4, 1.6, 0]); y3 = T("+3%", 24, OK).next_to(ax.c2p(0, 3), LEFT, buff=.12)
        k1 = at(VGroup(T("life: 4 quarters", 30), T("today: 1", 30, WARM)).arrange(DOWN, buff=.25, aligned_edge=LEFT), 4.6, 1.15); k2 = at(M("4", "-", "1", "=", "3", size=60), 4.6, -.1); k2t = at(T("quarters ahead", 28, SOFT), 4.6, -.75); k3 = at(M("3", "\\times", "1\\%", "=", "3\\%", size=60), 4.6, -1.7); k3[4].set_color(OK); k3t = at(T("above today's wish", 28, OK), 4.6, -2.4)
        self.play(FadeIn(ax), FadeIn(xl), FadeIn(xn), FadeIn(yn), run_time=.3); self.until("climbs", offset=-.4); self.play(Create(wl), FadeIn(ds), FadeIn(wt), run_time=.6); self.point(wt); self.until("right", offset=-.2); self.unpoint(.1); self.play(Create(fl), FadeIn(ft), run_time=.4); self.point(ds[0]); self.until("cheap", offset=-.1); self.point(VGroup(ds[5], ds[6], ds[7]))
        self.until("lives", offset=-.1); self.unpoint(.1); self.play(FadeIn(k1[0]), run_time=.15); self.point(k1[0]); self.until("One", 2, offset=-.1); self.play(FadeIn(k1[1]), run_time=.15); self.point(k1[1]); self.until("three", offset=-.1); self.play(FadeIn(k2), FadeIn(k2t), run_time=.2); self.point(k2[4], inputs=(k1[0], k1[1]))
        self.until("Three", 2, offset=-.1); self.play(FadeIn(k3[:3]), run_time=.2); self.point(k3[:3]); self.until("three", 3, offset=-.1); self.play(FadeIn(k3[3:]), FadeIn(k3t), Create(pl), FadeIn(pt), FadeIn(y3), run_time=.4); self.point(k3[4], inputs=(k3[0], k3[2]))
        self.hold()

        # ---- 11. fold ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        t11 = Table([["\\text{quarter}", "\\text{today}", "1", "2", "3"], ["\\text{wish}", "4", "4", "6", "6"], ["\\text{new price}", "?", "5.50", "6", "6"]], widths=[2.6, 1.8, 1.8, 1.8, 1.8], row_h=.85, size=50, head_size=38); at(t11, 0, .85); K = t11.cells; t11.row(2).set_opacity(0)
        n11 = at(M("\\tfrac14\\times 4 + \\tfrac34\\times 6 = 5.50", size=38, color=SOFT), 4.0, -.85); nl = at(T("quarter 1, as before:", 26, SOFT), .4, -.85)
        e11 = at(M("\\tfrac14\\times 4", "+", "\\tfrac34\\times 5.50", "=", "1 + 4.125", "=", "5.125", size=56), 0, -1.75); e11[0].set_color(WARM); e11[2].set_color(BLUE_); e11[6].set_color(OK); l1 = T("today's wish", 28, WARM).move_to([e11[0].get_x() - .7, -2.65, 0]); l2 = T("price of the next winners", 28, BLUE_).move_to([e11[2].get_x() + 1.2, -2.65, 0])
        self.until("cost", offset=-.2); self.play(FadeIn(t11.rule), *[FadeIn(m) for m in K[0] + K[1]], run_time=.3); self.add(t11); self.until("two", offset=-.1); self.point(K[1][3]); self.until("winner", offset=-.2); self.play(*sh(K[2][0], K[2][3], K[2][4]), run_time=.15); self.until("five", offset=-.1); self.play(*sh(K[2][2]), FadeIn(n11), FadeIn(nl), run_time=.2); self.point(K[2][2], inputs=(K[1][2], K[2][3]))
        self.until("today", offset=-.2); self.play(*sh(K[2][1]), run_time=.15); self.point(K[2][1]); self.until("four", offset=-.3); self.play(FadeIn(e11[0]), run_time=.2); self.point(e11[0], inputs=(K[1][1],)); self.until("Plus", offset=-.1); self.play(FadeIn(e11[1:3]), run_time=.2); self.point(e11[2], inputs=(K[2][2],))
        self.until("five", 3, offset=-.1); self.play(FadeIn(e11[3:]), run_time=.2); self.point(e11[6], inputs=(e11[0], e11[2])); self.until("wish", 2, offset=-.2); self.play(FadeIn(l1), run_time=.15); self.point(l1); self.until("winners", offset=-.2); self.play(FadeIn(l2), run_time=.15); self.point(l2)
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        a12 = at(VGroup(cup(WARM, .95), T("Ana", 32, WARM)).arrange(RIGHT, buff=.3), -4.9, 1.05); o4 = at(T("€4", 44, SOFT), -1.6, 1.05); o55 = at(T("€5.50", 54, OK), 1.0, 1.05); o6 = at(T("€6", 44, SOFT), 3.6, 1.05); c4, c6x = Cross(o4, stroke_color=BAD, stroke_width=5), Cross(o6, stroke_color=BAD, stroke_width=5)
        r12 = at(VGroup(T("new price  =", 36), T("markup", 36, OK), T("×", 36), T("average cost, now and later", 36, BLUE_)).arrange(RIGHT, buff=.25), 0, -.35); fi = at(T("Now you can say which price a winner prints.", 32), 0, -1.75); nx = at(T("Next: the New Keynesian Phillips curve.", 30, SOFT), 0, -2.75)
        self.play(FadeIn(a12), FadeIn(o4), FadeIn(o6), run_time=.3); self.until("four", offset=-.1); self.play(Create(c4), run_time=.2); self.until("six", offset=-.1); self.play(Create(c6x), run_time=.2); self.until("Five", offset=-.1); self.play(FadeIn(o55), run_time=.2); self.point(o55); self.until("markup", offset=-.1); self.play(FadeIn(r12), run_time=.2); self.point(r12)
        self.until("Now", 2, offset=-.1); self.play(FadeIn(fi), run_time=.2); self.point(fi); self.until("Next", offset=-.1); self.play(FadeIn(nx), run_time=.2); self.until("New", offset=-.2); self.point(nx)
        self.hold(.8)


class Nkpc(Lesson):
    """C3 (note §4; lab lesson 3 Watch screen; lecture 2.2 clip 3). ω 3/4, β 1: lead = 3 × inflation, π = π' + φ̂/12. Cost 12% for one quarter: π 1, winners 4;
    four quarters: 4, 3, 2, 1; announced for quarter 2: new 1, 1, 1, 0, 0, old 0, 0, 1, 1, 1. k-tilde 0.50, 0.08, 0.01 for ω 0.5, 0.75, 0.9."""
    TITLE = "The New Keynesian Phillips curve"
    REF = "2.2 c3"
    STEPS = [
        "Puzzle: costs rise in two quarters. When does inflation start?",
        "Piece one: the winners' lead is three times inflation.",
        "Piece two: what makes the winners dearer than the average?",
        "The way to the next winners has two stretches.",
        "Put the pieces together, and the new price disappears.",
        "Slide 10, with letters instead of numbers.",
        "Test it: does the lottery agree?",
        "Pause: four quarters of high costs. What does inflation do?",
        "Work backwards from the end.",
        "The news, in the new and in the old Phillips curve.",
        "Slide 41: stickier prices make the curve flatter.",
        "Inflation starts with the news.",
    ]
    SAY = [
        "Every café in town reads the same news today. In two quarters, making a cup will cost twelve percent more than normal. Just for one quarter. After that, all is normal again. Right now, nothing has changed. So when does inflation start? Today, or in two quarters?",
        "We already know two things. Here's the first. Only one café in four may change its price. Three cafés stay at zero, and one prints four percent more. Then the average is one. So that's inflation: one percent. And the winner's lead over the new average is four minus one, three. That's always so in this town. The lead is three times inflation.",
        "Here's the second. What do winners print? One fourth of today's wish, plus three fourths of the price of the next winners. Now measure everything from today's average price. The wish stands above it by today's extra cost. So the lead is one fourth of today's extra cost, plus three fourths of the distance to the next winners.",
        "How far is it to the next winners? Let's walk there. First, the average itself moves up. That's next quarter's inflation. Then, from the new average up to the winners. That's their lead, so it's three times next quarter's inflation. Together, the distance is four times next quarter's inflation.",
        "Now put it all together. On the left, we have today's lead: three times inflation. On the right, one fourth of the extra cost, plus three fourths, times the distance. Three fourths of four is three. Now divide everything by three. And there it is. Inflation today is one twelfth of the extra cost, plus next quarter's inflation.",
        "Slide ten writes it with letters. This is the New Keynesian Phillips curve. Expected inflation has a beta in front, because later money is worth a bit less. We took beta as one. And the number in front of the cost is called k tilde. Omega is the chance to keep the price, three fourths. So we get one fourth, times one fourth, divided by three fourths. One twelfth, as before.",
        "Let's test it. Costs are twelve percent above normal, today only. One twelfth of twelve is one, so inflation should be one percent. Now ask the winners. Today's wish is the average, one, plus twelve. Thirteen. The next winners print one. One fourth of thirteen, plus three fourths of one, is four. And one café in four, at four percent, makes an average of one. It fits.",
        "Now the costs stay high for longer. Twelve percent above normal, in four quarters in a row. They're the same in every quarter. So what about inflation? Is it the same in every quarter, too? Pause, and think.",
        "Start at the end. After the four quarters, inflation is zero. Each quarter of high costs adds one twelfth of twelve. That's one. So in quarter three, inflation is one. In quarter two, one more, so two. Then three. And today, four. So inflation is highest at the start, and then it falls, although costs stay high. Inflation counts the high costs that are still to come.",
        "Back to the news. The costs rise in quarter two, so inflation is one there. In quarter one, there's no extra cost, but next quarter's inflation is one. So it's one here, too. And today? Also one. Now look at the old Phillips curve, with people who expect last quarter's inflation. Nothing at first. Then one percent, and it never goes away.",
        "One more question, from slide forty one. What if prices are stickier? Omega goes up, from one half, to three fourths, to nine tenths. And k tilde falls: zero point five, zero point zero eight, zero point zero one. There are two reasons. Fewer cafés change their price. And a new price must last longer, so today's cost counts less. A higher beta also makes k tilde smaller, because the future gets more weight.",
        "So, when does inflation start? Today. The cafés that may print a new menu know what's coming. Now you can derive the New Keynesian Phillips curve, and solve it backwards. Next, we meet the people who buy the coffee. How much do they spend today, and how much later?",
    ]

    def steps_chart(self, costs, pis, x0=-5.2, dx=1.25, base=-2.2, u=.62, top=4.6):
        """Bars of inflation per quarter with the high-cost quarters shaded; returns bars, labels, shade, axis."""
        n = len(costs)
        sh_ = VGroup(*[Rectangle(width=dx, height=u * top, color=ORANGE_, fill_color=ORANGE_, fill_opacity=.22, stroke_width=0).move_to([x0 + i * dx, base + u * top / 2, 0]).set_z_index(-2) for i, c in enumerate(costs) if c])
        b = VGroup(*[Rectangle(width=.72, height=max(u * p, .02), color=BLUE_, fill_color=BLUE_, fill_opacity=.9, stroke_width=0).move_to([x0 + i * dx, base + max(u * p, .02) / 2, 0]).set_z_index(-1) for i, p in enumerate(pis)])
        lab = VGroup(*[T(str(p), 32).next_to(r, UP, buff=.12) for p, r in zip(pis, b)])
        ax = VGroup(Line([x0 - .7, base, 0], [x0 + (n - 1) * dx + .7, base, 0], color=SOFT, stroke_width=2), *[T(str(i) if i else "today", 26, SOFT).move_to([x0 + i * dx, base - .32, 0]) for i in range(n)])
        return b, lab, sh_, ax

    def construct(self):
        self.begin()
        PI, PN, FI = "\\pi_t", "\\pi_{t+1}", "\\hat\\varphi_t"
        # ---- 1. puzzle ----
        cu = at(VGroup(*[cup(BLUE_, .7) for _ in range(4)]).arrange(RIGHT, buff=.45), -4.4, 1.35); nw = at(T("news: in two quarters, cost +12%", 32, WARM), 2.2, 1.35)
        tb = Table([["\\text{quarter}", "\\text{today}", "1", "2", "3", "4"], ["\\text{extra cost}", "0", "0", "12", "0", "0"], ["\\text{inflation}", "?", "?", "?", "?", "?"]], widths=[2.9, 1.7, 1.5, 1.5, 1.5, 1.5], row_h=.95, size=52, head_size=40); at(tb, 0, -1.0); K = tb.cells
        for r in (1, 2): tb.row(r).set_opacity(0)
        pc = at(T("in percent, compared with normal", 26, SOFT), 0, -2.95)
        self.play(*self.step(1), FadeIn(cu), run_time=.4); self.until("news", offset=-.1); self.play(FadeIn(nw), run_time=.2); self.point(nw); self.until("two", offset=-.1); self.play(FadeIn(tb.rule), *[FadeIn(m) for m in K[0]], FadeIn(pc), run_time=.2); self.add(tb); self.play(*sh(K[1][0]), run_time=.1)
        self.until("twelve", offset=-.1); self.play(*sh(K[1][3]), run_time=.15); self.point(K[1][3]); self.until("After", offset=-.1); self.play(*sh(K[1][4], K[1][5]), run_time=.15); self.point(VGroup(K[1][4], K[1][5])); self.until("Right", offset=-.1); self.play(*sh(K[1][1], K[1][2]), run_time=.15); self.point(K[1][1])
        self.until("when", offset=-.1); self.play(*sh(*K[2]), run_time=.2); self.point(tb.row(2)); self.until("Today", 2, offset=-.1); self.point(K[2][1]); self.until("two", 2, offset=-.1); self.point(K[2][3])
        self.hold()

        # ---- 2. lead ----
        self.play(*self.step(2), *self.clear_but(), run_time=.5)
        c2 = VGroup(*[cup(SOFT if i < 3 else OK, .85) for i in range(4)]).arrange(RIGHT, buff=.75); at(c2, -3.4, 1.15)
        v2 = VGroup(*[T(s, 40, INK if i < 3 else OK).next_to(c2[i], DOWN, buff=.2) for i, s in enumerate(["0", "0", "0", "4"])]); vn = at(T("new price, % above the old average", 26, SOFT), -3.4, -.35)
        a2 = at(M("\\frac{0+0+0+4}{4}", "=", "1", size=54), 3.4, .85); a2t = at(T("average price = inflation", 28, BLUE_), 3.4, -.3); a2[2].set_color(BLUE_)
        l2 = at(M("4", "-", "1", "=", "3", size=64), -3.4, -1.5); l2[0].set_color(OK); l2[2].set_color(BLUE_); l2[4].set_color(WARM); l2t = at(T("the winner's lead", 30, WARM), -3.4, -2.3)
        r2 = at(M("\\text{lead}_t", "=", "3", PI, size=64), 3.4, -1.5); r2[0].set_color(WARM); r2t = at(T("three times inflation", 28, SOFT), 3.4, -2.3)
        self.until("one", offset=-.1); self.play(FadeIn(c2), run_time=.3); self.until("Three", offset=-.1); self.play(FadeIn(v2[:3]), FadeIn(vn), run_time=.2); self.point(v2[:3]); self.until("four", 2, offset=-.1); self.play(FadeIn(v2[3]), run_time=.15); self.point(v2[3])
        self.until("average", offset=-.1); self.play(FadeIn(a2[:2]), run_time=.15); self.until("one", 3, offset=-.1); self.play(FadeIn(a2[2]), run_time=.15); self.point(a2[2], inputs=(a2[0],)); self.until("inflation", offset=-.1); self.play(FadeIn(a2t), run_time=.15); self.point(a2t)
        self.until("lead", offset=-.1); self.play(FadeIn(l2t), run_time=.15); self.until("four", 3, offset=-.1); self.play(FadeIn(l2[:3]), run_time=.2); self.until("three", 2, offset=-.1); self.play(FadeIn(l2[3:]), run_time=.15); self.point(l2[4], inputs=(l2[0], l2[2])); self.until("lead", 2, offset=-.1); self.play(FadeIn(r2), FadeIn(r2t), run_time=.2); self.point(r2, inputs=(l2[4], a2[2]))
        self.hold()

        # ---- 3. winners' rule ----
        self.play(*self.step(3), *self.clear_but(), run_time=.5)
        e3 = at(M("\\text{new price}", "=", "\\tfrac14", "\\times\\text{today's wish}", "+", "\\tfrac34", "\\times\\text{next winners' price}", size=46), 0, 1.35); src = at(T("clip 2", 24, SOFT), 0, 2.0)
        n3 = at(T("measured from today's average price", 30, SOFT), 0, .15); w3 = at(T("wish − average = today's extra cost", 30, ORANGE_), 0, -.45); ar = Arrow([0, .95, 0], [0, .42, 0], color=SOFT, buff=0, stroke_width=4)
        f3 = at(M("\\text{lead}_t", "=", "\\tfrac14", FI, "+", "\\tfrac34", "\\times\\text{distance}", size=66), 0, -1.4); f3[0].set_color(WARM); f3[3].set_color(ORANGE_); f3[6].set_color(OK)
        d3 = VGroup(T("today's extra cost", 28, ORANGE_), T("from today's average to the next winners", 28, OK)); d3[0].move_to([f3[3].get_x() - .9, -2.4, 0]); d3[1].move_to([f3[6].get_x() - .1, -2.9, 0])
        self.until("One", offset=-.1); self.play(FadeIn(src), FadeIn(e3[:4]), run_time=.2); self.point(e3[2:4]); self.until("plus", offset=-.1); self.play(FadeIn(e3[4:]), run_time=.2); self.point(e3[5:7]); self.until("measure", offset=-.1); self.unpoint(.1); self.play(FadeIn(n3), FadeIn(ar), run_time=.2); self.point(n3); self.until("wish", 2, offset=-.1); self.play(FadeIn(w3), run_time=.2); self.point(w3, inputs=(e3[3],))
        self.until("lead", offset=-.1); self.play(FadeIn(f3[:2]), run_time=.15); self.point(f3[0]); self.until("one", 2, offset=-.1); self.play(FadeIn(f3[2:4]), run_time=.2); self.point(f3[2:4], inputs=(w3,)); self.until("cost", 2, offset=-.3); self.play(FadeIn(d3[0]), run_time=.15); self.until("plus", 2, offset=-.1); self.play(FadeIn(f3[4:]), run_time=.2); self.point(f3[5:7]); self.until("distance", offset=.1); self.play(FadeIn(d3[1]), run_time=.2)
        self.hold()

        # ---- 4. walk ----
        self.play(*self.step(4), *self.clear_but(), run_time=.5)
        X = lambda v: -5.2 + 2.6 * v; y4 = .1
        ln = Line([X(0) - .3, y4, 0], [X(4) + .3, y4, 0], color=SOFT, stroke_width=3); pts = VGroup(*[Dot([X(v), y4, 0], radius=.13, color=c) for v, c in ((0, INK), (1, BLUE_), (4, OK))])
        pl = VGroup(T("today's average", 28), T("next average", 28, BLUE_), T("next winners", 28, OK)); pl[0].move_to([X(0) + .35, y4 - .5, 0]); pl[1].move_to([X(1) + .55, y4 - .5, 0]); pl[2].move_to([X(4) - .2, y4 - .5, 0]); [m.align_to(pl[1], UP) for m in (pl[0], pl[2])]
        s1 = Arrow([X(0), y4 + .5, 0], [X(1), y4 + .5, 0], color=BLUE_, buff=0, stroke_width=6); s2 = Arrow([X(1), y4 + .5, 0], [X(4), y4 + .5, 0], color=WARM, buff=0, stroke_width=6, max_tip_length_to_length_ratio=.05)
        t1 = M(PN, size=56, color=BLUE_).next_to(s1, UP, buff=.2); t2 = M("\\text{their lead} = 3", PN, size=50, color=WARM).next_to(s2, UP, buff=.2); nn = at(T("next quarter's inflation", 26, BLUE_), X(.5) + .3, y4 + 1.75)
        g4 = at(M("\\text{distance}", "=", PN, "+", "3", PN, "=", "4", PN, size=64), 0, -1.9); g4[0].set_color(OK); g4[2].set_color(BLUE_); g4[4:6].set_color(WARM); g4[7:9].set_color(OK)
        self.play(FadeIn(ln), FadeIn(pts[0]), FadeIn(pl[0]), FadeIn(pts[2]), FadeIn(pl[2]), run_time=.3); self.until("winners", offset=-.1); self.point(pl[2]); self.until("average", offset=-.1); self.play(GrowArrow(s1), FadeIn(pts[1]), FadeIn(pl[1]), run_time=.4); self.until("inflation", offset=-.2); self.play(FadeIn(t1), FadeIn(nn), run_time=.2); self.point(t1)
        self.until("Then", offset=-.1); self.play(GrowArrow(s2), run_time=.5); self.until("lead", offset=-.1); self.play(FadeIn(t2), run_time=.2); self.point(t2); self.until("Together", offset=-.1); self.play(FadeIn(g4[0:2]), TransformFromCopy(t1[0], g4[2]), FadeIn(g4[3]), TransformFromCopy(t2, g4[4:6]), run_time=.6); self.until("four", offset=-.1); self.play(FadeIn(g4[6:]), run_time=.2); self.point(g4[7:9], inputs=(g4[2], g4[4:6]))
        self.hold()

        # ---- 5. together ----
        self.play(*self.step(5), *self.clear_but(), run_time=.5)
        k5 = at(VGroup(M("\\text{lead}_t = 3\\pi_t", size=36, color=SOFT), M("\\text{lead}_t = \\tfrac14\\hat\\varphi_t + \\tfrac34\\times\\text{distance}", size=36, color=SOFT), M("\\text{distance} = 4\\pi_{t+1}", size=36, color=SOFT)).arrange(RIGHT, buff=.9), 0, 1.85)
        h1 = at(M("3", PI, "=", "\\tfrac14", FI, "+", "\\tfrac34", "\\times", "4", PN, size=68), 0, .55); h2 = at(M("3", PI, "=", "\\tfrac14", FI, "+", "3", PN, size=68), 0, -.85); h3 = at(M(PI, "=", "\\tfrac1{12}", FI, "+", PN, size=76), 0, -2.35)
        for h, i, j in ((h1, 4, 9), (h2, 4, 7), (h3, 3, 5)): h[i].set_color(ORANGE_); h[j].set_color(BLUE_)
        self.play(FadeIn(k5), run_time=.3); self.until("left", offset=-.1); self.play(FadeIn(h1[:3]), run_time=.2); self.point(h1[:2], inputs=(k5[0],)); self.until("one", offset=-.1); self.play(FadeIn(h1[3:5]), run_time=.2); self.point(h1[3:5], inputs=(k5[1],)); self.until("plus", offset=-.1); self.play(FadeIn(h1[5:8]), run_time=.2); self.until("distance", offset=-.1); self.play(FadeIn(h1[8:]), run_time=.2); self.point(h1[8:10], inputs=(k5[2],))
        self.until("Three", 3, offset=-.1); self.play(TransformFromCopy(h1[:6], h2[:6]), run_time=.4); self.point(VGroup(h1[6], h1[8])); self.until("three", 4, offset=-.1); self.play(TransformFromCopy(h1[6:9], h2[6]), TransformFromCopy(h1[9], h2[7]), run_time=.4); self.point(h2[6], inputs=(h1[6], h1[8])); self.until("divide", offset=-.1); self.unpoint(.1); self.play(TransformFromCopy(h2[1:3], h3[:2]), TransformFromCopy(h2[3], h3[2]), TransformFromCopy(h2[4:6], h3[3:5]), TransformFromCopy(h2[7], h3[5]), run_time=.8)
        self.until("Inflation", 2, offset=-.1); self.point(h3[0]); self.until("twelfth", offset=-.3); self.point(h3[2:4]); self.until("next", offset=-.1); self.point(h3[5])
        self.hold()

        # ---- 6. slide 10 ----
        self.play(*self.step(6), *self.clear_but(), run_time=.5)
        o6 = at(M(PI, "=", PN, "+", "\\tfrac1{12}", FI, size=44, color=SOFT), 0, 1.95)
        F = at(M(PI, "=", "\\beta", "E_t", PN, "+", "\\tilde k", FI, size=92), 0, .75); F[2].set_color(ACCENT); F[3:5].set_color(BLUE_); F[6].set_color(WARM); F[7].set_color(ORANGE_)
        b1 = at(T("β = 1 in this town", 28, ACCENT), -4.4, -.5); w1 = at(T("ω = ¾: chance to keep the price", 28, SOFT), 3.6, -.5)
        kf = at(M("\\tilde k", "=", "\\frac{(1-\\omega)(1-\\omega\\beta)}{\\omega}", "=", "\\frac{\\frac14\\times\\frac14}{\\frac34}", "=", "\\tfrac1{12}", size=56), 0, -2.1); kf[0].set_color(WARM); kf[6].set_color(WARM)
        self.play(FadeIn(o6), run_time=.2); self.until("letters", offset=-.1); self.play(FadeIn(F), run_time=.4); self.until("Phillips", offset=-.1); self.point(F); self.until("Expected", offset=-.1); self.point(F[3:5]); self.until("beta", offset=-.1); self.point(F[2]); self.until("We", offset=-.1); self.play(FadeIn(b1), run_time=.2); self.point(b1)
        self.until("number", offset=-.1); self.point(F[6]); self.until("called", offset=-.1); self.play(FadeIn(kf[:3]), run_time=.2); self.point(kf[0]); self.until("Omega", offset=-.1); self.play(FadeIn(w1), run_time=.2); self.point(w1); self.until("one", 2, offset=-.2); self.play(FadeIn(kf[3:5]), run_time=.2); self.point(kf[4], inputs=(kf[2],)); self.until("twelfth", offset=-.3); self.play(FadeIn(kf[5:]), run_time=.2); self.point(kf[6], inputs=(kf[4], o6[4]))
        self.hold()

        # ---- 7. test ----
        self.play(*self.step(7), *self.clear_but(), run_time=.5)
        u1 = at(M(PI, "=", "\\tfrac1{12}\\times 12", "+", "0", "=", "1", size=58), -3.3, 1.35); u1[6].set_color(BLUE_); u1t = at(T("the curve: inflation 1%", 28, BLUE_), 3.6, 1.35)
        u2 = at(M("\\text{wish}", "=", "1", "+", "12", "=", "13", size=54), -3.3, .15); u2[2].set_color(BLUE_); u2[6].set_color(ORANGE_); u2t = at(T("average price + extra cost", 28, SOFT), 3.6, .15); u3 = at(M("\\tfrac14\\times 13", "+", "\\tfrac34\\times 1", "=", "4", size=58), -3.3, -1.1); u3[0].set_color(ORANGE_); u3[4].set_color(OK); u3t = at(T("today's winners print 4", 28, OK), 3.6, -1.1)
        u4 = at(M("\\frac{0+0+0+4}{4}", "=", "1", size=54), -3.3, -2.5); u4[2].set_color(BLUE_); u4t = at(T("average price: 1  ✓", 28, BLUE_), 3.6, -2.5)
        self.until("twelfth", offset=-.3); self.play(FadeIn(u1[:5]), run_time=.2); self.point(u1[2]); self.until("inflation", offset=-.4); self.play(FadeIn(u1[5:]), FadeIn(u1t), run_time=.2); self.point(u1[6], inputs=(u1[2],)); self.until("winners", offset=-.1); self.unpoint(.1); self.until("wish", offset=-.1); self.play(FadeIn(u2[:2]), run_time=.1); self.until("average", offset=-.1); self.play(FadeIn(u2[2:5]), FadeIn(u2t), run_time=.2); self.point(u2[2], inputs=(u1[6],)); self.until("Thirteen", offset=-.1); self.play(FadeIn(u2[5:]), run_time=.15); self.point(u2[6], inputs=(u2[2], u2[4]))
        self.until("fourth", offset=-.3); self.play(FadeIn(u3[:1]), run_time=.2); self.point(u3[0], inputs=(u2[6],)); self.until("plus", 2, offset=-.1); self.play(FadeIn(u3[1:3]), run_time=.2); self.point(u3[2]); self.until("four", offset=-.1); self.play(FadeIn(u3[3:]), FadeIn(u3t), run_time=.2); self.point(u3[4], inputs=(u3[0], u3[2])); self.until("café", offset=-.1); self.play(FadeIn(u4[:1]), run_time=.2); self.point(u4[0], inputs=(u3[4],)); self.until("average", 2, offset=-.1); self.play(FadeIn(u4[1:]), FadeIn(u4t), run_time=.2); self.point(u4[2], inputs=(u4[0],)); self.until("fits", offset=-.2); self.point(u4[2], inputs=(u1[6],))
        self.hold()

        # ---- 8. pause ----
        self.play(*self.step(8), *self.clear_but(), run_time=.5)
        B, L, S, A = self.steps_chart([12, 12, 12, 12, 0], [4, 3, 2, 1, 0]); rule = at(M(PI, "=", PN, "+", "\\tfrac1{12}", FI, size=46), 4.2, 1.6); rule[5].set_color(ORANGE_); rule[2].set_color(BLUE_); ct = at(T("cost +12%", 28, ORANGE_), -5.2 + 1.5 * 1.25, 1.0); qs = VGroup(*[T("?", 40, WARM).move_to([-5.2 + i * 1.25, -1.6, 0]) for i in range(4)]); xl = at(T("quarter", 24, SOFT), -2.7, -2.95)
        self.play(FadeIn(A), FadeIn(rule), FadeIn(xl), run_time=.3); self.until("Twelve", offset=-.1); self.play(FadeIn(ct), run_time=.1); self.until("four", offset=-.2); self.play(LaggedStart(*[FadeIn(s) for s in S], lag_ratio=.3), run_time=.8); self.point(ct); self.until("what", offset=-.1); self.unpoint(.1); self.play(FadeIn(qs), run_time=.2); self.point(qs); self.hold(-.3); self.countdown(3, [4.2, -.6, 0])

        # ---- 9. backwards ----
        self.add(S, A, ct, rule, xl)
        self.play(*self.step(9), *self.clear_but(S, A, ct, rule, xl), run_time=.5)
        one = at(M("\\tfrac1{12}\\times 12", "=", "1", size=46), 4.2, .7); one[0].set_color(ORANGE_); oneT = at(T("added by each quarter of high costs", 24, SOFT), 4.2, -.03); sm = [at(M(s, size=50), 4.2, -.58 - .55 * i) for i, s in enumerate(["0 + 1 = 1", "1 + 1 = 2", "2 + 1 = 3", "3 + 1 = 4"])]; fi9 = at(T("the high costs still to come", 30, WARM), 4.0, -2.85)
        self.until("zero", offset=-.1); self.play(FadeIn(B[4]), FadeIn(L[4]), run_time=.2); self.point(L[4]); self.until("adds", offset=-.1); self.play(FadeIn(one[0]), FadeIn(oneT), run_time=.2); self.point(one[0], inputs=(ct, rule[4:6])); self.until("That's", offset=-.1); self.play(FadeIn(one[1:]), run_time=.15); self.point(one[2], inputs=(one[0],))
        for i, w, o, k in ((3, "one", 3, 0), (2, "so", 2, 1), (1, "three", 2, 2), (0, "four", 2, 3)):
            self.until(w, o, offset=-.1); self.play(GrowFromEdge(B[i], DOWN), FadeIn(L[i]), FadeIn(sm[k]), run_time=.3); self.point(L[i], inputs=(L[i + 1], sm[k]))
        self.until("highest", offset=-.1); self.point(L[0]); self.until("falls", offset=-.1); self.point(L[:4]); self.until("counts", offset=-.1); self.play(FadeIn(fi9), run_time=.2); self.point(fi9)
        self.hold()

        # ---- 10. old and new ----
        self.play(*self.step(10), *self.clear_but(), run_time=.5)
        t10 = Table([["\\text{quarter}", "\\text{today}", "1", "2", "3", "4"], ["\\text{extra cost}", "0", "0", "12", "0", "0"], ["\\text{inflation, new}", "1", "1", "1", "0", "0"], ["\\text{inflation, old}", "0", "0", "1", "1", "1"]], widths=[3.4, 1.7, 1.5, 1.5, 1.5, 1.5], row_h=.85, size=52, head_size=40); at(t10, 0, .45); K = t10.cells
        for r in (2, 3): t10.row(r).set_opacity(0)
        K[1][3].set_color(ORANGE_); e1 = at(VGroup(T("new: ", 28, BLUE_), M(PI, "=", PN, "+", "\\tfrac1{12}", FI, size=42)).arrange(RIGHT, buff=.2), -3.4, -2.1); e2 = at(VGroup(T("old: ", 28, SOFT), M(PI, "=", "\\pi_{t-1}", "+", "\\tfrac1{12}", FI, size=42)).arrange(RIGHT, buff=.2), 3.4, -2.1); e3_ = at(T("(same slope and same cost, to compare fairly)", 24, SOFT), 3.4, -2.75)
        self.play(FadeIn(t10.rule), *[FadeIn(m) for m in K[0] + K[1]], FadeIn(e1), run_time=.3); self.add(t10); self.until("two", offset=-.1); self.point(K[1][3]); self.until("one", offset=-.1); self.play(*sh(K[2][0], K[2][3], K[2][4], K[2][5]), run_time=.15); self.point(K[2][3], inputs=(K[1][3],))
        self.until("no", offset=-.1); self.point(K[1][2]); self.until("one", 3, offset=-.1); self.point(K[2][3]); self.until("one", 4, offset=-.1); self.play(*sh(K[2][2]), run_time=.15); self.point(K[2][2], inputs=(K[1][2], K[2][3])); self.until("today", offset=-.1); self.play(*sh(K[2][1]), run_time=.15); self.point(K[2][1], inputs=(K[1][1], K[2][2]))
        self.until("old", offset=-.1); self.play(FadeIn(e2), FadeIn(e3_), *sh(K[3][0]), run_time=.2); self.point(K[3][0]); self.until("last", offset=-.1); self.point(e2[1][2]); self.until("Nothing", offset=-.1); self.play(*sh(K[3][1], K[3][2]), run_time=.15); self.point(VGroup(K[3][1], K[3][2])); self.until("Then", offset=-.1); self.play(*sh(K[3][3]), run_time=.15); self.point(K[3][3], inputs=(K[1][3],)); self.until("never", offset=-.1); self.play(*sh(K[3][4], K[3][5]), run_time=.15); self.point(VGroup(K[3][3], K[3][4], K[3][5]))
        self.hold()

        # ---- 11. slide 41 ----
        self.play(*self.step(11), *self.clear_but(), run_time=.5)
        kk = at(M("\\tilde k", "=", "\\frac{1-\\omega}{\\omega}", "\\times", "(1-\\omega\\beta)", size=60), -3.5, 1.1); kk[0].set_color(WARM); kk[2].set_color(OK); kk[4].set_color(BLUE_)
        t11 = Table([["\\omega", "\\tilde k"], ["0.50", "0.50"], ["0.75", "0.08"], ["0.90", "0.01"]], widths=[1.9, 1.9], row_h=.85, size=54, head_size=48); at(t11, 4.1, .35); K = t11.cells; n11 = at(T("β = 1", 26, SOFT), 4.1, -1.65)
        for r in (1, 2, 3): t11.row(r).set_opacity(0)
        q1 = at(T("fewer cafés change their price", 30, OK), -3.5, -.35); q2 = at(T("a new price must last longer:", 30, BLUE_), -3.5, -1.15); q2b = at(T("today's cost counts less", 30, BLUE_), -3.5, -1.65); q3 = at(T("higher β: more weight on the future, k-tilde falls too", 30, ACCENT), 0, -2.75)
        self.until("stickier", offset=-.2); self.play(FadeIn(kk), FadeIn(t11.rule), *[FadeIn(m) for m in K[0]], FadeIn(n11), run_time=.3); self.add(t11)
        for r, w, o in ((1, "half", 1), (2, "three", 1), (3, "nine", 1)): self.until(w, o, offset=-.1); self.play(*sh(K[r][0]), run_time=.12); self.point(K[r][0], run_time=.2)
        for r, w, o in ((1, "five", 1), (2, "eight", 1), (3, "one", 4)): self.until(w, o, offset=-.2); self.play(*sh(K[r][1]), run_time=.12); self.point(K[r][1], inputs=(K[r][0],), run_time=.2)
        self.until("Fewer", offset=-.1); self.play(FadeIn(q1), run_time=.2); self.point(q1, inputs=(kk[2],)); self.until("last", offset=-.4); self.play(FadeIn(q2), FadeIn(q2b), run_time=.2); self.point(VGroup(q2, q2b), inputs=(kk[4],)); self.until("beta", offset=-.2); self.play(FadeIn(q3), run_time=.2); self.point(q3)
        self.hold()

        # ---- 12. payoff ----
        self.play(*self.step(12), *self.clear_but(), run_time=.5)
        z = at(M(PI, "=", "\\beta", "E_t", PN, "+", "\\tilde k", FI, size=80), 0, -.35); z[2].set_color(ACCENT); z[3:5].set_color(BLUE_); z[6].set_color(WARM); z[7].set_color(ORANGE_)
        a12 = at(VGroup(cup(OK, .9), T("inflation starts today, with the news", 38, OK)).arrange(RIGHT, buff=.4), 0, 1.2); fi = at(T("Now you can derive this curve, and solve it backwards.", 32), 0, -1.8); nx = at(T("Next: the household. Spend today, or later?", 30, SOFT), 0, -2.75)
        self.until("Today", offset=-.1); self.play(FadeIn(a12), run_time=.2); self.point(a12); self.until("Now", offset=-.1); self.play(FadeIn(z), FadeIn(fi), run_time=.3); self.point(z); self.until("backwards", offset=-.2); self.point(fi); self.until("Next", offset=-.1); self.play(FadeIn(nx), run_time=.2); self.point(nx)
        self.hold(.8)
