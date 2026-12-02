from math import ceil, floor, prod
import json
from argparse import ArgumentParser
from pathlib import Path


parser = ArgumentParser(description='Measure Processor courtyard masks and historical CV area.')
parser.add_argument('census', type=Path)
args = parser.parse_args()
data = json.loads(args.census.read_text())
width, height = 270, 1120
x0, y0 = 100.5, 30.5
resolution = 0.1
reserves = {
    'F': [(120.1,35,128.,49.5)],
    'B': [(120.1,35,128.,49.5), (100.5,62.5,121.5,118.0), (121.5,62.0,127.5,70.0)],
}
dimensions = data['dimensions']
dimensions['relay'] = [10.7, 10.7]
dimensions['SEL relay'] = [10.7, 5.4]


def mark(rows, box, margin=0):
    x, y, X, Y = box
    left = max(0, floor((x-margin-x0)/resolution))
    right = min(width, ceil((X+margin-x0)/resolution))
    low = max(0, floor((y-margin-y0)/resolution))
    high = min(height, ceil((Y+margin-y0)/resolution))
    if right > left and high > low:
        solid = b'\x01' * (right-left)
        for row in rows[low:high]:
            row[left:right] = solid


def occupancy(face, replace=('U20',)):
    rows = [bytearray(width) for _ in range(height)]
    for box in reserves[face]:
        mark(rows, box)
    for ref, footprint in data['boards']['Processor'].items():
        box, part_face = footprint['box'], footprint['face']
        if box and part_face == face:
            if ref in replace:
                value = 'SOIC8'
                if ref.startswith('R'):
                    value = 'R0603'
                if ref.startswith('C'):
                    value = 'C0805'
                w, h = dimensions[value]
                x, y, X, Y = box
                if (X-x > Y-y) != (w>h):
                    w,h = h,w
                cx, cy = (x+X)/2, (y+Y)/2
                box = (cx-w/2, cy-h/2, cx+w/2, cy+h/2)
            mark(rows, box)
        elif part_face != face and ref not in replace:
            for pad in footprint['pads']:
                mark(rows, pad, 0.15)
    return rows


def pack(rows, symbol):
    w, h = dimensions[symbol]
    shapes = {(ceil(w/resolution),ceil(h/resolution)), (ceil(h/resolution),ceil(w/resolution))}
    empty = bytes(width)
    places = []
    packed = [row[:] for row in rows]
    for y in range(0,height,5):
        for x in range(0,width,5):
            for X,Y in sorted(shapes):
                if x+X > width or y+Y > height:
                    continue
                if all(row[x:x+X] == empty[:X] for row in rows[y:y+Y]):
                    places.append((x,y,X,Y))
    used = []
    for x,y,X,Y in places:
        if all(row[x:x+X] == empty[:X] for row in packed[y:y+Y]):
            for row in packed[y:y+Y]:
                row[x:x+X] = b'\x01'*X
            used.append((x,y,X,Y))
    return len(places), len(used)


def report(refs):
    for face in ('F','B'):
        rows=occupancy(face, refs)
        free = sum(row.count(0) for row in rows) * resolution**2
        print(face, round(free, 2), {symbol:pack(rows,symbol) for symbol in ('DIP8','SOIC8','relay')})


print('Baseline')
report(())
print('Captured SOIC-only Processor screen')
report(('U20',))
front_passives = tuple(ref for ref, part in data['boards']['Processor'].items() if part['face']=='F' and (
    part['library']=='Resistor_THT' or part['library']=='Capacitor_THT' and 'C_Disc' in part['footprint']
))
print('Additional',len(front_passives),'eligible front passives conversion, optimistic with no part approval')
report(('U20',*front_passives))

historic = data['historical']
for title, r, c, a in (
    ('Historical full-sized passives / mixed ICs',None,None,None),
    ('1206 R only', 'R1206', None,None),
    ('0603 R only', 'R0603', None,None),
    ('0805 R/C', 'R0805','C0805',None),
    ('0603 R / 0805 C', 'R0603','C0805',None),
    ('0603 R / 0805 C / SOIC duals','R0603','C0805','SOIC8'),
):
    area=0
    for name,count,footprint_dims in historic:
        footprint_area=prod(footprint_dims)
        category=name.split(':')[1][0]
        if category=='R':
            footprint_area = prod(dimensions[r]) if r else 9.81*3.09
        elif category=='C' and c:
            footprint_area=prod(dimensions[c])
        elif name.startswith('Package_DIP') and a:
            footprint_area=prod(dimensions[a])
        area+=count*footprint_area
    print(title, round(area,2))

for title, n in (
    ('six unresolved PhotoMOS cells only', {'R0603':84,'C0805':6,'SOIC8':6,'relay':6,'SOT23':7}),
    ('additional six wiper buffers', {'SOIC8':3}),
    ('SEL.CV known active/isolation floor', {'SOIC8':2,'SEL relay':1,'SOT23':2}),
):
    print(title, round(sum(count*prod(dimensions[key]) for key,count in n.items()),2))
