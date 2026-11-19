# Plan — find which viral formats work, then build the pipeline for the winners

Written 2026-11-19. Research behind it: [research-formats-tools.md](research-formats-tools.md).

Principle: free tools first, pay only where nothing free is good enough. Explore with existing open-source studios; only build our own code for what they lack.

## Phase 0 — Decisions and setup (½–1 day)

**Decisions (proposed, Isaac to confirm):**
- [ ] **Language: English first.** Biggest audience = fastest signal; free voices (Kokoro, Chatterbox) are best in English, so $0; global viral formats copy over directly. Cantonese later: re-make the winning format in Cantonese, since a local angle is a real moat (what_if_hongkong: 53k followers in 3 weeks).
- [ ] **Targets: unofficial "spec ads" for real brands.** A spec ad is a fan-made, unofficial ad — itself a viral genre (Liquid Death Veo 3 spec, IKEA "exploding box", Nike Seedance spec all spread widely in 2025–26).
  - **IKEA** (main target): universal, meme culture (assembly pain, Allen keys, meatballs), fits almost every format.
  - **Liquid Death**: brand built on absurd/dark humour; audience expects weird content.
  - **Nothing Phone**: transparent design → exploded views, satisfying/ASMR shots; brand courts creators.
- [ ] Create one test Instagram account (Professional/Creator) and one test YouTube channel. Neutral name (not "ikea_official"), not your personal accounts.

**Spec-ad rules (non-negotiable):** caption says "Unofficial fan-made concept, not affiliated with <brand>"; AI label on; no real people or celebrity likeness; no copying a specific existing ad (the KFC spec was called out for that); no false product claims; take down if a brand asks.

**Setup (Claude, after approval):**
| Item | Difficulty | Time | Notes |
|---|---|---|---|
| HyperFrames skills | Easy | 10 min | Node 22+ ✓ (have 26.8.2) |
| claude-animation-skills | Easy | 15 min + ~1 GB voice models | Its installer links skills into `~/.claude/skills` (global) |
| OpenMontage | Medium | 30–60 min | Needs Node ≥ 26.12.1 → upgrade Node. Use a Python 3.12 venv (3.14 may break deps). Clone into `tools/` (git-ignored) |
| Pexels + Pixabay keys | Easy | 10 min | Free |
| fal.ai key + $30 credit | Easy | 5 min | Only paid item in Phase 1 |
| Instagram API posting | Medium | ~1 h | Meta developer app + professional account token. Can publish to your own account without app review |
| YouTube API posting | Easy to set up, **blocked** | — | Uploads from an unaudited API project are locked private. Manual upload until Google audits the project (apply in Phase 0, takes weeks) |

## Phase 1 — Make one video per viral format, no posting (week 1–2)

Not ads, not explainers: formats copied from accounts with millions of views, with the product inside the story. Before each one, OpenMontage's reference mode breaks down a top viral example of that format (hook, pacing, cuts, sound), so we copy what works, not guess.

| # | Viral format | Proven by | Our example | Tool | Cost |
|---|---|---|---|---|---|
| A | "What if" absurd scenario | Zack D. Films (29M subs), what_if_hongkong | "What if IKEA furniture assembled itself at 3 am?" | claude-animation-skills / OpenMontage | $0 |
| B | Fake text-message drama | high watch-time format on Reels | Texts between a guy and IKEA's lost Allen key | HyperFrames | $0 |
| C | Miniature world | @kookoai (14M plays), Haniverse (120M on one video) | Tiny city living inside a Liquid Death can | AI images + image-to-video | ~$2–3 |
| D | Object comes alive / transformation | IKEA "exploding box" spec | Flat-pack box explodes into a full room | fal Kling/Veo, first+last frame | ~$1–3 |
| E | POV time travel | @the_pov_lab (70M on one video), Chloe vs History | "POV: you're a Viking who finds IKEA" | AI images + image-to-video | ~$2–4 |
| F | Satisfying / ASMR loop, 8–15 s | glass-fruit cutting, "AI squish" trends | Cutting a glass Nothing Phone | fal image-to-video | ~$1 |
| G | Clay character micro-series | Clayrified (39.7M), Mr. Stretchy (26.9M) | Clay couple vs flat-pack furniture, ep. 1 | AI images + image-to-video | ~$2–4 |
| H | Cinematic spec commercial, 30–45 s | Liquid Death and Nike specs | Liquid Death horror-comedy spec | fal Veo/Kling + free music | ~$4–8 |

