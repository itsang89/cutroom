"""Prepare a Cantonese audio master and phrase cue sheet from an episode."""
import argparse
import asyncio
from array import array
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import wave

SAMPLE_RATE = 24000


def characters(text):
    return "".join(re.findall(r"[\u3400-\u9fff]", text))


async def synthesize(episode, phrases, cache):
    import edge_tts

    sentence = "，".join(phrases).rstrip("。") + "。"
    voice, rate = episode["voice"], episode["rate"]
    key = sha256(f"words|{voice}|{rate}|{sentence}".encode()).hexdigest()[:16]
    audio, timing = cache / f"{key}.mp3", cache / f"{key}.json"
    if audio.exists() and timing.exists():
        return audio, json.loads(timing.read_text())

    for attempt in range(3):
        media, words = bytearray(), []
        try:
            stream = edge_tts.Communicate(sentence, voice, rate=rate, boundary="WordBoundary")
            async for chunk in stream.stream():
                if chunk["type"] == "audio":
                    media.extend(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    words.append(chunk)
            if not media or not words:
                raise RuntimeError("Edge TTS returned incomplete audio or timings.")
        except (edge_tts.exceptions.EdgeTTSException, RuntimeError):
            if attempt == 2:
                raise
            await asyncio.sleep(1 + attempt)
        else:
            audio.write_bytes(media)
            timing.write_text(json.dumps(words, ensure_ascii=False))
            return audio, words


def decode(asset):
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(asset), "-ac", "1", "-ar", str(SAMPLE_RATE),
        "-f", "s16le", "-",
    ])
    samples = array("h")
    samples.frombytes(raw)
    return samples


def make_timeline(episode, clips, directory):
    pcm = array("h", [0]) * round(0.07 * SAMPLE_RATE)
    captions, syllables = [], []
    for line, (asset, words) in zip(episode["lines"], clips, strict=True):
        offset = len(pcm) / SAMPLE_RATE
        tokens = []
        for word in words:
            chars = characters(word["text"])
            if not chars:
                continue
            begin = offset + word["offset"] / 1e7
            step = word["duration"] / 1e7 / len(chars)
            tokens.extend((char, begin + index * step, begin + (index + 1) * step)
                          for index, char in enumerate(chars))
        start = 0
        for phrase in line["phrases"]:
            text = characters(phrase)
            group = tokens[start:start + len(text)]
            if not group or "".join(part[0] for part in group) != text:
                raise ValueError(f"Speech timings did not match caption {phrase!r}")
            captions.append([group[0][1], group[-1][2], phrase.replace("，", " ")])
            start += len(text)
        if start != len(tokens):
            raise ValueError(f"Extra speech timing tokens for {line['phrases']!r}")
        syllables.extend([begin, end] for _, begin, end in tokens)

        chunk = decode(asset)
        end = round((tokens[-1][2] - offset + 0.10) * SAMPLE_RATE)
        pcm.extend(chunk[:end])
        pcm.extend(array("h", [0]) * round(float(line["gap"]) * SAMPLE_RATE))
    write_timeline(episode, directory, pcm, captions, syllables)


def make_take_timeline(episode, path, directory):
    pcm = array("h", [0]) * round(0.07 * SAMPLE_RATE)
    captions, syllables = [], []
    take = 0
    for line in episode["lines"]:
        for index, phrase in enumerate(line["phrases"]):
            take += 1
            matches = sorted(asset for asset in path.glob(f"{take:03d}.*")
                             if asset.suffix.lower() in {".wav", ".mp3", ".m4a", ".flac"})
            if len(matches) != 1:
                raise ValueError(f"Expected one audio file with basename {take:03d} in {path}")
            chunk = decode(matches[0])
            peak = max((abs(sample) for sample in chunk), default=0)
            if peak < 80:
                raise ValueError(f"No speech level detected in {matches[0]}")
            limit = max(70, round(peak * 0.035))
            first = next(i for i, sample in enumerate(chunk) if abs(sample) >= limit)
            last = len(chunk) - next(i for i, sample in enumerate(reversed(chunk)) if abs(sample) >= limit)
            lead, tail = min(first, 600), min(len(chunk) - last, 1440)
            offset = len(pcm) / SAMPLE_RATE
            begin = offset + lead / SAMPLE_RATE
            end = begin + (last - first) / SAMPLE_RATE
            captions.append([begin, end, phrase.replace("，", " ")])
            count = max(1, len(characters(phrase)))
            step = (end - begin) / count
            syllables.extend([begin + i * step, begin + (i + 1) * step] for i in range(count))
            pcm.extend(chunk[first - lead:last + tail])
            pause = float(line["gap"]) if index == len(line["phrases"]) - 1 else 0.09
            pcm.extend(array("h", [0]) * round(pause * SAMPLE_RATE))
    write_timeline(episode, directory, pcm, captions, syllables)


def write_timeline(episode, directory, pcm, captions, syllables):
    with wave.open(str(directory / "speech.wav"), "wb") as audio:
        audio.setparams((1, 2, SAMPLE_RATE, 0, "NONE", "not compressed"))
        audio.writeframes(pcm.tobytes())
    timeline = dict(name=episode["name"], club=episode["club"], captions=captions,
                    syllables=syllables, duration=len(pcm) / SAMPLE_RATE)
    (directory / "timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=2))


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--takes", type=Path, help="One audio file per phrase, numbered 001, 002, and so on")
    args = parser.parse_args()
    episode = json.loads(args.episode.read_text())
    args.output.mkdir(parents=True, exist_ok=True)
    if args.takes:
        make_take_timeline(episode, args.takes, args.output)
        return
    cache = args.output / "voice"
    cache.mkdir(parents=True, exist_ok=True)
    clips = []
    for line in episode["lines"]:
        clips.append(await synthesize(episode, line["phrases"], cache))
    make_timeline(episode, clips, args.output)


if __name__ == "__main__":
    asyncio.run(main())
