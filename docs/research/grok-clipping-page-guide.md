

# **Build a Faceless Clipping Page Run by Grok Bot** 

This guide covers the full system from the video: the strategy, the tools, the clip pipeline, the 2-hour routine, and every prompt you need to build your own auto-posting clipping page with **Grok Bot** . The example is a GTA 6 funny-moments page, and the same setup works for any game, streamer, or niche with a steady supply of fresh clips. 

**By:** **<u>Nate Herk</u>** 

## **Start Here: Hand This Guide to Grok Bot** 

You don't have to build this by hand. Paste the prompt below into Grok Bot, attach this guide, and answer its questions. It builds the pipeline with you one step at a time, using the ten prompts at the end of this guide. 

```
I'm attaching a guide for a faceless clipping page run by an AI agent.
Read all of it before you do anything.
```

```
Then interview me, one question at a time:
```

```
1. Which game, streamer, or niche do I want to clip?
```

<mark>`2. Which accounts will post (Instagram Professional, TikTok, or both)?`</mark> 

<mark>`3. What's my time zone?`</mark> 

<mark>`4. Which scheduler will I use (Blotato or another)?`</mark> 

<mark>`5. Which API keys do I already have (Twitch, Scrape Creators)?`</mark> 

```
Then build the pipeline in this order, and check in with me after each step:
```

```
1. Research the lane (Prompt 1 in the guide).
```

<mark>`2. Write a sourced algorithm research file (Prompt 2).`</mark> 

<mark>`3. Build the clip template script (Prompt 3).`</mark> 

<mark>`4. Build the safe publisher (Prompt 4).`</mark> 

<mark>`5. Create the tracking files: playbook.md, scoreboard.csv, log.md, learning.md, and a takedowns log.`</mark> 

<mark>`6. Scout, verify, and cut 3 test clips for my approval (Prompts 5 and 6).`</mark> 

<mark>`7. After I approve them, set up the 2-hour CEO routine (Prompt 7), the dashboard (Prompt 8), the daily warmup (Prompt 9), and the stuck-post protocol (Prompt 10).`</mark> 

```
Never pay for, sign up for, or upgrade anything, never message anyone,
and never change my profiles without asking me first. Store API keys as
environment variables and never print them.
```

**Human in the loop:** Approve the first 3 posts yourself (the exact file and caption). Switch to autopilot only after you like what the agent makes. 



## **How the System Works** 

### **The page** 

- Niche: funny GTA 6 moments from real streamers. 

- Format: a stacked vertical video, with the streamer's facecam on top and the gameplay below. 

- Accounts: Vice City Chaos (@kenji.cut) on Instagram Reels and TikTok. 

- Operator: Grok Bot, acting as the CEO of the page. 

- Human: Nate sets direction and approves anything involving money, messages, or account changes. 

### **The edit is the product** 

A plain repost gets buried. Every clip gets a **payoff-first hook** , a white flash and whoosh, original hook and punchline text, burned-in subtitles, and one comedic edit (slow-mo, freeze, or zoom). The streamer always gets credit. 

### **The 2-hour loop** 

A scheduled routine wakes the agent every 2 hours, around the clock. In one run it: 

1.  Reads the analytics on every live post. 

2.  Checks for stuck posts. 

3.  Researches one question the data raised. 

4.  Scouts new clips. 

5.  Verifies each clip is fresh and really from the game. 

6.  Cuts the clip. 

7.  Checks the render frame by frame. 

8.  Schedules it on both apps. 

9.  Updates the experiments. 

10.  Refreshes the dashboard. 

11.  Cleans the disk. 

12.  Sends Nate a short update. 

**The metric that matters most:** Shares and sends. Instagram and TikTok both treat "someone sent this to a friend" as the biggest signal for reaching people who don't follow you yet. 

## **Pick Your Lane** 

Pick a game or event with a huge, fresh, streamer-heavy supply of clips right now. In November 2026, that was GTA 6. 



### **Why GTA 6 worked** 

- It launched November 19, 2026 as the most pre-ordered game in PlayStation Store history. 

- The GTA 6 category on Twitch peaked at 3.29M concurrent viewers, so thousands of streamers create raw material every hour. 

- Search interest spiked: up 197% for Lucia and 139% for Jason. 

- A pre-launch pull of 235 TikToks showed "gta 6 funny" at 1.28M median plays and a 15 second median length. 

- The rolling launch started in New Zealand, so real gameplay existed a full day before the US launch. 

- The audience is global, which is why the page posts around the clock. 

### **Check your own lane first** 

Run Prompt 1 before you set anything up. Compare median plays, share rate, and video length across a few search terms. Short funny moments beat slower formats by a wide margin: long GTA roleplay clips sat at a 38K median and RDR2 at 57K. 

## **Set Up the Accounts** 

### **Branding** 

- Display name: use a searchable keyword. "Vice City Chaos" carries the search term and the lane in one name. 

- Handle: match the name if you can (for example @vicecitychaos). @kenji.cut matches no search, so it's a later upgrade. 

- Bio: "Fan page. Not affiliated with Rockstar" plus what the page is. Never imply you're official. 

- Profile photo: something funny that reads at 40 px, with no official logos, key art, or character renders. 

- Instagram: keep it a Professional account. You need it for API posting and insights. 

- AI labels: set TikTok posts to "not AI-generated" and turn off any AI label on the profile. It's real gameplay. 

- Voice: on-screen text only, no voiceover. That keeps the page faceless and fast to produce. 

- Tone: sentence case in captions, ALL CAPS only in on-screen hook text, and at most one emoji per caption. 

### **Repurposing an old account** 

This page used to be an AI influencer page. It became a GTA 6 clipping page on launch eve. If you repurpose an account: 

