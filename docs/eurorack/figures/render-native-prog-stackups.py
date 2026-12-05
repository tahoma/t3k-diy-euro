#!/usr/bin/env python3
"""Show the UF006446 connector envelopes in the native mated board GLBs."""

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from prog_cable_route import (FIRST_FLEX_DEPTH, JACKET_RADIUS, PORT_DEPTH,
                              PORT_X, PORT_Y, route)

# Input datums are in millimetres. Panel X=0 is the center, Y=0 the top,
# and depth=0 the front art. Blender's +Z faces out of the rack.
IO_REAR = 13.2
PROC_BACK = 24.8
HEEL_RISE = 3.5
TOE_REACH = 15.0
ELBOW_LENGTH = 15.0
CABLE_DROP = 10.1
BELOW_MOUTH = 3.0


def point(x, y, depth):
    return Vector((x, -y, IO_REAR - depth)) / 1000


def material(name, color, metallic=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    surface = mat.node_tree.nodes.get('Principled BSDF')
    surface.inputs['Base Color'].default_value = (*color, 1)
    surface.inputs['Metallic'].default_value = metallic
    surface.inputs['Roughness'].default_value = 0.32
    return mat


def box(name, center, size, mat=None, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=point(*center))
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = Vector(size) / 1000
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat:
        obj.data.materials.append(mat)
    if bevel:
        mod = obj.modifiers.new('Rounded molded corners', 'BEVEL')
        mod.width = bevel / 1000
        mod.segments = 4
    return obj


def disk(name, center, diameter, thickness, mat=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=diameter / 2000,
                                       depth=thickness / 1000, location=point(*center))
    obj = bpy.context.object
    obj.name = name
    if mat:
        obj.data.materials.append(mat)
    return obj


def cut(obj, cutter):
    bpy.context.view_layer.objects.active = obj
    mod = obj.modifiers.new('Panel aperture', 'BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.object = cutter
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def tube(name, coords, radius, mat):
    data = bpy.data.curves.new(name, 'CURVE')
    data.dimensions = '3D'
    data.bevel_depth = radius / 1000
    data.bevel_resolution = 4
    data.use_fill_caps = True
    spline = data.splines.new('POLY')
    spline.points.add(len(coords) - 1)
    for p, coordinate in zip(spline.points, coords):
        p.co = (*point(*coordinate), 1)
    data.materials.append(mat)
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    # The native camera helper frames mesh bounds.
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.convert(target='MESH')
    return obj


def port_datum():
    """Move the STEP model as a unit so its USB-C mouth matches the fit-study seat."""
    [port] = [obj for obj in bpy.context.scene.objects
              if obj.type == 'MESH' and 'USB4110-GF' in obj.name]
    shell = [port.matrix_world @ vertex.co for vertex in port.data.vertices]
    y = max(v.y for v in shell)
    ring = [v for v in shell if y - v.y < 0.00005]
    def center(axis):
        return 500 * (min(v[axis] for v in ring) + max(v[axis] for v in ring))
    # Ring extents avoid shield tabs behind the mating face. The native short-seat
    # mouth is expected at the axial location of the existing CAD screen.
    x, depth = center(0), IO_REAR - center(2)
    if not (46.3 < -1000 * y < 46.7 and 8.4 < x < 8.7 and 38 < depth < 40):
        raise ValueError(f'Unexpected native Seed3 mouth datum {(x, -1000 * y, depth)}')
    seed = port
    while seed.parent and seed.parent.name != 'Shared Processing + Seed3':
        if seed.name.startswith('J3') and any(child.name == port.name for child in seed.children_recursive):
            break
        seed = seed.parent
    if not seed.name.startswith('J3'):
        raise ValueError(f'Expected the STEP model beneath the Seed3 footprint, got {seed.name}')
    matrix = seed.matrix_world.copy()
    matrix.translation.z += (depth - PORT_DEPTH) / 1000
    seed.matrix_world = matrix
    bpy.context.view_layer.update()
    print(f'PROG mouth X={x:.3f}, Y={-1000*y:.3f}, depth {depth:.3f} -> {PORT_DEPTH:.3f} mm')
    for socket in seed.parent.children:
        if socket != seed and socket.name.startswith("J3"):
            for mesh in socket.children_recursive:
                mesh.hide_render = True
    socket_body = material("Short Seed sockets · trial envelope", (0.028, 0.036, 0.040))
    header = material("Seed pin-strip insulators · trial envelope", (0.08, 0.092, 0.10))
    for row_x in (x - 7.62, x + 7.62):
        row_y = 49.20875 + 19 * 2.54 / 2
        box("4.57 mm Seed3 socket", (row_x, row_y, PROC_BACK + 4.57 / 2),
            (3.06, 50.8, 4.57), socket_body, 0.20)
        box("2.54 mm Seed3 pin strip insulator", (row_x, row_y, PROC_BACK + 4.57 + 2.54 / 2),
            (2.54, 50.8, 2.54), header, 0.12)
    return x, -1000 * y


def art_plate(config, common, height, metal):
    width = config['width_mm']
    panel = box('1.6 mm front plate · aperture references', (0, height / 2, 0.8),
                (width, height, 1.6), metal)
    for key, (from_left, y) in config['centers'].items():
        x = from_left - width / 2
        if key in ('usb', 'display'):
            dim = common['PROG_aperture_mm' if key == 'usb' else 'PRESET_window_mm']
            cut(panel, box(key, (x, y, 0.8), (*dim, 5)))
            if key == 'usb':
                for offset in (-8.5, 8.5):
                    cut(panel, disk('PROG mounting screw', (x, y + offset, 0.8), 3.2, 5))
        else:
            diameter = 7.4 if key.startswith('pot') else 3.4 if key.startswith('led') else 6.2
            cut(panel, disk(key, (x, y, 0.8), diameter, 5))
    for y in common['rack_mount']['row_y_mm']:
        for x, width_slot in zip(config['rack_slot_x_mm'], config['rack_slot_width_mm']):
            cut(panel, box('Rack slot', (x - width / 2, y, 0.8), (width_slot, 3.2, 5)))


def extender(x_front, y_front, x_seed, y_seed, stroke):
    housing = material('PROG · color-coded connector molds', (0.76, 0.20, 0.025))
    cable = material('PROG · modeled continuous jacket', (0.91, 0.32, 0.035))
    steel = material('PROG · fixing hardware and USB shell', (0.51, 0.57, 0.63), 0.68)
    mouth = material('PROG · port opening', (0.012, 0.017, 0.021))
    box('Panel receptacle flange', (x_front, y_front, 2.8), (8.0, 25.3, 2.4), housing, 0.65)
    box('Panel receptacle shell', (x_front, y_front, 0.7), (3.8, 9.1, 2.1), steel, 0.45)
    box('Panel receptacle opening', (x_front, y_front, -0.37), (2.6, 7.7, 0.15), mouth, 0.15)
    first_flex = FIRST_FLEX_DEPTH
    box('Panel receptacle overmold · estimated', (x_front, y_front, (4 + 22) / 2),
        (7.7, 11.0, 22 - 4), housing, 1.2)
    box('Panel receptacle strain relief · estimated', (x_front, y_front, (22 + first_flex) / 2),
        (5.8, 6.4, first_flex - 22), housing, 1.3)
    for offset in (-8.5, 8.5):
        disk('PROG screw head', (x_front, y_front + offset, -0.55), 5.6, 1.1, steel)
    centerline, bow, unbowed = route(x_front, stroke)
    tube('PROG cable jacket · 300 mm free-length study', centerline.points, JACKET_RADIUS, cable)
    if abs(x_seed - PORT_X) > 0.02 or abs(y_seed - PORT_Y) > 0.02:
        raise ValueError('Native Seed3 mouth differs from the route model')
    y_seed -= stroke
    plug = housing
    if x_front < 18 and stroke > 5.73:
        plug = material('Mono · front receptacle interference at test stroke', (0.64, 0.035, 0.026))
    print(f'PROG stroke={stroke:g} bow={bow:.3f} path={centerline.length:.3f} '
          f'unbowed={unbowed:.3f} mm', flush=True)

    # A U-shaped male model shows the forward leg and a thin blade at the
    # native mouth. Its envelope follows the independently documented photo bounds.
    toe = PORT_DEPTH - TOE_REACH
    exit_depth = PORT_DEPTH - CABLE_DROP
    low_y = y_seed - ELBOW_LENGTH
    high_y = y_seed + BELOW_MOUTH
    box('Seed plug top leg · estimated', (x_seed, (low_y + y_seed) / 2, PORT_DEPTH + 1.0),
        (10.18, ELBOW_LENGTH, 2 * (HEEL_RISE - 1.0)), plug, 1.1)
    box('Seed plug U-turn · estimated', (x_seed, low_y + 2.6, (toe + PORT_DEPTH) / 2),
        (10.18, 5.2, PORT_DEPTH - toe + 0.1), plug, 1.3)
    box('Seed plug forward leg · estimated', (x_seed, (low_y + high_y) / 2, (toe + exit_depth + 2.4) / 2),
        (8.8, high_y - low_y, exit_depth + 2.4 - toe), plug, 1.1)
    blade = box('USB-C male blade · mating reference', (x_seed, y_seed + 3.1, PORT_DEPTH),
                (8.35, 6.2, 2.35), steel, 0.30)
    if stroke == 0:
        blade.hide_render = True


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('models', type=Path)
    parser.add_argument('layouts', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--native-renderer', type=Path, default=HERE / 'render-native-board-assemblies.py')
    parser.add_argument('--variant', choices=('mono', 'stereo'))
    parser.add_argument('--save-blend', action='store_true')
    parser.add_argument('--stroke', type=float, choices=(0, 5, 10))
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    spec = spec_from_file_location('native_render', args.native_renderer)
    native = module_from_spec(spec)
    spec.loader.exec_module(native)
    panel_data = json.loads(args.layouts.read_text())
    args.output.mkdir(parents=True, exist_ok=True)
    for variant in ((args.variant,) if args.variant else ('mono', 'stereo')):
        source = args.models / f'{variant}-mated.glb'
        for stroke in (0, 10) if args.stroke is None else (args.stroke,):
            bpy.ops.wm.read_factory_settings(use_empty=True)
            bpy.ops.import_scene.gltf(filepath=str(source))
            x_seed, y_seed = port_datum()
            panel = panel_data[variant]
            x_front, y_front = panel['centers']['usb']
            x_front -= panel['width_mm'] / 2
            art_plate(panel, panel_data['common'], panel_data['height_mm'],
                      material('Front art plate · unprinted', (0.09, 0.11, 0.14), 0.25))
            extender(x_front, y_front, x_seed, y_seed, stroke)
            state = f'{variant}-prog-{int(stroke):02d}'
            if args.save_blend:
                bpy.ops.wm.save_as_mainfile(filepath=str(args.output / f'{state}.blend'))
            native.render(source, args.output / f'{state}.png', (0.52, 0.62, -1.85), exploded=False)



if __name__ == '__main__':
    main()
