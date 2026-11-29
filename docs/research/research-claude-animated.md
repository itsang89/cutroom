# Animated "what if" shorts — Claude research (2026-11-19)

Independent of Codex's `docs/research/research-codex.md`. Data pulled 2026-11-19.

## 1. Reference account: @what_if_hongkong (如果香港)

Scraped 20 posts (all of them) via DeepAPI.

| Metric | Value |
|---|---|
| Followers | 53,589 (verified), cross-posts to YouTube `@whatif_hk` |
| Age | First post 2026-10-30 → **53k followers in ~3 weeks** |
| Cadence | 20 posts in 21 days (~1/day) |
| Length | 58–87 s (long for Reels) |
| Views/post | 111k–1.10M, median ~355k |
| Likes/views | ~5% |
| Top 3 | Umbrella needs a licence (1.10M), Biohazard outbreak in HK (846k), Being late is a crime (737k) |

**How it's made (from frame analysis of the top 2 videos):** not Kling/Veo-style AI video. It's a **low-poly 3D "toy figure" world**: the same character models every time, flat HK street sets, simple particle rain, crisp Chinese text *inside* the 3D scene (signs, licence cards). That crispness and consistency point to code- or engine-rendered 3D (three.js / Blender / Unity), not diffusion video. 720x1280, 24 fps.

**Format (identical every video):**
1. Pinned title card at the top the whole video: "如果香港擔遮要考牌，成件事會點運作？" — the question is the hook, so nobody is lost when they join mid-scroll.
2. Numbered chapters (① 筆試 ② 路試 ③ 牌照分級 …) — a listicle that pulls you to "what's next".
3. Cantonese voiceover + bottom captions, keyword highlighted in yellow/red.
4. Ends with "留言話我知" (comment below). Later posts credit commenters for topics ("徇眾要求", "題目提供自 @user") → an engagement loop.

**Why it works:**
- **Local identity + everyday pain.** Umbrellas in crowds, rude faces, minibus speed, lateness, housing prices. Viewers tag friends because it's *their* city.
- **Absurd rule applied to a real habit.** Easy to grasp in 1 s, impossible in reality (same reason "cities growing like plants" hit ~100M views).
- **A series, not one-offs.** Same world and characters = instant recognition in the feed.
- **Proven template.** It's a local-language copy of **Zack D. Films** (~29M YouTube subscribers, 100% Shorts, 3D what-if/curiosity explainers). Localising a proven global format is the real playbook.

## 2. Similar accounts

| Account | Platform | Size | Note |
|---|---|---|---|
| Zack D. Films | YouTube/TikTok | ~29M subs | The original 3D what-if format |
| @kookoai | TikTok | 14M and 5.6M plays on top posts | Tiny-city miniature worlds — also an AI *product* marketing itself with this style |
| @oldhkincolour | Instagram | ~200k | AI-animated archival HK photos, nostalgia |
| hkaiguy, SurrealHK, Bianca Tse | Instagram | large local followings | AI surreal HK, Kowloon Walled City |
| @man_ia_c | TikTok | started a trend 2026-10-07 | low-poly giant-in-city |
| @whatif.sim, @kipookikai, @fnbonnie1 | TikTok | 36k–110k plays | openly "What If videos made with Claude Code" |
| Many tiny @whatif… accounts | TikTok | <1k plays | Generic, no local angle → flop. **Local angle is the moat.** |

## 3. Marketing transfer

- The reference video already contains fake product placement: an in-scene app "擔遮師傅" with a $50 booking card. **That is exactly where a real product goes**: as the prop/app/service that solves the absurd scenario.
- Brand-owned series beats one-off ads: KANE Footwear built an AI character (Yeti Boo) and now runs content through it; @kookoai markets an AI tool via its own outputs.
- Formula for us: `如果[city/audience] + [absurd rule about a daily pain the product touches]` → chapters → product appears as the natural fix in 1 chapter → comment CTA. Don't make it an ad; make it the show the brand sponsors.

## 4. GitHub — what to reuse