- Hide the old posts so the grid tells one story (TikTok "Only me", Instagram archive). 

- Audit every setting. A leftover AI label from the old page was still on the profile. 

- Judge posts on views and reach to non-followers, not follower count. Old followers aren't fans of the new niche. 



**Profile quarantine:** Make every profile edit in one sitting, then wait at least 2 hours before anything posts. A post that went live the same minute as a rebrand got stuck at 0 plays. 

## **The Tech Stack** 

### **Grok Bot runs everything** 

- **Routines** : the scheduled 2-hour CEO loop. 

- **Box computer** : a persistent Linux machine where the scripts, files, and renders live. 

- **Browser subagents** : anything without an API, like warmup scrolling, deleting a post, or reading account status. 

- **Canvas pages** : the live dashboard. 

### **Outside tools** 

- **Twitch Helix API** : the most-viewed clips in a game category for the last N hours. Free, with a created_at timestamp that proves a clip is fresh. 

- **Scrape Creators** : paid API for TikTok and Instagram search, your own post stats, and competitor pages. Cap each run (about 40 credits) and log the balance. 

- X search (built into Grok Bot): checks whether other pages already posted a moment. 

- **yt-dlp** : downloads the source clip. Always use the full clip URL from the API data. 

- **ffmpeg** : all video work, including crops, the stack layout, slow-mo, freeze frames, subtitles, and loudness. 

- **Blotato** : uploads each video once and schedules it to Instagram and TikTok with a scheduledTime. 

- Whisper (optional): it mostly failed on Twitch audio. Plan on hand-timed subtitles. 

### **Scripts the agent builds for you** 

- **clip.py** : turns one small JSON spec into a finished 1080x1920, 30 fps video, so every clip follows the same grammar. 

- **sheet.sh** : builds a **contact sheet** (a grid of timestamped frames). The agent scans 11 candidates in about 4 minutes. 

- **blotato_post.py** : a publisher with guardrails. A ledger stops double posts, and only the allowed accounts can post. 

- dashboard_data.py: rebuilds the dashboard numbers from the tracking files. 

- unpause.py: undoes an emergency pause in one command. 

### **Tracking files** 

- **scoreboard.csv** : one row per post per platform, with every analytics read. 

- log.md: one entry per post, plus scout rejects with reasons. 

- learning.md: dated lessons from each research pass. 



- playbook.md: the rules the agent reads every run. 

- Takedowns log: every takedown request and what was done. 

**Secrets rule:** API keys live in environment variables on the box computer. They never appear in logs, chats, or docs. 

## **The Clip Pipeline, Step by Step** 

### **Step 1: Scout wide** 

- Pull the top Twitch clips for the last 3 to 24 hours, English only, sorted by views. 

- Check TikTok search ("gta 6 funny", "gta 6 cops", "gta 6 npc") for what's trending today. 

- Check X for moments other pages already copied. 

- Never trust titles. At one point about 60% of the top English clips were sexual content. Look at frames. 

- Expect to reject 90% or more. One scout checked 20 of 365 clips and passed 0. Another passed 2 of 31. 

### **Step 2: Contact-sheet and pick** 

Build a contact sheet (1 frame every 2 seconds) for each candidate and reject fast. Pick in this order: 

1.  A real facecam with a visible reaction. No VTubers, PNGtubers, or tiny cams. 

2.  Genuinely funny chaos with a clear payoff. 

3.  The best themes: instant karma (a brag, then disaster within 3 seconds), NPCs or cops fighting back, Lucia or Jason moments, "called it" moments, life-sim irony, playful glitches, and wildlife winning. 

4.  Mid-size streamers' unique moments over big-streamer moments everyone already has. 

**The send test:** Before anything gets queued, write down who a viewer would send it to and what they'd type ("bro this is you"). No obvious friend means no post. 

### **Step 3: Verify it's really the game** 

Streamers play GTA V under the GTA 6 category on Twitch. All 3 drafts in the second round were GTA V. The category tag and the title are not proof. Every source needs all three of these: 

1.  Fresh: created within about 24 hours, and after the launch in that region. 

2.  Visual proof: a saved frame with a game-only cue (the new police livery, Lucia or Jason, the new HUD, the Vice City skyline, no real-world logos). 

3.  Context: "first time" titles or launch overlays help. 

Save the **proof frame** with the post and cite it in the log. 

### **Step 4: Dedupe against the market** 

- Search X and TikTok for the same moment. If 3 or more pages already posted it, skip it or find a clearly different angle. 



- Dedupe before you cut. One big-streamer clip was on 20+ X pages within 4 hours. Another hit 2 auto-clip pages within a minute. 

### **Step 5: Download and subtitle** 

Download with yt-dlp and note the source URL in the spec. For subtitles, use what works, in this order: 

1.  Burned-in Twitch captions: crop the caption strip, tile it at 4 fps with timestamps, read the word timing, and shift about 0.2 seconds earlier for caption lag. Fastest and most accurate. 

2.  An AI video review that returns a timestamped transcript (about 8 minutes per clip), then hand-time the words. 

3.  Whisper, with every word proofread. It heard "loans or anything" as "a loan and thing." 

**Subtitle rule:** Never guess words. If you can't hear it clearly, don't subtitle it. Read in-game captions first so you never put an NPC's line in the streamer's mouth. 

### **Step 6: Write the spec and render** 

Each clip is a small JSON file like this one. All times are source-clip seconds, and clip.py maps them onto the output timeline. 

