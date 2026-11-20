import math
import sys
from bisect import bisect_right
from pathlib import Path

from PIL import Image, ImageDraw

import motion
from common import AMBER, BG, BORDER, FPS, GREEN, GRID, MUTED, RED, WHITE, W, box, captions, clamp, ease, encode, font, label, mix, read_timeline, smooth
from score import synthesize

ROOT = Path(sys.argv[1]).resolve()
UPZONE, DOWNZONE = '#123d36', '#442638'
HIT_DELAY, CONFIRM_DELAY = 1.59, 1.08


def dashed(draw, x1, x2, y, color):
    for x in range(round(x1),round(x2),13):
        draw.line((x,y,min(x+7,x2),y),color,1)


def dot(draw, x, y, radius, color):
    draw.ellipse((x-radius,y-radius,x+radius,y+radius),outline=color,width=2)


# Open, high, low, close. All prices are illustrative.
CANDLES = [
    (130,132,126,128),(128,129,123,124),(124,126,119,120),
    (120,121,114,115),(115,117,109,111),(111,112,104,106),(106,107,100,103),
    (103,109,102,108),(108,111,107,110),(110,112,108,109),
    (109,110,105,106),(106,107,101,103),(103,104,100,102),
    (102,106,101,105),(105,109,104,108),(108,111,107,110),
    (110,113,109,111),(111,115,110,114),
    (114,115,112,113),(113,117,112,116),(116,120,115,119),
    (119,122,118,121),(121,125,120,124)
]
LOW1, PEAK, LOW2, PROBE, BREAK, LAST = 6,9,12,16,17,22
BASE=CANDLES[LOW1][2]
NECK=CANDLES[PEAK][1]
ENTRY=CANDLES[BREAK][3]
STOP=BASE-1
HEIGHT=NECK-BASE
TARGET=NECK+HEIGHT
CHAPTER={
    'question':0,'countdown':0,'trend':0,'first':1,'neck':1,'second':1,'shape':1,
    'probe':2,'confirm':2,'entry':3,'stop':3,'measure':3,'target':3,'result':3,'guide':3,
}
ORDER=tuple(CHAPTER)
LINES, STARTS, GROUPS = read_timeline(ROOT)
TIMES = [line['start'] for line in LINES]
DURATION = math.ceil((TIMES[-1]+LINES[-1]['dur']+1.05)*FPS)/FPS
HIGHLIGHTS = {'confirms', 'hundred', 'double', 'breakout', 'neckline', 'twelve', 'stop', 'close', 'above', 'target', 'wick'}

def camera(key):
    if key in {'entry','stop','measure','target','result','guide'}:
        return (65,25.3,338,15.9)
    if key in {'question','countdown','probe','confirm','shape'}:
        return (58,32.1,338,15.9)
    if key in {'neck','second'}:
        return (57,43,307,16.25)
    return (66,51,337,15.65)


def xy(cam,index,price):
    x,dx,y,dy=cam
    return x+dx*index,y+(132-price)*dy


def clip_ribbon(draw, xy1, xy2, hue, border):
    x1,y1=xy1
    x2,y2=xy2
    if x2<=x1:
        return
    draw.rectangle((x1,y1,x2,y2),fill=hue)
    for y in range(round(y1)+11,round(y2),17):
        draw.line((x1,y,x2,y),fill=border,width=1)


def chart_panel(draw, cam):
    box(draw,(43,308,677,951),'#0c1c28',14,outline=BORDER)
    motion.corners(draw,(43,308,677,951),'#557486')
    for level in range(100,133,4):
        _,y=xy(cam,0,level)
        if 322<y<946:
            draw.line((46,y,674,y),GRID,1)
    for index in range(26):
        x,_=xy(cam,index,100)
        if 46<x<674:
            draw.line((x,311,x,947),GRID,1)


