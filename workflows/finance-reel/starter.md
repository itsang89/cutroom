# Cantonese finance-news reel: complete starter kit

Give this file to your coding agent (Claude Code, Codex or similar) in an empty folder. It contains everything needed to set up and run the workflow from scratch: tools, every source file, the editorial process and the lessons learned so far. Do not change the code below unless a step fails.

**What it makes:** a 50–60 s vertical (1080×1920, 30 fps, H.264/AAC) Cantonese finance-news reel for Hong Kong viewers. Format: a result-first hook, one animated card per story beat over real dated news footage, burned-in subtitles, a quiet music bed, a closing poll and a white end card. Voice is free Microsoft edge-tts (`zh-HK-WanLungNeural`). Direct cost: USD 0.

**Pipeline:** `story.json` (you write it) → `build.py` (voice, timing, audio mix, footage crops, `index.html`) → `render.sh` (HyperFrames renders the HTML to video, ffmpeg normalises to −14 LUFS and the delivery format).

---

## Part 1 — Instructions for the agent

You are setting up and running this workflow. Do the steps in order.

### 1.1 Install the tools

Needed on the machine (macOS commands shown; use the Linux equivalents if needed). Ask the user before installing anything system-wide.

| Tool | Why | Install |
|---|---|---|
| ffmpeg + ffprobe | trim/crop footage, decode audio, final encode | `brew install ffmpeg` |
| uv | runs Python, edge-tts and yt-dlp without a manual venv | `brew install uv` |
| Python ≥ 3.12 | build script (uv fetches it if missing) | `uv python install 3.12` |
| Node.js ≥ 22 (tested on 26.13.1) | runs the HyperFrames CLI | `brew install node` or nvm |
| HyperFrames CLI 0.9.84 | HTML → MP4 renderer (headless Chrome) | run on demand with `npx -y hyperframes@0.9.84` |
| curl | downloads the font and GSAP on first build | preinstalled |

No API keys are required. Network access is required for edge-tts, yt-dlp, the first font/GSAP download and the first `npx` run. If your agent runs in a sandbox, run `build.py`, `render.sh`, yt-dlp and HyperFrames outside it (they need network, the uv cache and Chromium).

Check:

```bash
ffmpeg -version | head -1 && uv --version && node --version && npx -y hyperframes@0.9.84 --help | head -3
uvx edge-tts --list-voices | grep zh-HK
```

### 1.2 Create the project files

Create this layout and write each file in Part 3 with **exactly** the content shown:

```text
<project>/
├── workflows/finance-reel/
│   ├── build.py
│   ├── render.sh          # chmod +x
│   ├── template.html
│   └── story.json         # example story (the original v1 test reel)
├── tools/                 # filled automatically: fonts/NotoSansHK.ttf, vendor/gsap.min.js
├── runs/finance-reel/
│   ├── footage/<topic>/   # downloaded source video
│   ├── music/             # music beds
│   └── <run-id>/          # one folder per reel (built + rendered here)
└── docs/
    ├── video-usage.md     # cost log, one row per run (template in Part 4)
    └── finance-reel-log.md# feedback + lessons log (seed it with Part 5)
```

```bash
chmod +x workflows/finance-reel/render.sh
mkdir -p assets/footage assets/music tools docs
```

### 1.3 Smoke test (no footage, no music)

The example `story.json` has no `clip` or `music`, so it runs with nothing downloaded:

```bash
uv run --with numpy --with soundfile python workflows/finance-reel/build.py workflows/finance-reel/story.json runs/finance-reel/test
workflows/finance-reel/render.sh runs/finance-reel/test
```

Expected: `build.py` prints a timeline (~53 s total), `render.sh` prints `h264 1080x1920 30/1`, `aac`, and `ok: runs/finance-reel/test/final.mp4`. Open `runs/finance-reel/test/contact.png` to see 12 frames. If edge-tts fails with "No audio received", just rerun: finished lines are cached.

### 1.4 Get a music bed (once)

Download a quiet instrumental with a licence that allows reuse, e.g. Kevin MacLeod "Hiding Your Reality" from incompetech.com (CC BY 4.0, needs the credit line). Save it to `assets/music/Hiding_Your_Reality.mp3`. Put the credit in the story's `credits` field.

Then follow Part 2 for every real reel.

---

## Part 2 — The workflow (do this for every reel)

### Defaults (editable)

- **Audience and time.** Hong Kong Cantonese viewers. "Today" means Hong Kong time. Label US session dates and price timestamps clearly (US close is the next morning in HK).
- **Format.** 50–60 s, 1080×1920, 30 fps. Result-first hook, one card per beat, subtitles, closing poll, white end card. Placeholder brand: `財動 · 美股快訊` (change `brand` in the story).
- **Media.** Real, dated footage and a quiet music bed. Free tools first. Code-drawn backgrounds feel less trustworthy than footage.
- **Voice.** edge-tts `zh-HK-WanLungNeural` at `+10%`. It must sound like spoken Hong Kong Cantonese (口語: 咗、嘅、係、喺), not written Chinese read aloud.
- **Length budget.** About 250 voiced characters ≈ 60 s (≈ 4.2 chars/s). `build.py` prints chars/s.

### Step 1 — Pick and verify the story

1. For an open topic, compare 2–3 timely candidates. Pick one with a clear consequence, contrast or question for the viewer (e.g. "IPO buyers at the first trade are down 20%, buyers at the offer are still up 7%").
2. Check the latest prices and dates against primary sources: company releases, filings, exchange data. Corroborate with credible reporting (Reuters, AP, Bloomberg, CNBC).
3. Show the comparison baseline for every % (from what price, on what date). Separate a *scheduled* event from a *confirmed* one.
4. Attribute allegations to the source: `報道指…`. Never state an allegation as fact.
5. Report the news only. Never tell viewers to buy or sell (HK SFC rules). The disclaimer stays on every frame.

### Step 2 — Write the story and source media

1. Pick a run id: `YYYY-MM-DD-finance-<topic>`. Copy the template: `cp workflows/finance-reel/story.json runs/finance-reel/<run-id>.json` and edit it (schema below).
2. Write the hook as the result first, then 4–6 scenes, then the poll. One idea per line; each line is one voice clip.
3. Find real footage for each beat (commands below). Label archival footage with a date `chip` when timing matters. Record each clip's source URL and rights status.
4. Add the music bed (`music`) and the `credits` line.
5. Write `runs/finance-reel/<run-id>/editorial.md` (template in Part 4): editorial cutoff (HK time), fact table with links, calculations, media credits and rights status.

**Finding footage**

```bash
# search YouTube (prints id | channel | seconds | title)
uvx --from "yt-dlp[default]@latest" yt-dlp --flat-playlist --print "%(id)s | %(channel)s | %(duration)s | %(title)s" "ytsearch8:<query>"
# download the whole video (partial downloads get HTTP 403)
uvx --from "yt-dlp[default]@latest" yt-dlp -f "bv*[height<=1080]+ba/b[height<=1080]" --merge-output-format mp4 -o "assets/footage/<topic>/%(id)s.%(ext)s" "https://www.youtube.com/watch?v=<id>"
# 1 fps contact sheet of 64 s starting at S, to choose `from` (tile k = second S+k)
ffmpeg -ss S -t 64 -i assets/footage/<topic>/<id>.mp4 -vf "fps=1,scale=160:-1,tile=8x8" sheet.png
```

