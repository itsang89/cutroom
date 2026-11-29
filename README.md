# Cutroom

A lab for AI video editing. It's where tools get tested and kept or dropped, and where workflows that turn ideas into finished vertical videos (1080×1920, H.264/AAC, 30 fps) are built and run. Agents do the work. Everything lives in files: no UI, no publishing. The lab outputs MP4s and you post them by hand.

Scope: **code-made motion graphics**, **editing real footage**, **voice / audio**. AI video generation is out of scope.

## Layout

| Folder | What's in it | In git? |
|---|---|---|
| `workflows/<name>/` | One recipe per workflow: `README.md` (steps) + its code | yes |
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
| [finance-reel](workflows/finance-reel/README.md) | Cantonese finance-news reel, Don Media style: real footage, cards, poll | Main line. Voice quality is the open issue ([log](workflows/finance-reel/log.md)) |
| [football-presser](workflows/football-presser/README.md) | Cantonese football press-conference satire | Prototype; Gemini voice auditions done |
| [chart-reel](workflows/chart-reel/README.md) | Narrated chart-led explainer from a JSON brief | Done |
| [market-reels](workflows/market-reels/README.md) | Chart-pattern / strategy explainers (double bottom, momentum, hanging man) | Done |
| [3d-story](workflows/3d-story/README.md) | Zack D. Films-style 3D story with a twist | v2, 7.5/10 |
| [voiced-chat](workflows/voiced-chat/README.md) | Voiced text-message drama + gameplay split-screen | v2, 8/10 |
| [flat-mystery](workflows/flat-mystery/README.md) | Kurzgesagt-style flat-vector mystery | v1, 7/10 |

## Rules of the lab

- **A tool earns its place.** Test it on its job's real task. It replaces the current tool only if it does better. Write the eval either way.
- **New run = copy the workflow, change the story.** When a run improves the recipe, update the workflow's README.
- Log every run in `docs/video-usage.md`.

## Setup

```bash
cp .env.example .env   # fill in keys
uv sync
nvm use                # Node from .nvmrc
```

Setup of the tools in `tools/` and skill symlinks in `.claude/skills/` is covered in `docs/history/plan.md` → Setup.
