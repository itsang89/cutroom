import math
import sys
from bisect import bisect_right
from pathlib import Path

from PIL import Image, ImageDraw

import motion
from common import AMBER, BG, BORDER, FPS, GREEN, GRID, MUTED, RED, WHITE, W, box, captions, clamp, ease, encode, font, label, mix, read_timeline, smooth
from score import synthesize

ROOT = Path(sys.argv[1]).resolve()
RISK_CUE, BASKET_CUE = 1.65, .42

# These stocks and return paths are illustrative.
FIRST={'A':24,'B':17,'C':9,'D':3,'E':-6,'F':-14}
NEXT={'A':20,'B':8,'C':23,'D':10,'E':-3,'F':-10}
MONTH={'A':1,'C':3,'E':4,'F':6}
START_RANK = sorted(FIRST,key=FIRST.get,reverse=True)
END_RANK = sorted(NEXT,key=NEXT.get,reverse=True)
LONG_NEXT, SHORT_NEXT=END_RANK[:2],END_RANK[-2:]
LONG_GAIN=sum(MONTH[stock] for stock in LONG_NEXT)/2
SHORT_GAIN=sum(MONTH[stock] for stock in SHORT_NEXT)/2
SPREAD=LONG_GAIN-SHORT_GAIN
COLORS={'A':GREEN,'B':'#63cbea','C':'#b3a0ff','D':'#9aaab4','E':'#d79b88','F':RED}
LINES, STARTS, GROUPS = read_timeline(ROOT)
TIMES = [line['start'] for line in LINES]
DURATION = math.ceil((TIMES[-1]+LINES[-1]['dur']+1.04)*FPS)/FPS
HIGHLIGHTS = {'top', 'momentum', 'return', 'shorts', 'rank', 'laggards', 'rebalance', 'twelve', 'returns', 'leaders', 'loses', 'weight'}

def tag(d,x,y,value,fg=WHITE,fill='#17303c',size=18):
    width=font('mono',size).getlength(value)+28
    box(d,(x-width/2,y-17,x+width/2,y+17),fill,8)
    label(d,x,y,value,size,fg)


def trace(d,pts,f,color,width):
    i=(len(pts)-1)*clamp(f)
    k=int(i)
    shown=pts[:k+1]
    if k<len(pts)-1:
        shown=shown+[tuple(mix(a,b,i-k) for a,b in zip(pts[k],pts[k+1]))]
    if len(shown)>1:
        d.line(shown,fill=color,width=width,joint='curve')
    return shown[-1]


def panel(d,title,subtitle):
    box(d,(46,310,674,983),'#0c1d29',15,outline=BORDER)
    motion.corners(d,(46,310,674,983),'#557586')
    label(d,65,348,title,17,WHITE,anchor='lm')
    label(d,654,348,subtitle,14,MUTED,anchor='rm')
    d.line((64,374,655,374),GRID,1)


def curve(d,stage,elapsed,im):
    panel(d,'SIX STOCKS','SYNTHETIC RETURNS')
    lo,hi=-18,28
    x0,x1=91,574
    def y(v):
        return 829-(v-lo)*399/(hi-lo)
    for b in [-10,0,10,20]:
        d.line((92,y(b),575,y(b)),fill='#315361' if b==0 else GRID,width=1)
        label(d,79,y(b),f'{b:+d}%',12,MUTED,anchor='rm')
    for i,symbol in enumerate(FIRST):
        out=FIRST[symbol]
        pts=[]
        for k in range(29):
            f=k/28
            v=out*f+math.sin(f*math.tau*(1.6+i*.16)+i)*math.sin(f*math.pi)*5.8
            pts.append((mix(x0,x1,f),y(v)))
        p=1 if stage=='countdown' else ease((elapsed+.32-i*.064)/.76)
        head=trace(d,pts,p,COLORS[symbol],3)
        if stage=='question' and p<1:
            motion.light(im,head,127,COLORS[symbol],.32)
        if p>.99:
            label(d,610,head[1],symbol,21,COLORS[symbol])
    label(d,94,883,'EARLIER',15,MUTED,anchor='lm')
    label(d,581,883,'LATER',15,MUTED,anchor='rm')


def countdown(im,left):
    im.paste(Image.blend(im,motion.background(),.42))
    color=GREEN if left>1 else RED
    motion.light(im,(360,628),310,color,.34)
    d=ImageDraw.Draw(im)
    d.ellipse((249,517,471,739),fill='#0a222b',outline='#3d6873',width=2)
    d.arc((258,526,462,730),-90,-90+360*clamp(left/2),fill=color,width=5)
    for i in range(36):
        a=math.tau*i/36-math.pi/2
        c,s=math.cos(a),math.sin(a)
        d.line((360+119*c,628+119*s,360+125*c,628+125*s),fill=color if i<left*18 else BORDER,width=2)
    label(d,360,619,f'{math.ceil(left):02d}',98,color,kind='sans')
    label(d,360,691,'SECONDS',16,WHITE)