Use `@latest` yt-dlp via uvx; older packaged builds (e.g. Homebrew) get HTTP 403. Keynote highlight reels cut to slides every 2–5 s: pick speaker-only runs from the 1 fps sheet. TV footage has burned-in lower thirds and captions that collide with our subtitles: crop them out with `zoom: 1.4, y: 0`, or shift `x`.

### Step 3 — Build and check

```bash
uv run --with numpy --with soundfile python workflows/finance-reel/build.py runs/finance-reel/<run-id>.json runs/finance-reel/<run-id>
```

1. Read the printed timeline. Total should be 50–60 s plus the 2.2 s end card. Cut lines if longer.
2. **Listen to `runs/finance-reel/<run-id>/assets/mix.wav` in full.** This is the step that decides whether viewers think "AI". Check:
   - pauses fall where a presenter would breathe (punctuation controls pauses: `，` short, `。` longer, `？！` longest);
   - company names, English words, tickers and prices. Spell tickers with spaces (`A N T`), write prices the way people say them (`一百一十一個半`, `九十七個一毫七`), and rewrite any word the voice mispronounces;
   - the read is spoken Cantonese, not written Chinese.
3. Edit only the bad lines and rebuild. Clips are cached by voice + rate + text, so only changed lines regenerate. Listen again in context. If you cannot listen (no audio access), transcribe the mix with a speech-to-text model as a rough check and **flag pronunciation as unverified** for human review.
4. Take stills and look at them: footage crop, card readability, subtitles not colliding with baked-in captions, end card.

```bash
npx -y hyperframes@0.9.84 snapshot runs/finance-reel/<run-id> --at 1.6,12,21.5,40
npx -y hyperframes@0.9.84 check runs/finance-reel/<run-id>     # optional: lint + runtime + layout gate
```

### Step 4 — Render and deliver

```bash
workflows/finance-reel/render.sh runs/finance-reel/<run-id>   # writes raw.mp4, final.mp4, contact.png
```

1. Confirm the ffprobe line: `h264`, `1080x1920`, `30/1`, `aac`, duration as expected. Look at `contact.png`.
2. Optional loudness check: `ffmpeg -i runs/finance-reel/<run-id>/final.mp4 -af ebur128 -f null - 2>&1 | tail -12` (target ≈ −14 LUFS).
3. Log the run (tokens if available, direct spend) in `docs/video-usage.md`, and what you learned in `workflows/finance-reel/log.md`.
4. Deliver `final.mp4` plus `editorial.md` for human review. For script-only or research-only requests, stop at that deliverable.

**Before anyone publishes:** clear footage rights (news-channel footage is copyrighted; a credit is not a licence; Hong Kong has only narrow fair dealing for news reporting), get human approval, refresh time-sensitive numbers, and set the platform AI-content label (YouTube "altered or synthetic content", Instagram `is_ai_generated=true`). Never auto-publish.

### Revisions

Start from the existing `runs/finance-reel/<run-id>/story.json`, edit, and rebuild into the same folder. Voice clips and footage crops are reused from the cache, so a revision is cheap.

---

## story.json schema

| Field | What |
|---|---|
| `voice`, `rate` | edge-tts voice and speed. Default `zh-HK-WanLungNeural`, `+10%`. |
| `brand` | `{mark, tag1, tag2}`: one-character logo, red tag, white tag. Shown top-left and on the end card. |
| `source`, `disclaimer` | Source chip (top-right) and end-card disclaimer. Keep the not-investment-advice line. |
| `hook.lines` | 2–3 on-screen lines. `style`: `gold`, `white` or `cyan`. `<r>…</r>` marks a keyword (red; gold on the cyan line). |
| `hook.say` | The spoken hook. |
| `hook.clip`, `scenes[].clip` | Real footage: `{src, from, x, y, zoom, credit}`. `src` is relative to the project root; `from` is seconds into the source. Trimmed and centre-cropped to 9:16. `x`/`y` = crop centre (0–1); `zoom` > 1 crops tighter. `credit` shows as `片段來源：…`. |
| `scenes[].chip` | Place/date tag on footage-only scenes, e.g. `紐約 · 納斯達克<em>11月19日</em>` (`<em>` is yellow). |
| `scenes[].card` | Optional animated card (types below). No card → footage shows clearly (dimmed 10%); with a card → footage dimmed 50% behind it. |
| `scenes[].lines` | Spoken lines. Each is one voice clip; subtitles are the same text split at punctuation. |
| `at` (inside cards) | Index of the scene line that reveals that row/chip/stamp. |
| `music` | `{src, gain, start}`. Looped if short, ducked under the voice. `gain` 0.09 ≈ 14 dB under the voice. |
| `credits` | Footage and music credits, printed small on the end card. Required for CC BY music. |

Card types:

- `ticker` — `{name, code, from, to, change, pct, chips:[{text, at}], dp?, unit?, color?}`. Number counts from `from` to `to`. `color` e.g. `#1FA34A` for up moves.
- `timeline` — `{header, rows:[{date, text, at, hl?}]}`. `hl: true` makes a row black.
- `drawdown` — `{title, high, high_label, now, path:[...], stamp, stamp_at, note}`. Line chart with a −20% band, stamp and % bracket. `path` must contain `high`. Use real closes; if illustrative, set `note: "走勢示意"`. Uses lines `stamp_at` and `stamp_at + 1`.
- `checklist` — `{header, rows:[{text, at}]}`. ✖ reason rows.
- `movers` — `{header, rows:[{name, pct, tag, at}]}`. % bars, red down, green up.
- `poll` — `{question, a:{emoji, label}, b:{emoji, label}, typing, cta, cta_at}`. VS tiles, typed comment and CTA. Use it as the last scene.

To add a card type, add a builder in `template.html` that returns `t => cardElement`.

The code-drawn background (falling candles, `HSI` watermark) only shows when a scene has no footage. Change the `'HSI'` text in `drawBg` if your reels are not about the Hang Seng.

### Example scene with footage (from a real run)

```json
{
  "chip": "紐約 · 納斯達克<em>11月19日</em>",
  "lines": ["開發Claude嘅Anthropic，上星期四喺納斯達克掛牌。", "代號係 A N T，集資規模創咗歷史紀錄。"],
  "clip": {"src": "assets/footage/anthropic/nasdaq-opening.mp4", "from": 897.6, "x": 0.49, "credit": "Nasdaq"}
},
{
  "card": {"type": "timeline", "header": "掛牌首日 · 美元",
           "rows": [{"date": "招股價", "text": "83.00", "at": 0}, {"date": "首口價", "text": "111.50", "at": 1}, {"date": "收市價", "text": "97.17", "at": 2, "hl": true}]},
  "lines": ["招股價係八十三美元。", "第一口成交價，去到一百一十一個半。", "首日收市，回落到九十七個一毫七。"],
  "clip": {"src": "assets/footage/anthropic/9xVJSgy2qo0.mp4", "from": 40, "x": 0.5, "credit": "Bloomberg"}
}
```

