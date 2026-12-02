# VoiceStudio (OmniVoice) for Cantonese TTS: 2026-11-29

**Job:** Cantonese voice-over for finance reels. Current tool: edge-tts `zh-HK-WanLungNeural`.
**Repo:** [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio). Snapshot in `tools/VoiceStudio/`.
**Task:** the same finance script as [2026-11-23](2026-11-23-cantonese-tts.md), run through VoiceStudio's default engine.
**Evidence:** `runs/tool-evals/2026-11-29-voicestudio/`. Listen to `AB_1wanlung_2design_3clone.wav`: WanLung, then OmniVoice voice design, then OmniVoice clone, all at −16 LUFS with 1.5 s gaps.

## What VoiceStudio is

VoiceStudio is an Electron desktop app plus a local server that wraps about 30 TTS and ASR engines. Its default engine is k2-fsa **OmniVoice**. The app is AGPL-3.0, and Pro and Cloud are upsells. The lab works headless and file-based, so the app adds nothing. The engine is the only part worth testing. I ran it directly with `uvx --from omnivoice==0.2.1 omnivoice-infer`, which is the same model the app uses.

## Results

| Take | Setup | Length | Pauses (≥0.3 s, −40 dB) | Gen time |
|---|---|---|---|---|
| WanLung (current) | edge-tts | 18.3 s | 7 pauses, 0.4–0.9 s, one at each sentence break | ~2 s |
| OmniVoice design | `--language yue --instruct "male, middle-aged"` | 15.2 s | **1 pause** (0.3 s) in 15 s, so it runs sentences together | 7 min (CPU) |
| OmniVoice clone | 9 s Don Media narrator reference, auto Whisper transcript | 24.3 s | **9 pauses**, five of them ~1 s, so it drags | 24 min (CPU, includes Whisper load) |

- Speed: Metal (MPS) fails inside the Cloudroom sandbox (`MTLCreateSystemDefaultDevice returned nil`), so both runs used the CPU. Outside the sandbox it would be much faster, but still nowhere near edge-tts.
- OmniVoice has no Cantonese dialect tag. Its dialect list is Mandarin varieties only. Cantonese is plain language code `yue`.
- Pronunciation: **not judged yet.** It needs Isaac's ear, and the Whisper round-trip was blocked this session.

## Licence: blocks publishing

The OmniVoice weights are **CC-BY-NC**, which is non-commercial. A monetised or brand reel can't use them. Cloning the Don Media narrator is for this test only: their voice isn't ours to publish.

## Verdict (2026-12-02): drop VoiceStudio, try VoxCPM2 for English

Isaac's blind scores (1-5, one take per voice, one listener):

| Voice | EN news | EN drama | Cantonese |
|---|---|---|---|
| Gemini 3.1 Flash TTS (current, character) | 4 | **5** (emotion) | 2 |
| Kokoro (current, English) | 3 | 1 | - |
| edge-tts WanLung (current, Cantonese) | - | - | **3** |
| VoxCPM2, designed voice | **5** | not made | 1 |
| KittenTTS | 1 | 1 | - |
| CosyVoice 3, clone | - | - | 3, but spoke Mandarin (default settings) |
| OmniVoice, clone | - | - | 1 |
| OmniVoice, designed voice | - | - | 1 |

Cantonese scores assume six numbers in clip order, with "that is Mandarin" on clip 1.

- **VoiceStudio:** drop. No voice or ability found that its engines don't give without it. It adds easy installs, a headless API and licence gates. Dubbing and audiobooks were not tested, so the drop covers voice generation only.
- **VoxCPM2:** beat Kokoro and Gemini on English news. One 14 s take only. Licence tag Apache-2.0 (upstream model card). Costs about 9.5 GB RAM and about 5 min per 15 s of audio on CPU. Call it directly with `pip install voxcpm`.
- **Current tools stay:** WanLung (Cantonese), Gemini (character). Kokoro stays for speed until VoxCPM2 repeats the win.
- **English repeat:** VoxCPM2 and Kokoro both scored 4/5 on a new script. Kokoro stays current and VoxCPM2 stays at **try**. [Repeat eval](2026-12-02-voxcpm2-english.md).

Cost: USD 0.00 (local). Downloads: OmniVoice 3.3 GB + Whisper large-v3-turbo 1.6 GB, both in `$TMPDIR`.

## Re-run notes

- **Clone deleted 2026-12-02** (`tools/VoiceStudio/`, 102 MB). Re-clone: download the GitHub tarball (`codeload.github.com/debpalash/VoiceStudio/tar.gz/HEAD`), since `git clone` fails in the agent sandbox. Scripts that ran the audit are in `runs/tool-evals/2026-12-02-voicestudio-audit/scripts/`. Headless start: `uv sync --frozen --no-dev`, then `uvicorn main:app` from `backend/`, with `OMNIVOICE_DATA_DIR` and `HF_HOME` set.
- **Memory:** VoxCPM2 on CPU needs about 9.5 GB. Cloudroom stops the thread at half of RAM (exit 137, shown to the agent only as "session ended"). Run it in Isaac's own Terminal or on a rented GPU.
- **Sandbox:** Metal fails (`MTLCreateSystemDefaultDevice` nil), so MLX engines are unavailable. Running the downloaded `audio.cpp` binary was refused, so Breeze and dots.tts were not tested.
- **Open:** dubbing, audiobook and MCP tools untested. Fish Drama 3 (about 24 GB GPU) and ElevenLabs not heard. Paid Cantonese voices are the next test.
