#!/usr/bin/env python3
"""Generate millimetre-scale panel studies and deterministic envelope diagnostics.

Python standard library only. These are packing illustrations, not fabrication files.
"""

import argparse
import collections
import hashlib
import html
import itertools
import json
import math
from functools import lru_cache
from pathlib import Path
import xml.etree.ElementTree as ET


HERE = Path(__file__).resolve().parent
LAYERS = {
    "mounting": "front-hardware",
    "front": "front-controls",
    "rear": "rear-envelopes",
    "access": "access-envelopes",
    "cable": "cable-envelopes",
}


SVG_DEFS = '<defs><linearGradient id="metal" x1="0" x2="1" y1="0" y2="0"><stop stop-color="#e0e6eb"/><stop offset="0.42" stop-color="#f5f7f8"/><stop offset="1" stop-color="#dbe3e9"/></linearGradient></defs>'
SVG_STYLE = '<style>text{font-family:Arial,Helvetica,sans-serif;fill:#273b4a}.rear-envelopes,.access-envelopes,.cable-envelopes{pointer-events:none}</style>'


def load_model(path):
    """Allow comparison studies to reuse the original component envelopes."""
    source = json.loads(path.read_bytes())
    if "base_model" not in source:
        return source
    model = load_model(path.parent / source["base_model"])
    model.update({k: v for k, v in source.items()
                  if k not in ("base_model", "inventory_exclude", "inventory_overrides", "additional_assumptions")})
    excluded = set(source.get("inventory_exclude", []))
    overrides = source.get("inventory_overrides", {})
    model["inventory"] = [{**item, **overrides.get(item["id"], {})}
                          for item in model["inventory"] if item["id"] not in excluded]
    model["assumptions"] = model["assumptions"] + source.get("additional_assumptions", [])
    return model


def shape(item, envelope, layer):
    spec = envelope.get(layer)
    if spec is None:
        if layer == "mounting":
            layer = "front"
            spec = envelope[layer]
        else:
            return None
    angle = math.radians(item.get("rotation_deg", 0))
    dx, dy = spec.get("dx_mm", 0), spec.get("dy_mm", 0)
    cx = item["x_mm"] + dx * math.cos(angle) - dy * math.sin(angle)
    cy = item["y_mm"] + dx * math.sin(angle) + dy * math.cos(angle)
    w, h = spec["width_mm"], spec["height_mm"]
    if layer == "front":
        w = item.get("front_width_mm", w)
        h = item.get("front_height_mm", h)
    if item.get("rotation_deg", 0) % 180 == 90:
        w, h = h, w
    return {"shape": spec["shape"], "x": cx, "y": cy, "w": w, "h": h}


def bounds(s):
    return s["x"] - s["w"] / 2, s["y"] - s["h"] / 2, s["x"] + s["w"] / 2, s["y"] + s["h"] / 2


def intersects(a, b):
    ax0, ay0, ax1, ay1 = bounds(a)
    bx0, by0, bx1, by1 = bounds(b)
    if min(ax1, bx1) - max(ax0, bx0) <= 1e-8 or min(ay1, by1) - max(ay0, by0) <= 1e-8:
        return False
    if a["shape"] == b["shape"] == "circle":
        return math.hypot(a["x"] - b["x"], a["y"] - b["y"]) < (a["w"] + b["w"]) / 2 - 1e-8
    if a["shape"] == "circle" or b["shape"] == "circle":
        c, r = (a, b) if a["shape"] == "circle" else (b, a)
        rx0, ry0, rx1, ry1 = bounds(r)
        nx, ny = max(rx0, min(c["x"], rx1)), max(ry0, min(c["y"], ry1))
        return math.hypot(nx - c["x"], ny - c["y"]) < c["w"] / 2 - 1e-8
    return True


