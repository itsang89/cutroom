# Project instructions

Python pipelines that turn a marketing brief into vertical shorts. Read `docs/research.md` before changing tool choices.

- Python, managed with `uv`. Add dependencies only with Isaac's approval.
- Keep pipeline stages as plain functions passing files on disk (`output/<run-id>/`), so any stage can be re-run alone. Paid model calls are slow and cost money: never regenerate an asset that already exists on disk.
- Video/image models go through one aggregator (fal.ai) so the model is a string, not a new integration.
- Output format: 1080x1920, H.264, AAC, 30 fps.
- Log every video creation run in `docs/video-usage.md`, including tests and retries. Record agent input, cached input, and output tokens from the provider when available, plus direct spend and currency. Keep subscription or unverified costs separate from direct spend.
- Every publish call must set the AI-content label (YouTube "altered or synthetic", Instagram `is_ai_generated=true`). Never auto-publish without a human review step.
- Secrets live in `.env` only. Never commit it.
