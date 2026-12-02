---
name: huss-town
description: Make or revise an In This Town block-avatar story with a fast three-beat practice move that pays off under pressure.
---

# Huss Town

Read `CLAUDE.md`. Use `workflows/huss-town/` to make an original vertical story with a block-avatar cast, a town rule, an exception, and a repeated move that pays off. The default episode is *The Cone Flipper*. The town dances while the protagonist practices flipping traffic cones. When the floor splits, the same move marks the gap.

Use the [Blender opener evaluation](../../../tools/evals/2026-12-02-huss-opener.md) to compare the timing and sound. Put the whole premise into a short first line. Follow the town cut with a close-up on the exception, then the drill. Use a low angle for the move, a readably different angle for the problem, and the same move on the payoff. The drill can use two triplets with the second starting about 0.97 seconds after the first. Use one for the payoff. Keep the final image long enough to read the joke.

## Start an episode

From the Cutroom repository root:

```bash
R=runs/huss-town/next-episode
mkdir -p "$R"
cp workflows/huss-town/story.json "$R/"
cd "$R"
bash ../../../workflows/huss-town/build.sh all
```

Use Blender with Cycles, FFmpeg and FFprobe on PATH, the existing animation kit for Kokoro, Parakeet, NumPy and SoundFile, and the OpenMontage Python environment for Pillow. Set `BLENDER`, `KIT_DIR`, or `VIS_PY` to override their locations. On macOS the launcher falls back to `/Applications/Blender.app/Contents/MacOS/Blender`. Set `BLENDER` to the executable inside a mounted build if that's what's installed. Add `font.ttf` in the run folder to replace the system bold font.

Edit `story.json` before running. Set `prop` to `cone` or `parcel`. The ordered `shots` each have a `shot` and a spoken `voice` line. `tempo` changes narration speed without changing pitch. `hold` adds seconds after the line. Shot names select a camera and blocking:

| Shots | Blocking |
| --- | --- |
| `town`, `training`, `collection` | Hook with cuts to the dancers and protagonist, driveway, prop lineup |
| `drill`, `rescue` | Low-angle flip in practice, then repeated throws landing in front of the gap |
| `hole`, `arrival`, `marked` | Floor splits, protagonist runs in, dancers continue behind the markers |
| `mayor`, `label`, `exit` | Mayor reaction, prop label insert, walk away |

Reorder, repeat, or omit shots to fit the story. For a new move, set, or physical payoff, adapt the props and blocking in `scene.py` and add its cues to `timing.py`. Use `stills` to check the blocking before animating a whole reel.

## Chant and music

The checked-in story uses `"chant": "source"`. This is the approved sound from @larpniverse’s source. The audit found a clean section at 55.720–57.330 s without background music. The drill uses `huss-double-clean.wav` and the payoff uses `huss-single-clean.wav` from `runs/huss-town/reference-audit/trimmed/`. Their measured attacks drive the captions, arm and prop motion, and effects:

| Shot | Attacks from trim start (seconds) |
| --- | --- |
| `drill` | 0.040, 0.270, 0.455, 1.010, 1.235, 1.425 |
| `rescue` | 0.040, 0.265, 0.455 |

The reference and rendered media live under the Git-ignored `runs/` directory. On a fresh checkout, copy the audited WAVs into the trim directory. When you have the same local reference video, you can recreate the trims from the repository root:

```bash
A=runs/huss-town/reference-audit
mkdir -p "$A/trimmed"
ffmpeg -v error -n -i "$A/reference.mp4" -ss 55.720 -t 1.610 -ar 48000 -ac 2 -c:a pcm_s24le "$A/trimmed/huss-double-clean.wav"
ffmpeg -v error -n -i "$A/reference.mp4" -ss 56.690 -t 0.640 -ar 48000 -ac 2 -c:a pcm_s24le "$A/trimmed/huss-single-clean.wav"
```

Set `"chant": "local"` for the synthesized fallback. To use another recording, add `chant.json` to override either shot with its own local audio and attack times:

```json
{
  "rescue": {
    "file": "chant-single.wav",
    "onsets": [0.030, 0.231, 0.432]
  }
}
```

Those example offsets match the Gemini v3 Fenrir take cropped from `v3_fenrir_warm_matched.wav` at 2.214 s. The listening audit rated Gemini close and selected the creator trim. For publishing, clear the creator audio or use an independent recording.

The default mix has narration, the chant and prop effects. To audition a music track, set `HUSS_MUSIC` to a local audio file and rerun `mix` and `verify`. The track loops and ducks under the chant and crack. `HUSS_MUSIC_GAIN` defaults to `0.10` as a linear multiplier.

## Iterate and verify

- `voice` creates isolated Kokoro WAVs and reuses an existing narration set when the spoken lines match. `align` uses Parakeet for spoken words. It builds `timing.json` and `audio/voice.wav`. Run both after editing the words. Start with `align` after changing the pace, hold, prop, or chant inputs.
- `stills` renders a sample from each shot. Use `HUSS_WIDTH=360 HUSS_SAMPLES=4` for quick reviews.
- `picture` saves the editable `episode.blend`, caches the Cycles frames, and burns in center word captions. Blender defaults to a 540×960 render and 15 distinct poses per second. The encoder upscales and delivers at 1080×1920 and 30 fps. Raise `HUSS_WIDTH` or `HUSS_SAMPLES` for a higher-quality pass. Repeat `picture` with the same settings to resume missing frames after an interruption.
- `mix` adds sound and encodes AAC. `verify` checks stream specs, exact frame count, and full audio/video decode. Review `contact.png` for framing and read the muted story. Review `chant-contact.png` and check playback for attack, action and caption synchronization.
- Deliver `final.mp4` and log the run in `docs/video-usage.md` per `CLAUDE.md`.

The approved-audio *Cone Flipper* and *Parcel Flipper* cuts are in the `*-source-chant` run folders. Each includes an editable scene and verified output. The earlier Gemini and local-chant cuts are available for comparison.
