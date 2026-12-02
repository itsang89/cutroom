"""Assemble the narration and chant, and write a shared 30 fps timeline."""
import argparse
import json
import math
from pathlib import Path
import subprocess

import numpy as np
import soundfile as sf

FPS = 30
RATE = 48000
SHOTS = {"town", "training", "drill", "collection", "hole", "arrival",
         "rescue", "marked", "mayor", "label", "exit"}
CHANT_SHOTS = {"drill", "rescue"}
SOURCE_TRIMS = Path(__file__).resolve().parents[2] / "runs/huss-town/reference-audit/trimmed"
APPROVED_CHANT = {
    "drill": {
        "file": str(SOURCE_TRIMS / "huss-double-clean.wav"),
        "onsets": [.040, .270, .455, 1.010, 1.235, 1.425],
    },
    "rescue": {
        "file": str(SOURCE_TRIMS / "huss-single-clean.wav"),
        "onsets": [.040, .265, .455],
    },
}


def read_json(path):
    return json.loads(Path(path).read_text())


def load_story():
    story = read_json("story.json")
    if isinstance(story, list):
        story = {"shots": story}
    rows = story["shots"]
    if not rows or any(row["shot"] not in SHOTS or not row["voice"].strip() for row in rows):
        raise ValueError("story.json needs at least one supported shot and a voice line for each.")
    if story.get("prop", "cone") not in {"cone", "parcel"}:
        raise ValueError("prop must be cone or parcel.")
    if story.get("chant", "local") not in {"source", "local"}:
        raise ValueError("chant must be source or local.")
    return story


def load_audio(path, speed=1):
    filters = [] if speed is None else ["-af", f"atempo={speed}"]
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(path), *filters,
        "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"
    ])
    return np.frombuffer(raw, dtype="<f4")


