"""Draw the chart-reel timeline without any source footage."""
import math
import re
import subprocess
from bisect import bisect_right
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H, FPS = 720, 1280, 30
INK, MUTED, MINT = '#102a21', '#557267', '#279c73'
PALE, PAPER, RULE = '#d9eee3', '#fbfefa', '#d8e8df'
CORAL, BAR = '#ef9478', '#167755'
COLORS = [INK, MINT, '#a34b38']
FONTS = {'heavy': ('Supplemental/Arial Black.ttf', 0), 'sans': ('Avenir Next.ttc', 2),
         'mono': ('Menlo.ttc', 0), 'serif': ('Supplemental/Didot.ttc', 1)}


@lru_cache
def font(style, size):
    path, index = FONTS[style]
    return ImageFont.truetype('/System/Library/Fonts/' + path, size, index)


def text(d, xy, value, size=15, color=INK, style='mono', anchor='lm', fit=None):
    value = str(value)
    if fit:
        while size > 8 and font(style, size).getlength(value) > fit:
            size -= 1
    d.text(xy, value, font=font(style, size), fill=color, anchor=anchor)


def rounded(d, box, fill, radius=10):
    d.rounded_rectangle(box, radius, fill)


def chip(d, x, y, value, fill=PALE, color=INK, size=15):
    width = min(544, font('mono', size).getlength(value) + 34)
    rounded(d, (x-width/2, y-17, x+width/2, y+17), fill, 15)
    text(d, (x, y), value, size, color, anchor='mm', fit=width-26)


def linear(t):
    return max(0, min(1, t))


def ease(t):
    return 1-(1-linear(t))**3


def bounce(t):
    t = linear(t)-1
    return 1 + 2.3*t**3 + 1.3*t**2


def plot(values, box, domain):
    x, y, w, h = box
    low, high = domain
    return [(x+i*w/(len(values)-1), y+h*(high-v)/(high-low)) for i,v in enumerate(values)]


def partial(points, progress):
    last = (len(points)-1)*linear(progress)
    index = int(last)
    if index == len(points)-1:
        return points
    a, b = points[index:index+2]
    return points[:index+1] + [tuple(x+(y-x)*(last-index) for x,y in zip(a,b))]


def path(d, points, color, width=3):
    if len(points) > 1:
        d.line(points, color, width, joint='curve')


@lru_cache
def background(tone):
    palettes = [((229,244,234), (198,229,211)), ((244,250,247), (222,240,228)),
                ((236,247,240), (209,235,221))]
    top, bottom = palettes[tone]
    strip = Image.new('RGB', (1,H))
    strip.putdata([tuple(round(a+(b-a)*y/(H-1)) for a,b in zip(top,bottom)) for y in range(H)])
    return strip.resize((W,H))


def captions(d, lines, highlights, t):
    for line in lines:
        for group in line['captions']:
            if not group[0]['s']-.012 <= t < group[-1]['e']+.04:
                continue
            width = 620
            size = 50
            labels = [word['w'].strip(',.!?;:') for word in group]
            while sum(font('heavy', size).getlength(w)+15 for w in labels) > width and size > 12:
                size -= 1
            widths = [font('heavy', size).getlength(w)+15 for w in labels]
            x = (W-sum(widths))/2
            for word, label, cell in zip(group, labels, widths):
                active = word['s'] <= t
                if active and re.sub(r'[^\w-]', '', label.lower()) in highlights:
                    lift = 4*(1-bounce((t-word['s'])/.18))
                    rounded(d, (x, 153-size*.62+lift, x+cell, 153+size*.62+lift), MINT, 9)
                text(d, (x+cell/2, 153), label, size, INK if active else MUTED, 'heavy', 'mm')
                x += cell
            return


def opening(d, scene, elapsed, reveal):
    progress = ease(elapsed/2.1)
    value = scene['start']+(scene['end']-scene['start'])*progress
    text(d, (64, 281), scene['title'], 19, fit=580)
    text(d, (61, 400), f"{value:,.0f}{scene.get('suffix', '')}", 157, style='serif', fit=600)
    vals = scene['chart']
    low, high = min(vals), max(vals)
    span = high-low or 1
    points = plot(vals, (65, 559, 586, 239), (low-span*.11, high+span*.12))
    shown = partial(points, .18+.82*progress)
    d.polygon([(65, 819), *shown, (shown[-1][0], 819)], '#afdbca')
    path(d, shown, INK, 3)
    x, y = shown[-1]
    d.ellipse((x-5,y-5,x+5,y+5), fill=INK)
    if reveal >= 0:
        p = ease(reveal/.35)
        x, y = points[round((len(points)-1)*.67)]
        d.line((x, y-(y-533)*p, x, y+(821-y)*p), CORAL, 4)
        d.ellipse((x-7*p,y-7*p,x+7*p,y+7*p), fill=CORAL)
        chip(d, 360, 914+round(24*(1-p)), scene['reveal'], CORAL, size=18)


