#!/usr/bin/env python3
"""Screen the provisional I/O-mounted ADT-Link UT2D-UT4D clip and rigid ends."""

import argparse
from functools import lru_cache
import json
from pathlib import Path

import cadquery as cq

from usb_j1_stack_study import FACE_BACK, IO_BACK, IO_FRONT, box, centered, panel_geometry
from usb_seed_route_study import PORT_Y, PORT_Z, seat_parts


VARIANTS = (
    ("mono-layout.json", "6hp-mono", "t3k-mono"),
    ("layout.json", "8hp-compact", "st3k-stereo"),
)
ORIGIN = (0, 0, 0)
DEPTH_LIMIT = 39.8
PROG_OPENING = (4.0, 9.55)
FRONT_SEAT = 4.25
BACK_SEAT = 23.55
MATING_DEPTH = 4.55
EPSILON = 1e-6


def export_assembly(path, groups):
    assembly = cq.Assembly(name=path.stem)
    for color, solids in groups:
        for name, part in solids.items():
            assembly.add(part, name=name.replace(" ", "_"), color=cq.Color(*color))
    assembly.export(str(path))


@lru_cache(maxsize=256)
def shape_bounds(part):
    return part.BoundingBox()


def solid_bounds(part):
    bounds = shape_bounds(part)
    return [round(getattr(bounds, axis + end), 4)
            for axis in 'xyz' for end in ('min', 'max')]


def clearance(part, other):
    a, b = shape_bounds(part), shape_bounds(other)
    offsets = [max(0, getattr(a, axis + 'min') - getattr(b, axis + 'max'),
                   getattr(b, axis + 'min') - getattr(a, axis + 'max')) for axis in 'xyz']
    if any(offset > EPSILON for offset in offsets):
        return {'bbox_separation_mm': round(sum(offset ** 2 for offset in offsets) ** 0.5, 4),
                'intersection_mm3': 0}
    intersection = part.intersect(other).Volume()
    gap = part.distance(other) if intersection <= EPSILON else 0
    return {'gap_mm': round(gap, 4), 'intersection_mm3': round(intersection, 6)}


def by_obstacle(part, obstacles):
    return {name: clearance(part, shape) for name, shape in obstacles.items()}


def require_clear(name, clearances):
    failures = {other: row['intersection_mm3'] for other, row in clearances.items()
                if row['intersection_mm3'] > EPSILON}
    if failures:
        raise ValueError(f'{name} overlaps modeled obstacles: {failures}')


def parts_within_y(shapes_and_bounds, start, end):
    limit = box(-20, 20, start, end, -20, 20)
    sections = []
    for shape, extent in shapes_and_bounds:
        if extent.ymax <= start + EPSILON or extent.ymin >= end - EPSILON:
            continue
        if extent.ymin >= start - EPSILON and extent.ymax <= end + EPSILON:
            sections.append(shape)
        else:
            sections.extend(shape.intersect(limit).Solids())
    return cq.Compound.makeCompound(sections)


def cable_ends(cable):
    """Keep both rigid zones separate from the free ribbon in the supplier STEP."""
    shapes = cable.Solids()
    bounds = [shape_bounds(shape) for shape in shapes]
    female = max((b for b in bounds if b.ymax > 35), key=lambda b: b.xlen)
    male = max((b for b in bounds if b.zmax > 8), key=lambda b: b.xlen)
    front_sleeve = next(shape for shape, extent in zip(shapes, bounds)
                        if 12.30 < extent.ymin < 12.31 and 31.30 < extent.ymax < 31.31)
    other_shapes = [(shape, extent) for shape, extent in zip(shapes, bounds) if shape is not front_sleeve]
    # Clip at the vendor model's terminal lands. No supplied cable bend is reused.
    front = parts_within_y(other_shapes, 12.304, 36)
    seed = parts_within_y(other_shapes, -35, -21.75)
    # An open heat-shrink shell in the supplier STEP is not returned by Solids(),
    # and its Boolean intersection has no volume. Retain its separate solid budget.
    solid_shells = [shell for shape in shapes for shell in shape.Shells()]
    open_shell, = (shell for shell in cable.Shells()
                   if not any(shell.wrapped.IsSame(other.wrapped) for other in solid_shells))
    tail_cover = shape_bounds(open_shell)
    cover_budget = box(tail_cover.xmin, tail_cover.xmax, tail_cover.ymin,
                       tail_cover.ymax, tail_cover.zmin, tail_cover.zmax)
    return front, female, front_sleeve, seed, male, cover_budget