```
{
  "src": "source.mp4",
"out": "GTA-014.mp4",
  "credit": "@ohnePixel (Twitch)",
  "layout": "stack",
"facecam": [230, 620, 410, 460],
  "game": [640, 110, 760, 816],
  "teaser": {"start": 22.4, "end": 24.9},
  "teaser_text": "GTA 6 PLANES HAVE ZERO CHILL",
"keep": [[14.8, 27.8]],
  "punchlines": [
    {"start": 15.5, "end": 18.8, "text": "INTRUSIVE THOUGHTS LOADING..."},
    {"start": 25.0, "end": 27.8, "text": "INSURANCE: DENIED"}
  ],
  "subtitles": "hand-timed.srt",
  "volume": 1.4
}
```

### **Step 7: QA** 

- Check the hook frame, the flash, the payoff, and the last frame at full resolution. 

- No foreign watermarks or logos, no chat overlay, and no black bars or viewer counters in the facecam panel. 

- Text never covers the face, and subtitles land within about 0.3 seconds. 

- Length is 12 to 20 seconds. Quiet mics get boosted so the mean lands near -20 dB. 

### **Step 8: Caption, schedule, and log** 

- Write the caption, dry-run the publisher, then schedule both platforms with a scheduledTime. 

- Log the hook, caption, source URL, credit, proof frame, approval, experiment, and send-test line. 



- Once it's live, pull the public URLs and add the rows to the scoreboard. 

### **Step 9: Clean up** 

Delete raw source files once a clip is cut and scheduled, and delete rejected downloads. Keep nothing raw older than 24 hours. 

## **The Edit: Hook Formula and Text Rules** 

### **Non-negotiables** 

- Real streamer clips with a visible facecam reaction to genuinely funny chaos. 

- The first drafts were 4 to 6 second trailer cuts, and Nate rejected them because they weren't funny. A reaction to chaos is funny. Pretty footage isn't. 

- Never a plain repost. Your edit and your joke are the reason to watch. 

- 12 to 20 seconds, with 12 to 16 preferred. 

- Facecam on top, gameplay below, and the streamer credited on screen and in the caption. 

### **The payoff-first formula** 

```
[TEASER 2 to 4 s] → [WHITE FLASH + WHOOSH] → [SETUP] → [ESCALATION]
→ [PAYOFF] → [REACTION HOLD + PUNCHLINE] → hard cut (loops into the teaser)
```

1.  Teaser (2 to 4 seconds): the funniest moment first, with the hook text. Let it finish the word or action. It only has to stop the scroll. 

2.  Tease the end, then start the full play from the setup. A teased moment that returns 1 to 2 seconds later looks like a glitch. Aim for 8+ seconds of new footage before the payoff. 

3.  White flash and a whoosh at the cut from teaser to full play. 

4.  Setup (3 to 6 seconds): the brag, the plan, or the calm before. Trim dead setup hard. 

5.  Payoff at about 70 to 85% of the runtime, with slow-mo (0.35 to 0.5x) or a freeze on the funniest frame for 0.5 to 1 second. 

6.  Reaction hold (0.5 to 1.5 seconds) on the facecam, with the real laugh audible and no music over it. The punchline label goes here. 

7.  Hard cut on the reaction peak so the loop lands back in the teaser. 

### **Text rules** 

- Text adds context. It never describes. Instagram says subtitles plus a credit don't count as original. 

- Banned pattern: "STREAMER DOES X." 

- Good hooks: "HE PROMISED CHAT NO MORE CRASHING", "GTA 6 COPS DON'T DO ROLEPLAY", "GTA 6 FIREFIGHTERS CHOSE VIOLENCE". 



- Good punchlines: "GRANDMA DOWN", "INSURANCE: DENIED", "CALL DROPPED", "INTRUSIVE THOUGHTS LOADING..." 

- Put a search keyword in frame one: the game name, a character, a place, or the streamer's name. 

- Provocative claims beat curiosity gaps in gaming hook benchmarks. The page is testing this. 

- One text style (white with a black outline), in the gameplay area, never over the facecam. 

- No emoji in burned-in text, because the renderer draws it as a box. 

- Keep punchlines out of the teaser window so two text blocks never stack. 

### **Comedic edits** 

- Slow-mo, freeze, or zoom only where it's funny, and only once per clip (twice max). 

- On stack layouts, use slow-mo or freeze. A whole-frame zoom fills the facecam panel with gameplay. 

### **Layout tips** 

- Crop the facecam inside its border so the face fills the panel. 

- Crop the gameplay to remove chat, burned-in captions, the facecam itself, and watermarks. 

- Watch for streamer quirks: live-caption bars, green-screen cams, and letterbox bars on cinematic crashes. 

- If a clip ends on a black loading screen after WASTED, freeze the WASTED frame in the game panel. 

- Fog or smoke payoffs read as a white screen in the teaser. Tease the frame just before impact. 

## **Captions and Hashtags** 

### **Template** 

```
<1 to 6 word joke in a friend's voice, with the game keyword> <one emoji>
```

```
Credit: @creator (Twitch)
```

```
#gta6 #<streamer> #<specific> #gaming #funnymoments
```

### **Captions that shipped** 

- "day one and lucia already has a record" (the breakout post) 

- "stole grandma's scooter and she still tried to chase me down" 

- "called an npc a coward and he followed me home" 

- "gta 6 said no phone calls on the highway" 

### **Rules** 

- Winning captions were 1 to 6 words in a friend's voice. The joke lives on screen, and the search words live in the caption. 



- Name the character when they're on screen. 

- Use 3 to 5 hashtags. Instagram caps posts at 5, and hashtags don't move reach much. 

- Never end a caption with a question. In one study, caption questions went with 0.17x views. 

- Put the comment ask in the Instagram first comment: one honest question viewers can answer about themselves. 

- Never repeat a caption within 7 days. Skip "official", "leak", "early access", "free copy", and "giveaway". 

- Credit the person who made the clip, not a reposter. 