def diagnostic(model, layout):
    panel = model["panel"]
    width = round(layout["hp"] * panel["hp_pitch_mm"] - panel["width_clearance_mm"], 5)
    height = panel["height_mm"]
    inventory = {i["id"]: i for i in model["inventory"]}
    ids = [p["id"] for p in layout["placements"]]
    errors = []
    for key, count in collections.Counter(ids).items():
        if count != 1:
            errors.append(f"duplicate placement: {key}")
    for key in sorted(set(inventory) - set(ids)):
        errors.append(f"missing placement: {key}")
    for key in sorted(set(ids) - set(inventory)):
        errors.append(f"unknown placement: {key}")
    placements = [{**inventory[p["id"]], **p} for p in layout["placements"]]
    results = {}
    for layer in LAYERS:
        shapes = [(p, shape(p, model["envelopes"][p["kind"]], layer)) for p in placements]
        shapes = [(p, s) for p, s in shapes if s]
        overlaps, outside, rail, contacts = [], [], [], []
        for p, s in shapes:
            x0, y0, x1, y1 = bounds(s)
            optional = p.get("optional", False)
            if x0 < -1e-8 or y0 < -1e-8 or x1 > width + 1e-8 or y1 > height + 1e-8:
                outside.append({"id": p["id"], "optional": optional, "bounds_mm": [round(v, 4) for v in (x0, y0, x1, y1)]})
            band = panel["illustrative_rail_band_mm"]
            if y0 < band - 1e-8 or y1 > height - band + 1e-8:
                rail.append({"id": p["id"], "optional": optional})
        for (pa, a), (pb, b) in itertools.combinations(shapes, 2):
            if intersects(a, b):
                ax0, ay0, ax1, ay1 = bounds(a)
                bx0, by0, bx1, by1 = bounds(b)
                overlaps.append({"a": pa["id"], "b": pb["id"], "optional": pa.get("optional", False) or pb.get("optional", False),
                                 "aabb_overlap_mm": [round(min(ax1, bx1) - max(ax0, bx0), 4), round(min(ay1, by1) - max(ay0, by0), 4)]})
            elif layer == 'rear':
                ax0, ay0, ax1, ay1 = bounds(a)
                bx0, by0, bx1, by1 = bounds(b)
                gap = math.hypot(max(0, ax0-bx1, bx0-ax1), max(0, ay0-by1, by0-ay1))
                if gap <= 0.5 + 1e-8:
                    contacts.append({'a':pa['id'],'b':pb['id'],'clearance_mm':round(gap,4),
                                     'optional':pa.get('optional',False) or pb.get('optional',False)})
        results[layer] = {"overlaps": overlaps, "out_of_panel": outside, "illustrative_rail_band_intrusions": rail,
                          "required_overlap_count": sum(not x["optional"] for x in overlaps),
                          "required_out_of_panel_count": sum(not x["optional"] for x in outside),
                          "optional_overlap_count": sum(x["optional"] for x in overlaps),
                          "rear_clearance_at_most_0_5_mm":contacts}
    # Rear cable envelopes can conflict with other components on the same projected plane.
    cable_vs_rear = []
    for p in placements:
        cable = shape(p, model["envelopes"][p["kind"]], "cable")
        if not cable:
            continue
        for other in placements:
            if p["id"] == other["id"]:
                continue
            body = shape(other, model["envelopes"][other["kind"]], "rear")
            if body and intersects(cable, body):
                cable_vs_rear.append({"cable": p["id"], "body": other["id"], "optional": p.get("optional", False) or other.get("optional", False)})
    results["cable"]["versus_rear_bodies"] = cable_vs_rear
    required_kinds = collections.Counter(p["kind"] for p in placements if not p.get("optional", False))
    optional_kinds = collections.Counter(p["kind"] for p in placements if p.get("optional", False))
    return {"id": layout["id"], "hp": layout["hp"], "panel_width_mm": width, "panel_height_mm": height,
            "inventory_errors": errors, "required_inventory": dict(sorted(required_kinds.items())), "optional_inventory": dict(sorted(optional_kinds.items())),
            "required_signal_jacks": sum(required_kinds[k] for k in ("cv", "audio", "gate")), "layers": results,
            "minimum_jack_row_pitch_mm": layout.get("jack_row_pitch_mm"),
            "knob_diameter_sensitivity_mm": [8.0, 8.5, 10.0],
            "manufacturing_fit_verified": False, "depth_cable_routing_verified": False,
            "notes": layout["notes"]}


