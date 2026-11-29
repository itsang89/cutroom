"""Build a chart-led reel from a JSON brief using local voice and video tools."""
import argparse
import json
import math
import os
import re
import struct
import subprocess
import tempfile
import wave
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
KIT = REPO / 'tools' / 'claude-animation-skills' / 'kit'
TTS = KIT.parent / 'skills' / 'stick-figure' / 'engine' / 'tools' / 'tts_kokoro.py'
VOICE_PY = KIT / '.venv' / 'bin' / 'python'
FPS = 30


def dump(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')


def load(path):
    return json.loads(path.read_text())


def clean_word(word):
    return word.strip('.,!?;:').casefold()


def stages(brief):
    return [brief['hook'], *brief['beats'], brief['ending']]


def validate(brief):
    beats = brief['beats']
    if not beats:
        raise ValueError('Add at least one chart beat.')
    if len(brief['hook']['narration']) < 2 or not brief['ending']['narration']:
        raise ValueError('The hook needs two narration lines and the ending needs at least one.')
    if len(brief['hook']['chart']) < 2:
        raise ValueError('The hook chart needs at least two values.')
    for beat in beats:
        values, labels, kind = beat['values'], beat['labels'], beat['chart']
        if len(beat['narration']) < 3:
            raise ValueError(f"{beat['title']} needs at least three narration lines.")
        if len(values) != len(labels) or not values:
            raise ValueError(f"{beat['title']} needs a label for each row or series.")
        if kind == 'bars' and 1 <= len(values) <= 5 and all(isinstance(v, (int, float)) and v >= 0 for v in values):
            continue
        if kind == 'lines' and 1 <= len(values) <= 3 and all(len(row) >= 2 for row in values):
            continue
        if kind == 'grid' and 1 <= len(values) <= 5 and 2 <= len(beat['columns']) <= 4:
            if all(len(row) == len(beat['columns']) for row in values):
                continue
        raise ValueError(f"Invalid {kind} data in {beat['title']}.")


def voice(brief, run):
    lines = [line for scene in stages(brief) for line in scene['narration']]
    dump(run / 'script.json', lines)
    with tempfile.TemporaryDirectory(prefix='chart-reel-') as temp:
        subprocess.run([str(VOICE_PY), str(TTS), brief.get('voice', 'am_michael'),
                        str(brief.get('speed', 1.08))], cwd=run,
                       env=dict(os.environ, TMPDIR=temp), check=True)
    subprocess.run([str(VOICE_PY), str(KIT / 'words.py'), str(run / 'audio' / 'vo_kokoro.wav'),
                    str(run / 'script.json')], cwd=run, check=True)


def timeline(brief, run):
    lines = load(run / 'audio' / 'lines.json')
    expected = [line for scene in stages(brief) for line in scene['narration']]
    if [line['text'] for line in lines] != expected:
        raise ValueError('Narration changed. Run the voice stage for this brief.')
    all_words = load(run / 'audio' / 'vo_kokoro.words.json')
    if len(all_words) != sum(len(line.split()) for line in expected):
        raise ValueError('Caption count differs from narration. Rerun the voice stage.')
    word_index = 0
    for line in lines:
        count = len(line['text'].split())
        words = all_words[word_index:word_index+count]
        word_index += count
        line['captions'] = []
        group = []
        for word in words:
            word['s'] = max(line['start'], word['s'])
            word['e'] = min(line['start']+line['dur']+.10, word['e'])
            group.append(word)
            if len(group) == 3 or re.search(r'[,;:.?!]$', word['w']):
                line['captions'].append(group)
                group = []
        if group:
            line['captions'].append(group)

    result = []
    index = 0
    for section in stages(brief):
        size = len(section['narration'])
        scene_lines = lines[index:index+size]
        scene_timing = {'scene':section, 'lines':scene_lines}
        if len(scene_lines) >= 2:
            fallback = scene_lines[1] if index == 0 else scene_lines[-1]
            scene_timing['reveal'] = fallback['start']
            if cue := section.get('reveal_on'):
                hit = next((word for line in scene_lines[1:] for group in line['captions']
                            for word in group if clean_word(word['w']) == clean_word(cue)), None)
                if hit is None:
                    raise ValueError(f"Reveal cue {cue!r} must appear after the first narration line.")
                scene_timing['reveal'] = hit['s']
        result.append(scene_timing)
        index += size
    with wave.open(str(run / 'audio' / 'vo_kokoro.wav')) as sound:
        duration = math.ceil((sound.getnframes()/sound.getframerate()+1.1)*FPS)/FPS
    dump(run / 'timeline.json', {'duration':duration, 'label':brief['label'],
                                'highlights':brief.get('highlights', []), 'scenes':result})


def sound(timed, output):
    """Synthesize a short entrance tap and cue ticks under the narration."""
    sr = 24000
    samples = [0.0] * round(timed['duration']*sr)

    def tick(at, high):
        length = round(.17*sr)
        start = round(at*sr)
        for i in range(min(length, len(samples)-start)):
            t = i/sr
            envelope = min(1, t/.009)*math.exp(-t*28)
            frequency = 490 if high else 260
            samples[start+i] += .14*envelope*math.sin(math.tau*(frequency*t-260*t*t))

    for index, scene in enumerate(timed['scenes']):
        lines = scene['lines']
        if index:
            tick(lines[0]['start'], False)
        if 'reveal' in scene:
            tick(scene['reveal'], True)
    with wave.open(str(output), 'wb') as wav:
        wav.setparams((1, 2, sr, 0, 'NONE', 'not compressed'))
        wav.writeframes(struct.pack(f'<{len(samples)}h', *(int(s*32767) for s in samples)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('brief', type=Path)
    parser.add_argument('run', type=Path)
    parser.add_argument('stage', nargs='?', default='all', choices=['all','voice','timeline','render','preview'])
    args = parser.parse_args()
    brief = load(args.brief)
    validate(brief)
    run = args.run.resolve()
    run.mkdir(parents=True, exist_ok=True)
    if args.stage in ('all','voice'):
        dump(run / 'brief.json', brief)
        voice(brief, run)
    if args.stage in ('all','timeline'):
        dump(run / 'brief.json', brief)
        timeline(brief, run)
    if args.stage in ('all','render','preview'):
        from render import render, preview
        timed = load(run / 'timeline.json')
        if args.stage == 'preview':
            preview(timed, run / 'contact-sheet.jpg')
        else:
            sound(timed, run / 'audio' / 'cues.wav')
            render(timed, run)
            preview(timed, run / 'contact-sheet.jpg')


if __name__ == '__main__':
    main()
