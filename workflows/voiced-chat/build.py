"""IKEA Format B v2: voiced text drama + code-made obby loop. Run with the kit venv:
    tools/claude-animation-skills/kit/.venv/bin/python runs/voiced-chat/2026-11-20-B2-ikea/build.py
Writes voice/*.wav (cached by text), timeline.json, assets/mix.wav, index.html. Render with render.sh.
"""
import hashlib, json, os, re, shutil, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').exists())  # ponytail: works from workflows/ and from a run-dir copy
KIT = ROOT / 'tools/claude-animation-skills/kit'
SR = 24000

# who: (kokoro voice, speed, display name)
CAST = {'key': ('bm_george', 1.0, 'Allen Key'), 'you': ('am_puck', 1.08, 'Me')}
# (who, bubble text, extra) — extra: 'photo' = wardrobe photo in the bubble, 'beat' = silence + typing before it
LINES = [
    ('key', "It's me. Your Allen key. Stop looking under the couch.", None),
    ('you', 'My Allen key can TEXT?', None),
    ('key', 'You called me “the little thingy.” I left.', None),
    ('you', 'I have ONE screw left!', None),
    ('key', 'And three “spare” screws in your pocket.', None),
    ('you', 'Fine. Where are you?', None),
    ('key', 'Inside the wardrobe.', None),
    ('you', 'The doors won’t open.', 'photo'),
    ('key', 'Yeah. I texted you from inside your jacket.', 'beat'),
    ('you', '…I hung it up already.', None),
    ('key', 'I know. Say my real name and I’ll open it.', None),
    ('you', '…Little thingy?', None),
]
LEFT = 'Allen Key left the chat'  # silent system line + sting after the last bubble
POP_LEAD, GAP, GAP_Q, BEAT, TAIL = 0.08, 0.16, 0.28, 1.15, 2.4


def say(text):  # spoken form: plain quotes, no ellipsis, lower-case shouting
    t = text.replace('“', '').replace('”', '').replace('’', "'").replace('…', '')
    return re.sub(r'\b[A-Z]{3,}\b', lambda m: m.group().lower(), t)


def kokoro():
    from kokoro_onnx import Kokoro, EspeakConfig
    import espeakng_loader
    data = espeakng_loader.get_data_path()
    if len(data) > 100:  # espeak-ng breaks on long paths (same workaround as stick-figure/tts_kokoro.py)
        short = os.path.join(tempfile.gettempdir(), 'kokoro-espeak-ng-data')
        if not os.path.exists(os.path.join(short, 'phontab')):
            shutil.rmtree(short, ignore_errors=True); shutil.copytree(data, short)
        data = short
    return Kokoro(str(KIT / 'models/kokoro-v1.0.onnx'), str(KIT / 'models/voices-v1.0.bin'),
                  espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=data))


def voices():
    """one wav + word timings per line, cached by voice+speed+text (never regenerate what exists)"""
    sys.path.insert(0, str(HERE))
    import words_kit
    words_kit.KIT = str(KIT)
    (HERE / 'voice').mkdir(exist_ok=True)
    k, out = None, []
    for i, (who, text, _) in enumerate(LINES):
        v, speed, _ = CAST[who]
        key = hashlib.sha1(f'{v}|{speed}|{say(text)}'.encode()).hexdigest()[:8]
        wav, wj = HERE / f'voice/{i:02d}-{who}-{key}.wav', HERE / f'voice/{i:02d}-{who}-{key}.words.json'
        if not wav.exists():
            k = k or kokoro()
            s, sr = k.create(say(text), voice=v, speed=speed, lang='en-us')
            idx = np.where(np.abs(s) > 0.01)[0]
            sf.write(wav, s[max(0, idx[0] - int(.02 * sr)): idx[-1] + int(.06 * sr)], sr)
        if not wj.exists():
            ws = words_kit.timings(str(wav), text)  # Parakeet, respelled as the bubble text
            wj.write_text(json.dumps(ws))
        out.append((sf.read(wav)[0].astype(np.float32), json.loads(wj.read_text())))
    return out


def tone(n, f):
    t = np.arange(n) / SR
    return t, np.sin(2 * np.pi * f * t)