def xml_shape(s, attrs):
    if s["shape"] == "circle":
        return f'<circle cx="{s["x"]:.4f}" cy="{s["y"]:.4f}" r="{s["w"]/2:.4f}" {attrs}/>'
    x, y, _, _ = bounds(s)
    return f'<rect x="{x:.4f}" y="{y:.4f}" width="{s["w"]:.4f}" height="{s["h"]:.4f}" rx="0.6" {attrs}/>'


def text(x, y, value, size=1.5, anchor="middle", extra=""):
    return f'<text x="{x:.3f}" y="{y:.3f}" font-size="{size}" text-anchor="{anchor}" {extra}>{html.escape(value)}</text>'


PANEL_INK = '#f5f5f2'
JACK_KINDS = ('cv', 'audio', 'gate')
TRIAL_JACK_NUT_DIAMETER_MM = 7.8
JACK_OUTLINE_WIDTH_MM = 0.22
FRONT_CONTROL_EDGE_MM = 0.22


@lru_cache(maxsize=1)
def label_artwork():
    return json.loads((HERE / 'artwork' / 'arial-narrow-labels.json').read_text())


def panel_text(layout, x, y, value, size=1.5, anchor='middle', extra='', *, style='print'):
    if layout.get('artwork_style') != 'pedal':
        return text(x, y, value, size, anchor, extra)
    artwork = label_artwork()
    if value not in artwork['labels']:
        raise ValueError(f'Missing outlined label {value!r}; regenerate the panel label artwork')
    label = artwork['labels'][value][style]
    print_metrics = artwork['print']
    stroke_mm = label.get('stroke_mm', print_metrics['stroke_mm'])
    scale = (print_metrics['cap_height_mm'] - stroke_mm) / artwork['cap_height']
    stroke = stroke_mm / scale
    width = label['ink_width']
    offset = stroke / 2 + {'middle': -width / 2, 'end': -width, 'start': 0}[anchor]
    return (f'<g class="panel-label" aria-label="{html.escape(value, quote=True)}" {extra}>'
            f'<title>{html.escape(value)}</title>'
            f'<g transform="translate({x:.3f} {y:.3f}) scale({scale:.9f} {-scale:.9f})">'
            f'<path transform="translate({offset:.6f} 0)" d="{label["path"]}" fill="{PANEL_INK}" '
            f'stroke="{PANEL_INK}" stroke-width="{stroke:.6f}" stroke-linejoin="round"/>'
            '</g></g>')


@lru_cache(maxsize=2)
def wordmark_artwork(artwork_file):
    root = ET.parse(HERE / 'artwork' / artwork_file).getroot()
    viewbox = root.attrib['viewBox']
    _, _, width, height = map(float, viewbox.split())
    for element in root.iter():
        element.tag = element.tag.rsplit('}', 1)[-1]
        if element.tag == 'path':
            # Each panel embeds an instance; keep IDs unique in the combined overview.
            element.attrib.pop('id', None)
            element.set('fill', PANEL_INK)
    inner = ''.join(ET.tostring(child, encoding='unicode') for child in root
                    if child.tag in ('g', 'path', 'defs'))
    return viewbox, width, height, inner


def rack_mount_mask(mask_id, width, height, rack):
    slot_h = rack['slot_height_mm']
    slots = (f'<rect data-rack-slot="{index}" x="{x-slot_w/2:.3f}" y="{y-slot_h/2:.3f}" '
             f'width="{slot_w}" height="{slot_h}" rx="{slot_h/2}" fill="black"/>'
             for index, (x, y, slot_w) in enumerate(rack['slots'], 1))
    region = f'x="-0.25" y="-0.25" width="{width+0.5}" height="{height+0.5}"'
    return (f'<mask id="{mask_id}" maskUnits="userSpaceOnUse" {region}>'
            f'<rect {region} fill="white"/>{"".join(slots)}</mask>')