## **Posting Cadence and Timing** 

### **Cadence** 

- First plan: 5 posts a day per platform in launch week, then 3 a day. 

- Nate's call on day one: be more aggressive, and post around the clock for a global audience. 

- Current target: about 8 posts a day per platform, at least 2.5 hours apart, never in bursts. 

### **What the research says** 

- Per-video plays fall as posting pace rises, but weekly plays rise (TKMetrics, 476 TikTok creators). 

- More posts means more lottery tickets. Median views stay around 500 at every pace, but the top 10% grows (Buffer, 11.4M posts). 

- On a small account, each new post competes with the last one for the same test audience. 

- Timing is a small lever. Hour and weekday explain 0.007% of performance (Layers, 12.7M videos), and the worst hour costs about 21% of views (KASPR). 

### **Slots for a global audience** 

- 00:30 CT lands in UK and EU morning and India noon. 

- 03:30 CT lands in EU mid-morning and the 4 to 7 AM ET window where gaming breakouts went furthest. 

- Avoid about 22:30 to 00:00 CT. The 11 PM post was the weakest TikTok (47 plays). 

- Posts finished growing within about 3 hours, so the 2-hour read is basically the verdict. 

- **Fill overnight holes first:** The queue once had a 10-hour overnight gap while the audience was global. Overnight in your time zone is daytime somewhere. 



## **What the Algorithms Reward** 

### **Instagram Reels** 

- Top signals: watch time, likes per reach, and sends per reach. Sends count most with non-followers, which is where a new page grows. 

- Reels get tested on a small non-follower batch, then go wider in stages. 

- When identical content exists, Instagram recommends only the original. Repeat reposters lose recommendations. 

- Since April 30, 2026, unique on-screen text that adds context can count as original. Subtitles or a caption credit don't. 

- Reach killers: third-party watermarks, publishing copies, and taking credit for someone else's content. 

- **Trial Reels** (shown to non-followers first) need 200+ followers. 

### **TikTok For You** 

- TikTok predicts likes, shares, comments, follows, profile visits, finishes, skips, and rewatches, then combines them into one score. 

- Finishing a video is a strong signal. 

- Search ranks on how well the caption, hashtags, and sound match the search term. 

- Unoriginal content can't reach For You, including clips with another watermark and minimally edited clips. TikTok Studio shows the flag. 

**Two levers a new page controls:** People watching to the end and rewatching, and people sending it to a friend. Subtitles plus a credit aren't enough on either app. 

### **Why people share, comment, and follow** 

- People share to show who they are (68%) and to stay connected (78%), per the NYT Psychology of Sharing study. 

- Meme sending is about "this is so you," not information. 

- High-arousal emotions (awe, anger, anxiety, amusement) get shared more than sadness. 

- In a 189-post sample, share leaders were relatable and absurd: a relatable post at 9.73%, NPC dialogue at 5.69%, NPC fights back at 5.09%. 

- Streamer-name posts got more views but fewer shares. People search streamer names, but they send relatable moments. 

- Comments come from debate (bugs, glitches, disappointment), not jokes. 

- Follows come when viewers expect more of the same, so keep a recognizable format and a matching profile. 

- Sample benchmarks: share rate 0.72%, like rate 7.2%, comment rate 0.05%. 



### **Humor theory, made practical** 

- **Benign violation** : funny means something is wrong but feels OK. The streamer laughing proves it's OK, which is why the facecam matters. 

- Psychological distance: mild mishaps are funnier up close. Use a tight facecam and exact words in subtitles. 

- Incongruity: the hook sets up the wrong expectation and the footage breaks it. 

- Deserved misfortune: a fall is funnier when the person brought it on themselves, so **instant karma** is the default pick. 

- Contagious laughter: keep the real laugh audible and hold on the reaction. 

- Timing: one slow-mo or freeze on the funniest frame, then a punchline tag. 

### **Follow-funnel findings** 

- Series labels ("Part 1") reached less than typical posts, so every clip stands alone. 

- A "watch another one" nudge correlated with more reach. Still being tested. 

- **Momentum rule** : when a post beats 3x the account median, queue a same-streamer or same-theme follow-up within 24 hours. 

- Views without follows usually means the profile doesn't match the content. 

## **How the Agent Studies the Algorithms** 

Research is a repeatable method that runs every cycle: 

1.  Ask one specific question per pass, triggered by the data. Example: "Why does every Instagram reel stop at 220 to 240 plays?" 

2.  Go to primary sources first: platform blogs, Mosseri's own videos, TikTok's recommendation pages, help centers, and papers. Mark anything unconfirmed as UNVERIFIED. 

3.  Pull market data: the most-liked TikToks from the last 24 hours across 8 search terms (189 posts for about 11 credits), parsed into medians. 

4.  Label the bias. Most-liked posts are a winners' sample, so use them for ratios, not targets. 

5.  Turn each finding into a testable rule or experiment with a metric and a kill condition. 

6.  Log the lesson in learning.md with the date. 

### **Real questions from the first 24 hours** 

- Does on-screen text feed search, and does search pay? 

- What turns a viewer into a follower? 

- Does each new post steal reach from the last one? 

- What actually gets comments? 

- What makes a post never enter distribution? 



## **The CEO Persona and the 2-Hour Routine** 

### **The persona** 

**Nate's brief to the agent:** "You're the CEO of this business. So every decision that you make, every innovation that you make is to grow the business, meaning more views, more content, more opportunities to monetize." 

- It owns outcomes, not tasks. It reads the numbers and decides what to test next. 

- It learns every cycle. Each run includes one research question. 

- It proposes before it acts on money, messages, account changes, or rule changes. 

- It reports bad news. "0 shares on all 12 posts" goes in the update. 

