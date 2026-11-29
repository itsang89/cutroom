# Don Media (動媒 · 動新聞) teardown, v2: 13 IG reels watched

Written 2026-11-23. Replaces the Threads-only draft. Source: 13 IG reels (`assets/donmedia-samples/all/`, 720×1280, 25 fps, 56–73 s) + `.info.json`. Account `@donmedianews.hk`, ~10 days old.

**How I watched.** Frames every 0.5 s (`fps=2`) + `select=gt(scene,0.3)` for all 13. Contact sheets read at 0.5 s for the hit reel; at 1 s (6 reels) or 2 s (7 reels) for the others. Scene-change >0.3 fired only 3–11 times per reel (cards change inside a continuous look), so it was a weak signal. Audio: ffmpeg loudness/silence stats, numpy pitch/spectrum, spectrograms, `mlx-whisper large-v3-turbo` (`--language zh`, so it writes Mandarin characters for Cantonese speech; used only to confirm VO = subtitle meaning). **I cannot listen.** Voice verdicts are acoustic inference, not ear. Scratch: `assets/donmedia-samples/scratch/`. Ref frames: `assets/donmedia-samples/ref/`. Tools: ffmpeg, uvx mlx-whisper (model ~1.6 GB cached in `~/.cache/huggingface`), python3 `-I` + numpy. No paid calls, no video created, nothing to log in `video-usage.md`.

My own numbers are soft: "Real %" is eyeballed from sheets (±10 pts). "Chg/10 s" is a proxy (share of 0.5 s steps where the top 65% of the frame changes by >9 mean levels; includes camera shake). Post times are `info.json` local time, assumed HKT.

## 1. Per-reel table

Sorted by views. Likes/comments are IG, from `info.json`. 3D = flat low-poly recreation labelled `示意圖`.

