#!/usr/bin/env python3
"""Render the single-sided assembly study from panel and mating geometry."""
import importlib.util
import sys
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
OUTPUT.mkdir(parents=True, exist_ok=True)
reader = importlib.util.spec_from_file_location('panel_generator', SOURCE / 'generate.py')
panel = importlib.util.module_from_spec(reader)
reader.loader.exec_module(panel)


def read(path):
    return json.loads(path.read_text())


geometry = read(HERE / 'layout-centers.json')
mechanical = read(HERE / 'wide-mates.json')

models = []
for variant, filename in (('mono', 'mono-layout.json'), ('stereo', 'layout.json')):
    model = panel.load_model(SOURCE / filename)
    layout, = model['layouts']
    shape = geometry[variant]
    layout['id'] = variant
    layout['hp'] = shape['hp']
    layout['panel_mark'].update(shape['panel_mark'])
    mount = geometry['common']['rack_mount']
    assert len(mount['row_y_mm']) == len(shape['rack_slot_width_mm']), variant
    layout['rack_mount'] = {
        **mount,
        'slots': [(x, y, slot_w)
                  for y, slot_w in zip(mount['row_y_mm'], shape['rack_slot_width_mm'])
                  for x in shape['rack_slot_x_mm']],
    }
    placements = layout['placements']
    assert set(shape['centers']) == {item['id'] for item in placements}, variant
    for item in placements:
        key = item['id']
        x, y = shape['centers'][key]
        item['x_mm'] = x
        item['y_mm'] = y
        if key in shape['jack_angles_deg']:
            # The drawing uses clockwise angles in faceplate coordinates.
            item['rotation_deg'] = -shape['jack_angles_deg'][key]
        if 'label_x_mm' in item:
            item['label_x_mm'] = shape['label_centers'].get(key, x)
    diagnostic = panel.diagnostic(model, layout)
    assert abs(diagnostic['panel_width_mm'] - shape['width_mm']) < 1e-8, variant
    models.append((model, layout, diagnostic))


def overview(front):
    width, height = 113, 151
    title = 'Proposed 8 HP Mono and 10 HP Stereo' if front else 'Rear component projections through the faceplate'
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" viewBox="0 0 {width} {height}">',
        f'<title>{title}</title>', panel.SVG_DEFS, panel.SVG_STYLE,
        f'<rect width="{width}" height="{height}" fill="#f6f8fa"/>',
    ]
    for (model, layout, diagnostic), x in zip(models, (7, 55)):
        w = diagnostic['panel_width_mm']
        y = 13
        svg.append(panel.text(x + w / 2, 6, f'{layout["panel_mark"]["name"]} · {layout["hp"]} HP {layout["id"].title()}', 2.5, extra='font-weight="700"'))
        svg.append(panel.text(x + w / 2, 9.8, f'{w:.2f} × {geometry["height_mm"]:.2f} mm', 1.55))
        if front:
            svg.append(panel.panel_svg(model, layout, diagnostic, x=x, y=y))
            continue
        inventory = {item['id']: item for item in model['inventory']}
        height = geometry['height_mm']
        mask_id = f'rack-rear-{layout["id"]}'
        svg.extend([
            f'<g transform="translate({x},{y})">',
            panel.rack_mount_mask(mask_id, w, height, layout['rack_mount']),
            f'<g mask="url(#{mask_id})">',
            f'<rect width="{w}" height="{height}" rx="0.65" fill="#ebf1f3" stroke="#47626d" stroke-width="0.25"/>',
            f'<rect width="{w}" height="6" fill="#dce5e9"/>',
            f'<rect y="{height-6}" width="{w}" height="6" fill="#dce5e9"/>',
            '</g>',
        ])
        for p in layout['placements']:
            item = {**inventory[p['id']], **p}
            if item['kind'] == 'usb':
                continue
            color = {'pot': '#48636e', 'cv': '#6e5594', 'audio': '#137559', 'gate': '#a35322'}.get(item['kind'], '#4b6b79')
            positions = dict(item)
            if item['kind'] == 'encoder':
                # Use the rotated encoder outline from the combined upper-stack trial.
                positions['rotation_deg'] = 90
            hole = panel.shape(positions, model['envelopes'][item['kind']], 'rear')
            if hole:
                svg.append(panel.xml_shape(hole, f'data-component="{item["id"]}" fill="{color}" fill-opacity="0.10" stroke="{color}" stroke-width="0.26"'))
                svg.append(f'<circle cx="{p["x_mm"]}" cy="{p["y_mm"]}" r="0.36" fill="{color}"/>')
            if item.get('label'):
                svg.append(panel.text(p['x_mm'], p['y_mm'] + 3.0, item['label'], 1.30, extra='fill-opacity="0.85"'))
        variant = layout['id']
        projection = mechanical[variant]
        for key, (x0, y0, x1, y1) in projection['pad_bounds']:
            pad = dict(shape='rect', x=(x0+x1+w)/2, y=(y0+y1)/2, w=x1-x0, h=y1-y0)
            svg.append(panel.xml_shape(pad, f'data-pad-for="{key}" fill="#4e5b6b" fill-opacity="0.44" stroke="#374f58" stroke-opacity="0.75" stroke-width="0.12"'))
        for ref, (xmin, ymin, xmax, ymax) in projection['mating_bodies'].items():
            cx, cy, bw, bh = (xmin+xmax+w)/2, (ymin+ymax)/2, xmax-xmin, ymax-ymin
            svg.append(panel.xml_shape(dict(shape='rect', x=cx, y=cy, w=bw, h=bh), f'data-connector="{ref}" fill="#c9553522" stroke="#a34732" stroke-width="0.28" stroke-dasharray="0.85 0.60"'))
            svg.append(panel.text(cx, cy + 0.7, ref, 1.8, extra='font-weight="700"'))
        usb = next(p for p in layout['placements'] if p['id'] == 'usb')
        ux, uy = usb['x_mm'], usb['y_mm']
        for bw, bh, style in [
            (8, 25.30, 'fill="none" stroke="#8f4a31" stroke-width="0.25" stroke-dasharray="0.85 0.6"'),
            (8, 14, 'fill="#c16c4622" stroke="#8f4a31" stroke-width="0.26"'),
        ]:
            svg.append(panel.xml_shape(dict(shape='rect', x=ux, y=uy, w=bw, h=bh), style))
        for sy in [uy - 8.5, uy + 8.5]:
            svg.append(f'<circle cx="{ux}" cy="{sy}" r="2.8" fill="none" stroke="#8f4a31" stroke-width="0.24"/>')
        svg.append(panel.text(ux, uy + 1, 'PROG', 1.35, extra='font-weight="700"'))
        svg.append('</g>')
    if front:
        note = 'Placement draft · screw-mounted PROG · build and cable clearance pending'
    else:
        note = 'XY projections · J1/J2 dashed · native pad bounds shaded · PROG mold and flange illustrative'
    svg += [panel.text(width / 2, 146.8, note, 1.45), '</svg>']
    return '\n'.join(svg) + '\n'


(OUTPUT / 'wider-fronts.svg').write_text(overview(front=True))
(OUTPUT / 'wider-rear-projections.svg').write_text(overview(front=False))
for model, layout, diag in models:
    print(layout['id'], diag['panel_width_mm'], 'mm,', diag['required_signal_jacks'], 'signal jacks')
    for view in ['front', 'mounting', 'rear', 'access']:
        layer = diag['layers'][view]
        print(view, layer['required_overlap_count'], layer['required_out_of_panel_count'])