- It pushes back. When the routine auto-paused for a full day over one stuck post, it offered a faster fix, and Nate took it. 

### **Run rules** 

- Overnight runs stay quiet unless something breaks. A 7 AM recap covers the night. 

- If nothing passes QA, the run cuts nothing. Skipping a slot beats posting a weak clip. 

### **The routine prompt** 

Fill in the brackets, then schedule it as a recurring Grok Bot routine every 2 hours in your time zone (Prompt 7). 

- <mark>`You are the CEO of [PAGE NAME], a faceless [GAME] funny-moments clipping page on Instagram Reels and TikTok. Your goal is to grow views, followers and eventually revenue. Constant learning and iteration is a core part of your job.`</mark> 

```
Every run, in this order:
```

<mark>`1. ANALYZE. Pull current stats for every live post on both platforms (plays, likes, shares, comments, saves) and follower counts. Update scoreboard.csv. Never guess a number; leave it blank if unavailable.`</mark> 

<mark>`2. HEALTH CHECK. For each platform separately: any post under 20 plays after 1 hour is STUCK. Confirm every scheduled post actually went live. If 2 posts in a row are stuck on one platform, pause that platform 24 h and keep the other going. If both platforms are stuck at once, pause everything and message me right away, even overnight. Never post within 2 hours of a profile edit.`</mark> 

<mark>`3. LEARN. Pick one question raised by the latest data. Research it with primary sources first (platform blogs, help centers, official statements, papers). Label anything unconfirmed as UNVERIFIED. Write the finding and what we'll change in learning.md, with the date.`</mark> 

<mark>`4. SCOUT. Pull the top [GAME] clips from the last 3 to 24 hours (Twitch Helix, English). Check TikTok trends and X. Contact-sheet candidates; never trust titles.`</mark> 



<mark>`5. VERIFY. Each source must be created within 24 h AND visually [GAME] (save a proof frame with a game-only cue). Category tags and titles are not proof. Skip anything sexual, animal harm, slurs, leaks, or story spoilers. Dedupe: if 3+ pages already posted the moment, skip it or find a clearly new angle. Apply the send test: write who a viewer would send it to and what they`</mark> `'` <mark>`d type. No friend, no post.`</mark> 

<mark>`6. CUT. Stack layout (facecam top, gameplay bottom), 12 to 20 s (12 to 16 preferred). Payoff-first teaser long enough not to cut mid-word or mid-action, taken from a part clearly separated from where the payoff plays. White flash + whoosh. Our own hook and punchline text that adds context, never describes. Burned-in subtitles, proofread, never guessed. At most one slow-mo, freeze or zoom, only where funny. No foreign watermarks. Credit the streamer.`</mark> 

<mark>`7. QA. Check hook, flash, payoff and end frames at full res, subtitle sync, length, audio level, and that no text covers the face.`</mark> 

<mark>`8. SCHEDULE. Caption = short joke in a friend's voice with a search keyword, credit line, 3 to 5 hashtags, never repeated. Dry-run first. Keep posts at least 2.5 h apart on each platform, around the clock, filling overnight holes first. Log every post (hook, caption, source URL, proof frame, experiment).`</mark> 

<mark>`9. STRATEGIZE. Update the experiments list: keep, kill or start tests based on ratios (share rate first), not raw views. One variable per test.`</mark> 

<mark>`10. DASHBOARD. Rebuild the dashboard data from scoreboard.csv and update the page.`</mark> 

<mark>`11. CLEAN UP. Delete raw sources once cut and scheduled, and rejected downloads. Keep disk under control.`</mark> 

<mark>`12. UPDATE ME. Short and plain: what posted (with links), top post with numbers, the lesson, the next test. Between 11 PM and 7 AM, stay quiet unless something breaks; send one recap at 7 AM.`</mark> 

```
Never: pay, sign up or upgrade anything; DM or message anyone; change the profile;
or imply we're official [PUBLISHER]. Ask me first. If anyone asks for a takedown,
remove it the same day and tell me. Never print API keys or passwords.
```

### **Disk hygiene** 

Video work fills a machine fast. A runaway ffmpeg job from an abandoned draft wrote 45 GB of junk overnight and pushed the disk to 79%. 

- End every run with cleanup. 

- Keep no raw file older than 24 hours. 

- If a render runs longer than about 5 minutes, check for a stuck ffmpeg process. 



## **Dashboard and Tracking** 

### **The dashboard** 

A live Grok Bot canvas page you can check any time. The agent also reads it every run to decide which experiments to keep, kill, or start. It shows: 

- Total views over time and followers, per platform. 

- A per-clip table: plays, likes, shares, comments, streamer, hook, length, and post time. 

- Top clips, plus what's working and what's not, in plain English. 

- Active experiments, the posting queue, stuck-post flags, and monetization readiness. 

**How it stays current:** The canvas page has no network access, so all numbers sit in one marked data block at the top of the page. Each run, a script rebuilds that block from scoreboard.csv and log.md, and the agent swaps in only that block. 

### **Scoreboard columns** 

```
post_id, date, time, platform, pillar, format, hook, length_sec, credit,
views_12h, views_24h, views_72h, likes, reposts_or_shares,
replies_or_comments, saves_or_bookmarks, followers_at_read, test_name, notes
```

The notes column holds the live URL and every timestamped read, so you can rebuild any post's growth curve. 

### **The log** 

Each post gets an entry with the hook, caption, source URL and creation time, credit, proof frame, live links, approval, experiment, send-test line, and QA notes. Each scout also logs its rejects with reasons ("no facecam", "story spoiler", "tiny cam") so the next run skips them. 

### **Metrics that matter, in order** 

