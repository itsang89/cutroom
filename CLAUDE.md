# Project instructions

Cutroom: a lab for AI video editing. Workflows in `workflows/` make vertical videos. Tools are tested against each other and kept or dropped (`tools/REGISTRY.md`). See `README.md` for the layout.

- Python, managed with `uv`. Add dependencies only with Isaac's approval.
- Keep stages as plain functions passing files on disk (`runs/<workflow>/<run-id>/`), so any stage can be re-run alone. Paid calls are slow and cost money: never regenerate an asset that already exists on disk.
- New run: copy from `workflows/<name>/`, never edit files inside `tools/<repo>/`. When a run improves the recipe, update that workflow's README.
- **Tools earn their place.** Before adding a tool, check `tools/REGISTRY.md`. Test it on its job's real task against the current tool. Write `tools/evals/<date>-<job>.md` (task, result, keep/drop, why) and update the registry row. Put evidence in `runs/tool-evals/<date>-<job>/`.
- Output format: 1080x1920, H.264, AAC, 30 fps. Verify with ffprobe and a contact sheet before calling a run done.
- Log every video creation run in `docs/video-usage.md`, including tests and retries. Record agent input, cached input, and output tokens from the provider when available, plus direct spend and currency. Keep subscription or unverified costs separate from direct spend.
- The lab outputs files only and never publishes. When Isaac posts: AI-content label on (YouTube "altered or synthetic", Instagram `is_ai_generated=true`), footage rights cleared, finance reels keep the no-advice disclaimer.
- Secrets live in `.env` only. Never commit it.
