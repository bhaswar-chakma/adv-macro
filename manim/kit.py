"""Shared kit for narrated clips (rules: _manim-rules.md, synced from tidylearning 2026-12-14).

- Dark look (user, 2026-11-30), Full HD.
- One caption line per step (no "Step k of n"); a small reference in the bottom-right corner, "▸ 1.1 c1.6".
- Kokoro am_michael narration with word times: `until("word")` waits for the spoken word, `point(mob)` moves the
  pointer box there, `brace(mobs)` spans several adjacent items.
- `countdown()` for pause-and-predict; `card()` for a named rule kept on screen.
- The cue sheet (start, file) goes to _build/audio/<Scene>.json; mix with checks/lib/narrate.py.
"""
import hashlib
import json
import re
from pathlib import Path

import numpy as np
from manim import *

INK, SOFT, ACCENT, WARM, OK, BAD = "#ececf1", "#9aa0ab", "#8b93ff", "#fbbf24", "#34d399", "#f87171"
PANEL = "#1b1d24"
config.background_color = "#0d0e12"
FONT = "Helvetica Neue"
AUDIO = Path(__file__).parent / "_build" / "audio"
VOICE = "am_michael"   # Kokoro, chosen by the user 2026-11-30
_pipe = {}


def T(s, size=30, color=INK, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)


def M(*parts, size=48, color=INK):
    return MathTex(*parts, font_size=size, color=color)


def speak(text):
    """Synthesize one line with Kokoro (cached); return (wav path, seconds, [(word, start_s), ...])."""
    AUDIO.mkdir(parents=True, exist_ok=True)
    key = hashlib.md5(f"kokoro-timed|{VOICE}|{text}".encode()).hexdigest()[:12]
    wav, meta = AUDIO / f"{key}.wav", AUDIO / f"{key}.words.json"
    if not (wav.exists() and meta.exists()):
        from kokoro import KPipeline
        import soundfile as sf
        if "a" not in _pipe:
            _pipe["a"] = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")
        chunks, words, off = [], [], 0.0
        for r in _pipe["a"](text, voice=VOICE):
            a = r.audio.numpy() if hasattr(r.audio, "numpy") else np.asarray(r.audio)
            for tk in r.tokens:
                if tk.start_ts is not None and re.search(r"\w", tk.text):
                    words.append((tk.text, round(off + tk.start_ts, 3)))
            chunks.append(a)
            off += len(a) / 24000
        sf.write(wav, np.concatenate(chunks), 24000)
        json.dump({"dur": off, "words": words}, open(meta, "w"))
    m = json.load(open(meta))
    return str(wav), m["dur"], m["words"]