def front_end(front, mouth, x, y):
    return front.rotate(ORIGIN, (1, 0, 0), -90).rotate(ORIGIN, (0, 0, 1), 90).translate(
        (x + (mouth.zmin + mouth.zmax) / 2,
         y - (mouth.xmin + mouth.xmax) / 2, mouth.ymax))


def seed_end(seed, plug, x):
    return seed.rotate(ORIGIN, (1, 0, 0), -90).translate(
        (x - (plug.xmin + plug.xmax) / 2, PORT_Y - (plug.zmax - MATING_DEPTH),
         PORT_Z + (plug.ymin + plug.ymax) / 2))


def cylinder(radius, start, axis, length):
    return cq.Solid.makeCylinder(radius, length, cq.Vector(*start), cq.Vector(*axis))


def seed_tool_envelope(seed_x):
    """Reserve a rear-side approach for small parallel jaws, separate from rack depth."""
    return cq.Compound.makeCompound([
        box(a, b, PORT_Y - 16.1, PORT_Y - 1.3, PORT_Z - 1.35, PORT_Z + 15)
        for a, b in ((seed_x - 8, seed_x - 4.83), (seed_x + 4.77, seed_x + 8))
    ])


def io_mounted_clip(x, y, io):
    """Prototype split cradle and positive axial capture with a shared fastener."""
    # Shell opening is smaller than the front shoulder on the supplied head.
    # The split fits around the stock cable. It does not pass the plug through a closed hole.
    outer = box(x + 1.98, x + 3.76, y - 5.91, y + 5.18, 1.8, BACK_SEAT + 1.2)
    heel = box(x + 1.98, x + 3.76, y + 4.95, y + 5.69, 7.6, 11.5)
    guide = box(x - 2.33, x + 3.76, y - 5.91, y - 5.29, 1.8, 10.8)
    foot = box(x - 0.48, x + 3.76, y + 5.47, y + 14.37, 8.3, IO_FRONT)
    # Leave space for the exposed cable to turn away immediately after the rear saddle.
    # Throat is offset in X toward the actual ribbon plane in the female head.
    ribbon_throat = box(x - 1.70, x + 0.20, y - 4.65, y + 4.65,
                        BACK_SEAT - 0.1, BACK_SEAT + 1.3)
    rear = box(x - 2.05, x + 3.76, y - 5.42, y + 5.13, BACK_SEAT, BACK_SEAT + 1.2).cut(ribbon_throat)
    face_stop = box(x + 1.69, x + 3.76, y - 4.72, y + 4.72, 1.8, FRONT_SEAT)
    base = outer.fuse(heel, guide, foot, rear, face_stop)

    # The inboard keeper stays in front of the I/O board so it can be lifted out
    # of the separated clip. The upper tongue meets the base's thin top guide.
    keeper_face = box(x - 3.39, x - 1.69, y - 4.72, y + 4.72, 1.8, FRONT_SEAT)
    keeper_wall = box(x - 3.39, x - 2.01, y - 5.26, y + 6.13, FRONT_SEAT - 0.60, 10.35)
    keeper_hook = box(x - 3.39, x - 1.97, y - 5.67, y - 5.15, 3.0, 9.6)
    keeper_ear = box(x - 3.39, x + 3.20, y + 5.69, y + 7.32, 5.1, 8.30)
    keeper_tongue = box(x - 1.75, x + 3.20, y + 7.20, y + 10.60, 6.2, 8.30)
    hook_slot = box(x - 3.45, x - 1.92, y - 5.72, y - 5.26, 2.95, 9.65)
    keeper = keeper_face.fuse(keeper_wall, keeper_hook, keeper_ear, keeper_tongue)
    # The proximal board screw secures both clip pieces. No side hardware
    # protrudes from the module, and the inboard keeper clears Stereo SELECT.
    base = base.cut(hook_slot)

    # Two top-hat screw envelopes let the unpopulated I/O board carry insertion load.
    # The hardware is installed while the processor is separated. Drill geometry is provisional.
    screw_centers = [(x + 1.67, y + offset) for offset in (8.80, 12.90)]
    screws, drills = [], []
    for cx, cy in screw_centers:
        drill = cylinder(1.10, (cx, cy, 6.0), (0, 0, 1), IO_BACK - 5.90)
        drills.append(drill)
        base = base.cut(drill)
        keeper = keeper.cut(drill)
        head = cylinder(2.00, (cx, cy, IO_BACK), (0, 0, 1), 1.60)
        screws.append(head)
    return (base, keeper, cq.Compound.makeCompound(screws), io.cut(*drills),
            screw_centers, ribbon_throat, face_stop.fuse(keeper_face), rear)


