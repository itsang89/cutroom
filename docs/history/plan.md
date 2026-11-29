# Plan — find which viral formats work, then build the pipeline for the winners

Written 2026-11-19. Research behind it: [research-formats-tools.md](../research/research-formats-tools.md).

For the current reference-remake experiment and review history, see the [reel lab](reel-lab.md). This document records the original marketing plan.

Principle: free tools first, pay only where nothing free is good enough. Explore with existing open-source studios; only build our own code for what they lack.

## Phase 0 — Decisions and setup (½–1 day)

**Decisions:**
- [ ] **Language: English first.** Biggest audience = fastest signal; free voices (Kokoro, Chatterbox) are best in English, so $0; global viral formats copy over directly. Cantonese later: re-make the winning format in Cantonese, since a local angle is a real moat (what_if_hongkong: 53k followers in 3 weeks).
- [x] **Targets (decided 2026-11-19): unofficial "spec ads" for two brands, same formats for both.** A spec ad is a fan-made, unofficial ad — itself a viral genre (Liquid Death Veo 3 spec, IKEA "exploding box", Nike Seedance spec all spread widely in 2025–26).
  - **IKEA = the control.** Physical, universal, meme culture (assembly pain, Allen keys, meatballs), fits every format. If a format fails here, the format or the pipeline is the problem.
  - **Cloudroom = the real test.** AI/dev software: abstract and hard to show, the same problem as Isaac's real niche (finance, trading, tech, AI). A format that works here should transfer. Ask David (Cloudroom founder) before posting any Cloudroom video.
  - **Next target: Isaac's own project (LumiX AI Multi-Strategy-Lab)**, once it has something public to point at (scoreboard page or waitlist). Needs Hector's OK and "paper trading, not financial advice" on every video.
  - Dropped: Liquid Death, Nothing Phone (two targets are enough to compare physical vs software).
- [x] **No posting in the first round.** Generate, review side by side, then pick what to post. Own taste is only a rough filter; real views decide in Phase 2.
- [ ] Create one test Instagram account (Professional/Creator) and one test YouTube channel before Phase 2. Neutral name, not your personal accounts.

**Spec-ad rules (non-negotiable):** caption says "Unofficial fan-made concept, not affiliated with <brand>"; AI label on; no real people or celebrity likeness; no copying a specific existing ad (the KFC spec was called out for that); no false product claims; take down if a brand asks.

**Setup.** Done 2026-11-19:
- Node 26.13.1 via nvm (`.nvmrc` in repo root). Your default `node` on PATH (Hermes-managed 26.8.2) was left alone, so run `nvm use` in this repo first.
- Three repos cloned into `tools/` (git-ignored, ~1.8 GB).
- Skills linked into this project only (`.claude/skills/` → `tools/`, git-ignored): the 11 claude-animation-skills plus the 6 HyperFrames core skills. Nothing global.
- OpenMontage `make setup` done (Python 3.12 `.venv`, Remotion composer, piper-tts, HyperFrames CLI check passed).
- Animation kit (`tools/claude-animation-skills/kit`): three.js, Playwright Chromium, GSAP, Kokoro voice + Parakeet word timings in `kit/.venv` (Python 3.12).
- Gotcha: Playwright 1.49's own installer hangs while unzipping on this Mac. Its browsers (`chromium-1148`, `chromium_headless_shell-1148`, `ffmpeg-1010` in `~/Library/Caches/ms-playwright`) were fetched with curl and unpacked with `ditto`. Do the same if it ever needs reinstalling.
| Item | Difficulty | Time | Notes |
|---|---|---|---|
| HyperFrames skills | Easy | 10 min | Node 22+ ✓ (have 26.8.2). `npx hyperframes skills update` installs the core skills globally |
| claude-animation-skills | Easy | 15 min + ~1 GB voice models | Its installer links skills into `~/.claude/skills` (global) |
| OpenMontage | Medium | 30–60 min | `make setup` in `tools/OpenMontage`: local `.venv` (uv, Python 3.12), `npm install` for its Remotion composer, piper-tts. Composer needs Node ≥ 26.12.1 → upgrade Node first |
| Pexels + Pixabay keys | Easy | 10 min | Free. Mostly for IKEA stock shots; optional |
| fal.ai key + $30 credit | Easy | 5 min | Only paid item in Phase 1 |
| Instagram API posting | Medium | ~1 h | Meta developer app + professional account token. Can publish to your own account without app review |
| YouTube API posting | Easy to set up, **blocked** | — | Uploads from an unaudited API project are locked private. Manual upload until Google audits the project (apply in Phase 0, takes weeks) |

