# VoxCPM2 English news repeat (2026-12-02)

**Task** — Read the same English financial news script about the Fed, the S&P 500, Nvidia and oil. Isaac scored one take per engine in a shuffled WAV with loudness normalization targeting −16 LUFS.

> The Federal Reserve held rates steady on Wednesday, but signalled two cuts before year end. The S&P 500 rose 1.1% to 5,420, led by chipmakers. Nvidia added 3.8%, while oil slipped below $72 a barrel. Is the rally built to last?

| Clip | Tool | Score | Listening note | Duration |
|---|---|---|---|---|
| 1 | Kokoro `am_michael`, speed 1.0 | 4/5 | Too slow | 21.57 s |
| 2 | VoxCPM2, designed financial news anchor | 4/5 | Small flaws made a big audible difference | 17.76 s |

**Verdict** — Kokoro stays current for English TTS. VoxCPM2 stays at **try**. It won the [first blind test](2026-11-29-voicestudio.md) and tied on the second script. This repeat used two local engines and cost USD 0.00. Gemini appeared in the first test. The repeat used the two local engines under the free-only rule.

VoxCPM2 took 34.45 s to synthesize on Apple MPS after a 26 s warmup. The first attempt stopped at an unsupported `seed` keyword. The successful retry used `torch.manual_seed(42)` just before inference and reused the cached model. Run `.venv/bin/python gen.py` from the evidence directory in the Mac's Terminal. The run used `voxcpm==2.0.3` with the `openbmb/VoxCPM2` checkpoint, denoiser disabled, guidance 2.0 and 10 inference steps. The voice prompt was “A middle-aged male financial news anchor, clear and confident.”

Evidence is in `runs/tool-evals/2026-12-02-voxcpm2-repeat/`, including the script, generation code, source WAVs, shuffled comparison and answer key. The sources and the comparison WAV decoded in full.