def check_variant(filename, layout, name, seed, ends, output, save_step=False):
    width, panel = panel_geometry(filename, layout)
    usb, display, selector = (panel[key] for key in ('usb', 'display', 'pot_preset'))
    x, y = usb['x_mm'], usb['y_mm']
    sx, _, obstacles, *_ = seat_parts(width, usb, display, selector, seed)
    opening = centered(x, y, *PROG_OPENING, -0.1, FACE_BACK + 0.1)
    obstacles['faceplate'] = obstacles['faceplate'].cut(opening)
    obstacles['SELECT pins'] = centered(selector['x_mm'], selector['y_mm'], 13, 14, IO_BACK, 15.60)
    front, female, front_sleeve, plug, male, tail_cover = ends
    female_part = front_end(front, female, x, y)
    female_cover = front_end(front_sleeve, female, x, y)
    male_part = seed_end(plug, male, sx)
    male_cover = seed_end(tail_cover, male, sx)
    (base, keeper, screws, obstacles['I/O PCB'], screw_centers, throat,
     forward_stop, rear_stop) = io_mounted_clip(x, y, obstacles['I/O PCB'])
    clip = cq.Compound.makeCompound([base, keeper, screws])
    rigid = {'front receptacle': female_part, 'front sleeve': female_cover,
             'clip base': base, 'clip keeper': keeper, 'screw heads': screws}
    results = {'bounds_mm': {label: solid_bounds(part) for label, part in rigid.items()},
               'mount_holes_xy_mm': screw_centers, 'ribbon_throat_bounds_mm': solid_bounds(throat)}
    results['clearance'] = {label: by_obstacle(shape, obstacles) for label, shape in rigid.items()}
    for label, clear in results['clearance'].items():
        require_clear(label, clear)
    results['receptacle_to_clip'] = clearance(female_part, clip)
    results['sleeve_to_clip'] = clearance(female_cover, clip)
    results['keeper_to_base'] = clearance(keeper, base)
    require_clear('clip', {key: results[key] for key in ('receptacle_to_clip', 'sleeve_to_clip', 'keeper_to_base')})
    results['clip_body_count'] = [len(base.Solids()), len(keeper.Solids())]
    if results['clip_body_count'] != [1, 1]:
        raise ValueError('The base and keeper must each be a connected solid')
    if max(part.BoundingBox().xmax for part in rigid.values()) > width:
        raise ValueError('Clip or fastener protrudes through the panel side')

    # Positive axial capture is distinguished from friction on the flex sleeve.
    # A synthetic translation lets the vendor hard/sleeve geometry make contact.
    results['stop_trial'] = {
        'front_0.20_mm_pull': clearance(female_cover.translate((0, 0, -0.20)), forward_stop),
        'rear_0.75_mm_push': clearance(female_cover.translate((0, 0, 0.75)), rear_stop),
    }

    # Clip out only the intentional USB mating volume at the Seed3 socket.
    mating_space = box(sx - 4.20, sx + 4.20, PORT_Y - 0.001, PORT_Y + 5, PORT_Z - 1.26, PORT_Z + 1.26)
    results['seed_depth_mm'] = round(male_part.BoundingBox().zmax, 4)
    results['seed_depth_margin_mm'] = round(DEPTH_LIMIT - male_part.BoundingBox().zmax, 4)
    results['seed_reversed_depth_mm'] = round(male_part.rotate(
        (sx, PORT_Y, PORT_Z), (sx, PORT_Y + 1, PORT_Z), 180).BoundingBox().zmax, 4)
    results['seed_service_checks'] = {}
    tool = seed_tool_envelope(sx)
    results['seed_tool_bounds_mm'] = solid_bounds(tool)
    results['seed_tool_fixed_checks'] = by_obstacle(tool, {**obstacles, **rigid})
    require_clear('Seed tool approach', results['seed_tool_fixed_checks'])
    results['seed_stock_sleeve_budget_mm'] = solid_bounds(male_cover)
    results['seed_stock_sleeve_checks'] = {}
    for travel in (0, 2.5, 5, 7.5, 10):
        moved = male_part.translate((0, -travel, 0)).cut(mating_space)
        checks = by_obstacle(moved, {**obstacles, **rigid})
        require_clear(f'Seed plug at {travel} mm withdrawal', checks)
        results['seed_service_checks'][travel] = checks
        moved_cover = male_cover.translate((0, -travel, 0))
        results['seed_stock_sleeve_checks'][travel] = by_obstacle(moved_cover, {**obstacles, **rigid})
    if results['seed_depth_margin_mm'] <= 0:
        raise ValueError('Seed plug exceeds the module depth limit')
    if save_step:
        export_assembly(output / f'{name}-adt-13p-clip.step', (
            ((0.37, 0.53, 0.58), obstacles), ((0.05, 0.55, 0.64), {'clip base': base}),
            ((0.32, 0.73, 0.82), {'clip keeper': keeper}), ((0.74, 0.71, 0.64), {'screw heads': screws}),
            ((0.86, 0.64, 0.27), {'PROG connector': female_part, 'PROG sleeve': female_cover, 'Seed plug': male_part}),
            ((0.72, 0.28, 0.20), {'Seed stock sleeve envelope': male_cover}),
        ))
        export_assembly(output / f'{name}-adt-13p-seed-tool.step', (
            ((0.37, 0.53, 0.58), obstacles),
            ((0.72, 0.28, 0.20), {'Seed stock sleeve envelope': male_cover}),
            ((0.86, 0.64, 0.27), {'Seed plug': male_part}),
            ((0.45, 0.66, 0.43), {'Seed rear jaw approach': tool}),
        ))
    exporter = cq.exporters.export
    for label, shape in [('base', base), ('keeper', keeper)]:
        exporter(shape, str(output / f'{name}-{label}.step'))
    export_clip_drawing(clip, output / f'{name}-adt-13p-clip.svg')
    print(name, json.dumps({key: results[key] for key in
                            ('seed_depth_mm', 'bounds_mm', 'stop_trial', 'mount_holes_xy_mm')}), flush=True)
    return results