def lookback(im,key,elapsed):
    d=ImageDraw.Draw(im)
    panel(d,'RETURN LOOKBACK','MONTHLY SIGNAL')
    x0,gap=76,49
    f=ease(elapsed/.73) if key=='lookback' else ease(elapsed/.51)
    for i in range(12):
        x=x0+i*gap
        h=27+math.sin(i*1.83)*19+i*4
        active=i<11
        ep=clamp(f*1.22-i*.02)
        box(d,(x,714-h*ep,x+36,714),'#22796d' if active else '#52414b',5)
        label(d,x+18,756,f'{12-i}',17,GREEN if active else RED)
        if active:
            d.line((x+5,720,x+31,720),GREEN,1)
    d.line((77,800,604,800),GREEN,2)
    for x in (77,604):
        d.line((x,789,x,810),GREEN,2)
    tag(d,342,840,'MEASURE MONTHS 12 THROUGH 2',GREEN)
    if key=='lookback' and elapsed>.54:
        x=633
        motion.light(im,(x,705),168,RED,.29)
        d=ImageDraw.Draw(im)
        d.line((x-15,673,x+15,711),RED,3)
        d.line((x+15,673,x-15,711),RED,3)
        label(d,629,919,'SKIP 1',15,RED)
    label(d,77,407,'MONTHS AGO',16,MUTED,anchor='lm')
    label(d,361,516,'12–2',112,WHITE,kind='sans')
    label(d,360,581,'LOOKBACK WINDOW',18,MUTED)


def ranking(im,key,elapsed):
    d=ImageDraw.Draw(im)
    note='NEXT MONTH' if key=='rebalance' else 'PAST RETURN'
    panel(d,'MOMENTUM RANKING',note)
    start=['F','C','A','E','B','D'] if key=='rank' else START_RANK
    finish=END_RANK if key=='rebalance' else START_RANK
    amount=smooth((elapsed-.16)/.90)
    y0,row=454,80
    for i in range(6):
        label(d,82,y0+i*row,f'{i+1:02}',18,MUTED)
    content=[]
    for symbol in FIRST:
        previous,position=start.index(symbol),finish.index(symbol)
        y=mix(y0+row*previous,y0+row*position,amount)
        boosted=key=='rebalance' and symbol in {'B','C'}
        if boosted:
            y+=(13 if symbol=='B' else -12)*math.sin(math.pi*amount)
        value=mix(FIRST[symbol],NEXT[symbol],amount) if key=='rebalance' else FIRST[symbol]
        content.append((boosted,y,symbol,value))
    for boosted,y,symbol,value in sorted(content):
        if boosted and .05<amount<.99:
            motion.light(im,(377,y),166,COLORS[symbol],.21)
            d=ImageDraw.Draw(im)
        box(d,(110,y-29,643,y+29),'#142a39',8,outline='#2c4553')
        label(d,135,y,f'STOCK {symbol}',22,WHITE,anchor='lm')
        sign_color=GREEN if value>0 else RED
        x0=425
        x=x0+value*6.0
        box(d,(min(x0,x),y-10,max(x0,x),y+10),sign_color,4)
        d.line((x0,y-18,x0,y+18),'#5d7986',1)
        label(d,624,y,f'{value:+.0f}%',24,sign_color,anchor='rm')
    if key=='rebalance' and amount>.96:
        tag(d,230,912,'C ENTERS',GREEN)
        tag(d,494,912,'B EXITS',RED)


def baskets(im,key,elapsed):
    d=ImageDraw.Draw(im)
    panel(d,'EQUAL DOLLAR EXPOSURE','TWO BASKETS')
    for i,(headline,group,color) in enumerate([('LONG',START_RANK[:2],GREEN),('SHORT',START_RANK[-2:],RED)]):
        x=70+306*i
        f=ease((elapsed-i*.16)/.66)
        top=430+int((1-f)*58)
        box(d,(x,top,x+275,865+int((1-f)*58)),'#153f39' if i==0 else '#412c38',12,outline=color)
        label(d,x+137,top+75,headline,54,color,kind='sans')
        label(d,x+137,top+127,'TOP GROUP' if i==0 else 'BOTTOM GROUP',15,color)
        for k,symbol in enumerate(group):
            y=top+209+k*81
            box(d,(x+16,y-29,x+259,y+29),'#142735',8)
            label(d,x+34,y,f'STOCK {symbol}',20,WHITE,anchor='lm')
            value='50%' if key=='weights' else f'{FIRST[symbol]:+d}%'
            label(d,x+241,y,value,22,color,anchor='rm')
        label(d,x+137,top+396,'OF THIS BASKET' if key=='weights' else 'PAST RETURN',14,MUTED)
        if key=='baskets' and elapsed>=BASKET_CUE:
            motion.rings(d,(x+137,top+75),elapsed-BASKET_CUE,color,16)


