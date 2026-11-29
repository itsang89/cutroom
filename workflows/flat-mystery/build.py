#!/usr/bin/env python3
"""Murder-mystery explainer build helpers. Run with kit/.venv/bin/python from this folder.

    build.py timing    # audio/vo_kokoro.words.json -> timing.js (WORDS, CAPTIONS, CUES, DURATION)
    build.py sfx       # CUES -> audio/sfx.wav (synthesized, $0)
    build.py mix       # silent.mp4 + vo + sfx -> final.mp4 (1080x1920 H.264, AAC, 30 fps)
"""
import json
import re
import subprocess
import sys

import numpy as np
import soundfile as sf

SR = 44100
HOLD = 0.9          # seconds after the last word
WORDS = json.load(open('audio/vo_kokoro.words.json'))

# cue name -> (word as spelled in script.json, occurrence). The scene plan in index.html keys off these.
CUE_WORDS = {
    'bedroom': ('bedroom', 1), 'ruining': ('ruining', 1),
    'phone': ('Suspect', 1), 'phoneTag': ('phone.', 1), 'glows': ('glows.', 1), 'buzzes': ('buzzes.', 1), 'knows': ('knows', 1),
    'tonight': ('But', 1), 'face': ('face', 1), 'silent': ('silent.', 1), 'clear1': ('Cleared.', 1),
    'temp': ('Suspect', 2), 'tempTag': ('temperature.', 1), 'hot': ('Too', 1), 'cold': ('Too', 2),
    'thermo': ('But', 2), 'fine': ('fine.', 1), 'clear2': ('Cleared.', 2),
    'light': ('Suspect', 3), 'lightTag': ('street', 1), 'curtains': ('The', 1), 'closed': ('closed.', 1), 'clear3': ('Cleared.', 3),
    'which': ('Which', 1), 'nobody': ('nobody', 1), 'chair': ('The', 2), 'chairTag': ('Chair.', 1),
    'buried': ('Buried', 1), 'hoodies': ('hoodies,', 1), 'jeans': ('jeans,', 1), 'towel': ('towel', 1), 'damp': ('damp.', 1),
    'dark': ('At', 1), 'someone': ('someone', 1), 'watching': ('Watching', 1),
    'fix': ('The', 3), 'home': ('home.', 1), 'pax': ('PAX', 1), 'hangers': ('Hoodies', 1), 'shelves': ('Jeans', 1),
    'again': ('The', 4), 'closedCase': ('Case', 1),
}


def cues():
    out = {}
    for name, (w, n) in CUE_WORDS.items():
        hits = [x for x in WORDS if x['w'] == w]
        if len(hits) < n:
            sys.exit(f'cue {name}: word {w!r} #{n} not in the voiceover')
        out[name] = round(hits[n - 1]['s'], 3)
    out['end'] = round(WORDS[-1]['e'] + HOLD, 3)
    return out


SMALL = {'a', 'an', 'the', 'at', 'to', 'of', 'in', 'on', 'and', 'or', 'but', 'for', 'with', 'by', 'it', 'is', 'like', 'as', 'so'}


def captions(maxw=3, maxc=16):
    """1-3 word groups, broken at punctuation (copied from 2026-11-19-A-ikea/captions.py)"""
    groups, cur = [], []
    for i, w in enumerate(WORDS):
        cur.append(w)
        text = ' '.join(x['w'] for x in cur)
        stop = re.search(r'[.,?!;:]$', w['w'])
        dangling = w['w'].lower() in SMALL and i + 1 < len(WORDS)
        if stop or len(cur) >= maxw or (len(text) >= maxc and not dangling):
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    return [[round(g[0]['s'], 2), re.sub(r'[.,;:]+$', '', ' '.join(x['w'] for x in g))] for g in groups]


def timing():
    c = cues()
    caps = captions()
    js = (f'window.CUES = {json.dumps(c)};\n'
          f'window.CAPTIONS = {json.dumps(caps)};\n'
          f'window.DURATION = {c["end"]};\n')
    open('timing.js', 'w').write(js)
    print(f'timing.js: {len(c)} cues, {len(caps)} captions, {c["end"]} s')
    print(max(len(t.split()) for _, t in caps), 'max words per caption')


# ------------------------------------------------------------------ sound effects, all synthesized
def env(n, a=0.005, r=0.1):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / r)