def local_triplet(clip):
    """Move the three isolated Kokoro syllables onto the fast practice rhythm."""
    hop = RATE // 100
    peaks = np.max(np.abs(clip[:len(clip)//hop*hop].reshape(-1, hop)), axis=1)
    active = np.flatnonzero(peaks > peaks.max() * .16)
    clusters = np.split(active, np.flatnonzero(np.diff(active) > 6) + 1)
    attacks = [int(group[0]) * hop for group in clusters if len(group) >= 5]
    if len(attacks) != 3:
        raise ValueError("Expected three clearly spaced syllables. Use 'Huss. Huss. Huss.' or supply chant.json.")
    times = [.030, .231, .432]
    result = np.zeros(round(.670 * RATE), dtype=np.float32)
    for i, (attack, time) in enumerate(zip(attacks, times)):
        available = clip[attack:attacks[i+1] if i<2 else len(clip)]
        length = min(len(available), round((.190 if i<2 else .218)*RATE))
        hit = available[np.linspace(0, len(available)-1, length).astype(int)].copy()
        hit[:240] *= np.linspace(0, 1, 240)
        hit[-480:] *= np.linspace(1, 0, 480)
        offset = round(time*RATE)
        result[offset:offset+length] = hit
    return result, times


def chant_for(row, source, sources):
    shot = row["shot"]
    if shot in sources:
        take = sources[shot]
        if not Path(take["file"]).is_file():
            raise ValueError(f'Chant file missing: {take["file"]}. Supply a take in chant.json or set chant to local.')
        clip = load_audio(take["file"], speed=None)
        beats = take["onsets"]
        if (len(beats) not in (3, 6) or beats[0] < 0 or
                any(b-a < .08 for a,b in zip(beats, beats[1:])) or beats[-1] >= len(clip)/RATE):
            raise ValueError(f"{shot} needs three or six ordered, separated onsets inside the chant file.")
        # An equal-power stereo downmix can peak above full scale.
        peak = np.max(np.abs(clip))
        if peak > .88:
            clip = clip * (.88 / peak)
        return clip, beats
    clip, beats = local_triplet(load_audio(source))
    if shot == "drill":
        # Preserve the quieter gap between the two triplets.
        repeat = .968
        clip = np.concatenate([clip, np.zeros(round(RATE*repeat)-len(clip)), clip])
        beats += [at+repeat for at in beats]
    return clip, beats


def assemble(story, script):
    lines = read_json("audio/lines.json")
    words = read_json("audio/vo_kokoro.words.json")
    rows = story["shots"]
    if script != [row["text"] for row in lines]:
        raise ValueError("Run the voice stage with the current story before aligning.")
    if " ".join(script).split() != [word["w"] for word in words]:
        raise ValueError("The word alignment does not match the story.")
    overrides = read_json("chant.json") if Path("chant.json").is_file() else {}
    if overrides.keys() - CHANT_SHOTS:
        raise ValueError("chant.json supports drill and rescue entries.")
    sources = APPROVED_CHANT if story.get("chant") == "source" else {}
    sources = {**sources, **overrides}
    shots, clips = [], []
    first, cursor = 0, 0
    for i, (row, line) in enumerate(zip(rows, lines)):
        shot = row["shot"]
        voiced = words[cursor:cursor+len(line["text"].split())]
        cursor += len(voiced)
        source = f"audio/line_{i:02d}.wav"
        speed = float(row.get("tempo", 1))
        if not .5 <= speed <= 2:
            raise ValueError("tempo must be between 0.5 and 2.")
        if shot in CHANT_SHOTS:
            clip, beats = chant_for(row, source, sources)
            cues = [(first+round(time*FPS), "HUSS!") for time in beats]
        else:
            clip = load_audio(source, speed)
            beats = []
            # Allocate a distinct delivery frame to every word even when ASR merges them.
            last = first + max(len(voiced)-1, int(len(clip)/RATE*FPS)-1)
            cues = []
            for j, word in enumerate(voiced):
                frame = first+round((word["s"]-line["start"])*FPS/speed)
                frame = min(max(frame, cues[-1][0]+1 if cues else first),
                            last-(len(voiced)-j-1))
                cues.append((frame, word["w"].strip(",.!?;:").upper()))
        hold = float(row.get("hold", .3 if i == len(rows)-1 else .12))
        if not 0 <= hold <= 5:
            raise ValueError("hold must be between 0 and 5 seconds.")
        # Round each cut to an even frame so it always lands on a new 3D pose.
        end = first + 2*math.ceil((len(clip)/RATE+hold)*FPS/2)
        if not beats:
            end = max(end, first+2*math.ceil(len(cues)/2))
        clips.append(np.pad(clip, (0, (end-first)*RATE//FPS-len(clip))))
        # Keep the caption off during the pause between the two triplets.
        captions = []
        for j, (frame, label) in enumerate(cues):
            stop = cues[j+1][0] if j+1 < len(cues) else end
            captions.append({"frame": frame, "end": min(stop, frame+7) if beats else stop, "text": label})
        sample = first + (end-first)*.64
        if beats:
            sample = first+(beats[1]+.10)*FPS
        shots.append({"shot": shot, "start": first/FPS, "end": end/FPS, "beats": beats,
                      "first_frame": first, "end_frame": end, "sample_frame": min(end-2, round(sample/2)*2),
                      "captions": captions})
        first = end
    sf.write("audio/voice.wav", np.concatenate(clips), RATE)
    Path("timing.json").write_text(json.dumps({
        "shots": shots, "frames": first, "prop": story.get("prop", "cone")
    }, indent=2)+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("script", "align"))
    args = parser.parse_args()
    try:
        story = load_story()
        script = [row["voice"] for row in story["shots"]]
        if args.stage == "script":
            Path("script.json").write_text(json.dumps(script)+"\n")
        else:
            assemble(story, script)
    except (ValueError, KeyError, TypeError, OSError) as error:
        raise SystemExit(f"Huss Town: {error}") from error
