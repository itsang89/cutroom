# Finance reel (Cantonese, Don Media-style)

Turns a finance news brief into a 50–60 s Cantonese vertical reel. The format is copied from 動媒 Don Media (see `docs/research/research-donmedia.md`): a result-first hook, one card per beat, burned-in subtitles, a poll question, and a white end card. Cost: $0.

Read [Isaac's reel feedback](log.md) before starting a new reel.

## Run

From the repo root, run each step outside the sandbox. edge-tts needs network access and uv's cache, and HyperFrames needs Chromium.

```bash
cp workflows/finance-reel/story.json runs/finance-reel/<run-id>.json   # edit the story
tools/claude-animation-skills/kit/.venv/bin/python workflows/finance-reel/build.py runs/finance-reel/<run-id>.json runs/finance-reel/<run-id>
workflows/finance-reel/render.sh runs/finance-reel/<run-id>            # writes final.mp4 + contact.png
```

- `build.py` prints the start time of every line. Aim for 50–60 s.
- Voice clips are cached by voice + rate + text, so editing one line regenerates only that line.
- Listen to the narration before rendering. Check that pauses follow natural Cantonese phrasing, and check pronunciation of names, English words, tickers, and prices. Rewrite or re-punctuate awkward lines, rebuild, and listen to the revised read in context.
- Stills before you render: `hyperframes snapshot runs/finance-reel/<run-id> --at 1.6,12,21.5`. See `render.sh` for the binary path.

## story.json

| Field | What |
|---|---|
| `voice`, `rate` | edge-tts voice, default `zh-HK-WanLungNeural` at `+10%`. Change only these two fields to swap in another voice or engine. |
| `brand` | Placeholder name `財動 · 港股快訊`. Replace it once a channel name is chosen. |
| `source`, `disclaimer` | Shown on every frame and on the end card. Keep the not-investment-advice line. |
| `hook.lines` | 2–3 lines. Styles are `gold`, `white` or `cyan`. `<r>…</r>` marks a keyword (red, or gold on the cyan line). `hook.say` is the spoken hook. |
| `music` | `{src, gain, start}`: a real track, ducked under the voice. Example: `gain` 0.09 sits about 14 dB under the voice. |
| `credits` | Footage and music credits, printed small on the end card. A CC BY track needs this. |
| `clip` (hook or scene) | Real footage: `{src, from, x, zoom, y, credit}`. Trimmed and centre-cropped to 9:16. `x`/`y` set the crop centre (0–1); `zoom` > 1 crops tighter, e.g. `zoom: 1.4, y: 0` cuts a TV lower-third. `credit` shows as `片段來源：…`. |
| `chip` | Place/date tag on footage-only scenes. `<em>` renders yellow. |
| `scenes[]` | Each scene has an optional `card` and its `lines`. With no `card`, the footage shows clearly (dimmed 10%); with one, it is dimmed 50% behind the card. Each line is one voice clip, and its subtitles are the same text split at punctuation. `at` = the index of the line that reveals a row, chip or stamp. |

Card types:
- `ticker`: count-down number, change, chips. Options: `dp` decimals, `unit`, `color`.
- `timeline`: date and text rows; `hl: true` makes a row black.
- `drawdown`: line chart with a −20% band, stamp and % bracket. Label an illustrative path with `note`.
- `checklist`: ✖ reason rows.
- `movers`: % bars, red down and green up.
- `poll`: VS tiles, a typed comment and a CTA.

To add a type, add a builder in `template.html` that returns `t => cardElement`.

## Rules
- Use real numbers from the source. Mark any illustrative chart path (`note: "走勢示意"`).
- Report the news, never tell viewers to buy or sell (SFC). The disclaimer stays on.
- Human review before posting. Set the AI label on every publish.
- Log each run in `docs/video-usage.md`.

## Footage
- Find clips: `yt-dlp --flat-playlist --print "%(id)s | %(channel)s | %(duration)s | %(title)s" "ytsearch8:<query>"`.
- Download with `uvx --from "yt-dlp[default]@latest" yt-dlp` into `assets/footage/<topic>/`, outside the sandbox. Homebrew's yt-dlp gets HTTP 403.
- Choose `from` with a 1 fps contact sheet: `ffmpeg -ss S -t 64 -i f.mp4 -vf "fps=1,scale=160:-1,tile=8x8" sheet.png`. Keynote highlight reels cut to slides every few seconds.
- Footage from news channels is copyrighted, and a credit is not a licence. Clear the rights before publishing.

## Known gaps
- Subtitle timing is split by character count, not word-aligned.
- No 3D yet. Use it only where there is no footage (Isaac, 2026-11-23).
- Music must be picked by hand. HeyGen's catalogue needs `npx hyperframes auth login`.
