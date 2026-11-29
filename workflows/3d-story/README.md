# Template: 3d-story

Source run: `runs/3d-story/2026-11-20-A2-ikea` (IKEA, 2026-11-20). Example files here are that run's IKEA version: replace the story, keep the machinery. Where the recipe says to copy from the run folder, copy from `workflows/3d-story/` instead. Generated files (audio, renders, `timing.js`, `timeline.json`, B2's `index.html`) and vendored libs are not stored here; the steps regenerate or copy them from `tools/claude-animation-skills/kit`.

## Recipe (Format A: 3D cartoon "Zack D." short for any brand)

Skill: `/zach-d-films` (`.claude/skills/zach-d-films` → `tools/claude-animation-skills/skills/zach-d-films`). Template for new runs: **copy this folder's files, not the bare engine**, because it carries the fixes.

### 0. Variables
```bash
ROOT="/Users/isaac/VibeCode/AI Agent/AI Marketing Video Pipline"
R="$ROOT/runs/3d-story/<YYYY-MM-DD>-A-<brand>"          # must not exist
KIT="$ROOT/tools/claude-animation-skills/kit"; PY="$KIT/.venv/bin/python"
T="$ROOT/workflows/3d-story"                     # template
```

### 1. Script (5–10 min, by hand)
- Follow the checklist in `docs/research/research-reels-watched.md`. Sentence 1 is a paradox: something impossible-sounding that the product makes true, with the key clause by 3 s. Sentence 2 starts "You see, earlier…". The middle explains the mechanism (the product feature). It ends on a twist or emotional beat, never an ad card.
- 80–95 words for 30–35 s. Every product statement must be checkable and true. Write the check in `script.md`. Story details (characters) can be fiction.
- Write `script.json` as a JSON list of sentences.

### 2. Project (10 s)
```bash
cp -R "$ROOT/.claude/skills/zach-d-films/engine" "$R"
ln -s "$(cd "$KIT" && pwd -P)/node_modules" "$R/node_modules"
cp "$T/render.mjs" "$T/index.html" "$T/sheet.py" "$T/sfx.py" "$R/"
cp "$T/src/main.js" "$T/src/props.js" "$T/src/shots.js" "$R/src/"
```
What the copied files fix compared with the stock engine:
- `render.mjs` uses `fileURLToPath`, so paths with spaces work.
- `main.js` turns bloom off when 0 and shows `#end` for the last 1.65 s.
- `index.html` has the end card inside the safe area. Change the brand name in its text.
- `props.js` adds `solid`, `placard` (text sign) and the IKEA props.
- `shots.js` is the starting point to edit. It has `grandma()` (a recoloured `makeHuman`: no beard, bun, glasses, pants, `closeEyes(v)`), `holdAt`, `handsOnHips`, `booklet`, `pageTex`, `sign` (word flips to squiggle), `bed`, `room`, `stage(...,{night})`, `ring` and `pulse`.

### 3. Voice + word timings (20 s)
```bash
cd "$R"; mkdir -p audio/tmp
TMPDIR=$PWD/audio/tmp "$PY" ../../../.claude/skills/stick-figure/engine/tools/tts_kokoro.py am_michael 0.95 | tee voice.log
cp audio/vo_kokoro.wav audio/vo.wav
"$PY" "$KIT/words.py" audio/vo.wav script.json | tee -a voice.log
```
- Use your own `TMPDIR`: parallel Kokoro runs collide on the shared eSpeak copy otherwise.
- Target 2.6–2.8 words/s: words ÷ "total" seconds in voice.log. Speed 1.0 gave 2.84 here and 0.95 gave 2.76. Re-run if it's off.

### 4. Captions and cuts (5 min, by hand in `src/shots.js`)
- `python3 captions.py audio/vo.words.json` gives a draft, but it allows 4-word groups. Hand-write `CAPTIONS` as `[start, '1–3 words']` from the word times in voice.log, with `end` on the last one.
- `DURATION` = last word end + about 2 s (end card). `FADES` gets one dip just before "You see, earlier".
- `cuts` = one cut every 2–3.5 s, each on a word start. Every shot gets a different viewpoint from the previous one: close-up, low orbit, high angle, reverse, over-shoulder, top-down, macro, rack focus. Include one mute-readable exaggeration (here: a giant manual drawing itself).

### 5. Shots (the main work, 20–40 min)
- One function per shot, returning `{scene, camera, update(t)}`. `update` depends only on `t`. Call `place(camera, …)` **before** anything does `lookAt(camera.position)`.
- The camera moves in every shot (`lerp`/`easeInOut` on position and target, plus `shake`).
- `solid(parent, size, pos, color)` stores the size in `mesh.scale`. To resize, set the full size (`m.scale.set(w,h,d)`), never a factor.
- Safe area (720×1280 render space): faces and props above y≈950. Captions sit at 968–1030. No text within 80 px of the right edge or the bottom 167 px. For orbiting text, cap the orbit x so `|x| + half-width` stays under about 78 % of the frame half-width at that depth.

### 6. Stills, then fix (2–3 passes, about 6 s each)
```bash
node render.mjs stills 1.6,3.8,6.9,... stills        # one time per shot, mid-shot
python3 sheet.py sheet.png $(ls stills/t_*.png | sort -t_ -k2 -g)
```
Look at `sheet.png`. Fix framing, occlusions, cut-off heads and edge text before the full render. On this Mac, Chromium needs sandbox escalation (`dangerouslyDisableSandbox`) because of the Mach-port error.

### 7. Render, sound, mux (about 3.5 min)
```bash
node render.mjs video silent.mp4 30 > render.log 2>&1      # about 170 ms/frame; one render at a time
"$PY" sfx.py                                              # edit its cue list to your cuts first
ffmpeg -v error -y -i silent.mp4 -i audio/vo.wav -i audio/effects.wav -filter_complex \
 "[1:a]aresample=48000,apad[v];[2:a]apad[f];[v][f]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5,aresample=48000[a];[0:v]scale=1080:1920:flags=lanczos,fps=30[vv]" \
 -map "[vv]" -map "[a]" -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -shortest final.mp4
```

### 8. Verify
```bash
ffprobe -v error -count_frames -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_read_frames,sample_rate -show_entries format=duration -of json final.mp4 > verify.log
ffmpeg -v error -y -i final.mp4 -vf "select='not(mod(n\,112))',scale=360:640,tile=3x3" -frames:v 1 contact.png   # 112 ≈ frames/9
```
Open `contact.png` and spot-check any shot it skipped, including the end card. Then write `notes.md` in this format.

### Files edited this run
`script.json`, `script.md`, `src/shots.js` (rewritten: 16 shots), `index.html` (end card position), new `sfx.py` and `sheet.py`. `render.mjs`, `src/main.js` and `src/props.js` were copied unchanged from 2026-11-19-A-ikea.