| ID | Views | Likes (% of views) / cmts | Dur s | Real % | Hook card (lines) | Topic type | Beat structure | Chg /10 s | 3D | Ending |
|---|---|---|---|---|---|---|---|---|---|---|
| DgAQEQ9K29O | **359,000** | 16,128 (4.5%) / 173 | 72.6 | 41 | 46歲爸爸方力申 / 游35公里到澳門 / 8小時37分破紀錄！ | Celebrity feat, positive | Result-first hook → who → route map → rules ✖×3 → "only 2 ever" timeline → timer → stamp → baby/training → HK$800萬 counter → netizen chat → poll | 10.8 | Y (sea, kayak, cards) | `真・男神？` 💯梗係係 / 💬留言講 |
| Df9ahs0KY2f | 6,220 | 66 (1.1%) / 2 | 64.0 | 30 | 智能水炮狂射 / 招牌上嘅假火？ / 網民笑：有智能但唔多 | Viral oddity, humour | Hook → clip → place/date chip → 3D food court + HUD → chat → `劇情反轉` → thermal → ✔ list → VS | 11.6 | Y (scene, HUD) | VS 寧願射錯 vs 食緊飯被水淋 |
| Dfuh8CEKdBE | 6,108 | 126 (2.1%) / 1 | 70.0 | 26 | BIGBANG啟德開騷 / 警嚴打跨境白牌車 / 嚇到司機唔敢嚟？ | Pop-culture hook + police crackdown | Hook (face clip) → concert clip → social-post card → 3D street → arrest counters → sting → roadblock → TVB clip → taxi queue → police-chief cutout | 11.6 | Y (street, queue) | Typed input `你又有咩睇法？` |
| DgCiockKAyM | 5,205 | 67 (1.3%) / 2 | 71.0 | 34 | 撞燈柱撞貨車都唔停 / 寶馬剷上行人路 / 尖沙咀一死三傷 | Breaking fatal accident | Hook clip → ①②③ list → route map ×3 with 3D beats → `1死3傷` → witness → driver arrested → law card (10 yr / 3 yr) → "if stopped the first time?" | 13.2 | Y (street, car) | `窄街要唔要加防撞設施？` 應該加 / 留言講 |
| DfwzudTKlgG | 1,622 | 32 (2.0%) / 0 | 59.4 | 42 | 維港泳120年首腰斬 / 七百泳手喊「回水」 / 水流急定趕清場？ | Event grievance | Hook (harbour clip) → route chip → 3D crowd on pontoon → `取消` stamp → fee math $250+$650 → official interview → ✔ remedies → athlete cutouts | 15.6 | Y (crowd) | Typed input `大會處理夠唔夠？` |
| DftrjVgq9on | 1,498 | 27 (1.8%) / 0 | 62.4 | 55 | 將軍澳站職員遇襲 / 揭打唔同情 / 怨氣邊度嚟？ | Violence + public backlash | Hook clip → place/date chip → clip + subs → police chip → 3D `3名職員受傷送院` → "cause unclear" list → Threads comment bubbles → `打人無得辯護` → `港鐵要檢討` | 11.0 | Y (concourse) | Typed input `你又點睇？` |
| Df4c_Diq-cU | 1,350 | 25 (1.9%) / 0 | 67.2 | 7 | 放無人機隨時犯法？ / 新界北禁飛四日 / 首日拉兩人 | Law explainer | Hook (arrest photo) → no-fly date card → SUA map → banned-craft icon grid → `拉2人` → case ①② cards → `2年/$10萬` → phone map → `首日應該…` | 6.6 | Y (all) | 先警告 / 直接拉 buttons |
| DfzcdT1KTz9 | 811 | 9 (1.1%) / 0 | 59.8 | 20 (stills) | 黃仁勳辭職四日 / 傳想入返Nvidia / 新加坡否認查間諜 | Foreign tech gossip | Hook (photo) → boardroom 3D → timeline → cutout photo → counter 150,000 → ✖/⌛ list → denial card on building photo | 6.2 | Y (boardroom) | Typed input `應唔應該返Nvidia？` |
| DfsCsAbqXrh | 535 | 9 (1.7%) / 0 | 68.2 | 59 | 鼠患蔓延入大學 / 科大飯堂兩星期見兩次 | Public health, pest | Hook clip → place chip → clip → 3D canteen → 第1次/第2次 timeline → 科大回應 list → counters 1,373/199/77 → bins clip → `首晚捉50+隻` | 13.2 | Y (canteen, bins) | Typed input `你身邊有冇見到？` |
| DfrilMtqC-0 | 220 | 8 (3.6%) / 0 | 70.7 | 62 | 尖沙咀惡男拉門 / 司機勸阻反捱一巴 | Street violence (Threads clip) | Hook clip → time/place chip → long raw clip → 3D street → status chips → driver quote card → `10人` → 2025-03 precedent | 10.1 | Y (street) | `你點睇？` + 💬留言話我知 |
| Df2OCSZK4RG | 210 | 5 (2.4%) / 0 | 56.5 | 33 | 屯門輕鐵月台 / 兩伯起飛腳互踢 / 網民：耆英MMA | Viral oddity | Hook clip + KO bars → 3D train → 目擊者稱 → clip → Threads card → 999 REC → ✖ risks → 公安條例 card | 14.0 | Y (train, platform) | `最後邊個贏？` 灰髮伯 / 光頭伯 |
| DfzywvjqZLD | 200 | 1 (0.5%) / 0 | 63.1 | 5 (1 photo) | 澳門派錢唔停手 / 谷生育豪擲3.6萬 | Macau policy (handouts) | Hook photo + money rain → 3D Ruins of St Paul's → counters MOP10,000/6,000 → ≥183日 → stepped grant → ✔ list → parliament | 6.5 | Y (all) | Typed input `香港應唔應該學？` |
| Dfrk3t0KH9q | 68 | 1 (1.5%) / 0 | 70.9 | 25 (stills/docs) | 圍標集團66人落網 / 屯門屋苑煞停大會 | Corruption / housing | Hook (scaffold photo) → notice scan + red box → 點解咁敏感 chain → % rings → HK map → 76→78 / 4→66 counters → ghost bidders → `圍標刑事化` | 10.8 | Y (map, desk) | Typed input `仲要等幾耐？` + 留言話我知 |

Reading the table:
- **13/13 end on a poll or question and 13/13 use 3D.** Neither differentiates. The 12 non-hit reels got 0–2 comments each despite the CTA.
- Real footage ranges 5–62%. The two lowest (Df4c 7%, Dfzyw 5%) got 1,350 and 200 views; the highest (Dfril 62%) got 220. Real % does not predict views.
- The format is the constant: logo, tag, card kit, subtitles, end card, loudness are the same in hit and flops.

