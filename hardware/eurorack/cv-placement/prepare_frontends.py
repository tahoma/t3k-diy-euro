"""Create isolated product I/O mechanical-placement trials, never changing source boards."""
from collections import Counter
from itertools import product
from math import ceil, floor, hypot
from pathlib import Path
import gc, json, subprocess, sys, xml.etree.ElementTree as ET
import pcbnew as k

gc.disable()

root, output = map(Path, sys.argv[1:3])
mode = sys.argv[3] if len(sys.argv) >= 4 else 'both'
output.mkdir(parents=True,exist_ok=True)
variant_suffix = sys.argv[4] if len(sys.argv) >= 5 else ''
vertical_trial = variant_suffix == '-vertical'

hardware = root / 'hardware/eurorack'
concept = root / 'hardware/panel/concept'
stock = Path(sys.argv[5]) if len(sys.argv) >= 6 else Path(
    '/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints')
reader = k.PCB_IO_KICAD_SEXPR()
local_libs = {
    'T3K_Dev_Controls': hardware/'dev-v1/T3K_Dev_Controls.pretty',
    'T3K_Dev_v2_Mate': hardware/'dev-v2/T3K_Dev_v2_Mate.pretty',
}
jacks = 'T3K_Dev_Controls:Jack_Qingpu_WQP518MA_'
led_fpid = 'LED_THT:LED_D3.0mm'
display_fpid = 'T3K_Dev_Controls:Houkem_2521_CA'
pot_fpid = 'T3K_Dev_Controls:Potentiometer_Alpha_RD901F-40-15F-B10K'
toggle_fpid = 'T3K_Dev_Controls:Toggle_E-Switch_100SP1T1B1M2REH'
encoder_fpid = 'T3K_Dev_Controls:Encoder_Same_Sky_ACZ11BR2E-20FD1-20CZ-0546'
faces = (k.F_Cu,k.B_Cu)
courtyards = {k.F_Cu:k.F_CrtYd, k.B_Cu:k.B_CrtYd}
xy_layouts = {
 'mono':('mono-layout.json','6hp-mono',98.91,30.18),
 'stereo':('layout.json','8hp-compact',93.83,40.34),
}
origin_y = 22.0
outline_y = (28.50,144.00)
mono_ref = hardware/'mono-v1-io/t3k-euro-mono-v1-io.kicad_pcb'
mono_template = k.LoadBoard(str(mono_ref))
processor = k.LoadBoard(str(hardware/'processor/t3k-euro-processor.kicad_pcb'))

def point(x,y):
    return k.VECTOR2I(k.FromMM(x),k.FromMM(y))

def xy(point):
    return (round(k.ToMM(point.x),6),round(k.ToMM(point.y),6))

def box_of_rect(rect):
    return tuple(k.ToMM(v) for v in (rect.GetX(),rect.GetY(),rect.GetRight(),rect.GetBottom()))

def joint_bounds(bounds):
    return min(v[0] for v in bounds),min(v[1] for v in bounds),max(v[2] for v in bounds),max(v[3] for v in bounds)

def pcb_outline(board, bounds):
    item = k.PCB_SHAPE(board)
    item.SetShape(k.SHAPE_T_RECT)
    item.SetLayer(k.Edge_Cuts)
    item.SetStart(point(bounds[0],bounds[1]))
    item.SetEnd(point(bounds[2],bounds[3]))
    item.SetWidth(k.FromMM(0.05))
    board.Add(item)

def mark(board,bounds,layer=k.Dwgs_User):
    item = k.PCB_SHAPE(board)
    item.SetShape(k.SHAPE_T_RECT)
    item.SetLayer(layer)
    item.SetStart(point(bounds[0],bounds[1]))
    item.SetEnd(point(bounds[2],bounds[3]))
    item.SetWidth(k.FromMM(0.12))
    board.Add(item)

def footprint(fpid):
    lib,name=fpid.split(':',1)
    fp=reader.FootprintLoad(str(local_libs.get(lib, stock/f'{lib}.pretty')),name)
    if not fp:raise ValueError(fpid)
    fp.FixUuids()
    fp.SetFPID(k.LIB_ID(lib,name))
    return fp

def box_on(fp, side):
    boxes=[box_of_rect(g.GetBoundingBox()) for g in fp.GraphicalItems() if g.GetLayer()==courtyards[side]]
    return joint_bounds(boxes) if boxes else box_of_rect(fp.GetBoundingBox(False,False))