def candle(d, cam, index, progress, faint=False):
    growth=ease(progress)
    if growth <= .001:
        return
    op,hi,lo,close=CANDLES[index]
    x,y=xy(cam,index,op)
    if not 47<x<672:
        return
    hi,lo,close=[mix(op,v,growth) for v in (hi,lo,close)]
    top,bottom=sorted((y,xy(cam,index,close)[1]))
    color=('#375e58' if faint else GREEN) if close>=op else ('#704647' if faint else RED)
    aura='#123a37' if close>=op else '#422535'
    half=cam[1]*.215
    d.line((x,xy(cam,index,hi)[1],x,xy(cam,index,lo)[1]),fill=color,width=2)
    d.rounded_rectangle((x-half-3,top-3,x+half+3,max(top+4,bottom)+3),4,fill=aura)
    d.rounded_rectangle((x-half,top,x+half,max(top+4,bottom)),3,fill=color)
    if not faint:
        d.line((x-half+1,top+1,x+half-1,top+1),fill=WHITE,width=1)


def candle_progress(key,index,t):
    fixed={'trend':5,'first':7,'neck':9,'second':13,'shape':15,'probe':PROBE,'confirm':BREAK}
    if key=='question' or key=='countdown':
        return (t+.24-index*.024)/.33 if index<PROBE else 0
    if key=='result' or key=='guide':
        if index<=BREAK:
            return 1
        return (t-STARTS['result']-(index-BREAK-1)*.30)/.38
    limit=fixed.get(key,BREAK)
    if index>limit:
        return 0
    prev={'trend':0,'first':6,'neck':8,'second':10,'shape':14,'probe':PROBE,'confirm':BREAK}
    reveal=prev.get(key,BREAK+1)
    if index<reveal:
        return 1
    elapsed=t-STARTS[key]
    if key=='confirm':
        return elapsed/CONFIRM_DELAY
    return (elapsed+.10-(index-reveal)*.12)/.42


def bracket(d,x,a,b,color,progress):
    end=mix(a,b,ease(progress))
    d.line((x,a,x,end),fill=color,width=3)
    for y in a,end:
        d.line((x-7,y,x+7,y),fill=color,width=2)


def tag(d,x,y,message,color,anchor='mm'):
    tw=font('mono',16).getlength(message)+24
    start=x-tw/2 if anchor=='mm' else x-tw if anchor=='rm' else x
    box(d,(start,y-14,start+tw,y+14),'#102733',5,outline='#3c5b66')
    label(d,start+tw/2,y,message,16,color)


def draw_path(d, path, f, color, width):
    scaled=clamp(f)*(len(path)-1)
    step=int(scaled)
    points=path[:step+1]
    if step<len(path)-1:
        points=points+[tuple(mix(a,b,scaled-step) for a,b in zip(path[step],path[step+1]))]
    if len(points)>1:
        d.line(points,color,width,joint='curve')
    return points[-1]