def noise(d, seed):
    return np.random.default_rng(seed).standard_normal(int(d * SR))


def lowpass(x, k):
    return np.convolve(x, np.ones(k) / k, mode='same')


def pop(d=0.12, f0=900, f1=500):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, n)) / SR) * env(n, .002, .03)


def whoosh(d=0.35, seed=1):
    x = noise(d, seed); n = len(x)
    shape = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    return lowpass(x, 9) * shape * 0.5


def stamp():
    n = int(0.35 * SR); t = np.arange(n) / SR
    thud = np.sin(2 * np.pi * 70 * t) * env(n, .002, .08)
    click = lowpass(noise(0.35, 7), 3) * env(n, .001, .015)
    return thud * 1.0 + click * 0.6


def sting():
    n = int(1.4 * SR); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * 48 * t) * env(n, .003, .5)
    hit = lowpass(noise(1.4, 3), 5) * env(n, .001, .06)
    stab = sum(np.sin(2 * np.pi * f * t) for f in (220, 233, 311)) / 3 * env(n, .01, .35)
    return boom + 0.5 * hit + 0.35 * stab


def buzz():
    n = int(0.55 * SR); t = np.arange(n) / SR
    sq = np.sign(np.sin(2 * np.pi * 140 * t)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 9 * t)))
    return lowpass(sq, 12) * 0.35 * np.minimum(1, (0.55 - t) / 0.05)


def ding(f=1320):
    n = int(0.6 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2.01 * t)) * env(n, .002, .18) * 0.6


def drip():
    return pop(0.18, 1500, 400) * 0.8


def drone():
    n = int(1.6 * SR); t = np.arange(n) / SR
    swell = np.minimum(1, t / 1.0) * np.minimum(1, (1.6 - t) / 0.3)
    return (np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 58.3 * t) + 0.3 * np.sin(2 * np.pi * 110 * t)) * swell * 0.5


def chime():
    return sum(np.pad(ding(f), (int(i * 0.09 * SR), int(0.9 * SR)))[:int(0.9 * SR)] for i, f in enumerate((880, 1109, 1319))) * 0.6


def sfx():
    c = cues()
    track = np.zeros(int((c['end'] + 1) * SR))

    def put(t, x, db):
        i = int(t * SR); x = x * 10 ** (db / 20)
        track[i:i + len(x)] += x[:len(track) - i]
    for k in ('phone', 'tonight', 'temp', 'hot', 'cold', 'thermo', 'light', 'curtains', 'which', 'buried', 'dark', 'watching', 'fix', 'hangers', 'shelves', 'again'):
        put(c[k] - 0.12, whoosh(seed=sum(map(ord, k))), -22)
    for k in ('bedroom', 'ruining', 'phoneTag', 'tempTag', 'lightTag', 'hoodies', 'jeans', 'towel', 'pax', 'knows', 'silent'):
        put(c[k] + 0.05, pop(), -20)
    for k in ('clear1', 'clear2', 'clear3'):
        put(c[k] + 0.05, stamp(), -14)
    put(c['closedCase'] + 0.35, stamp(), -10)
    put(c['closedCase'] + 0.45, chime(), -18)
    put(c['chairTag'], sting(), -12)
    put(c['buzzes'], buzz(), -20)
    put(c['fine'], ding(), -18)
    put(c['damp'] + 0.25, drip(), -16)
    put(c['someone'] - 0.2, drone(), -14)
    put(c['fix'] + 0.4, stamp(), -18)          # wardrobe lands
    track /= max(1, np.abs(track).max() / 0.9)
    sf.write('audio/sfx.wav', track, SR)
    print('audio/sfx.wav', round(len(track) / SR, 2), 's')


def mix():
    end = cues()['end']
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'silent.mp4', '-i', 'audio/vo_kokoro.wav', '-i', 'audio/sfx.wav',
                    '-filter_complex', '[1:a]aresample=48000,volume=1.0[v];[2:a]aresample=48000[s];[v][s]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]',
                    '-map', '0:v', '-map', '[a]', '-t', f'{end:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', 'final.mp4'], check=True)
    print('final.mp4')


if __name__ == '__main__':
    {'timing': timing, 'sfx': sfx, 'mix': mix}[sys.argv[1]]()