Top-level additions for a real run:

```json
"credits": "片段：Nasdaq、Bloomberg、AFP、AP ｜ 音樂：Hiding Your Reality · Kevin MacLeod (incompetech.com) · CC BY 4.0",
"music": {"src": "assets/music/Hiding_Your_Reality.mp3", "gain": 0.09, "start": 0}
```

---

## Part 3 — Source files

### `workflows/finance-reel/build.py`

```python
"""Finance reel: story.json -> Cantonese voice (edge-tts) -> timeline + mix -> index.html for HyperFrames.

Usage (repo root, outside the sandbox because edge-tts needs network and uv's cache):
  uv run --with numpy --with soundfile python workflows/finance-reel/build.py workflows/finance-reel/story.json runs/finance-reel/<run-id>
Then: workflows/finance-reel/render.sh runs/finance-reel/<run-id>
Voice clips are cached by voice+rate+text, so editing one line only regenerates that line.
"""
import hashlib, json, re, shutil, subprocess, sys, time
from pathlib import Path
import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SR = 48000
GAP, GAP_Q, SCENE_GAP = 0.18, 0.32, 0.35   # silence after a line, after ？！, extra between scenes
HOOK_AT, TAIL, END_CARD = 0.45, 0.6, 2.2    # hook voice start, hold after last line, silent end card
FONT = ROOT / 'tools/fonts/NotoSansHK.ttf'
FONT_URL = 'https://github.com/google/fonts/raw/main/ofl/notosanshk/NotoSansHK%5Bwght%5D.ttf'
GSAP = ROOT / 'tools/vendor/gsap.min.js'
GSAP_URL = 'https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js'


def tts(text, voice, rate, cache):
    """One edge-tts clip -> mono float32 at SR, leading/trailing silence trimmed."""
    key = hashlib.sha1(f'{voice}|{rate}|{text}'.encode()).hexdigest()[:12]
    wav = cache / f'{key}.wav'
    if not wav.exists():
        mp3 = cache / f'{key}.mp3'
        for attempt in range(4):  # the free edge endpoint drops requests now and then
            r = subprocess.run(['uvx', 'edge-tts', '--voice', voice, f'--rate={rate}', '--text', text, '--write-media', str(mp3)],
                               capture_output=True, text=True)
            if r.returncode == 0: break
            time.sleep(2 + 3 * attempt)
        else:
            sys.exit(f'edge-tts failed for {text!r}: {r.stderr[-400:]}')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(mp3), '-ac', '1', '-ar', str(SR), str(wav)], check=True)
    a, _ = sf.read(wav, dtype='float32')
    on = np.flatnonzero(np.abs(a) > 0.01)
    return a[max(0, on[0] - int(.025 * SR)): on[-1] + int(.05 * SR)] if len(on) else a


def chunks(text, dur, start):
    """Split a spoken line into subtitle groups at punctuation; time them by character count."""
    parts = [p for p in re.split(r'(?<=[，。！？、])', text) if p.strip()]
    merged = []
    for p in parts:   # glue tiny fragments (<5 chars) onto the previous group
        if merged and len(re.sub(r'[，。！？、]', '', p)) < 5:
            merged[-1] += p
        else:
            merged.append(p)
    weights = [len(re.sub(r'[，。！？、\s]', '', p)) or 1 for p in merged]
    out, t = [], start
    for p, w in zip(merged, weights):
        d = dur * w / sum(weights)
        out.append(dict(text=re.sub(r'[，。、]', '', p).strip(), start=round(t, 3), end=round(t + d, 3)))
        t += d
    return out


# ---------------------------------------------------------------- synth sound (no assets needed)
def env(n, a=0.005, decay=6.0):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-decay * t)


def sfx_hit():      # intro impact: low sine drop + noise burst
    n = int(1.2 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(1)
    return .7 * env(n, decay=4) * np.sin(2 * np.pi * (90 * t - 25 * t * t)) + .25 * env(n, decay=18) * rng.standard_normal(n)


def sfx_whoosh():   # card entry: filtered noise swell
    n = int(.45 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(2)
    x = np.convolve(rng.standard_normal(n), np.ones(24) / 24, 'same')
    return .5 * x * np.sin(np.pi * t / t[-1]) ** 2


def sfx_pop(f=720):  # row / chip reveal
    n = int(.14 * SR); t = np.arange(n) / SR
    return .32 * env(n, a=.002, decay=30) * np.sin(2 * np.pi * f * t * (1 + 2 * np.exp(-40 * t)))


def sfx_stamp():    # stamp slam
    n = int(.6 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(3)
    return .8 * env(n, a=.001, decay=10) * np.sin(2 * np.pi * 60 * t) + .35 * env(n, a=.001, decay=35) * rng.standard_normal(n)


def load_audio(path):
    """Any audio file -> mono float32 at SR."""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)


def cut_clip(clip, dur, out):
    """Trim + centre-crop a 16:9 source to a muted 1080x1920 30 fps clip. Cached by its params."""
    key = hashlib.sha1(json.dumps([clip, round(dur, 2)], sort_keys=True).encode()).hexdigest()[:10]
    dst = out / 'assets/clips' / f'{key}.mp4'
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        x, y, z = clip.get('x', .5), clip.get('y', .5), clip.get('zoom', 1)   # crop centre 0..1; zoom >1 crops tighter (cut a TV lower-third with y=0)
        vf = f"crop=ih/{z}*9/16:ih/{z}:(iw-ih/{z}*9/16)*{x}:(ih-ih/{z})*{y},scale=1080:1920:flags=lanczos,fps=30"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(clip['from']), '-t', f'{dur + .1:.2f}', '-i', str(ROOT / clip['src']),
                        '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', str(dst)], check=True)
    return dst.relative_to(out).as_posix()


def smooth(x, sec):
    k = max(1, int(sec * SR)); return np.convolve(x, np.ones(k) / k, mode='same')


def main():
    story_path, out = Path(sys.argv[1]), Path(sys.argv[2])
    story = json.loads(story_path.read_text())
    out.mkdir(parents=True, exist_ok=True)
    (out / 'voice').mkdir(exist_ok=True)
    shutil.copy(story_path, out / 'story.json')
    voice, rate = story['voice'], story['rate']

    # 1. voice + timeline
    clips, t = [], HOOK_AT
    a = tts(story['hook']['say'], voice, rate, out / 'voice')
    clips.append((t, a)); hook_end = t + len(a) / SR
    t = hook_end + GAP_Q
    scenes = []
    for sc in story['scenes']:
        t += SCENE_GAP
        s0, lines = t, []
        for text in sc['lines']:
            a = tts(text, voice, rate, out / 'voice')
            d = len(a) / SR
            lines.append(dict(text=text, start=round(t, 3), end=round(t + d, 3), subs=chunks(text, d, t)))
            clips.append((t, a))
            t += d + (GAP_Q if text.rstrip()[-1] in '？！' else GAP)
        scenes.append(dict(card=sc.get('card'), clip=sc.get('clip'), chip=sc.get('chip'), start=round(s0 - SCENE_GAP * .6, 3), lines=lines))
    for i, sc in enumerate(scenes):
        sc['end'] = scenes[i + 1]['start'] if i + 1 < len(scenes) else round(t + TAIL, 3)
    end_at = scenes[-1]['end']
    total = round(end_at + END_CARD, 2)

    # 2. audio mix: voice, ducked music, sfx on visual events
    n = int(total * SR)
    vo = np.zeros(n, np.float32)
    for s, a in clips:
        i = int(s * SR); vo[i:i + len(a)] += a[:n - i]
    vo *= .9 / max(1e-6, np.abs(vo).max())
    act = smooth((smooth(np.abs(vo), .05) > .02).astype(float), .15)
    tt = np.arange(n) / SR
    gain = (1 - .65 * act) * np.clip(tt / .5, 0, 1) * np.clip((end_at + 1.0 - tt) / 1.0, 0, 1)
    mix = vo.copy()
    if story.get('music'):   # real track, looped if short, ducked under the voice
        m = story['music']
        bed = load_audio(ROOT / m['src'])[int(m.get('start', 0) * SR):]
        bed = np.tile(bed, n // len(bed) + 1)[:n]
        bed *= m.get('gain', .12) / max(1e-6, np.sqrt(np.mean(bed ** 2)) / .1)   # gain relative to ~-20 dBFS RMS
        mix += bed * gain

    def put(x, at):
        i = int(at * SR); e = min(n, i + len(x)); mix[i:e] += x[:e - i]
    put(sfx_hit(), HOOK_AT - .05)
    for sc in scenes:
        put(sfx_whoosh(), sc['start'])
        c = sc['card'] or {}
        for item in c.get('chips', []) + c.get('rows', []):
            put(sfx_pop(), sc['lines'][item['at']]['start'])
        if 'stamp_at' in c: put(sfx_stamp(), sc['lines'][c['stamp_at']]['start'])
        if 'cta_at' in c: put(sfx_pop(900), sc['lines'][c['cta_at']]['start'])
    put(sfx_pop(520), end_at)
    mix *= .95 / np.abs(mix).max()
    (out / 'assets/fonts').mkdir(parents=True, exist_ok=True)
    (out / 'assets/vendor').mkdir(parents=True, exist_ok=True)
    sf.write(out / 'assets/mix.wav', mix, SR, subtype='PCM_16')

    # 3. assets + html
    if not FONT.exists():
        FONT.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(['curl', '-sL', '-o', str(FONT), FONT_URL], check=True)
    shutil.copy(FONT, out / 'assets/fonts/NotoSansHK.ttf')
    if not GSAP.exists():
        GSAP.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(['curl', '-sL', '-o', str(GSAP), GSAP_URL], check=True)
    shutil.copy(GSAP, out / 'assets/vendor/gsap.min.js')
    # footage: hook clip runs 0 -> first scene; each scene clip runs its scene
    vids = []
    if story['hook'].get('clip'): vids.append((0, scenes[0]['start'], story['hook']['clip']))
    vids += [(sc['start'], sc['end'], sc['clip']) for sc in scenes if sc.get('clip')]
    tags = []
    for i, (s0, s1, clip) in enumerate(vids):
        src = cut_clip(clip, s1 - s0, out)
        tags.append(f'<video id="v{i}" class="clip fv" src="{src}" muted playsinline data-start="{s0}" data-duration="{round(s1 - s0, 3)}" data-track-index="1"></video>')
        clip['start'], clip['end'] = s0, round(s1, 3)
    tl = dict(total=total, hook=dict(lines=story['hook']['lines'], start=HOOK_AT, end=round(hook_end + .25, 3), clip=story['hook'].get('clip')),
              scenes=scenes, end_at=end_at, brand=story['brand'], source=story['source'], disclaimer=story['disclaimer'], credits=story.get('credits', ''))
    (out / 'timeline.json').write_text(json.dumps(tl, indent=1, ensure_ascii=False))
    html = (HERE / 'template.html').read_text().replace('__TIMELINE__', json.dumps(tl, ensure_ascii=False)).replace('__TOTAL__', f'{total}').replace('<!--VIDEOS-->', '\n'.join(tags))
    (out / 'index.html').write_text(html)
    chars = sum(len(re.sub(r'[，。！？、\s]', '', L['text'])) for sc in scenes for L in sc['lines'])
    print(f'total {total}s, {chars} chars voiced, {chars / (end_at - HOOK_AT):.2f} chars/s')
    print(f"{HOOK_AT:6.2f} HOOK {story['hook']['say']}")
    for sc in scenes:
        print(f"{sc['start']:6.2f} [{(sc['card'] or {}).get('type', 'footage')}]")
        for L in sc['lines']:
            print(f"{L['start']:9.2f} {L['text']}")


if __name__ == '__main__':
    main()
```

