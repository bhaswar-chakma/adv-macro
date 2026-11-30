# Manim clip rules

Adapted from tidylearning (2026-11-29). Read before making or reviewing a clip.

- **When:** whenever a clip might explain something better than the figures, make one without being asked:
  anything that combines, moves or builds up step by step (shocks propagating, derivations moving, a process repeated).
  Don't repeat a figure the user already drives as a clip; the clip shows the "why" that the figures can't. 15–40 s. **Narrated (decided 2026-11-30) plus on-screen captions** (captions stay for muted phones and accessibility).
- **Step captions** (shown even with narration): a caption strip under the title narrates the clip one step at a time. Put "Step k of n"
  (bold, accent) on its own line above the step text, which is at most ~70 characters, scaled to fit 13.2 units. The old caption
  fades out before the new one fades in. Each caption starts with its action and stays at least 2 s. Use "Idea k of n" for concept build-ups.
  A number appears only at the step that explains it. The same steps go in the video's text fallback.
  Template: `manim/_template_step_captions.py` (from tidylearning; it uses `Text`, but we **have LaTeX**, so `MathTex` is fine here).
- **Look: dark** (user, 2026-11-30): background `#0d0e12`, ink `#ececf1`, soft `#9aa0ab`, accent `#8b93ff`, warm `#fbbf24`, ok `#34d399`.
  All clips use it (constants at the top of `manim/part1.py`).
  Text at least 26 px at 1280 wide so it reads on phones.
- **Files:** scenes in `manim/partN.py`. Output goes to `site/media/<name>.mp4` + `<name>-poster.jpg` (a frame from before the answer shows).
- **Render:** `.venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/partN.py Scene`, then remux with
  faststart and a poster: `.venv/bin/python checks/lib/remux.py <in.mp4> site/media/<name>.mp4 site/media/<name>-poster.jpg <t>`.
- **Embed** as a numbered figure:
  `::: {#fig-name}` + `<video controls playsinline preload="metadata" poster="…-poster.jpg" src="….mp4"></video>` +
  a text fallback with the steps and numbers + caption. In a lab, add a "Watch" screen with a question about the clip that gates Continue.
- **Double-check:** extract frames (`checks/lib/frames.py video out t1 t2 …`) and recheck every number shown. Check that
  labels don't overlap curves. Play it in headless Chrome over a Range-capable server (`checks/lib/serve.mjs`).

## Audio (voice chosen 2026-11-30: Kokoro `am_michael`)
- Voice: **Kokoro** (local neural TTS, `hexgrad/Kokoro-82M`, Apache-2.0, installed in `.venv`), voice `am_michael`. The user compared it
  with macOS Samantha and Kokoro af_heart and picked it. Default in `manim/part1.py` (`TTS`); override with env
  `TTS=kokoro:<voice>` or `TTS=say:<voice>` only for trials.
- Subclass `Narrated` in `manim/part1.py`: `STEPS` (captions) + `SAY` (one spoken line per step). `step(k)` starts the line after the
  old caption fades; `hold()` waits until the line ends (+0.6 s). Lines are cached in `manim/_build/audio/`, and the scene writes a
  cue sheet `manim/_build/audio/<Scene>.json`.
- **Don't use Manim's `add_sound`**: in v0.22 it silently dropped the first lines. Mix with ffmpeg instead (it also normalises loudness
  to −16 LUFS, peak −1.5 dB): `.venv/bin/python checks/lib/narrate.py <silent.mp4> manim/_build/audio/<Scene>.json <narrated.mp4>`,
  then `remux.py` (it keeps audio).
- LaTeX needs TinyTeX on PATH: `export PATH=$(echo ~/Library/TinyTeX/bin/*):$PATH`.
- Spell symbols phonetically in `SAY` ("mew" for μ, "pie" for π); also hard names (Phillips, Friedman–Schwartz).
- Check: RMS per second over the whole clip (no silent stretch), peak below −1 dB, `webkitAudioDecodedByteCount > 0` in `checks/part1-video.mjs`.
- Narration makes clips longer (1.1: 65 s for 7 steps with am_michael); keep lines short.
- Existing clips (var-shock, shock-mixing) still need narration.