Free fallback for any paid row: Google Flow (~5 Veo clips/day) and Kling (~6 clips/day) free tiers, by hand.
Voice: Kokoro (free, English). Several formats (C, D, F) are music-only.

**Output:** 8 videos + a comparison sheet: time to make, cost, would-I-stop-scrolling score, manual fixing needed. Isaac picks the 4–5 to post.
**Budget:** ≤ $30.

## Phase 2 — Post and measure (weeks 2–4)

- Post the chosen formats on the test accounts: ~1 per day per platform, rotating formats.
- ≥ 3 videos per format before judging (one video is noise).
- Every post: human review first; AI label on (YouTube "altered or synthetic", Instagram `is_ai_generated=true`).
- Posting: Instagram via API (Claude publishes after Isaac says go). YouTube manual upload from a ready "upload pack" (video, title, description, tags) until the API audit clears.

**Measure per video (from platform analytics, copied into a sheet):**
| Metric | Tells you |
|---|---|
| % who stay past 3 s | Hook works |
| Average % watched | Content holds |
| Shares + saves per 1k views | People value it |
| Profile visits / link clicks / follows | Marketing effect — the one that matters most |

**Decision rule:** compare format medians, not single hits. Keep the top 1–2 formats.

## Phase 3 — Build the pipeline for the winners (week 5+)

- Turn the winning format into a repeatable pipeline: brief → topic list → script → render → review → publish.
- Reuse OpenMontage / HyperFrames pieces; write our own code only for the marketing layer (topic ideas from the brief, brand rules, product placement, posting, metrics).
- Then decide accounts: move the winning series to a real brand account (see below).

## Accounts: one test account per platform, not one per video type

- **Phase 1–2: one test account per platform, one topic, all formats.** The topic is "unofficial AI concept ads for brands you know" — one coherent niche even with 3 brands. Platforms group accounts by *topic and audience*, not by visual style, so mixing formats is fine; mixing unrelated topics is what confuses the algorithm.
- Separate accounts per format would each start from zero followers, spread the data thin, and many new accounts from one device/IP can get flagged as spam.
- Keep tests off any real brand account: failed experiments and an inconsistent look would stay on its profile.
- **Phase 3: once a format wins, give it a dedicated account** with one consistent series look (like what_if_hongkong: one format, one world).
- Later: Instagram Trial Reels (shown to non-followers only, publishable via API) are ideal for A/B tests, but need ~1,000 followers.

## Costs summary

| Phase | Cost |
|---|---|
| 0–1 | ≤ $30 (fal credits) |
| 2 | ~$0–20, depending on how many AI-motion videos get picked |
| Optional later | ElevenLabs ~$5/mo if free voices fail; YouTube posting service if the audit is refused |

## Next session — start here

Status 2026-11-19: research done, plan written, nothing installed yet.

Waiting on Isaac:
1. Confirm English + targets (IKEA main, Liquid Death, Nothing Phone).
2. Create test accounts: Instagram (Professional/Creator) + YouTube channel, neutral names.
3. Approve: Node upgrade to ≥ 26.12.1, HyperFrames, claude-animation-skills, OpenMontage installs.
4. Get free Pexels + Pixabay keys; fal.ai key + ~$30 credit (into `.env` via secret form).

Then Claude: run Phase 0 setup → first two free formats (A "what if", B text-message drama).