## Phase 1 — Make each viral format for both targets, no posting (week 1–2)

Not ads, not explainers: formats copied from accounts with millions of views, with the product inside the story. Before each one, OpenMontage's reference mode breaks down a top viral example of that format (hook, pacing, cuts, sound), so we copy what works, not guess.

| # | Viral format | Proven by | IKEA (control) | Cloudroom (real test) | Tool | Cost per video |
|---|---|---|---|---|---|---|
| A | "What if" absurd scenario | Zack D. Films (29M subs), what_if_hongkong | "What if IKEA furniture assembled itself at 3 am?" | "What if your AI agents went on strike?" | claude-animation-skills / OpenMontage | $0 |
| B | Fake text-message drama | high watch-time format on Reels | Texts between a guy and IKEA's lost Allen key | "Me vs my 5 AI agents" group chat at 2 am | HyperFrames | $0 |
| C | Miniature world | @kookoai (14M plays), Haniverse (120M on one video) | Tiny city living inside a flat-pack box | — (needs a physical object) | AI images + image-to-video | ~$2–3 |
| D | Object comes alive / transformation | IKEA "exploding box" spec | Flat-pack box explodes into a full room | — | fal Kling/Veo, first+last frame | ~$1–3 |
| E | POV time travel | @the_pov_lab (70M on one video), Chloe vs History | "POV: you're a Viking who finds IKEA" | "POV: a 1999 programmer sees AI agents code" | AI images + image-to-video | ~$2–4 |
| F | Satisfying / ASMR loop, 8–15 s | glass-fruit cutting, "AI squish" trends | Cutting a glass IKEA lamp | — | fal image-to-video | ~$1 |
| G | Clay character micro-series | Clayrified (39.7M), Mr. Stretchy (26.9M) | Clay couple vs flat-pack furniture, ep. 1 | Clay dev and their tiny robot agents, ep. 1 | AI images + image-to-video | ~$2–4 |
| H | Cinematic spec commercial, 30–45 s | Liquid Death and Nike specs | IKEA horror-comedy spec | Cloudroom "agents work while you sleep" spec | fal Veo/Kling + free music | ~$4–8 |

Order: A and B for both targets first (4 videos, $0). Then the paid rows, chosen after comparing those 4.

Free fallback for any paid row: Google Flow (~5 Veo clips/day) and Kling (~6 clips/day) free tiers, by hand.
Voice: Kokoro (free, English). Several formats (C, D, F) are music-only.

**Output:** up to 13 videos (8 IKEA + 5 Cloudroom) + a comparison sheet: time to make, cost, would-I-stop-scrolling score, manual fixing needed. Isaac picks the 4–5 to post.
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

- **Phase 1–2: one test account per platform, one topic, all formats.** The topic is "unofficial AI concept ads for brands you know" — one coherent niche even with 2 brands. Platforms group accounts by *topic and audience*, not by visual style, so mixing formats is fine; mixing unrelated topics is what confuses the algorithm.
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

## Round 2 (2026-11-20) — formats chosen from watched shorts

From [research-reels-watched.md](../research/research-reels-watched.md). Recipes: [pipelines.md](../workflows.md), code in `workflows/`.

| Format | IKEA video | Self-score |
|---|---|---|
| A2 3D story with a twist (`workflows/3d-story`) | `runs/3d-story/2026-11-20-A2-ikea` | 7.5 |
| B2 voiced chat + gameplay (`workflows/voiced-chat`) | `runs/voiced-chat/2026-11-20-B2-ikea` | 8 |
| I flat-vector murder mystery (`workflows/flat-mystery`) | `runs/flat-mystery/2026-11-20-I-ikea` | 7 |

Next: Isaac reviews the three; winners get a Cloudroom version from the same template.

## Next session — start here

Status 2026-11-19: targets decided (IKEA control + Cloudroom real test, no posting yet). Phase 0 setup done (see Setup above).

Next (Claude): format A ("what if", `/zach-d-films`) and B (text drama, HyperFrames) for IKEA and Cloudroom: 4 videos, $0, into `runs/<workflow>/<run-id>/`. Then side-by-side review with Isaac.

Waiting on Isaac, not blocking the first 4 videos:
1. Later, for paid formats: fal.ai key + ~$30 credit; optional Pexels + Pixabay keys. Via the Cloudroom secret form, one key per form.
2. Before Phase 2: create test accounts; ask David before posting Cloudroom videos; apply for the YouTube API audit.