def overlay(im, cam, key, t):
    d=ImageDraw.Draw(im)
    elapsed=t-STARTS[key]
    at=lambda i,v:xy(cam,i,v)
    low1=at(LOW1,BASE)
    low2=at(LOW2,BASE)
    peak=at(PEAK,NECK)
    if key=='trend':
        path=[at(i,CANDLES[i][-1]) for i in range(6)]
        head=draw_path(d,path,elapsed/.85,RED,3)
        motion.light(im,head,146,RED,.38)
    if key in {'first','second','shape'}:
        centers=[low1] if key=='first' else [low1,low2]
        for i,(x,y) in enumerate(centers,1):
            motion.light(im,(x,y),153,AMBER,.29)
            d=ImageDraw.Draw(im)
            dot(d,x,y,12,AMBER)
            if key!='shape':
                tag(d,x,y+37,f'LOW {i} · {BASE}',AMBER)
            motion.rings(d,(x,y),elapsed-.24,AMBER,10)
    if key in {'second','shape'}:
        dashed(d,low1[0]+11,low2[0]-11,low1[1],AMBER)
    if key in {'neck','second','shape','probe','confirm','entry','stop','measure','target','result','guide'}:
        _,y=peak
        end=mix(peak[0],659,ease(elapsed/.7)) if key=='neck' else 659
        dashed(d,peak[0]-9,end,y,AMBER)
        if key not in {'entry','stop','measure','target','result','guide'}:
            tag(d,662,y+23 if key in {'probe','confirm'} else y-24,f'NECKLINE  {NECK}',AMBER,'rm')
        if key=='neck':
            dot(d,*peak,11,AMBER)
            motion.rings(d,peak,elapsed,AMBER,14)
    if key=='shape':
        path=[at(4,112), low1, peak, low2, at(15,110)]
        draw_path(d,path,elapsed/.76,'#1c5f68',13)
        head=draw_path(d,path,elapsed/.76,GREEN,4)
        motion.light(im,head,182,GREEN,.42)
        d=ImageDraw.Draw(im)
        motion.burst(d,head,elapsed-.56,GREEN,1.12)
        if elapsed>.66:
            tag(d,363,896,'TWO LOWS. ONE NECKLINE.',WHITE)
    if key=='probe' and elapsed>.36:
        p=at(PROBE,CANDLES[PROBE][1])
        c=at(PROBE,CANDLES[PROBE][-1])
        dot(d,*p,11,RED)
        motion.rings(d,p,elapsed-.36,RED,11)
        tag(d,p[0]-16,p[1]-35,'WICK ABOVE',RED,'rm')
        tag(d,c[0]-18,c[1]+51,'CLOSE BELOW',WHITE,'rm')
    if key=='confirm' and elapsed>=CONFIRM_DELAY:
        p=at(BREAK,ENTRY)
        motion.light(im,p,217,GREEN,.44)
        d=ImageDraw.Draw(im)
        motion.rings(d,p,elapsed-CONFIRM_DELAY,GREEN,10,3)
        motion.burst(d,p,elapsed-CONFIRM_DELAY,GREEN,.87)
        tag(d,p[0]-23,p[1]-33,f'CLOSE ABOVE · {ENTRY}',GREEN,'rm')
    if key in {'entry','stop','measure','target','result','guide'}:
        entry=at(BREAK,ENTRY)
        dashed(d,entry[0],668,entry[1],GREEN)
        tag(d,663,entry[1]-17,f'ENTRY  {ENTRY}',GREEN,'rm')
        if key!='entry':
            _,stop=at(BREAK,STOP)
            dashed(d,low2[0],668,stop,RED)
            tag(d,666,stop+23,f'STOP  {STOP}',RED,'rm')
    if key=='measure':
        x=low2[0]+30
        bracket(d,x,low2[1],peak[1],AMBER,elapsed/.66)
        if elapsed>.43:
            tag(d,x+15,(low2[1]+peak[1])/2,f'{HEIGHT} POINTS',AMBER,'lm')
    if key in {'target','result','guide'}:
        _,yt=at(0,TARGET)
        raise_amount=ease(elapsed/.81) if key=='target' else 1
        x=365
        a=mix(low2[1],peak[1],raise_amount)
        b=mix(peak[1],yt,raise_amount)
        bracket(d,x,a,b,GREEN,1)
        tag(d,x+16,(a+b)/2,f'+{HEIGHT}',GREEN,'lm')
        if raise_amount>=.9:
            dashed(d,x+10,667,yt,GREEN)
            tag(d,664,yt-17,f'TARGET  {TARGET}',GREEN,'rm')
    age=t-STARTS['result']-HIT_DELAY
    if age>=0:
        hit=at(LAST,TARGET)
        motion.light(im,hit,220,GREEN,.38)
        d=ImageDraw.Draw(im)
        motion.rings(d,hit,age,GREEN,13,3)
        motion.burst(d,hit,age,GREEN,1.3)
        dot(d,*hit,8,GREEN)


def countdown(im,left):
    im.paste(Image.blend(im,motion.background(),.46))
    x,y,r=360,627,110
    color=GREEN if left>1 else RED
    motion.light(im,(x,y),311,color,.27)
    d=ImageDraw.Draw(im)
    d.ellipse((x-r,y-r,x+r,y+r),fill='#0e2531',outline='#446577',width=2)
    d.arc((x-r+8,y-r+8,x+r-8,y+r-8),-90,-90+360*clamp(left/2),fill=color,width=5)
    for i in range(32):
        th=math.tau*i/32-math.pi/2
        px,py=math.cos(th),math.sin(th)
        d.line((x+px*120,y+py*120,x+px*125,y+py*125),color if i<left*16 else BORDER,2)
    label(d,x,y-9,f'{math.ceil(left):02d}',94,color,kind='sans')
    label(d,x,y+56,'SECONDS',17,WHITE)


