#!/usr/bin/env python3
"""Draw the native product floorplan in panel coordinates, colored by schematic circuit."""
import argparse
from collections import defaultdict
from html import escape
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
PRODUCTS = (
    ("mono-v1-io", "euT3K Mono I/O", 34),
    ("processor", "Shared Processing", 94),
    ("stereo-v1-io", "euT3Ks Stereo I/O", 154),
)
COLORS = {
    "CV / control": "#4fb5a1",
    "Audio": "#e8bc66",
    "Preset / display": "#b9aaf4",
    "Power / reference": "#6ba9ed",
    "Bypass / FX": "#ef9297",
    "Mates / support": "#e0e7ec",
}
FOOTPRINT = re.compile(r"^\t\(footprint .*?^\t\)", re.M | re.S)
NUMBER = r"-?\d+(?:\.\d+)?"

def circuit(sheet, ref):
    if ref in {"J1", "J2", "J3", "J30", "H101", "H102"}:
        return "Mates / support"
    sheet = sheet.lower()
    if "bypass" in sheet or "byp." in sheet or sheet.startswith("fx"):
        return "Bypass / FX"
    if "audio" in sheet:
        return "Audio"
    if any(word in sheet for word in ("preset", "display", "guarded input", "sel", "plug detection", "panel id")):
        return "Preset / display"
    if any(word in sheet for word in ("supply", "rail", "reference", "power")):
        return "Power / reference"
    return "CV / control"

def pcb_outline(source, offset):
    edges = []
    for graphic in re.findall(r"^\t\(gr_line(?: [^\n]*|\n.*?^\t\))", source, re.M | re.S):
        if '(layer "Edge.Cuts")' not in graphic:
            continue
        a = re.search(rf"\(start ({NUMBER}) ({NUMBER})\)", graphic)
        b = re.search(rf"\(end ({NUMBER}) ({NUMBER})\)", graphic)
        edges.append([tuple(map(float, a.groups())), tuple(map(float, b.groups()))])
    if len(edges) != 8:
        raise ValueError(f"Expected the perimeter and local PROG relief, got {len(edges)} edges")
    path = [edges[0][0], edges.pop(0)[1]]
    while edges:
        i, edge = next((i, edge) for i, edge in enumerate(edges) if path[-1] in edge)
        other = edge[1] if edge[0] == path[-1] else edge[0]
        path.append(other)
        edges.pop(i)
    assert path[0] == path[-1]
    return " ".join(f"{x - 114 + offset:.3f},{y + 2:.3f}" for x, y in path)

def draw_board(source, label, offset):
    out = [f'<text x="{offset}" y="19" text-anchor="middle" class="board">{escape(label)}</text>',
           f'<polygon points="{pcb_outline(source, offset)}" fill="#22373c" stroke="#789398" stroke-width=".26"/>']
    labels = []
    by_color = defaultdict(list)
    for match in FOOTPRINT.finditer(source):
        fp = match.group()
        at = re.search(rf"^\t\t\(at ({NUMBER}) ({NUMBER})(?: ({NUMBER}))?\)", fp, re.M)
        ref = re.search(r'\(property "Reference" "([^"]+)"', fp).group(1)
        sheet = re.search(r'\(sheetname "([^"]+)"', fp)
        cat = circuit(sheet.group(1) if sheet else "", ref)
        x, y = float(at[1])-114+offset, float(at[2])+2
        angle = float(at[3] or 0)
        color = COLORS[cat]
        if ref in {"J1", "J2", "J3"}:
            size = 14.2 if ref == "J1" else 9.12
            out.append(f'<rect x="{-size/2}" y="-2.49" width="{size}" height="4.98" rx=".65" '
                       f'fill="{color}" transform="translate({x} {y}) rotate({-angle})"/>')
            labels.append(f'<text x="{x}" y="{y+.72}" class="mate" text-anchor="middle">{ref}</text>')
        elif ref == "J30":
            for dx in (-10.16, 10.16):
                start = offset + dx - 2.6
                out.append(f'<rect x="{start}" y="{y-2.54}" width="5.2" height="53.34" rx=".5" '
                           'fill="none" stroke="#d2dde2" stroke-width=".3" stroke-dasharray=".8 .55"/>')
            labels.append(f'<text x="{offset}" y="{y+24}" fill="#e0e7ec" class="seed" text-anchor="middle">Seed3</text>')
        elif ref in {"H101", "H102"}:
            out.append(f'<circle cx="{x}" cy="{y}" r="2.95" fill="none" stroke="{color}" '
                       'stroke-width=".34" stroke-dasharray=".7 .5"/>')
        elif fp.startswith('\t(footprint "'):
            mech = bool(re.search(r'\(attr through_hole\b', fp))
            width = 2.60 if mech or ref.startswith("U") else 1.12
            height = 2.60 if mech or ref.startswith("U") else .72
            by_color[color].append(f'<rect x="{-width/2}" y="{-height/2}" width="{width}" height="{height}" '
                                   f'rx=".22" transform="translate({x:.3f} {y:.3f}) rotate({-angle:g})">'
                                   f'<title>{escape(ref)} · {escape(sheet.group(1) if sheet else cat)}</title></rect>')
    for color, items in by_color.items():
        out.extend([f'<g fill="{color}">', *items, '</g>'])
    return "\n".join([*out, *labels])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "product-floorplan.svg")
    args = parser.parse_args()
    base = HERE.parents[2] / "hardware/eurorack"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="1038" viewBox="0 0 190 173">',
           '<rect width="190" height="173" fill="#15262a"/>',
           '<style>text{font-family:Arial,sans-serif}.board{font-size:3.35px;fill:#edf4f7;font-weight:700}.mate{font-size:1.85px;fill:#15262a;font-weight:700}.seed{font-size:2.3px}.meta{font-size:2.7px;fill:#cedde1}</style>',
           '<text x="8" y="9" fill="#edf4f7" font-size="5" font-weight="700">Product PCB floorplan</text>']
    for project, label, offset in PRODUCTS:
        source = (base / project / f"t3k-euro-{project}.kicad_pcb").read_text()
        svg.append(draw_board(source, label, offset))
    for i, (name, color) in enumerate(COLORS.items()):
        x, y = 9 + i % 3 * 62, 156.5 + i // 3 * 5
        svg.extend([f'<circle cx="{x}" cy="{y-1}" r=".85" fill="{color}"/>',
                    f'<text x="{x+2.5}" y="{y}" class="meta">{escape(name)}</text>'])
    svg.extend(['<text x="8" y="169" class="meta">Front projection of both faces. Footprint markers show placement centers. J1–J3 and the PCB edges are to scale.</text>', '</svg>'])
    args.output.write_text("\n".join(svg) + "\n")

if __name__ == "__main__":
    main()