def export_clip_drawing(clip, output):
    cq.exporters.export(clip, str(output), opt={
        'width': 720, 'height': 435, 'projectionDir': (-1, -0.7, 0.8),
        'strokeWidth': 0.12, 'strokeColor': (26, 44, 50), 'showHidden': False, 'showAxes': False,
    })
    svg = output.read_text().replace('<g transform=',
                                    '<rect width="720" height="435" fill="#f8fbfc"/>\n    <g transform=', 1)
    annotations = '''<g stroke="#507079" stroke-width="1.3" fill="none">
      <path d="M133 133 L158 133 L218 163 M548 99 L534 99 L507 129 M348 381 L348 369 L336 344"/>
    </g>
    <g fill="#1a2c32" font-family="sans-serif" font-size="14">
      <text x="25" y="136">Aft ribbon fork</text>
      <text x="554" y="103">Front keeper</text>
      <text x="285" y="401">2 × M2 to I/O PCB</text>
    </g>'''
    svg = svg.replace('</svg>', annotations + '\n</svg>')
    output.write_text('\n'.join(line.rstrip() for line in svg.splitlines()) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='Output directory for verification data and STEP parts')
    parser.add_argument('--cable-step', required=True, type=Path, help='Official ADT-Link UT2D-UT4D STEP')
    parser.add_argument('--seed-step', required=True, type=Path, help='Official Daisy Seed3 Rev5 STEP')
    parser.add_argument('--assembly', action='store_true', help='Also export each checked rigid stack')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    ends = cable_ends(cq.importers.importStep(str(args.cable_step)).val())
    seed = cq.importers.importStep(str(args.seed_step)).val()
    results = {name: check_variant(filename, layout, name, seed, ends, args.output, args.assembly)
               for filename, layout, name in VARIANTS}
    (args.output / 'measurements.json').write_text(json.dumps(results, indent=2) + '\n')


if __name__ == '__main__':
    main()
