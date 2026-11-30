#!/usr/bin/env python3
"""Render the early T3K and ST3K placement mockups.

Run with CadQuery, NumPy, Pillow, librsvg (rsvg-convert), and KiCad 10:
    python3 docs/eurorack/figures/render-early-panel-stacks.py /tmp/t3k-preview

The panel artwork and control positions come from the concept source. The
I/O slab and component bodies are mechanical placeholders. The processor
uses a STEP export of the current KiCad placement. The gaps are exaggerated
for display and do not provide evidence of fit, access, or electrical design.
"""

import argparse
import math
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET
import json

import cadquery as cq
import numpy as np
from PIL import Image, ImageDraw, ImageFont

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output', type=Path)
parser.add_argument('--repo', type=Path, default=Path(__file__).resolve().parents[3])
parser.add_argument('--processor-step', type=Path, help='Reuse a STEP export with the outline upper-left origin')
args = parser.parse_args()
source = args.repo / 'hardware/panel/concept'
out = args.output
out.mkdir(exist_ok=True, parents=True)
base = json.loads((source / 'layout.json').read_text())
mono = json.loads((source / 'mono-layout.json').read_text())
ns = 'http://www.w3.org/2000/svg'
ET.register_namespace('', ns)
vp = cq.Vector
face_height = 128.5

Z_IO = 91.0
Z_CORE = 177.0
FACE = (40, 36, 37)
BOARD = (34, 105, 84)
SHELL = (62, 68, 70)
BLACK = (25, 28, 31)
MOUNT = (128, 131, 128)
STEEL = (164, 164, 158)
THREADED = (110, 111, 105)
CORE = (38, 97, 83)
CAP = (20, 36, 47)
LED = (68, 154, 131)
DISPLAY = (14, 32, 31)
POT = (26, 29, 32)
BG = (232, 238, 240)


def cuboid(x, y, z, dx, dy, dz):
    return cq.Solid.makeBox(dx,dy,dz,vp(x-dx/2,y-dy/2,z))


def cylinder(x,y,z,diameter,h):
    return cq.Solid.makeCylinder(diameter/2,h,vp(x,y,z))


def collar(x,y,z,diameter,h,mouth):
    return cylinder(x,y,z,diameter,h).cut(cylinder(x,y,z-.1,mouth,h+.2))


def hex_nut(x,y,z,diameter,h,mouth):
    wire = cq.Workplane('XY').moveTo(x,y).polygon(6,diameter).extrude(h).val().translate((0,0,z))
    return wire.cut(cylinder(x,y,z-.1,mouth,h+.2))


def art_from_svg(svg, layout_id, width, readout=False):
    drawing = ET.parse(svg).getroot().find(f'.//{{{ns}}}g[@id="{layout_id}"]')
    doc = ET.Element(f'{{{ns}}}svg', {'width': f'{width}mm', 'height':'128.5mm', 'viewBox':f'0 0 {width} 128.5'})
    klasses = {'preset-readout'} if readout else {'panel-mark','audio-jack-art','gate-jack-art','encoder-upper-outline','panel-label'}
    for element in list(drawing) + list(drawing.find(f'{{{ns}}}g[@class="control-detail"]')):
        if element.get('class') in klasses:
            doc.append(element)
    name = out / f'{layout_id}{"-digits" if readout else "-art"}.svg'
    ET.ElementTree(doc).write(name,encoding='unicode')
    raster = name.with_suffix('.png')
    subprocess.run(['rsvg-convert','--dpi-x','500','--dpi-y','500','-o',str(raster),str(name)],check=True)
    return Image.open(raster).convert('RGBA')


def face_and_hardware(placements, width):
    plate = cuboid(width/2,face_height/2,0,width,face_height,1.6)
    holes = [cylinder(7.5,y,-1,3,4) for y in (3.,125.5)]
    details = []
    for p in placements:
        x,y = p['x_mm'], p['y_mm']
        kind = p['kind']
        if kind in ('pot','encoder'):
            holes.append(cylinder(x,y,-1,7 if kind=='encoder' else 6.8,4))
            details.extend((
                (collar(x,y,-.45,12,.40,6.8),THREADED),
                (cylinder(x,y,-6.8,8.5,6.5), POT),
                (cq.Solid.makeCone(3.78,4.25,.55,vp(x,y,-7.33)), POT),
            ))
            if kind=='pot':
                details.append((cuboid(x,y-2.65,-7.40,.45,1.5,.1),(197,201,194)))
            else:
                details.append((collar(x,y,-7.40,4.0,.1,3.55),(170,171,165)))
        elif kind in ('audio','gate','cv'):
            holes.append(cylinder(x,y,-1,6,4))
            details.extend(((hex_nut(x,y,-1.25,7.8,1.21,4.55), MOUNT),
                            (collar(x,y,-1.39,4.58,1.35,3.2), STEEL),
                            (cylinder(x,y,.8,3.2,.2),BLACK)))
        elif kind=='toggle':
            holes.append(cylinder(x,y,-1,5.7,4))
            arm = cylinder(x,y,-7.6,1.55,7.4).rotate((x,y,0),(x+1,y,0),25)
            details.extend(((hex_nut(x,y,-1.15,6.6,1.1,4.55),STEEL),
                            (cylinder(x,y,-2.0,4.7,1.9),MOUNT),(arm,STEEL)))
        elif kind=='led':
            holes.append(cylinder(x,y,-1,2.4,4))
            details.append((cylinder(x,y,-.7,2.4,1.8), LED))
        elif kind=='display':
            holes.append(cuboid(x,y,-1,16.,8.5,4))
            details.append((cuboid(x,y,.35,15.85,8.34,1.0),DISPLAY))
        elif kind=='usb':
            usbx, usby = (4.0,9.55) if p.get('rotation_deg')==90 else (9.55,4.0)
            holes.append(cuboid(x,y,-1,usbx,usby,4))
            outer = cuboid(x,y,-.37,usbx-.1,usby-.1,.7)
            inner = cuboid(x,y,-.40,usbx-.9,usby-.90,.8)
            details.append((outer.cut(inner),STEEL))
            details.append((cuboid(x,y,.38,usbx-.95,usby-.95,.7),BLACK))
    return [(plate.cut(*holes),FACE)], details