class Lesson(Scene):
    """Narrated scene. Subclass sets TITLE, REF ("1.1 c1"), STEPS (captions) and SAY (one spoken line per step).
    In construct(): self.begin(); then for each step k: self.play(*self.step(k), ...); self.until("word"); ...; self.hold()."""
    TITLE = ""
    REF = ""
    STEPS: list = []
    SAY: list = []
    PAUSE = 0.5

    # --- frame ---------------------------------------------------------------------------------------------
    def begin(self):
        assert len(self.STEPS) == len(self.SAY), "one spoken line per caption"
        self.title = T(self.TITLE, 40).to_edge(UP, buff=0.3)
        self.caption, self.ptr, self._cues = None, None, []
        self.ref = T(f"▸ {self.REF}.1", 16, SOFT).to_corner(DR, buff=0.15)
        self.add(self.ref)
        self.play(FadeIn(self.title), run_time=0.6)

    def step(self, k):
        """Fade the old caption, start line k; returns the animations that bring in the new caption."""
        cap = T(self.STEPS[k - 1], 30)
        if cap.width > 13.2:
            cap.scale_to_fit_width(13.2)
        cap.next_to(self.title, DOWN, buff=0.25)
        if self.caption is not None:
            self.play(FadeOut(self.caption), run_time=0.3)
        self.caption = cap
        new_ref = T(f"▸ {self.REF}.{k}", 16, SOFT).to_corner(DR, buff=0.15)
        self.remove(self.ref)
        self.ref = new_ref
        self.add(self.ref)
        path, dur, words = speak(self.SAY[k - 1])
        self._t0 = self.renderer.time
        self._words = words
        self._cues.append({"t": round(self._t0, 3), "file": path, "dur": round(dur, 3), "step": k})
        json.dump(self._cues, open(AUDIO / f"{type(self).__name__}.json", "w"), indent=1)
        self._end = self._t0 + dur + self.PAUSE
        return [FadeIn(cap, shift=UP * 0.12)]

    def word_time(self, word, occ=1):
        n = 0
        for w, t in self._words:
            if w.lower().strip(".,;:!?") == word.lower():
                n += 1
                if n == occ:
                    return self._t0 + t
        raise ValueError(f"cue word {word!r} (#{occ}) not in line: {[w for w, _ in self._words]}")

    def until(self, word, occ=1, offset=0.0):
        """Wait until the narration says `word` (its occ-th occurrence in this step's line)."""
        left = self.word_time(word, occ) + offset - self.renderer.time
        if left > 0.04:
            self.wait(left)

    def hold(self, extra=0.0):
        left = self._end + extra - self.renderer.time
        if left > 0.04:
            self.wait(left)

    def clear_but(self, *keep):
        """FadeOut animations for everything on screen except the title, caption, corner ref and `keep`."""
        fixed = {id(self.title), id(self.caption), id(self.ref)} | {id(k) for k in keep}
        gone = [m for m in self.mobjects if id(m) not in fixed and m is not self.ptr]
        gone += [b for b in getattr(self, "_inputs", []) if b not in gone]
        self._inputs = []
        if self.ptr is not None:
            gone.append(self.ptr)
            self.ptr = None
        return [FadeOut(Group(*gone))] if gone else []

    # --- pointers ------------------------------------------------------------------------------------------
    def point(self, mob, color=WARM, buff=0.12, run_time=0.35, inputs=()):
        """Move the pointer box onto `mob` (the thing the voice names). `inputs`: the numbers that produced it
        (rule 2026-12-16: a highlighted result also highlights its inputs), boxed thinner in ACCENT at the same moment."""
        box = SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.08, stroke_width=5)
        anims = self._drop_inputs()
        new_in = [SurroundingRectangle(m, color=ACCENT, buff=0.07, corner_radius=0.06, stroke_width=3) for m in inputs]
        anims += [Create(b) for b in new_in]
        if self.ptr is None:
            self.ptr = box
            self.play(Create(box), *anims, run_time=run_time)
        else:
            self.play(Transform(self.ptr, box), *anims, run_time=run_time)
        self._inputs = new_in

    def _drop_inputs(self):
        old = getattr(self, "_inputs", [])
        self._inputs = []
        return [FadeOut(b) for b in old]

    def unpoint(self, run_time=0.25):
        anims = self._drop_inputs()
        if self.ptr is not None:
            anims.append(FadeOut(self.ptr))
            self.ptr = None
        if anims:
            self.play(*anims, run_time=run_time)

    def brace(self, mobs, direction=RIGHT, color=WARM, label=None):
        """A brace spanning a run of adjacent items, with an optional label; returns the group (caller removes it)."""
        b = Brace(VGroup(*mobs) if isinstance(mobs, (list, tuple)) else mobs, direction, color=color)
        g = VGroup(b)
        if label is not None:
            g.add(label.next_to(b, direction, buff=0.15))
        self.play(FadeIn(g), run_time=0.4)
        return g

    # --- pause and predict ---------------------------------------------------------------------------------
    def countdown(self, n=3, where=None):
        ring = Circle(radius=0.45, color=WARM, stroke_width=5)
        ring.move_to(where if where is not None else RIGHT * 6 + DOWN * 2.6)
        num = T(str(n), 40, WARM).move_to(ring)
        self.play(Create(ring), FadeIn(num), run_time=0.3)
        for k in range(n, 0, -1):
            new = T(str(k), 40, WARM).move_to(ring)
            self.remove(num)
            num = new
            self.add(num)
            self.wait(0.7 if k == n else 1.0)
        self.play(FadeOut(ring), FadeOut(num), run_time=0.3)

    # --- named rule card -----------------------------------------------------------------------------------
    def card(self, head, body, width=None):
        """A rule card (heading + MathTex/Text body) on a dark panel; returns the group, not yet added."""
        h = T(head, 22, SOFT)
        g = VGroup(h, body).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        bg = RoundedRectangle(width=(width or g.width + 0.5), height=g.height + 0.4, corner_radius=0.12,
                              fill_color=PANEL, fill_opacity=1, stroke_color=SOFT, stroke_width=1.5)
        bg.move_to(g).set_z_index(-1)
        return VGroup(bg, g)


class Table(VGroup):
    """A small table of MathTex cells on a fixed grid. cells[r][c]; header row r = 0. Empty cells are placeholders
    (an invisible dot at the cell centre) so move_to works; fill them later with set_cell()."""

    def __init__(self, rows, widths, row_h=0.72, size=40, head_size=34, head_color=SOFT):
        super().__init__()
        self.widths, self.row_h, self.size = widths, row_h, size
        xs = np.cumsum([0] + widths[:-1]) + np.array(widths) / 2
        self.xs = xs - sum(widths) / 2
        self.cells = []
        for r, row in enumerate(rows):
            line = []
            for c, v in enumerate(row):
                pos = np.array([self.xs[c], -r * row_h, 0])
                if v == "":
                    m = Dot(radius=0.001, fill_opacity=0).move_to(pos)
                else:
                    m = MathTex(v, font_size=head_size if r == 0 else size,
                                color=head_color if r == 0 else INK).move_to(pos)
                line.append(m)
                self.add(m)
            self.cells.append(line)
        top = row_h / 2
        self.rule = Line([-sum(widths) / 2, -top, 0], [sum(widths) / 2, -top, 0], color=SOFT, stroke_width=2)
        self.add(self.rule)

    def cell_pos(self, r, c):
        return self.cells[r][c].get_center() if not isinstance(self.cells[r][c], Dot) else self.cells[r][c].get_center()

    def column(self, c, rows=None):
        rows = rows or range(len(self.cells))
        return VGroup(*[self.cells[r][c] for r in rows])

    def row(self, r):
        return VGroup(*self.cells[r])

    def make(self, r, c, tex, color=INK, size=None):
        """A new cell mobject at (r, c), not added; caller animates it in and calls put()."""
        return MathTex(tex, font_size=size or self.size, color=color).move_to(self.cells[r][c].get_center())

    def put(self, r, c, mob):
        self.remove(self.cells[r][c])
        self.cells[r][c] = mob
        self.add(mob)
