"""MRS as the limit of a trade: a chord on the 5-util curve shrinks into the tangent.

Used by the ch. 1 lab (lesson 3) and the ch. 1 note (section 4).
Silent, so numbered step captions under the title narrate it ("Step k of 5").
Render (from the repo root; Manim is in the `anim` dependency group):

    uv run --group anim manim -r 1920,1080 --fps 30 --media_dir <scratch> \
        macroeconomics/chugh/anim/mrs_chord.py MrsChord

then remux with movflags=faststart and copy to macroeconomics/chugh/media/mrs-chord.mp4.
Math is written with Text (no LaTeX needed).
"""
from manim import (Scene, Axes, Dot, Line, Text, VGroup, ValueTracker, DashedLine, SurroundingRectangle,
                   always_redraw, Create, FadeIn, FadeOut, Write, Indicate, UP, DOWN, LEFT, RIGHT, UR, config)
import numpy as np

INK = "#1f2330"
SOFT = "#6b7280"
ACCENT = "#4f46e5"
WARM = "#f59e0b"
OK = "#059669"
config.background_color = "#f6f5f1"
FONT = "Helvetica Neue"

U = 5.0                     # utility level of the curve
A1, A2 = 9.0, 4.0           # the bundle (9, 4): sqrt(9) + sqrt(4) = 5

STEPS = [
    "Start at (9, 4): worth √9 + √4 = 5 utils.",
    "Trade: +7 pizzas, give up just enough sandwiches to stay on the curve.",
    "Rate: 3 sandwiches ÷ 7 pizzas = 0.429 per pizza.",
    "Shrink the trade: 4, 2, 1, 0.5, 0.1 pizzas.",
    "The rate settles on 2/3: the slope of the tangent, the MRS.",
]


def c2(c1):
    return (U - np.sqrt(c1)) ** 2


def T(s, size=28, color=INK, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)


