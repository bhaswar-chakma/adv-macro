# Push checklist

Follow it whenever the user says "push".

When I say "push", follow these steps in order, any model. Don't skip
one; if a step fails, stop and tell me (never `--force`, never
`git reset --hard`). The shell is zsh on macOS: there is no `timeout`
command.

1. **Look first.** Run `git status --short` and
   `git log --oneline origin/main..HEAD`. Write down the hash of
   `origin/main` (`git rev-parse --short origin/main`) and the hashes of
   the commits to push.
   - `BUILD.md` present: the build is not finished. Ask before pushing.
   - Uncommitted files that this session did not change (for example my
     own edits to `CLAUDE.md`): name them and ask whether they go in.
   - Stray files (`*.knit.md`, `*.quarto_ipynb`, scratch output): don't
     commit them.
2. **Squash.** If any commit to push starts with `WIP:`, ask "Squash the
   N WIP commits into one?" (unless I already said, e.g. "push (squash
   WIPs)"). If yes: `git reset --soft <last non-WIP commit>`, then one
   commit whose message says what was built, in the style of earlier
   commits ("Add … lab (eight lessons) with …; update hub and progress").
   **Keep the builder** (rule, 2026-11-20): before the reset, read the
   models from the WIP commits
   (`git log --format=%b origin/main..HEAD | grep Co-Authored-By | sort -u`).
   End the squash message with `Built-by: Claude <model>` (the WIP
   commits' model; several if the build spanned sessions), then one
   `Co-Authored-By` line per model: the builders' and this session's.
   Never squash a commit that is already on `origin/main`.
3. **Fix the hashes the squash removed.** Search `_build-log.md` and `_progress.md` for every WIP hash written down in
   step 1 (`grep -n <hash>`) and replace it with the new commit's hash.
   Add a line to `_progress.md`: "Pushed (<hash>, the WIP commits squashed) and
   published <what>." Commit these two files as "Build log and progress:
   <what> commit". With no squash, still add the "Pushed (<hash>) and
   published" line in this follow-up commit.
4. **Push:** `git push origin main`. If it is rejected, stop and ask.
5. **Stop preview by its port**, not by name (`pkill -f "quarto
   preview"` can leave the server on the port). Kill only the **listener**:
   a plain `lsof -i :4322` also lists browsers connected to the preview.
   `for p in $(lsof -t -iTCP:4322 -sTCP:LISTEN); do kill $p; done`
   (a loop, because zsh does not split several PIDs for `kill`), then check
   that `lsof -iTCP:4322 -sTCP:LISTEN` prints nothing.
6. **Publish:** `cd site && quarto publish gh-pages --no-prompt --no-browser`. It
   must end with "Published to https://bhaswar-chakma.github.io/
   adv-macro/". Any error: stop and report it.
7. **Restart preview:** `cd site && nohup quarto preview --port 4322 --no-browser >
   /dev/null 2>&1 &`.
8. **Check the live site** (base `https://bhaswar-chakma.github.io/
   adv-macro`). GitHub Pages takes a few minutes: retry every 10 s for
   up to 5 minutes before calling something missing.
   - Every page changed by the push (`git diff --name-only
     <old origin/main>..HEAD`, `.qmd` → `.html`) and `lab.css`/`lab.js`
     if changed: `curl -s -o /dev/null -w '%{http_code}'` gives 200, and
     a phrase that is new in the page shows up in `curl -s` output.
   - Every new or changed video: `curl -r 0-99` gives **206**, its
     poster gives 200.
   - If `checks/` has scripts for the piece, run them against the live
     site with `LIVE=<base> node checks/<book>-<note>-lab.mjs 390 showme
     dot` and `LIVE=<base> node checks/<book>-<note>-video.mjs 1280`
     (each needs a few minutes; run in the foreground with a long
     timeout). They must report 0 failed.
9. **Report:** the commit hashes pushed, what is live, each check with
   its result and number of checks, anything not done and why.
