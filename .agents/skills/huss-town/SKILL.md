---
name: huss-town
description: Make or revise an In This Town block-avatar story with a three-beat practice move that pays off under pressure.
---

# Huss Huss Huss town stories

Work from the Cutroom repository root. Read `CLAUDE.md` and use `workflows/huss-town/` for the reusable files.

This workflow makes a short block-avatar story in the November 2026 “In This Town” meme format. The example, *The Cone Flipper*, follows a kid who practices flipping traffic cones while the town dances. The same move pays off when the dance floor cracks, followed by a joke about where he got the cones.

## What to carry over from the trend

- **State the rule and the exception.** The November 13 @larpniverse story quickly establishes what everyone does and what its narrator does instead. That contrast gives the viewer enough context to understand the story in one line. [Original TikTok](https://www.tiktok.com/@larpniverse/video/7707635922652630285)
- **Give the repetition a job.** The original cuts from dry narration to three exaggerated breaths over basketball dribbles. The sound gives viewers something easy to imitate, and the cut makes it possible to swap in another physical skill. Know Your Meme recorded over 36 million views for the original in six days and 5.6 million in three days for one lip dub. Those public snapshots show reach. Hook and sound explanations are editorial hypotheses. [Trend record](https://knowyourmeme.com/memes/huss-huss-huss-in-this-town-everybody-goes-out-partying-except-me)
- **Repeat the exact action under pressure.** The practice sequence teaches the joke. Doing it again in public pays it off. A fresh town rule, skill, and ending leave room for a series. Two reference variations use a town full of superpowers and a town where someone steals the two S’s. [Superpower variation](https://www.youtube.com/watch?v=bc2rZMN4fN0) · [Missing letters variation](https://www.tiktok.com/@geldsimuliert/video/7710312465506028833)

## Quality benchmark

The first complete pilot uses a simple Pillow renderer and Kokoro delivery. The later [Blender opener evaluation](../../../tools/evals/2026-12-02-huss-opener.md) tracks the upgrade toward the November 13 reference: an R6-style Blender Cycles opener, ear-checked Gemini TTS chant tests, clean music-free trimmed reference chant assets (`runs/huss-town/reference-audit/trimmed/`), and the current pickup checklist (full R6 episode build + music selection next).

## Make another episode

1. Write one town rule, one exception, and one practice move a viewer can recognize with the sound off. Give the move three beats. Put the same move to work in the last third and end on one image or line that reinterprets it.
2. Use `story.json` for the spoken lines and shot order. The pilot uses two town sets, four background actors, and the same protagonist rig throughout. For a new premise, swap the props and change the relevant cases in `draw_scene()` in `render.py`. Keep `drill` and `rescue` as separate three-breath lines so both the caption and action can follow the breaths. Use the same narration voice across shots.
3. Generate locally. Kokoro produces line WAVs and narration, Parakeet aligns the words, and `timing.py` detects the three breath onsets in the isolated clips. Pillow draws the blocky scenes and captions. FFmpeg encodes and mixes the picture, narration, original effects, and a quiet synthesized music bed. This workflow makes original visuals and audio. [Kokoro model](https://huggingface.co/hexgrad/Kokoro-82M) · [FFmpeg](https://ffmpeg.org/about.html)
4. Check the first frame, the readable story with audio muted, the alignment of the six HUSS hits, and the visual payoff. If you publish, compare Stayed to watch and the audience-retention curve around the first drill and ending across episodes. [YouTube Shorts metrics](https://support.google.com/youtube/answer/12220281)

The 1:15 original is a full story. The pilot is a shorter production test. Its animation is procedural and deliberately simple. Roblox Studio’s built-in Animation Editor is an option for articulated Roblox rigs and reusable animation clips in a manual production workflow. [Roblox Animation Editor](https://create.roblox.com/docs/animation/editor)

## Run in Cutroom

The checked-in template uses the existing animation kit for Kokoro, Parakeet, NumPy, and SoundFile. It uses the local OpenMontage Python environment for its installed Pillow package and FFmpeg / FFprobe on PATH. Set `KIT_DIR` or `VIS_PY` to point to equivalents. The renderer accepts `font.ttf` in the run directory and otherwise uses an available bold system font.

From the repository root, choose a fresh run ID:

```bash
R=runs/huss-town/next-episode
mkdir -p "$R"
cp workflows/huss-town/{build.sh,story.json,timing.py,render.py,sound.py,verify.py} "$R/"
cd "$R"
bash build.sh all
```

The individual stages are `voice`, `align`, `stills`, `picture`, `mix`, and `verify`. For a framing edit, run `stills` to iterate, then `picture`, `mix`, and `verify`. For a script edit, start with `voice` and `align`. The voice stage reuses narration when the script matches. The breath detector uses the volume profile of the pilot voice and expects three distinct syllables in each line.

Outputs include `final.mp4` (1080×1920 H.264/AAC at 30 fps), `contact.png` (decoded frames from every shot), and `verify.json` (stream information and frame count). Direct production spend for the pilot was USD 0.00.

Log the video run in `docs/video-usage.md` per `CLAUDE.md`.
