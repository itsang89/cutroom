# Finance reel: Isaac's feedback and what we've tried

The working log for the Cantonese finance-news channel (`workflows/finance-reel/`). Each entry records Isaac's feedback word for word, then what we tried and learned. Costs go in `docs/video-usage.md`.

## Isaac's feedback

### 2026-11-23 · on v1 (恒指技術熊市)
> the reels looks fine, it is not a must to hard copy the three js 3d animation in to every reels, apply to place that make sense. for the reels, it does not use real footage, even financial news you can find footage, try to use real footage to sound more trusting. add slight background music. try with the famous jensen huang new recently for the next try.

What this means:
1. The format and cards in v1 are fine. Keep them.
2. Use 3D only where it adds something. It isn't required in every reel.
3. Use **real footage** behind or between the cards. Code-drawn backgrounds feel less trustworthy.
4. Use **subtle background music**. v1's synthesised pad didn't count.
5. Next topic: Jensen Huang.

### 2026-11-23 · on the Anthropic IPO reel

> the reels looks good, the voice over pausing is a bit weird and some of the pronunciation is not good some words is pronouced wrongly and it immeiately make let viewers things that it is ai generated .

Keep the visual format. On the next reel, listen to the full Cantonese read before rendering. Check pauses within and between phrases, and listen closely to company names, English words, tickers, and prices. Rewrite awkward phrases or adjust their breaks, then regenerate and listen to the affected lines in context. Flag any remaining pronunciation issues for review.

## Runs: what we tried and learned

### 2026-11-23 · v2 Jensen Huang resigns (`runs/finance-reel/2026-11-23-finance-jensen-resign/`)
Result: `final.mp4`, 61.8 s, 1080×1920, 30 fps, H.264/AAC, −14.5 LUFS. 9 footage clips, 4 cards and a poll. Cost USD 0. Isaac hasn't reviewed it yet. Not for publishing.

**Story.** Jensen Huang resigned as Nvidia CEO on 2026-11-12. On 2026-11-20 Reuters reported an SEC accounting review, and NVDA fell 14% that day.
- Facts come from the TechCrunch timeline, CNBC, Nvidia's own letter (2026-11-08) and Yahoo Finance daily closes.
- Confirmed and alleged claims are kept apart. The spy claim is voiced as "報道指…被美國政府懷疑", and Huang is not named as a spy.
- The drawdown chart uses real closes: 239.24 on 2026-10-06 to 125.53 on 2026-11-20, −47.5%. The v1 "走勢示意" path is gone.
- Figures and their sources: Q3 revenue $115.8B, +103% (Nvidia). Nearly $500B wiped in one day (Motley Fool). $2.7T lost since October (24/7 Wall St.).

**Pipeline changes (template v2)**
- **Footage.** Each scene and the hook can take a `clip` (`src`, `from`, `x`, `zoom`, `y`, `credit`). `build.py` trims and crops each one to a muted 1080×1920 30 fps file, cached by its parameters. The template adds a slow push-in, dims the clip to 50% under a card and to 10% without one, and shows `片段來源：<credit>` in the source chip.
- **Footage-only scenes.** A scene with no `card` shows the clip clearly, with a `chip` place/date tag (Don Media style).
- **New card: `timeline`.** Date column plus text. The `hl` row is black.
- **Ticker options.** `dp` (decimals), `unit`, `color` (green for up). The number no longer wraps.
- **Music.** `story.music` (`src`, `gain`, `start`) replaces the synthesised pad. It is ducked under the voice. The mix now runs at 48 kHz.
- **Credits.** `story.credits` prints on the end card. Footage sources plus the CC BY music credit.

**What we tried and learned**
- **Footage source.** Searching YouTube with `yt-dlp ytsearch` works well for news. Useful channels were NVIDIA (keynote), Reuters (2026-11-12 HQ flowers), CNBC (Kress interview) and WSJ (HQ interior).
- **yt-dlp.** Homebrew's 2026.07 build gets HTTP 403 from YouTube. `uvx --from "yt-dlp[default]@latest" yt-dlp` (2026.10.26) works, outside the sandbox. `--download-sections` also 403s; download the whole video and trim with ffmpeg.
- **Keynote highlight reels cut to slides every 2–5 s.** Pick Jensen-only runs from a 1 fps contact sheet (`fps=1,tile=8x8`), not from a coarse sheet. Usable runs in `kDd24YOeqQQ`: 92–95 s, 118–122 s, 134–138 s, 219–224 s.
- **TV footage has burned-in captions and lower thirds.** CNBC's lower third collided with our subtitles. The fix was `zoom: 1.4, y: 0` to crop it out. Reuters' caption box sits at x 0.08–0.5, so use crop `x: 0.76` to avoid it.
- **The local ffmpeg has no `drawtext` filter.** Contact sheets can't be timestamped. Compute the times instead: tile k is at k·D/N.
- **edge-tts is flaky.** "No audio received" can hit the same line on one run and pass on the next. Rerun the build; cached lines are skipped.
- **Length.** The first draft ran 73 s at 4.3 chars/s. Cutting redundant lines brought it to 59.5 s plus the end card. Budget about 250 voiced characters for 60 s.
- **Music.** HyperFrames/HeyGen isn't signed in, so its catalogue was unavailable. Used Kevin MacLeod "Hiding Your Reality" (incompetech, CC BY 4.0, credited) at gain 0.09. In voice gaps the music sits about 14 dB under the voice. That is measured, not heard.
- **3D.** Not used, per Isaac's feedback. Real footage covered every beat. Keep 3D for stories with no footage, such as a concept explainer or a map.

**Risks and open items**
- **Rights.** News-channel footage (Reuters, CNBC, WSJ) is copyrighted. A credit isn't a licence. HK has no broad fair use, only fair dealing for news reporting, which is narrow. Settle this before publishing; Isaac deferred sourcing and rights. NVIDIA keynote footage is lower risk but still copyrighted.
- **Defamation.** Keep alleged claims attributed ("報道指"). Never state the spy claim as fact.
- **Brand.** `財動 · 美股快訊` is still a placeholder.

### 2026-11-23 · Anthropic IPO reversal (`runs/finance-reel/2026-11-23-finance-anthropic/`)

- **Editorial cutoff.** Hong Kong afternoon before the 23 November US session. ANT closed Friday at US$88.91, down 8.5% on the day. The same close was 7.1% above the US$83 offer and 20.3% below the US$111.50 first trade. Cboe and MIAX confirmed the scheduled Monday options listing. Source links, calculations and footage credits are in `editorial.md` beside the render.
- **Production.** Reused Cantonese WanLung at +10%, the finance-reel cards and Kevin MacLeod’s CC BY 4.0 bed. Used seven cuts from real 19 November listing footage. The snapshot pass identified unrelated captions baked into one clip, which was replaced with clean coverage of the ceremony.
- **Delivery.** `final.mp4` is 54.20 s at 1080×1920, 30 fps, H.264/AAC and −14.5 LUFS. The HyperFrames check passed and decoded frames confirmed the cards, subtitles and end card. Footage clearance and human review are pending.