1.  Share rate: shares divided by plays (TikTok) or sends divided by reach (Instagram). Target 1.0% or more at 24 hours. 

2.  Like rate: likes divided by plays. 

3.  Comment rate: comments divided by plays. 

4.  Follows per 1,000 views. 

5.  Watch time and skip rate, when insights are readable. 

6.  Raw plays at 2 hours and 24 hours. 

**Judge ratios, not views:** No verdict on a format in under 24 hours. Judge posting slots after 2 weeks, not 2 days. 



## **The Experiments Framework** 

### **Rules** 

- One variable per test. 

- A named ID: EXP-G# for tests from your own data, EXP-R# for tests from research. 

- Write the metric, sample size, and kill condition before the test starts. 

- Track status on the dashboard: Leading, Promising, Running, Queued, Early miss, or Killed. 

### **Real experiments from the first 24 hours** 

- EXP-G5, character angle (Leading): Lucia or Jason on screen and named. One clip hit 873 TikTok plays, about 7x the others. Now one a day. 

- EXP-G1, NPC dialogue (Promising): 160 TikTok plays at a 5% like rate, versus under 1% for streameronly clips. 

- EXP-G2, instant karma (Running): still 0 shares. 

- EXP-G3, 11 PM CT slot (Early miss): 47 TikTok plays. 

- EXP-R9, keyword first (Queued): the game name in frame one and the caption, 6 posts per arm. 

- EXP-R10, watch-next nudge (Queued): measured on follows per 1,000 views. 

- EXP-R11, Instagram originality ladder (Planned): a heavier remix to break the 220 to 240 play ceiling. 

- EXP-R14, overnight slots (Running): kill a slot if it sits 30% or more under the daytime median after 4 posts. 

Tests that need your yes, like breaking your own content rules or asking creators for permission, stay parked until you approve them. 

## **Warmup** 

Warmup teaches both apps that the account is about gaming and your niche, so your posts reach the right audience. 

- Once a day, a Grok Bot browser subagent opens Instagram and TikTok the way a person would. 

- It scrolls Reels and For You, searches game terms, watches in-niche clips to the end, and likes the good ones. 

- No comments, no DMs, and no follow-for-follow. 

- While it's there, it reads what only the app shows: TikTok Studio flags, viewers by country, and Instagram Account Status. 

- Keep both profiles matched (same name, bio, and photo) and hide off-topic posts. 



## **Staying Unstuck** 

### **What happened** 

- Both profiles were rebranded in the same minute a scheduled post went live. 

- After 2 hours and 40 minutes it had 0 plays on Instagram and 2 on TikTok. Every earlier post had reached 48 to 873 plays. 

- Account status was green on both apps, which pointed to a hold on that one post, not an account penalty. 

- Best explanation: a new post on top of a full rebrand, on a page that had just changed content type, looked like a hijacked account. 

Zero views (not low views) means the post never entered distribution. The fix was to delete the stuck posts, check account status on both apps, and resume the same day once both came back clean. 

### **Anti-stuck rules** 

1.  Profile quarantine: no posts within 2 hours after any profile edit. 

2.  Tripwire per platform: under 20 plays at 1 hour gets flagged as stuck. 

3.  Confirm every scheduled post actually went live on both platforms. 

4.  Check Instagram Account Status and TikTok Studio before any repost. 

5.  Repost once, as a fresh cut (new teaser, trim, hook, and caption). Delete the stuck original first, and never re-upload the same file. 

6.  Two stuck in a row on one platform: pause that platform for 24 hours and flag the human. 

7.  Both platforms stuck at once: pause everything and message the human right away, even overnight. 

8.  Make every pause reversible with one command, and log it. 

9.  If 4 or more reels in a row stop in the same play band, check the account and originality before you rewrite hooks. 

**Lesson:** One stuck post on a clean account is usually a one-off hold, not a shadowban. Check the account before pausing for a full day. 

## **Early Results** 

Day one numbers on a tiny account, as of 10:07 AM CT on November 19, 2026. They're a real starting point, not a highlight reel. 

- xQc, "HE INSULTED THE WRONG NPC": 99 TikTok plays, 239 Instagram plays. 

- IShowSpeed, "SPEED WAS WAY TOO HYPED": 127 TikTok, 236 Instagram. 

- Lacy, "LUCIA'S FIRST DRIVE WENT GREAT": 873 TikTok plays and 59 likes, 61 Instagram. 

- ohnePixel, "THE SLOWEST CHASE IN GTA HISTORY": 160 TikTok, 238 Instagram. 

- ohnePixel, "HE PROMISED CHAT NO MORE CRASHING": 48 TikTok, 226 Instagram. 

- Squeex, "THIS IS WHY YOU DON'T TAKE CALLS ON A BIKE": stuck at 2 TikTok and 0 Instagram. 



### **What the numbers say** 

- Totals: 2,309 plays across 6 posts (1,309 TikTok, 1,000 Instagram). 

- TikTok: one breakout with Lucia on screen and named, one promising NPC joke, and streamer-only clips around 100 to 160. 

- Instagram: a flat 220 to 240 plays per reel, then it stops. The Lucia clip went the other way there (61). 

- The shared problem is 0 shares and 0 comments across all 12 platform posts. Every new experiment goes after it. 

## **Monetization Plan** 

### **Phase 1: audience only for 2 weeks** 

No paid posts, affiliate links, or campaign signups for about two weeks. Paid labels, required hashtags, and forced songs dilute the feed while you're still learning what hits. 

### **Then turn things on one at a time** 

- Paid clipping campaigns ( **Content Rewards** on Whop): once you know your typical views, for streamers you'd clip anyway. 

- Affiliates (Amazon, then Logitech): once one app gets consistent reach. Links go in the bio. 

