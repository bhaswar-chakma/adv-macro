"""Manim clips for Part 1 (empirical evidence). Follows _manim-rules.md: Full HD, light theme, step captions.

Render (repo root):
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/part1.py VarShock ShockMixing
then remux + poster:
  .venv/bin/python checks/lib/remux.py manim/_build/videos/part1/1080p30/VarShock.mp4 site/media/var-shock.mp4 site/media/var-shock-poster.jpg 3
  .venv/bin/python checks/lib/remux.py manim/_build/videos/part1/1080p30/ShockMixing.mp4 site/media/shock-mixing.mp4 site/media/shock-mixing-poster.jpg 3

Used by: lab 1.5 + note 1.5 (VarShock), lab 1.6 + note 1.6 (ShockMixing).
"""
import numpy as np
from manim import *

INK, SOFT, ACCENT, WARM, OK = "#1f2330", "#6b7280", "#4f46e5", "#f59e0b", "#059669"
config.background_color = "#f6f5f1"
FONT = "Helvetica Neue"


def T(s, size=30, color=INK, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)


class Captioned(Scene):
    """Scene with a title and a 'Step k of n' caption strip under it."""
    STEPS: list = []
    WORD = "Step"

    def setup_title(self, text):
        self.title = T(text, 40).to_edge(UP, buff=0.3)
        self.caption = None
        self.play(FadeIn(self.title), run_time=0.6)

    def step(self, k):
        cap = VGroup(T(f"{self.WORD} {k} of {len(self.STEPS)}", 24, ACCENT, weight="BOLD"),
                     T(self.STEPS[k - 1], 30)).arrange(DOWN, buff=0.12)
        if cap.width > 13.2:
            cap.scale_to_fit_width(13.2)
        cap.next_to(self.title, DOWN, buff=0.22)
        if self.caption is not None:
            self.play(FadeOut(self.caption), run_time=0.3)
        self.caption = cap
        return [FadeIn(cap, shift=UP * 0.12)]


class VarShock(Captioned):
    STEPS = [
        "Shock: the policy rate x jumps by 1 at t = 0. Output y hasn't moved yet.",
        "Policy decays: each quarter x keeps 80% of itself, x = 0.8 × last x.",
        "Output reacts with a lag: y gets −0.5 × last quarter's x.",
        "Momentum adds up: y also keeps half of itself, so y₂ = −0.25 − 0.40 = −0.65.",
        "The fall peaks after two quarters, then fades: a hump-shaped response.",
    ]

    def construct(self):
        a1, a2, b2 = 0.5, -0.5, 0.8
        H = 12
        x, y = [1.0], [0.0]
        for _ in range(H):
            x.append(b2 * x[-1])
            y.append(a1 * y[-1] + a2 * x[-2])
        self.setup_title("A 1-point policy shock in a two-variable VAR")

        def axes(ymin, ymax, step, name, color):
            ax = Axes(x_range=[0, H, 1], y_range=[ymin, ymax, step], x_length=10.5, y_length=2.0,
                      axis_config={"color": SOFT, "include_tip": False}, tips=False)
            ticks = VGroup(*[T(str(t), 22, SOFT).next_to(ax.c2p(t, ymin), DOWN, buff=0.12) for t in range(0, H + 1, 2)])
            yt = VGroup(*[T(f"{v:g}".replace("-", "−"), 22, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.12)
                          for v in np.arange(ymin, ymax + 1e-9, step)])
            lab = T(name, 28, color).next_to(ax, LEFT, buff=0.75)
            return ax, VGroup(ax, ticks, yt, lab)

        axx, gx = axes(0, 1, 0.5, "policy x", ACCENT)
        axy, gy = axes(-0.8, 0, 0.4, "output y", WARM)
        VGroup(gx, gy).arrange(DOWN, buff=0.55).to_edge(DOWN, buff=0.45).shift(RIGHT * 0.5)
        zero_y = DashedLine(axy.c2p(0, 0), axy.c2p(H, 0), color=SOFT, stroke_width=2)
        self.play(FadeIn(gx), FadeIn(gy), Create(zero_y), run_time=1)

        dx = [Dot(axx.c2p(t, x[t]), radius=0.08, color=ACCENT) for t in range(H + 1)]
        dy = [Dot(axy.c2p(t, y[t]), radius=0.08, color=WARM) for t in range(H + 1)]
        self.play(*self.step(1), FadeIn(dx[0], scale=1.8), FadeIn(dy[0], scale=1.8))
        self.wait(1.6)

        self.play(*self.step(2))
        self.play(FadeIn(dx[1]), FadeIn(dx[2]), run_time=0.8)
        self.play(FadeIn(T("0.8", 24, ACCENT).next_to(dx[1], UP, buff=0.1)), FadeIn(T("0.64", 24, ACCENT).next_to(dx[2], UP, buff=0.1)))
        self.wait(1.2)

        self.play(*self.step(3))
        arr = Arrow(dx[0].get_center(), dy[1].get_center(), buff=0.1, color=SOFT, stroke_width=4, max_tip_length_to_length_ratio=0.06)
        self.play(GrowArrow(arr), FadeIn(dy[1]))
        self.play(FadeIn(T("−0.5", 24, WARM).next_to(dy[1], DOWN, buff=0.1)))
        self.wait(1.4)

        self.play(*self.step(4), FadeOut(arr))
        self.play(FadeIn(dy[2]), FadeIn(T("−0.65", 24, WARM).next_to(dy[2], DOWN, buff=0.1)))
        self.wait(1.6)

        self.play(*self.step(5))
        for t in range(3, H + 1):
            self.play(FadeIn(dx[t]), FadeIn(dy[t]), run_time=0.18)
        lx = axx.plot_line_graph(list(range(H + 1)), x, line_color=ACCENT, add_vertex_dots=False, stroke_width=4)
        ly = axy.plot_line_graph(list(range(H + 1)), y, line_color=WARM, add_vertex_dots=False, stroke_width=4)
        self.play(Create(lx), Create(ly), run_time=1.2)
        self.play(Indicate(dy[2], color=WARM, scale_factor=1.8))
        self.wait(2.5)


