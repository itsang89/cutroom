"""Generate contrasting readings of the same Cantonese line."""
import argparse
import asyncio
from pathlib import Path

import edge_tts

SAMPLES = {
    "01-native": ("zh-HK-WanLungNeural", "係呀，炒咗我喇。個通知仲快過我哋反擊。", "+13%", "+0Hz"),
    "02-english-first": ("en-US-AndrewMultilingualNeural", "係呀，炒咗我喇。個通知仲快過我哋反擊。", "+0%", "+0Hz"),
    "03-phonetic-british": ("en-GB-RyanNeural", "Hi ya. Chow jaw ngor lah. Gaw toong zee joong fie gwor ngor day fahn geek.", "-7%", "+0Hz"),
    "04-shaped-cantonese": ("zh-HK-WanLungNeural", "係呀。炒咗，我喇。個通知，仲快過我哋，反擊。", "-4%", "-10Hz"),
}


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for name, (voice, line, rate, pitch) in SAMPLES.items():
        path = args.output / f"{name}.mp3"
        if path.is_file():
            continue
        try:
            await edge_tts.Communicate(line, voice, rate=rate, pitch=pitch).save(path)
        except edge_tts.exceptions.EdgeTTSException as error:
            path.unlink(missing_ok=True)
            print(f"{name}: {error}")


if __name__ == "__main__":
    asyncio.run(main())