## 2. Hit vs flops

| Factor | 359K reel (DgAQE) | Other 12 | Verdict |
|---|---|---|---|
| Topic | One named living local celebrity doing a physical feat; HK pride, charity (HK$800萬+), new dad | Crime, death, violence, policy, 2 humour oddities, 1 foreign gossip | Only positive-valence story of 13. Plausible driver, n=1 |
| Emotion | Admiration. Reaction cards: `真心 respect`, `操過水都明有幾辛苦` | Anger, fear, schadenfreude, curiosity | Plausible, unproven |
| Hook | Declarative, **result already in it** (name + age + record). Card held ~4 s (0.5→4.5 s) | 5 of 12 other hooks end in `？`; the hit tells instead of asking | Different, one sample |
| First 3 s | Fong himself, face visible, swim cap, under the `慈善游2026` arch. Real phone footage, dawn-pink light | Strangers (Df9, Dfuh8), a press photo (Df4c), raw clips | Only reel where the clip is the named star |
| Name recognition | `方力申` (ex-Cantopop idol) | `BIGBANG` got 6.1K; `黃仁勳` got 811; police-chief cutout no pull | Name alone is not enough |
| Footage quality | Clean vertical, close, steady | Same range; Dfril is raw and dark (220) | Weak signal |
| Length | 72.6 s, longest, but others span 56–71 s | | Not it |
| Visual density | 10.8 changes/10 s = about the median | 6.2–15.6 | Not it |
| 3D richness | Sparse: flat sea, kayak, timer panel, small crowd | Flops have more 3D (streets, crowds, HUD) | Hit is among the least 3D-rich. Cards did the work |
| Speed | Posted ~3 h after landing (17:30 → 20:40 HKT Sat 2026-11-21) | DgCio (crash 14:28, posted 18:00, ~3.5 h) is also fast: 5,205 views | Speed alone gave ~5K, not 359K |
| Post time | Sat 20:40 | 18:00–00:33, no pattern | Not separable |
| Engagement | 4.5% likes/views; 173 comments (0.05% of views). FB: 5.3K likes / 175 comments / **254 shares** | Likes 0.5–3.6%, comments 0–2 | FB shares suggest it spread by sending, not by format |

Candidates by plausibility, not by test: (1) named local star + positive share-worthy feat, (2) result-first hook, (3) being early on a story people were already searching.

