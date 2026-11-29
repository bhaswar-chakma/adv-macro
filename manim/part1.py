"""Manim scenes for Part 1 (empirical evidence).

Render (from repo root):
  .venv/bin/manim -qm manim/part1.py VarShock ShockMixing --media_dir manim/_build
then copy the MP4s to site/media/ (see manim/render.sh).
"""
import numpy as np
from manim import *

BLUE_C2 = "#4c6ef5"
ORANGE_C2 = "#e8590c"


class VarShock(Scene):
    """A policy shock hits x at t=0 and spreads to output through the VAR coefficients."""

    def construct(self):
        a1, a2, b1, b2 = 0.5, -0.5, 0.0, 0.8
        H = 12
        x, y = [1.0], [0.0]
        for _ in range(H):
            x.append(b1 * y[-1] + b2 * x[-1])
            y.append(a1 * y[-1] + a2 * x[-2])

        title = Tex(r"A 1-point policy shock in a VAR", font_size=40).to_edge(UP)
        eqs = MathTex(
            r"y_t &= 0.5\,y_{t-1} - 0.5\,x_{t-1}\\ x_t &= 0.8\,x_{t-1}", font_size=34
        ).next_to(title, DOWN)
        self.play(Write(title), FadeIn(eqs))

        def axes(ymin, ymax, label, color):
            ax = Axes(
                x_range=[0, H, 2], y_range=[ymin, ymax, 0.5], x_length=9, y_length=2.1,
                axis_config={"include_tip": False, "font_size": 20}, x_axis_config={"numbers_to_include": range(0, H + 1, 2)},
            )
            lab = Tex(label, font_size=28, color=color).next_to(ax, LEFT, buff=0.2)
            return VGroup(ax, lab)

        gx = axes(0, 1.0, r"policy $x$", BLUE_C2)
        gy = axes(-1.0, 0.5, r"output $y$", ORANGE_C2)
        VGroup(gx, gy).arrange(DOWN, buff=0.5).next_to(eqs, DOWN, buff=0.3)
        self.play(Create(gx), Create(gy))
        axx, axy = gx[0], gy[0]

        dx = [Dot(axx.c2p(t, x[t]), color=BLUE_C2) for t in range(H + 1)]
        dy = [Dot(axy.c2p(t, y[t]), color=ORANGE_C2) for t in range(H + 1)]
        shock = Tex(r"shock: $e_x = 1$", font_size=28, color=YELLOW).next_to(dx[0], UR, buff=0.1)
        self.play(GrowFromCenter(dx[0]), GrowFromCenter(dy[0]), FadeIn(shock))

        for t in range(1, H + 1):
            arrows = [
                Arrow(dx[t - 1].get_center(), dx[t].get_center(), buff=0.08, color=BLUE_C2, stroke_width=3,
                      max_tip_length_to_length_ratio=0.25),
                Arrow(dx[t - 1].get_center(), dy[t].get_center(), buff=0.08, color=GREY_B, stroke_width=2,
                      max_tip_length_to_length_ratio=0.08),
            ]
            rt = 0.6 if t <= 3 else 0.25
            self.play(*[GrowArrow(a) for a in arrows], run_time=rt)
            self.play(GrowFromCenter(dx[t]), GrowFromCenter(dy[t]), *[FadeOut(a) for a in arrows], run_time=rt)
            if t == 2:
                note = Tex(r"$y_2 = 0.5(-0.5) - 0.5(0.8) = -0.65$", font_size=28).next_to(dy[2], DOWN + RIGHT, buff=0.1)
                self.play(FadeIn(note))
                self.wait(1.2)
                self.play(FadeOut(note))

        lx = axx.plot_line_graph(list(range(H + 1)), x, line_color=BLUE_C2, add_vertex_dots=False)
        ly = axy.plot_line_graph(list(range(H + 1)), y, line_color=ORANGE_C2, add_vertex_dots=False)
        self.play(Create(lx), Create(ly), FadeOut(shock))
        t_min = int(np.argmin(y))
        hump = Tex(r"hump: biggest effect after a lag", font_size=28, color=ORANGE_C2).move_to(
            axy.c2p(7.5, -0.8))
        self.play(Write(hump))
        self.wait(2)


class ShockMixing(Scene):
    """Independent structural shocks e are sheared by B into correlated innovations u."""

    def construct(self):
        rng = np.random.default_rng(3)
        pts = rng.normal(size=(250, 2)) * 0.55
        theta, phi = 0.6, 0.5

        plane = NumberPlane(x_range=[-4, 4, 1], y_range=[-3, 3, 1], x_length=8, y_length=6,
                            background_line_style={"stroke_opacity": 0.25})
        xl = MathTex(r"e_y", font_size=34).next_to(plane.x_axis, RIGHT, buff=0.1).shift(LEFT * 0.4 + UP * 0.3)
        yl = MathTex(r"e_x", font_size=34).next_to(plane.y_axis, UP, buff=0.05).shift(RIGHT * 0.4 + DOWN * 0.4)
        dots = VGroup(*[Dot(plane.c2p(*p), radius=0.04, color=BLUE_C2) for p in pts])
        head = Tex(r"Structural shocks: uncorrelated", font_size=36).to_corner(UL)
        self.play(Create(plane), FadeIn(xl, yl), Write(head))
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.005))
        self.wait(1)

        mat = MathTex(r"u = Be,\quad B = \begin{bmatrix}1 & 0.6\\ 0.5 & 1\end{bmatrix}", font_size=36).to_corner(UR)
        self.play(Write(mat))
        B = np.array([[1, theta], [phi, 1]])
        new = pts @ B.T
        self.play(
            *[d.animate.move_to(plane.c2p(*p)).set_color(ORANGE_C2) for d, p in zip(dots, new)],
            Transform(xl, MathTex(r"u_y", font_size=34).move_to(xl)),
            Transform(yl, MathTex(r"u_x", font_size=34).move_to(yl)),
            Transform(head, Tex(r"VAR innovations: correlated", font_size=36).to_corner(UL)),
            run_time=3,
        )
        self.wait(1)
        q = Tex(r"We only see the orange cloud.\\Which $B$ made it? 3 numbers, 4 unknowns.", font_size=32)
        q.to_edge(DOWN).add_background_rectangle(opacity=0.85)
        self.play(FadeIn(q))
        self.wait(2.5)
