# Cutroom

A lab for AI video editing. It's where tools get tested and kept or dropped, and where workflows that turn ideas into finished vertical videos (1080×1920, H.264/AAC, 30 fps) are built and run. Agents do the work. Everything lives in files: no UI, no publishing. The lab outputs MP4s and you post them by hand.

Scope: **code-made motion graphics**, **editing real footage**, **voice / audio**. AI video generation is out of scope.

## Layout

| Folder | What's in it | In git? |
|---|---|---|
| `.agents/skills/<name>/SKILL.md` | Workflow recipes | yes |
| `workflows/<name>/` | Reusable scripts, input templates, and examples | yes |
| `tools/REGISTRY.md` | One row per job: current tool, challengers, dropped tools | yes |
| `tools/evals/` | One note per tool test: task, result, keep/drop, why | yes |
| `tools/<repo>/` | Cloned tool repos (HyperFrames, OpenMontage, claude-animation-skills), fonts | no |
| `runs/<workflow>/<run-id>/` | Run outputs + `notes.md`. `runs/experiments/` = one-offs, `runs/tool-evals/` = eval evidence | no |
| `assets/` | Source footage, music, reference samples | no |
| `docs/workflows.md` | Shared stack, shared steps, Mac gotchas, status per workflow | yes |
| `docs/video-usage.md` | Cost and token log for every run | yes |
| `docs/research/` | Tool and format research | yes |
| `docs/history/` | The original marketing plan and reel-lab review log | yes |

## Workflows

| Workflow | What it makes | Status |
|---|---|---|
| [finance-reel](.agents/skills/cantonese-finance-reel/SKILL.md) | Cantonese finance-news reel, Don Media style: real footage, cards, poll | Main line. Voice quality is the open issue ([log](workflows/finance-reel/log.md)) |
| [football-presser](.agents/skills/football-presser/SKILL.md) | Cantonese football press-conference satire | Prototype; Gemini voice auditions done |
| [chart-reel](.agents/skills/chart-reel/SKILL.md) | Narrated chart-led explainer from a JSON brief | Done |
| [market-reels](.agents/skills/market-reels/SKILL.md) | Chart-pattern / strategy explainers (double bottom, momentum, hanging man) | Done |
| [3d-story](.agents/skills/3d-story/SKILL.md) | Zack D. Films-style 3D story with a twist | v2, 7.5/10 |
| [voiced-chat](.agents/skills/voiced-chat/SKILL.md) | Voiced text-message drama + gameplay split-screen | v2, 8/10 |
| [flat-mystery](.agents/skills/flat-mystery/SKILL.md) | Kurzgesagt-style flat-vector mystery | v1, 7/10 |
| [huss-town](.agents/skills/huss-town/SKILL.md) | Blender block-avatar story with chant-synced practice and payoff | Blender v1 |

[verify-reel](.agents/skills/verify-reel/SKILL.md) checks an existing export with FFmpeg and FFprobe. The entire workflow lives in one skill file.

## Rules of the lab

- **A tool earns its place.** Test it on its job's real task. It replaces the current tool only if it does better. Write the eval either way.
- Follow [Adding a workflow](CLAUDE.md#adding-a-workflow) when creating a workflow or running it on a new story.
- Log every run in `docs/video-usage.md`.

## Setup

```bash
cp .env.example .env   # fill in keys
uv sync
nvm use                # Node from .nvmrc
```

Setup of the tools in `tools/` and skill symlinks in `.claude/skills/` is covered in `docs/history/plan.md` → Setup.