### `workflows/finance-reel/render.sh`

```bash
#!/bin/bash
# Render + verify a built run folder. Chromium needs to run outside the Claude sandbox.
# Usage: workflows/finance-reel/render.sh runs/finance-reel/<run-id>
set -euo pipefail
cd "$1"
HF="${HF:-npx -y hyperframes@0.9.84}"   # override with a local binary path if you like
$HF render . -o raw.mp4 --fps 30 -q high > render.log 2>&1
# loudness to -14 LUFS, enforce the delivery format
ffmpeg -v error -y -i raw.mp4 -vf scale=1080:1920:flags=lanczos -c:v libx264 -crf 18 -pix_fmt yuv420p -r 30 \
  -af "loudnorm=I=-14:TP=-1.5" -c:a aac -b:a 192k -ar 48000 final.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate:format=duration -of compact final.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4)
ffmpeg -v error -y -i final.mp4 -vf "fps=12/$D,scale=270:480,tile=6x2:padding=4:color=0x676767" -frames:v 1 contact.png
echo "ok: $1/final.mp4"
```

### `workflows/finance-reel/template.html`

```html
<!doctype html>
<html lang="zh-HK"><head><meta charset="utf-8"><title>finance reel</title>
<style>
@font-face{font-family:'NotoHK';font-weight:100 900;src:url(assets/fonts/NotoSansHK.ttf) format('truetype')}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0b111c}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:NotoHK,sans-serif;color:#181818}
#bg{position:absolute;inset:0;width:1080px;height:1920px}
.fv{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
#dim{position:absolute;inset:0;background:#000;opacity:0}
#shade{position:absolute;inset:0;background:linear-gradient(#000a 0,#0000 340px,#0000 1300px,#000c 1920px)}
#place{position:absolute;left:45px;top:300px;padding:8px 20px;background:#111d;color:#fff;font-size:40px;font-weight:900;border-left:10px solid #E82828;opacity:0}
#place em{font-style:normal;color:#F8C828;margin-left:14px}
/* brand chrome */
#logo{position:absolute;left:42px;top:40px;width:150px;height:150px;border-radius:50%;background:#111;border:4px solid #fff;display:flex;align-items:center;justify-content:center}
#logo b{font-size:84px;font-weight:900;color:#fff;line-height:1}
#logo i{position:absolute;right:26px;top:30px;width:26px;height:26px;border-radius:50%;background:#E82828}
#tag{position:absolute;left:45px;top:205px;display:flex;height:70px;font-size:44px;font-weight:900;line-height:70px}
#tag span{padding:0 18px}#tag .a{background:#E82828;color:#fff}#tag .b{background:#fff;color:#E82828}
#src{position:absolute;right:40px;top:48px;padding:10px 22px;background:rgba(70,72,88,.78);color:#fff;font-size:30px;font-weight:700;border-radius:4px;text-align:right;line-height:1.35}
#src small{display:block;font-size:22px;font-weight:500;opacity:.85}
/* hook */
#hook{position:absolute;left:0;right:0;top:1120px;text-align:center}
.hl{display:block;font-weight:900;line-height:1.18;paint-order:stroke fill;-webkit-text-stroke:12px #000;filter:drop-shadow(0 8px 6px rgba(0,0,0,.55));opacity:0}
.hl.gold{font-size:112px;color:#F8C828}
.hl.white{font-size:100px;color:#F8F8F8}
.hl.cyan{font-size:84px;color:#98E8F8}
.hl r{color:#FF3B3B}.hl.cyan r{color:#F8C828}
/* subtitles */
#sub{position:absolute;left:60px;right:60px;top:1540px;text-align:center;font-size:56px;font-weight:900;color:#F8F8F8;paint-order:stroke fill;-webkit-text-stroke:10px #000;line-height:1.25}
/* cards */
.card{position:absolute;left:60px;top:360px;width:960px;background:#F8F8F8;box-shadow:16px 16px 0 #E82828;border-radius:6px;padding:40px 44px;opacity:0}
.chip{display:inline-block;background:#E82828;color:#fff;font-size:54px;font-weight:900;padding:6px 22px;border-radius:4px}
.ychip{display:inline-block;background:#F8C828;color:#111;font-size:48px;font-weight:900;padding:6px 18px;border-radius:4px;margin:0 14px 14px 0;opacity:0}
.tk-name{font-size:58px;font-weight:900}.tk-name small{font-size:34px;color:#777;margin-left:14px}
.tk-num{white-space:nowrap;font-size:210px;font-weight:900;line-height:1.05;letter-spacing:-4px;color:#111;font-variant-numeric:tabular-nums}
.tk-chg{font-size:84px;font-weight:900;color:#E82828;margin:6px 0 30px}
.tk-num small{font-size:72px;letter-spacing:0;margin-left:10px}
.tl-row{display:flex;gap:28px;align-items:baseline;margin-top:26px;padding:24px 28px;background:#fff;border:3px solid #e6e6e6;border-radius:6px;opacity:0}
.tl-row .d{flex:none;width:200px;font-size:44px;font-weight:900;color:#888}
.tl-row .x{font-size:56px;font-weight:900}
.tl-row.hl{background:#181818;border-color:#181818}.tl-row.hl .x{color:#fff}.tl-row.hl .d{color:#F8C828}
.dd-title{font-size:50px;font-weight:900;margin-bottom:16px}
.dd svg{display:block}
.stamp{position:absolute;right:40px;top:150px;background:#E82828;color:#fff;font-size:92px;font-weight:900;padding:8px 30px;border:7px solid #fff;outline:5px solid #E82828;opacity:0}
.note{position:absolute;right:44px;top:46px;font-size:26px;color:#888;border:2px solid #aaa;padding:2px 10px}
.row{display:flex;align-items:center;gap:26px;margin-top:34px;padding:30px 28px;background:#fff;border:3px solid #e6e6e6;border-radius:6px;font-size:60px;font-weight:900;opacity:0}
.row .x{flex:none;width:72px;height:72px;border-radius:50%;background:#E82828;color:#fff;font-size:50px;display:flex;align-items:center;justify-content:center}
.mv{display:grid;grid-template-columns:250px 1fr 220px;align-items:center;gap:20px;margin-top:34px;opacity:0}
.mv .nm{font-size:58px;font-weight:900;white-space:nowrap}
.mv .bar{height:80px;border-radius:4px;transform-origin:left center}
.mv .pc{font-size:68px;font-weight:900;text-align:right;font-variant-numeric:tabular-nums}
.mv .tg{grid-column:2/4;font-size:40px;font-weight:700;color:#555;margin-top:-10px}
.pq{font-size:64px;font-weight:900;text-align:center;margin-bottom:34px}
.vs{display:flex;align-items:center;justify-content:space-between}
.opt{width:370px;height:330px;border-radius:14px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;font-size:56px;font-weight:900;opacity:0}
.opt .em{font-size:120px;line-height:1}
.opt.a{border:8px solid #2F6FE8}.opt.b{border:8px solid #F8C828}
.vsx{font-size:96px;font-weight:900;color:#E8A808;-webkit-text-stroke:3px #111;opacity:0}
.inp{margin-top:40px;height:96px;border-radius:48px;background:#fff;border:3px solid #ddd;display:flex;align-items:center;padding:0 16px 0 34px;gap:20px;font-size:44px;font-weight:700;color:#444;opacity:0}
.inp .send{margin-left:auto;width:70px;height:70px;border-radius:50%;background:#2F6FE8}
.cta{margin-top:30px;text-align:center;font-size:58px;font-weight:900;color:#E82828;opacity:0}
/* end card */
#end{position:absolute;inset:0;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;opacity:0}
#end .big{width:300px;height:300px;border-radius:50%;background:#111;display:flex;align-items:center;justify-content:center;position:relative}
#end .big b{font-size:170px;font-weight:900;color:#fff}
#end .big i{position:absolute;right:50px;top:58px;width:52px;height:52px;border-radius:50%;background:#E82828}
#end .nm{font-size:64px;font-weight:900;letter-spacing:8px}
#end .dis{font-size:32px;color:#666}
#end .cr{position:absolute;bottom:70px;left:60px;right:60px;text-align:center;font-size:24px;color:#999;line-height:1.5}
#flash{position:absolute;inset:0;background:#fff;pointer-events:none}
</style>
<script src="assets/vendor/gsap.min.js"></script>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__TOTAL__" data-fps="30" data-width="1080" data-height="1920">
<canvas id="bg" width="1080" height="1920"></canvas>
<!--VIDEOS-->
<div id="dim"></div><div id="shade"></div><div id="place"></div>
<div id="cards" data-layout-allow-overlap></div>
<div id="logo"><b></b><i></i></div>
<div id="tag"><span class="a"></span><span class="b"></span></div>
<div id="src"></div>
<div id="hook"></div>
<div id="sub"></div>
<div id="end"><div class="big"><b></b><i></i></div><div class="nm"></div><div class="dis"></div><div class="cr"></div></div>
<div id="flash"></div>
<audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="__TOTAL__" data-track-index="30" data-volume="1"></audio>
<script>
const TL = __TIMELINE__;
const $ = s => document.querySelector(s);
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
const ease = x => 1 - Math.pow(1 - clamp(x, 0, 1), 3);
const back = x => { x = clamp(x, 0, 1); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const fmt = (v, dp = 0) => v.toLocaleString('en-US', { minimumFractionDigits: dp, maximumFractionDigits: dp });

// ---------------------------------------------------------------- chrome
const B = TL.brand;
$('#logo b').textContent = B.mark; $('#end .big b').textContent = B.mark;
$('#tag .a').textContent = B.tag1; $('#tag .b').textContent = B.tag2;
$('#end .nm').textContent = B.tag1 + ' · ' + B.tag2; $('#end .dis').textContent = TL.disclaimer; $('#end .cr').textContent = TL.credits;
const srcHtml = s => `${s}<small>不構成投資建議</small>`;
const vids = [...document.querySelectorAll('.fv')];
const hookEls = TL.hook.lines.map(L => { const s = document.createElement('span'); s.className = 'hl ' + L.style; s.innerHTML = L.text; $('#hook').appendChild(s); return s; });

// ---------------------------------------------------------------- cards
const cardsEl = $('#cards');
const at = (sc, k) => sc.lines[k].start;   // time of the k-th spoken line in a scene
function el(cls, html, parent) { const d = document.createElement('div'); d.className = cls; d.innerHTML = html || ''; (parent || cardsEl).appendChild(d); return d; }

const builders = {
  ticker(sc, c) {
    const card = el('card');
    card.innerHTML = `<div class="tk-name">${c.name}<small>${c.code}</small></div><div class="tk-num"><span>${fmt(c.from, c.dp)}</span><small>${c.unit || ''}</small></div><div class="tk-chg" style="color:${c.color || '#E82828'}">${c.change}　${c.pct}</div><div class="chips"></div>`;
    const num = card.querySelector('.tk-num span');
    const chips = c.chips.map(ch => el('ychip', ch.text, card.querySelector('.chips')));
    return t => {
      const p = ease((t - sc.start - .3) / 1.4);
      num.textContent = fmt(c.from + (c.to - c.from) * p, c.dp);
      num.style.color = p > .02 ? (c.color || '#E82828') : '#111';
      c.chips.forEach((ch, i) => pop(chips[i], t - at(sc, ch.at)));
      return card;
    };
  },
  drawdown(sc, c) {
    const card = el('card dd');
    const W = 872, H = 640, pad = 30;
    const lo = c.now * .96, hi = c.high * 1.02;
    const y = v => pad + (hi - v) / (hi - lo) * (H - 2 * pad);
    const x = i => 20 + i / (c.path.length - 1) * (W - 120);
    const pts = c.path.map((v, i) => `${x(i).toFixed(1)},${y(v).toFixed(1)}`).join(' ');
    const bear = c.high * .8, last = c.path.length - 1, hiIdx = c.path.indexOf(c.high);
    const drop = ((c.high - c.now) / c.high * 100).toFixed(1);
    card.innerHTML = `<div class="dd-title">${c.title}</div>
      <svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
        <line x1="0" x2="${W}" y1="${y(c.high)}" y2="${y(c.high)}" stroke="#999" stroke-width="3" stroke-dasharray="12 10"/>
        <text x="${x(hiIdx) + 16}" y="${y(c.high) - 14}" font-size="34" font-weight="900" fill="#555">${c.high_label} ${fmt(c.high, c.dp)}</text>
        <g class="bearline" opacity="0"><rect x="0" y="${y(bear)}" width="${W}" height="${H - y(bear)}" fill="#E82828" opacity=".1"/>
          <line x1="0" x2="${W}" y1="${y(bear)}" y2="${y(bear)}" stroke="#E82828" stroke-width="4" stroke-dasharray="14 10"/>
          <text x="10" y="${y(bear) + 44}" font-size="34" font-weight="900" fill="#E82828">-20% 熊市線</text></g>
        <polyline class="ln" points="${pts}" fill="none" stroke="#111" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>
        <circle class="dot" cx="${x(last)}" cy="${y(c.now)}" r="16" fill="#E82828" opacity="0"/>
        <g class="brk" opacity="0"><line x1="${W - 40}" x2="${W - 40}" y1="${y(c.high)}" y2="${y(c.now)}" stroke="#E82828" stroke-width="6"/>
          <text x="${W - 60}" y="${(y(c.high) + y(c.now)) / 2}" font-size="58" font-weight="900" fill="#E82828" text-anchor="end">-${drop}%</text></g>
        <text class="nowt" x="${x(last) - 34}" y="${y(c.now) + 14}" font-size="44" font-weight="900" fill="#E82828" text-anchor="end" opacity="0">${fmt(c.now, c.dp)}</text>
      </svg><div class="stamp">${c.stamp}</div><div class="note">${c.note}</div>`;
    const ln = card.querySelector('.ln'), len = ln.getTotalLength();
    ln.style.strokeDasharray = len;
    const q = s => card.querySelector(s), stamp = q('.stamp');
    return t => {
      const t0 = sc.start + .3;
      ln.style.strokeDashoffset = len * (1 - ease((t - t0) / 2.2));
      const done = t - t0 - 2.2;
      q('.dot').setAttribute('opacity', done > 0 ? 1 : 0);
      q('.dot').setAttribute('r', 16 + 5 * Math.sin(Math.max(0, done) * 6));
      q('.nowt').setAttribute('opacity', clamp(done / .3, 0, 1));
      q('.bearline').setAttribute('opacity', clamp((t - at(sc, c.stamp_at)) / .3, 0, 1));
      q('.brk').setAttribute('opacity', clamp((t - at(sc, c.stamp_at + 1)) / .3, 0, 1));
      const s = t - at(sc, c.stamp_at) - .5;
      stamp.style.opacity = s > 0 ? 1 : 0;
      stamp.style.transform = `rotate(-6deg) scale(${s > 0 ? 1 + 1.2 * (1 - ease(s / .18)) : 1})`;
      return card;
    };
  },
  timeline(sc, c) {
    const card = el('card');
    card.innerHTML = `<div class="chip">${c.header}</div>`;
    const rows = c.rows.map(r => el('tl-row' + (r.hl ? ' hl' : ''), `<div class="d">${r.date || ''}</div><div class="x">${r.text}</div>`, card));
    return t => { c.rows.forEach((r, i) => slide(rows[i], t - at(sc, r.at))); return card; };
  },
  checklist(sc, c) {
    const card = el('card');
    card.innerHTML = `<div class="chip">${c.header}</div>`;
    const rows = c.rows.map(r => el('row', `<div class="x">✖</div><div>${r.text}</div>`, card));
    return t => { c.rows.forEach((r, i) => slide(rows[i], t - at(sc, r.at))); return card; };
  },
  movers(sc, c) {
    const card = el('card');
    card.innerHTML = `<div class="chip">${c.header}</div>`;
    const max = Math.max(...c.rows.map(r => Math.abs(r.pct)));
    const rows = c.rows.map(r => {
      const col = r.pct < 0 ? '#E82828' : '#1FA34A';
      const d = el('mv', `<div class="nm">${r.name}</div><div class="bar" style="background:${col}"></div><div class="pc" style="color:${col}">${r.pct > 0 ? '+' : ''}${r.pct.toFixed(1)}%</div><div class="tg">${r.tag}</div>`, card);
      d.style.gridTemplateRows = 'auto auto';
      return { d, bar: d.querySelector('.bar'), w: Math.abs(r.pct) / max };
    });
    return t => {
      c.rows.forEach((r, i) => {
        const dt = t - at(sc, r.at);
        rows[i].d.style.opacity = dt > 0 ? 1 : 0;
        rows[i].bar.style.transform = `scaleX(${rows[i].w * ease(dt / .6)})`;
      });
      return card;
    };
  },
  poll(sc, c) {
    const card = el('card');
    card.innerHTML = `<div class="pq">${c.question}</div><div class="vs">
      <div class="opt a"><div class="em">${c.a.emoji}</div>${c.a.label}</div><div class="vsx">VS</div>
      <div class="opt b"><div class="em">${c.b.emoji}</div>${c.b.label}</div></div>
      <div class="inp"><span class="ty"></span><span class="cur">|</span><div class="send"></div></div><div class="cta">${c.cta}</div>`;
    const q = s => card.querySelector(s);
    return t => {
      const t0 = sc.start + .2;
      pop(q('.opt.a'), t - t0 - .2); pop(q('.vsx'), t - t0 - .45); pop(q('.opt.b'), t - t0 - .7);
      const ti = t - at(sc, c.cta_at) + .9;
      q('.inp').style.opacity = ti > 0 ? 1 : 0;
      q('.ty').textContent = c.typing.slice(0, clamp(Math.floor(ti / .12), 0, c.typing.length));
      q('.cur').style.opacity = Math.floor(t * 3) % 2;
      pop(q('.cta'), t - at(sc, c.cta_at));
      return card;
    };
  }
};
function pop(e, dt) { e.style.opacity = dt > 0 ? 1 : 0; e.style.transform = `scale(${dt > 0 ? back(dt / .3) : .6})`; }
function slide(e, dt) { e.style.opacity = clamp(dt / .25, 0, 1) * (dt > 0 ? 1 : 0); e.style.transform = `translateX(${(1 - ease(dt / .3)) * 60}px)`; }
const scenes = TL.scenes.map(sc => ({ sc, draw: sc.card ? builders[sc.card.type](sc, sc.card) : null }));

// ---------------------------------------------------------------- background: falling candles on a dark grid
const bg = $('#bg'), g = bg.getContext('2d');
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const candles = []; { let v = 0; for (let i = 0; i < 90; i++) { const o = v, c = v + (rnd() - .6) * 70; candles.push([o, c, Math.max(o, c) + rnd() * 26, Math.min(o, c) - rnd() * 26]); v = c; } }
function drawBg(t, dim) {
  const grd = g.createLinearGradient(0, 0, 0, 1920);
  grd.addColorStop(0, '#16233a'); grd.addColorStop(1, '#070b13');
  g.fillStyle = grd; g.fillRect(0, 0, 1080, 1920);
  g.strokeStyle = 'rgba(120,160,220,.08)'; g.lineWidth = 2;
  const off = (t * 30) % 90;
  for (let x = -off; x < 1080; x += 90) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 1920); g.stroke(); }
  for (let y = 0; y < 1920; y += 90) { g.beginPath(); g.moveTo(0, y); g.lineTo(1080, y); g.stroke(); }
  // candles march left while the whole chart sinks: the market falling under the cards
  const step = 48, sx = 1080 - t * 70;
  // keep the visible candles centred on y≈1250 so the falling chart never leaves the frame
  const vis = candles.filter((_, i) => { const x = sx + i * step - 1100; return x > -40 && x < 1120; });
  const mid = vis.length ? vis.reduce((a, c) => a + (c[0] + c[1]) / 2, 0) / vis.length : 0;
  const base = 1250 + mid;
  g.globalAlpha = .85 - .4 * dim;
  candles.forEach(([o, c, h, l], i) => {
    const x = sx + i * step - 1100; if (x < -40 || x > 1120) return;
    g.fillStyle = g.strokeStyle = c < o ? '#E83838' : '#20B060';
    g.lineWidth = 4; g.beginPath(); g.moveTo(x + 16, base - h); g.lineTo(x + 16, base - l); g.stroke();
    g.fillRect(x, base - Math.max(o, c), 32, Math.max(6, Math.abs(o - c)));
  });
  g.globalAlpha = 1;
  g.fillStyle = 'rgba(232,40,40,.07)'; g.font = '900 300px NotoHK'; g.textAlign = 'center';
  g.fillText('HSI', 540, 1420 + Math.sin(t * .5) * 10);
}

// ---------------------------------------------------------------- frame
function renderAt(t) {
  let cur = null;
  for (const s of scenes) if (t >= s.sc.start && t < s.sc.end) cur = s;
  drawBg(t, cur ? 1 : 0);
  // footage: slow push-in per clip; dim it while a card is up; credit + place chip follow the live clip
  vids.forEach(v => { const s = +v.dataset.start, d = +v.dataset.duration; v.style.transform = `scale(${1.02 + .08 * clamp((t - s) / d, 0, 1)})`; });
  const clip = cur ? cur.sc.clip : (t < TL.scenes[0].start ? TL.hook.clip : null);
  const chip = cur ? cur.sc.chip : (clip && clip.chip);
  $('#dim').style.opacity = cur && cur.sc.card ? .5 : .1;
  $('#src').innerHTML = srcHtml(clip && !(cur && cur.sc.card) ? '片段來源：' + clip.credit : TL.source);
  $('#place').innerHTML = chip || ''; $('#place').style.opacity = chip && !(cur && cur.sc.card) ? 1 : 0;
  $('#flash').style.opacity = 1 - clamp(t / .45, 0, 1);
  // hook: lines pop in staggered, then leave
  const H = TL.hook;
  hookEls.forEach((e, i) => {
    const dt = t - H.start - i * .18;
    const vis = dt > 0 && t < H.end;
    e.style.opacity = vis ? 1 : 0;
    e.style.transform = `scale(${vis ? back(dt / .3) : 1})`;
  });
  // cards: enter with a pop, grey out in the last .35 s, hard cut
  for (const s of scenes) {
    if (!s.draw) continue;
    const card = s.draw(t);
    if (s !== cur) { card.style.opacity = 0; continue; }
    const dt = t - s.sc.start, left = s.sc.end - t;
    card.style.opacity = left < .35 ? .45 : 1;
    card.style.transform = `translateY(${(1 - ease(dt / .35)) * 120}px) scale(${.92 + .08 * ease(dt / .35)})`;
  }
  // subtitles
  let txt = '';
  if (cur) for (const L of cur.sc.lines) for (const c of L.subs) if (t >= c.start && t < c.end + .12) txt = c.text;
  $('#sub').textContent = txt;
  // end card
  const e = t - TL.end_at;
  $('#end').style.opacity = e > 0 ? 1 : 0;
  $('#end .big').style.transform = `scale(${e > 0 ? back(e / .4) : 1})`;
}
const tl = gsap.timeline({ paused: true, onUpdate: () => renderAt(tl.time()) });
tl.to({}, { duration: TL.total });
window.__timelines = { main: tl };
window.addEventListener('hf-seek', ev => renderAt(ev.detail.time));
document.fonts.ready.then(() => renderAt(0));
renderAt(0);
</script>
</div>
</body></html>
```