def number_card(d, index, title, t):
    scale = .84+.16*bounce(t/.4)
    radius = 154+32*ease(t/.54)
    for i in range(18):
        angle = math.tau*i/18
        x, y = math.cos(angle), math.sin(angle)
        d.line((360+x*radius, 453+y*radius, 360+x*(radius+47), 453+y*(radius+47)),
               '#a6cdb8', 2)
    text(d, (294, 468), 'No.', int(91*scale), style='serif', anchor='rm')
    text(d, (313, 431), str(index), int(234*scale), style='serif')
    if t >= .12:
        size = 55
        while font('heavy', size).getlength(title) > 547 and size > 12:
            size -= 1
        half = (font('heavy', size).getlength(title)+42)/2
        y = 615+round(24*(1-bounce((t-.12)/.36)))
        rounded(d, (360-half, y-39, 360+half, y+39), (MINT,INK,CORAL)[(index-1)%3], 10)
        text(d, (360, y), title, size, PAPER if (index-1)%3 == 1 else INK, 'heavy', 'mm')


def bars(d, scene, reveal, progress):
    labels, values = scene['labels'], scene['values']
    record = max(values) or 1
    row = min(133, 400/len(values))
    for i,(label,value) in enumerate(zip(labels,values)):
        p = ease((progress-i*.085)*1.5)
        y = 372+i*row
        color = CORAL if i == len(labels)-1 and reveal > 0 else MINT
        text(d, (83, y), label, 24, style='sans', fit=450)
        text(d, (636, y), f'{value*p:,.0f}', 25, anchor='rm')
        rounded(d, (83, y+22, 637, y+45), '#e3f0e8', 6)
        if value*p > 0:
            rounded(d, (83, y+22, 83+554*value/record*p, y+45), color, 6)


def lines_chart(d, scene, reveal, progress):
    box = (113, 405, 511, 304)
    flat = [number for series in scene['values'] for number in series]
    lo, hi = min(0, min(flat)), max(0, max(flat))
    if scene.get('unit') == '%' and hi <= 100 and lo == 0:
        hi = 100
    hi = hi if hi > lo else lo+1
    for i in range(5):
        y = 405+i*76
        d.line((113, y, 624, y), RULE, 1)
        text(d, (104,y), f"{hi-(hi-lo)*i/4:.0f}{scene.get('unit','')}", 11, MUTED, anchor='rm')
    ticks = scene.get('ticks', [])
    for i,label in enumerate(ticks):
        text(d, (113+511*i/max(len(ticks)-1,1), 731), label, 11, MUTED, anchor='mm', fit=100)
    for i,(label,values) in enumerate(zip(scene['labels'],scene['values'])):
        g = ease(progress) if not i else ease(reveal-.13*(i-1))
        if g > 0:
            segment = partial(plot(values, box, (lo,hi)), g)
            path(d, segment, COLORS[i], 3 if not i else 4)
            x, y = segment[-1]
            d.ellipse((x-4,y-4,x+4,y+4), fill=COLORS[i])
            text(d, (83+i*183, 361), label, 17, COLORS[i], 'sans', fit=170)


def grid(d, scene, reveal, progress):
    rows, columns = scene['labels'], scene['columns']
    values = scene['values']
    width = 364/len(columns)
    row_h = min(107, 365/len(rows))
    all_values = [x for row in values for x in row]
    lo, hi = min(all_values), max(all_values)
    for c,label in enumerate(columns):
        text(d, (266+width*(c+.5), 372), label, 13, MUTED, anchor='mm', fit=width-8)
    for r,label in enumerate(rows):
        y = 396+r*row_h
        text(d, (83, y+(row_h-10)/2), label, 23, style='sans', fit=165)
        for c,value in enumerate(values[r]):
            x = 266+c*width
            p = ease(progress-r*.14-c*.09)
            tint = .22+.55*((value-lo)/(hi-lo or 1))*p
            color = tuple(round(a+(b-a)*tint) for a,b in zip((226,242,232),(55,161,114)))
            if reveal > .12 and c and value <= values[r][0]:
                color = CORAL
            drop = (1-p)*12
            rounded(d, (x+3, y+drop, x+width-3, y+row_h-9+drop), color, 8)
            if p > .15:
                text(d, (x+width/2, y+(row_h-9)/2+drop), f"{value:g}{scene.get('unit','')}",
                     24, anchor='mm', fit=width-14)


CHARTS = {'bars':bars, 'lines':lines_chart, 'grid':grid}


