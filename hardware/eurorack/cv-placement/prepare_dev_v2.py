#!/usr/bin/env python3
"""Add provisional front-side CV controls to a copy of the Dev v2 PCB."""

from argparse import ArgumentParser
from math import hypot
from pathlib import Path
import json

import pcbnew as k


CONTROLS = {
    'pot': ('T3K_Dev_Controls', 'Potentiometer_Alpha_RD901F-40-15F-B10K', (7.62,2.54)),
    'jack': ('T3K_Dev_Controls', 'Jack_Qingpu_WQP518MA_Normalled', (0,0)),
    'display': ('T3K_Dev_Controls', 'Houkem_2521_CA', (0,0)),
    'led': ('LED_THT', 'LED_D3.0mm', (1.27,0)),
}
PROCESSOR = (100,30,128,143)
CONTROLS_PLAN = (
    ('DS_CV1','PRESET display','display', (46, 77), (18,7)),
    ('D_CV1','FX.L LED','led', (39, 35), (6,6)),
    ('D_CV2','FX.R LED','led', (143, 35), (6,6)),
    ('J_CV7','SEL.CV','jack', (45, 127), (8,8)),
    ('RV_CV1','GAIN','pot', (177, 79), (6,6)),
    ('J_CV1','GAIN.CV','jack', (193, 79), (6,6)),
    ('RV_CV2','THRSH','pot', (177, 98), (6,6)),
    ('J_CV2','THRSH.CV','jack', (193, 98), (6,6)),
    ('RV_CV3','VOL','pot', (177, 117), (6,6)),
    ('J_CV3','VOL.CV','jack', (193, 117), (6,6)),
    ('RV_CV4','LOW','pot', (77, 116), (6,6)),
    ('J_CV4','LOW.CV','jack', (93, 116), (6,6)),
    ('RV_CV5','MID','pot', (80, 133), (6,6)),
    ('J_CV5','MID.CV','jack', (94.4, 133), (6,6)),
    ('RV_CV6','HIGH','pot', (77, 151), (6,6)),
    ('J_CV6','HIGH.CV','jack', (93, 151), (6,6)),
)


def point(x, y):
    return k.VECTOR2I(k.FromMM(x), k.FromMM(y))


def bbox(box):
    return tuple(k.ToMM(v) for v in (box.GetX(),box.GetY(),box.GetRight(),box.GetBottom()))


def courtyard(item, side):
    item.BuildCourtyardCaches()
    outline = item.GetCourtyard(side)
    return bbox(outline.BBox()) if outline.OutlineCount() else bbox(item.GetBoundingBox(False,False))


def pads(item):
    return [bbox(pad.GetBoundingBox()) for pad in item.Pads()
            if pad.GetAttribute() in (k.PAD_ATTRIB_PTH, k.PAD_ATTRIB_NPTH)]


def overlaps(left, right, clearance):
    x0,y0,x1,y1 = left
    a0,b0,a1,b1 = right
    return x0 < a1+clearance and x1 > a0-clearance and y0 < b1+clearance and y1 > b0-clearance


def inside(shape, board):
    x0,y0,x1,y1 = shape
    a0,b0,a1,b1 = board
    return a0+.5 <= x0 and b0+.5 <= y0 and a1-.5 >= x1 and b1-.5 >= y1


def translate(shape, x, y):
    return (shape[0]+x,shape[1]+y,shape[2]+x,shape[3]+y)


def transformed(local, angle):
    x,y = local
    return {0:(x,y), 90:(y,-x), 180:(-x,-y),270:(-y,x)}[angle]


def candidate_sites(goal, spread, kind):
    x,y=goal
    sx,sy=spread
    rotations=(0,180,90,270) if kind in ('jack','pot') else (0,180)
    for dx in range(-2*sx,2*sx+1):
        for dy in range(-2*sy,2*sy+1):
            for index, angle in enumerate(rotations):
                yield (hypot(dx/2,dy/2)+index/100,(x+dx/2,y+dy/2),angle)


def screen(item, center, local, angle, fixed_body, fixed_back, bounds):
    x,y=center
    ax,ay=transformed(local, angle)
    px,py=x-ax,y-ay
    item.SetOrientationDegrees(angle)
    item.SetPosition(point(px,py))
    body=courtyard(item,k.F_CrtYd)
    if not inside(body,bounds) or any(overlaps(body,other,.25) for other in fixed_body):
        return None
    tails=pads(item)
    if any(overlaps(pad,other,.35) for pad in tails for other in fixed_back):
        return None
    return body,tails,(px,py)


def geometry_model(source, controls, footprints):
    board = k.LoadBoard(str(source))
    bounds = bbox(board.GetBoardEdgesBoundingBox())
    origins = {item.GetReference():(item.GetPosition(),item.GetOrientationDegrees(),item.GetLayer())
               for item in board.GetFootprints()}
    fixed_front, fixed_back=[PROCESSOR],[PROCESSOR]
    for item in board.GetFootprints():
        if item.IsFlipped():
            fixed_front.extend(pads(item))
            fixed_back.append(courtyard(item, k.B_CrtYd))
        else:
            fixed_front.append(courtyard(item, k.F_CrtYd))

    rows=[]
    for ref,label,kind,goal,spread in CONTROLS_PLAN:
        lib, name, local = CONTROLS[kind]
        folder = controls if lib=='T3K_Dev_Controls' else footprints/(lib+'.pretty')
        item = k.FootprintLoad(str(folder), name)
        if item is None:
            raise ValueError(f'Could not load {folder}/{name}')
        item.SetFPID(k.LIB_ID(lib, name))
        item.SetReference(ref)
        item.SetValue(label)
        item.SetAttributes(item.GetAttributes() | k.FP_EXCLUDE_FROM_BOM | k.FP_EXCLUDE_FROM_POS_FILES)
        for _,center,angle in sorted(candidate_sites(goal,spread,kind)):
            fit=screen(item,center,local,angle,fixed_front,fixed_back,bounds)
            if fit:
                body,tails,pos=fit
                fixed_front.append(body)
                fixed_back.extend(tails)
                board.Add(item)
                rows.append({'ref':ref,'label':label,'center':center,
                             'origin':pos,'angle':angle,'courtyard':body})
                break
        else:
            print([(row["ref"],row["center"],row["courtyard"]) for row in rows])
            raise ValueError(f'{label} ({ref}) cannot find a position near {goal}')

    for item in board.GetFootprints():
        reference = item.GetReference()
        if reference in origins:
            assert (item.GetPosition(),item.GetOrientationDegrees(),item.GetLayer()) == origins[reference]
    return board,rows


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('base',type=Path)
    cli.add_argument('control_library',type=Path)
    cli.add_argument('output',type=Path)
    cli.add_argument('--footprint-libraries',type=Path,
                     default=Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints'))
    args=cli.parse_args()
    board,rows=geometry_model(args.base,args.control_library,args.footprint_libraries)
    if not k.SaveBoard(str(args.output),board):
        raise ValueError(f'Could not save board: {args.output}')
    args.output.with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
    for row in rows:
        print(row['ref'],row['label'],row['center'],row['angle'])


if __name__=='__main__':
    main()
