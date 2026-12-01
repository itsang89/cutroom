"""Render the blocky town and word-timed captions from a copied run."""
import argparse
import json
import math
import subprocess
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFont

W, H, FPS = 540, 960, 30
TAU = math.tau
WHITE = "#fff8df"
INK = "#182139"
AMBER = "#ffd146"
ORANGE = "#ff762c"
CYAN = "#61e5ec"
GREEN = "#68dba9"
LAVENDER = "#a994ff"
FONT = next((path for path in (
    Path("font.ttf"),
    Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
) if path.exists()), None)
if FONT is None:
    raise SystemExit("Place a bold TrueType font in this run as font.ttf.")

FACES = [
    ((0, 3, 2, 1), .64), ((4, 5, 6, 7), .95),
    ((0, 4, 7, 3), .79), ((1, 2, 6, 5), .68),
    ((3, 7, 6, 2), 1.12), ((0, 1, 5, 4), .51),
]


def lerp(a, b, t):
    return a + (b-a)*t


def clamp(t):
    return max(0., min(1., t))


def smooth(t):
    t = clamp(t)
    return t*t*(3-2*t)


def dot(a, b):
    return sum(x*y for x, y in zip(a,b))


def unit(v):
    length = math.sqrt(dot(v,v))
    return tuple(x/length for x in v)


@lru_cache(maxsize=None)
def shade(color, amount):
    return tuple(min(255, int(x*amount)) for x in (ImageColor.getrgb(color) if isinstance(color, str) else color))


@lru_cache(maxsize=64)
def font(size):
    return ImageFont.truetype(str(FONT), size)


@lru_cache(maxsize=1)
def sky():
    image = Image.new("RGB",(W,H))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        t = min(1, y/(H*.76))
        rgb = tuple(round(lerp(a,b,t)) for a,b in zip((48,55,113),(213,135,159)))
        draw.line((0,y,W,y),fill=rgb)
    draw.ellipse((395,74,462,141),fill="#ffdcb8")
    for i in range(23):
        x, y = (43+i*97)%W, (38+i*31)%213
        draw.ellipse((x,y,x+(2 if i%3 else 4),y+(2 if i%3 else 4)),fill="#efe0f4")
    return image


