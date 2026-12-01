# Project instructions

Cutroom: a lab for AI video editing. Workflow recipes in `.agents/skills/` make vertical videos using the reusable files in `workflows/`. Tools are tested against each other and kept or dropped (`tools/REGISTRY.md`). See `README.md` for the layout.

- Python, managed with `uv`. Add dependencies only with Isaac's approval.
- Keep stages as plain functions passing files on disk (`runs/<workflow>/<run-id>/`), so any stage can be re-run alone. Paid calls are slow and cost money: never regenerate an asset that already exists on disk.
- **Tools earn their place.** Before adding a tool, check `tools/REGISTRY.md`. Test it on its job's real task against the current tool. Write `tools/evals/<date>-<job>.md` (task, result, keep/drop, why) and update the registry row. Put evidence in `runs/tool-evals/<date>-<job>/`.
- Output format: 1080x1920, H.264, AAC, 30 fps. Verify with ffprobe and a contact sheet before calling a run done.
- Log every video creation run in `docs/video-usage.md`, including tests and retries. Record agent input, cached input, and output tokens from the provider when available, plus direct spend and currency. Keep subscription or unverified costs separate from direct spend.
- The lab outputs files only and never publishes. When Isaac posts: AI-content label on (YouTube "altered or synthetic", Instagram `is_ai_generated=true`), footage rights cleared, finance reels keep the no-advice disclaimer.
- Secrets live in `.env` only. Never commit it.

## Adding a workflow

- Start with `.agents/skills/<name>/SKILL.md`. Give it a name and description in YAML frontmatter. In the body, say what it makes, what inputs it needs, how to run it, and how to check the result.
- Use existing tools directly when they cover the recipe. Create `workflows/<name>/` only when the skill needs reusable scripts or templates of its own. Keep the recipe in the skill and link to those files from there.
- Link the skill in the workflow index in `README.md`. See `.agents/skills/verify-reel/SKILL.md` for a one-file example.
- For a production run, put working copies and outputs in `runs/<workflow>/<run-id>/`. Leave cloned tool repos alone. When a run improves the recipe, update its skill.
