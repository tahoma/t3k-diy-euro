#!/usr/bin/env python3
"""Generate the unpowered 10 mm front-panel fit coupons and their 1:1 drill sheet."""

from dataclasses import dataclass
from pathlib import Path


HERE = Path(__file__).resolve().parent
TOP = 7.0  # Crop origin in product faceplate coordinates.


@dataclass(frozen=True)
class Hole:
    label: str
    x: float
    y: float
    width: float
    height: float
    plated: bool = False


@dataclass(frozen=True)
class Part:
    label: str
    x: float
    y: float
    kind: str
    inverted: bool = False


@dataclass(frozen=True)
class Coupon:
    width: float
    bottom: float
    parts: tuple[Part, ...]
    mounts: tuple[tuple[float, float], ...]


COUPONS = {
    "mono": Coupon(
        30.18, 127.0,
        (Part("PRESET", 23.18, 25.9, "encoder", True),
         Part("LOW", 23.18, 40.2, "pot"),
         Part("PRESET CV", 15.09, 117.1, "jack")),
        ((4.5, 22), (4.5, 57), (25.68, 57), (4.5, 107), (25.68, 107)),
    ),
    "stereo": Coupon(
        40.34, 55.0,
        (Part("PRESET", 33.34, 25.0, "encoder"),
         Part("OUTPUT", 33.34, 43.0, "pot"),
         Part("PRESET CV", 20.17, 25.9, "jack")),
        ((4.5, 19), (36.5, 11), (4.5, 50), (25.5, 50)),
    ),
}

# Front view, relative to the shaft or socket. The elongated finished holes allow
# for the vendor's rectangular tabs and flat terminals, including the slot radii.
IO_HOLES = {
    "encoder": (
        Hole("D", -2.5, -7, 1.2, 1.2, True), Hole("E", 2.5, -7, 1.2, 1.2, True),
        Hole("A", -2.5, 7.5, 1.2, 1.2, True), Hole("C", 0, 7.5, 1.2, 1.2, True),
        Hole("B", 2.5, 7.5, 1.2, 1.2, True),
        Hole("TAB1", -4.7, 0, 2.2, 3.1, True), Hole("TAB2", 4.7, 0, 2.2, 3.1, True),
    ),
    "pot": (
        Hole("1", -2.5, 7.5, 1.1, 1.1, True), Hole("2", 0, 7.5, 1.1, 1.1, True),
        Hole("3", 2.5, 7.5, 1.1, 1.1, True),
        Hole("TAB1", -4.8, 0, 2.5, 1.5, True), Hole("TAB2", 4.8, 0, 2.5, 1.5, True),
    ),
    "jack": (
        Hole("TIP", 0, -4.92, 1.8, 0.9, True), Hole("NC", 0, 3.38, 1.8, 0.9, True),
        Hole("SLEEVE", 0, 6.48, 1.6, 0.9, True), Hole("RELIEF", 0, 0, 3.6, 3.6),
    ),
}

PANEL_DRILLS = {"encoder": 7.5, "pot": 7.5, "jack": 6.4}


def holes_for(coupon, faceplate):
    for x, y in coupon.mounts:
        yield Hole("M3", x, y - TOP, 3.2, 3.2)
    for part in coupon.parts:
        if faceplate:
            diameter = PANEL_DRILLS[part.kind]
            yield Hole(part.label, part.x, part.y - TOP, diameter, diameter)
            continue
        direction = -1 if part.inverted else 1
        for hole in IO_HOLES[part.kind]:
            yield Hole(hole.label, part.x + direction * hole.x, part.y - TOP + direction * hole.y,
                       hole.width, hole.height, hole.plated)


