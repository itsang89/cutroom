---
name: chart-reel
description: Build a narrated vertical chart explainer from a data brief using line charts, bars, or comparison grids.
---

# Chart reel

Work from the Cutroom repository root. Read `CLAUDE.md` and use `workflows/chart-reel/` for the reusable files.

Create a vertical, narrated explainer from a JSON brief and data. Use it for tactics that benefit from a chart, comparison, or before-and-after. The template generates new narration, timed captions, charts, and cue sounds. It runs locally without a reference video, account, or paid API.

## The format

- Hook with one big number and a trace that draws on. Interrupt the upward motion with a marker and a question or implication.
- Give each idea a numbered title. Use large italic numerals, a short bold label, and a vertical push into the evidence.
- Give evidence one job per card. Reveal the next series, focus bar, or highlighted cell at a spoken cue. Keep it on screen long enough to read. Use mint for the main story and coral for an exception or reversal.
- Keep captions above the charts in groups of up to three words. Upcoming words are muted and selected words get an accent on their spoken beat.
- Close with a short action and a readable hold. The sample uses “save this” and an onboarding checklist.

These moves came from inspecting the reference in short frame sequences around its cuts and reveals. The renderer implements them with chart primitives and reusable transitions.

## Run it

From the repository root, use a Python environment with Pillow already available. The existing animation kit supplies local Kokoro and Parakeet through its own Python at `tools/claude-animation-skills/kit/.venv/bin/python`. Its ONNX models must already be in `kit/models`. FFmpeg and the macOS fonts Arial Black, Avenir Next, Didot, and Menlo are used for the render. The template makes no changes to project dependencies.

```sh
python3 workflows/chart-reel/build.py workflows/chart-reel/example.json runs/chart-reel/onboarding-checks
```

Copy [example.json](../../../workflows/chart-reel/example.json) and edit it for a new topic. Give a new brief a new output folder so you keep the prior reel.

| Field | What to supply |
| --- | --- |
| `label`, `voice`, `speed` | On-screen label and optional local Kokoro voice settings |
| `hook` | Title, count-up start and end, optional suffix, a series of at least two values, reveal text, and at least two narration lines |
| `beats` | An ordered list of chart scenes. Use three by default. Give each a title, optional baseline, a reveal, and at least three narration lines. The first reads over the title, the second introduces the chart, and the remainder explain what to notice. |
| `chart: "bars"` | One to five labels with a nonnegative numeric value each |
| `chart: "lines"` | One to three named numeric series, each with at least two points. Optional axis `ticks` span the plot evenly. Optional `unit` labels the y-axis. |
| `chart: "grid"` | One to five row labels, two to four column labels, and one numeric row per row label. Each row has one value per column. Optional `unit` is appended to each cell. Values in later columns at or below the first column get a coral highlight on reveal. |
| `reveal_on` | Optional single word in the second or a later narration line. Its first occurrence triggers the reveal and cue sound. Without it, the hook uses the second line and charts use their last line. |
| `ending`, `highlights` | Action, large keyword, subtitle, and closing narration. The optional list of lowercase words controls caption accents. |

Use supplied data for a real claim. Cards default to “ILLUSTRATIVE DATA”. Use the optional per-beat `data_note` to give a short source label when showing actual data. For a silent readability check, review `contact-sheet.jpg`. Review the MP4 for chart and caption timing before publishing.

The final MP4 is 1080×1920 H.264/AAC at 30 fps. The output folder holds the brief, the flattened script, the WAV and word timings, the render timeline, and the preview. Append a stage name to rerun part of the build.

| Stage | Files it uses or writes |
| --- | --- |
| `voice` | Writes `script.json`, the voice WAV, and line and word timing JSON |
| `timeline` | Combines the brief and audio timing into `timeline.json`. Run this after visual or cue changes. |
| `preview` | Reads the saved timeline and produces a contact sheet |
| `render` | Reads the saved timeline and voice, mixes fresh cue sounds, and writes `reel.mp4` and the contact sheet |

For every video run, record agent token usage and direct cost in [the video usage log](../../../docs/video-usage.md).
