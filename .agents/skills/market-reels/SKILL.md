---
name: market-reels
description: Build a vertical chart-pattern or trading-strategy explainer using the Double Bottom or Stock Momentum renderer.
---

# Market reels

Work from the Cutroom repository root. Read `CLAUDE.md` and use `workflows/market-reels/` for the reusable files.

A local production workflow for chart-pattern and trading-strategy explainers. The saved examples are **Double Bottom**, which follows a single synthetic price chart, and **Stock Momentum**, which compares six fictional stocks across two rankings.

## Style

- Open with a clear choice on a dark chart. Hold for two seconds before revealing the lesson.
- Use a midnight-blue chart, mint and coral data marks, and amber highlights for the current annotation or spoken keyword.
- Let the graphic carry each explanation. Draw the W before naming the confirmation, or animate the ranking before splitting it into long and short baskets.
- Time pulses, level markers, and effects to the close, swap, or target they illustrate. Keep labels and captions legible through the move.
- Use a brisk voice with **0.36 seconds of silence between sentences**. The original stereo score ducks under narration. The mix targets −15 LUFS.

## Run it

Use an existing Python environment with Pillow, FFmpeg, and the macOS fonts Avenir Next and Menlo. The existing local animation kit supplies Kokoro and Parakeet. It lives in `tools/claude-animation-skills` and needs its own `kit/.venv` and downloaded models. The build uses Kokoro’s `am_adam` voice at speed `1.12`.

From the repo root:

```sh
python3 workflows/market-reels/build.py double-bottom runs/market-reels/double-bottom-new
python3 workflows/market-reels/build.py momentum runs/market-reels/momentum-new
```

Append `voice`, `preview`, or `render` to run a stage separately. `voice` writes the script and timestamps. `preview` reads them and builds a contact sheet. `render` adds the score and writes a 1080×1920, 30 fps H.264/AAC MP4 and a contact sheet.

Use `--cues path/to/cues.json` with `voice` or the full build to rewrite the script and headings while using the example’s scene keys. Each row specifies the scene key, the spoken sentence or sentences, and the heading. Visuals are topic-specific. To make a new pattern or strategy, adapt the closest scene renderer and its synthetic data, then update the script and timed reveals together. The shared code handles captions, lighting, score synthesis, and encoding.

- [Double Bottom script](../../../workflows/market-reels/double-bottom.json) and [renderer](../../../workflows/market-reels/double_bottom.py)
- [Stock Momentum script](../../../workflows/market-reels/momentum.json) and [renderer](../../../workflows/market-reels/momentum.py)

The double-bottom example uses a close above the neckline and a projected measured move. The momentum example illustrates monthly rankings from prior months 12 through 2 and separates the long and short baskets. [TradingView](https://www.tradingview.com/support/solutions/43000690659-chart-pattern-double-bottom/) · [OANDA](https://www.oanda.com/us-en/skills-and-insights/education/technical-analysis/price-charts-and-candlesticks/mastering-chart-patterns-trade-double-top-and-double-bottom/) · [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_10_port_form_pr_12_2.html)

Keep generated media in `runs/market-reels/<run-id>/`. Review the MP4 and record each video render in [the usage log](../../../docs/video-usage.md).
