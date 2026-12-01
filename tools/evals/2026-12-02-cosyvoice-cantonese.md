# CosyVoice 3 Cantonese: 2026-12-02

**Job:** Cantonese voice-over for finance-news reels.
**Task:** same HSI/Tencent script as the 2026-11-23 eval (`yue_news.txt`). CosyVoice 3 (`Fun-CosyVoice3-0.5B-2512`, upstream repo, CPU) with the instruction `请用广东话表达` and the Don Media 9 s reference (test only, not publishable). Blind pair, shuffled, scored by Isaac.

| Tool | Score (1-5) | Note |
|---|---|---|
| edge-tts `zh-HK-WanLungNeural` | 3.5 | Current tool |
| CosyVoice 3, instruct Cantonese + clone | 2 | Spoke Cantonese this time, but with an accent |

**Verdict: drop for Cantonese.** The instruction fixes the language but not the accent. Likely cause: the cloned reference voice carries its own accent, and the 0.5B model is weak on Cantonese. This is a guess; I did not test a different reference or no reference. WanLung stays, still the weakest link.
**Cost/speed:** free. 50 s for 19.4 s of audio on CPU. About 9 GB of model and deps.
**Caveat:** one take, one listener.
**Evidence:** `runs/tool-evals/2026-12-02-cosyvoice-yue/` (`gen.py`, blind clips, answer key, output).