### `workflows/finance-reel/story.json`

```json
{
  "voice": "zh-HK-WanLungNeural",
  "rate": "+10%",
  "brand": {"mark": "財", "tag1": "財動", "tag2": "港股快訊"},
  "source": "資料來源：AASTOCKS、觀點網",
  "disclaimer": "以上內容只供參考，不構成投資建議",
  "hook": {
    "lines": [
      {"text": "恒指一年半新低", "style": "gold"},
      {"text": "跌<r>430</r>點 收報<r>22410</r>", "style": "white"},
      {"text": "正式步入<r>技術熊市</r>！", "style": "cyan"}
    ],
    "say": "恒指再跌430點，正式步入技術熊市！"
  },
  "scenes": [
    {
      "card": {"type": "ticker", "name": "恒生指數", "code": "HSI", "from": 22840, "to": 22410,
               "change": "▼ 430", "pct": "-1.89%",
               "chips": [{"text": "連跌第4日", "at": 1}, {"text": "一年半新低", "at": 1}, {"text": "全周累跌 5.2%", "at": 2}]},
      "lines": ["恒指收報22410點，跌1.89%。", "連跌第四日，創一年半新低。", "成個星期累跌咗5.2%。"]
    },
    {
      "card": {"type": "drawdown", "title": "恒指 由高位累跌", "high": 28056, "high_label": "1月高位", "now": 22410,
               "path": [26800, 28056, 27200, 26500, 25300, 25900, 25100, 24600, 24900, 23800, 23636, 22410],
               "stamp": "技術熊市", "stamp_at": 1, "note": "走勢示意"},
      "lines": ["咩叫技術熊市？", "就係由高位跌超過兩成。", "恒指一月高位28056點，而家已經跌咗兩成。"]
    },
    {
      "card": {"type": "checklist", "header": "點解跌？",
               "rows": [{"text": "美股急挫 道指跌1101點", "at": 1}, {"text": "憂慮AI公司估值過高", "at": 2}, {"text": "美國加息預期升溫", "at": 3}]},
      "lines": ["點解跌得咁勁？", "隔晚美股急挫，道指跌咗1101點。", "市場擔心AI公司估值過高。", "加上美國加息預期升溫。"]
    },
    {
      "card": {"type": "movers", "header": "今日焦點股",
               "rows": [{"name": "網易", "pct": -17.6, "tag": "業績遜預期", "at": 1},
                        {"name": "快手", "pct": -11.3, "tag": "上市新低", "at": 2},
                        {"name": "阿里巴巴", "pct": 3.5, "tag": "逆市升", "at": 3}]},
      "lines": ["科技股首當其衝。", "網易業績遜預期，插咗17.6%。", "快手跌11.3%，創上市新低。", "唯一亮點係阿里巴巴，業績勝預期，逆市升3.5%。"]
    },
    {
      "card": {"type": "poll", "question": "跌到兩萬二，你會…",
               "a": {"emoji": "🛒", "label": "撈底入市"}, "b": {"emoji": "👀", "label": "繼續觀望"},
               "typing": "我覺得…", "cta": "💬 留言話我知！", "cta_at": 1},
      "lines": ["跌到兩萬二，你會撈底，定係繼續觀望？", "留言話我知！"]
    }
  ]
}
```

