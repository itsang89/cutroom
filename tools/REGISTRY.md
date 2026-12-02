# Tool registry

One row per **job**. Each job has one **current** tool, the one workflows use. A new tool earns its place only by doing that job better on a real task. Otherwise it is dropped, and the reason is written down so nobody re-tests it blindly.

Status: **current** = in use · **try** = worth testing, not proven · **dropped** = tested and lost (eval linked), or ruled out on paper (reason in the cell).

## How a tool is judged

A tool is judged on its output, for every workflow that could use it, not only the one that found it.

1. **Same task, same input.** Run the job's real task on the tool and on the current tool. Never judge from docs or a demo.
2. **Quality by ear or eye, blind.** For voice and visuals, Isaac scores shuffled, unlabeled outputs 1-5 (`runs/tool-evals/<date>-<job>/blind/`). Machine metrics (pauses, word errors) support this and never replace it.
3. **Beats the current tool, or it is not current.** One take that wins makes it **try**. **Current** needs a repeat win on a second task.
4. **Free only** (Isaac, 2026-12-02): no paid tools or subscriptions. **Can we ship it?** Check the weights or terms allow commercial use. Check it runs on this Mac: 16 GB RAM (Cloudroom stops a thread at half), no Metal inside the agent sandbox, speed, direct cost.
5. **Record it.** Eval note (task, scores, keep/drop, why), evidence folder, usage log row, and this row. A dropped tool keeps its reason so nobody re-tests it blindly.

Local clones and downloads live in `tools/<name>/` and are git-ignored. Delete a clone when its tool is dropped; the eval keeps how to re-clone it. Hosted services are listed by URL. Eval write-ups live in `tools/evals/<date>-<job>.md`. Evidence such as audio and clips lives in `runs/tool-evals/<date>-<job>/`.

## Motion graphics / render

| Job | Current | Try | Dropped | Notes |
|---|---|---|---|---|
| HTML → MP4 render (cards, captions, overlays) | [HyperFrames](https://github.com/heygen-com/hyperframes) | — | Remotion (licence; same job), editly (stale), revideo/motion-canvas | Local clone at `tools/hyperframes/`. Used by finance-reel, voiced-chat, flat-mystery, and the Claude spec ads. [Render check](evals/2026-11-29-html-render.md) |
| Code-made 3D / cartoon styles | claude-animation-skills (`tools/claude-animation-skills`, skills `/zach-d-films`, `/kurzgesagt`, …) | [Blender 5.3.0](https://download.blender.org/release/Blender5.3/) | — | Apple Silicon disk image at `tools/blender/blender-5.3.0-macos-arm64.dmg`. CPU Cycles passed a short [Huss opener comparison and R6 study](evals/2026-12-02-huss-opener.md). [Earlier eval plan](evals/2026-11-29-3d-render.md) |
| Charts / market explainers | `workflows/chart-reel`, `workflows/market-reels` (own Python + kit) | — | — | |
| Reference breakdown of a viral video | OpenMontage reference mode (`tools/OpenMontage`) | `/breakdown`, `/reverse-any-video` skills | — | `workflows/huss-town` uses its `.venv` Python, so keep it |
| Maps | — | MapLibre inside HyperFrames | Mapbox (token + terms) | |

## Editing real footage

| Job | Current | Try | Dropped | Notes |
|---|---|---|---|---|
| Download source footage | yt-dlp via `uvx --from "yt-dlp[default]@latest"` | — | Homebrew yt-dlp (HTTP 403) | Credit is not a licence. Clear rights before publishing |
| Cut / trim / mux / loudnorm / verify | ffmpeg + ffprobe | ffmpeg-skill MCP, kinocut | moviepy (slow) | Recipe in `docs/workflows.md` |
| Agentic edit (filler cut, subs, overlays) | — | browser-use/video-use, auto-editor | — | |
| Shot detection | — | PySceneDetect | — | |
| Long video → quotable clips | — | FunClip, NarratoAI | MoneyPrinterTurbo, ShortGPT (wrong shape / stale) | Grok clipping guide: `docs/research/grok-clipping-page-guide.md` |
| Reframe 16:9 → 9:16 | Manual crop centre (`x`/`y`/`zoom` in finance-reel `clip`) | MediaPipe face tracking | ultralytics (AGPL) | |
| Background removal | — | rembg (stills), SAM2 (video) | — | |

## Voice / audio

| Job | Current | Try | Dropped | Notes |
|---|---|---|---|---|
| Cantonese TTS | edge-tts `zh-HK-WanLungNeural` | Fish | cantonese.ai, MiniMax, ElevenLabs (paid; free tools only), Azure zh-HK (needs a paid account); HiuMaan, HiuGaai, canto-tts ([eval](evals/2026-11-23-cantonese-tts.md)); CosyVoice 3 with Cantonese instruction, 2 vs WanLung 3.5, accented ([eval](evals/2026-12-02-cosyvoice-cantonese.md)); VoxCPM2, OmniVoice, Gemini ([eval](evals/2026-11-29-voicestudio.md)) | **Weakest link:** pauses and mispronunciations read as AI (Isaac, 2026-11-23) |
| Accented / character voice | Gemini 3.1 Flash TTS (Charon, Schedar) | — | — | Football presser auditions, 2026-11-27. Won English drama 5/5 blind ([eval](evals/2026-11-29-voicestudio.md)) |
| English TTS | Kokoro (`am_michael`, `am_adam`, `bm_george`, …) | VoxCPM2 ([first blind test](evals/2026-11-29-voicestudio.md) won, [repeat](evals/2026-12-02-voxcpm2-english.md) tied Kokoro 4/5; about 9.5 GB RAM on CPU) | KittenTTS (1/5); VoiceStudio app (voice generation only; clone deleted 2026-12-02) | Two parallel runs collide on eSpeak temp dir. ElevenLabs audition skipped at Isaac's request. |
| Video dubbing (translate + re-voice) | — | VoiceStudio dub pipeline (untested; re-clone per the eval) | — | Open since 2026-12-02 |
| English word timings | Parakeet (`kit/words.py`) | whisperX | — | |
| Cantonese ASR / word timings | — | SenseVoice via FunASR, Qwen3-ASR + ForcedAligner | faster-whisper (weak Cantonese) | Needed for Cantonese captions from real speech |
| Music bed | Royalty-free tracks in `assets/music/` (Kevin MacLeod, CC BY) | Pixabay | Synthesised pads (Isaac: "didn't count") | |
| Sound effects | `sfx.py` (synth, in 3d-story) | — | — | |
| Recorded foley sourcing | [Openverse](https://api.openverse.org/v1/) (hosted API, manual search) | — | — | Verify the license on the original listing. [Allen-key eval](evals/2026-11-29-reel-foley.md) |
| Foley timing QA | Known cue times and waveform checks, with [Earshot](https://github.com/Leonxlnx/earshot) optional for isolated effects | — | — | Earshot source is at `tools/earshot/`, pinned to the tested commit `7a7f7c5c`. Its model-free functions load in the animation kit environment. [Timing eval](evals/2026-11-29-reel-foley.md) |

## Out of scope

AI video/image generation (fal.ai, Veo, Kling) is out of scope as of 2026-11-29. Testing one would be a single eval, not a core dependency.