**What n=13 with one outlier cannot show:**
- No statistics. One reel is 94% of all views; the next best (6,220) is 58× smaller, the median (1,350) is 266× smaller.
- Cannot separate topic, celebrity, timing, an outside amplifier (Fong's fans/accounts, FB cross-post, `#方力申`) or algorithm luck. No retention, reach source, follower split or IG share counts.
- The format cannot explain the gap: identical across all 13.
- Account age (~10 days, ~300 followers) means no baseline. Older posts (Nov 13) have the lowest views, so age is not the explanation, but that is not tested either.
- Any claim about hook shape, poll type, 3D amount or length needs ≥30 reels with real variance in each.

## 3. Design system (to rebuild)

Canvas 1080×1920; measured on 720×1280 frames (scale ×1.5). Colours sampled with ffmpeg + numpy, quantised to 16 levels on compressed video, so ±8 per channel. Fonts are guesses from glyph shapes.

Ref frames in `assets/donmedia-samples/ref/`:
- `hit_01_hook_card.png`: hook card, logo, tag, source chip
- `hit_02_checklist_rules.png`: header chip + ✖ row card + subtitle
- `hit_03_timeline_cards.png`: 3D bg + timeline card (black highlight row)
- `hit_04_counter_stamp.png`: timer panel, yellow chip, rotated stamp, `示意圖` chip
- `hit_05_donation_counter.png`: counter card with stacked badges
- `hit_06_chat_poll.png`: chat bubbles over emoji rain
- `hit_07_map_route_3d.png`: map card over 3D sea
- `other_08_hud_ai_vision.png` (Df9ah): green-corner HUD, bbox
- `other_09_checklist_3d.png` (Dfzyw): ✔ list over 3D
- `other_10_ko_hud.png` (Df2OC): KO health bar over real clip
- `other_11_3d_boardroom.png` (Dfzc): boardroom 3D + card

### 3.1 Brand chrome (every frame except end card)

| Element | Spec |
|---|---|
| Logo | Black disc ~100 px Ø at (28,25); white `Don` mark with red dot, tiny `動媒 MEDIA` |
| Tag | Under logo (30,133)–(230,180): red `#E82828` box with white bold `動媒`, white box with red bold `動新聞`; ~47 px tall |
| Source chip | Top-right (458,30)–(690,72), grey `#585868` ~70% alpha, white ~22 px. Real footage: `片段來源：網上片段` (also `NOW新聞`, `TVB新聞`, `香港01`, `Threads`, `澳門政府新聞局`, `圖片來源`). 3D: smaller outlined box `示意圖` (white 2 px border, no fill) |
| End card | White, centred logo, ~2.0–3.5 s, silent |
| Frame 0 | White fade-in ~0.5 s |

### 3.2 Hook headline card (0.5 s → 2–4.5 s)

| Element | Spec |
|---|---|
| Position | Bottom third, x≈60–670, y≈775–1010 |
| Font | Heavy CJK sans, Noto Sans CJK HK/TC Black or Source Han Sans Heavy (guess) |
| Line 1 | ~72 px, yellow→orange gradient `#F8D838 → #F8A808`, black stroke ~5 px + soft drop shadow |
| Line 2 | ~70 px, white `#F8F8F8`; key number red `#E82828` (`35`) |
| Line 3 | ~52 px; first half cyan `#98E8F8`, second half green (`破紀錄！`). Other reels: white or red keyword |
| Lines | 2–3 (Dfril, Dfzyw, Dfsc use 2) |

### 3.3 Subtitles

White `#F8F8F8` bold CJK sans ~34 px, black stroke ~4 px, no box. Centred, baseline y≈1065–1100 (≈84%). Max 2 lines, 8–14 chars per line, **written Cantonese** (`嘅 咗 唔 喺`). A new group every ~1.0–2.5 s, in step with the VO. Subtitles start at 2–4.5 s, after the hook card; the hook text itself is not subtitled.

### 3.4 Card catalogue

All cards: white `#F8F8F8` rect with hard red offset shadow (`#E82828`, ~10 px right/bottom, no blur). Dark variant `#181818`, white text. Header chip red `#E82828`, white bold ~34 px. Highlight chip yellow `#F8C828` + black text. ✖ red `#E82828`, ✔ green. Rows enter one by one, fading from ~50% over ~0.3 s, one per VO phrase (~2.5 s apart). A finished card greys out ~0.5 s before the next segment.

| Card | Seen in | Spec |
|---|---|---|
| Hook headline | all | §3.2 |
| Place/date chip | Df9, DgCio, Dftrj, Dfsc | Chip upper-left on the clip: bold place, date/time (time in yellow) |
| Map | hit, DgCio, Df4c, Dfrk3 | Panel with dark header (`雞翼角 → 黑沙海灘  35公里`), route line draws live, dot marker, labels |
| Checklist ✖/✔ | hit, Df9, Dfzyw, Dfzc | Header chip + 2–4 white rows, icon + bold ~36 px text |
| Icon strip | hit (泳褲/泳帽/泳鏡), Df4c (6 banned craft) | Small dark tiles, icon + caption |
| Timeline | hit (2005/2014/2026), Dfsc, Dfzc | White rows, year in grey; last row **black, white text** as highlight |
| Counter | hit (HK$252萬→595→746→797→800萬+ in ~2.5 s), Dfsc, Dfrk3 | Big bold red/black number, ticks up, unit suffix, badge rows added below |
| Timer panel | hit (`00:46:01 → 08:37:24`) | Dark `#181818` panel, grey border, label `完成時間`, **bold sans** red digits with red glow (not a mono LED font), yellow sub-chip |
| Stamp | hit `破紀錄！`, Df9 `劇情反轉`, Df4c `拉2人`, DgCio `被捕`, Dfwz `取消` | Red box, white border, white heavy text, rotated ≈ −5°, slams in |
| Chat bubbles | hit (`真心 respect 🙏`), Df9, Dfril | White rounded cards, colour dot (red/blue/green), text, emoji; one per ~1.5 s; emoji rain behind |
| Comment strip | Dftrj, Dfril | `Threads 網民留言` header + grey-avatar bubbles |
| Poll VS / buttons | Df9, hit, Df4c, DgCio, Df2OC | Two tiles with icon, blue outline vs yellow outline; `VS` in gold between (Df9) |
| Typed input | Dfuh8, Dfwz, Dftrj, Dfzc, Dfsc, Dfril, Dfzyw, Dfrk3 | Pill input, grey avatar, text `我覺得…` typing with cursor, blue send button; optional red `💬留言話我知！` |
| Cutout | Dfuh8 (police chief), Dfwz, Dfzc | Background-removed official photo + blue/green name chip + role |
| HUD | Df9 (`SCANNING…`, `AI VISION`, bbox `火焰 98%`, purple thermal), Df2OC (KO bars 95→74) | 2D overlay with green corner brackets on 3D or real clip |

### 3.5 Transitions and timing

| Item | Spec |
|---|---|
| Between segments | Hard cuts only; no wipes. Card greys out, then the background changes |
| Real ↔ 3D | Cut at a card boundary; chip switches `片段來源…` ↔ `示意圖` |
| 3D camera | Slow dolly/orbit, high ¾ angle or street-level tracking; rarely cuts inside a scene |
| Durations | Card dwell 5–8 s; subtitle group 1–2.5 s; real-clip blocks 4–14 s; 3D scene 5–20 s |
| Hit timeline | 0–0.5 white fade · 0.5–4.5 hook on clip · 4.5–12 clip · 12–18 map · 18–30 clip + rules/icons/weather · 30–35.5 timeline · 35.5–37.5 clip · 37.5–43 timer + stamp · 43–46.5 clip · 46.5–51 baby/training · 51–60 donation counter · 60–66 chat · 66–69.5 poll · 69.5–72.6 end card |

### 3.6 3D scene style

| Aspect | Observation |
|---|---|
| Shading | Flat, near-Lambert; no cast shadows; soft dark ellipse blobs on pavement |
| Palette | Gradient sky by time of day (sunset orange→purple in Df4c, pastel blue in Dfzyw); flat teal sea `#487888`; night city = dark blocks with warm lit windows |
| Buildings | Boxes with window textures; shop signs are textured quads with real CJK text (`藥房 酒吧 五金 時裝 TAXI`) |
| People | One rig in all 12 reels with people: box torso, sphere head, cylinder limbs, single-tone clothes, **no faces** |
| Props | Boxy cars, kayak, bins, platforms; photos/signs as textured quads |
| With cards | 2D cards sit on top; 3D greys while a card is up |

## 4. Toolchain inference

| Element | Guess | Conf. | Evidence |
|---|---|---|---|
| 3D scenes | three.js (or Babylon) WebGL, procedural | **med-high (~75%)** | Same rig in 12 reels, flat shading, textured signs with live Chinese text, blob shadows. Blender ~15%, AI video <5% (hard-edged props, exact consistency across 60 s) |
| Cards, counters, stamps | HTML/CSS + GSAP-style animation, headless render (HyperFrames, Remotion, Motion-Canvas class) | **med (~65%)** | Same hard-shadow card on every card, typed input with cursor, counters stepped to VO, staggered row fade-ins. After Effects possible; CapCut templates unlikely for data-driven lists at this cadence. Cannot tell the renderer |
| Subtitles | Script-timed burn-in, not auto-caption | **med-high** | Written Cantonese text; `mlx-whisper` (zh) output matches subtitle meaning line by line |
| Hook gradient text | HTML `background-clip` + `text-stroke`, or CapCut/Canva style | **low** | Looks like a text-style preset; not separable |
| Voiceover | AI TTS Cantonese (Azure zh-HK / MiniMax / ElevenLabs) | **low-med (~60% TTS)** | For: no hesitations or restarts in 13 transcripts; loudness −17.2…−17.9 LUFS on all 13 and peaks −0.2…−1.4 dBFS (automatic normalise + limiter); VO = script. Unknown: prosody and breaths, which I cannot hear |
| Voice consistency | **≥2 voices**, not one fixed voice | **med** | Median F0 clusters: ~240–258 Hz (hit, Dftrj, Df4c, Dfzc, Df2OC, Dfrk3) vs ~150–165 Hz (Df9, Dfuh8, DgCio, Dfwz). Footage speech may leak into the estimate; indicative only |
| Music | Quiet synth pad under VO | **low** | Df4c spectrogram 0–24 s: stationary horizontal tones under speech; no beat grid |
| SFX | Fixed intro hit at ~0.54 s | **med** | Loudest frame in the first 1.5 s is at 0.54 s in 6 of 13 reels (+6–7 dB over speech median); same timestamp = templated |
| Footage source | Scraped TV/social clips with credit chip | **high** | `NOW新聞`, `TVB新聞`, `香港01`, `Threads`, gov-news photo credits; no licence marks |
| Script / scene plan | LLM, fixed template → scene JSON | **high** | Same beat order, card vocabulary and CTA across 13; 3 h turnaround on the hit |

## 5. Reconstructed pipeline vs this repo

| # | Stage | Likely tool | Evidence | Repo has it? |
|---|---|---|---|---|
| 1 | Story pick | Social trend + HK news feeds | 3 h lag (hit, DgCio) | Gap. Sources in `research-ai-editing-repos.md` (RTHK/gov RSS) |
| 2 | Ingest clips/photos | Downloader/scraper | Credit chips | Gap. Legal risk, see §6 |
| 3 | Script + hook + poll | LLM, fixed template | Identical beat order | Claude; no template yet |
| 4 | Scene JSON (cards, 3D beats, timings) | LLM → JSON | Shared card kit | Gap: schema + prompt |
| 5 | Cantonese VO | zh-HK TTS | §4 | **Gap.** Kokoro has no Cantonese. Listen-test Azure zh-HK / MiniMax / ElevenLabs |
| 6 | Word timings | TTS timestamps or forced align | Subtitles follow VO | Parakeet exists; Cantonese support unverified. SenseVoice / Qwen3-ASR per repos doc |
| 7 | 3D recreation | three.js procedural | §3.6 | **Partial:** `/low-poly`, `/zach-d-films`, `/map-route`. Gap: street/crowd/building generator with CJK signs, dim-under-card, HUD |
| 8 | Cards, counters, stamps, chat, polls | HTML/GSAP render | §3.4 | **Partial:** HyperFrames + registry blocks (overlays, titles, captions, maps). Gap: the ~15-card kit in Don style |
| 9 | Subtitles + hook card | HTML overlay | §3.2–3.3 | HyperFrames. Local ffmpeg lacks `drawtext`/`libass`, so not via ffmpeg |
| 10 | Cutouts, maps | rembg, MapLibre | Dfuh8 cutout, hit map | Not installed; both ADOPT in repos doc |
| 11 | Mix | VO + pad + intro hit + footage audio; ~−17.5 LUFS, limiter ~−1 dBFS | §4 | ffmpeg (`loudnorm`, `alimiter`) yes. Music/SFX assets: gap |
| 12 | Render + publish | Headless render → IG/FB/Threads | Same file across platforms | HyperFrames render yes. Publish gap; **AI label + human review required** |

## 6. Risks and rules for us

- Their TV/social clips (`NOW新聞`, `TVB新聞`, `香港01`) are copyright exposure. Do not copy; prefer gov footage or our own 3D.
- Keep `示意圖` on all 3D and set the AI label on every publish call.
- Their CTA got 0–2 comments on 12 of 13 reels: the poll card is not a growth lever alone.

## Summary

1. The 359K reel is the only positive, named-celebrity story with a result-first hook; format, 3D, poll, length and speed are all shared with reels that got 68–6,220 views.
2. n=13 with one outlier supports no causal claim; test topic and hook type on ≥30 of our own reels before copying.
3. Design system and card kit are captured (§3, 11 ref frames); rebuild in HyperFrames + three.js with the hard-red-shadow card and 3-line gradient hook.
4. Voice: ≥2 pitch clusters plus templated loudness/SFX suggest automated TTS (~60%), unconfirmed by ear.
5. Biggest repo gaps: Cantonese TTS + alignment, street/crowd 3D library, the card kit, legal-safe footage ingest.

**Next:** Isaac listens to Df4c (0–30 s) and DgAQE (4–34 s) and says human or synthetic; then a 5-sentence zh-HK TTS listening test (Azure vs MiniMax vs ElevenLabs).