def music_bed(total):  # original synthesized pluck bed, 100 BPM (from 2026-11-19-B build.py)
    t = np.arange(int(total * SR)) / SR
    beat = .6
    k = (t // beat).astype(int); u = t % beat
    bass = np.array([110, 98, 130.81, 82.41])[(k // 4) % 4]
    note = bass * np.array([2, 3, 4, 2.5, 3, 2, 4, 3])[k % 8]
    pluck = (np.sin(2 * np.pi * note * u) + .23 * np.sin(4 * np.pi * note * u)) * np.exp(-9 * u) * np.minimum(1, u * 95)
    low = np.sin(2 * np.pi * bass * u) * np.exp(-5 * u) * np.minimum(1, u * 65)
    tt = (t + beat / 2) % beat
    tick = np.sin(2 * np.pi * 1200 * tt) * np.exp(-91 * tt) * np.minimum(1, tt * 360)
    return .075 * pluck + .086 * low + .013 * tick


def sfx_pop(f):
    n = int(.14 * SR); t = np.arange(n) / SR
    return .34 * np.exp(-36 * t) * np.minimum(1, t * 220) * (np.sin(2 * np.pi * (f * t - 730 * t * t)) + .22 * np.sin(2 * np.pi * f * 1.7 * t))


def sfx_boom():
    n = int(.9 * SR); t = np.arange(n) / SR
    return .55 * np.exp(-4.5 * t) * np.sin(2 * np.pi * (70 * t - 18 * t * t)) * np.minimum(1, t * 400)


def sfx_sting():  # bright chord hit for the punchline
    n = int(1.4 * SR); t = np.arange(n) / SR
    env = np.exp(-3 * t) * np.minimum(1, t * 300)
    return .07 * env * sum(np.sin(2 * np.pi * f * t) for f in (220, 277.18, 329.63, 440))


def smooth(x, sec):
    n = max(1, int(sec * SR)); return np.convolve(x, np.ones(n) / n, mode='same')


def main():
    takes = voices()
    lines, t = [], 0.0
    for i, ((who, text, extra), (a, ws)) in enumerate(zip(LINES, takes)):
        if extra == 'beat':
            typing = (t, t + BEAT); t += BEAT
        appear = t
        vstart = appear + (0.12 if i == 0 else POP_LEAD)
        d = len(a) / SR
        lines.append(dict(who=who, text=text, extra=extra, appear=round(appear, 3), start=round(vstart, 3), end=round(vstart + d, 3),
                          words=[[round(vstart + w['s'], 3), round(vstart + w['e'], 3)] for w in ws]))
        t = vstart + d + (GAP_Q if text.rstrip().endswith(('?', '!')) else GAP)
    total = round(lines[-1]['end'] + TAIL, 2)
    n = int(total * SR)
    voice = np.zeros(n, np.float32)
    for L, (a, _) in zip(lines, takes):
        s = int(L['start'] * SR); voice[s:s + len(a)] += a
    voice *= .92 / max(1e-6, np.abs(voice).max())
    # music: ducked under voices, silent from the beat through the reveal + punchline, back for the tail
    act = smooth((smooth(np.abs(voice), .05) > .015).astype(float), .12)
    gain = 1 - .72 * act
    beat0 = typing[0]
    left_at = round(lines[-1]['end'] + .7, 3)
    tt = np.arange(n) / SR
    gain *= np.clip((beat0 + .05 - tt) / .1, 0, 1) + np.clip((tt - left_at) / .05, 0, 1)
    gain *= np.minimum(1, np.minimum(tt * 8, (total - tt) * 1.5))
    mix = voice + music_bed(total)[:n] * gain * 1.35
    def put(x, at):
        s = int(at * SR); e = min(n, s + len(x)); mix[s:e] += x[:e - s]
    for L in lines:
        put(sfx_pop(580 if L['who'] == 'key' else 465), L['appear'])
    for k in range(3):  # soft ticks while the key is typing in the silence
        put(.35 * sfx_pop(900), typing[0] + .25 + k * .3)
    put(sfx_boom(), next(L for L in lines if L['extra'] == 'beat')['appear'])
    put(sfx_sting(), left_at)
    mix *= .95 / np.abs(mix).max()
    (HERE / 'assets').mkdir(exist_ok=True)
    sf.write(HERE / 'assets/mix.wav', mix, SR, subtype='PCM_16')
    tl = dict(total=total, left=[left_at, LEFT], typing=[round(typing[0], 3), round(typing[1], 3)], lines=lines, names={k: v[2] for k, v in CAST.items()})
    (HERE / 'timeline.json').write_text(json.dumps(tl, indent=1, ensure_ascii=False))
    html = (HERE / 'template.html').read_text().replace('__TIMELINE__', json.dumps(tl, ensure_ascii=False)).replace('__TOTAL__', f'{total}')
    (HERE / 'index.html').write_text(html)
    words = sum(len(L['words']) for L in lines)
    print(f'total {total}s, {words} words, {words / total:.2f} words/s')
    for L in lines:
        print(f"{L['appear']:6.2f} {L['who']:4} {L['text']}")


if __name__ == '__main__':
    main()
