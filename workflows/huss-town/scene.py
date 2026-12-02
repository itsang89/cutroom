"""Build and render the lit block-avatar episode from the shared timeline."""
import argparse
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

parser = argparse.ArgumentParser()
parser.add_argument("stage", choices=("stills", "picture"))
parser.add_argument("--samples", type=int, default=5)
parser.add_argument("--width", type=int, default=540)
args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
timing = json.loads(Path("timing.json").read_text())
fps = 30
stride = 2

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = args.samples
scene.cycles.use_denoising = True
scene.render.use_persistent_data = True
scene.render.resolution_x = args.width
scene.render.resolution_y = round(args.width * 16 / 9)
scene.render.fps = fps
scene.frame_start = 1
scene.frame_end = timing["frames"]
scene.frame_step = stride
scene.render.image_settings.file_format = 'PNG'
scene.render.use_overwrite = False
scene.world = bpy.data.worlds.new("Blue hour")
scene.world.use_nodes = True
background = scene.world.node_tree.nodes.get('Background')
background.inputs[0].default_value = (.027,.043,.15,1)
background.inputs[1].default_value = .39
scene.view_settings.view_transform = 'AgX'

def color(hex):
    rgb=tuple(int(hex[i:i+2],16)/255 for i in (0,2,4))
    return tuple(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in rgb)

def mat(name,hex,rough=.63,emission=0):
    m=bpy.data.materials.new(name)
    m.diffuse_color=(*color(hex),1)
    m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=m.diffuse_color
    p.inputs['Roughness'].default_value=rough
    if emission:
        p.inputs['Emission Color'].default_value=m.diffuse_color
        p.inputs['Emission Strength'].default_value=emission
    return m

skin=mat('warm vinyl','e4af87')
hood=mat('teal sweatshirt','148c87',.87)
hood_dark=mat('dark screenprint','075455',.90)
ink=mat('espresso','171b2e')
cap=mat('cap','ae5028',.9)
denim=mat('indigo','23344e',.86)
white=mat('rubber and reflectors','eee7ce')
shoe=mat('plum rubber','5d3755')
orange=mat('traffic orange','ff631f',.35)
rubber=mat('cone base','2a2942')
road=mat('asphalt','313748',.88)
curb=mat('sidewalk','8b8b9c')
stone=mat('concrete','66728e')
grass=mat('grass','415546')
fence=mat('cedar fence','674846')
wall=mat('limewash','847383')
door=mat('garage cladding','4a4b6c')
roof=mat('roof','33283e')
blue=mat('blue siding','526283')
pink=mat('pink siding','947178')
plum=mat('party clothes','9257ce')
mint=mat('party mint','64ceb3')
red=mat('party coral','de6d92')
bulb=mat('porch bulbs','ffae62',.24,3.4)
party_bulbs=[mat('party light '+str(i),h,.21,3) for i,h in enumerate(['ff64ae','ffcd72','59f7e8'])]

