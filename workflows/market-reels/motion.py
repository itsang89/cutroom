"""Lighting, instruments, and the candle close-up."""
from functools import lru_cache
import math
import random

from PIL import Image

W, H = 720, 1280
GOLD = '#ffe092'
MINT = '#63fbd0'
RED = '#ff7d72'


def clamp(f):
    return max(0,min(1,f))


def ease(f):
    return 1-(1-clamp(f))**3


@lru_cache
def background():
    image=Image.new('RGB',(112,198))
    colors=[]
    for y in range(image.height):
        for x in range(image.width):
            u=x/image.width
            v=y/image.height
            upper=math.exp(-14*((u-.86)**2+(v-.2)**2))
            lower=math.exp(-13*((u-.12)**2+(v-.79)**2))
            colors.append((int(5+5*upper+4*lower),int(11+18*upper+12*lower),int(20+24*upper+12*lower)))
    image.putdata(colors)
    return image.resize((W,H),Image.Resampling.BICUBIC)


def corners(d, xy, color, l=20, width=2):
    x0,y0,x1,y1=xy
    for x,y,dx,dy in [(x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)]:
        d.line([(x,y+l*dy),(x,y),(x+l*dx,y)],color,width=width)


@lru_cache
def radial(size):
    im=Image.new('L',(size,size))
    radius=size/2
    im.putdata([round(255*max(0,1-math.hypot(x-radius,y-radius)/radius)**2)
                for y in range(size) for x in range(size)])
    return im


def light(im, xy, size, color, strength):
    x,y=map(round,xy)
    footprint=(x-size//2,y-size//2)
    mask=radial(size).point(lambda v:round(v*clamp(strength)))
    im.paste(color,footprint+(footprint[0]+size,footprint[1]+size),mask)


_rng=random.Random(84)
MOTES=[(_rng.random()*math.tau,_rng.uniform(23,108),_rng.uniform(.33,1),_rng.uniform(1,2.6)) for _ in range(24)]


def burst(d, origin, age, color, scale=1):
    if not 0<=age<1:
        return
    x,y=origin
    for angle,dist,life,radius in MOTES:
        if age>=life:
            continue
        dist=dist*ease(age/life)*scale
        dx,dy=math.cos(angle)*dist,math.sin(angle)*dist
        r=radius*(1-age/life)
        d.ellipse((x+dx-r,y+dy-r,x+dx+r,y+dy+r),fill=color)


def rings(d, xy, age, color, base=10, count=2):
    for i in range(count):
        a=age-i*.13
        if not 0<=a<.66:
            continue
        r=base+44*ease(a/.66)
        d.ellipse((xy[0]-r,xy[1]-r,xy[0]+r,xy[1]+r),outline=color,width=max(1,round(3*(1-a/.66))))