def risk(im,elapsed):
    d=ImageDraw.Draw(im)
    panel(d,'MONTH AFTER REBALANCE','GROSS SPREAD')
    for i,(name,val,color) in enumerate([('LONG STOCKS',LONG_GAIN,GREEN),('SHORTED STOCKS',SHORT_GAIN,RED)]):
        y=490+i*134
        f=ease((elapsed-i*.24)/.75)
        label(d,76,y,name,22,WHITE,anchor='lm')
        label(d,639,y,f'{val*f:+.0f}%',33,color,anchor='rm',kind='sans')
        box(d,(76,y+37,638,y+64),'#18313c',6)
        if f>0:
            box(d,(76,y+37,76+val*f/6*562,y+64),color,6)
    if elapsed>=RISK_CUE:
        age=elapsed-RISK_CUE
        motion.light(im,(360,817),272,RED,.28)
        d=ImageDraw.Draw(im)
        motion.burst(d,(360,817),age,RED,.85)
        label(d,360,818,f'{SPREAD:+.0f} PTS',80,RED,kind='sans')
        label(d,360,899,'LONG RETURN − SHORTED STOCK RETURN',15,WHITE)
        label(d,360,937,'BEFORE TRADING AND BORROW COSTS',14,MUTED)


def frame(t):
    index=max(0,bisect_right(TIMES,t)-1)
    line=LINES[index]
    key,title=line['scene'],line['title']
    elapsed=t-STARTS[key]
    im=motion.background().copy()
    d=ImageDraw.Draw(im)
    d.line((45,111,675,111),BORDER,1)
    label(d,45,83,'STRATEGY STUDY',16,WHITE,anchor='lm')
    label(d,675,83,'CROSS-SECTIONAL MOMENTUM',15,MUTED,anchor='rm')
    phase=RED if key=='risk' else GREEN if key in {'name','baskets','rebalance','guide'} else WHITE
    label(d,360,220+12*(1-ease(elapsed/.25)),title,55 if key=='name' else 43,phase,kind='sans')
    if key in {'question','countdown','name'}:
        curve(d,key,elapsed,im)
        if key=='name':
            d=ImageDraw.Draw(im)
            tag(d,360,929,'COMPARE STOCKS WITH EACH OTHER',GREEN)
        if key=='countdown' and t>=STARTS['name']-2:
            countdown(im,STARTS['name']-t)
    elif key=='lookback':
        lookback(im,key,elapsed)
    elif key in {'rank','rebalance'}:
        ranking(im,key,elapsed)
    elif key in {'baskets','weights'}:
        baskets(im,key,elapsed)
    elif key=='risk':
        risk(im,elapsed)
    else:
        panel(d,'THE MONTHLY RULE','MOMENTUM')
        names=('MEASURE','RANK','BUILD BASKETS','REBALANCE')
        for i,n in enumerate(names):
            p=ease((elapsed-i*.13)/.43)
            y=453+i*118+round(24*(1-p))
            box(d,(86,y-33,636,y+33),'#173843',8,outline='#325a66')
            label(d,118,y,f'{i+1:02}',18,GREEN,anchor='lm')
            label(d,169,y,n,31,WHITE,anchor='lm',kind='sans')
    d=ImageDraw.Draw(im)
    captions(d,GROUPS[index],HIGHLIGHTS,t)
    d.line((45,1153,675,1153),BORDER,1)
    d.line((45,1153,45+630*clamp(t/DURATION),1153),GREEN,2)
    label(d,360,1189,'ILLUSTRATIVE DATA',14,MUTED)
    return im


def preview():
    times=[.95,STARTS['name']-1.3]+[STARTS[k]+s for k,s in [
        ('name',1),('lookback',1.4),('rank',1.45),('baskets',1.15),('weights',1.35),
        ('rebalance',1.7),('risk',2.5),('guide',1.35)]]
    out=Image.new('RGB',(900,640),BG)
    for i,t in enumerate(times):
        tile=frame(t).resize((180,320),Image.Resampling.LANCZOS)
        out.paste(tile,(i%5*180,i//5*320))
    out.save(ROOT/'contact-sheet.jpg',quality=94)


def render():
    events = [(STARTS[key], cue) for key,cue in [
        ('lookback','ping'),('rank','fall'),('baskets','impact'),('rebalance','rise'),
        ('risk','impact'),('guide','ping')]]
    events.extend((STARTS['name']-2+i,'tick') for i in range(2))
    events.extend([(STARTS['baskets']+BASKET_CUE,'impact'),(STARTS['risk']+RISK_CUE,'hit')])
    synthesize(ROOT/'audio'/'effects.wav',DURATION,events,LINES)
    encode(ROOT,'momentum.mp4',DURATION,frame)


if __name__=='__main__':
    if sys.argv[2]=='render':
        render()
    preview()
