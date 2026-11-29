# Synthesized sound effects + a quiet warm pad, $0. Writes audio/effects.wav (48 kHz mono).
# Run from the project with the kit python:  "$PY" sfx.py      Cue times follow the cuts in src/shots.js.
import numpy as np, soundfile as sf

SR, DUR = 48000, 33.6
out = np.zeros(int(SR * DUR))
rng = np.random.default_rng(7)

def add(t, sig, gain=1.0):
    i = int(t * SR); sig = sig[: len(out) - i]; out[i:i + len(sig)] += sig * gain

def env(n, a=0.01, r=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / r)

def whoosh(d=0.35):  # band-limited noise swell for cuts
    n = int(d * SR); x = rng.standard_normal(n)
    x = np.convolve(x, np.ones(24) / 24, 'same')
    return x * np.sin(np.linspace(0, np.pi, n)) ** 2

def pop(f=900, d=0.12):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t * (1 + 2 * np.exp(-t * 40))) * env(n, 0.002, 0.03)

def click(d=0.05):
    n = int(d * SR); return rng.standard_normal(n) * env(n, 0.0005, 0.006)

def chime(f=880, d=1.6):
    n = int(d * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * k * t) / k ** 1.5 for k in (1, 2, 3)) * env(n, 0.005, 0.5)

def pad(t0, t1, freqs, gain):
    n = int((t1 - t0) * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 0.2 * t) * 0.3) for f in freqs) / len(freqs)
    fade = np.minimum(1, np.minimum(t / 1.5, (t1 - t0 - t) / 2.0))
    add(t0, x * fade, gain)

cuts = [2.24, 5.20, 7.44, 8.80, 11.12, 14.32, 15.52, 18.00, 19.04, 20.24, 21.52, 24.00, 26.64, 27.52, 29.28]
for c in cuts: add(c - 0.15, whoosh(), 0.05)
for i in range(4): add(2.24 + 1.1 + i * 0.18, pop(1200 + 150 * i), 0.10)   # sparkles on the finished bed
add(5.20 + 1.2, whoosh(0.5), 0.06)                                         # box lid opens
for t in (8.80 + 0.45, 8.80 + 0.7): add(t, whoosh(0.18), 0.08)             # page flip
for i in range(6): add(18.00 + 0.05 + i * 0.12, pop(700 + 90 * i), 0.10)   # count tags
for t in (19.04 + 0.3, 19.04 + 0.55, 19.04 + 0.8): add(t, click(), 0.25)   # hex key ratchet
add(19.04 + 0.9, pop(220, 0.25), 0.25)                                     # it seats
add(14.32 + 0.15, pop(160, 0.4), 0.22)                                     # ripple thump
for i in range(3): add(21.52 + 1.3 + i * 0.18, pop(500, 0.08), 0.12)       # calendar X's
add(26.64, chime(784), 0.10)                                               # "Except this"
add(30.9, chime(659, 2.5), 0.07)                                           # eyes close
pad(0.0, 26.6, [130.8, 196.0, 261.6], 0.025)                               # C, curious
pad(26.4, DUR, [130.8, 164.8, 196.0, 329.6], 0.04)                         # warmer for the ending
sf.write('audio/effects.wav', out.astype(np.float32), SR)
print('effects.wav', round(DUR, 2), 's peak', round(float(np.abs(out).max()), 3))