class ShockMixing(Captioned):
    WORD = "Idea"
    STEPS = [
        "Start with two independent shocks: e_y (output) and e_x (policy).",
        "Mix them: u_y = e_y + 0.6 e_x and u_x = 0.5 e_y + e_x.",
        "The cloud tilts: the VAR innovations u_y and u_x are correlated.",
        "We only see the tilted cloud: 3 numbers in the data, 4 unknowns.",
    ]

    def construct(self):
        rng = np.random.default_rng(3)
        pts = rng.normal(size=(250, 2)) * 0.5
        B = np.array([[1, 0.6], [0.5, 1]])
        self.setup_title("Why VAR innovations are mixtures of shocks")
        plane = NumberPlane(x_range=[-3, 3, 1], y_range=[-2.2, 2.2, 1], x_length=7.5, y_length=5.2,
                            background_line_style={"stroke_color": SOFT, "stroke_opacity": 0.25},
                            axis_config={"color": SOFT}).to_edge(DOWN, buff=0.35).shift(LEFT * 2.2)
        xl = T("e_y", 30, SOFT).next_to(plane.x_axis.get_end(), DOWN, buff=0.15)
        yl = T("e_x", 30, SOFT).next_to(plane.y_axis.get_end(), RIGHT, buff=0.15)
        dots = VGroup(*[Dot(plane.c2p(*p), radius=0.045, color=ACCENT) for p in pts])
        self.play(Create(plane), FadeIn(xl), FadeIn(yl), run_time=1)
        self.play(*self.step(1), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.004), run_time=1.6)
        corr0 = np.corrcoef(pts.T)[0, 1]
        r0 = T(f"correlation = {corr0:.2f}".replace("-", "−"), 30, ACCENT).move_to(RIGHT * 4.6 + DOWN * 0.5)
        self.play(FadeIn(r0)); self.wait(1.5)

        mat = MathTex(r"B = \begin{bmatrix}1 & 0.6\\ 0.5 & 1\end{bmatrix}", color=INK, font_size=46).move_to(RIGHT * 4.6 + UP * 1.0)
        self.play(*self.step(2), Write(mat)); self.wait(1.5)

        new = pts @ B.T
        corr1 = np.corrcoef(new.T)[0, 1]
        r1 = T(f"correlation = {corr1:.2f}", 30, WARM).move_to(r0)
        self.play(*self.step(3), *[d.animate.move_to(plane.c2p(*p)).set_color(WARM) for d, p in zip(dots, new)],
                  Transform(xl, T("u_y", 30, SOFT).move_to(xl)), Transform(yl, T("u_x", 30, SOFT).move_to(yl)),
                  Transform(r0, r1), run_time=3)
        self.wait(1.5)

        q = VGroup(T("Data: Var(u_y), Var(u_x), Cov", 28), T("Unknowns: θ, φ, σ²_y, σ²_x", 28)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        q.move_to(RIGHT * 4.4 + DOWN * 2.0)
        self.play(*self.step(4), FadeIn(q)); self.wait(3)
