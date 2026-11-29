# Manim clip rules

Adapted from tidylearning (2026-11-29). Read before making or reviewing a clip.

- **When:** whenever a clip might explain something better than the figures, make one without being asked:
  anything that combines, moves or builds up step by step (shocks propagating, derivations moving, a process repeated).
  Don't repeat a figure the user already drives as a clip; the clip shows the "why" that the figures can't. 15–40 s, silent, on-screen text.
- **Step captions** (no audio): a caption strip under the title narrates the clip one step at a time. Put "Step k of n"
  (bold, accent) on its own line above the step text, which is at most ~70 characters, scaled to fit 13.2 units. The old caption
  fades out before the new one fades in. Each caption starts with its action and stays at least 2 s. Use "Idea k of n" for concept build-ups.
  A number appears only at the step that explains it. The same steps go in the video's text fallback.
  Template: `manim/_template_step_captions.py` (from tidylearning; it uses `Text`, but we **have LaTeX**, so `MathTex` is fine here).
- **Look:** light background `#f6f5f1`, ink `#1f2330`, accent `#4f46e5`, warm `#f59e0b`, ok `#059669`, to match the site.
  Text at least 26 px at 1280 wide so it reads on phones.
- **Files:** scenes in `manim/partN.py`. Output goes to `site/media/<name>.mp4` + `<name>-poster.jpg` (a frame from before the answer shows).
- **Render:** `.venv/bin/manim -r 1920,1080 --fps 30 --media_dir manim/_build manim/partN.py Scene`, then remux with
  faststart and a poster: `.venv/bin/python checks/lib/remux.py <in.mp4> site/media/<name>.mp4 site/media/<name>-poster.jpg <t>`.
  (`manim/render.sh` does the quick 720p version for drafts.)
- **Embed** as a numbered figure:
  `::: {#fig-name}` + `<video controls playsinline preload="metadata" poster="…-poster.jpg" src="….mp4"></video>` +
  a text fallback with the steps and numbers + caption. In a lab, add a "Watch" screen with a question about the clip that gates Continue.
- **Double-check:** extract frames (`checks/lib/frames.py video out t1 t2 …`) and recheck every number shown. Check that
  labels don't overlap curves. Play it in headless Chrome over a Range-capable server (`checks/lib/serve.mjs`).
