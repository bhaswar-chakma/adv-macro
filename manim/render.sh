#!/bin/zsh
# Render Manim scenes and copy MP4s into the site. Usage: manim/render.sh manim/part1.py Scene1 Scene2 ...
set -e
cd "$(dirname "$0")/.."
export PATH="$HOME/Library/TinyTeX/bin/universal-darwin:$PATH"
file=$1; shift
.venv/bin/manim -qm "$file" "$@" --media_dir manim/_build 2>&1 | grep -E "File ready|Error|error" || true
for s in "$@"; do cp manim/_build/videos/$(basename $file .py)/720p30/$s.mp4 site/media/; done
ls -la site/media
