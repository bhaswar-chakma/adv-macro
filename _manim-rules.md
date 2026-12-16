# Manim clip rules

Adapted from tidylearning (2026-11-29); synced with all its clip rules 2026-12-14. Read before making or reviewing a clip.

- **When:** whenever a clip might explain something better than the figures, make one without being asked:
  anything that combines, moves or builds up step by step (shocks propagating, derivations moving, a process repeated).
  Don't repeat a figure the user already drives as a clip; the clip shows the "why" that the figures can't.
  **Narrated (decided 2026-11-30) plus on-screen captions** (captions stay for muted phones and accessibility).
- **One full-explanation clip per mini section** (tidylearning rule 2026-11-30, replaces the old 15–40 s limit): after each
  mini section of a note, or a group of short sections (grouped by length), a clip that explains every detail of it, step by step.
  Full explanation is the key; aim for 2–4 minutes and one idea per clip (split rather than run long). It goes in the note
  (numbered figure in that section) and in the lab (Watch screen with a question). **The plan names each clip** (which sections
  it covers); the user's OK on the plan is the OK to build it.
- **Lecture page:** a topic with narrated clips gets `site/sergio/NN-part/lecture/NN-topic.qmd`: its clips in order, each with a short
  heading and a link to its note section, no questions. Each finished clip goes on the lecture page at once. Study order:
  lecture → lab → note. The hub table gains a Lecture column ("—" where none). Short silent clips are not listed.
- **Step captions** (shown even with narration; for narrated clips see "No Step k of n" below): a caption strip under the title narrates the clip one step at a time. Put "Step k of n"
  (bold, accent) on its own line above the step text, which is at most ~70 characters, scaled to fit 13.2 units. The old caption
  fades out before the new one fades in. Each caption starts with its action and stays at least 2 s. Use "Idea k of n" for concept build-ups.
  A number appears only at the step that explains it. The same steps go in the video's text fallback.
  Template: `manim/_template_step_captions.py` (from tidylearning; it uses `Text`, but we **have LaTeX**, so `MathTex` is fine here).
- **Look: dark** (user, 2026-11-30): background `#0d0e12`, ink `#ececf1`, soft `#9aa0ab`, accent `#8b93ff`, warm `#fbbf24`, ok `#34d399`.
  All clips use it (constants at the top of `manim/part1.py`).
  Text at least 26 px at 1280 wide so it reads on phones. (tidylearning uses pure black; here the user chose `#0d0e12`.)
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

## Narrated clips (rules from tidylearning, 2026-11-30 to 2026-12-05; new clips only, existing clips change only when asked)
- **Spoken numbers = numbers on screen.** One narration sentence per step; keep the script as `manim/<Scene>.txt` and give the
  embed's text fallback the transcript as well as the numbers.
- **No "Step k of n" in narrated clips:** the caption keeps its one line of text, and a small reference sits in the bottom-right
  corner (font 8), e.g. "▸ 2.1 c3.6" = topic 2.1, clip 3, step 6, so frames can be named when we discuss them.
- **Highlight what the voice names:** whenever the narration refers to something on screen, a pointer box moves to it on the spoken
  word (word times from Kokoro `token.start_ts`). Highlight **the thing referred to, not the sentence**: when the voice says "the
  output gap is 2", box the 2 in the table or the point on the plot, not the caption. Box text only when the text itself is named
  (an equation term). **Several things at once:** one brace spans a run of adjacent items; a lone item gets the box; never one box
  per item when the voice says "A, B and C".
- **Highlight the inputs with the result** (user, 2026-12-16): when a computed number is highlighted (a total such as 4000 or
  4200), also highlight the numbers that produced it (20 and 200 for 20 × 200 = 4000) at the same moment, so the learner sees
  where it comes from. Use a softer box or a matching colour for the inputs. Applies to every clip.
- **Recall before reuse** (user, 2026-12-16): when a step uses a number that was shown on an earlier screen and is no longer
  visible, bring it back before using it: keep its table on screen, or show a small "from before" card (e.g. "puzzle: 4000 → 4620,
  +15.5%"), and the voice says where it came from ("the fifteen point five percent from the puzzle"). Pick the lightest option that
  works. Never show a bare result (1.155) without saying what it is, on screen and in the voice.
- **Derived variables go in the table:** whenever the voice uses a variable built from others (x − x*, κx, βπ, …), show it as its
  own column in the on-screen table at the moment it is named, and box or brace that column. Shrink the table only if it won't fit.
- **Named rules on screen:** whenever the voice names a rule or equation ("the Euler equation", "by (2)"), its statement is on
  screen, e.g. a card in a quiet corner that fills in as each is taught and gets the pointer box when named.
- **Units as numbered shirts:** when the data are people/households/firms shown as dots, each gets a small numbered shirt icon
  beside its dot (thin leader line if away; same shirts in the table's `i` column). Never bare numbers for units; any other number
  on the plot gets its word ("gap 2", not "2").
- **Engaging clips** (every new narrated clip):
  1. **Opens with a puzzle** the viewer can't answer yet; the clip answers it and the payoff (8) closes it.
  2. **Pause and predict:** at least once mid-clip the voice asks "What happens if …?", a 3-second countdown shows, then the answer.
     The lab's Watch question may reuse the idea but never gives away a later question's answer.
  3. **Wrong answer first** where a common mistake exists: show it, let it fail on screen (with numbers), then fix it.
  4. **Story before symbols:** start from a concrete case (a small table), then turn it into the formula. Keep the same small
     cast and table across a part's clips.
  5. **Equations morph:** each derivation step is animated from the line before (`TransformMatchingTex` / `TransformMatchingShapes`),
     so the viewer sees which term went where; never a new line just appearing.
  6. **Short and single-idea:** 2–4 minutes, one idea per clip.
  7. **Conversational script:** short sentences, spoken to "you", like a tutor beside the viewer; no read-aloud textbook prose.
  8. **Ends with a payoff:** a final on-screen line "Now you can …" (answering the opening puzzle) and one line on what comes next.