def cube(name,loc,sc,material,bevel=.035,parent=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o=bpy.context.object
    o.name=name
    o.parent=parent
    o.location=loc
    o.dimensions=sc
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.rotation_euler=rot
    o.data.materials.append(material)
    if bevel:
        b=o.modifiers.new('Rounded corners','BEVEL')
        b.width=bevel
        b.segments=2
        o.modifiers.new('Even normals','WEIGHTED_NORMAL')
    return o

def empty(name,loc,parent=None):
    o=bpy.data.objects.new(name,None)
    scene.collection.objects.link(o)
    o.parent=parent
    o.location=loc
    return o

def tube(name,points,material,r,parent=None):
    d=bpy.data.curves.new(name,'CURVE')
    d.dimensions='3D'
    d.bevel_depth=r
    d.resolution_u=8
    s=d.splines.new('POLY')
    s.points.add(len(points)-1)
    for p,xyz in zip(s.points,points): p.co=(*xyz,1)
    o=bpy.data.objects.new(name,d)
    scene.collection.objects.link(o)
    o.parent=parent
    d.materials.append(material)
    return o

def lathe(name, rings, material, parent, offset=(0,0,0), sides=36):
    vertices=[(r*math.cos(i*math.tau/sides),r*math.sin(i*math.tau/sides),z)
              for z,r in rings for i in range(sides)]
    quads=[(j*sides+i,j*sides+(i+1)%sides,(j+1)*sides+(i+1)%sides,(j+1)*sides+i)
           for j in range(len(rings)-1) for i in range(sides)]
    quads += [tuple(reversed(range(sides))),
              tuple(range((len(rings)-1)*sides,len(rings)*sides))]
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(vertices,[],quads)
    mesh.update()
    obj=bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(obj)
    obj.parent=parent
    obj.location=offset
    mesh.materials.append(material)
    for polygon in mesh.polygons:
        polygon.use_smooth=len(polygon.vertices)==4
    return obj


def face_patch(name, points, head):
    vertices=[(x,-math.sqrt(.318**2-x*x)-.001,z) for x,z in points]
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(vertices,[],[tuple(range(len(vertices)))])
    mesh.update()
    obj=bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(obj)
    obj.parent=head
    mesh.materials.append(ink)


def character(name,position,shirt,rotation=0,party=False):
    root=empty(name,position)
    root.rotation_euler.z=rotation
    # Studios' six-part idiom: square torso, two one-piece arms, two
    # one-piece legs, and a short rounded cylinder head.
    cube('Torso',(0,0,1.375),(.92,.46,.91),shirt,.008,root)
    head=empty('Neck joint',(0,0,2.08),root)
    lathe('Classic cylinder head',[(-.237,.245),(-.217,.287),(-.174,.318),
          (.153,.318),(.200,.29),(.232,.246)],skin,head)
    for side in (-1,1):
        face_patch('Printed oval eye',[(side*.119+.037*math.cos(i*math.tau/18),
                   .037+.055*math.sin(i*math.tau/18)) for i in range(18)],head)
    mouth=[(-.124,-.062),(-.092,-.095),(-.049,-.116),(0,-.124),
           (.049,-.116),(.092,-.095),(.124,-.062)]
    def smile_edge(delta):
        return [(x,z+delta*(1-(abs(x)/.124)**3)) for x,z in mouth]
    for i in range(len(mouth)-1):
        top, bottom=smile_edge(.013),smile_edge(-.016)
        face_patch('Printed smile segment',[top[i],top[i+1],bottom[i+1],bottom[i]],head)
    if not party:
        lathe('Canvas cap crown',[(.144,.331),(.210,.339),(.274,.307),
              (.327,.225),(.351,.11),(.355,.014)],cap,head)
        fan=[(.33*math.cos(-math.pi+i*math.pi/20),.42*math.sin(-math.pi+i*math.pi/20)-.027,.166)
             for i in range(21)]
        brim_mesh=bpy.data.meshes.new('Bill')
        brim_mesh.from_pydata(fan,[],[tuple(range(len(fan)))])
        brim=bpy.data.objects.new('Bill',brim_mesh)
        scene.collection.objects.link(brim)
        brim.parent=head
        brim_mesh.materials.append(cap)
        brim.modifiers.new('Brim thickness','SOLIDIFY').thickness=.027
        for side in (-1,1):
            for i in range(3):
                cube('Printed jacket stripe',(side*(.105+i*.032),-.233,1.663-i*.026),
                     (.018,.006,.198-i*.04),white,0,root)
        cube('Printed pouch',(0,-.234,1.102),(.366,.005,.135),hood_dark,0,root)
    sleeves, legs = [], []
    for side in (-1,1):
        arm=empty('Shoulder',(side*.69,0,1.829),root)
        cube('Rigid arm',(0,0,-.345),(.46,.46,.69),shirt,.006,arm)
        cube('Bare end',(0,0,-.797),(.46,.46,.214),skin,.004,arm)
        sleeves.append(arm)
        leg=empty('Hip',(side*.23,0,.92),root)
        cube('Rigid leg',(0,0,-.42),(.457,.46,.84),denim,.007,leg)
        cube('Printed trainer face',(0,-.232,-.837),(.449,.005,.161),ink,0,leg)
        cube('Printed sole line',(0,-.235,-.895),(.449,.005,.026),white,0,leg)
        legs.append(leg)
    return root,head,sleeves,legs


def cone(name,position,scale=1,finish=None):
    root=empty(name,position)
    root.scale=(scale,)*3
    cube('Weighted base',(0,0,.026),(.61,.61,.065),rubber,.025,root)
    levels=[(.07,.240),(.29,.178),(.44,.135),(.79,.034)]
    verts=[(x*r,y*r,z) for z,r in levels for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    polygons=[(j*4+i,j*4+(i+1)%4,(j+1)*4+(i+1)%4,(j+1)*4+i)
              for j in range(3) for i in range(4)]
    polygons.append((12,13,14,15))
    mesh=bpy.data.meshes.new('Cone body')
    mesh.from_pydata(verts,[],polygons)
    mesh.update()
    o=bpy.data.objects.new('Striped cone',mesh)
    scene.collection.objects.link(o)
    o.parent=root
    mesh.materials.append(finish or orange)
    mesh.materials.append(white)
    for p in mesh.polygons: p.material_index=int(4<=p.index<8)
    return root

def lamp(name,loc,power,hex,size,target=None):
    data=bpy.data.lights.new(name,'AREA' if target else 'POINT')
    data.energy=power
    data.color=color(hex)
    if target: data.shape='DISK'; data.size=size
    else: data.shadow_soft_size=size
    o=bpy.data.objects.new(name,data); scene.collection.objects.link(o); o.location=loc
    if target: o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()

cube('Lot',(0,0,-.12),(100,100,.2),grass)
cube('Street',(0,-6,.004),(35,4.0,.065),road)
cube('Curb',(0,-3.87,.048),(35,.34,.13),curb)
for x in range(-16,17,3): cube('Lane paint',(x,-5.9,.044),(1.43,.045,.009),hood_dark,0)
cube('Garage apron',(0,-.17,.031),(4.96,6.94,.082),stone)
cube('Garage mass',(0,3.07,1.4),(5.45,2.35,2.8),wall)
cube('Garage door',(0,1.86,1.12),(3.65,.13,2.12),door,.025)
for i in range(7):
    cube('Garage slat',(0,1.78,.22+i*.272),(3.59,.020,.023),blue,.004)
for x in [-2.1,2.1]:
    cube('Sconce mount',(x,1.83,2.06),(.21,.15,.34),ink,.031)
    cube('Sconce shade',(x,1.73,2.04),(.15,.11,.21),bulb,.026)
    lamp('Porch falloff',(x,1.50,2.06),33,'ffbd79',.22)
cube('Garage roof beam',(0,2.02,2.70),(5.85,.50,.36),roof)
for side in [-1,1]:
    cube('Roof pitch',(0,2.96+side*.54,3.05),(5.85,1.22,.18),roof,rot=(-side*.32,0,0))
for i in range(29):
    x=-9+i*.34
    if abs(x)<2.9: continue
    cube('Fence board',(x,1.9,.64),(.29,.10,1.29),fence,.019)
for x,y,material in [(-7,6,blue),(6.6,6.0,pink),(11,9,blue),(-12,10,pink)]:
    cube('House',(x,y,1.57),(4.35,3.6,3.14),material)
    for side in [-1,1]:
        cube('House roof',(x,y+side*.88,3.46),(4.79,2.05,.17),roof,rot=(-side*.38,0,0))
    for dx in [-1.20,1.11]:
        cube('Lit window',(x+dx,y-1.825,1.85),(.79,.042,.88),bulb,.024)
        cube('Window sash',(x+dx,y-1.865,1.85),(.050,.047,.88),door)
party=6.6
deck = []
edge = [(0,-1.52),(.18,-.95),(-.14,-.35),(.12,.13),(-.12,.78),(.05,1.52)]
for side in (-1,1):
    border = [(side*2.23,-1.52), *edge, (side*2.23,1.52)]
    if side == -1:
        border.reverse()
    count = len(border)
    verts = [(x,y,z) for z in (-.09,.09) for x,y in border]
    faces = [tuple(reversed(range(count))), tuple(range(count,2*count))]
    faces += [(i,(i+1)%count,(i+1)%count+count,i+count) for i in range(count)]
    mesh = bpy.data.meshes.new('Jagged dance floor')
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    mesh.materials.append(stone)
    slab = bpy.data.objects.new('Dance floor half',mesh)
    scene.collection.objects.link(slab)
    slab.location = (party,2.68,.09)
    deck.append(slab)
cube('Recessed pavement',(party,2.68,.010),(1.3,3.03,.038),ink,.004)
for x in (party-2.12, party+2.12):
    cube('Light pole',(x,1.36,1.40),(.10,.10,2.80),roof,.012)
tube('String light cable',[(party-2+i*.36,1.24,2.48+.33*((i-5.5)/5.5)**2)
                          for i in range(12)],ink,.012)
for i in range(12):
    x=party-2+i*.36
    z=2.48+.33*((i-5.5)/5.5)**2
    cube('Party string light',(x,1.24,z),(.111,.105,.113),party_bulbs[i%3],.036)
lamp('Pink party glow',(party-1.3,1.9,2.17),145,'ff619e',.45)
lamp('Cyan party glow',(party+1.6,3.1,1.8),95,'53efea',.45)
dancers=[]
for i,(x,y,shirt) in enumerate([(5.42,2.1,plum),(7.11,2.15,mint),(7.58,2.72,red)]):
    dancers.append(character('Party guest',(x,y,.19),shirt,(-.22,.26,.49)[i],True))
lamp('Cool moon',(-2,-.5,6.2),510,'b5caff',1.35,(0,0,.4))
lamp('Soft key',(-3,-4,4),215,'c7d5ff',3,(0,0,1.24))
lamp('Bounce fill',(2.25,-1.5,2.3),66,'f4c395',2.1,(0,0,1.3))

hero,head,sleeves,legs=character('Flipper',(-.18,0,.073),hood)
mayor,mayor_head,mayor_arms,_ = character('Mayor',(party+1.3,1.7,.18),blue,party=True)
gold = mat('Gold', 'f9b338', .32)
badge = cube('Mayor sash',(0,-.24,1.38),(.16,.025,.88),gold,.008,mayor,rot=(0,-.57,0))

def prop(name, position, scale=1, finish=None):
    if timing["prop"] == "cone":
        return cone(name, position, scale, finish)
    root = empty(name, position)
    root.scale = (scale,)*3
    cube('Parcel', (0,0,.32), (.61,.53,.64), finish or orange, .024, root)
    cube('Packing tape', (0,0,.643), (.15,.533,.008), white, .002, root)
    cube('Packing tape end', (0,-.27,.48), (.15,.008,.32), white, .002, root)
    return root

practice = [prop('Practice prop', (x,y,.075), scale, finish)
            for x,y,scale,finish in [(-1.2,-.2,.68,None),(-.49,-.30,1.04,None),(.38,-.19,.9,gold)]]
toss = prop('Flipped prop',(.56,-.4,.12),.90)
barriers = [prop('Landed prop', (party+x,.84,.042), scale, finish)
            for x,scale,finish in [(-.76,.74,None),(0,1.04,None),(.76,.9,gold)]]
last_prop = prop('Owner’s prop',(0,-.55,.078),1.28,gold)
sticker = cube('Property sticker',(0,-.38,.17),(.86,.018,.26),white,.012,last_prop)
label_data = bpy.data.curves.new('Owner label','FONT')
label_data.body = 'MAYOR'
label_data.align_x = 'CENTER'
label_data.align_y = 'CENTER'
label_data.size = .19
label_data.materials.append(ink)
label = bpy.data.objects.new('Owner label', label_data)
scene.collection.objects.link(label)
label.parent = last_prop
label.location = (0,-.392,.17)
label.rotation_euler.x = math.pi / 2

def cam(name,loc,lens,target):
    data=bpy.data.cameras.new(name)
    data.lens=lens
    o=bpy.data.objects.new(name,data)
    scene.collection.objects.link(o)
    o.location=loc
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
    return o

cameras = {
    'town': cam('Across the street',(5.1,-5.8,3.78),33,(6.6,2.3,1.70)),
    'training': cam('Driveway',(2.1,-5.25,1.70),44,(0,-.1,1.30)),
    'drill': cam('Low angle practice',(1.42,-5.2,.72),44,(.04,-.075,1.37)),
    'collection': cam('Prop lineup',(.3,-3.1,1.43),34,(-.47,-.10,.55)),
    'hole': cam('Floor from above',(6.56,4.87,6.25),37,(6.6,2.22,.13)),
    'arrival': cam('Stage arrival',(4.74,-3.70,1.26),43,(5.83,1.0,1.26)),
    'rescue': cam('Low angle rescue',(5.66,-4.10,.86),39,(6.55,1.18,1.13)),
    'marked': cam('Across the barricade',(6.6,-3.56,2.89),35,(6.6,1.96,1.04)),
    'mayor': cam('Mayor close-up',(8.84,-1.40,2.39),53,(7.90,1.70,1.89)),
    'label': cam('Property sticker',(.25,-3.25,.96),44,(0,-.58,.44)),
    'exit': cam('Driveway exit',(-1.91,-5.52,1.56),42,(0,0,1.26)),
}
hook = cam('Opener face',(1.04,-3.08,2.01),60,(-.18,0,1.89))
except_face = cam('Exception face',(.56,-2.88,1.33),58,(-.18,0,1.63))
lamp('Dance floor fill',(party,-1.7,4.3),260,'d7e1ff',3.8,(party,2.0,.4))

def key(obj, frame, *fields):
    for field in fields:
        obj.keyframe_insert(field, frame=frame)


def visible(obj, shown, frame):
    obj.hide_render = not shown
    key(obj, frame, 'hide_render')
    for child in obj.children:
        visible(child, shown, frame)


def cut(camera, frame):
    scene.timeline_markers.new(camera.name, frame=frame).camera = camera


for shot in timing["shots"]:
    name = shot["shot"]
    first = shot["first_frame"]
    end = shot["end_frame"]
    cut(hook if name == 'town' else cameras[name], first+1)
    if name == 'town' and end-first >= 18:
        split = min(end-6, first+max(8, round((end-first)*.27)))
        punch = next((cue["frame"] for cue in shot["captions"] if cue["text"] == "EXCEPT"),
                     first+round((end-first)*.76))
        cut(cameras[name], split+1)
        cut(except_face, max(split+2, min(punch, end-2))+1)

    for index in range(first, end, stride):
        frame = index+1
        age = (index-first)/fps
        progress = min(1, (index-first)/max(1,end-first-stride))
        t = index/fps
        reveal = min(1,max(0,(progress-.24)*4))
        spread = .29*reveal if name == 'hole' else .29 if name in ('arrival','rescue','marked','mayor') else 0
        for side, half in zip((-1,1),deck):
            half.location.x = party+side*spread
            half.rotation_euler.y = side*spread*.22
            key(half,frame,'location','rotation_euler')

        active_dance = name in ('town','training','drill','collection','marked')
        for i,(guest,guest_head,arms,guest_legs) in enumerate(dancers):
            wave = math.sin(t*9+i) if active_dance else 0
            guest.location.z = .19+.09*abs(wave)
            guest.rotation_euler.z = (-.22,.26,.49)[i]+.28*wave
            guest_head.rotation_euler.x = .13*wave + (.24*reveal if name == 'hole' else 0)
            key(guest,frame,'location','rotation_euler')
            key(guest_head,frame,'rotation_euler')
            for side,(arm,leg) in enumerate(zip(arms,guest_legs)):
                arm.rotation_euler.x = .72+.71*math.sin(t*9+i+side*2) if active_dance else -.28*reveal
                leg.rotation_euler.x = (.24 if side else -.24)*wave
                key(arm,frame,'rotation_euler')
                key(leg,frame,'rotation_euler')

        phase, hit, thrown = 0, -1, 0
        for i, at in enumerate(shot["beats"]):
            previous_gap = at-shot["beats"][i-1] if i else .201
            action_time = min(.201, previous_gap)
            next_gap = shot["beats"][i+1]-at if i+1 < len(shot["beats"]) else .30
            action_time = min(action_time if i+1 < len(shot["beats"]) else .26, next_gap)
            if age+1e-9 >= at:
                hit = i
                phase = min(1, max(0,(age-at)/action_time))
                thrown = i+int(phase >= .96)
        lift = math.sin(phase*math.pi)

        hero.location = (-.18,0,.073)
        hero.rotation_euler.z = .11
        stride_pose = 0
        if name == 'arrival':
            hero.location = (4.32+1.5*progress,.64,.043+.09*abs(math.sin(age*14)))
            hero.rotation_euler.z = 1.03
            stride_pose = .65*math.sin(age*14)
        elif name in ('rescue','marked','mayor'):
            hero.location = (5.68,.76,.043)
            if name == 'marked':
                hero.location.x = 4.86
            hero.rotation_euler.z = .94 if name == 'rescue' else 1.20
        elif name == 'label':
            hero.location = (2.6,0,.073)
        elif name == 'exit':
            hero.location = (-.20+1.68*progress,.04+.70*progress,.075+.045*abs(math.sin(age*13)))
            hero.rotation_euler.z = 1.48
            stride_pose = .6*math.sin(age*13)
        key(hero,frame,'location','rotation_euler')
        head.rotation_euler.x = .035-.22*lift
        head.rotation_euler.z = .08*math.sin(t*3.0)
        key(head,frame,'rotation_euler')
        for i,(arm,leg) in enumerate(zip(sleeves,legs)):
            pose = stride_pose * (-1 if i else 1)
            arm.rotation_euler.x = -.12+pose - (1.18*lift if i else .32*lift)
            if name in ('drill','rescue') and i:
                arm.rotation_euler.x -= .55
            leg.rotation_euler.x = -pose
            key(arm,frame,'rotation_euler')
            key(leg,frame,'rotation_euler')

        if name == 'rescue':
            target = barriers[max(0,hit)%3].location
            toss.location = (6.02+(target.x-6.02)*phase,
                             .44+(target.y-.44)*phase,
                             .40+(target.z-.40)*phase+lift*1.53)
        else:
            toss.location = (.55+.22*lift,-.51,.36+lift*1.48)
        toss.rotation_euler = (.12,phase*math.tau,.18)
        key(toss,frame,'location','rotation_euler')
        visible(toss,name == 'drill' or (name == 'rescue' and thrown <= hit),frame)
        for i,prop_obj in enumerate(barriers):
            visible(prop_obj,(name == 'rescue' and i < thrown) or name in ('marked','mayor'),frame)

        for prop_obj in practice:
            visible(prop_obj,name in ('training','drill','collection'),frame)
        visible(last_prop,name == 'label',frame)
        visible(mayor,name in ('marked','mayor'),frame)
        mayor_head.rotation_euler.x = .10*math.sin(age*7)
        mayor_arms[0].rotation_euler.x = -.65-.5*math.sin(age*7)
        key(mayor_head,frame,'rotation_euler')
        key(mayor_arms[0],frame,'rotation_euler')

scene.camera = hook if timing["shots"][0]["shot"] == "town" else cameras[timing["shots"][0]["shot"]]
scene.frame_set(1)
if args.stage == "stills":
    scene.render.use_overwrite = True
    Path("stills").mkdir(exist_ok=True)
    for i, shot in enumerate(timing["shots"]):
        scene.frame_set(shot["sample_frame"]+1)
        scene.render.filepath = str(Path("stills",f'{i:02d}-{shot["shot"]}.png').resolve())
        bpy.ops.render.render(write_still=True)
else:
    Path("frames").mkdir(exist_ok=True)
    scene.render.filepath = str(Path("frames/frame-").resolve())
    bpy.ops.wm.save_as_mainfile(filepath=str(Path("episode.blend").resolve()))
    bpy.ops.render.render(animation=True)