| Repo | Stars | Last push | Licence | Use for us |
|---|---|---|---|---|
| [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 938 | 2026-11-17 | MIT | **Best fit.** `/zach-d-films` = three.js 3D cartoon what-if explainer engine (people, props, effects, captions timed to voice), plus `/low-poly`, `/stick-figure`. Local render, 1080x1920, no AI video cost. Start here. |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 86.8k | 2026-11-19 | Apache-2.0 | HTML → MP4 renderer the skills above use. Good for title cards/captions. |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | 74k | 2026-11-19 | custom (free for small teams) | React → video. Alternative assembly layer. |
| [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 145k | 2026-11-19 | MIT | Topic → script → TTS → stock footage → captions. Not this style, but a mature reference for the full pipeline and our later stock-footage pipeline. |
| [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | 2.4k | 2026-11-18 | — | Index of 500+ agent video skills, security-graded. Use to find alternatives. |
| [gyoridavid/short-video-maker](https://github.com/gyoridavid/short-video-maker) | 1.5k | 2025-06 | MIT | Stale. Skip. |

## 5. Tools and prices (per 60–75 s video)

| Job | Pick | Cost |
|---|---|---|
| Topic + script (Cantonese) | Claude | cents |
| 3D scenes | three.js via `/zach-d-films` (local) | $0 |
| Voice, Cantonese | Azure zh-HK neural (~$15–22/1M chars) or MiniMax Speech (~$60–100/1M). Kokoro is free but has **no Cantonese**. ~300 chars/video | <$0.05 |
| Word timings | Whisper/Parakeet local, or the script text itself | $0 |
| Music | Royalty-free library | $0 |
| **Total, code-3D route** | | **≈ $0.05 + agent time** |
| Alternative: AI video (Kling/Seedance image-to-video) | ~$0.03–0.13/s + ~40% retries | **$3–10/video**, less consistent, garbled Chinese text |
| All-in-one SaaS (Revid, Korpi, etc.) | $20–100/mo | Fast, generic look, little control |

## 6. Recommendation

1. Install `claude-animation-skills`, render its example `/zach-d-films` reel, then remake one what_if_hongkong-style episode with our own topic. Proves the style in a day for ~$0.
2. Add Cantonese TTS (test Azure vs MiniMax side by side; quality must be judged by ear).
3. Wrap in our pipeline: brief → topic list → script → scenes → render → review → publish with AI label.
4. Use AI video (fal.ai) later for shots three.js can't do (realistic product shots).

Risks: the code-3D route needs an agent "working session" per video (≈ 30–60 min), not one command; the look is "toy", which is the point. Copy the *format*, not their characters, world or titles.

## Sources

- [@what_if_hongkong](https://www.instagram.com/what_if_hongkong) (scraped via DeepAPI)
- [SCMP: AI bringing HK history to life on Instagram](https://www.scmp.com/lifestyle/chinese-culture/article/3344824/how-ai-helping-bring-hong-kong-history-life-instagram-and-beyond)
- [dimsumdaily: hkaiguy vs SurrealHK](https://www.dimsumdaily.hk/ai-memes-rewrite-hong-kongs-visual-culture-as-hkaiguy-closes-in-on-surrealhk/)
- [Genra: viral AI videos 2026](https://genra.ai/blog/best-ai-video-examples-viral-2026)
- [vidIQ: Zack D. Films stats](https://vidiq.com/youtube-stats/channel/@zackdfilms/) · [OutlierKit: Zack D. Films](https://outlierkit.com/channel/zackdfilms)
- [Chief Marketer: KANE Footwear's Yeti Boo](https://www.chiefmarketer.com/meet-yeti-boo-the-ai-bigfoot-helping-kane-footwear-rethink-influencer-marketing)
- [claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) · [demo page](https://novitckii.com/resources/animation-skills/)
- [YouTube: viral 3D what-if videos with Claude](https://www.youtube.com/watch?v=xp9w33Yk5y4)
- [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills)
- [TTS pricing (invideo, Aug 2026)](https://invideo.io/blog/ai-voice-model-pricing/) · [Novita TTS comparison](https://blogs.novita.ai/best-text-to-speech-api-2026/)
- TikTok search results via DeepAPI (queries: "what if AI animation 3D city", "如果香港")
