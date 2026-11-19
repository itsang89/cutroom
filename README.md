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

Requires ffmpeg built with `drawtext`/`libass` for captions (`brew install ffmpeg-full`).

## Status

Project skeleton only. First pipeline to build: faceless explainer (see research doc §2).