def board_text(title, coupon, faceplate):
    height = coupon.bottom - TOP
    result = [f'''(kicad_pcb
  (version 20260206)
  (generator "t3k_coupon")
  (general (thickness 1.6))
  (paper "A4")
  (title_block (title "{title}") (rev "A") (comment 1 "Unpowered mechanical fit coupon"))
  (layers
    (0 "F.Cu" signal) (2 "B.Cu" signal)
    (5 "F.SilkS" user "F.Silkscreen") (7 "B.SilkS" user "B.Silkscreen")
    (1 "F.Mask" user) (3 "B.Mask" user)
    (17 "Dwgs.User" user "User.Drawings") (25 "Edge.Cuts" user)
  )
  (setup (pad_to_mask_clearance 0))
  (gr_rect (start 20 20) (end {20 + coupon.width:g} {20 + height:g})
    (stroke (width 0.05) (type solid)) (fill none) (layer "Edge.Cuts"))''']
    for index, hole in enumerate(holes_for(coupon, faceplate), 1):
        x, y = hole.x + 20, hole.y + 20
        round_hole = hole.width == hole.height
        ring = 0.35 if hole.plated else 0
        drill = f'{hole.width:g}' if round_hole else f'oval {hole.width:g} {hole.height:g}'
        pad_type = 'thru_hole' if hole.plated else 'np_thru_hole'
        pad_name = hole.label if hole.plated else ''
        shape = 'circle' if round_hole else 'oval'
        result.append(f'''  (footprint "FitCoupon_{index}" (layer "F.Cu") (at {x:g} {y:g})
    (attr exclude_from_pos_files exclude_from_bom)
    (pad "{pad_name}" {pad_type} {shape} (at 0 0)
      (size {hole.width+2*ring:g} {hole.height+2*ring:g}) (drill {drill}) (layers "*.Cu" "*.Mask"))
  )''')
    if not faceplate:
        for label, cy, width in (("J1", 13.0, 27.0), ("J2", 116.0, 20.5)):
            if cy + 4 > coupon.bottom:
                continue
            y = 20 + cy - TOP
            result.append(f'''  (gr_rect (start {20 + (coupon.width-width)/2:g} {y-4:g})
    (end {20 + (coupon.width+width)/2:g} {y+4:g})
    (stroke (width 0.12) (type dash)) (fill none) (layer "Dwgs.User"))
  (gr_text "{label} reservation, projection" (at {20+coupon.width/2:g} {y:g})
    (layer "Dwgs.User") (effects (font (size 0.8 0.8) (thickness 0.12))))''')
    for part in coupon.parts:
        # Label on the drawing layer so the production drill geometry is clear.
        result.append(f'''  (gr_text "{part.label}" (at {20+part.x:g} {20+part.y-TOP-4.6:g})
    (layer "Dwgs.User") (effects (font (size 0.8 0.8) (thickness 0.12))))''')
    return '\n'.join(result + [')', ''])


def svg_hole(hole):
    x, y, w, h = hole.x, hole.y, hole.width, hole.height
    color = '#185d85' if hole.plated else '#142735'
    tick = 0.26 if min(w, h) > 2 else 0.15
    return (f'<rect x="{x-w/2:g}" y="{y-h/2:g}" width="{w:g}" height="{h:g}" '
            f'rx="{min(w,h)/2:g}" fill="white" stroke="{color}" stroke-width="0.14"/>'
            f'<path d="M{x-tick:g} {y:g} h{2*tick:g} M{x:g} {y-tick:g} v{2*tick:g}" '
            f'stroke="{color}" stroke-width="0.10"/>')


def svg_text(x, y, value, size=2.5, bold=False, center=False):
    weight = ' font-weight="bold"' if bold else ''
    anchor = ' text-anchor="middle"' if center else ''
    return f'<text x="{x:g}" y="{y:g}" font-size="{size:g}"{weight}{anchor}>{value}</text>'