def frame(t):
    scene=max(0,bisect_right(TIMES,t)-1)
    line=LINES[scene]
    key,title=line['scene'],line['title']
    elapsed=t-STARTS[key]
    im=motion.background().copy()
    d=ImageDraw.Draw(im)
    d.line((44,113,676,113),BORDER,1)
    label(d,44,84,'PRICE ACTION',16,WHITE,anchor='lm')
    label(d,675,84,['THE SETUP','THE PATTERN','THE BREAKOUT','THE TRADE EXAMPLE'][CHAPTER[key]],15,MUTED,anchor='rm')
    phase=GREEN if key in {'shape','confirm','target','result','guide'} else RED if key in {'probe','stop','trend'} else WHITE
    if key=='confirm' and elapsed>=CONFIRM_DELAY:
        title='CLOSED ABOVE THE NECKLINE'
    if key=='result' and elapsed<HIT_DELAY:
        title='PRICE PUSHES HIGHER'
    lift=12*(1-ease(elapsed/.23))
    label(d,360,220+lift,title,52 if key in {'question','countdown','shape'} else 43,phase,kind='sans')
    cam=camera(key)
    order=ORDER.index(key)
    if order:
        prev=camera(ORDER[order-1])
        cam=tuple(mix(a,b,smooth(elapsed/.55)) for a,b in zip(prev,cam))
    chart_panel(d,cam)
    if key in {'stop','measure','target','result','guide'}:
        x,y=xy(cam,BREAK,ENTRY)
        _,bottom=xy(cam,0,STOP)
        right=mix(x,668,ease(elapsed/.55)) if key=='stop' else 668
        clip_ribbon(d,(x,y),(right,bottom),DOWNZONE,'#59374a')
        if key in {'target','result','guide'}:
            _,top=xy(cam,0,TARGET)
            right=mix(x,668,ease(elapsed/.65)) if key=='target' else 668
            clip_ribbon(d,(x,top),(right,y),UPZONE,'#1c4e50')
    chart=im.copy()
    cd=ImageDraw.Draw(chart)
    for i in range(len(CANDLES)):
        candle(cd,cam,i,candle_progress(key,i,t),faint=key=='shape')
    im.paste(chart.crop((46,310,675,950)),(46,310))
    overlay(im,cam,key,t)
    if key=='countdown' and t>=STARTS['trend']-2:
        countdown(im,STARTS['trend']-t)
    d=ImageDraw.Draw(im)
    label(d,54,986,'SYNTHETIC PRICES',13,MUTED,anchor='lm')
    captions(d,GROUPS[scene],HIGHLIGHTS,t)
    d.line((45,1153,675,1153),BORDER,1)
    d.line((45,1153,45+630*clamp(t/DURATION),1153),GREEN,2)
    label(d,360,1189,'LOW  →  LOW  →  CLOSE ABOVE' if key=='guide' else 'ILLUSTRATIVE EXAMPLE',14,MUTED)
    return im


def preview():
    times=[.8,STARTS['trend']-1.5]+[STARTS[key]+shift for key,shift in [
        ('trend',1),('first',.9),('neck',1),('second',1),('shape',1),('probe',1.1),
        ('confirm',1.5),('entry',1),('stop',1),('measure',1),('target',1.25),('result',1.8),('guide',1)]]
    sheet=Image.new('RGB',(900,960),BG)
    for i,t in enumerate(times):
        sheet.paste(frame(t).resize((180,320),Image.Resampling.LANCZOS),(i%5*180,i//5*320))
    sheet.save(ROOT/'contact-sheet.jpg',quality=94)


def render():
    events = [(STARTS[key], cue) for key,cue in [
        ('first','fall'),('second','rise'),('shape','impact'),('entry','ping'),
        ('stop','ping'),('target','ping'),('result','impact')]]
    events.extend((STARTS['trend']-2+i,'tick') for i in range(2))
    events.extend([(STARTS['confirm']+CONFIRM_DELAY,'impact'),(STARTS['result']+HIT_DELAY,'hit')])
    synthesize(ROOT/'audio'/'effects.wav',DURATION,events,LINES)
    encode(ROOT,'double-bottom.mp4',DURATION,frame)


if __name__=='__main__':
    if sys.argv[2]=='render':
        render()
    preview()
