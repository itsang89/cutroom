# AI Marketing Video Pipeline

Turns a marketing brief into vertical short-form videos (YouTube Shorts, Instagram Reels; 1080x1920, 15–45 s).

```text
brief.json → script (Claude) → scenes → visuals (fal.ai / stock) → voice (TTS)
           → captions (Whisper) → assembly (ffmpeg) → human review → publish
```

Plan: [docs/plan.md](docs/plan.md). Research: [basics](docs/research.md) · [video types, free tools, pipelines](docs/research-formats-tools.md) · [animated what-if (Claude)](docs/research-claude-animated.md) · [animated what-if (Codex)](docs/research-codex.md).

## Setup

```bash
cp .env.example .env   # fill in keys
uv sync
```

Exploration tools are cloned into `tools/` (git-ignored): OpenMontage, HyperFrames, claude-animation-skills. Captions are drawn by HyperFrames/Remotion in a browser, so the local ffmpeg (no drawtext/libass) is fine.

## Status

Phase 0. Targets: IKEA (control) and Cloudroom (real test), unofficial spec ads, no posting yet. First videos: formats A ("what if") and B (text drama) for both. See the plan.

[Chart reel template](templates/chart-reel/README.md) builds a narrated, chart-led explainer from a JSON brief with local tools.

[Market reel workflow](templates/market-reels/README.md) includes the Double Bottom and Stock Momentum examples, with local narration, animated charts, and an original stereo score.
