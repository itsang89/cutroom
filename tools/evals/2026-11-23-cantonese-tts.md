# Cantonese TTS: 2026-11-23

**Job:** Cantonese voice-over for finance-news reels.
**Task:** one finance script (HSI, Tencent results, rate cuts, ending on a question). Samples are in `runs/tool-evals/2026-11-23-cantonese-tts/`, plus a Whisper round-trip check.

| Tool | Result |
|---|---|
| edge-tts `zh-HK-WanLungNeural` | **Kept.** Isaac picked it by ear; it sounds close to cantonese.ai |
| edge-tts `zh-HK-HiuMaanNeural` | Dropped: sounded "weird" |
| edge-tts `zh-HK-HiuGaaiNeural` | Dropped |
| canto-tts (default) | Dropped |

Cost USD 0.00.

**Open issue (Isaac, 2026-11-23, on the Anthropic IPO reel):** WanLung's pauses and some mispronunciations give it away as AI. Next challenger: cantonese.ai Lite (HK$99.9/mo), or Azure/MiniMax on 5 real news sentences with names, English words and numbers.
