---
name: voiced-chat
description: Create or revise a voiced text-message drama with animated chat bubbles and a gameplay split screen.
---

# Voiced chat drama

Work from the Cutroom repository root. Read `CLAUDE.md` and use `workflows/voiced-chat/` for the reusable files. The checked-in examples use IKEA. Adapt the story and brand in the run copy.

## Recipe (Format B v2: voiced chat drama + code-made loop)

Skill used: none of the animation skills directly. HyperFrames render contract (the `hyperframes` skill) plus the kit's Kokoro/Parakeet stack, the same way `stick-figure` does voice. Use the files under `workflows/voiced-chat/` and the installed kit.

**Files** (copy this folder to start a new brand):
- `build.py`: the story (`CAST`, `LINES`, `LEFT`), voices, word timings, audio mix, and writes `timeline.json` + `index.html`. Edit its story settings in the run copy.
- `template.html`: the chat (top 1056 px) and the three.js obby (bottom 864 px). One `renderAt(t)` drives both, so any frame is a pure function of time. Brand-specific parts: header title/disclaimer, the `AV` avatar SVGs, the `PHOTO` SVG (visual proof), and colours in the CSS.
- `words_kit.py`: copy of `tools/claude-animation-skills/kit/words.py` (Parakeet). `build.py` sets its `KIT` path.
- `render.sh`: HyperFrames render + ffprobe + 3×3 contact sheet + volumedetect.
- `assets/`: `fonts/` (Inter 500/600/700 from the kit), `vendor/three.module.js` (kit three 0.169) and `vendor/gsap.min.js`, and the generated `mix.wav`.

**Steps**
1. Set up a fresh run and copy the template and its assets.
   ```bash
   RUN="runs/voiced-chat/<run-id>"  # Replace <run-id>.
   KIT="tools/claude-animation-skills/kit"
   mkdir -p "$RUN/assets/fonts" "$RUN/assets/vendor"
   cp workflows/voiced-chat/{build.py,template.html,words_kit.py,render.sh} "$RUN/"
   cp "$KIT"/fonts/inter-{500,600,700}-normal.woff2 "$RUN/assets/fonts/"
   cp "$KIT/vendor/gsap.min.js" "$KIT/node_modules/three/build/three.module.js" "$RUN/assets/vendor/"
   ```
2. Write the story in `build.py`:
   - `LINES` = (who, bubble text, extra).
   - Line 1 must be the paradox/stake, at frame 0. Conflict by line 2–3.
   - Mark one line `'photo'`: that bubble shows the `PHOTO` SVG, so redraw it for the brand.
   - Mark the reveal line `'beat'`: it gets 1.15 s of silence, typing dots, a boom and a shake.
   - Shouted words in CAPS are spoken lower-case. Curly quotes and `…` are stripped for TTS automatically.
   - Voices: any key in `voices-v1.0.bin` (e.g. `bm_george`, `am_puck`, `af_heart`, `bf_emma`, `am_michael`).
3. Build (17 s first time, ~1 s cached):
   ```bash
   cd "$RUN" && ../../../tools/claude-animation-skills/kit/.venv/bin/python build.py
   ```
   It prints the total length and words/s. Aim for 25–40 s and 2.5–3 words/s. Adjust lines or the `TAIL`/`GAP` constants. Voice wavs are cached by voice+speed+text, so only changed lines are regenerated.
4. Snapshot to check layout, **outside the sandbox** (Chromium):
   ```bash
   export PATH="$HOME/.nvm/versions/node/v26.13.1/bin:$PATH"
   ~/.npm/_npx/059f4a4c7b2129c7/node_modules/.bin/hyperframes snapshot . --at 0,6,16,18.5,26.5
   ```
   Look at `.hyperframes/artifacts/snapshots/<id>/contact-sheet.jpg`. Check frame 0 is readable, bubbles don't clip and the photo reads at small size.
5. Render + verify, outside the sandbox (15–40 s):
   ```bash
   HF=~/.npm/_npx/059f4a4c7b2129c7/node_modules/.bin/hyperframes ./render.sh
   ```
   Writes `final.mp4`, `ffprobe.json`, `contact.png` and `audio-check.log`. Open `contact.png`. Optional: run Parakeet on final.mp4 (see `words_kit.recognise`) to confirm the voices are intelligible over the music.
6. Write `script.md` + `notes.md`. Post caption needs the spec-ad disclaimer and the AI label.

**Timing rules baked into `build.py`:**
- The bubble pops 0.08 s before its voice starts (the pop sound leads the voice).
- Gap 0.16 s after a line, 0.28 s after `?`/`!`.
- Music is ducked about 72 % under the voices, silent from the beat until "left the chat", then a chord sting brings it back for the 2.4 s tail.

**Gotchas:**
- `npx hyperframes` can't reach npm in the sandbox, so use the cached binary path above. If it's gone, list `~/.npm/_npx/*/node_modules/hyperframes/package.json` to find one.
- Measure layout per frame (`offsetHeight`). Inline padding doesn't count, so use `inline-block`.
- Keep text left of x=960 and out of the bottom 250 px (the game panel covers it).

Log the video run in `docs/video-usage.md` per `CLAUDE.md`.
