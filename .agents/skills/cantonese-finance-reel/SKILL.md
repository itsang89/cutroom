---
name: cantonese-finance-reel
description: Create or revise a Cantonese finance-news reel for Hong Kong viewers using the approved v2 workflow in the AI Marketing Video Pipline project. Use for requests to research, script, or render a finance-news short, including requests for today's reel.
---

# Cantonese finance-news reel

Use this from the AI Marketing Video Pipline checkout. Read `CLAUDE.md`, `templates/finance-reel/README.md`, and the latest feedback in `docs/finance-reel-log.md` relative to the repository root. The README holds the story schema and exact build and render commands. For a revision, start from the existing run's `story.json` and reuse its assets.

## Editable defaults

- **Audience and time** — Hong Kong Cantonese. Treat “today” as Hong Kong time, and label US session dates and price timestamps clearly.
- **Format** — Approved v2. Aim for 50–60 seconds, 1080×1920, 30 fps. Use a result-first hook, one card per beat, on-screen subtitles, a closing poll and the white end card. The placeholder brand is `財動 · 美股快訊`.
- **Media** — Real, dated footage, a quiet music bed and free tools first. Use 3D only when it helps explain a beat and suitable footage is unavailable.
- **Voice** — Start with edge-tts `zh-HK-WanLungNeural` at `+10%`. The read should sound like spoken Hong Kong Cantonese. Use natural phrases and place pauses where a presenter would breathe.

## Workflow

1. **Pick and verify the story.** For an open topic, compare timely candidates and choose one with a clear consequence, contrast or question for the audience. Check latest available prices and dates against official releases, filings or exchange data where available, and corroborate with credible reporting. Show the comparison baseline and distinguish a scheduled event from a confirmed one. Attribute allegations to the reporting source. Keep the investment disclaimer and report without giving buy or sell advice.
2. **Write and source.** Create `output/<run-id>.json` from the finance-reel template. Pick real footage relevant to each beat, label archival footage when timing matters, and record its source and rights status. Reuse a suitable music bed, credit it, and duck it under narration. Save the editorial cutoff, sources, calculations and media credits in `output/<run-id>/editorial.md`.
3. **Build and check.** Run `build.py` per the README. Listen to the assembled voiceover, especially pauses, English words, company names, tickers and prices. Rewrite or re-punctuate problem lines, rebuild using the voice cache, then listen again in context. If listening is unavailable or pronunciation remains unresolved, flag that for review. Take snapshots and check footage crops, card readability, subtitles and the end card.
4. **Render and deliver.** Run `render.sh`, check the decoded export and delivery specs, and log attempts and costs in `docs/video-usage.md`. Deliver the MP4 and editorial notes, with a frame preview when useful. For a script-only or research-only request, stop at the requested deliverable.

Delivery is for review. Before any authorized publication, confirm footage clearance and human approval, refresh time-sensitive claims as needed, and apply the platform's AI-content label per `CLAUDE.md`.