def panel_wordmark(anchor_x, mark):
    artwork_file = mark.get('wordmark_svg', 't3k-panel-wordmark.svg')
    viewbox, source_width, source_height, inner = wordmark_artwork(artwork_file)
    name = html.escape(mark['name'], quote=True)
    width = mark['wordmark_width_mm']
    height = width * source_height / source_width
    left_x = anchor_x - (width / 2 if mark.get('align') == 'center' else width)
    top_y = mark['name_y_mm'] - height
    return (f'<svg class="pedal-wordmark" aria-label="{name}" x="{left_x:.3f}" '
            f'y="{top_y:.3f}" width="{width:.3f}" height="{height:.3f}" '
            f'viewBox="{viewbox}"><title>{name}</title>{inner}</svg>')


def panel_svg(model, layout, diag, x=0, y=0):
    width, height = diag["panel_width_mm"], diag["panel_height_mm"]
    pedal = layout.get("artwork_style") == "pedal"
    panel_fill = "#231f20" if pedal else "url(#metal)"
    encoder_ink = PANEL_INK if pedal else "#b9d9d5"
    panel_class = "panel-study pedal-art" if pedal else "panel-study"
    inv = {i["id"]: i for i in model["inventory"]}
    ps = [{**inv[p["id"]], **p} for p in layout["placements"]]
    out = [f'<g id="{layout["id"]}" transform="translate({x},{y})" class="{panel_class}">']
    rack_mount = layout.get('rack_mount')
    mask = ''
    if rack_mount:
        mask_id = f'rack-front-{layout["id"]}'
        out.append(rack_mount_mask(mask_id, width, height, rack_mount))
        mask = f' mask="url(#{mask_id})"'
    out.append(f'<rect width="{width}" height="{height}" rx="0.65" fill="{panel_fill}" '
               f'stroke="#82919c" stroke-width="0.25"{mask}/>')
    if not rack_mount:
        out.append('<g class="mounting-reference" fill="#d3dbe1" stroke="#7d8b96" stroke-width="0.18">')
        for my in (3, height - 3):
            out.append(f'<rect x="4.8" y="{my-1.5}" width="5.4" height="3" rx="1.5"/>')
        out.append('</g>')
    if mount := layout.get('prog_mount'):
        port = next(p for p in ps if p['id'] == 'usb')
        px, py = port['x_mm'], port['y_mm']
        pitch = mount['screw_pitch_mm']
        head_radius = mount['illustrative_head_diameter_mm'] / 2
        out.append(f'<g class="prog-screw-heads" aria-label="Screw heads at {pitch:g} mm pitch">')
        for offset in (-pitch / 2, pitch / 2):
            sx, sy = (px + offset, py) if mount.get('horizontal') else (px, py + offset)
            out.append(f'<circle cx="{sx}" cy="{sy}" r="{head_radius}" fill="#9b9896"/>'
                       f'<path d="M {sx-0.85} {sy} h1.7 M {sx} {sy-0.85} v1.7" '
                       'fill="none" stroke="#3d3a39" stroke-width="0.25"/>')
        out.append('</g>')
    mark = layout.get('panel_mark')
    if mark:
        centered = mark.get('align') == 'center'
        mx = width / 2 if centered else width - mark['right_inset_mm']
        anchor = 'middle' if centered else 'end'
        out.append('<g class="panel-mark">')
        if pedal:
            out.append(panel_wordmark(mx, mark))
        else:
            out.append(text(mx, mark['name_y_mm'], mark['name'], mark['name_size_mm'],
                            anchor, 'font-weight="700" letter-spacing="0.2"'))
        if 'variant' in mark:
            out.append(panel_text(layout, mx, mark['variant_y_mm'], mark['variant'], mark['variant_size_mm'],
                                  anchor, 'font-weight="650" letter-spacing="0.2"'))
        out.append('</g>')
    else:
        out.append(text(width / 2, 7.7, model.get('panel_legend', 'T3K  /  STEREO'), 1.65,
                        extra='font-weight="700" letter-spacing="0.25"'))
    if pedal:
        # Place the stroke centerline half a stroke outside the nut circle.
        # The half-step angle keeps the top and bottom sides horizontal.
        inradius = (TRIAL_JACK_NUT_DIAMETER_MM + JACK_OUTLINE_WIDTH_MM) / 2
        for kind, sides in (('audio', 4), ('gate', 8)):
            step = math.tau / sides
            radius = inradius / math.cos(step / 2)
            vertices = [(radius * math.cos((i + 0.5) * step),
                         radius * math.sin((i + 0.5) * step)) for i in range(sides)]
            out.append(f'<g class="{kind}-jack-art" fill="none" stroke="{PANEL_INK}" '
                       f'stroke-width="{JACK_OUTLINE_WIDTH_MM}">')
            for p in ps:
                if p['kind'] != kind or p.get('optional', False):
                    continue
                x, y = p['x_mm'], p['y_mm']
                jack_id = p['id']
                if jack_id.startswith('audio_out_'):
                    # Keep the outlined square's outer footprint and leave the nut area unprinted.
                    edge = inradius + JACK_OUTLINE_WIDTH_MM / 2
                    nut_radius = TRIAL_JACK_NUT_DIAMETER_MM / 2
                    square = (f'M {x-edge:.4f} {y-edge:.4f} h {2*edge:.4f} '
                              f'v {2*edge:.4f} h {-2*edge:.4f} Z')
                    relief_arc = f'a {nut_radius:.4f} {nut_radius:.4f} 0 1 0'
                    relief = (f'M {x-nut_radius:.4f} {y:.4f} {relief_arc} {2*nut_radius:.4f} 0 '
                              f'{relief_arc} {-2*nut_radius:.4f} 0 Z')
                    out.append(f'<path data-component="{jack_id}" d="{square} {relief}" '
                               f'fill="{PANEL_INK}" fill-rule="evenodd" stroke="none"/>')
                else:
                    points = ' '.join(f'{x+dx:.4f},{y+dy:.4f}' for dx, dy in vertices)
                    out.append(f'<polygon data-component="{jack_id}" points="{points}"/>')
            out.append('</g>')
        for p in ps:
            if p['kind'] != 'encoder' or p.get('optional', False):
                continue
            washer = shape(p, model['envelopes'][p['kind']], 'mounting')
            x, y = washer['x'], washer['y']
            inner_radius = washer['w'] / 2 + 0.40
            outer_radius = inner_radius + 0.85
            # A solid upper half-annulus with flat ends on the shaft centerline.
            out.append(f'<path class="encoder-upper-outline" data-component="{p["id"]}" '
                       f'd="M {x-outer_radius:.4f} {y:.4f} '
                       f'A {outer_radius:.4f} {outer_radius:.4f} 0 0 1 {x+outer_radius:.4f} {y:.4f} '
                       f'L {x+inner_radius:.4f} {y:.4f} '
                       f'A {inner_radius:.4f} {inner_radius:.4f} 0 0 0 {x-inner_radius:.4f} {y:.4f} Z" '
                       f'fill="{PANEL_INK}"/>')
    for layer, cls in LAYERS.items():
        display = ' style="display:none"' if layer in ("rear", "access", "cable") else ""
        out.append(f'<g class="{cls}"{display}>')
        for p in ps:
            if p.get("optional", False) and layer in ('front','mounting'):
                continue
            s = shape(p, model["envelopes"][p["kind"]], layer)
            if not s:
                continue
            if layer == "front":
                kind = p["kind"]
                if pedal and kind in JACK_KINDS:
                    # Include the visible edge stroke in the trial nut diameter.
                    s['w'] = s['h'] = TRIAL_JACK_NUT_DIAMETER_MM - FRONT_CONTROL_EDGE_MM
                color = '#202d38' if kind in ('pot', 'encoder') else '#eef1f3'
                if kind == 'display': color = '#182b31'
                if kind == 'usb': color = '#344552'
                if kind == 'led': color = '#4a9f93'
                if kind == 'recovery': color = '#4b5d68'
                if pedal:
                    color = {'pot': '#111112', 'encoder': '#111112', 'display': '#080e0b',
                             'usb': '#090909', 'cv': '#bcbab8', 'audio': '#bcbab8',
                             'gate': '#bcbab8'}.get(kind, color)
                edge = '#94908e' if pedal else '#344653'
                attrs = f'fill="{color}" stroke="{edge}" stroke-width="{FRONT_CONTROL_EDGE_MM}"'
            elif layer == 'mounting':
                if p['kind'] not in ('pot', 'encoder'): continue
                attrs = ('fill="#302d2e" stroke="#777173" stroke-width="0.18"' if pedal else
                         'fill="#c7d0d7" stroke="#768793" stroke-width="0.18"')
            else:
                color = {'rear':'#da6b35','access':'#4582a4','cable':'#a765a6'}[layer]
                attrs = f'fill="{color}" fill-opacity="0.08" stroke="{color}" stroke-width="0.22" stroke-dasharray="0.8 0.55"'
            optional_class=' class="optional-reservations"' if p.get('optional',False) else ''
            out.append(f'<g{optional_class} data-component="{p["id"]}" data-kind="{p["kind"]}">{xml_shape(s,attrs)}</g>')
        out.append('</g>')
    # Place mounting rings behind the knob faces without duplicating source geometry.
    out.append('<g class="control-detail" pointer-events="none">')
    for p in ps:
        if p.get('optional', False): continue
        px, py = p['x_mm'], p['y_mm']
        kind = p['kind']
        if kind == 'pot':
            out.append(f'<path d="M {px} {py-3.4} V {py-1.65}" stroke="#ecf4f6" stroke-width="0.5" stroke-linecap="round"/>')
        elif kind == 'encoder':
            out.append(f'<path d="M {px-2.2} {py+1.3} A 2.6 2.6 0 1 1 {px+2.2} {py+1.3} M {px+2.2} {py+1.3} l 0.1 -1.5 M {px+2.2} {py+1.3} l -1.4 -0.5" fill="none" stroke="{encoder_ink}" stroke-width="0.45" stroke-linecap="round"/>')
        elif kind in JACK_KINDS:
            out.append(f'<circle cx="{px}" cy="{py}" r="2.2" fill="#1d2b35" stroke="#91a1ac" stroke-width="0.35"/><circle cx="{px}" cy="{py}" r="1.43" fill="#080f16"/>')
        elif kind == 'display':
            if p.get('display_digits') == 2:
                # Illustrate preset 42 with two 6 mm seven-segment digits.
                out.append(f'<g class="preset-readout" aria-label="42" transform="translate({px} {py})" '
                           'fill="none" stroke="#a4d0c2" stroke-width="0.64">')
                out.append('<path d="M-4.65,-2.35 V-0.33 M-1.04,-2.35 V-0.33 '
                           'M-4.32,0 H-1.36 M-1.04,0.33 V2.35"/>')
                out.append('<path d="M1.36,-2.68 H4.32 M4.65,-2.35 V-0.33 '
                           'M1.36,0 H4.32 M1.04,0.33 V2.35 M1.36,2.68 H4.32"/></g>')
            else:
                out.append(text(px,py+1.2,'- - -',2.8,extra='style="fill:#a4d0c2" font-family="monospace" letter-spacing="0.5"'))
        elif kind == 'toggle':
            angle = p.get('rotation_deg', 0)
            out.append(f'<circle cx="{px}" cy="{py}" r="1.7" fill="#a8b5bf" stroke="#506571" stroke-width="0.2"/>'
                       f'<path d="M {px} {py} l 0 -2.7" transform="rotate({angle} {px} {py})" '
                       'stroke="#324650" stroke-width="1.1" stroke-linecap="round"/>')
        label = p.get('label', '')
        if label:
            ly = p.get('label_y_mm', py-6.2)
            lx=p.get('label_x_mm',px)
            rotation=p.get('label_rotation_deg',0)
            extra=f'font-weight="650" transform="rotate({rotation} {lx} {ly})"'
            if kind=='led' and p.get('label_inside_lens',False): extra+=' style="fill:#f4fcf8"'
            out.append(panel_text(
                layout, lx, ly, label, p.get('label_size_mm', 1.35), extra=extra,
                style=p.get('label_style', 'condensed_print' if p.get('label_condensed') else 'print'),
            ))
    for annotation in layout.get('annotations',[]):
        ax,ay=annotation['x_mm'],annotation['y_mm']
        out.append(panel_text(layout,ax,ay,annotation['text'],annotation.get('size_mm',1.2),extra=f'transform="rotate({annotation.get("rotation_deg",0)} {ax} {ay})"'))
    out.append('</g>')
    out.append('<g class="optional-reservations">')
    for p in ps:
        if not p.get('optional',False): continue
        out.append(xml_shape(shape(p,model['envelopes'][p['kind']],'front'),'fill="none" stroke="#627e95" stroke-width="0.3" stroke-dasharray="0.9 0.6"'))
        out.append(text(p['x_mm'],p['y_mm']+.45,p.get('label','optional'),1.1,extra='style="fill:#546e84"'))
    out.append('</g>')
    out.append('<g class="conflict-markers" fill="none" stroke="#bf4e42" stroke-width="0.27">')
    byid={p['id']:p for p in ps}
    for collision in diag['layers']['mounting']['overlaps']:
        if collision['optional']: continue
        a,b=byid[collision['a']],byid[collision['b']]
        cx,cy=(a['x_mm']+b['x_mm'])/2,(a['y_mm']+b['y_mm'])/2
        out.append(f'<path d="M{cx-.6},{cy-.6} l1.2,1.2 M{cx-.6},{cy+.6} l1.2,-1.2"/>')
    out += ['</g>','</g>']
    return ''.join(out)


