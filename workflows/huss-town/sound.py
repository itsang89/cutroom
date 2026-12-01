"""Make an original synth bed and effects aligned to the shot and breath cues."""
import json
from pathlib import Path

import numpy as np
import soundfile as sf

RATE=48000
timing=json.loads(Path("timing.json").read_text())
duration=timing["frames"]/30
mix=np.zeros(round(RATE*duration))
rng=np.random.default_rng(12)
shots={shot["shot"]:shot for shot in timing["shots"]}


def add(start,samples,gain):
    offset=round(start*RATE)
    part=samples[:len(mix)-offset]
    mix[offset:offset+len(part)]+=gain*part


def time(length):
    return np.arange(round(length*RATE))/RATE


def sweep(length,start,end,decay):
    t=time(length)
    phase=2*np.pi*(start*t+(end-start)*t*t/(2*length))
    return np.sin(phase)*np.minimum(t/.009,1)*np.exp(-t/decay)


def noise(length):
    t=time(length)
    raw=rng.normal(0,.7,len(t))
    smooth=np.convolve(raw,np.ones(5)/5,mode="same")
    return smooth*np.sin(np.pi*t/length)**2


def chord(length, notes):
    t=time(length)
    envelope=np.minimum(t/.016,1)*np.exp(-t/.14)
    return sum((np.sin(2*np.pi*n*t)+.19*np.sin(4*np.pi*n*t)) for n in notes)*envelope/len(notes)


for i,beat in enumerate(np.arange(0,duration,.47)):
    if any(shots[name]["start"]<=beat<shots[name]["end"] for name in ("drill","hole","rescue")):
        continue
    add(beat,sweep(.24,88,43,.07),.047 if i%2==0 else .037)
    if i%4 in (1,3):
        add(beat,noise(.07),.045)
    chords=((196,246.94,293.66),(164.81,196,261.63))
    add(beat+.03,chord(.27,chords[(i//4)%2]),.033)

for name in ("drill","rescue"):
    start=shots[name]["start"]
    for index,relative in enumerate(shots[name]["beats"]):
        at=start+relative
        add(at,noise(.18),.125)
        add(at+.23,sweep(.18,255+index*30,103,.050),.182)
        add(at+.23,noise(.07),.10)

hole=shots["hole"]["start"]+(shots["hole"]["end"]-shots["hole"]["start"])*.37
add(hole,sweep(.62,140,36,.25),.22)
add(hole,noise(.48),.28)
add(shots["label"]["start"]+.41,sweep(.39,740,280,.13),.115)
for step in range(4):
    add(shots["exit"]["start"]+step*.31,sweep(.09,185,74,.036),.065)

sf.write("audio/bed-and-effects.wav",mix,RATE)
