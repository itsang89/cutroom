# Video types, free-first tools, pipelines — research (2026-11-19)

Rule: free/open first. Pay only where no free option is good enough.
Machine: MacBook Air M4, 16 GB RAM, ~66 GB free disk. That decides what can run locally.

## 1. Video types worth testing for marketing

| # | Type | What it looks like | Free? | Best tool |
|---|---|---|---|---|
| 1 | Kinetic typography / motion promo | Big animated text, product shots, stats, 10–30 s | Yes | HyperFrames |
| 2 | Animated explainer ("what if", how-it-works) | 2D/3D cartoon world, voiceover, captions, 30–75 s | Yes | claude-animation-skills, OpenMontage |
| 3 | Data / map / graph story | Line graph counting up, route on a map, exploded product view | Yes | HyperFrames blocks, claude-animation-skills `/graph` `/map-route` `/breakdown` |
| 4 | Faceless voiceover + real footage | Stock/archive B-roll, narration, captions | Yes | OpenMontage Documentary Montage, MoneyPrinterTurbo |
| 5 | Screen demo | Polished app walkthrough | Yes (needs a product to record) | OpenMontage Screen Demo |
| 6 | Clip factory | Long video/podcast → ranked short clips | Yes (needs long source) | OpenMontage Clip Factory, AI-Youtube-Shorts-Generator |
| 7 | AI character story | Consistent Pixar/clay/anime character, cinematic shots | Images free, motion paid | mflux images + fal image-to-video |
| 8 | Product comes alive | Product photo animated (orbit, unbox, transform) | Paid motion | fal Kling/Veo, first+last frame pinned |
| 9 | Avatar / UGC spokesperson | Realistic person talks to camera | Paid | HeyGen/Creatify API, only if needed |

Common structure across all: hook in <2 s → proof/payoff → one CTA. Platform split per one guide: TikTok for awareness, Reels for converting an existing audience, Shorts for search/education. Top ads fatigue in ~10–14 days, so volume and variety matter more than one perfect video.

## 2. Open-source building blocks (GitHub, checked 2026-11-19)

