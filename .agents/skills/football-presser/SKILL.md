---
name: football-presser
description: Script, audition, or render a Cantonese football press-conference parody with a portrait or recorded performance.
---

# Cantonese football press-conference parody

Work from the Cutroom repository root. Read `CLAUDE.md` and use `workflows/football-presser/` for the reusable files.

The episode starts with a manager already at the mic. One locked shot carries the whole answer. Write an admission, an excuse, then an absurdly specific punchline. Split the captions at natural breaks, usually 6–14 Traditional Chinese characters. Keep the voice dry and leave a beat before the payoff.

The Carrick test uses new jokes, a new press wall, a new mascot and microphone flag, and an independently sourced CC0 portrait. The visual reference was [the 港吓波 Carrick Short](https://www.youtube.com/shorts/glKvUtVeBao). The test carries an on-screen AI parody label.

## Run the photograph test

Use Python with existing `edge-tts` and Pillow packages, and FFmpeg on PATH. The template also uses the repository's Noto Sans HK font. Run from the repository root.

```sh
run_dir=runs/football-presser/football-presser-carrick
mkdir -p "$run_dir"
curl -fL 'https://upload.wikimedia.org/wikipedia/commons/9/9f/Michael_Carrick_12042025_%285%29_%28cropped%29.jpg' -o "$run_dir/source.jpg"
python workflows/football-presser/speech.py workflows/football-presser/carrick.json "$run_dir"
python workflows/football-presser/render.py "$run_dir" --portrait workflows/football-presser/carrick-portrait.json --image "$run_dir/source.jpg"
```

The voice stage caches each line by text, voice and rate. It writes `speech.wav` and `timeline.json`. The render stage reads those two files, composites the shot and burns in the captions. It writes `presser.mp4` at 1080 × 1920, 30 fps, H.264/AAC. The horizontal stage and chest-up framing sit inside a vertical canvas.

The fallback renderer animates the actual photograph with locally measured speech energy, a feathered mouth warp, a blink and low-amplitude head motion. It approximates when the mouth opens and closes. It has no phoneme-specific jaw or tongue animation. For a new portrait, draw the outline around the head and shoulders and record the mouth and eye centers and half-sizes in `trace_size` coordinates. Put the portrait and overlay values in a copy of `carrick-portrait.json`.

Photo by [Timmy96](https://commons.wikimedia.org/wiki/File:Michael_Carrick_12042025_(5)_(cropped).jpg), crop by Bakir123, CC0. The template's synthetic performance is fictional.

## Design the foreign accent before rendering

Run `python workflows/football-presser/voice_test.py "$run_dir/voice-test"` to create four readings of the same two phrases. WanLung is the pronunciation control. Andrew Multilingual tests automatic language selection. Ryan tests hand-written English phonetics. The shaped WanLung take tests pauses and a lower pitch. An English voice reading romanized Cantonese has no dependable control over lexical tones.

For a promptable alternative, [Gemini AI Studio Speech Generation](https://aistudio.google.com/generate-speech) supports [Cantonese](https://ai.google.dev/gemini-api/docs/speech-generation). Google lists a [free tier for Gemini 3.1 Flash TTS Preview](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.1-flash-tts-preview). The accent prompt is a candidate to audition. Its result has not been tested here.

> Perform the Cantonese dialogue as a fictional English football manager who has lived in Hong Kong and learned Cantonese as an adult. Use a noticeable but restrained English accent, with slightly lengthened stressed vowels and English sentence rhythm. Keep the Cantonese words and lexical tones clear. Use a dry, matter-of-fact post-match interview delivery. Say only the dialogue. Do not imitate any real person's voice.

With `GEMINI_API_KEY` in the project `.env`, run the audio-only audition from the repository root. It keeps each line intact so the pause and delivery into the joke can be judged. It saves the provider's token counts alongside each take and skips files already generated.

```sh
python3 workflows/football-presser/gemini_audition.py runs/football-presser/football-presser-carrick/gemini-audition
```

Listen without subtitles. Check whether a Hong Kong listener can catch the words, whether the English accent is audible from the first phrase, and whether the beat before the payoff sounds like something a manager would say to a reporter. Review the voice before making the motion test.

Use `--longer` for the full bench joke and `--brisk` for two quicker reads of that same answer, one with Charon and one with Schedar. Both get the same direction for breath, sentence endings and the final pause. Comparing the same words makes it easier to hear differences in pace and vocal character.

Choose the base voice to suit the character and scene. Schedar is the preferred base for this coach. Then use the character's speech as the reference for a regional accent and audition it on the same Cantonese lines. For this episode, `--tyneside` tests a light North East English accent on Schedar, based on Carrick's [Wallsend upbringing](https://www.premierleague.com/en/news/4536923). Compare it with take 005 to judge whether the regional accent comes through while the Cantonese stays clear.

Save an approved recording or generated speech as one file per caption phrase, numbered `001.wav`, `002.wav`, and so on. WAV, MP3, M4A, and FLAC are accepted. This mode trims leading and trailing silence and rebuilds the cue sheet from the actual audio.

```sh
python workflows/football-presser/speech.py workflows/football-presser/carrick.json "$run_dir" --takes path/to/takes
python workflows/football-presser/render.py "$run_dir" --portrait workflows/football-presser/carrick-portrait.json --image "$run_dir/source.jpg"
```

## Swap in a real performance

Start with a 6–8 second moving shot for the approved audition lines. Frame an original fictional manager chest-up in a locked, eye-level shot, with a slight eyeline toward an off-camera reporter. Leave room for the microphone, a fictional sponsor wall and the center-square crop. Keep the mouth visible. A small breath before the answer and a glance after the joke give the shot something to do outside the spoken syllables.

The opening of the Carrick Short holds one angle across the first answer. The dialogue opens with a direct admission, then shifts into a defense while the face and gaze keep moving. The Arteta, Ronaldo and Pochettino Shorts also keep the speaker large and captions to one line at a time. For the bench joke, open on the reporter's question as the manager repeats it, move straight into the shoelace excuse, and save the pause for the board's substitution.

Record the shot or start with a supplied performance. If the source has a different voice, pair the moving source and the approved master in [Sync Lipsync 2 Pro on fal](https://fal.ai/models/fal-ai/sync-lipsync/v2/pro). Use the same master for lip-sync and export. Align the clip from frame zero and make sure it covers the entire audio track. Watch the clip at normal speed for mouth closures, gaze, and jaw movement before making the full version.

```sh
python workflows/football-presser/render.py "$run_dir" --performance path/to/aligned-talking-head.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate -of compact "$run_dir/presser.mp4"
```

Log the video run in `docs/video-usage.md` per `CLAUDE.md`.