class Frame:
    def __init__(self, eye, target, zoom=1):
        self.eye = eye
        self.forward = unit(tuple(t-e for e,t in zip(eye,target)))
        self.right = unit((-self.forward[2], 0, self.forward[0]))
        a,b,c = self.right
        d,e,f = self.forward
        self.up = (b*f-c*e, c*d-a*f, a*e-b*d)
        self.focal = 735*zoom
        self.image = sky().copy()
        self.draw = ImageDraw.Draw(self.image)
        self.layers = [[], [], [], [], []]

    def project(self, point):
        p = tuple(v-e for v,e in zip(point,self.eye))
        depth = dot(p,self.forward)
        if depth < .20:
            return None
        return (W*.5 + self.focal*dot(p,self.right)/depth,
                H*.46 - self.focal*dot(p,self.up)/depth, depth)

    def surface(self, points, color, layer=4):
        coords = [self.project(p) for p in points]
        if any(p is None for p in coords):
            return
        poly = [(x,y) for x,y,_ in coords]
        if (max(x for x,_ in poly)<0 or min(x for x,_ in poly)>W
                or max(y for _,y in poly)<0 or min(y for _,y in poly)>H):
            return
        depth = sum(z for _,_,z in coords)/len(coords)
        self.layers[layer].append((depth,poly,color,None))

    def box(self, x,y,z,w,h,d,color, turn=0):
        ca,sa = math.cos(turn),math.sin(turn)
        points = [
            (x+dx*ca+dz*sa, y+dy, z-dx*sa+dz*ca)
            for dz in (-d/2,d/2) for dx,dy in
            ((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))
        ]
        self.solid(points,color)

    def solid(self, points, color):
        for corners, light in FACES:
            self.surface([points[i] for i in corners],shade(color,light))

    def disc(self,x,y,z,rx,rz,color,layer=4):
        self.surface([
            (x+math.cos(TAU*i/16)*rx,y,z+math.sin(TAU*i/16)*rz)
            for i in range(16)
        ],color,layer)

    def label(self, x,y,z,text,width,color=WHITE):
        p = self.project((x,y,z))
        if p is not None:
            px,py,depth=p
            self.layers[4].append((depth-.012, [(px,py)],color,(text,self.focal*width/depth)))

    def cone(self,x,y,z,scale=1,tilt=0,color=ORANGE):
        def ring(height,width):
            s,c=math.sin(tilt),math.cos(tilt)
            return [
                (x+scale*(dx*c-height*s), y+scale*(height*c+dx*s), z+scale*dz)
                for dx,dz in ((-width,-width),(width,-width),(width,width),(-width,width))
            ]

        tiers=[(-.41,.29),(-.33,.29),(-.32,.21),(-.02,.151),(.11,.124),(.41,.033)]
        rings=[ring(height,width) for height,width in tiers]
        for index,(bottom,top) in enumerate(zip(rings,rings[1:])):
            band=(INK,INK,color,WHITE,color)[index]
            for i,light in enumerate((.67,.78,1.02,.9)):
                nxt=(i+1)%4
                self.surface([bottom[i],bottom[nxt],top[nxt],top[i]],shade(band,light))
        self.surface(rings[-1],shade(color,1.10))

    def finish(self):
        for surfaces in self.layers:
            for _,points,color,label in sorted(surfaces,key=lambda item:item[0],reverse=True):
                if label is None:
                    self.draw.polygon(points,fill=color)
                else:
                    text,width=label
                    size=max(9,min(104,round(width/(max(3,len(text))*.66))))
                    self.draw.text(points[0],text,fill=color,font=font(size),anchor="mm",
                                   stroke_width=max(1,size//11),stroke_fill=INK)
        return self.image


def block_person(frame,x,z,coat,skin,hair,phase=0,move=0,reach=0,mood="neutral",scale=1):
    def part(px,py,pz,w,h,d,color,pivot=0):
        frame.box(x+px*scale,(py+lift)*scale,z+pz*scale,w*scale,h*scale,d*scale,color,pivot)

    lift = abs(math.sin(phase))*.10*move
    frame.disc(x,.025,z,.44*scale,.30*scale,"#38395d",layer=3)
    for side in (-1,1):
        stride = side*math.sin(phase)*.28*move
        part(side*.19,.30,stride,.31,.62,.35,"#353b59")
        part(side*.19,.08,stride+.06,.34,.15,.43,"#e1e5f6")
    part(0,1.01,0,.77,.75,.48,coat)
    part(0,1.17,.245,.42,.12,.028,shade(coat,.68))
    part(0,1.46,0,.29,.17,.30,skin)
    part(0,1.74,0,.61,.54,.55,skin)
    part(0,2.025,-.012,.68,.15,.62,hair)
    part(-.19,1.935,.22,.36,.115,.16,hair)
    for side in (-1,1):
        part(side*.123,1.777,.279,.066,.075,.025,INK)
        arm_y=1.05+(.14 if side==1 else 0)*reach
        arm_z=side*math.sin(phase)*.15*move + (.33 if side==1 else 0)*reach
        part(side*.49,arm_y,arm_z,.23,.44,.32,coat,-side*.13*reach)
        part(side*.49,arm_y-.27+.17*reach,arm_z+.10*reach,.21,.20,.29,skin)
    part(0,1.623,.28,.122,.107 if mood=="shock" else .031,.032,INK)
    if mood=="shock":
        for side in (-1,1):
            part(side*.12,1.863,.277,.10,.023,.025,INK)


def set_town(frame, party, time):
    for z in range(-11,18):
        for x in range(-9,10):
            if z >= 12 or (party and z < -7):
                color = "#414d69"
            elif -2 <= x <= 2:
                color = ("#596283","#626b8c")[(x+z)%2]
            else:
                color = ("#6b927b","#789b82")[(x+z)%2]
            frame.surface([(x,0,z),(x+1.003,0,z),(x+1.003,0,z+1.003),(x,0,z+1.003)],color,0)
    for x,z,color in [(-6,-3,"#775b8b"),(6,-2,"#7a6187"),(-8,-8,"#586b92"),(7,-8,"#675d88")]:
        frame.box(x,1.3,z,3.1,2.6,1.75,color)
        frame.box(x,2.67,z,3.35,.30,2.05,"#444a70")
        for offset in [-.85,.85]:
            frame.box(x+offset,1.48,z+.895,.62,.58,.04,"#ffd3a0")
    if party:
        frame.box(0,1.54,-3.4,6.0,3.08,1.08,"#414273")
        frame.box(0,3.14,-3.38,6.17,.29,1.19,"#683ea0")
        frame.box(0,2.71,-2.81,3.8,.48,.12,"#241d4d")
        frame.label(0,2.72,-2.74,"TOWN DANCE",3.32,CYAN)
        frame.surface([(-2.88,.117,-2.46),(2.88,.117,-2.46),(2.88,.117,2.76),(-2.88,.117,2.76)], "#414364", 1)
        for i in range(8):
            for j in range(7):
                tint = ("#8064a1","#5e6399","#ad77a3","#576d9e")[(i+2*j+int(time*3))%4]
                x,z=(i-3.5)*.68,(j-3)*.68
                frame.surface([(x-.33,.124,z-.33),(x+.33,.124,z-.33),
                               (x+.33,.124,z+.33),(x-.33,.124,z+.33)],tint,2)
        for x in (-2.6,2.6):
            frame.box(x,1.28,-2.55,.62,1.1,.45,INK)
            for y in (1.16,1.54):
                frame.box(x,y,-2.313,.28,.23,.025,"#8b6dc7")
        for i in range(19):
            x=-3+i/3
            y=3.27+.28*(abs(x)/3)**2
            color=(AMBER,CYAN,"#f397ce")[i%3]
            frame.box(x,y,-2.09,.093,.125,.076,color)
    else:
        frame.box(0,1.36,-2.86,5.4,2.72,1.0,"#6a70a0")
        frame.box(0,2.78,-2.83,5.64,.27,1.15,"#374368")
        frame.box(.31,1.11,-2.34,3.63,2.19,.08,"#48537e")
        for y in (.33,.63,.93,1.23,1.53,1.83):
            frame.box(.31,y,-2.29,3.57,.033,.038,"#7781a7")
        frame.box(-1.88,1.82,-2.24,.34,.23,.15,AMBER)
        frame.box(2.37,.24,-2.01,.43,.45,.56,"#576c84")
        frame.box(2.37,.63,-2.01,.58,.56,.54,GREEN)


def kid(frame,x,z,time,move=0,reach=0,mood="neutral"):
    block_person(frame,x,z,"#49b5d9","#e2a579","#343048",time*13,move,reach,mood)


def crowd(frame,time,energy):
    for index,(x,z,coat,skin,hair) in enumerate([
        (-1.78,-.7,"#f793b4","#e7aa7d","#583a67"),
        (1.78,-.84,"#9b8aff","#b47458","#3c3252"),
        (-2.12,1.24,GREEN,"#b97e62","#4e454e"),
        (2.16,1.12,"#fcba68","#edbc90","#884d5b"),
    ]):
        sway=.12*math.sin(time*7+index)*energy
        block_person(frame,x+sway,z,coat,skin,hair,time*7+index,.48*energy,
                     .53*energy,"neutral" if energy else "shock",.87)


def crater(frame, growth):
    frame.disc(0,.133,.38,1.32*growth,.97*growth,"#36304d",3)
    frame.disc(0,.138,.38,1.09*growth,.76*growth,"#201d33",3)
    frame.disc(.02,.142,.44,.81*growth,.55*growth,"#17172c",3)
    for i in range(7):
        a=TAU*i/7
        x,z=math.cos(a),math.sin(a)
        frame.surface([(x*growth,.147,.38+z*.68*growth),
                       ((x*1.39-z*.08)*growth,.147,.38+(z*1.01+x*.1)*growth),
                       (x*1.32*growth,.147,.38+z*1.13*growth)],"#2a233c",3)


def rhythmic_rep(frame,x,z,t,beats,throw=False):
    for index,beat in enumerate(beats):
        u=clamp((t-beat)/.32)
        if t<beat:
            continue
        end_x=(-1.03,0,1.03)[index] if throw else x
        end_z=(.97,1.36,.97)[index] if throw else z
        if throw or t < beat+.32:
            frame.cone(lerp(x,end_x,u),.53+math.sin(math.pi*u)*1.26,
                       lerp(z,end_z,u),.94,TAU*u,AMBER if throw and index==2 else ORANGE)
    if not throw and not any(beat<=t<beat+.32 for beat in beats):
        frame.cone(x,.53,z,.94,0,ORANGE)


def draw_scene(shot,t,duration,beats):
    u=clamp(t/duration)
    pulse = max((math.exp(-19*(t-b)) for b in beats if t>=b),default=0.)
    if shot=="town":
        if .68 <= t < duration*.67:
            frame=Frame((3.45-u*.5,4.1,8.1),(0,1.28,-.35),1.03)
            set_town(frame,True,t)
            crowd(frame,t,1)
        else:
            frame=Frame((1.67-u*.5,2.44,4.77),(-.08,1.47,.07),1.17)
            set_town(frame,False,t)
            kid(frame,-.34,.13,t,0,.82)
            frame.cone(.28,.92+.37*abs(math.sin(t*8)),.63,1.07,-.3+t*3)
    elif shot in {"training","drill","collection","exit"}:
        close=shot=="drill"
        if shot=="collection":
            frame=Frame((2.05,2.81,5.18-u*.21),(.03,.93,.63),1.13)
        elif close:
            frame=Frame((1.57-u*.41,2.11,4.30),(.08,1.36,.36),1.17+.11*pulse)
        elif shot=="exit":
            frame=Frame((1.47-u*.24,2.36,4.75),(.15,1.20,.21),1.13)
        else:
            frame=Frame((3.1-u*.53,2.88,6.68),(.03,1.21,-.11))
        set_town(frame,False,t)
        kid(frame,-.54 if shot!="exit" else lerp(-.10,-.59,u),.1,t, .8 if shot=="exit" else 0, .50+.68*pulse if close else 1)
        for index,(x,z) in enumerate([(-1.30,.49),(-.55,.53),(.36,.66),(1.20,.43)]):
            if index==2 and shot in {"training","drill"}:
                continue
            if index<3 or shot in {"collection","exit"}:
                frame.disc(x,.023,z,.34,.21,"#4d5977",layer=3)
                frame.cone(x,.43 if index!=1 else .28,z, .64 if index==1 else 1,0,
                           "#eeba52" if index==3 else ORANGE)
            if shot in {"collection","exit"} and index==3:
                frame.label(x,.50,z+.207,"MAYOR",.42,WHITE)
        if shot=="exit":
            frame.box(.22,2.40,-2.24,2.10,.31,.07,INK)
            frame.label(.22,2.40,-2.197,"MAYOR’S HOUSE",1.98,AMBER)
        if close:
            rhythmic_rep(frame,.27,.81,t,beats)
        elif shot=="training":
            frame.cone(.29,.81+math.sin(math.pi*u)*.72,.62,.98,TAU*smooth(u))
    else:
        if shot=="hole":
            frame=Frame((.8,5.30-u*.6,6.10),(0,.75,.08),1.08)
        elif shot in {"rescue","marked"}:
            frame=Frame((2.31-u*.60,3.86,6.08),(.0,.96,.20),1.15+.07*pulse)
        elif shot=="label":
            frame=Frame((1.1,2.60-u*.15,4.2),(.45,1.01,.60),1.18)
        elif shot=="mayor":
            frame=Frame((1.86,2.54,5.35-u*.18),(.18,1.33,.45),1.12)
        else:
            frame=Frame((3.8-u,3.1,7.85),(0,1.1,.02),1.12)
        set_town(frame,True,t)
        growth=.19+.81*smooth((u-.35)*2.4) if shot=="hole" else 1.
        crater(frame,growth)
        crowd(frame,t,0)
        if shot in {"arrival","rescue","marked","mayor","label"}:
            kid(frame,-.70,-.83,t,0,.45+.68*pulse if shot=="rescue" else .1)
        if shot in {"mayor","label"}:
            block_person(frame,.99,-.69,"#f3bd62","#a97661","#5d4864",0,0,.75,"shock" if shot=="label" else "neutral",1.11)
            frame.box(.99,1.44,-.405,.30,.12,.055,INK)
            frame.label(.99,1.44,-.37,"MAYOR",.26,AMBER)
        if shot=="rescue":
            rhythmic_rep(frame,-.28,-.46,t,beats,True)
        if shot in {"marked","mayor","label"}:
            for x,z in [(-1.03,.97),(0,1.36),(1.03,.97)]:
                frame.cone(x,.53,z,.94,0,"#eeba52" if x>0 else ORANGE)
            if shot=="label":
                frame.box(1.03,.52,1.16,.47,.17,.033,INK)
                frame.label(1.03,.52,1.185,"MAYOR",.45,AMBER)
    return frame.finish()


def caption(image,text,rep_age=None):
    draw=ImageDraw.Draw(image)
    y=739
    if rep_age is not None:
        face=font(round(79+14*math.exp(-13*rep_age)))
        draw.text((W*.47,y+2),text,font=face,fill=AMBER,anchor="mm",stroke_width=7,stroke_fill=INK)
        draw.text((W*.47,y-1),text,font=face,fill=AMBER,anchor="mm",stroke_width=4,stroke_fill=INK)
        return
    words=text.split()
    size=54
    while draw.textlength(text,font=font(size))>W*.80:
        size-=1
    face=font(size)
    width=draw.textlength(text,font=face)
    x=W*.474-width/2
    for i,word in enumerate(words):
        draw.text((x,y+3),word,font=face,fill=WHITE,anchor="lm",stroke_width=7,stroke_fill=INK)
        draw.text((x,y),word,font=face,fill=AMBER if i==len(words)-1 else WHITE,anchor="lm",
                  stroke_width=4,stroke_fill=INK)
        x+=draw.textlength(word+" ",font=face)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("mode",choices=("stills","picture"))
    args=parser.parse_args()
    timing=json.loads(Path("timing.json").read_text())

    def frame_at(t):
        line=next(line for line in reversed(timing["shots"]) if line["start"]<=t)
        local=t-line["start"]
        end=line["end"]-line["start"]
        image=draw_scene(line["shot"],local,end,line["beats"])
        cue=next((cue for cue in reversed(line["captions"]) if cue["time"]<=local),None)
        if cue:
            rep_age=local-cue["time"] if line["beats"] else None
            caption(image,cue["text"],rep_age)
        return image

    if args.mode=="stills":
        directory=Path("stills")
        directory.mkdir(exist_ok=True)
        for index,line in enumerate(timing["shots"]):
            offset=(line["end"]-line["start"])*.64
            frame_at(line["start"]+offset).save(directory/f"{index:02d}-{line['shot']}.png")
        return
    frames=timing["frames"]
    command=["ffmpeg","-v","error","-y","-f","rawvideo","-pixel_format","rgb24",
             "-video_size",f"{W}x{H}","-framerate",str(FPS),"-i","-","-an","-vf",
             "scale=1080:1920:flags=lanczos","-c:v","libx264","-crf","18","-preset","fast",
             "-pix_fmt","yuv420p","picture.mp4"]
    with subprocess.Popen(command,stdin=subprocess.PIPE) as encoder:
        for i in range(frames):
            encoder.stdin.write(frame_at(i/FPS).tobytes())
            if i%150==0:
                print(f"Rendered {i+1}/{frames} frames",flush=True)
        encoder.stdin.close()
        if encoder.wait():
            raise SystemExit("FFmpeg picture render failed.")


if __name__=="__main__":
    main()