### All-in-one agent studios (start here)
| Repo | ★ | Licence | Why it matters |
|---|---|---|---|
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 81.7k | AGPL-3.0 | **Biggest find.** Turns Claude Code into a studio: 11 pipelines (animated explainer, animation, avatar, cinematic, clip factory, documentary montage, hybrid, localization/dub, podcast, screen demo, talking head). Works with zero API keys (Piper TTS, Pexels/Archive.org footage, Remotion + HyperFrames). "Paste a reference video → 2–3 original concepts + cost estimate". Approval gates, budget caps. Example: 60 s Pixar-style short for $1.33 with Kling via fal. AGPL is fine for internal use; only matters if we offer it as a service. |
| [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 145k | MIT | Topic → script → TTS → stock footage → captions. Simpler, mature, one format. |
| [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 938 | MIT | 11 styles as Claude skills: 3D what-if explainer, stick figure, low-poly, voxel, Kurzgesagt-style, graph, map route, exploded view. Renders locally, $0. |

### Renderers (code → MP4)
| Repo | ★ | Licence | Note |
|---|---|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 86.8k | Apache-2.0 | HTML/CSS/GSAP → deterministic MP4. Built for agents: Claude Code plugin, ~450 ready blocks (kinetic type, captions, charts, maps, 3D, transitions). Free desktop studio. Pro plan only adds HeyGen's paid models. Needs Node 22+. |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | 74k | Custom | React → video. Free for individuals and companies ≤3 people; paid company licence above that. |
| [mrdoob/three.js](https://github.com/mrdoob/three.js) | 119k | MIT | 3D in code (what claude-animation-skills uses). |
| Blender | 22k | GPL | Full 3D + physics, Python-scriptable. Heavy on a fanless Air. |
| Manim / Motion Canvas | 43k / 20k | MIT | Math/diagram animation. Niche; skip unless needed. |

### Agent skill packs (plug into Claude Code)
[iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) (1.9k, MIT, 56 skills) · [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion) (2.7k, MIT, promos/kinetic type) · [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) (3.1k, MIT, hand-painted cartoon) · index of 500+: [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills).

### Free models by job
| Job | Free pick | Runs on this Mac? | Paid only if… |
|---|---|---|---|
| Voice (EN) | Kokoro (Apache), Chatterbox (MIT, cloning), Piper | Yes, fast ([mlx-audio](https://github.com/Neywa-Labs/mlx-audio)) | — |
| Voice (Cantonese) | CosyVoice / Qwen3-TTS / Fish Speech — Cantonese quality unproven | Heavy on 16 GB | Free fails a listening test → ElevenLabs v4 (~$0.08/min) |
| Captions / timings | faster-whisper, whisperX | Yes | — |
| Images | Z-Image-Turbo, FLUX.2 klein 4B via [mflux](https://github.com/mflux-community/mflux) | Yes, ~15–40 s/image | Need top quality fast → Seedream on fal ($0.035/img) |
| Music | [ACE-Step 1.5](https://github.com/ACE-Step/ACE-Step-1.5) (MIT, commercial use stated), Pixabay/YouTube Audio Library | ACE-Step slow without GPU | — |
| Stock footage | Pexels, Pixabay, Unsplash, Archive.org, NASA | n/a (free keys) | — |
| AI video | LTX-2 via MLX (int4) — minutes per 4 s clip; Wan 2.2 impractical (82 min/2 s on a 64 GB Mac) | **No, too slow** | See below |
| Lip-sync avatar | MuseTalk, LatentSync, InfiniteTalk | Needs NVIDIA GPU | Rent GPU (`room-cli gpu`) or HeyGen |

### AI video — the one place we pay
- Free, manual (by hand, no API): Google Flow ~50 credits/day ≈ 5 Veo 3.1 Lite clips; Kling ~66 credits/day ≈ 6 clips at 720p. Good for testing whether AI motion is worth it.
- Paid API, via fal: Pika frames $0.04/s, Kling 3.0 Standard $0.084/s, Veo 3.1 Fast $0.10/s, Wan 3.0 720p $0.10/s. ≈ $1–5 per 30–60 s video.
- Batch alternative: rent a GPU hour and run Wan 2.2 / LTX-2 open models.

## 3. Note on ffmpeg

Local ffmpeg lacks `drawtext`/`libass`. HyperFrames and Remotion draw captions in a headless browser, so this only matters for pure-ffmpeg pipelines (MoneyPrinterTurbo). Fix if needed: `brew install ffmpeg-full`.

## Sources
- GitHub API repo metadata (stars, licence, last push), 2026-11-19
- [OpenMontage README](https://github.com/OpenMontageInc/OpenMontage) · [HyperFrames README](https://github.com/heygen-com/hyperframes) · [claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills)
- [Short-form ad structure — JoinBrands](https://joinbrands.com/blog/short-form-video-ads/) · [Platform comparison — Tiger Pistol](https://tigerpistol.com/reels-vs-tiktok-vs-youtube-shorts-2026/) · [Short-form ad performance — Stackmatix](https://stackmatix.com/blog/short-form-video-ads-performance-data)
- [LTX-2 MLX port](https://github.com/dgrauet/ltx-2-mlx) · [LTX-2 vs Wan 2.2 on Mac](https://lilting.ch/en/articles/ltx2-wan22-mac-local-video-gen)
- [mflux FLUX.2 klein 4-bit](https://huggingface.co/ar9av/FLUX.2-klein-4B-mflux-4bit) · [mflux skill estimates](https://clawhub.ai/pjain/mflux)
- [Open TTS 2026 — localaimaster](https://localaimaster.com/blog/best-local-tts-models) · [TTS ranking — offlinetts](https://offlinetts.com/blog/tts-model-ranking-2026/) · [CanTTSo Cantonese thesis](https://theses-dissertations.princeton.edu/entities/publication/6a64deb1-3533-4745-a8aa-8d69e4657379)
- [ACE-Step 1.5](https://github.com/ACE-Step/ACE-Step-1.5) · [ACE-Step model card](https://huggingface.co/ACE-Step/acestep-v15-base/blob/main/README.md)
- [Free AI video tiers — Dreamina](https://dreamina.capcut.com/ai-video/free-ai-video-generators-recurring-credits-vs-trials-2026) · [Krea free generators](https://www.krea.ai/blog/best-free-ai-video-generators-in-2026)
- fal price pages as cited in [research-codex.md](research-codex.md)
