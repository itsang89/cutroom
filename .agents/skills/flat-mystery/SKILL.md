---
name: flat-mystery
description: Create a flat-vector mystery reel with suspect cards, alibis, and a reveal that explains a product.
---

# Flat-vector mystery

Work from the Cutroom repository root. Read `CLAUDE.md` and use `workflows/flat-mystery/` for the reusable files. The checked-in examples use IKEA. Adapt the story and brand in the run copy.

## Recipe

Format: a flat-vector "murder mystery" explainer. The structure is threat → suspects one by one (card, then alibi, then a CLEARED stamp) → a lineup → the twist culprit → a mute-readable exaggeration → the product as the fix → "Case closed." Length is 40–45 s at about 2.8 words/s, with the voice running the whole time.

**Skill used:** `/kurzgesagt` (`.claude/skills/kurzgesagt`) for the look: navy-purple gradient, twinkling stars and four-point sparkles, flat bodies lit from the right with a dark crescent on the left and a blurred halo, bright rounded Poppins 600 pills, overshoot pops. Its `build.py` only makes one 4 s planets scene, so don't call it. Copy the look into a custom composition and render it the same way it does (HyperFrames 0.8.34, `kit/anim.py render`). The voice and timing come from the kit (`stick-figure/engine/tools/tts_kokoro.py`, `kit/words.py`).

Set up the shell variables:
```bash
ROOT="$PWD"
RUN="$ROOT/runs/flat-mystery/<run-id>"  # Replace <run-id>.
K="$ROOT/tools/claude-animation-skills"
PY="$K/kit/.venv/bin/python"
mkdir -p "$RUN"
cd "$RUN"
```

1. **Script** (about 5 min). Write `script.json`, a list of sentences, about 120 words in total. Rules: sentence 1 is the threat. Each suspect gets "Suspect N: X." plus one funny line plus an alibi ending in "Cleared." Then "Which leaves the one suspect nobody questions. The <Culprit>." Then the inventory, then the creepy-at-3-A.M. beat (the exaggeration), then "The fix? …" with a product name (no logo, no claims), then a callback, then "Case closed." Keep each sentence short, because Kokoro pauses at every full stop. Also write `script.md` (narration and shot list) and `caption.txt` (with the unofficial/not-affiliated line and the AI label).
2. **Voice** (15 s):
   ```bash
   mkdir -p tmp; TMPDIR="$PWD/tmp" "$PY" "$K/skills/stick-figure/engine/tools/tts_kokoro.py" am_michael 1.07 | grep -E "total|'i'" > voice.log
   ```
   Target 40–44 s. Speed 1.0 gave 2.65 words/s and 1.07 gave 2.77 words/s for 120 words. The private `TMPDIR` avoids the shared eSpeak temp-dir collision when other runs are voicing at the same time. Delete `tmp/` afterwards.
3. **Word timings** (10 s): `"$PY" "$K/kit/words.py" audio/vo_kokoro.wav script.json | grep @ > words.log`, which writes `audio/vo_kokoro.words.json`.
4. **Copy and edit the build files** from `workflows/flat-mystery/`: `build.py`, `index.html`, plus `fonts/poppins-latin-{500,600}-normal.woff2` and `vendor/gsap.min.js` (copied from `$K/kit/fonts` and `$K/kit/vendor`).
   - In `build.py`, edit `CUE_WORDS`: cue name → (word exactly as Parakeet spells it in `words.log`, including its punctuation, and which occurrence). Run `"$PY" build.py timing`. It writes `timing.js` (CUES, 1–3 word CAPTIONS, DURATION = last word + 0.9 s). Then set `data-duration` in `index.html` to the printed DURATION by hand.
   - In `build.py sfx`, map cues to sound effects: whoosh on cuts, pop on tags, stamp on "Cleared", sting on the culprit, drone on the exaggeration, stamp plus chime on "Case closed". Run `"$PY" build.py sfx` to write `audio/sfx.wav`.
   - In `index.html`, keep the helpers (`scene`, `camera`, `tag`, `header`, `stamp`, `popIn`, `bob`, `shake`, `stars`, `sunburst`, `eyes`, `mouth`, `nightSide`) and rewrite the SCENES blocks. Each block is `const t0 = C.<cue> - SH, t1 = C.<nextcue> - SH, cam = scene(t0, t1);`, then draw, then `camera(...)`, then the tweens keyed to `C.*`. Characters are objects with eyes and a mouth (`phoneChar`, `thermoChar`, `lampHead`, `chairPile`, `sleeperHead`). Add new ones the same way: flat fill, a darker left side, a halo. No copyrighted characters, no logos.
   - Layout rules. Captions go at y 1430 inside x 120–960. Tags are centred at (x, y): keep x + width/2 under 960 and y above 1670. The camera maps the focus point to (540, 860). To keep a set's floor (world y 1160) above the caption, keep `scale × (1160 − focusY) ≤ 530`.
   - Every scene needs constant motion (camera drift via `camera()`, bobbing, twinkle, rotating sunburst) and a cut or punch-in every 2–5 s.
5. **Snapshots** (12 s per batch), from the run folder, with sandbox escalation:
   ```bash
   npx --offline --yes hyperframes@0.8.34 snapshot . --at 1.5,4,8.5,12,16.5,19,21,23.5,24.8,27,32.8,34,36.5,39,41,43
   ```
   Look at `snapshots/contact-sheet-*.jpg`. Fix framing and tag overlaps, then snapshot again. It took 2 passes here.
6. **Render** (about 50 s, one at a time): `npx --offline --yes hyperframes@0.8.34 render . -o silent.mp4 --fps 30 -q high > render.log 2>&1` (escalated).
7. **Mix and encode** (5 s): `"$PY" build.py mix`. It writes `final.mp4` (H.264 CRF 18 yuv420p, 30 fps, AAC 192k 48 kHz, cut to DURATION).
8. **Verify:**
   ```bash
   ffprobe -v error -count_frames -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_frames,duration -of json final.mp4 > verify.log
   ffmpeg -v error -y -i final.mp4 -vf "fps=9/<dur>,scale=360:640,tile=3x3" -frames:v 1 contact.png
   ```
   Replace `<dur>` with the duration in seconds and look at `contact.png`. Check that the voice is present at 0 s (`volumedetect` on the first 0.5 s).

Files to adapt in the run folder: `script.json`, `script.md`, `caption.txt`, `build.py` (CUE_WORDS, sfx map), `index.html` (scenes, data-duration). Everything else is generated.

Log the video run in `docs/video-usage.md` per `CLAUDE.md`.
