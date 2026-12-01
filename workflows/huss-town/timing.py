"""Build shot and caption cues from narration. Measure the repeated breath onsets per clip."""
import json
import math
import re
import wave
from pathlib import Path

import numpy as np

story = json.loads(Path("story.json").read_text())
lines = json.loads(Path("audio/lines.json").read_text())
words = json.loads(Path("audio/vo_kokoro.words.json").read_text())
if [row["voice"] for row in story] != [row["text"] for row in lines]:
    raise SystemExit("Synthesise audio for the current story before building timing.")
if [word["w"] for word in words] != " ".join(row["voice"] for row in story).split():
    raise SystemExit("Align the current voice to the script before building timing.")


def breath_onsets(index):
    with wave.open(f"audio/line_{index:02d}.wav", "rb") as clip:
        rate = clip.getframerate()
        samples = np.frombuffer(clip.readframes(clip.getnframes()), dtype="<i2")
    width = round(rate * .01)
    windows = samples[:len(samples)//width*width].reshape(-1,width)
    active = np.flatnonzero(np.max(np.abs(windows.astype(float)),axis=1)>abs(samples.astype(float)).max()*.16)
    clusters = np.split(active, np.flatnonzero(np.diff(active)>6)+1)
    starts = [float(cluster[0])*width/rate for cluster in clusters if len(cluster)>=5]
    if len(starts) != 3:
        raise SystemExit(f"Expected three clearly separated breaths in audio line {index}, got {starts}")
    return starts


with wave.open("audio/vo_kokoro.wav", "rb") as clip:
    frames=math.ceil((clip.getnframes()/clip.getframerate()+.30)*30)
shots=[]
cursor=0
for i,(row,line) in enumerate(zip(story,lines)):
    spoken=words[cursor:cursor+len(line["text"].split())]
    cursor+=len(spoken)
    beats=[]
    if row["shot"] in ("drill","rescue"):
        beats=breath_onsets(i)
        cues=[{"time": max(0,beat-.02), "text":"HUSS!"} for beat in beats]
    else:
        groups=[]
        for word in spoken:
            if not groups or len(groups[-1])>=3 or re.search(r"[,.!?]$",groups[-1][-1]["w"]):
                groups.append([])
            groups[-1].append(word)
        cues=[
            {"time":0.0 if j==0 else max(0,group[0]["s"]-line["start"]),
             "text":" ".join(item["w"] for item in group).upper()}
            for j,group in enumerate(groups)
        ]
    end=lines[i+1]["start"] if i+1<len(lines) else frames/30
    shots.append({"shot":row["shot"],"start":line["start"],"end":end,"captions":cues,"beats":beats})

Path("timing.json").write_text(json.dumps({"shots":shots,"frames":frames},indent=2)+"\n")
