# AI editing repos for a HK news → vertical short pipeline

Researched 2026-11-23. Stars, last push and license come from `gh api` on that date. Verdicts are mine. "README read" = I read the README; otherwise the line is metadata plus background knowledge and says so.

**Goal:** raw HK news source (clip or article) → AI edit → 1080x1920 news short: headline cards, animated subtitles, punch-in zooms, maps, simple three.js incident recreations, Cantonese (zh-HK) voiceover, music/SFX.

**Already in the repo (don't re-adopt):** HyperFrames (`tools/hyperframes`, 6 skills), OpenMontage (`tools/OpenMontage`, uses Remotion), claude-animation-skills (three.js scenes in headless Chromium), Kokoro (**no Cantonese**), Parakeet (word timings), ffmpeg. Nothing in the repo handles ingest, ASR of source footage, reframing or HK sources. Those are the real gaps.

## Ranked table

Stage codes: **ING** ingest/scrape · **ASR** · **CUT** cut/agent-edit · **REF** reframe/crop · **GFX** cards/captions/motion · **MAP** · **3D** · **TTS** · **BG** background removal.

| # | Repo | Stars | Last push | License | Stage | Maturity | Verdict | Why |
|---|---|---|---|---|---|---|---|---|
| 1 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 88.4k | 2026-11-23 | Apache-2.0 | GFX, MAP, 3D, render | High (README read) | **ADOPT** (have it) | HTML→MP4, ~450 registry blocks incl. captions, map overlays, 3D, transitions. Core renderer for everything visual. Duplicate of our shared stack. |
| 2 | [browser-use/video-use](https://github.com/browser-use/video-use) | 31.5k | 2026-10-08 | MIT | CUT, GFX | Med-high (README read) | **TRY** | Claude Code skill: filler cut, 30 ms audio fades, burned subtitles, HyperFrames/Remotion overlays, self-check at each cut. Best template for the "AI edits the raw clip" step. Transcribes with ElevenLabs Scribe, so Cantonese quality is unverified. |
| 3 | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 9.8k | 2026-11-23 | MIT | CUT, QA | Med (README read) | **TRY** | 42 local FFmpeg tools over MCP, stdlib only, measures its own output. Cheaper than writing ffmpeg glue; overlaps with video-use cuts. |
| 4 | [QwenLM/Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR) | 3.9k | 2026-06-26 | Apache-2.0 | ASR + align | Med (README read) | **TRY → ADOPT if it wins** | Lists Cantonese (`yue`) and a Cantonese-capable ForcedAligner (word timestamps). Run a 10-clip HK test against SenseVoice first. |
| 5 | [FunAudioLLM/SenseVoice](https://github.com/QwenAudio/SenseVoice) (moved to `QwenAudio/`) | 9.8k | 2026-09-30 | MIT | ASR | High (README read) | **ADOPT** | SenseVoiceSmall officially covers Mandarin, Cantonese, English; fast; has sherpa-onnx single-binary build. Default Cantonese ASR. No word timestamps by itself, so pair with FunASR VAD or the Qwen aligner. |
| 6 | [modelscope/FunASR](https://github.com/modelscope/FunASR) | 21.1k | 2026-11-22 | MIT | ASR toolkit | High | **ADOPT** | Wrapper that runs SenseVoice + VAD + punctuation. Use it to run #5. |
| 7 | [m-bain/whisperX](https://github.com/m-bain/whisperX) | 25.6k | 2026-11-21 | BSD-2 | ASR + align | High | **TRY** | Word alignment and diarization. Whisper's Cantonese is weak; fine for English clips. Cantonese claim from background knowledge, not tested. |
| 8 | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) / [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | 27.0k / 55.4k | 2026-11 | MIT | ASR | High | SKIP | Same Whisper limits on Cantonese; redundant with #5. |
| 9 | [Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | 5.6k | 2026-11-23 | BSD-3 | Scene cuts | High | **ADOPT** | Splits TV bulletins/B-roll into shots so the agent picks clips by shot, not by time. Pure CPU. |
| 10 | [Remotion](https://github.com/remotion-dev/remotion) + [remotion-dev/skills](https://github.com/remotion-dev/skills) | 75.0k / 7.8k | 2026-11-22 | Remotion License (not OSI; free for small teams, paid for companies of 4+) | GFX | High | SKIP | Same job as HyperFrames, already inside OpenMontage. Licence adds risk. Two renderers = double the gotchas. |
| 11 | [OpenCut-app/OpenCut](https://github.com/OpenCut-app/OpenCut) | 99.2k | 2026-09-24 | MIT | Human GUI editor | High | SKIP for pipeline | CapCut-style web editor. Useful only as a manual touch-up tool. No agent API. |
| 12 | [linyqh/NarratoAI](https://github.com/linyqh/NarratoAI) | 11.9k | 2026-10-24 | MIT | CUT + TTS + subs | Med-high (README read) | **TRY (read only)** | LLM watches a video, writes commentary, cuts, voices, subtitles. Chinese-first; closest to "explain a news clip". Streamlit GUI, not a library; steal the prompts, don't embed. |
| 13 | [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 145k | 2026-11-22 | MIT | Topic→stock-video | High, stock-footage faceless style | SKIP | Wrong shape: generates from a topic with stock B-roll; we start from real footage. Duplicate of `short-video-maker` idea already in research.md. |
| 14 | [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT) | 8.2k | 2025-02-10 | MIT | Faceless shorts | Stale | SKIP | No commits since 2025-02. |
| 15 | [modelscope/FunClip](https://github.com/modelscope/FunClip) | 6.6k | 2026-11-01 | MIT | Transcript clip picker | Med (metadata only) | **TRY** | ASR + LLM "pick the quotable segments" for long source video, Chinese-first. Good for press conferences. Not tested for Cantonese. |
| 16 | [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | 6.1k | 2026-11-23 | Unlicense | CUT | High | **TRY** | One-liner silence/dead-air removal on interviews. Not needed if video-use is adopted. |
| 17 | [HKUDS/VideoAgent](https://github.com/HKUDS/VideoAgent) | 2.1k | 2026-07-22 | MIT | Agentic video | Research-grade | SKIP | Broad multi-agent demo, not a news workflow. |
| 18 | [mifi/editly](https://github.com/mifi/editly) | 5.6k | 2025-05-12 | MIT | Declarative ffmpeg | Stale | SKIP | HyperFrames supersedes it. |
| 19 | [midrender/revideo](https://github.com/midrender/revideo) / [motion-canvas](https://github.com/motion-canvas/motion-canvas) | 4.2k / 20.2k | 2026-07 | MIT | GFX | Med | SKIP | Code animation frameworks; third renderer, no benefit over HyperFrames. |
| 20 | [Zulko/moviepy](https://github.com/Zulko/moviepy) | 15.2k | 2026-08-26 | MIT | Python edit | High | SKIP | Slow, and our ffmpeg + HyperFrames path already covers it. Fallback for tiny Python-only cuts. |
| 21 | [kinocut](https://github.com/KyaniteLabs/kinocut), [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 278 / 22.1k | 2026-11 | Apache-2.0 | MCP / product-video skill | Med (metadata only) | SKIP | Guardrailed ffmpeg MCP (kinocut) is redundant with #3; shotcraft targets product videos. |
| 22 | [OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM) | 42.9k | 2026-11-09 | Apache-2.0 | TTS | Med (metadata only) | **TRY** | Large open TTS; I did not verify Cantonese. Include in the listening test. |
| 23 | [QwenAudio/CosyVoice](https://github.com/QwenAudio/CosyVoice) | 24.5k | 2026-05-25 | Apache-2.0 | TTS | Med (README has no Cantonese line) | **TRY** | Community Cantonese forks exist ([wai-lok-tong/CosyVoice-Cantonese](https://github.com/wai-lok-tong/CosyVoice-Cantonese), 3 stars, so unproven). Heavy on 16 GB. |
| 24 | [QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | 14.6k | 2026-03-17 | Apache-2.0 | TTS | Med (README read) | TRY | README has no Cantonese mention; Alibaba's hosted API lists it, open weights unconfirmed. Fine-tune repos for HK Cantonese exist but are tiny (37 stars). |
| 25 | [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | 33.8k | 2026-11-14 | NOASSERTION (check licence) | TTS | High | TRY | Claims Cantonese from background knowledge, not verified here. Licence needs a read before commercial use. |
| 26 | [danielgatis/rembg](https://github.com/danielgatis/rembg) | 25.6k | 2026-11-06 | MIT | BG removal (stills) | High | **ADOPT** | Cutout of people/objects for headline cards. |
| 27 | [facebookresearch/sam2](https://github.com/facebookresearch/sam2) | 20.2k | 2026-05-30 | Apache-2.0 | Video segmentation | High, GPU-hungry | TRY | Video-mask a speaker for text-behind-subject. Needs a GPU box; use fal-hosted version instead. |
| 28 | [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | 37.8k | 2026-11-22 | Apache-2.0 | REF (face/pose) | High | **ADOPT** | Face detection → crop window for 16:9→9:16. CPU is fine. |
| 29 | [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | 63.7k | 2026-11-23 | AGPL-3.0 | REF (object tracking) | High | SKIP | AGPL; MediaPipe covers faces. Only needed to track non-face subjects (cars, crowds). |
| 30 | [LoukikNaik/PodClipper](https://github.com/LoukikNaik/PodClipper) | 23 | 2026-10-31 | AGPL-3.0 | REF + clip | Tiny | SKIP | Read it for the crop logic only. |
| 31 | [maplibre/maplibre-gl-js](https://github.com/maplibre/maplibre-gl-js) / [visgl/deck.gl](https://github.com/visgl/deck.gl) | 12.2k / 14.8k | 2026-11-23 | BSD-3 (MapLibre) / MIT | MAP | High | **ADOPT** MapLibre | Open fork of Mapbox GL; no token or per-load fee with free tiles. Drive `flyTo` per frame inside a HyperFrames scene. deck.gl only for arcs/heat. |
| 32 | [mapbox/mapbox-gl-js](https://github.com/mapbox/mapbox-gl-js) | 12.5k | 2026-11-22 | NOASSERTION (proprietary v2+) | MAP | High | SKIP | Needs a token and has usage terms; MapLibre does the same. |
| 33 | [qzqmn/newsnow-hk](https://github.com/qzqmn/newsnow-hk) | 0 | 2026-08-28 | MIT | ING | Toy | SKIP | Only proves RTHK/HK01/Yahoo HK have scrapable endpoints. |
| 34 | [gyoridavid/short-video-maker](https://github.com/gyoridavid/short-video-maker) | 1.5k | 2025-06-21 | MIT | Faceless shorts | Stale | SKIP | Already noted in research.md; stale. |

**Not found:** no maintained open-source "news article/clip → vertical short" repo, and no HK-specific news scraper beyond the toy above. Searches for "news to video" returned only tiny n8n/Flask demos (≤26 stars). Expect to write this glue.

## Hosted (paid) options worth knowing

| Option | Stage | Note |
|---|---|---|
| Azure TTS `zh-HK` | TTS | Cheapest dependable Cantonese. ~US$15–22 per 1M chars (from `research-claude-animated.md`, not re-checked). I could not list voice names; run the voices-list API with your key. |
| ElevenLabs (Eleven v4 / Scribe) | TTS + ASR | Has a Cantonese page; video-use already calls Scribe. ~US$0.08/min (vendor estimate in `research-codex.md`). Judge by ear. |
| MiniMax Speech | TTS | Hosts Cantonese voices; ~US$60–100 per 1M chars. Listen test vs Azure. |
| Google Cloud TTS `yue-HK` | TTS | Search results say it exists; I found no voice list or price. |
| fal.ai | B-roll, SAM2, BG removal | Already our aggregator; AI B-roll via Kling/Veo/Seedance per `research.md`. Use sparingly: AI footage next to real news footage is an editorial-trust problem (see gaps). |

No head-to-head Cantonese TTS benchmark exists in search results. Quality has to be decided by a listening test on 5 real news sentences with HK place names, English loanwords and numbers.

## HK sources (from web search, not scraped yet)

| Source | Route | Status |
|---|---|---|
| RTHK | RSS, pattern `rthk.hk/rthk/news/rss/e_expressnews_elocal.xml`; Chinese feeds `c_expressnews_clocal.xml` | Listed on RTHK's RSS page. |
| Gov press releases, news.gov.hk | RSS per department via the gov.hk RSS directory | Official. Best legal footing. |
| HK01, Now, TVB, Oriental Daily | No official feed found | Need a per-site check; HK01 and TVB video is copyrighted. |
| Telegram channels | Telethon or the Bot API (not searched this round) | Check each channel's reuse terms. |

## Recommended stack (one pick per stage)

| Stage | Pick | Cost |
|---|---|---|
| Ingest | `feedparser` on RTHK + gov.hk RSS, `yt-dlp` for clips; one Python function per source, files into `runs/<workflow>/<run-id>/` | $0 |
| ASR (Cantonese) | SenseVoiceSmall via FunASR; Qwen3-ASR as the challenger | $0 |
| Word timings | Qwen3-ForcedAligner if it passes; else Parakeet (already here) for English only | $0 |
| Shot detection | PySceneDetect | $0 |
| Script + edit plan | Claude, with video-use as the skill pattern | cents |
| Cut/QA | video-use cut logic + ffmpeg (or ffmpeg-skill MCP) | $0 |
| Reframe 9:16 | MediaPipe face → crop window, then HyperFrames `object-fit` + keyframed punch-ins | $0 |
| Cards, subtitles, zooms, transitions | HyperFrames registry blocks | $0 |
| Map | MapLibre inside a HyperFrames scene | $0 |
| Incident recreation | three.js via claude-animation-skills engine (exists) | $0 |
| Voiceover | Azure `zh-HK` as baseline; listening-test MiniMax and ElevenLabs; open models only if one passes by ear | ~$0.01/video |
| Music/SFX | Existing synth `sfx.py` + royalty-free bed (see gaps) | $0 |
| Background removal | rembg for stills; SAM2 via fal for video | cents |
| Render/mux | HyperFrames render → ffmpeg loudnorm per `pipelines.md` | $0 |

## Gaps (nothing good found)

1. **HK news ingest.** No maintained scraper; build four small functions. Per-source licensing decides which video you can reuse at all.
2. **Rights.** Re-editing RTHK/TVB footage is the biggest risk in this plan, bigger than any tooling choice. Gov press-release text + our own graphics/recreations is the safe lane. Decide this before building ingest.
3. **Cantonese written-vs-spoken.** News copy is written Chinese; voiceover should be spoken Cantonese. Needs an LLM rewrite step with a checked glossary (place names, jockey club, MTR stations). Nothing off the shelf.
4. **Cantonese subtitle line-breaking.** Chinese has no spaces; per-character animation needs custom splitting. HyperFrames caption blocks are English-word-oriented (not tested).
5. **Open Cantonese TTS quality.** All open candidates (CosyVoice, Qwen3-TTS, VoxCPM, Fish) are unproven for HK Cantonese. Assume paid TTS until a listening test says otherwise.
6. **Music/SFX library.** No open news-bed library surveyed; Pixabay/Pexels keys are still pending (`plan.md`).
7. **Broadcast look.** Lower-thirds, tickers and bumpers: HyperFrames has title/overlay blocks, but a HK-news house style is a design job, not a repo.
8. **Mandatory:** AI-content label on every publish and a human review gate (project rule). Synthetic voice reading real news needs a visible "AI voice" disclosure.

## Next step

Run a 1-hour spike: 5 RTHK sentences → Azure vs MiniMax vs ElevenLabs by ear, and 3 real clips through SenseVoice vs Qwen3-ASR for character accuracy. Everything else in the stack is already decided.