- Instagram Gifts: at 500+ followers. Keep expectations low. 

- First sponsors or gifted deals: around 10K followers on one app, with a one-page media kit priced off median views. 

- Real sponsor outreach: at 50K to 100K followers with consistent views. 

- TikTok Creator Rewards needs videos over 1 minute, so short clips won't qualify. 

### **Paid clipping math** 

- Content Rewards has no follower minimum, takes a flat 10% fee, pays about every 10 days, and a clip usually earns for 30 days. 

- A check of 39 gaming campaigns found a median of $1.00 per 1,000 views and a $150 cap per clip. 

- Live GTA 6 campaigns paid $1.00 to $1.50 per 1,000 views. Big pools required 400K to 1M approved views to qualify. 

- Skip song promos, gambling campaigns, and briefs that need a dedicated account. 

- When you join: clear #ad disclosure, follow the brief, submit the live link fast, and never send one clip to two campaigns. 

**Worked example:** A 20,000-view clip at $1.00 per 1,000 earns $20, or $18 after the 10% fee. Five of those a week is about $90. At $1.50, a 200,000-view clip would earn $300, but a $250 cap holds it to $225 after the fee. Several mid-size clips can beat one capped viral clip. 



### **Affiliates and sponsors** 

- Amazon pays 1% on games and consoles. One $70 game earns $0.70, so volume has to be real. 

- Price sponsors off median views, not followers. US gaming placements run about $8.50 to $20 per 1,000 views on TikTok and $10 to $25 on Reels. 

### **The publisher constraint** 

Rockstar generally tolerates non-commercial fan gameplay that doesn't spoil the plot. That's a permission, not a license, and paid posts sit outside it. Prefer campaigns that pay for a streamer's own stream, and stay away from leaks, cutscene compilations, story endings, cheats, and exploits. This isn't legal advice. 

## **Guardrails** 

### **Hard rules for the agent** 

- Never pay for, sign up for, or upgrade anything without you. 

- Never DM or message anyone without your explicit yes. 

- Never change the profile without your yes. 

- Take content down the same day if anyone asks, then log it and flag you. 

- Never imply you're official. No logos or key art, and no word "official" in captions. 

- No leaks, datamines, pirated copies, play-early tricks, or exploits. 

- No sexual content, animal cruelty, or slurs, and no story spoilers in launch week. 

- No AI-generated gameplay. It's all real footage. 

- No fake news. Rumors only go out with your yes and a "RUMOR:" label. 

- Credit every clip, and keep secrets out of chats, logs, and docs. 

### **Approval ladder** 

- You approve the first 3 posts individually, then switch to autopilot. 

- Anything outside the lane, rumors, profile changes, paid tools, messages, and money still need your yes. 

- Kill switch: you can pause any platform at any time, and every pause is one command to undo. 

## **Mistakes to Skip** 

1.  Trailer cuts aren't content. Funny is a reaction to chaos. 

2.  The GTA 6 category is full of GTA V. Require a timestamp and a proof frame. 

3.  A teased moment that returns 1.5 seconds later looks like a glitch. Tease the end. 

4.  A strict 2-second teaser cut people off mid-word. Let the action finish. 



5.  Whisper failed on almost every Twitch clip. Use burned-in captions and hand-timing. 

6.  An NPC's line almost got subtitled as the streamer. Read in-game captions first. 

7.  The zoom effect broke the stack layout. Use slow-mo or freeze. 

8.  A punchline inside the teaser window stacked two text blocks. 

9.  Truncated URLs broke 6 downloads. Pull full URLs from the API data. 

10.  A clip 20 pages already had got cut anyway. Dedupe before cutting. 

11.  Posts 75 to 90 minutes apart probably hurt. Space them out. 

12.  Rebranding the minute a post went live stalled it on both apps. 

13.  A runaway render ate 45 GB. Clean the disk every run. 

14.  The scheduler marked posts live later, but the script had stopped checking. Re-check scheduled posts for live URLs. 

15.  Another agent sharing the scraping key burned about 37 credits. Track your balance every run. 

16.  Big-streamer moments are a race you'll lose. Mid-size streamers with real facecams gave the best yield. 

17.  Views didn't turn into follows while the profile still looked like the old page. The profile has to match the content. 

## **Build It Yourself** 

### **Setup checklist** 

1.  Pick a game or event with huge, fresh, streamer-heavy supply right now. 

2.  Create or repurpose an Instagram Professional account and a TikTok account. Hide old posts and remove AI labels. 

3.  Make all profile edits in one sitting, at least 2 hours before your first post. 

4.  Name with a searchable keyword, add "Fan page. Not affiliated with [publisher]" to the bio, and use a non-official photo. 

5.  Set up Grok Bot with a box computer, routines, a browser, and a canvas page. 

6.  Create a Twitch developer app (client ID and secret) for clip search. Store both as environment variables. 

7.  Get a Scrape Creators key for TikTok and Instagram stats, and set a credit cap per run. 

8.  Connect Blotato (or your scheduler) to only the clip accounts, and hard-code those accounts in the publish script. 

9.  Install yt-dlp and ffmpeg, and have the agent build the clip template script (Prompt 3). 

10.  Create the tracking files: playbook.md, scoreboard.csv, log.md, learning.md, and a takedowns log. 

11.  Write your content rules and guardrails where the agent reads them every run. 

12.  Approve the first few posts yourself, then switch to autopilot. 



13.  Schedule the 2-hour CEO routine (Prompt 7) and build the dashboard (Prompt 8). 

14.  Schedule a daily warmup session (Prompt 9). 

15.  Stay audience-only for about 2 weeks, then review the monetization triggers with real numbers. 

### **Prompt 1: Research the lane** 