---

## Part 4 — Document templates

### `runs/finance-reel/<run-id>/editorial.md`

```markdown
# <Story> · <YYYY-MM-DD> Hong Kong <pre-open / evening> edition

<Why this story: the consequence/contrast for the viewer, what other candidates were rejected and why. State the editorial cutoff in HK time and which US session the prices come from.>

## Fact check

| Fact | Verification |
| --- | --- |
| <claim as voiced> | [<primary source>](<url>), [<corroborating report>](<url>) |
| <calculated %> | Calculated as `<a> / <b> − 1`. Excludes fees. |

## Media and review

<Footage dates, rights status (cleared / pending), human review and AI-label requirement, what to refresh if posting later.>

- [<footage source>](<url>)
- Music: [<track>, <artist>](<url>) · <licence>
```

### `docs/video-usage.md`

```markdown
# Video usage and cost log

One row per video creation run, including tests, previews and failed attempts. Record agent input, cached input and output tokens from the provider when available, plus direct spend and currency. Keep subscriptions and unverified costs out of direct spend.

| Run | Provider | Input tokens | Cached input | Output tokens | Direct spend | Cutoff / notes |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| YYYY-MM-DD <story> | <agent/model> | — | — | — | USD 0.00 | <length, specs, what was done, tokens unavailable if so> |
```

