# Tool registry

One row per **job**. Each job has one **current** tool, the one workflows use. A new tool earns its place only by doing that job better on a real task. Otherwise it is dropped, and the reason is written down so nobody re-tests it blindly.

Status: **current** = in use · **try** = worth testing · **dropped** = tested and lost (eval linked).

Cloned repos live in `tools/<repo>/` (git-ignored). Eval write-ups live in `tools/evals/<date>-<job>.md`. Evidence such as audio and clips lives in `runs/tool-evals/<date>-<job>/`.

## Motion graphics / render

| Job | Current | Try | Dropped | Notes |
|---|---|---|---|---|
| HTML → MP4 render (cards, captions, overlays) | HyperFrames (`tools/hyperframes`) | — | Remotion (licence; same job), editly (stale), revideo/motion-canvas | Used by finance-reel, voiced-chat, flat-mystery, claude-ad/spark experiments |
| Code-made 3D / cartoon styles | claude-animation-skills (`tools/claude-animation-skills`, skills `/zach-d-films`, `/kurzgesagt`, …) | — | — | Stock bodies look odd (see `workflows/3d-story`) |
| Charts / market explainers | `workflows/chart-reel`, `workflows/market-reels` (own Python + kit) | — | — | |
| Reference breakdown of a viral video | OpenMontage reference mode (`tools/OpenMontage`) | `/breakdown`, `/reverse-any-video` skills | — | Rarely used; candidate for removal |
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
| Cantonese TTS | edge-tts `zh-HK-WanLungNeural` | cantonese.ai (HK$99.9/mo), Azure zh-HK, MiniMax, ElevenLabs, CosyVoice, Fish | HiuMaan, HiuGaai, canto-tts ([eval](evals/2026-11-23-cantonese-tts.md)) | **Weakest link:** pauses and mispronunciations read as AI (Isaac, 2026-11-23) |
| Accented / character voice | Gemini 3.1 Flash TTS (Charon, Schedar) | — | — | Football presser auditions, 2026-11-27 |
| English TTS | Kokoro (`am_michael`, `am_adam`, `bm_george`, …) | — | ElevenLabs (paid, untested) | Two parallel runs collide on eSpeak temp dir |
| English word timings | Parakeet (`kit/words.py`) | whisperX | — | |
| Cantonese ASR / word timings | — | SenseVoice via FunASR, Qwen3-ASR + ForcedAligner | faster-whisper (weak Cantonese) | Needed for Cantonese captions from real speech |
| Music bed | Royalty-free tracks in `assets/music/` (Kevin MacLeod, CC BY) | Pixabay | Synthesised pads (Isaac: "didn't count") | |
| Sound effects | `sfx.py` (synth, in 3d-story) | — | — | |

## Out of scope

AI video/image generation (fal.ai, Veo, Kling) is out of scope as of 2026-11-29. Testing one would be a single eval, not a core dependency.
