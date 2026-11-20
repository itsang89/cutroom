"""Synthesize, preview, or render either of the market reel examples."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import wave

TEMPLATE = Path(__file__).resolve().parent
KIT = TEMPLATE.parents[1] / 'tools' / 'claude-animation-skills' / 'kit'
VOICE_PY = KIT / '.venv' / 'bin' / 'python'
TTS = KIT.parent / 'skills' / 'stick-figure' / 'engine' / 'tools' / 'tts_kokoro.py'
EXAMPLES = {'double-bottom': 'double_bottom.py', 'momentum': 'momentum.py'}
SENTENCE_PAUSE = .36
DECISION_PAUSE = 2


def write_json(path, content):
    path.write_text(json.dumps(content, indent=2) + '\n')


def sentence_script(cues):
    return [(key, title, sentence) for key, speech, title in cues
            for sentence in re.split(r'(?<=[.!?])\s+', speech.strip())]


def time_narration(sentences, directory):
    with wave.open(str(directory / 'line_00.wav')) as first:
        params = first.getparams()
    sample = 0
    timing = []
    with wave.open(str(directory / 'narration.wav'), 'wb') as output:
        output.setparams(params)
        for index, (key, title, text) in enumerate(sentences):
            with wave.open(str(directory / f'line_{index:02}.wav')) as source:
                count = source.getnframes()
                timing.append({'scene':key, 'title':title, 'text':text,
                               'start':sample/params.framerate, 'dur':count/params.framerate})
                output.writeframes(source.readframes(count))
            next_scene = sentences[index+1][0] if index+1 < len(sentences) else None
            pause = DECISION_PAUSE if key == 'countdown' and next_scene != key else SENTENCE_PAUSE
            pause_frames = round(pause * params.framerate)
            output.writeframes(bytes(pause_frames * params.nchannels * params.sampwidth))
            sample += count + pause_frames
    write_json(directory / 'timed-lines.json', timing)


def build_voice(run, cues):
    if not VOICE_PY.is_file() or not TTS.is_file():
        raise SystemExit('The project’s local voice kit is missing. See the template README.')
    sentences = sentence_script(cues)
    write_json(run / 'cues.json', cues)
    write_json(run / 'script.json', [sentence for _, _, sentence in sentences])
    with tempfile.TemporaryDirectory(prefix='market-reel-') as temp:
        subprocess.run([str(VOICE_PY), str(TTS), 'am_adam', '1.12'], cwd=run,
                       env=dict(os.environ, TMPDIR=temp), check=True)
    time_narration(sentences, run / 'audio')
    subprocess.run([str(VOICE_PY), str(KIT / 'words.py'), str(run / 'audio' / 'narration.wav'),
                    str(run / 'script.json')], cwd=run, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('example', choices=EXAMPLES)
    parser.add_argument('run', type=Path)
    parser.add_argument('stage', nargs='?', choices=['all', 'voice', 'preview', 'render'], default='all')
    parser.add_argument('--cues', type=Path, help='Override the example script and headings.')
    args = parser.parse_args()
    run = args.run.resolve()
    if args.cues and args.stage in ('preview', 'render'):
        parser.error('--cues requires the voice or all stage.')
    standard = json.loads((TEMPLATE / f'{args.example}.json').read_text())
    chosen = json.loads(args.cues.read_text()) if args.cues else standard
    if [row[0] for row in chosen] != [row[0] for row in standard]:
        parser.error('Keep the example’s scene keys in order when editing this script.')
    if args.stage in ('all', 'voice'):
        run.mkdir(parents=True, exist_ok=True)
        build_voice(run, chosen)
    if args.stage in ('all', 'preview', 'render'):
        stage = 'preview' if args.stage == 'preview' else 'render'
        timed = run / 'audio' / 'timed-lines.json'
        if not timed.is_file():
            parser.error('Run the voice stage before previewing or rendering.')
        scene_order = list(dict.fromkeys(line['scene'] for line in json.loads(timed.read_text())))
        if scene_order != [row[0] for row in standard]:
            parser.error('The voice timeline belongs to a different example.')
        subprocess.run([sys.executable, str(TEMPLATE / EXAMPLES[args.example]), str(run), stage], check=True)


if __name__ == '__main__':
    main()
