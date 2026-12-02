from argparse import ArgumentParser
from html import escape
from pathlib import Path
import json


parser = ArgumentParser(description='Draw the Processor I/O-face courtyard comparison.')
parser.add_argument('census', type=Path)
parser.add_argument('output', type=Path)
args = parser.parse_args()
data = json.loads(args.census.read_text())
parts = data['boards']['Processor']
sizes = data['dimensions']

# Same I/O-facing board bounds and reserves as the Processor study.
x_origin, y_origin = 100.0, 30.0
x_panel = [86, 363, 640]
y_panel = 132
scale = 4.15
prog = (120.1, 35.0, 128.0, 49.5)
text_color = '#20262e'
fixed_color = '#455f79'
pad_color = '#c68b34'
prog_color = '#c25663'
amplifier_color = '#007a87'
passive_color = '#4b855d'

front_passives = {
    ref for ref, part in parts.items()
    if part['face'] == 'F' and (
        part['library'] == 'Resistor_THT'
        or part['library'] == 'Capacitor_THT' and 'C_Disc' in part['footprint']
    )
}


def sentence(x, y, content, size=14, weight='normal', fill=text_color):
    return (
        f'<text x="{x}" y="{y}" font-family="Avenir Next, Arial, sans-serif" '
        f'font-size="{size}" fill="{fill}" font-weight="{weight}">{escape(content)}</text>'
    )


def rect(x, y, w, h, fill, extra=''):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" {extra}/>'


def board_rect(offset, box, color, extra=''):
    left, top, right, bottom = box
    return rect(offset+(left-x_origin)*scale, y_panel+(top-y_origin)*scale,
                (right-left)*scale, (bottom-top)*scale, color, extra)


def shrink_at_center(box, package):
    left, top, right, bottom = box
    cx, cy = (left+right)/2, (top+bottom)/2
    w, h = sizes[package]
    if (right-left > bottom-top) != (w > h):
        w, h = h, w
    return cx-w/2, cy-h/2, cx+w/2, cy+h/2


def draw_face(offset, title, subtitle, area, replacements):
    board = [
        sentence(offset-35, 92, title, 17, 'bold'),
        sentence(offset-35, 115, subtitle, 12),
        board_rect(offset, (100,30,128,143), '#edf2f5', 'stroke="#5b6976" stroke-width="1.2"'),
        board_rect(offset, (100.5,30.5,127.5,142.5), 'none', 'stroke="#8997a3" stroke-width="0.7" stroke-dasharray="3 2"'),
        board_rect(offset, prog, prog_color, 'fill-opacity="0.46"'),
    ]
    for part in parts.values():
        if part['face'] == 'B':
            for left, top, right, bottom in part['pads']:
                relief = (left-0.15, top-0.15, right+0.15, bottom+0.15)
                board.append(board_rect(offset, relief, pad_color, 'fill-opacity="0.62"'))

    for ref, part in parts.items():
        if part['face'] != 'F' or not part['box']:
            continue
        box = part['box']
        replacement = replacements.get(ref)
        if replacement:
            board.append(board_rect(offset, box, 'none', 'stroke="#738193" stroke-width="0.7" stroke-dasharray="2.5 2"'))
            box = shrink_at_center(box, replacement)
        color = amplifier_color if ref == 'U20' else passive_color if replacement else fixed_color
        board.append(board_rect(offset, box, color, 'fill-opacity="0.85"'))

    board += [sentence(offset-21, 625, area, 15, 'bold')]
    return board


drawing = [
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 716" role="img" aria-labelledby="title desc">',
    '<title id="title">6 HP Processor v1 I/O face courtyard trials</title>',
    '<desc id="desc">Three analytical screens comparing present footprints, replacing the audio amplifier with SOIC-8, and replacing selected passives with smaller hand-solderable footprints. The board and other footprints retain their positions.</desc>',
    '<rect width="840" height="716" fill="#fafbfc"/>',
    sentence(32, 38, '6 HP Processor v1 · I/O-facing courtyard trials', 25, 'bold'),
    sentence(32, 61, 'Same 28 × 113 mm board, connector positions and 0.5 mm edge reserve. Main baseline c5a6371.', 13),
]
drawing += draw_face(x_panel[0], 'Captured placement', 'Audio amplifier in DIP-8', '1,459.3 mm² free', {})
drawing += draw_face(x_panel[1], 'SOIC-8 audio amplifier', 'U20 at the same courtyard center', '1,524.7 mm² free', {'U20':'SOIC8'})
compact = {'U20':'SOIC8', **{ref:'R0603' if ref.startswith('R') else 'C0805' for ref in front_passives}}
drawing += draw_face(x_panel[2], 'SOIC-8 + compact passives', '14 × 0603 R and 4 × 0805 C trial sites', '1,924.9 mm² free', compact)

for x, fill, label in (
    (32, fixed_color, 'Fixed courtyard'),
    (179, pad_color, 'Opposite pad access'),
    (347, prog_color, 'PROG projection'),
    (500, amplifier_color, 'U20 amplifier'),
    (647, passive_color, 'Compact passives'),
):
    drawing += [rect(x, 647, 14, 14, fill), sentence(x+22, 658, label, 13)]
drawing += [
    sentence(32, 691, 'Dashed part outlines mark previous courtyards. Each layout has zero 10.7 × 10.7 mm relay pockets.', 13),
    '</svg>',
]
args.output.write_text('\n'.join(drawing)+'\n')