class MrsChord(Scene):
    def construct(self):
        title = T("Sandwiches given up per extra pizza", 38).to_edge(UP, buff=0.3)
        self.caption = None

        def step(k):
            """Swap the caption strip to step k (1-based)."""
            # counter on its own line above the step text; the old caption fades out first
            cap = VGroup(T(f"Step {k} of {len(STEPS)}", 24, ACCENT, weight="BOLD"),
                         T(STEPS[k - 1], 30, INK)).arrange(DOWN, buff=0.12)
            if cap.width > 13.2:
                cap.scale_to_fit_width(13.2)
            cap.next_to(title, DOWN, buff=0.22)
            if self.caption is not None:
                self.play(FadeOut(self.caption), run_time=0.3)
            self.caption = cap
            return [FadeIn(cap, shift=UP * 0.12)]

        ax = Axes(x_range=[0, 17, 2], y_range=[0, 10, 2], x_length=7.4, y_length=4.2,
                  axis_config={"color": SOFT, "include_numbers": False},
                  tips=False).to_edge(LEFT, buff=0.7).shift(DOWN * 0.7)
        # tick numbers as Text (Manim's own numbers need LaTeX)
        nums = VGroup(*[T(str(v), 24, SOFT).next_to(ax.c2p(v, 0), DOWN, buff=0.15) for v in range(0, 17, 2)],
                      *[T(str(v), 24, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.15) for v in range(2, 11, 2)])
        xl = T("c₁ (pizzas)", 26, SOFT).next_to(ax.x_axis, DOWN, buff=0.45).align_to(ax.x_axis, RIGHT)
        yl = T("c₂ (sandwiches)", 26, SOFT).next_to(ax.y_axis, UP, buff=0.15).align_to(ax.y_axis, LEFT)
        curve = ax.plot(c2, x_range=[(U - np.sqrt(10)) ** 2, 16.5], color=ACCENT, stroke_width=5)
        lab = T("u = 5 utils", 26, ACCENT).move_to(ax.c2p(6.9, 8.7))

        self.play(FadeIn(title), Create(ax), FadeIn(nums), FadeIn(xl), FadeIn(yl), run_time=1.2)
        self.play(Create(curve), FadeIn(lab), run_time=1.2)

        # Step 1: the starting bundle
        a = Dot(ax.c2p(A1, A2), radius=0.1, color=ACCENT)
        a_lab = T("(9, 4)", 28, ACCENT).next_to(a, UR, buff=0.08)
        self.play(*step(1), FadeIn(a, scale=1.6), FadeIn(a_lab), run_time=1.0)
        self.wait(2.0)

        h = ValueTracker(7.0)                      # pizzas added: second bundle at c1 = 9 + h

        def b_pt():
            return ax.c2p(A1 + h.get_value(), c2(A1 + h.get_value()))

        def slope():
            return (A2 - c2(A1 + h.get_value())) / h.get_value()

        b = always_redraw(lambda: Dot(b_pt(), radius=0.09, color=WARM))
        chord = always_redraw(lambda: Line(ax.c2p(A1 - 1.5, A2 + 1.5 * slope()),
                                           ax.c2p(A1 + h.get_value() + 1.5, c2(A1 + h.get_value()) - 1.5 * slope()),
                                           color=WARM, stroke_width=4))
        run = always_redraw(lambda: DashedLine(ax.c2p(A1, A2), ax.c2p(A1 + h.get_value(), A2), color=SOFT, stroke_width=3))
        drop = always_redraw(lambda: DashedLine(ax.c2p(A1 + h.get_value(), A2), b_pt(), color=WARM, stroke_width=3))

        rate_on = ValueTracker(0.0)              # the per-pizza line appears in step 3

        def readout():
            hv = h.get_value()
            give = A2 - c2(A1 + hv)
            g = VGroup(
                T(f"+{hv:.2f} pizzas", 32, SOFT),
                T(f"−{give:.2f} sandwiches", 32, WARM),
                T(f"{give / hv:.3f} per pizza", 38, INK, weight="BOLD").set_opacity(rate_on.get_value()),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            return g.to_edge(RIGHT, buff=0.7).shift(UP * 0.3)

        box = always_redraw(readout)

        # Step 2: the trade
        self.play(*step(2), Create(run), Create(drop), FadeIn(b), FadeIn(box), run_time=1.4)
        self.wait(2.4)

        # Step 3: the rate (the chord's steepness)
        self.play(*step(3), Create(chord), rate_on.animate.set_value(1.0), run_time=1.2)
        frame = SurroundingRectangle(box[2], color=INK, buff=0.15, corner_radius=0.1, stroke_width=2)
        self.play(Create(frame), run_time=0.6)
        self.wait(2.2)
        self.play(FadeOut(frame), run_time=0.4)

        # Step 4: shrink the trade, pausing at each size
        self.play(*step(4), run_time=0.8)
        for hv in [4, 2, 1, 0.5, 0.1]:
            self.play(h.animate.set_value(hv), run_time=1.6)
            self.wait(0.7)
        self.play(h.animate.set_value(0.01), run_time=1.0)
        self.wait(0.4)

        # Step 5: the limit is the tangent, the MRS
        tangent = Line(ax.c2p(A1 - 6, A2 + 6 * 2 / 3), ax.c2p(A1 + 6, A2 - 6 * 2 / 3), color=OK, stroke_width=5)
        self.play(*step(5), FadeOut(run), FadeOut(drop), FadeOut(b), Create(tangent), run_time=1.2)
        self.remove(chord)
        res = VGroup(
            T("→ 0.667 = 2/3", 40, OK, weight="BOLD"),
            T("the MRS at (9, 4):", 30, INK),
            T("√c₂ / √c₁ = √4 / √9 = 2/3", 30, INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=0.7).shift(DOWN * 1.9)
        self.play(Write(res), run_time=1.6)
        self.play(Indicate(res[0], color=OK))
        self.wait(3.0)
