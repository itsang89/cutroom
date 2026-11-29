"""Finance reel: story.json -> Cantonese voice (edge-tts) -> timeline + mix -> index.html for HyperFrames.

Usage (repo root, outside the sandbox because edge-tts needs network and uv's cache):
  tools/claude-animation-skills/kit/.venv/bin/python workflows/finance-reel/build.py workflows/finance-reel/story.json runs/finance-reel/<run-id>
Then: workflows/finance-reel/render.sh runs/finance-reel/<run-id>
Voice clips are cached by voice+rate+text, so editing one line only regenerates that line.
"""
import hashlib, json, re, shutil, subprocess, sys, time
from pathlib import Path
import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SR = 48000
GAP, GAP_Q, SCENE_GAP = 0.18, 0.32, 0.35   # silence after a line, after ？！, extra between scenes
HOOK_AT, TAIL, END_CARD = 0.45, 0.6, 2.2    # hook voice start, hold after last line, silent end card
FONT = ROOT / 'tools/fonts/NotoSansHK.ttf'
FONT_URL = 'https://github.com/google/fonts/raw/main/ofl/notosanshk/NotoSansHK%5Bwght%5D.ttf'
GSAP = ROOT / 'tools/claude-animation-skills/kit/vendor/gsap.min.js'


def tts(text, voice, rate, cache):
    """One edge-tts clip -> mono float32 at SR, leading/trailing silence trimmed."""
    key = hashlib.sha1(f'{voice}|{rate}|{text}'.encode()).hexdigest()[:12]
    wav = cache / f'{key}.wav'
    if not wav.exists():
        mp3 = cache / f'{key}.mp3'
        for attempt in range(4):  # the free edge endpoint drops requests now and then
            r = subprocess.run(['uvx', 'edge-tts', '--voice', voice, f'--rate={rate}', '--text', text, '--write-media', str(mp3)],
                               capture_output=True, text=True)
            if r.returncode == 0: break
            time.sleep(2 + 3 * attempt)
        else:
            sys.exit(f'edge-tts failed for {text!r}: {r.stderr[-400:]}')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(mp3), '-ac', '1', '-ar', str(SR), str(wav)], check=True)
    a, _ = sf.read(wav, dtype='float32')
    on = np.flatnonzero(np.abs(a) > 0.01)
    return a[max(0, on[0] - int(.025 * SR)): on[-1] + int(.05 * SR)] if len(on) else a


def chunks(text, dur, start):
    """Split a spoken line into subtitle groups at punctuation; time them by character count."""
    parts = [p for p in re.split(r'(?<=[，。！？、])', text) if p.strip()]
    merged = []
    for p in parts:   # glue tiny fragments (<5 chars) onto the previous group
        if merged and len(re.sub(r'[，。！？、]', '', p)) < 5:
            merged[-1] += p
        else:
            merged.append(p)
    weights = [len(re.sub(r'[，。！？、\s]', '', p)) or 1 for p in merged]
    out, t = [], start
    for p, w in zip(merged, weights):
        d = dur * w / sum(weights)
        out.append(dict(text=re.sub(r'[，。、]', '', p).strip(), start=round(t, 3), end=round(t + d, 3)))
        t += d
    return out


# ---------------------------------------------------------------- synth sound (no assets needed)
def env(n, a=0.005, decay=6.0):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-decay * t)


def sfx_hit():      # intro impact: low sine drop + noise burst
    n = int(1.2 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(1)
    return .7 * env(n, decay=4) * np.sin(2 * np.pi * (90 * t - 25 * t * t)) + .25 * env(n, decay=18) * rng.standard_normal(n)


def sfx_whoosh():   # card entry: filtered noise swell
    n = int(.45 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(2)
    x = np.convolve(rng.standard_normal(n), np.ones(24) / 24, 'same')
    return .5 * x * np.sin(np.pi * t / t[-1]) ** 2


def sfx_pop(f=720):  # row / chip reveal
    n = int(.14 * SR); t = np.arange(n) / SR
    return .32 * env(n, a=.002, decay=30) * np.sin(2 * np.pi * f * t * (1 + 2 * np.exp(-40 * t)))


def sfx_stamp():    # stamp slam
    n = int(.6 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(3)
    return .8 * env(n, a=.001, decay=10) * np.sin(2 * np.pi * 60 * t) + .35 * env(n, a=.001, decay=35) * rng.standard_normal(n)


def load_audio(path):
    """Any audio file -> mono float32 at SR."""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)


def cut_clip(clip, dur, out):
    """Trim + centre-crop a 16:9 source to a muted 1080x1920 30 fps clip. Cached by its params."""
    key = hashlib.sha1(json.dumps([clip, round(dur, 2)], sort_keys=True).encode()).hexdigest()[:10]
    dst = out / 'assets/clips' / f'{key}.mp4'
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        x, y, z = clip.get('x', .5), clip.get('y', .5), clip.get('zoom', 1)   # crop centre 0..1; zoom >1 crops tighter (cut a TV lower-third with y=0)
        vf = f"crop=ih/{z}*9/16:ih/{z}:(iw-ih/{z}*9/16)*{x}:(ih-ih/{z})*{y},scale=1080:1920:flags=lanczos,fps=30"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(clip['from']), '-t', f'{dur + .1:.2f}', '-i', str(ROOT / clip['src']),
                        '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', str(dst)], check=True)
    return dst.relative_to(out).as_posix()


def smooth(x, sec):
    k = max(1, int(sec * SR)); return np.convolve(x, np.ones(k) / k, mode='same')


