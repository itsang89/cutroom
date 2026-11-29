"""Drawing and encoding shared by the market reel examples."""
from functools import lru_cache
import json
import subprocess

from PIL import ImageFont

import motion

W, H, FPS = 720, 1280, 30
BG, GRID, BORDER = '#07121b', '#18323d', '#335461'
WHITE, MUTED = '#f1faf9', '#a2b4bf'
GREEN, RED, AMBER = motion.MINT, motion.RED, motion.GOLD
FONT_DIR = '/System/Library/Fonts/'
MONO = FONT_DIR + 'Menlo.ttc'
SANS = FONT_DIR + 'Avenir Next.ttc'


@lru_cache
def font(kind, size):
    return ImageFont.truetype(MONO if kind == 'mono' else SANS, size, index=0)


def label(d, x, y, message, size=20, color=WHITE, anchor='mm', kind='mono', fit=614):
    while size > 10 and font(kind,size).getlength(message) > fit:
        size -= 1
    d.text((x,y),message,font=font(kind,size),fill=color,anchor=anchor)


def clamp(x):
    return max(0,min(1,x))


def ease(x):
    return 1-(1-clamp(x))**3


def smooth(x):
    x=clamp(x)
    return x*x*(3-2*x)


def mix(a,b,f):
    return a+(b-a)*f


def box(d, xy, fill, radius=9, outline=None):
    d.rounded_rectangle(xy,radius,fill,outline,width=1)



def read_timeline(run):
    audio = run / 'audio'
    lines = json.loads((audio / 'timed-lines.json').read_text())
    words = json.loads((audio / 'narration.words.json').read_text())
    if len(words) != sum(len(line['text'].split()) for line in lines):
        raise ValueError('Word and sentence timings disagree. Run the voice stage again.')
    starts = {}
    groups = []
    offset = 0
    for line in lines:
        starts.setdefault(line['scene'], line['start'])
        count = len(line['text'].split())
        items = words[offset:offset+count]
        groups.append([items[i:i+3] for i in range(0,count,3)])
        offset += count
    return lines, starts, groups


def captions(draw, groups, highlights, time):
    for group in groups:
        if not group[0]['s']-.033 <= time < group[-1]['e']+.036:
            continue
        words = [word['w'].strip('.,:!?').upper() for word in group]
        size = 28
        while sum(font('mono', size).getlength(word)+20 for word in words) > 630:
            size -= 1
        widths = [font('mono', size).getlength(word)+20 for word in words]
        x = (W-sum(widths))/2
        for word, meta, width in zip(words, group, widths):
            active = time >= meta['s']
            accent = active and word.lower() in highlights
            if accent:
                box(draw, (x+2,1057,x+width-2,1107), AMBER, 8)
            label(draw, x+width/2, 1082, word, size, BG if accent else WHITE if active else MUTED)
            x += width
        return


def encode(run, name, duration, draw_frame):
    temporary = run / 'rendering.mp4'
    filters = (
        '[1:a]highpass=f=78,equalizer=f=310:t=q:w=1:g=-2.5,equalizer=f=2850:t=q:w=1:g=2.5,'
        'acompressor=threshold=0.16:ratio=2.7:attack=8:release=85:makeup=1.35,apad,'
        'aformat=channel_layouts=stereo[voice];[2:a]volume=0.8[score];'
        '[voice][score]amix=inputs=2:duration=shortest:normalize=0,loudnorm=I=-15:LRA=7:TP=-1.5[a]'
    )
    command = ['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
               '-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',str(run/'audio'/'narration.wav'),
               '-i',str(run/'audio'/'effects.wav'),'-filter_complex',filters,'-map','0:v','-map','[a]',
               '-vf','scale=1080:1920:flags=lanczos,setsar=1','-c:v','libx264','-preset','veryfast',
               '-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','48000',
               '-movflags','+faststart','-t',str(duration),str(temporary)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as ffmpeg:
        with ffmpeg.stdin:
            for i in range(round(duration*FPS)):
                ffmpeg.stdin.write(draw_frame(i/FPS).tobytes())
        if ffmpeg.wait():
            raise RuntimeError('FFmpeg could not encode the reel.')
    temporary.replace(run / name)
