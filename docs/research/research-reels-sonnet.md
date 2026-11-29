# What works in Reels / Shorts / TikTok, 2025–26 — research for our pipeline (sonnet, 2026-11-20)

Builds on `docs/research/research.md` (tools, platform rules), `research-formats-tools.md` (free tools), `research-claude-animated.md` / `research-codex.md` (what-if accounts). Not repeated here.

**Source quality warning — read first.** There are almost no primary sources (platform data, creator interviews). Nearly everything below comes from tool-vendor blogs (OpusClip, GhostShorts, Clippie, CapCut, vidIQ…) that sell the thing they praise. Every percentage ("78% completion", "47% higher retention") is marked *unverified*; treat as direction, not fact. Firm facts are labeled **[firm]**. Our own retention graphs (Phase 2 in plan.md) are the only evidence that counts.

Not found despite searching: view counts/analytics for Zack D. Films, named top text-story accounts (only one small one), any study of *why* gameplay split-screen holds attention, SFX/music mix levels, Ryanair/Liquid Death cases (not searched).

---

## 1. Hooks, first 1–3 s

**Platform facts**
- **[firm]** Instagram (Mosseri, Jan 2025): top ranking signals are watch time, likes per reach, sends per reach; sends matter most for reach to non-followers. For Reels, "will they stay ≥3 s" is the key early test. The "sends = 3–5× likes" figure is a third-party claim, not Mosseri's.
- **[firm]** YouTube since 2025-03-31 counts Shorts views at every start/replay (no minimum watch). Monetisation and Partner Program still use *engaged views* (past the first frame, loops excluded). So view counts ≠ success; check engaged views in Studio → Analytics → Advanced. ([TechCrunch](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted), [Tubefilter](https://www.tubefilter.com/2025/03/26/youtube-shorts-views-counting-stats/))

**Hook patterns (consensus across vendors; unverified numbers omitted)**
| Pattern | Verbal | Visual / on-screen text |
|---|---|---|
| Pattern interrupt | Start mid-action, no greeting | Fast zoom, hard colour change, freeze-frame + text. One creator flashes the *end result* for ~0.3 s, then cuts to the beginning ([OpusClip](https://www.opus.pro/blog/youtube-shorts-hook-formulas)) |
| Direct promise | "This 5-second edit doubled my watch time" — number + measurable outcome, never vague | Promise as 2–4 word text, high contrast, held ≥2 s |
| Pain-point question | "Why do your Shorts die at 40%?" — self-identifying, must be answered in-video | Question as on-screen text |
| Curiosity gap | "I tried the method that banned coffee from Silicon Valley" | Image that demands explanation |
| Bold / counterintuitive claim | "Everything you know about X is wrong" | Hold on the subject's face/object |
| Visual shock | — | Highest ceiling, highest flop risk ([bulkdl, dev.to](https://dev.to/bulkdl/hook-engineering-the-science-of-the-first-3-seconds-in-short-form-video-2026-2jp9)) |

Rules that repeat everywhere:
- Whole hook lands in **1.5–2.5 s**; no intro, logo, greeting, or "hey guys". (Platform split claimed: TikTok 1.5–2 s, Reels 1–2 s, Shorts 2–3 s — unverified.)
- First frame: high contrast, in focus, uncluttered, **no dark/busy frame**.
- ~60%+ watch muted (unverified) → hook must work **silent**: do a "mute test" on the first 3 s. Text-only hooks without motion are reported as no longer enough.
- Stack two mechanisms (visual interrupt + curiosity/promise) beats one.
- Buried payoff: the point at 15–20 s loses most viewers (unverified; direction is credible).
- Write **3 hook variants per video**, pick one (cheap for us: one LLM call, no re-render of the body).
- Structure: 0–3 s hook → 3–5 s promise → body ([JoinBrands/others via search](https://joinbrands.com/blog/youtube-shorts-best-practices/)).

**For our two formats**
- *What-if 3D:* the hook is already "visual shock + question". Improve by opening on the **impact/consequence frame** (0.3–0.5 s flash of the result), then rewind to the setup. Caption the question as 1–3 words.
- *Text-drama:* open on the **most inflammatory message already on screen**, not message 1 (see §2). Conflict by bubble 3–4 ([GhostShorts](https://ghostshorts.com/blog/how-to-go-viral-with-fake-text-videos-2026)).

---

## 2. Formats going viral — and how to make chat videos not boring

**Faceless/AI formats named in 2026 roundups** (weak sources, no data): AI-voice rant over AI image slideshow; fake movie trailers (Veo/Runway); "Would You Rather" with countdown (comments before reveal); text lines over satisfying/ASMR footage; character-based AI shorts ([Analytics Insight](https://www.analyticsinsight.net/artificial-intelligence/top-5-ai-tools-to-create-viral-character-based-short-videos-in-2026-faceless-content-boom), [Opus faceless playbook](https://opus.pro/blog/faceless-creator-playbook-2026)). I found nothing solid on "fruit drama"/"Italian brainrot" — don't build on them without checking the live feeds.

**Zack D. Films style:** only tutorials/Fiverr listings found, no analytics. One consistent observation: **camera almost always moving and something always happening on screen** ([Skool forum, via search](https://www.skool.com/the-3d-shortcut-6963)). Claims of billions of monthly views come from an AI summary page — ignore. Our what-if format already matches; keep constant camera motion.

**Reddit-story / gameplay split-screen — the core fix for boring chat videos**
- Format: TTS reading a popular thread over unrelated gameplay or "oddly satisfying" footage. ~10M TikTok posts tagged #redditstories (TechCrunch via [Tubefilter 2026-08-05](https://www.tubefilter.com/2026/08/05/reddit-stories-video-format-background-listening/)); Reddit's CEO said a "video Reddit" listen-along product is being built — i.e. the format is mainstream, and also saturated.
- Mechanism (vendor consensus, no study): moving background keeps eyes on screen, voice carries content. Background must match energy ([GhostShorts split-screen guide](https://ghostshorts.com/blog/how-to-make-split-screen-gaming-videos-2026)):
  - Subway Surfers: bright, constant → hot takes, fast stories
  - Minecraft parkour: calm → explainers, storytime
  - GTA / Mario Kart: rants, debates
  - Satisfying clips: calm advice, less "gamey"
  - Blur-fill: brand content
- If viewers watch the background more than they listen, the mismatch is too big. A/B the same clip on two backgrounds.
- Captions word-timed, top/middle/bottom, **keep words off faces**. Open on the strongest line; ~1 minute or less; last seconds = CTA.

**Text-message story specifics (vendor, unverified but concrete)**
- Total 20–45 s ([influencers-time](https://www.influencers-time.com/text-thread-storytelling-scripting-four-beats-that-convert/)); another vendor says 45–75 s. Our current "boring" is likely the silent, slow, no-voice build, not the length.
- Beats: setup (1–2 texts max; 4 texts of setup = viewers leave) → escalation (timestamp jump) → turn → payoff (reaction text / screenshot / callback). For brands the turn is the product as a **friend's recommendation**, not a pitch.
- Timing per bubble: <8 words ≈ 1.2–1.5 s; longer 2–3 s, preceded by a typing-bubble animation.
- Sound: send/receive chimes + typing SFX + light bed that **rises before the twist** ([Clippie](https://clippie.ai/blog/how-to-make-viral-fake-text-stories-with-ai-for-social-media)).
- Distinct texting style per character (length, punctuation, emoji) so a muted viewer tracks who's talking.
- Series: end part 1 on a cliffhanger + pinned comment asking for part 2; post part 2 in 24–48 h; stop at 3–5 parts (unverified lifts).
- Angle → engagement type (GhostShorts): cheating reveal → comments; wrong number → shares; boss vs employee → shares+comments; family secret → saves; plot twist → saves/rewatches. Pick the angle by the metric we want (Instagram rewards **sends** → wrong-number / relatable-boss angles).
- One tiny account found: @xtext.storyz (~6K followers, ~270K avg views, per a third-party analytics listing) uses audience-triggered part-2 prompts; @play.malo does episodic Subway Surfers narrated stories. Single data points; verify on-platform.

**Why our chat video is boring (diagnosis, my judgement)**: no voice, no motion beyond bubbles, no early conflict, no sound events, no variable pacing. Fixes in §10.

---

## 3. Pacing, captions, sound, music, loops, length

- **Cuts:** no credible numeric source for cut frequency (bulkdl and others give none). Practical rule I'd use and A/B: a visual change (cut, zoom, reframe, new bubble, caption emphasis) every ~1–2 s; never a static frame >3 s.
- **Captions** ([OpusClip TikTok captions](https://www.opus.pro/blog/tiktok-caption-subtitle-best-practices), [BlitzCut](https://blitzcutai.com/blog/best-caption-size-tiktok-2026)):
  - 3–7 words per chunk, break at speech pauses; (our 1–3 word style is on the punchy end — fine for what-if, keep it).
  - Bold sans (Montserrat/Helvetica), white + black stroke (or inverse on busy bg). Contrast beats brand look.
  - Word-by-word colour highlight or sparing emphasis of key numbers/punchlines.
  - Size: vendors conflict; 60–75 px bold at 1080×1920 is the common figure. Check on a real phone.
  - Position: centre-to-upper-middle safest; keep out of **bottom ~25%** (UI) and **top ~15%**; Shorts also risky on the right edge. Platform safe zones are published for ads, not organic — treat as guides.
- **Sound:** no solid source for mix levels. Reasonable defaults to test: voice dominant, music bed ducked well under it, SFX on every visual event (whoosh on cut, impact on hit, chime on message). Rising music before reveal.
- **Loops:** YouTube counts replays as views (firm, above) but not as engaged views — loops inflate vanity numbers only. Instagram says nothing official on rewatch weight. Technique if we use it: last frame/line matches first frame/line; audio must loop cleanly; works best on ≤15 s clips. Failure points: subject position, camera angle, motion direction, lighting, background, audio ([CapCut](https://www.capcut.com/create/seamless-loop-videos-continuity-techniques), [vidIQ](https://vidiq.com/blog/post/double-youtube-watch-time-looping-shorts)). Cheap version for narration: end the VO with a line that grammatically flows into the hook line.
- **Length:** sources disagree (8–20 s near-complete watch; 15–30 s balanced; 45–60 s needs a stronger promise; Reels advice 90 s–3 min). No official figure. Our 30–45 s what-if is fine; chat videos 25–45 s with voice.
- Completion rate is described as the strongest single recommendation lever on Reels; shorter = easier completion, but don't pad to hit a number.

---

## 4. Story structure and retention tricks

Consistent across sources:
1. **Hook** (0–3 s) → **promise/stakes** (3–5 s) → **escalation with a new piece of information every 3–5 s** → **payoff before the end** → **open loop or CTA**.
2. **Micro-cliffhangers:** every chat message / every beat poses "what happens next?" — end each sentence of VO on the unresolved part, not the answer.
3. **Never let the ending be guessable by the midpoint**; include one unexpected twist ([GhostShorts](https://ghostshorts.com/blog/how-to-go-viral-with-fake-text-videos-2026)).
4. **Repeat the premise once, early** with a visual reset (re-anchors muted/late-arriving viewers) ([CapCut looping hooks](https://www.capcut.com/create/looping-narrative-hooks-watch-time)).
5. **Captions that add** (context/bait), not duplicate the VO, for the post caption/title.
6. **Series** with part-2 prompts for repeat viewers.
7. Check the retention graph for the first 10 s; fix the setup beat first.
8. Review hooks every 4–6 weeks / after 3 declining videos (unverified cadence).

---

## 5. Tools creators use, and fit for a code/fal.ai pipeline

| Job | What creators use | Fit for us |
|---|---|---|
| Script/hooks | ChatGPT/Claude | Already in plan; add 3-hook generation + scoring |
| AI video | Veo 3.x, Kling, Runway, Seedance | On fal: `fal-ai/veo3.1`, `bytedance/seedance-2.0/…`, Kling 3.0/O3 (endpoint IDs from search snippets — confirm at fal.ai/models). Use for hook shots / product hero only, not whole videos |
| Image | Nano Banana (fal: `fal-ai/nano-banana-2`, plus Edit variant, Pro) | Good for consistent character/product stills → image-to-video; edit variant keeps a character across scenes |
| Voice | ElevenLabs (also hosts music on fal), Kokoro local | Kokoro already works; voice **both** chat characters with different voices |
| Captions | CapCut auto-captions, OpusClip, Submagic-type tools | We already do word-timed captions in code; copy the style rules, not the tools |
| Editors | CapCut, Remotion, HyperFrames | Stay with HyperFrames/three.js |
| Split-screen/Reddit generators | GhostShorts, Clippie, Hooked, Zebracat | Proprietary SaaS; reproduce in ffmpeg/HyperFrames (two stacked clips + captions) |
| Gameplay footage | Subway Surfers / Minecraft parkour recordings | **Licensing risk** — recording a copyrighted game is the creators' habit, not safe for a brand. Use our own three.js/procedural "satisfying" loops or CC0/stock instead (see §10) |

Whisper word-timestamp endpoint on fal: not confirmed — we use local faster-whisper anyway.

---

## 6. Brand / marketing shorts that went viral

(Mostly secondary press; numbers approximate.)
- **Duolingo "Duo's death" (Feb 2025):** fake mascot-death announcement, then a multi-day reveal; planned as just three posts. Reported: TikTok account +6M followers in the year, social impressions +80% YoY, death post ~558K TikTok likes, MrBeast tribute 96M views ([TechCrunch](https://techcrunch.com/2025/02/18/duolingo-killed-its-mascot-with-a-cybertruck-and-its-going-weirdly-well), [The Drum](https://www.thedrum.com/news/2025/02/25/duolingo-s-tiktok-mastermind-its-unhinged-social-strategy-and-killing-its-mascot), [Axios](https://www.axios.com/2025/02/15/duolingo-mascot-dead-duo-owl-social-media-marketing)). Lesson: a **character with a story arc**, tone "unhinged", platform-native, not an ad. Needs a real owned character and a team — not copyable by a pipeline directly; the copyable part is *recurring character + arc*.
- **CeraVe / Michael Cera:** multi-week rumour prank, payoff in a Super Bowl ad. **Little Caesars "Burn the Burns":** real negative comments as content. **Dove #TheFaceof10**, **Spotify Wrapped** (personalised, shareable stats) ([Metricool](https://metricool.com/viral-social-media-campaigns-of-2025/)). No numbers given.
- **Rhode:** gift to anyone who tags the brand, track organic winners, run them as Spark Ads. Lesson for us: **test organically, then pay-boost winners**; ties into plan Phase 2 ([source](https://socialbee.com/blog/brands-on-tiktok/), single secondary report).
- Cross-cutting: native-feeling beats polished; repeatable recognisable formats beat one-off stunts; ads fatigue fast (already in research-formats-tools).
- The text-thread vendor pattern for brands: product enters as the **friend's recommendation** inside the chat (turn beat), disclosure as a first system-style message. Note repo rule: AI label at publish, and no fake testimonials presented as real.

Gap: I did not research Ryanair or Liquid Death specifically.

---

## 7. Compliance flags from this research
- Text stories that are fictional but presented as real, "celebrity DM leaks", or fake customer testimonials conflict with our CLAUDE.md/AI-label rules and ad law. Label fiction clearly; skip celebrity "leaks".
- Reddit-story and Subway-Surfers-style mass production is exactly what YouTube's "inauthentic content" policy targets (research.md §6). One template, many near-identical videos = risk. Vary scripts, backgrounds, voices.

---

## 8. Open questions to settle by testing (not research)
1. Does voice + split-screen lift the chat video's 3 s / 10 s retention vs current silent version? (A/B same script.)
2. Which background pairs best with which story type — only our own graph can answer.
3. Hook flash-forward vs plain open for what-if.
4. Sends/shares per reach by chat angle on Instagram.

---

# Top 10 things to copy into our pipeline (ranked)

1. **Add voiceover to the chat videos** (Kokoro, a distinct voice per character, narrator for gaps). Highest expected gain, directly fixes "boring", reuses existing TTS + word timings.
2. **Conflict-first hook for chat videos:** open on the most inflammatory message (or a 0.3–0.5 s flash of the twist), then rewind; real conflict by bubble 3–4; 1–2 setup texts max.
3. **Split-screen layout stage:** top = chat/story, bottom = looping motion background, blur-fill fallback; match energy to story type. Use **our own** procedural/CC0 loops (three.js satisfying loops, marble runs, kinetic sand-style renders) rather than recorded games, to avoid copyright and "inauthentic" risk. Make it a plain function: `(top.mp4, bottom.mp4) -> 1080x1920.mp4`.
4. **Generate 3 hook variants per video** (LLM, scored on clarity/stakes/disruption/promise), render only the winner; log which pattern was used so Phase 2 retention data maps back to hook type.
5. **Flash-forward cold open for what-if videos:** 0.3–0.5 s of the impact frame with 1–3 word caption, then cut back to setup. Constant camera motion and a visual change every ~1–2 s.
6. **Sound layer as a code stage:** send/receive chimes + typing SFX on each bubble, whoosh on cuts, impact on hits, rising bed before the twist, music ducked under voice. Test sound-off and sound-on.
7. **Pacing rules as config:** bubble dwell 1.2–1.5 s (<8 words) or 2–3 s with typing indicator; length 25–45 s; every beat adds new info; twist not guessable at midpoint; ≤15 s clips optional loop mode (last line flows into first).
8. **Caption defaults:** 1–3 words (what-if) / 3–7 words (chat), bold sans, white + black stroke, key-word colour pop, placed centre/upper-middle, out of the bottom 25% / top 15%; mute-test the first 3 s automatically (render frame at 2.5 s and review).
9. **Series mode:** end chat video on a cliffhanger, auto-emit "Part 2" brief + pinned-comment text, 3–5 parts, one recurring character cast. This is the copyable form of Duolingo's lesson (recurring characters with an arc). Pick angles by target metric (sends → wrong-number/relatable-boss).
10. **Brand-in-the-story, not the ad:** product enters at the "turn" beat as a friend's recommendation, disclosure as first system-style message, AI label at publish; organic test first, boost the winners (Rhode pattern). Keep human review before publish per CLAUDE.md.

**Sources index** (all fetched/seen via search 2026-11-20): TechCrunch/Tubefilter on Shorts view counting; Tubefilter Reddit-stories article; OpusClip hook + caption guides; bulkdl dev.to hook engineering; influencers-time text-thread beats; GhostShorts text-video and split-screen guides; Clippie text-story guide; CapCut loop guides; vidIQ loop guide; Metricool 2025 campaigns; TechCrunch/The Drum/Axios on Duolingo; fal.ai model pages. Vendor-authored unless marked **[firm]**.
