"""Manim clips for Part 1 (empirical evidence). Follows _manim-rules.md: Full HD, light theme, step captions.

Render (repo root):
  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/part1.py VarShock ShockMixing
then remux + poster:
  .venv/bin/python checks/lib/remux.py manim/_build/videos/part1/1080p30/VarShock.mp4 site/media/var-shock.mp4 site/media/var-shock-poster.jpg 3
  .venv/bin/python checks/lib/remux.py manim/_build/videos/part1/1080p30/ShockMixing.mp4 site/media/shock-mixing.mp4 site/media/shock-mixing-poster.jpg 3

  .venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/part1.py MvToGrowth
  .venv/bin/python checks/lib/remux.py manim/_build/videos/part1/1080p30/MvToGrowth.mp4 site/media/mv-growth.mp4 site/media/mv-growth-poster.jpg 9

Used by: lab 1.1 + note 1.1 (MvToGrowth, narrated), lab 1.5 + note 1.5 (VarShock), lab 1.6 + note 1.6 (ShockMixing).
"""
import hashlib
import json
import os
import subprocess
from pathlib import Path

import numpy as np
from pydub import AudioSegment
from manim import *

# Dark look (user, 2026-11-30): near-black background, light ink, brighter accents
INK, SOFT, ACCENT, WARM, OK = "#ececf1", "#9aa0ab", "#8b93ff", "#fbbf24", "#34d399"
config.background_color = "#0d0e12"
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


AUDIO = Path(__file__).parent / "_build" / "audio"
# Voice: env TTS="say:Samantha" (macOS) or "kokoro:af_heart" (local neural, hexgrad/Kokoro-82M; voices bf_/bm_ are British).
TTS = os.environ.get("TTS", "kokoro:am_michael")   # chosen by the user 2026-11-30
RATE = 170   # words per minute for `say`
_kokoro = {}


def speak(text):
    """Synthesize one narration line (cached by engine, voice and text); return (path, seconds)."""
    engine, voice = TTS.split(":")
    AUDIO.mkdir(parents=True, exist_ok=True)
    key = hashlib.md5(f"{engine}|{voice}|{RATE}|{text}".encode()).hexdigest()[:12]
    if engine == "say":
        f = AUDIO / f"{key}.aiff"
        if not f.exists():
            subprocess.run(["say", "-v", voice, "-r", str(RATE), "-o", str(f), text], check=True)
    elif engine == "kokoro":
        f = AUDIO / f"{key}.wav"
        if not f.exists():
            from kokoro import KPipeline
            import soundfile as sf
            lang = "b" if voice[0] == "b" else "a"
            if lang not in _kokoro:
                _kokoro[lang] = KPipeline(lang_code=lang, repo_id="hexgrad/Kokoro-82M")
            sf.write(f, np.concatenate([a for _, _, a in _kokoro[lang](text, voice=voice)]), 24000)
    else:
        raise ValueError(f"unknown TTS engine {engine}")
    return str(f), len(AudioSegment.from_file(f)) / 1000


class Narrated(Captioned):
    """Captioned scene with one spoken line per step. step(k) starts the line once the old caption is gone;
    hold() waits until the line has finished (plus a short pause) before the next step.
    The cue sheet (start time, audio file) goes to _build/audio/<Scene>.json; checks/lib/narrate.py mixes it in with ffmpeg
    (Manim's own add_sound dropped the first lines in v0.22)."""
    SAY: list = []
    PAUSE = 0.6

    def step(self, k):
        anims = super().step(k)
        path, dur = speak(self.SAY[k - 1])
        if k == 1:
            self._cues = []
        self._cues.append({"t": round(self.renderer.time, 3), "file": path, "dur": round(dur, 3)})
        json.dump(self._cues, open(AUDIO / f"{type(self).__name__}.json", "w"), indent=1)
        self._end = self.renderer.time + dur + self.PAUSE
        return anims

    def hold(self, extra=0.0):
        left = self._end + extra - self.renderer.time
        if left > 0.05:
            self.wait(left)


