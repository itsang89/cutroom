# Workflows: shared stack and status

One section per workflow: what it is, its tools, time, cost and score. Recipe links are in the [workflow index](../README.md#workflows). Reusable code and templates live in `workflows/<name>/`. Each run's log is `runs/<workflow>/<run-id>/notes.md` (git-ignored). For a new run, copy the workflow and change the story. Tool choices per job are in [tools/REGISTRY.md](../tools/REGISTRY.md).

Why these formats: [research-reels-watched.md](research/research-reels-watched.md). Original plan: [plan.md](history/plan.md).

## Shared stack (all formats, $0)

| Tool | Where | Job |
|---|---|---|
| HyperFrames | `tools/hyperframes`, skills `hyperframes*` | HTML → MP4 renderer: 2D layouts, chat UIs, captions, overlays |
| claude-animation-skills | `tools/claude-animation-skills`, skills `/zach-d-films`, `/kurzgesagt`, … | Code-made animation styles (three.js scenes rendered in headless Chromium) |
| Kokoro | `kit/.venv`, `stick-figure/engine/tools/tts_kokoro.py` | Free local voice. Voices: `am_michael`, `af_heart`, `am_adam`, `bm_george`, … |
| Parakeet | `kit/words.py` | Word timestamps for captions and bubble timing |
| ffmpeg / ffprobe | Homebrew | Mux voice + picture, loudnorm to −14 LUFS, scale to 1080x1920, verify |

Workflow skills live in `.agents/skills/`. Tool skill symlinks live in `.claude/skills/` and are git-ignored. Setup steps: `plan.md` → Setup.

## Shared steps (every format)

1. **Script** using the checklist in `research-reels-watched.md` (paradox/stake/threat first line by 3 s, voice the whole way, product inside the answer).
2. **Build** in `runs/<workflow>/<date>-<format>-<brand>/`. Copy engines, never edit files in `tools/`.
3. **Stills before the full render.** Check every shot.
4. **Render, then mux:** `ffmpeg -i silent.mp4 -i audio/vo.wav -map 0:v -map 1:a -vf scale=1080:1920:flags=lanczos -c:v libx264 -crf 17 -pix_fmt yuv420p -af "apad,loudnorm=I=-14:TP=-1.5" -c:a aac -b:a 192k -shortest final.mp4`
5. **Verify:** ffprobe (1080x1920, H.264, AAC, 30 fps) + a 3x3 contact sheet of the encoded file. Keep text out of the right 120 px and bottom 250 px.
6. **notes.md:** stop-scrolling score, cost, what broke, manual fixes, time.

## Known gotchas (this Mac)

- **Paths with spaces:** the stock `render.mjs` resolves its own path as a URL, which leaves `%20` in it. Fix the copied renderer to use a filesystem path.
- **Sandbox:** headless Chromium fails to register a Mach port inside the agent sandbox, so renders need escalation. npm cache writes also need it (or `--offline`).
- **Parallel Kokoro:** two runs collide on eSpeak's shared temp dir. Give each its own temp dir.
- **Memory:** Cloudroom stops a thread whose process tree passes half of RAM (8 GB here). Local ML models over that (VoxCPM2 ≈ 9.5 GB) fail with exit 137. Run them in Isaac's own Terminal.
- **Metal:** no GPU (MPS/MLX) inside the agent sandbox. CPU only unless escalated or run in Isaac's Terminal.
- **`git clone`** fails in the sandbox (hook-template copy). Download the GitHub tarball instead.
- Playwright reinstall: see `plan.md` → Setup.

## Format A: 3D cartoon "what if" (Zack D. Films style)

Status: v1 done for IKEA and Cloudroom (2026-11-19), 7/10. Good hook, weak middle, ends on a gag. v2: see A2 below.

- **Skill:** `/zach-d-films`. Engine = three.js scenes in `src/shots.js` (one function per shot), `human.js` (posable people), `props.js`.
- **Steps:** script.json (one sentence per line) → Kokoro `vo.wav` → `words.py` timings → `captions.py` → paste `CAPTIONS`/`DURATION` into `shots.js` → write a shot every 2–4 s → `node render.mjs stills …` → `node render.mjs video silent.mp4 30` → mux.
- **Time / cost:** ~8–9 min of agent time, ~2 min render, $0.

## Format B: fake text-message drama (v1)

Status: v1 done (2026-11-19), 7–8/10 on paper, but **boring in review**: no voice, only bubbles move. v2: see B2 below.

- **Tool:** HyperFrames with a made-up messenger UI (`index.html`), GSAP bubble entries (4 frames, power2.out) and scroll (6 frames), synthesized pluck music and pop sounds.
- **Layout:** hook 88 px, messages 52 px, names 32 px, input bar at y=1681.
- **Time / cost:** ~6 min agent time for both brands, ~12 s encode, $0.

## Format A2: 3D story with a twist → `workflows/3d-story/`

Status: IKEA v2 done 2026-11-20, self-score 7.5/10, awaiting Isaac's review. Replaces A as the default 3D recipe.

- **Structure:** paradox line by 3 s ("She can't read a word of English. But she just built this whole bed by herself.") → "You see, earlier…" flashback → product mechanism (wordless manuals) → emotional ending.
- **Tools:** `/zach-d-films` engine + template overrides (space-safe `render.mjs`, end card in safe area, `grandma()`, `placard`, IKEA props), Kokoro `am_michael` 0.95, Parakeet, `sfx.py` (synth effects), `sheet.py` (stills sheet).
- **Rules learned:** 16 shots for 33 s, each a new viewpoint; captions hand-written at 1–3 words (`captions.py` allows 4); speed 0.95 ≈ 2.76 words/s; no child or tip-over themes for furniture.
- **Time / cost:** ~17 min agent time, ~3 min render (170 ms/frame), $0.
- **Weak spots:** stock body looks odd (pink tube limbs, grim face); small props read poorly.

## Format B2: voiced chat + gameplay split-screen → `workflows/voiced-chat/`

Status: IKEA v2 done 2026-11-20, self-score 8/10, awaiting review. Replaces B.

- **Structure:** stake message at frame 0, conflict by line 2–3, one photo-proof bubble, a 1.15 s silent beat before the reveal, callback tail.
- **Tools:** HyperFrames (cached CLI binary, outside sandbox), `build.py` (story list → Kokoro voice per character, Parakeet timing, mix, `timeline.json` + `index.html`), `template.html` (chat top 1056 px + three.js obby bottom 864 px, one `renderAt(t)`).
- **Edit for a new story:** only `LINES`/`CAST` in `build.py`, avatars + `PHOTO` SVG in `template.html`.
- **Time / cost:** build 17 s, render 15–40 s, $0.
- **Weak spot:** first 3.6 s is one bubble on a mostly empty chat; pre-fill 2–3 bubbles at frame 0 next time.

## Format I: flat-vector murder mystery (Kurzgesagt style) → `workflows/flat-mystery/`

Status: IKEA v1 done 2026-11-20, self-score 7/10, awaiting review.

- **Structure:** threat line → suspects (card, joke, alibi, CLEARED stamp) → lineup → twist culprit → mute-readable exaggeration (clothes pile grows eyes) → product as the fix → "Case closed." 40–45 s, ~2.8 words/s.
- **Tools:** HyperFrames 0.8.34 (`npx --offline`, escalated), custom `index.html` copying the `/kurzgesagt` look (that skill only renders its one planets scene), `build.py` (`timing` → cues/captions from Parakeet words, `sfx`, `mix`).
- **Time / cost:** ~50 s render, 2 snapshot passes, $0.
- **Weak spots:** 21–24 s lull; a tag overlaps the wardrobe. Scenes are hand-written per video, so this is the most labour-heavy format.

## Cantonese football press-conference satire

[Workflow and tools](../.agents/skills/football-presser/SKILL.md). Original script → Cantonese TTS or recorded phrase takes → cue sheet → photographic prototype or aligned talking-head footage → burned-in captions and FFmpeg export. The tested still-photo animation and accent auditions cost USD 0.00. The performance path can reuse the same captions with a more natural face.