def io_concept(placements, width):
    # Draft board envelope behind the printed face. The KiCad I/O boards are empty.
    pcb = cuboid(width/2,64.25,Z_IO,width-1.3,112.0,1.6)
    shapes = [(pcb,BOARD)]
    for p in placements:
        x,y=p['x_mm'],p['y_mm']
        kind=p['kind']
        if y < 9 or y > 120: continue
        if kind in ('pot','encoder'):
            dx,dy = (9.5,11.35) if kind=='pot' else (13.,14.)
            shapes.append((cuboid(x,y,Z_IO-5,dx,dy,5.),SHELL))
            shapes.append((cylinder(x,y,Z_IO-7.0,5.8,2.3),THREADED))
            shapes.append((cylinder(x,y,Z_IO-8.8,2.7,2.2),STEEL))
        elif kind in ('cv','gate','audio'):
            shapes.append((cuboid(x,y-.6,Z_IO-5.5,7.5,8.5,5.5),BLACK))
            shapes.append((collar(x,y,Z_IO-7.0,5.6,1.6,3.3),MOUNT))
        elif kind=='usb':
            # A position reference only. The extender, mounting and route remain under study.
            dxy=(4.,9.55) if p.get('rotation_deg')==90 else (9.55,4.)
            shapes.append((cuboid(x,y,Z_IO-4,*dxy,4.0),MOUNT))
        elif kind=='display':
            shapes.append((cuboid(x,y,Z_IO-6.0,16,10,5.9),BLACK))
            shapes.append((cuboid(x,y,Z_IO-6.35,14.9,8,0.4),DISPLAY))
        elif kind=='led':
            shapes.append((cylinder(x,y,Z_IO-5.0,2.4,5),LED))
        elif kind=='toggle':
            shapes.append((cuboid(x,y,Z_IO-5.2,6.1,7.4,5.3),SHELL))
            shapes.append((cylinder(x,y,Z_IO-7.8,4.,2.8),MOUNT))
    for x,y in ((width/2-3.85,17.64),(width/2+.75,99.5)):
        # Corresponds to the common J1/J2 keepout, visible on the outward face in this exploded view.
        shapes.append((cuboid(x,y,Z_IO+1.6,18.6 if y<40 else 12.4,4.85,2.0),BLACK))
    return shapes


def processor(width):
    parts = processor_model.Solids()
    out = []
    for part in parts:
        a=part.BoundingBox()
        if a.xlen>27 and a.ylen>110:
            material=CORE
        elif a.ylen>=15 or a.xlen>=12:
            material=BLACK
        elif min(a.xlen,a.ylen)<1.25:
            material=STEEL
        elif a.zlen>=3:
            material=(36,46,51)
        else:
            material=CAP
        out.append((part.rotate((0,0,0),(1,0,0),180).translate(((width-28)/2,8.0,Z_CORE+1.6)), material))
    return out


def fit(verts):
    return np.array([p.toTuple() for p in verts])


