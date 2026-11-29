# What makes shorts work: 23 videos watched (2026-11-20)

Method: yt-dlp pulled the top public YouTube Shorts per format, ranked by view count. For each one, ffmpeg made a contact sheet (8 frames in the first 2 s, then 16 across the rest) and counted cuts (scene threshold 0.12, rough because camera moves count too). Parakeet transcribed the audio with word times. Instagram and TikTok are not included (they need a login).

## The numbers

| Video | Views | Like % | Length | Shot length | Words/s | First line (0–4 s) |
|---|---|---|---|---|---|---|
| Zack D. Films, *The Vow of Silence* (fiction) | 15.1M | **6.0** | 81 s | ~4.8 s | 2.2 | "He wanted to confess, but he was too nervous." |
| Zack D. Films, *Tires That Won't Crush You* | 20.7M | 2.7 | 35 s | ~3.5 s | 2.9 | "She fell off her bike in front of a truck, which rolled right over her." |
| Zack D. Films, *How Food Companies Make You Eat More* | 15.0M | 4.2 | 55 s | ~2.6 s | 2.6 | "He made 45 versions of the same pasta sauce." |
| Kurzgesagt, *Deadliest Thing in Your Kitchen* | 5.3M | 3.7 | 67 s | ~4.5 s | 3.0 | "Something in your kitchen killed you." |
| Kurzgesagt, *World's Most Average Person* | 3.9M | 3.7 | 71 s | ~4.4 s | 2.9 | "Who's the world's most average person?" |
| Infographics Show, *What Happens When You Are Shot* | 3.0M | 3.5 | 29 s | ~1.5 s | 2.7 | "When you're shot, the bullet first creates a cavity…" |
| Dan Koe, *You Only Need One Hour* (talking head) | 0.34M | **7.4** | 44 s | one shot | 3.2 | "You only need one hour, 60 minutes to change your life." |
| MrBeast, *Flip a Coin, Win $30,000* | 1.2B | 0.8 | 46 s | ~0.5 s | 2.7 | "I'm about to surprise a college classroom." |
| Duolingo, *I'm feeling TREMENDOUS* | 8.2M | 2.2 | 9 s | ~0.5 s | song | Duo walking at camera, word-by-word bubbles |
| Ryanair, *buy your own plane* (stitch) | 0.6M | 0.9 | 6 s | ~0.6 s | 2.8 | Customer complaint clip, then the plane with a face answers |
| AI Bigfoot vlog, *Alien Arrival* (Veo-style) | 0.83M | 1.6 | 79 s | ~3.8 s | 1.8 | "I heard a big bang and now there's smoke over there." |
| AI street interview, *Titanic* | 0.96M | 1.5 | 61 s | ~6 s | 2.6 | "How do you feel about boarding the Titanic? They say it's unsinkable." |
| Marble run on an escalator (3D sim, no voice) | 17.7M | 0.1 | 127 s | ~10 s | 0 | Wide still shot, balls start dropping at 3 s |
| Roblox text-to-speech story (chat drama with voices) | 2.0M | 0.04 | 197 s | ~5 s | 2.1 | "Hey guys! … can I add my friend to the group chat? She's famous." |
| AI Fruit Love Island finale | 0.08M | 0.4 | 67 s | long | 0.9 | "And the winners of Fruit Love Island are…" |

Like % = likes ÷ views. Higher means people cared, not only watched. Dropped from the conclusions: *The Last Stand* (12M views) is a re-edit of a game cinematic, not original work, and *Leviathan* has no voice and is a single creature reveal.

## What the winners share

1. **The first sentence is a paradox, a stake or a threat.** "A truck rolled right over her" + "she stood up without a scratch." "Something in your kitchen killed you." "Win $30,000." It is spoken by second 3 and works without the visuals. None of the winners open on setup.
2. **Story first, explanation second.** Zack D. Films opens on the outcome, then goes back with "You see, earlier, a man saw…", then explains. The explainer is wrapped inside a mini story. Kurzgesagt runs a murder mystery: suspects one by one, the twist last, "Case closed!"
3. **Voice at 2.2–3.2 words per second, from second 0 to the end.** Every voiced winner talks the whole way through. No silent gaps.
4. **A new picture every 1.5–5 s, and the camera never stops.** Kurzgesagt and Zack hold shots for about 4.5 s, but something moves in every frame. The fast cuts (0.5 s) belong to real-footage MrBeast, Duolingo and Ryanair memes.
5. **Captions are 1–3 words, centred, in a small bold font.** Zack: white, mid-frame. Kurzgesagt: tiny, lower-middle, plus big rotated label tags on the key nouns ("SUGAR", "LIVER"). Infographics: big yellow upper-third text, with the title card held 0–2 s.
6. **One visual exaggeration that reads on mute.** A plane with a human face (Ryanair). A banana with eyes in jail (Kurzgesagt). A truck on rubber bladders (Zack). A bullet path through see-through organs (Infographics).
7. **The highest like rates come from stories with a twist or a personal "you" message**, not from spectacle. The Vow of Silence (6%) has a fiction twist ending. Dan Koe (7.4%) talks to "you". Spectacle like the marble run gets huge views and almost no likes.
8. **Brand accounts that win act like creators.** Duolingo and Ryanair use memes, trending sounds, self-mockery, a mascot with personality and 6–9 s videos made to loop. No product pitch.