def opposite_pads(fp):
    out=[]
    for pad in fp.Pads():
        if pad.GetDrillSize().x:
            x,y=xy(pad.GetPosition())
            w,h=xy(pad.GetDrillSize())
            r=max(w,h)/2+0.15
            out.append((x-r,y-r,x+r,y+r))
    return out

def shift(box,x,y):
    return tuple(v+(x if index%2==0 else y) for index,v in enumerate(box))

def extend(box, margin):
    x,y,xx,yy=box
    return x-margin,y-margin,xx+margin,yy+margin

def centered(x,y,w,h):
    return (x-w/2,y-h/2,x+w/2,y+h/2)

def overlap(a,b):
    x=max(0,min(a[2],b[2])-max(a[0],b[0]))
    y=max(0,min(a[3],b[3])-max(a[1],b[1]))
    return x,y,x*y

def marker_rel(t,sx,sy):
    return [t['x_mm']+sx,t['y_mm']+sy]

def layout(variant):
    filename, layout_id, ox, width = xy_layouts[variant]
    model=json.loads((concept/filename).read_text())
    profile=next(item for item in model['layouts'] if item['id']==layout_id)
    placements={item['id']:marker_rel(item,ox,origin_y) for item in profile['placements']}
    return placements, (ox+0.50,outline_y[0],ox+width-0.50,outline_y[1])

def decorate(fp, ref, val):
    fp.SetReference(ref); fp.SetValue(val)
    fp.Reference().SetVisible(False); fp.Value().SetVisible(False)

def place_proxy(board, ref, val, fpid, center, angle=0, center_pads=False):
    fp=footprint(fpid)
    decorate(fp,ref,val)
    fp.SetAttributes(fp.GetAttributes() | k.FP_EXCLUDE_FROM_POS_FILES | k.FP_EXCLUDE_FROM_BOM)
    fp.SetLocked(True)
    fp.SetOrientationDegrees(angle)
    if center_pads:
        points=[xy(p.GetPosition()) for p in fp.Pads()]
        cx=sum(p[0] for p in points)/len(points); cy=sum(p[1] for p in points)/len(points)
    else:
        cx=cy=0
    fp.SetPosition(point(center[0]-cx,center[1]-cy))
    board.Add(fp)
    return fp

def reserves(board, placements, variant):
    dx,dy=placements['display']
    ux,uy=placements['usb']
    reserves = {
      'display_socket_body_reserve': (k.F_Cu,centered(dx,dy,20.23,10.0)),
      'display_tail_rear_reserve': (k.B_Cu,centered(dx,dy,19.8,9.6)),
      'PROG_body_reserve_front': (k.F_Cu,centered(ux,uy,8.0,14.0)),
      'PROG_body_reserve_rear': (k.B_Cu,centered(ux,uy,8.0,14.0)),
    }
    if variant=='stereo':
        mark(board,centered(dx,dy,16,8.5))
        mark(board,centered(ux,uy,4,9.0))
    for name,(side,bounds) in reserves.items():
        mark(board,bounds,k.User_1 if side==k.F_Cu else k.User_2)
    return reserves

def mating(board):
    out={}
    for name in ('J1','J2'):
        actual=board.FindFootprintByReference(name)
        target=processor.FindFootprintByReference(name)
        a={p.GetNumber():xy(p.GetPosition()) for p in actual.Pads()}
        b={p.GetNumber():xy(p.GetPosition()) for p in target.Pads()}
        mismatches=[p for p in sorted(a) if p not in b or hypot(a[p][0]-b[p][0],a[p][1]-b[p][1])>0.001]
        assert not mismatches,(name,mismatches)
        out[name]={'pads':len(a),'anchor_mm':xy(actual.GetPosition()),'rotation_deg':actual.GetOrientationDegrees()}
    return out

