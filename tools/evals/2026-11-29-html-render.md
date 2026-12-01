# HyperFrames render check

**Task.** Render the first six seconds of Cutroom's existing Claude spec ad, covering animated text, a scene transition, and mixed audio. The [reference reel](https://www.instagram.com/reel/Df5ISBSn1UR/) uses HyperFrames for the same job.

**Result.** Local HyperFrames 0.9.84 rendered the excerpt in 39.4 seconds with one worker. FFprobe counted 180 H.264 frames at 1080×1920 and 30 fps, with 48 kHz AAC. Full decoding passed. The six-frame contact sheet shows the animated opener and the brand reveal. The first two attempts stopped before capture due to an unsupported flag and an unwritable default lock directory. The successful run used a lock directory under the eval folder and reported one lint warning.

**Verdict: keep HyperFrames as current.** A fresh render passed on an existing Cutroom project. The full spec ad is prior production evidence. This check tested the incumbent on its own.

Evidence in `runs/tool-evals/2026-11-29-html-render/` includes the MP4, contact sheet, FFprobe output, and render logs.