### `workflows/finance-reel/log.md`

Start it with Part 5 below. After each reel, add the reviewer's feedback word for word, then what you tried and learned.

---

## Part 5 — Lessons learned so far (read before every reel)

**Reviewer feedback that shaped the format**

1. v1 had code-drawn backgrounds only. Feedback: the format and cards are fine; use **real footage** to sound more trustworthy; add **slight background music**; use 3D only where it makes sense, not in every reel.
2. v2 (footage + music) looked good. Feedback: "the voice-over pausing is a bit weird and some words are pronounced wrongly, which immediately makes viewers think it is AI generated." → Listening to the full read before rendering is mandatory (Step 3).

**Technical lessons**

- `yt-dlp ytsearch` works well for news footage. Useful channels: company keynotes (e.g. NVIDIA), Reuters, CNBC, WSJ, AP, AFP, Bloomberg, exchange channels (Nasdaq).
- Old yt-dlp builds get HTTP 403 from YouTube; `uvx --from "yt-dlp[default]@latest" yt-dlp` works. `--download-sections` also 403s: download the whole video and let `build.py` trim it.
- TV footage has burned-in captions and lower thirds. A CNBC lower third collided with our subtitles; `zoom: 1.4, y: 0` cropped it out. A Reuters caption box at x 0.08–0.5 was avoided with `x: 0.76`. Always check snapshots for unrelated baked-in captions and swap the clip if needed.
- Some ffmpeg builds lack `drawtext`, so contact sheets can't be timestamped. Compute times instead: tile k of a 1 fps sheet starting at S is at S + k seconds.
- edge-tts is flaky: "No audio received" can hit a line once and pass the next time. `build.py` retries 4 times; otherwise rerun — cached lines are skipped.
- First drafts run long (73 s at 4.3 chars/s). Budget ~250 voiced characters for 60 s and cut redundant lines.
- Music gain 0.09 sits about 14 dB under the voice in gaps. Kevin MacLeod tracks (incompetech, CC BY 4.0) work; credit them.
- 3D was not needed when real footage covered every beat. Keep 3D for stories without footage (concept explainers, maps).
- Subtitle timing is split by character count, not word-aligned. Good enough at this pace.

**Editorial lessons**

- Keep confirmed and alleged claims apart. Voice allegations as `報道指…`; never name someone as guilty of an allegation.
- Use real closes for charts (e.g. 239.24 → 125.53 = −47.5%). Only use an illustrative path with the `走勢示意` label.
- A scheduled event (e.g. "options start trading Monday") is not a confirmed one. If posting after it happens, update the wording.
- Price timestamps matter for HK viewers: say which US session ("上星期五收市") the number is from.

**Open risks**

- Footage rights: news footage is copyrighted. Clear it before publishing.
- Brand name is a placeholder.
- Every publish needs human review and the AI-content label.