def summary(board, variant, bounds, placements, reserve, netlist_count, missing):
    file_stem = f'{variant}{variant_suffix}-base'
    out = output/f'{file_stem}.json'
    footprints=list(board.GetFootprints())
    side_courtyards={f.GetReference():(f.GetLayer(),box_on(f,f.GetLayer())) for f in footprints}
    res_conflicts={name:[
      {'reference':ref,'overlap_mm':list(overlap(rect,box)[:2])}
      for ref,(actual_side,box) in side_courtyards.items()
      if side==actual_side and overlap(rect,box)[2]>1e-5 and ref!='DS_MECH'
    ] for name,(side,rect) in reserve.items()}
    linked=[f.GetReference() for f in footprints if str(f.GetPath().AsString()) not in ('','/')]
    report={
      'variant': variant,'scope':'Placement experiment only. No routing, procurement or release implications.',
      'outline_mm':list(bounds),'panel_centers_mm':placements,'mating':mating(board),
      'inside_linked_reference_count': len(linked)-len(missing),
      'linked_reference_count':len(linked),'expected_schematic_sites':netlist_count,
      'unplaced_schematic_references':missing,
      'footprints':[{ 'reference':f.GetReference(),'value':f.GetValue(),'placement_mm':xy(f.GetPosition()),
         'side':board.GetLayerName(f.GetLayer()),'in_outline':f.GetReference() not in missing,
         'courtyard_mm':list(side_courtyards[f.GetReference()][1]),
         'opposite_tail_bounds_mm':opposite_pads(f),'mechanical_only':f.GetReference() not in linked}
        for f in sorted(footprints,key=lambda p:p.GetReference())],
      'extra_reserves':{name:{'side':board.GetLayerName(side),'xy_bounds_mm':list(bbox)}
                        for name,(side,bbox) in reserve.items()},
      'nominal_reserve_courtyard_overlaps':res_conflicts,
    }
    out.write_text(json.dumps(report,indent=2)+'\n')
    k.SaveBoard(str(output/f'{file_stem}.kicad_pcb'),board)
    print(file_stem, 'in-outline linked',len(linked)-len(missing),'of',netlist_count,
          'total incl tray',len(footprints),'unplaced',missing,'reservations',res_conflicts)

def build_mono():
    variant='mono'
    placements,bounds=layout(variant)
    board=k.LoadBoard(str(mono_ref))
    if variant_suffix == '-smt':
        board.FindFootprintByReference('R41').SetValue('2.7 kΩ (panel ID 0x3 trial)')
    reserve=reserves(board,placements,variant)
    place_proxy(board,'FX_L_MECH','FX L mechanical envelope',led_fpid,placements['led_l'],0,True)
    place_proxy(board,'DS_MECH','Houkem body and drill envelope',display_fpid,placements['display'])
    summary(board,variant,bounds,placements,reserve,32,[])

class Occupancy:
    """Rasterized placement screen with independent front/back occupancies (not DRC)."""
    unit=0.25
    def __init__(self,bounds):
        self.outline=bounds
        self.width=ceil((bounds[2]-bounds[0])/self.unit)
        self.height=ceil((bounds[3]-bounds[1])/self.unit)
        self.occ={side:[0]*self.height for side in faces}
    def indices(self,box):
        x,y,xx,yy=box
        ox,oy,_,_=self.outline
        return (floor((x-ox)/self.unit+1e-8),floor((y-oy)/self.unit+1e-8),ceil((xx-ox)/self.unit-1e-8),ceil((yy-oy)/self.unit-1e-8))
    def valid(self,side,box,outside_allowed=False):
        x,y,xx,yy=self.indices(box)
        if not outside_allowed and (x<1 or y<1 or xx>self.width-1 or yy>self.height-1):return False
        x=max(0,x); xx=min(self.width,xx);y=max(0,y); yy=min(self.height,yy)
        if xx <= x or yy <= y:return outside_allowed
        bits=((1<<(xx-x))-1)<<x
        return not any(row & bits for row in self.occ[side][y:yy])
    def add(self,side,box):
        x,y,xx,yy=self.indices(box)
        x=max(0,x); xx=min(self.width,xx);y=max(0,y); yy=min(self.height,yy)
        if xx<=x or yy<=y:return
        bits=((1<<(xx-x))-1)<<x
        for i in range(y,yy):self.occ[side][i] |= bits
    def include(self,fp):
        side=fp.GetLayer()
        self.add(side,box_on(fp,side))
        for rect in opposite_pads(fp):self.add(other_face(side),rect)

def other_face(side):
    return k.B_Cu if side==k.F_Cu else k.F_Cu