class MvToGrowth(Narrated):
    STEPS = [
        "Start: money × velocity = price level × real output. An identity.",
        "Take logs of both sides: each product becomes a sum.",
        "Write the same equation one period earlier, at t − 1.",
        "Subtract term by term: each change in a log, Δln, is a growth rate.",
        "Name them: μ = money growth, π = inflation, g = real growth.",
        "Solve for inflation: π = μ + Δln V − g.",
        "Try it (illustrative): μ = 8%, velocity steady, g = 2%, so π = 6%.",
    ]
    SAY = [
        "Start with the quantity equation. Money, times velocity, equals the price level, times real output. "
        "It holds by definition.",
        "Take logs of both sides. The log of a product is the sum of the logs, so every product becomes a sum.",
        "Now write the same equation one period earlier, at time t minus one.",
        "Subtract the earlier line from the later one, term by term. "
        "Each change in a log is a growth rate. We write it delta log.",
        "Give them names. Money growth is mew. Inflation is pie. Real output growth is g.",
        "Move g to the other side. Inflation equals money growth, plus velocity growth, minus real growth.",
        "Try some numbers. Money grows eight percent, velocity is steady, and output grows two percent. "
        "Inflation is eight, plus zero, minus two. Six percent.",
    ]

    def construct(self):
        self.setup_title("From MV = PY to inflation")
        M = lambda *parts, size=60, color=INK: MathTex(*parts, font_size=size, color=color)

        # Step 1: the identity, with a word under each letter
        eq0 = M("M", r"\cdot", "V", "=", "P", r"\cdot", "Y", size=96).move_to(UP * 0.3)
        # labels alternate below / above so the long ones don't collide
        words = VGroup(*[T(w, 28, SOFT).next_to(eq0[i], d, buff=0.35)
                         for i, w, d in [(0, "money", DOWN), (2, "velocity", UP), (4, "price level", DOWN), (6, "real output", UP)]])
        self.play(*self.step(1), Write(eq0), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.1) for w in words], lag_ratio=0.3), run_time=1.4)
        self.hold()

        # Step 2: logs at date t
        y1, y2, y3 = 0.9, -0.15, -1.45
        terms = lambda s: [rf"\ln M_{{{s}}}", "+", rf"\ln V_{{{s}}}", "=", rf"\ln P_{{{s}}}", "+", rf"\ln Y_{{{s}}}"]
        l1 = M(*terms("t")).move_to(UP * y1)
        self.play(*self.step(2), FadeOut(words), ReplacementTransform(eq0, l1), run_time=1.4)
        self.hold()

        # Step 3: the same at t - 1, '=' signs lined up
        l2 = M(*terms("t-1"), color=SOFT)
        l2.shift(UP * y2 + RIGHT * (l1[3].get_x() - l2[3].get_x()))
        self.play(*self.step(3), TransformFromCopy(l1, l2), run_time=1.4)
        self.hold()

        # Step 4: subtract, term by term
        minus = MathTex("-", font_size=60, color=WARM).next_to(l2, LEFT, buff=0.35)
        yr = l2.get_bottom()[1] - 0.3
        rule = Line([minus.get_left()[0] - 0.1, yr, 0], [max(l1.get_right()[0], l2.get_right()[0]) + 0.1, yr, 0],
                    color=INK, stroke_width=3)
        l3 = M(r"\Delta\ln M_t", "+", r"\Delta\ln V_t", "=", r"\Delta\ln P_t", "+", r"\Delta\ln Y_t")
        l3.shift(UP * y3 + RIGHT * (l1[3].get_x() - l3[3].get_x()))
        self.play(*self.step(4), FadeIn(minus), Create(rule), run_time=0.8)
        self.play(*[TransformFromCopy(VGroup(l1[i], l2[i]), l3[i]) for i in range(7)], run_time=1.8)
        self.hold()

        # Step 5: braces with names
        names = [(0, r"\mu", ACCENT, "money growth"), (4, r"\pi", WARM, "inflation"), (6, "g", OK, "real growth")]
        tags = VGroup()
        for i, sym, col, word in names:
            l3[i].set_color(col)
            b = Brace(l3[i], DOWN, buff=0.1, color=col)
            tags.add(VGroup(b, MathTex(sym, font_size=56, color=col).next_to(b, DOWN, buff=0.1),
                            ).add(T(word, 24, col).next_to(b, DOWN, buff=0.75)))
        self.play(*self.step(5), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in tags], lag_ratio=0.45), run_time=2.2)
        self.hold()

        # Step 6: solve for inflation
        res = M(r"\pi", "=", r"\mu", "+", r"\Delta\ln V", "-", "g", size=96).move_to(UP * 0.35)
        for i, c in [(0, WARM), (2, ACCENT), (6, OK)]:
            res[i].set_color(c)
        box = SurroundingRectangle(res, color=ACCENT, buff=0.3, corner_radius=0.12, stroke_width=4)
        self.play(*self.step(6), FadeOut(VGroup(l1, l2, minus, rule)), run_time=0.6)
        self.play(ReplacementTransform(VGroup(l3, tags), res), run_time=1.6)
        self.play(Create(box), run_time=0.6)
        self.hold()

        # Step 7: numbers flow out of the symbols into one line
        row = MathTex(r"\pi", "=", "8", "+", "0", "-", "2", "=", r"6\%", font_size=88, color=INK).move_to(DOWN * 1.7)
        for i, c in [(0, WARM), (2, ACCENT), (6, OK), (8, WARM)]:
            row[i].set_color(c)
        self.play(*self.step(7), LaggedStart(*[TransformFromCopy(res[i], row[i]) for i in range(7)], lag_ratio=0.3),
                  run_time=3.2)
        self.play(FadeIn(row[7]), FadeIn(row[8], scale=1.4), run_time=0.8)
        self.play(Indicate(row[8], color=WARM, scale_factor=1.3))
        self.hold(1.5)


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