def drill_sheet():
    page = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="215.9mm" height="279.4mm" '
        'viewBox="0 0 215.9 279.4">',
        '<rect width="215.9" height="279.4" fill="white"/>',
        '<g fill="#142735" font-family="sans-serif">',
        svg_text(12, 17, 'T3K · 10 mm front-panel fit coupon', 6, True),
        svg_text(12, 25, 'Drill sheet · revision A · front view of both plates'),
        svg_text(12, 31, 'Print at actual size (100%). Verify the 50 mm line before marking stock.'),
    ]
    for name, x_offsets in (("mono", (12, 57)), ("stereo", (107, 162))):
        coupon = COUPONS[name]
        height = coupon.bottom - TOP
        for x, faceplate in zip(x_offsets, (True, False)):
            layer = 'FACEPLATE' if faceplate else 'I/O PCB'
            page.append(f'<g transform="translate({x} 48)">')
            page.append(svg_text(0, -3, f'{name.upper()} · {layer}', 2.55, True))
            page.append(f'<rect width="{coupon.width:g}" height="{height:g}" '
                        'fill="#eef3f6" stroke="#142735" stroke-width="0.2"/>')
            if not faceplate:
                for label, y, width in (("J1", 13, 27), ("J2", 116, 20.5)):
                    if y + 4 > coupon.bottom:
                        continue
                    page.append(f'<rect x="{(coupon.width-width)/2:g}" y="{y-TOP-4:g}" '
                                f'width="{width:g}" height="8" fill="none" stroke="#74869a" '
                                'stroke-width="0.15" stroke-dasharray="0.9 0.5"/>')
                    page.append(svg_text((coupon.width-width)/2 + 0.8, y-TOP+0.7, label, 1.7))
            page.extend(svg_hole(hole) for hole in holes_for(coupon, faceplate))
            for part in coupon.parts:
                label_offset = 8.0 if faceplate else (7.0 if part.kind == 'jack' else 2.6)
                page.append(svg_text(part.x, part.y - TOP - label_offset, part.label, 1.6, center=True))
            page.append(svg_text(0, height+4, f'{coupon.width:g} × {height:g} mm', 2.25))
            page.append('</g>')

    page += [svg_text(108, 119, 'PRESET spacer · front view', 2.55, True),
             svg_text(108, 124, '2.5 mm thick · optional key relief below'),
             '<g transform="translate(120 136)">',
             '<rect x="-6" y="-5.5" width="12" height="14" fill="#e2ebf0" '
             'stroke="#142735" stroke-width="0.2"/>',
             svg_hole(Hole('bushing', 0, 0, 7.5, 7.5)), svg_hole(Hole('key', 0, 6, 2.6, 2.6)),
             '</g>', svg_text(132, 134, 'Ø7.5 shaft bushing opening'),
             svg_text(132, 141, 'Ø2.6 at 6 mm from shaft axis'),
             svg_text(108, 150, 'Key relief faces up on Mono and down on Stereo.'),
             svg_text(108, 155, 'Check against the delivered encoder before cutting.'),
             svg_text(12, 191, 'Both plates 1.6 mm · Ø3.2 standoff holes · 10 mm faceplate-to-I/O spacing', 2.7),
             svg_text(12, 197, 'Dashed rectangles are J1/J2 projections on the I/O drawing only.'),
             svg_text(12, 203, 'Blue outlines are plated holes or slots. Use the KiCad board for fabrication.'),
             svg_text(12, 209, 'For hand drilling, use the sheet for center marks and check the actual terminals.'),
             '<path d="M12 226 h50 M12 224 v4 M62 224 v4" fill="none" stroke="#142735" stroke-width="0.25"/>',
             svg_text(12, 233, '50 mm print scale'), '</g>', '</svg>', '']
    return '\n'.join(page)


def main():
    for name, coupon in COUPONS.items():
        for faceplate in (True, False):
            layer = 'faceplate' if faceplate else 'io'
            (HERE / f'{name}-{layer}.kicad_pcb').write_text(
                board_text(f'T3K {name} {layer} fit coupon', coupon, faceplate))
    (HERE / 'fit-coupon-drill-sheet.svg').write_text(drill_sheet())


if __name__ == '__main__':
    main()