def document(model, layout, diag):
    pw=diag['panel_width_mm']
    width=max(116,pw+81)
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="153mm" viewBox="0 0 {width} 153">',
         '<title>'+html.escape(layout['title'])+'</title>',
         '<desc>Provisional front-panel packing study in millimetres; not fabrication artwork.</desc>',
         SVG_DEFS, SVG_STYLE,
         f'<rect width="{width}" height="153" fill="#f6f8fa"/>',
         text(8,6.6,layout['title'],3.2,'start','font-weight="700"'),
         panel_svg(model,layout,diag,8,13)]
    nx=pw+16
    out.append(text(nx,17,f'{layout["hp"]} HP / {pw:.2f} x 128.5 mm',2.45,'start','font-weight="700"'))
    notes=layout.get('document_notes', model.get('document_notes', ['HISTORICAL PRESSURE STUDY / UNVERIFIED','All controls retained; all parts provisional.','8.5 mm knob; illustrated range 8-10 mm.','12 mm pot washer; rear tab span 12.5 mm.','Jack nut 8.7 mm assumed; rear 9 x 10.5 mm.','Body offset: 6 mm above / 4.5 below axis.','Numeric display size/digits unselected.','USB-C extender and cable routing unselected.','SD deferred; no v1 socket or cutout.','No front REC control is reserved.','Green L/R lenses: lit=PROCESS, off=dry.']))
    yy=23
    for line in notes:
        out.append(text(nx,yy,line,1.7,'start','font-weight="600"' if line==notes[0] else ''))
        yy+=4.15
    yy+=2
    out.append(text(nx,yy,'AUTOMATED REQUIRED-ITEM CHECKS',1.85,'start','font-weight="700"'));yy+=5
    for key,label in [('front','Visible faces'),('mounting','Faces + mounting washers'),('rear','Projected rear bodies'),('access','Hand / plug envelopes')]:
        d=diag['layers'][key]
        out.append(text(nx,yy,f'{label}: {d["required_overlap_count"]} overlaps, {d["required_out_of_panel_count"]} outside',1.7,'start'));yy+=4.3
    kinds=diag['required_inventory']
    out.append(text(nx,yy,f'Inventory: {kinds.get("pot",0)} pots / {kinds.get("encoder",0)} encoder / {diag["required_signal_jacks"]} jacks / {kinds.get("toggle",0)} toggles / {kinds.get("led",0)} LEDs',1.7,'start'));yy+=7
    for line in layout['notes']:
        # Notes are authored in compact lines so native SVG remains independently readable.
        out.append(text(nx,yy,line,1.7,'start','fill="#8f413c"' if 'FAIL' in line else ''));yy+=4.1
    out.append(text(nx,140,'Separate layers: rear / access / cable.',1.55,'start'))
    out.append(text(nx,144,'HP pitch 5.08 mm; width deduction 0.30 mm is illustrative.',1.45,'start'))
    out.append(text(nx,148,model.get('footer', 'Issue #44 sketch; final fit / parts / depth belong to #20.'),1.45,'start'))
    out.append('</svg>')
    return '\n'.join(out)+'\n'