def main():
    story_path, out = Path(sys.argv[1]), Path(sys.argv[2])
    story = json.loads(story_path.read_text())
    out.mkdir(parents=True, exist_ok=True)
    (out / 'voice').mkdir(exist_ok=True)
    shutil.copy(story_path, out / 'story.json')
    voice, rate = story['voice'], story['rate']

    # 1. voice + timeline
    clips, t = [], HOOK_AT
    a = tts(story['hook']['say'], voice, rate, out / 'voice')
    clips.append((t, a)); hook_end = t + len(a) / SR
    t = hook_end + GAP_Q
    scenes = []
    for sc in story['scenes']:
        t += SCENE_GAP
        s0, lines = t, []
        for text in sc['lines']:
            a = tts(text, voice, rate, out / 'voice')
            d = len(a) / SR
            lines.append(dict(text=text, start=round(t, 3), end=round(t + d, 3), subs=chunks(text, d, t)))
            clips.append((t, a))
            t += d + (GAP_Q if text.rstrip()[-1] in '？！' else GAP)
        scenes.append(dict(card=sc.get('card'), clip=sc.get('clip'), chip=sc.get('chip'), start=round(s0 - SCENE_GAP * .6, 3), lines=lines))
    for i, sc in enumerate(scenes):
        sc['end'] = scenes[i + 1]['start'] if i + 1 < len(scenes) else round(t + TAIL, 3)
    end_at = scenes[-1]['end']
    total = round(end_at + END_CARD, 2)

    # 2. audio mix: voice, ducked music, sfx on visual events
    n = int(total * SR)
    vo = np.zeros(n, np.float32)
    for s, a in clips:
        i = int(s * SR); vo[i:i + len(a)] += a[:n - i]
    vo *= .9 / max(1e-6, np.abs(vo).max())
    act = smooth((smooth(np.abs(vo), .05) > .02).astype(float), .15)
    tt = np.arange(n) / SR
    gain = (1 - .65 * act) * np.clip(tt / .5, 0, 1) * np.clip((end_at + 1.0 - tt) / 1.0, 0, 1)
    mix = vo.copy()
    if story.get('music'):   # real track, looped if short, ducked under the voice
        m = story['music']
        bed = load_audio(ROOT / m['src'])[int(m.get('start', 0) * SR):]
        bed = np.tile(bed, n // len(bed) + 1)[:n]
        bed *= m.get('gain', .12) / max(1e-6, np.sqrt(np.mean(bed ** 2)) / .1)   # gain relative to ~-20 dBFS RMS
        mix += bed * gain

    def put(x, at):
        i = int(at * SR); e = min(n, i + len(x)); mix[i:e] += x[:e - i]
    put(sfx_hit(), HOOK_AT - .05)
    for sc in scenes:
        put(sfx_whoosh(), sc['start'])
        c = sc['card'] or {}
        for item in c.get('chips', []) + c.get('rows', []):
            put(sfx_pop(), sc['lines'][item['at']]['start'])
        if 'stamp_at' in c: put(sfx_stamp(), sc['lines'][c['stamp_at']]['start'])
        if 'cta_at' in c: put(sfx_pop(900), sc['lines'][c['cta_at']]['start'])
    put(sfx_pop(520), end_at)
    mix *= .95 / np.abs(mix).max()
    (out / 'assets/fonts').mkdir(parents=True, exist_ok=True)
    (out / 'assets/vendor').mkdir(parents=True, exist_ok=True)
    sf.write(out / 'assets/mix.wav', mix, SR, subtype='PCM_16')

    # 3. assets + html
    if not FONT.exists():
        FONT.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(['curl', '-sL', '-o', str(FONT), FONT_URL], check=True)
    shutil.copy(FONT, out / 'assets/fonts/NotoSansHK.ttf')
    shutil.copy(GSAP, out / 'assets/vendor/gsap.min.js')
    # footage: hook clip runs 0 -> first scene; each scene clip runs its scene
    vids = []
    if story['hook'].get('clip'): vids.append((0, scenes[0]['start'], story['hook']['clip']))
    vids += [(sc['start'], sc['end'], sc['clip']) for sc in scenes if sc.get('clip')]
    tags = []
    for i, (s0, s1, clip) in enumerate(vids):
        src = cut_clip(clip, s1 - s0, out)
        tags.append(f'<video id="v{i}" class="clip fv" src="{src}" muted playsinline data-start="{s0}" data-duration="{round(s1 - s0, 3)}" data-track-index="1"></video>')
        clip['start'], clip['end'] = s0, round(s1, 3)
    tl = dict(total=total, hook=dict(lines=story['hook']['lines'], start=HOOK_AT, end=round(hook_end + .25, 3), clip=story['hook'].get('clip')),
              scenes=scenes, end_at=end_at, brand=story['brand'], source=story['source'], disclaimer=story['disclaimer'], credits=story.get('credits', ''))
    (out / 'timeline.json').write_text(json.dumps(tl, indent=1, ensure_ascii=False))
    html = (HERE / 'template.html').read_text().replace('__TIMELINE__', json.dumps(tl, ensure_ascii=False)).replace('__TOTAL__', f'{total}').replace('<!--VIDEOS-->', '\n'.join(tags))
    (out / 'index.html').write_text(html)
    chars = sum(len(re.sub(r'[，。！？、\s]', '', L['text'])) for sc in scenes for L in sc['lines'])
    print(f'total {total}s, {chars} chars voiced, {chars / (end_at - HOOK_AT):.2f} chars/s')
    print(f"{HOOK_AT:6.2f} HOOK {story['hook']['say']}")
    for sc in scenes:
        print(f"{sc['start']:6.2f} [{(sc['card'] or {}).get('type', 'footage')}]")
        for L in sc['lines']:
            print(f"{L['start']:9.2f} {L['text']}")


if __name__ == '__main__':
    main()
