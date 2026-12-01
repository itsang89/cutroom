---
name: cantonese-finance-reel
description: Research, script, render, or revise a Cantonese finance-news reel for Hong Kong viewers using Cutroom's finance-reel workflow.
---

# Cantonese finance-news reel

Work from the Cutroom repository root. Read `CLAUDE.md` and the latest feedback in `workflows/finance-reel/log.md`.

Aim for 50–60 seconds in the approved 動媒 Don Media-style format. Lead with the result, use one card per beat, burn in Cantonese subtitles, and close with a poll and white end card. Start with the voice and brand in the story template. Use suitable dated footage and quiet music. Use 3D only when it helps explain a beat and suitable footage is unavailable.

## Make a reel

1. **Pick and verify the story.** For an open topic, compare current stories and choose one with a clear consequence or question for Hong Kong viewers. Interpret “today” in Hong Kong time, label US session dates and price timestamps, and verify figures using releases, filings, or exchange data where available. Show the baseline for comparisons, distinguish scheduled events from confirmed ones, and attribute allegations. Keep the investment disclaimer and report the news without buy or sell advice.
2. **Write and source.** Copy the story template for a new run. For a revision, edit the existing run's story and reuse its assets. Pick footage for each beat, label archival footage when timing matters, and record the editorial cutoff, sources, calculations, credits, and rights status in the run's `editorial.md`. Reuse a suitable music bed and duck it under narration. For research-only or script-only requests, stop at the requested deliverable.
3. **Build and review.** Listen to the narration in context, checking natural Cantonese phrasing, pauses, names, English words, tickers, and prices. Rewrite or re-punctuate awkward lines and rebuild. Voice clips are cached by voice, rate, and text. Flag any pronunciation you cannot verify or resolve. Check snapshots for footage crops, card readability, subtitles, and the end card before rendering.
4. **Render and deliver.** Confirm a decoded 1080×1920 H.264/AAC export at 30 fps using the render script's ffprobe output and contact sheet. Log runs, tests, retries, and costs in `docs/video-usage.md` per `CLAUDE.md`. Deliver the MP4 and editorial notes for review. Flag footage clearance or other outstanding checks for the user before posting.

## Commands

Use an existing run ID for revisions. The commands assume the repo root. Network access and cache access are needed for the build, and Chromium may need to run outside the sandbox.

```bash
run="runs/finance-reel/<run-id>"  # Replace <run-id> before running.
mkdir -p "$run"
cp workflows/finance-reel/story.json "$run/story.json"  # New runs only.
# Edit "$run/story.json" before building.
tools/claude-animation-skills/kit/.venv/bin/python workflows/finance-reel/build.py "$run/story.json" "$run"
hyperframes snapshot "$run" --at 1.6,12,21.5
workflows/finance-reel/render.sh "$run"
```

Quote the run path and use the HyperFrames binary referenced by `render.sh` if it is missing from `PATH`. The build prints line start times. The render writes `final.mp4` and `contact.png`.

## Story input

- `voice`, `rate` — edge-tts defaults to `zh-HK-WanLungNeural` at `+10%`.
- `brand`, `source`, `disclaimer` — branding and attribution. Keep the non-advice disclaimer.
- `hook.lines` — two or three lines styled `gold`, `white`, or `cyan`. Use `<r>…</r>` to highlight a keyword. `hook.say` is the spoken hook.
- `music` — `{src, gain, start}`. Credit music and footage in `credits` and include the required attribution for licensed tracks.
- `clip` (hook or scene) — `{src, from, x, zoom, y, credit}`. Footage is trimmed and center-cropped to 9:16. Use `x` and `y` to position the crop and `zoom` to tighten it.
- `scenes[]` — each scene has `lines` and an optional `card`. Each line produces one voice clip and punctuation-split subtitles. `at` is the line index for revealing an element. On footage-only scenes, use `chip` for location or date and `<em>` for yellow emphasis.

| Card | Options |
| --- | --- |
| `ticker` | Count-down, change, chips; `dp`, `unit`, `color` |
| `timeline` | Date and text rows; `hl: true` highlights a row |
| `drawdown` | Line chart with a −20% band and bracket; label illustrative paths with `note: "走勢示意"` |
| `checklist` | Reason rows |
| `movers` | Percentage bars, red down and green up |
| `poll` | VS tiles, typed comment, call to action |

New card types are builders in `workflows/finance-reel/template.html` that return `t => cardElement`.

## Footage

Search with `yt-dlp --flat-playlist --print "%(id)s | %(channel)s | %(duration)s | %(title)s" "ytsearch8:<query>"`. If Homebrew's build returns HTTP 403, the workflow uses `uvx --from "yt-dlp[default]@latest" yt-dlp`. Save footage under `assets/footage/<topic>/`. Use a 1 fps contact sheet to pick the start time, for example `ffmpeg -ss 0 -t 64 -i footage.mp4 -vf "fps=1,scale=160:-1,tile=8x8" -frames:v 1 sheet.png`.