def current_layouts_overview(stereo_model, mono_model):
    """Use the canonical panel geometry at the same physical scale, without diagnostic columns."""
    pairs = [(mono_model, '6hp-mono', 7, '6 HP Mono'),
             (stereo_model, '8hp-compact', 46, '8 HP Stereo')]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="95mm" height="148mm" viewBox="0 0 95 148">',
           '<title>Current T3K and ST3K front-panel studies</title>',
           '<desc>Same-scale current layouts with screw-mounted vertical PROG and two-digit PRESET displays. '
           'Cable fit and production cutouts are open.</desc>',
           SVG_DEFS, SVG_STYLE, '<rect width="95" height="148" fill="#f6f8fa"/>']
    for model, layout_id, x, variant in pairs:
        layout = next(item for item in model['layouts'] if item['id'] == layout_id)
        diag = diagnostic(model, layout)
        name = layout['panel_mark']['name']
        out.append(text(x + diag['panel_width_mm'] / 2, 7, f'{name} · {variant}', 2.5, extra='font-weight="700"'))
        out.append(panel_svg(model, layout, diag, x=x, y=13))
    out.append(text(47.5, 146, 'Screw-mounted PROG · Cable depth and unplugging pending.', 1.6))
    out.append('</svg>')
    return '\n'.join(out) + '\n'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model',type=Path,default=HERE/'layout.json')
    parser.add_argument('--output-dir',type=Path,default=HERE)
    args=parser.parse_args()
    raw=args.model.read_bytes()
    model=load_model(args.model)
    args.output_dir.mkdir(parents=True,exist_ok=True)
    output={'schema_version':1,'units':'mm','model_sha256':hashlib.sha256(raw).hexdigest(),
            'method':'2D envelope intersection; zero-clearance touching is not overlap; no z/depth fit proof.',
            'assumptions':model['assumptions'],'layouts':[]}
    if 'base_model' in json.loads(raw):
        base_path=args.model.parent/json.loads(raw)['base_model']
        output['base_model_sha256']=hashlib.sha256(base_path.read_bytes()).hexdigest()
    for layout in model['layouts']:
        d=diagnostic(model,layout)
        output['layouts'].append(d)
        (args.output_dir/(layout['id']+'.svg')).write_text(document(model,layout,d))
    (args.output_dir/'diagnostics.json').write_text(json.dumps(output,indent=2,sort_keys=True)+'\n')
    if args.model.resolve() == (HERE/'layout.json').resolve():
        mono_model = load_model(HERE/'mono-layout.json')
        (args.output_dir/'current-layouts.svg').write_text(current_layouts_overview(model, mono_model))
    for d in output['layouts']:
        print(f'{d["id"]}: {d["panel_width_mm"]:.2f} mm, {d["required_signal_jacks"]} jacks; front+hardware overlaps={d["layers"]["mounting"]["required_overlap_count"]}, rear overlaps={d["layers"]["rear"]["required_overlap_count"]}')


if __name__=='__main__':
    main()
