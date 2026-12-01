# Openverse sourcing and Earshot timing

**Task.** Replace the three synthesized clicks in the Allen-key turn from Cutroom's IKEA 3D story with a recorded tool sound. Compare the same picture and narration, then introduce a known 100 ms audio delay to test Earshot.

## Openverse

An anonymous CC0 search for `allen key` returned one exact match. The broader searches also found candidates for cardboard box opening and page flips. The first API batch was challenged with HTTP 403. A second batch with curl and the query and license fields returned results. The [original Freesound listing](https://freesound.org/people/21100495/sounds/655363/) confirmed the Allen-key recording by 21100495 and its CC0 license.

The comparison uses the original synthesized effects and a version with the recorded tool sound substituted over the same picture and narration. I trimmed the recording to 500 ms, aligned its first transient to the existing 19.34 s cue, and matched RMS over the cue region. Both 2.8 s clips decoded as 1080×1920 H.264 at 30 fps with 48 kHz AAC. Their decoded video frame hashes are identical. Mean audio levels were −23.1 dBFS and −23.2 dBFS. Peak was −2.9 dBFS for both.

**Verdict: keep Openverse for recorded foley sourcing.** It found a source-verified recording of the exact tool. The clips are ready for a listening comparison. The test established sourcing and integration.

## Earshot

I ran the model-free `detect_events` and `sync` functions from [Earshot](https://github.com/Leonxlnx/earshot) at commit `7a7f7c5c70d4a763a1eca4b3666af7c77e313f97` using Cutroom's existing environment. Waveform correlation against the known recording, with the fixed stems subtracted, independently confirmed the programmed offsets.

The tested checkout now lives at `tools/earshot/`. To repeat the timing check from the Cutroom root, set `PYTHONPATH="$PWD/tools/earshot"` and run the evidence folder's `check-sync.py` with `tools/claude-animation-skills/kit/.venv/bin/python`, passing `runs/3d-story/2026-11-20-A2-ikea` as the source directory.

| Input | Reference offset | Earshot offset |
| --- | ---: | ---: |
| Aligned isolated effect | 0 ms | 0 ms |
| Delayed isolated effect | +100 ms | +100 ms |
| Delayed effect with the other effects | +100 ms | 0 ms |
| Delayed effect with other effects and narration | +100 ms | +62 ms |

**Verdict: keep Earshot as an optional timing check for isolated effects.** On the effects stem it matched another transient and called the delayed cue on time. In the full mix it flagged drift but underestimated it by 38 ms. Use the edit's known cue placement for final verification. The model-backed listening and classification features remain unevaluated.

Evidence in `runs/tool-evals/2026-11-29-reel-foley/` includes both clips, the contact sheet, the search responses, the timing test script and results, and the FFprobe and frame-hash checks. Direct spend was USD 0.00.