def panel(d, scene, elapsed, reveal):
    rounded(d, (68, 272, 661, 866), '#cfe5d8', 18)
    rounded(d, (64, 261, 655, 858), PAPER, 18)
    text(d, (84, 291), scene['title'], 18, fit=345)
    text(d, (634, 291), scene.get('data_note', 'ILLUSTRATIVE DATA'), 11, MUTED, anchor='rm', fit=180)
    d.line((84, 315, 635, 315), RULE, 1)
    CHARTS[scene['chart']](d, scene, reveal, elapsed/1.35)
    if reveal >= 0:
        chip(d, 360, 803+round(17*(1-bounce(reveal/.38))), scene['reveal'],
             CORAL if scene['chart'] == 'grid' else MINT, size=16)
    elif scene.get('baseline'):
        chip(d, 360, 803, scene['baseline'])


def ending(d, scene, t):
    p = .83+.17*bounce(t/.44)
    text(d, (360, 383), scene['lead'], 20, anchor='mm', fit=620)
    half_w, half_h = 279*p, 78*p
    rounded(d, (360-half_w, 530-half_h, 360+half_w, 530+half_h), MINT, 29)
    text(d, (360, 525), scene['title'], int(78*p), style='heavy', anchor='mm', fit=half_w*2-38)
    if t >= .30:
        text(d, (360, 680), scene['subtitle'], 44, style='serif', anchor='mm', fit=610)


def push(previous, current, progress):
    dy = int(H*ease(progress))
    composite = current.copy()
    composite.paste(previous, (0,-dy))
    composite.paste(current, (0,H-dy))
    return composite


def frame(timed, t, transition=True):
    scenes = timed['scenes']
    starts = [beat['lines'][0]['start'] for beat in scenes]
    index = max(0,bisect_right(starts,t)-1)
    section = scenes[index]
    scene, lines = section['scene'], section['lines']
    elapsed = t-starts[index]
    tone = index%3 if index < len(scenes)-1 else 0
    im = background(tone).copy()
    d = ImageDraw.Draw(im)
    text(d, (63, 72), timed['label'], 15, MUTED, fit=580)
    caption_visible = index in (0,len(scenes)-1) and (index == 0 or elapsed >= .24)
    if index == 0:
        opening(d, scene, elapsed, t-section['reveal'])
    elif index == len(scenes)-1:
        ending(d, scene, elapsed)
    elif t < lines[1]['start']:
        number_card(d, index, scene['title'], elapsed)
    else:
        offset = t-lines[1]['start']
        panel(d, scene, offset, t-section['reveal'])
        caption_visible = offset >= .25
        if 0 <= offset < .25:
            interstitial = background(tone).copy()
            title = ImageDraw.Draw(interstitial)
            text(title, (63,72), timed['label'], 15, MUTED, fit=580)
            number_card(title, index, scene['title'], lines[1]['start']-starts[index])
            im = push(interstitial, im, offset/.25)
            d = ImageDraw.Draw(im)
    if caption_visible:
        captions(d, lines, timed['highlights'], t)
    if index and 0 <= elapsed < .24 and transition:
        im = push(frame(timed, starts[index]-.001, transition=False), im, elapsed/.24)
    return im


def preview(timed, path):
    times = [timed['scenes'][0]['reveal']+.25]
    for scene in timed['scenes'][1:-1]:
        title_time = scene['lines'][0]['start'] + .54
        times += [min(title_time,scene['lines'][1]['start']-.04), scene['reveal']+1.02]
    times += [timed['duration']-.6]
    cols, width, height = 4, 180, 320
    sheet = Image.new('RGB', (cols*width, math.ceil(len(times)/cols)*height), PAPER)
    for i,t in enumerate(times):
        tile = ImageOps.contain(frame(timed, t), (width,height), Image.Resampling.LANCZOS)
        sheet.paste(tile, (i%cols*width,i//cols*height))
    sheet.save(path, quality=92)


def render(timed, run):
    pending = run/'rendering.mp4'
    command = ['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
               '-i',str(run/'audio'/'vo_kokoro.wav'),'-i',str(run/'audio'/'cues.wav'),
               '-filter_complex','[1:a]apad[voice];[voice][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.92:level=0[a]',
               '-map','0:v','-map','[a]','-vf','scale=1080:1920:flags=lanczos,setsar=1',
               '-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',
               '-c:a','aac','-ar','48000','-b:a','160k','-movflags','+faststart',
               '-t',str(timed['duration']),str(pending)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as ffmpeg:
        with ffmpeg.stdin:
            for n in range(round(timed['duration']*FPS)):
                ffmpeg.stdin.write(frame(timed, n/FPS).tobytes())
        if ffmpeg.wait():
            raise RuntimeError('FFmpeg could not encode the reel.')
    pending.replace(run/'reel.mp4')