class View:
    mult=2
    yaw=math.radians(31)
    pitch=math.radians(-13)
    scale=4.58*mult
    right = np.array([math.cos(yaw),0.,math.sin(yaw)])
    down = np.array([-math.sin(yaw)*math.sin(pitch),math.cos(pitch),math.cos(yaw)*math.sin(pitch)])
    far = np.cross(right,down)
    # Neutral directional shading in a matte drafting style.
    light=np.array([-0.32,-0.54,-0.78])
    light/=np.linalg.norm(light)
    width,height=624,813

    def __init__(self):
        self.ox,self.oy=43*self.mult,176*self.mult
        self.image=Image.new('RGBA',(self.width*self.mult,self.height*self.mult), BG)
        self.draw=ImageDraw.Draw(self.image)

    def mesh(self, group):
        layers=[]
        for obj,base_color in group:
            vertices,indices=obj.tessellate(.16,.18)
            if not len(indices): continue
            xyz=fit(vertices)
            ind=np.array(indices)
            a,b,c=xyz[ind[:,0]],xyz[ind[:,1]],xyz[ind[:,2]]
            normal=np.cross(b-a,c-a)
            lengths=np.linalg.norm(normal,axis=1)
            lengths[lengths==0] = 1
            normal=normal/lengths[:,None]
            depth=(xyz @ self.far)[ind].mean(axis=1)
            tx=(xyz @ self.right)*self.scale+self.ox
            ty=(xyz @ self.down)*self.scale+self.oy
            f=np.maximum(0, normal@self.light)
            for d,facing,v,n in zip(depth,normal@self.far,ind,f):
                if facing >= -1e-9: continue
                c=tuple(round(min(255,component*(0.61+0.44*n)+5)) for component in base_color)
                layers.append((d,[(tx[i],ty[i]) for i in v],c))
        for d,verts,c in sorted(layers,key=lambda x:x[0],reverse=True):
            self.draw.polygon(verts,fill=c)

    def decal(self, decal, model_width, depth):
        # Pixel-inverse projection of the panel's authored artwork.
        scale = np.diag([decal.width/model_width,decal.height/face_height])
        affine = self.scale*np.array([[self.right[0], self.right[1]],[self.down[0],self.down[1]]])
        offset=np.array([self.ox, self.oy])+depth*self.scale*np.array([self.right[2],self.down[2]])
        inv=scale @ np.linalg.inv(affine)
        delta=inv @ -offset
        tex=decal.transform(self.image.size,Image.Transform.AFFINE, (inv[0,0],inv[0,1],delta[0],inv[1,0],inv[1,1],delta[1]), resample=Image.Resampling.BICUBIC)
        self.image.alpha_composite(tex)

    def print_text(self, x,y, text, size, color, bold=False):
        family = 'Arial Bold.ttf' if bold else 'Arial.ttf'
        mac_font = Path('/System/Library/Fonts/Supplemental') / family
        fallback = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
        font = ImageFont.truetype(str(mac_font) if mac_font.is_file() else fallback, size*self.mult)
        self.draw.text((x*self.mult,y*self.mult),text,font=font,fill=color,anchor='la')

    def export(self):
        return self.image.convert('RGB').resize((self.width,self.height),Image.Resampling.LANCZOS)


processor_step = args.processor_step
if processor_step is None:
    processor_step = out / 'processor.step'
    processor_board = args.repo / 'hardware/eurorack/processor/t3k-euro-processor.kicad_pcb'
    subprocess.run([
        'kicad-cli', 'pcb', 'export', 'step', '--user-origin', '100x30mm',
        '--subst-models', '--no-dnp', '--force', '-o', str(processor_step), str(processor_board),
    ], check=True)
processor_model = cq.importers.importStep(str(processor_step)).val()
views=[]
variants = (
    (mono, '6hp-mono', source / 'mono/6hp-mono.svg', 'T3K  /  6 HP MONO', 'mono-v1'),
    (base, '8hp-compact', source / '8hp-compact.svg', 'ST3K  /  8 HP STEREO', 'stereo-v1'),
)
for model, layout_id, svg, title, basename in variants:
    layout=next(s for s in model['layouts'] if s['id']==layout_id)
    inventory = {p['id']:p for p in base['inventory']}
    placements = [{**inventory[p['id']],**p} for p in layout['placements'] if not p.get('optional')]
    width=layout['hp']*base['panel']['hp_pitch_mm']-base['panel']['width_clearance_mm']
    face, hardware=face_and_hardware(placements,width)
    view=View()
    view.mesh(processor(width))
    io = io_concept(placements,width)
    view.mesh(io[:1])
    view.mesh(io[1:])
    view.mesh(face)
    view.decal(art_from_svg(svg,layout_id,width),width,-.02)
    view.mesh(hardware)
    view.decal(art_from_svg(svg,layout_id,width,True),width,.34)
    view.print_text(37,23,title,23,(27,42,51),True)
    view.print_text(40,54,'Early placement mockup · spacing exaggerated',13,(82,104,115))
    view.print_text(43,779,'ART PANEL',12,(48,72,84),True)
    view.print_text(253,779,'I/O ENVELOPE',12,(48,72,84),True)
    view.print_text(462,779,'SHARED PROCESSOR',12,(48,72,84),True)
    image=view.export()
    image.save(out / f'{basename}-early-3d.png', optimize=True)
    views.append(image)

combo=Image.new('RGB',(views[0].width*2+24,views[0].height),BG)
combo.paste(views[0],(0,0))
combo.paste(views[1],(views[0].width+24,0))
line=ImageDraw.Draw(combo)
line.line((views[0].width+12,23,views[0].width+12,788),fill=(190,204,211),width=1)
combo.save(out/'t3k-mono-st3k-stereo-early-3d.png',optimize=True)