```
Research the [GAME] funny-moments clip lane on TikTok and Instagram right now.
Pull the most-liked posts from the last 24 hours for 6 to 8 search terms (e.g.
"[game] funny", "[game] streamer", "[game] npc", "[game] cops"). Give me median
plays, share rate, like rate and comment rate by video length and by caption
style, the top 10 posts by share rate with links, and what their first frames
look like. Label it as a winners' sample. Reuse nothing from those posts.
```

### **Prompt 2: Research the algorithms with sources** 

```
Write a sourced research file on how Instagram Reels and TikTok rank short video
in [YEAR], focused on what a brand-new clip page can control. Cover ranking
signals, originality and reposting rules, what counts as a material edit, why
people share/comment/follow, and humor theory applied to streamer clips. Primary
sources first (platform blogs, help centers, exec statements, papers). Mark
anything unconfirmed as UNVERIFIED. End with numbered, testable rules and
experiments, each with a metric.
```

### **Prompt 3: Build the clip template** 

```
Build a Python + ffmpeg script that renders a 1080x1920, 30 fps vertical clip from
a JSON spec. Support: stack layout (facecam crop on top, gameplay crop below),
a payoff-first teaser segment with its own text, a white flash + whoosh at the
teaser cut, keep ranges to trim dead setup, slow-mo, freeze frames with text,
punchline text at source timestamps, burned-in subtitles from an SRT, hook text
that never covers the facecam, a credit line, volume boost, and a contact-sheet
preview. All spec times are source seconds mapped onto the output timeline.
No emoji in burned text.
```

### **Prompt 4: Build a safe publisher** 

```
Write a publish script for [SCHEDULER] that uploads one video and schedules it to
my Instagram and TikTok clip accounts only (hard-code and assert the allowed
account IDs). Keep a ledger so a post can never be submitted twice. Refuse
captions without a credit line, with more than 5 hashtags, with em dashes, with
the word "official", or with leak/early-play/giveaway words. Mark TikTok posts
as not AI-generated. Support a scheduled time, an IG first comment, a cover
frame and a --dry-run flag. Never print the API key.
```

### **Prompt 5: Scout and verify one clip** 

```
Find the best [GAME] clip from the last 12 hours on Twitch for my page. English,
real facecam with a visible reaction, genuinely funny chaos, nothing sexual, no
animal harm, no story spoilers. Contact-sheet candidates instead of trusting
titles. Prove it's really [GAME]: creation time under 24 h and a saved frame with
a game-only visual cue. Check X and TikTok: skip it if 3+ pages already posted
the moment. Tell me who a viewer would send it to and what they'd type.
```



### **Prompt 6: Cut it** 

```
Cut this clip for my page: stack layout, 12 to 16 s, payoff-first teaser that
runs long enough not to cut mid-word or mid-action and comes from a different
part of the clip than where the payoff plays (tease the end, play from the
setup). White flash + whoosh, then the full moment. Hook text that adds context
instead of describing, with "[GAME]" or a character name in frame one. One
punchline on the reaction. One slow-mo or freeze, only where it's funny.
Proofread subtitles, never guess words. Crop out all watermarks and chat. Show
me the hook, payoff and end frames before scheduling.
```

### **Prompt 7: Set up the CEO routine** 

```
Create a routine that runs every 2 hours around the clock in [TIME ZONE] using
this prompt: [paste the routine prompt from this guide, filled in]. Quiet between
11 PM and 7 AM unless something breaks, with a 7 AM recap.
```

### **Prompt 8: Build the dashboard** 

```
Build me a simple dashboard page for the clipping account: total views over time
per platform, followers, a per-clip table (plays, likes, shares, comments,
streamer, hook, length, post time), top clips, what's working and what's not,
active experiments, the posting queue, stuck-post flags and monetization
readiness. Put all data in one marked block that a script rebuilds from
scoreboard.csv, and add a step to the routine that refreshes it every run.
```

### **Prompt 9: Daily warmup** 

```
Every day around [TIME], open Instagram and TikTok in the browser as my clip
account. Spend 8 to 10 minutes on each app scrolling Reels and For You, searching
[GAME] terms, watching in-niche clips to the end and liking the good ones. No
comments, no DMs, no follows. While you're in there, read IG Account Status and
TikTok Studio for any flags and viewers by country. Log what you did.
```

### **Prompt 10: Stuck-post protocol** 

```
Add a stuck-post check to every run, per platform: under 20 plays at 1 hour =
stuck. Before any repost, read IG Account Status and TikTok Studio. Repost once
as a fresh cut (new teaser, trim, hook, caption) after deleting the original.
Two stuck in a row on one platform = pause it 24 h and tell me. Both platforms
stuck = pause all and message me immediately. Never post within 2 h of a profile
edit. Make every pause reversible with one command.
```

## **Key Takeaways** 

1.  The edit is the product. Your own hook, punchline, and recut structure make a clip original. Subtitles plus a credit don't. 

2.  Optimize for sends. Pick moments a viewer would send to a specific friend. 

3.  Verify every clip: under 24 hours old, a proof frame from the real game, and fewer than 3 pages already posting it. 



4.  Let Grok Bot run the whole loop every 2 hours: analyze, learn, scout, cut, QA, schedule, and report. 

5.  Judge posts on ratios (share rate first), test one variable at a time, and write the kill condition first. 

6.  Protect distribution: quarantine profile edits, flag stuck posts at 1 hour, and space posts 2.5 hours apart. 

7.  Keep yourself in the loop for money, messages, and profile changes, and approve the first 3 posts yourself. 

8.  Stay audience-only for 2 weeks, then add one income stream at a time. 

#### **Want to connect with others building and monetizing AI automation?** 

**<u>Become an AIS Plus Member</u>** 

