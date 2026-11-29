# AI short-form video for marketing — research notes

Researched 2026-11-19. Prices move monthly; numbers are rough guides from aggregator blogs. Check official pricing pages before budgeting.

## 1. How an AI marketing short is actually made

Nobody types one prompt and gets a finished ad. Every working pipeline is an assembly line:

| Step | What it does | Typical tool |
|---|---|---|
| 1. Brief | Product, audience, angle, CTA | You / a JSON file |
| 2. Script | Hook (first 1–2 s), body, CTA. 15–45 s total | LLM (Claude) |
| 3. Shot list | Split script into 3–8 scenes, each with a visual prompt | LLM |
| 4. Visuals | Generate a clip or image per scene | Video model (Kling, Veo, Seedance, Wan) or stock footage (Pexels) |
| 5. Voice | Voiceover from script | TTS (ElevenLabs, Cartesia, Kokoro) |
| 6. Captions | Word-level timestamps → burned-in captions | Whisper (or TTS timestamps) |
| 7. Assembly | Stitch clips + voice + music + captions, 1080x1920 | ffmpeg or Remotion |
| 8. Review | Human checks before posting | You |
| 9. Publish | Upload with AI label set | YouTube Data API, Instagram Graph API |

Key insight: the LLM and the assembly code are cheap and fully under your control. The video model is the expensive, slow, unpredictable part. Design so you can swap it or skip it.

## 2. The three pipeline types worth building

1. **Faceless explainer** — stock/AI b-roll + voiceover + big captions. Cheapest (~$0.10–$1/video with stock, ~$2–6 with AI clips). Best first build.
2. **Product showcase** — your product photo → image-to-video model animates it (orbit shot, lifestyle scene). Most "marketing-native". ~$1–5/video.
3. **AI UGC / avatar ad** — a realistic person talks about the product to camera. Buy, don't build: HeyGen, Creatify, Arcads have APIs (~$2–11/video, API plans ~$99+/mo).

## 3. Video models (Nov 2026)

- **Sora is dead.** OpenAI shut down the Sora app 2026-04-26 and the API 2026-09-24. Ignore old tutorials that use it.
- **Kling 3.0** — strong motion, good image-to-video. ~$0.03–0.14/s depending on tier and route.
- **Veo 3.1 (Google)** — top quality, native audio and lip-sync. Lite/Fast tiers ~$0.03–0.08/s; full with audio much higher.
- **Seedance 2.0 (ByteDance)** — tops image-to-video leaderboards. ~$0.05–0.13/s.
- **Wan 2.5** — open weights, ~$0.05/s hosted, can self-host on a GPU.

Clips are 5–10 s each, so one 30 s short = 3–6 generations. Expect to throw away 30–50% of clips (bad hands, warped text, physics glitches). Budget for retries.

**Use an aggregator (fal.ai or Replicate)** instead of signing up to each vendor: one key, one API shape, and you can switch models by changing a string.

## 4. Voice

- **ElevenLabs** — best quality, ~$0.04–0.08 per 1k chars. A 30 s script is ~450 chars, so under $0.05.
- **Cartesia / Inworld** — cheaper, close in quality.
- **Kokoro** — free, open, runs on a Mac CPU. Lower quality, fine for drafts.
- OpenAI TTS reportedly deprecated (shutdown 2027-01-06, unconfirmed). Avoid.

## 5. Captions and assembly

- Captions matter: most viewers watch muted. Big, centered, 1–3 words at a time, karaoke highlight.
- Get word timings from Whisper (local, free) or from the TTS API.
- **Local machine note:** the installed ffmpeg 9.0.1 has no `drawtext` or `subtitles` filter, so it can't burn captions. Fix: `brew install ffmpeg-full`, or render with Remotion (React-based, nicer animated captions).

## 6. Platform rules (the part that kills channels)

- **YouTube:** AI is allowed. Two separate rules:
  - Realistic synthetic content must be labeled "altered or synthetic". The label doesn't hurt reach.
  - "Inauthentic content" policy (renamed from "repetitious", 2025-07-15) demonetizes *mass-produced, templated* videos. 50 near-identical videos a day = channel risk. Variety and real value per video matter.
- **Instagram/Meta:** photorealistic AI video and realistic AI audio must be labeled. The Content Publishing API has an `is_ai_generated` flag (added 2026-06-22). It must be set when the media container is created — it can't be fixed after posting. Meta also auto-detects C2PA metadata.
- **Claims and likeness:** no fake testimonials presented as real customers, no real people's faces/voices without permission, no unproven product claims. Ad law (e.g. FTC) applies to AI ads too.

## 7. What already exists (don't rebuild blindly)

- `gyoridavid/short-video-maker` — TS; Kokoro + Whisper + Pexels + Remotion; REST/MCP server.
- n8n templates — Claude/Gemini script → Edge TTS → ffmpeg karaoke captions.
- `shortsmith` (PyPI) — tiny, ffmpeg only.

Good for reference. Building our own small Python pipeline is still worth it because the marketing-specific parts (brief → angles → hooks, brand consistency, product image-to-video) are what these lack.

## Sources

- [Sora discontinuation — OpenAI Help](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation)
- [the-decoder: two-stage Sora shutdown](https://the-decoder.com/openai-sets-two-stage-sora-shutdown-with-app-closing-april-2026-and-api-following-in-september/)
- [AI video API pricing — CometAPI](https://www.cometapi.com/ai-video-api-pricing/)
- [Sora 2 vs Veo 3.1 vs Kling 3.0 vs Seedance 2.5 — aiapi-pro](https://aiapi-pro.com/blog/sora-2-vs-veo-3-1-vs-kling-vs-seedance-2026)
- [AI video model pricing (Aug 2026) — invideo](https://invideo.io/blog/ai-video-model-pricing)
- [fal.ai best image-to-video APIs 2026](https://fal.ai/learn/tools/best-image-to-video-apis-2026)
- [fal.ai pricing](https://fal.ai/pricing)
- [TTS API pricing comparison — Inworld](https://inworld.ai/resources/tts-api-pricing-comparison)
- [Best TTS APIs — DevToolLab](https://devtoollab.com/blog/best-text-to-speech-apis)
- [YouTube inauthentic-content policy 2026 — lenspov](https://lenspov.com/articles/youtube-ai-content-demonetization-2026)
- [YouTube AI disclosure 2026 — air.io](https://air.io/en/youtube-hacks/youtube-ai-disclosure-in-2026-label-it-yourself-or-youtube-will)
- [Instagram Platform changelog (is_ai_generated)](https://developers.facebook.com/documentation/instagram-platform/changelog)
- [Meta AI label help page](https://help.instagram.com/761121959519495)
- [short-video-maker](https://dev.co/ai/mcp/short-video-maker)
- [n8n faceless shorts workflow](https://n8n.io/workflows/17566-render-faceless-vertical-shorts-with-gemini-or-claude-edge-tts-and-ffmpeg/)
- [Best AI UGC ad tools 2026 — Creatify](https://creatify.ai/blog/the-8-best-ai-ugc-ad-tools-in-2026)
- [HeyGen pricing 2026 — arcade](https://www.arcade.software/post/heygen-pricing)