## Why our two formats landed where they did

- **3D what-if (good):** already does #2, #4, #5 and #6. Missing: the paradox-first sentence (ours open on setup) and a twist or emotional ending (ours end on a gag).
- **Text drama (boring):** breaks #3 (no voice), #4 (only bubbles move) and #6 (no visual exaggeration). The Roblox story shows the fix: every character gets a voice and an avatar, and gameplay runs behind the chat. Same drama, now something to watch and hear.

## Formats to try next, ranked

| # | Format | Why it works | Can we make it now? | Brand angle |
|---|---|---|---|---|
| 1 | **"Something in your ___ killed you"** flat-vector murder mystery (Kurzgesagt) | Threat hook, suspects keep you guessing, "Case closed" payoff | **Yes**, `/kurzgesagt` skill + Kokoro | IKEA: "Something in your bedroom is ruining your sleep." Cloudroom: "Something in your codebase is costing you hours." |
| 2 | **Zack-style story with a twist** (fixed version of our A) | Paradox first line, flashback, emotional or twist ending | **Yes**, `/zach-d-films` | IKEA: "This dresser saved her life." The product is the reason for the twist. |
| 3 | **"What happens when…" 3D cutaway** (Infographics) | Big title for 2 s, 1.5 s shots, see-through 3D | **Yes**, three.js + `/breakdown` style | IKEA: what happens inside a flat-pack box in shipping. Cloudroom: what happens when you hit Run. |
| 4 | **Mascot meme, 6–9 s** (Duolingo / Ryanair) | Loops, trending-meme grammar, self-mockery | **Partly**: animated mascot yes, trending audio no (licensing) | A face on the product (a talking Billy bookcase, a smug cloud). Replies to real complaints. |
| 5 | **Chat drama with voices + gameplay** (Roblox TTS) | Voices and moving background fix the boredom | **Yes**: Kokoro voices + code-made obby/parkour loop + HyperFrames bubbles | Our B scripts, re-voiced |
| 6 | **AI character vlog** (Bigfoot) | Impossible character doing a mundane vlog, escalating each beat | **No**: needs Veo 3 / Kling via fal.ai (~$3–8 per video) | "Bigfoot builds a PAX wardrobe." "A robot's first day as a junior dev." |
| 7 | **Time-travel street interview** (Titanic) | Viewer knows the ending (dramatic irony), one joke per answer | **No**: needs Veo 3 via fal.ai | "Asking IKEA shoppers in 1958 about flat-pack." |
| 8 | **Satisfying 3D physics loop** (marble run) | Pure eye-candy, long watch time, low likes | **Yes**, three.js (a physics library would be a new dependency) | Best as the bottom panel for #5, not as a standalone |

Skipped: talking head (Dan Koe) and MrBeast stunts need real people. Their lessons (a "you" message, the stake in sentence 1) still apply to every format above.

## Copy into every script (checklist)

- Sentence 1 = paradox, stake or threat, spoken by 3 s.
- Outcome first, then "You see, earlier…", then the explanation.
- Voice the whole way through, 2.5–3 words/s.
- Something moves in every frame. New picture every 2–5 s.
- 1–3 word captions plus label tags on key nouns.
- One mute-readable visual exaggeration per video.
- End on a twist, an emotional beat or a callback ("Case closed"), not a fade.
- The product is part of the answer, never a closing ad card.

## Limits

- 23 videos, YouTube only, picked by view count, so survivorship bias. Instagram and TikTok are not covered.
- Cut counts are rough (camera moves count as cuts).
- Like % differs by audience and format. Use it to compare, not as a target.