def build_stereo():
    variant='stereo'
    placements,bounds=layout(variant)
    board=k.LoadBoard(str(hardware/'stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pcb'))
    pcb_outline(board,bounds)
    reserve=reserves(board,placements,variant)
    source=hardware/'stereo-v1-io/t3k-euro-stereo-v1-io.kicad_sch'
    netlist=output/f'stereo{variant_suffix}.xml'
    subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','--output',
                    str(netlist),str(source)],check=True,capture_output=True)
    stereo=ET.parse(netlist).getroot()
    components={c.get('ref'):c for c in stereo.findall('./components/comp')}
    assert len(components)==76,len(components)
    if variant_suffix == '-smt':
        components['R42'].find('value').text = '3.9 kΩ (panel ID 0x4 trial)'
    nets={}
    for n in stereo.findall('./nets/net'):
        info=k.NETINFO_ITEM(board,n.get('name'))
        board.Add(info)
        for p in n.findall('node'):
            nets[(p.get('ref'),p.get('pin'))]=(info,p.get('pintype',''),p.get('pinfunction',''))
    def prepare(ref,fp, assign=True):
        comp=components[ref]
        decorate(fp,ref,comp.findtext('value'))
        fp.SetSheetname(comp.find("property[@name='Sheetname']").get('value'))
        fp.SetSheetfile(comp.find("property[@name='Sheetfile']").get('value'))
        fp.SetPath(k.KIID_PATH(comp.find('sheetpath').get('tstamps')+comp.findtext('tstamps').split(' ')[0]))
        fp.SetDNP(comp.find("property[@name='dnp']") is not None)
        if assign:
            for p in fp.Pads():
                n=nets.get((ref,p.GetNumber()))
                if n:
                    p.SetNet(n[0]);p.SetPinType(n[1]);p.SetPinFunction(n[2])

    fixed={
        'J201':('audio_in_l',jacks+'TS',180.0),
        'J202':('audio_out_l',jacks+'TS',180.0),
        'J211':('audio_in_r',jacks+'Normalled',180.0),
        'J212':('audio_out_r',jacks+'TS',180.0),
        'J21':('gate_l',jacks+'Normalled',0.0),
        'J27':('gate_r',jacks+'Normalled',0.0),
        'SW1':('toggle_l',toggle_fpid,90.0),
        'SW2':('toggle_r',toggle_fpid,90.0),
        'SW31':('pot_preset',encoder_fpid,90.0),
    }
    for ref in ('J1','J2'):
        fp=k.FOOTPRINT(mono_template.FindFootprintByReference(ref))
        fp.FixUuids()
        # Mono and Stereo have a shared board datum and the same mating-row transform.
        for p in fp.Pads(): p.SetNetCode(0)
        prepare(ref,fp)
        fp.SetLocked(True)
        board.Add(fp)
    for ref,(key,fpid,angle) in fixed.items():
        fp=footprint(fpid)
        prepare(ref,fp)
        fp.SetOrientationDegrees(angle)
        fp.SetPosition(point(*placements[key]))
        fp.SetLocked(True)
        board.Add(fp)
    for i,key in enumerate(('pot_drive','pot_noise_gate','pot_level','pot_bass','pot_mid','pot_treble'),1):
        place_proxy(board,f'RV_M{i}',key+' mechanical position',pot_fpid,placements[key],-90)
    for i,key in enumerate(('cv_drive','cv_noise_gate','cv_level','cv_bass','cv_mid','cv_treble','cv_preset'),1):
        angle = 0 if key=='cv_preset' else (0 if i<=3 else 180)
        place_proxy(board,f'J_M{i}',key+' mechanical position',jacks+'Normalled',placements[key],angle)
    for key in ('led_l','led_r'):
        place_proxy(board,'FX_'+key[-1].upper()+'_MECH',key+' mechanical position',led_fpid,placements[key],0,True)
    place_proxy(board,'DS_MECH','Houkem body and drill envelope',display_fpid,placements['display'])
    occupancy=Occupancy(bounds)
    for f in board.GetFootprints():occupancy.include(f)
    for _,(side,rect) in reserve.items():occupancy.add(side,rect)

    remaining = sorted(set(components)-set(fixed)-{'J1','J2'})
    def targets(ref):
        path=components[ref].find('sheetpath').get('names')
        if 'Left bypass' in path: return ((103.0,99.0),)
        if 'Right bypass' in path:return ((123.0,97.0),)
        if 'Right audio' in path:return ((122.0,110.0),)
        if 'Panel ID' in path:return ((119.0,120.0),)
        return ((119.0,34.0),)
    point_grid=[(bounds[0]+x*0.5,bounds[1]+y*0.5)
                for x,y in product(range(2,78),range(2,231))]
    sorted_xy={}
    for ref in remaining:
        group=targets(ref)[0]
        if group not in sorted_xy:
            gx,gy=group
            sorted_xy[group]=sorted(point_grid,key=lambda q:(q[0]-gx)**2+(q[1]-gy)**2)
    def weights(ref):
        v=components[ref].findtext('footprint')
        return {'Package_DIP':0,'Package_SO':0,'Diode_THT':1,'Resistor_THT':2,'Capacitor_THT':3,
                'Package_TO_SOT_THT':4,'TestPoint':5}.get(v.split(':',1)[0],6),ref
    unplaced=[]
    orient=next(iter((getattr(k,'FLIP_DIRECTION_LEFT_RIGHT',None),)),None)
    if orient is None:
        orient=k.FLIP_DIRECTION.LEFT_RIGHT
    template_board=k.BOARD()
    package_options={}
    for ref in sorted(remaining,key=weights):
        comp=components[ref]
        fpid=comp.findtext('footprint')
        assert fpid is not None,ref
        if vertical_trial and fpid.startswith('Resistor_THT:R_Axial_DIN0207') and 'Horizontal' in fpid:
            fpid='Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P2.54mm_Vertical'

        sides=(k.B_Cu,) if fpid.startswith('Package_SO:') else (k.B_Cu,k.F_Cu)
        if fpid not in package_options:
            choices=[]
            for side,angle in product(sides,(0,90,180,270)):
                trial=footprint(fpid)
                trial.SetPosition(point(0,0))
                template_board.Add(trial)
                if side==k.B_Cu:
                    trial.Flip(point(0,0),orient)
                trial.SetOrientationDegrees(angle)
                shape=extend(box_on(trial,side),0.05)
                pads=opposite_pads(trial)
                choices.append((trial,side,shape,pads))
            package_options[fpid]=choices
        choices=package_options[fpid]
        location=None
        ox,oy=targets(ref)[0]
        for x,y in sorted_xy[(ox,oy)]:
            for fp,side,shape,pads in choices:
                if not occupancy.valid(side,shift(shape,x,y)):continue
                other=other_face(side)
                if not all(occupancy.valid(other,shift(p,x,y),True) for p in pads):continue
                score=(x-ox)**2+(y-oy)**2+(0 if side==k.B_Cu else 9.)
                if location is None or score<location[0]:
                    location=(score,fp,x,y)
                break
            if location and (x-ox)**2+(y-oy)**2>location[0]+9.0:break
        if not location:
            unplaced.append(ref)
            continue
        _,trial,x,y=location
        fp=k.FOOTPRINT(trial)
        fp.FixUuids()
        fp.SetPosition(point(x,y))
        prepare(ref,fp)
        board.Add(fp)
        occupancy.include(fp)
    if unplaced:
        tray_x = bounds[2]+9.0
        tray_y = bounds[1]+10.0
        tray_columns = 4
        rows = ceil(len(unplaced)/tray_columns)
        mark(board,(tray_x-3,tray_y-6,tray_x+tray_columns*15-1,tray_y+rows*12-2))
        caption=k.PCB_TEXT(board)
        caption.SetText('UNPLACED SCHEMATIC REFERENCES — outside outline')
        caption.SetTextSize(point(1.5,1.5))
        caption.SetTextThickness(k.FromMM(0.15))
        caption.SetLayer(k.Dwgs_User)
        caption.SetPosition(point(tray_x+25,tray_y-9))
        board.Add(caption)
        for i,ref in enumerate(unplaced):
            fpid=components[ref].findtext('footprint')
            fp=footprint(fpid)
            prepare(ref,fp)
            fp.SetPosition(point(tray_x+(i%tray_columns)*15,tray_y+(i//tray_columns)*12))
            fp.Reference().SetVisible(True)
            fp.Reference().SetLayer(k.Dwgs_User)
            board.Add(fp)
    summary(board,variant,bounds,placements,reserve,76,unplaced)

if mode in ('mono','both'):build_mono()
if mode in ('stereo','both'):build_stereo()
