"""Mix original prop and floor effects, with an optional local music bed."""
import json
import os
from pathlib import Path
import subprocess

import numpy as np
import soundfile as sf

RATE = 48000
timing = json.loads(Path("timing.json").read_text())
voice, rate = sf.read("audio/voice.wav", always_2d=True)
if rate != RATE or len(voice) != timing["frames"]*RATE//30:
    raise SystemExit("Run align to create the voice track for the current timeline.")
mix = np.repeat(voice, 2, axis=1)
rng = np.random.default_rng(12)

music = os.environ.get("HUSS_MUSIC")
if music:
    gain = float(os.environ.get("HUSS_MUSIC_GAIN", ".10"))
    if not 0 <= gain <= 1:
        raise SystemExit("HUSS_MUSIC_GAIN must be between 0 and 1.")
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", music, "-t", str(len(mix)/RATE),
        "-ac", "2", "-ar", str(RATE), "-f", "f32le", "-"
    ])
    bed = np.frombuffer(raw, dtype="<f4").reshape(-1, 2).copy()[:len(mix)]
    bed = np.pad(bed, ((0, len(mix)-len(bed)), (0,0)))
    envelope = np.full(len(mix), gain)
    for shot in timing["shots"]:
        if shot["beats"] or shot["shot"] == "hole":
            start, end = round(shot["start"]*RATE), round(shot["end"]*RATE)
            envelope[start:end] *= .12
            fade = min(2400, end-start)
            envelope[start:start+fade] += np.linspace(.88*gain, 0, fade)
            envelope[end-fade:end] += np.linspace(0, .88*gain, fade)
    bed[-min(len(bed), 7200):] *= np.linspace(1, 0, min(len(bed), 7200))[:, None]
    mix += bed * envelope[:, None]


def hit(at, duration, start, finish, gain, grit):
    t = np.arange(round(duration*RATE))/RATE
    phase = 2*np.pi*(start*t+(finish-start)*t*t/(2*duration))
    noise = np.convolve(rng.normal(0,1,len(t)), np.ones(5)/5, mode="same")
    effect = (np.sin(phase)+noise*grit)*np.minimum(t/.007,1)*np.exp(-t/(duration*.28))
    offset = round(at*RATE)
    end = min(len(mix), offset+len(effect))
    if end > offset:
        mix[offset:end] += effect[:end-offset, None]*gain


for shot in timing["shots"]:
    start = shot["start"]
    for i, beat in enumerate(shot["beats"]):
        last = i == len(shot["beats"])-1
        landing = .25 if last else min(.19, shot["beats"][i+1]-beat-.02)
        hit(start+beat+landing, .14, 285+i*20, 85, .072, .9)
    if shot["shot"] == "hole":
        at = start+(shot["end"]-start)*.28
        hit(at, .49, 104, 31, .16, 2.1)
    if shot["shot"] == "exit":
        for at in np.arange(start+.12, shot["end"]-.08, .28):
            hit(at, .08, 170, 80, .035, .9)
sf.write("audio/mix.wav", np.clip(mix,-1,1), RATE)
