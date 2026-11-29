"""Generate Cantonese takes for an audio-only accent review."""
import argparse
import base64
import io
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import wave

MODEL = "gemini-3.1-flash-tts-preview"
VOICE = "Charon"
LINES = (
    "係呀，炒咗我喇。個通知仲快過我哋反擊。",
    "我有換人㗎。換走嗰個係我。",
)
LONG_ANSWER = (
    "你問我落後嗰陣點解唔換人？我有諗過㗎。"
    "我望吓後備席，個個都低晒頭，扮綁鞋帶。"
    "結果全場最果斷嗰次換人，係董事局換走我。"
)
DIRECTION = (
    "Act as a fictional English football manager who learned Cantonese as an adult "
    "and has lived in Hong Kong for several years. Speak conversational Hong Kong Cantonese "
    "with a clearly audible English accent from the first phrase. Use slightly lengthened "
    "stressed vowels and uneven English stress, while keeping Cantonese lexical tones "
    "and word-final consonants intelligible. You're answering one reporter off camera. "
    "Sound tired, dry and unhurried. Pause briefly before the last sentence and deliver it flat. "
    "Read only the transcript, with no English, introduction, music or sound effects."
)
QUICK_DIRECTION = (
    "You are a fictional English football manager answering a reporter just after a match. "
    "Speak fluent, colloquial Hong Kong Cantonese with the clearly audible accent of someone "
    "who grew up in England and learned Cantonese as an adult. Keep the tones intelligible. "
    "Use an ordinary close-mic speaking voice with a little grain, quiet short breaths and "
    "matter-of-fact falling sentence endings. Talk briskly, joining the short clauses naturally. "
    "Aim for 16 to 17 seconds total. Take one beat just before 係董事局換走我, "
    "then say it flat as an afterthought. Read only the Cantonese transcript."
)
TYNESIDE_DIRECTION = QUICK_DIRECTION + (
    " The coach grew up in Wallsend near Newcastle, so make the English influence distinctly "
    "North East English (light Tyneside/Geordie), softened by years away. Carry that influence "
    "through the vowels and the rhythm of connected speech. Keep the familiar local wording, "
    "Cantonese tones and brisk pace. Use a restrained regional accent throughout."
)
MADEIRA_ANSWER = (
    "你問我幾時退休？等有個後生快過我先啦。"
    "噚日終於有一個。佢送外賣嘅，仲要揸電單車。"
)
MADEIRA_DIRECTION = (
    "Play a fictional Portuguese football captain from Funchal, Madeira, answering a reporter. "
    "Speak fluent, colloquial Hong Kong Cantonese with clear lexical tones and a noticeable "
    "European Portuguese accent with a light Madeiran influence. Keep the Portuguese "
    "rhythm audible from the opening question: stress the key syllables and move quickly "
    "through the smaller words while keeping them clear. Use a confident, energetic "
    "speaking voice and a trace of amusement. Answer briskly, with one beat after "
    "噚日終於有一個, then deliver the last sentence straight. Read only the Cantonese transcript."
)


def synthesize(line, api_key, voice, direction):
    request = Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps({
            "contents": [{"parts": [{"text": f"{direction}\n\nTranscript:\n{line}"}]}],
            "generationConfig": {
                "responseModalities": ["AUDIO"],
                "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}},
            },
        }).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
    )
    with urlopen(request, timeout=60) as response:
        result = json.load(response)
    candidate = next(iter(result.get("candidates", [])), {})
    parts = candidate.get("content", {}).get("parts", [])
    audio = next((part["inlineData"] for part in parts
                  if part.get("inlineData", {}).get("mimeType", "").startswith("audio/")), None)
    if audio is None or candidate.get("finishReason", "STOP") != "STOP":
        raise ValueError(f"Gemini returned no complete take ({candidate.get('finishReason', 'no candidate')}).")
    payload = base64.b64decode(audio["data"], validate=True)
    mime_type = audio["mimeType"].lower().replace(" ", "")
    if mime_type.startswith("audio/l16") and "rate=24000" in mime_type:
        if not payload or len(payload) % 2:
            raise ValueError("Gemini returned incomplete PCM audio.")
        buffer = io.BytesIO()
        with wave.open(buffer, "wb") as output:
            output.setparams((1, 2, 24000, 0, "NONE", "not compressed"))
            output.writeframes(payload)
        payload = buffer.getvalue()
    with wave.open(io.BytesIO(payload), "rb") as output:
        if output.getnframes() == 0:
            raise ValueError("Gemini returned an empty WAV.")
    return payload, result.get("usageMetadata", {})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    variants = parser.add_mutually_exclusive_group()
    variants.add_argument("--longer", action="store_true", help="Generate the longer answer as take 003")
    variants.add_argument("--brisk", action="store_true", help="Generate two faster reads as takes 004 and 005")
    variants.add_argument("--tyneside", action="store_true", help="Generate the Tyneside accent test as take 006")
    variants.add_argument("--madeira", action="store_true", help="Generate the Portuguese player test as take 007")
    args = parser.parse_args()
    dotenv = Path(__file__).resolve().parents[2] / ".env"
    api_key = ""
    if dotenv.is_file():
        for line in dotenv.read_text().splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "GEMINI_API_KEY":
                api_key = value.strip().strip("\"'")
                break
    if not api_key:
        parser.exit(1, "GEMINI_API_KEY is missing from the project .env.\n")
    args.output.mkdir(parents=True, exist_ok=True)
    if args.brisk:
        takes = ((4, LONG_ANSWER, VOICE, QUICK_DIRECTION), (5, LONG_ANSWER, "Schedar", QUICK_DIRECTION))
    elif args.tyneside:
        takes = ((6, LONG_ANSWER, "Schedar", TYNESIDE_DIRECTION),)
    elif args.madeira:
        takes = ((7, MADEIRA_ANSWER, VOICE, MADEIRA_DIRECTION),)
    elif args.longer:
        takes = ((3, LONG_ANSWER, VOICE, DIRECTION),)
    else:
        takes = [(number, line, VOICE, DIRECTION) for number, line in enumerate(LINES, start=1)]
    for number, line, voice, direction in takes:
        audio = args.output / f"{number:03d}.wav"
        if audio.is_file():
            continue
        try:
            payload, usage = synthesize(line, api_key, voice, direction)
        except HTTPError as error:
            parser.exit(1, f"Gemini rejected take {number} (HTTP {error.code}).\n")
        except URLError:
            parser.exit(1, f"Could not reach Gemini for take {number}.\n")
        except (ValueError, EOFError, wave.Error):
            parser.exit(1, f"Gemini returned invalid or incomplete audio for take {number}.\n")
        audio.with_suffix(".json").write_text(json.dumps({
            "model": MODEL, "voice": voice, "transcript": line, "usage": usage,
        }, ensure_ascii=False, indent=2) + "\n")
        pending = audio.with_suffix(".wav.part")
        pending.write_bytes(payload)
        pending.replace(audio)
        print(audio)


if __name__ == "__main__":
    main()
