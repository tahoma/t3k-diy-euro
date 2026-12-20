"""Print all-jack and all-knob 4 HP / 22 HP comparisons using draw.py's registration checks."""
from dataclasses import dataclass
from itertools import combinations
from math import hypot

from draw import (A, B, FACE, HEAD, INK, LINE, PDF, R, SUB, TYPE,
                  WHITE, Box, Control, Sheet, check_fields, export, scale_bar, size,
                  slots, type_samples)


@dataclass(frozen=True)
class Bank:
    code: str
    rows: int
    pitch: float
    title: str
    caption: str

    @property
    def jack(self):
        return self.code.startswith('J')

    @property
    def double(self):
        return self.code in ('J14', 'K16', 'K18')

    @property
    def large(self):
        return self.code in ('K6', 'K7', 'K8')

    @property
    def radius(self):
        return 4 if self.jack else (6 if self.large else R)

    @property
    def color(self):
        return B if self.double else A

    def points(self):
        for i in range(self.rows):
            v = 54+(i-(self.rows-1)/2)*self.pitch
            if self.code == 'J9':
                yield 9.5, v, 'IN' if not i else f'OUT {i}'
            elif self.code == 'J10':
                yield (6.5 if i%2 else 12.5), v, ('OUT ' if i%2 else 'IN ')+str(i//2+1)
            elif self.code == 'T8':
                yield (5 if i%2 else 14), v, f'TRIM {i+1}'
            elif self.double:
                labels = ('OUT ', 'IN ') if self.jack else ('B', 'A')
                for u, name in zip((4.75, 14.25), labels):
                    yield u, v, name+str(i+1)
            elif self.large:
                if self.code == 'K8':
                    yield 6.5, v, f'CH {i+1}'
                else:
                    yield 9.5, v, ('RATE', 'DEPTH', 'SHAPE', 'PHASE', 'OFFSET', 'LEVEL', 'MIX')[i]

    def controls(self, wide):
        # Rotate CCW so portrait numbering advances left to right in 1U.
        for u, v, name in self.points():
            r = self.radius
            if wide:
                x, y = v+1.70, 29.325-u
                lo, hi = ((3+HEAD, y-r-.5) if u > 9.5 else (y+r+.5, 36.65-HEAD))
                end_center = 1.70 + 54 - (self.rows-1)*self.pitch/2
                field = Box(x, (lo+hi)/2, min(self.pitch-.30, 2*(end_center-1)), hi-lo)
            else:
                x, y = u+.50, v+10.25
                if self.code in ('J10', 'K8', 'T8'):
                    lo, hi = ((1, x-r-.5) if u > 9.5 else (x+r+.5, 19))
                    field = Box((lo+hi)/2, y, hi-lo, self.pitch-.3)
                else:
                    field = Box(x, y+self.pitch/2, 8.50 if self.double else 18, self.pitch-2*r-1)
            yield Control(x, y, r, self.jack, name, field)

    def envelopes(self, u, v):
        """Physical housing bounds, then PCB courtyard or compact nut bounding box."""
        if self.code == 'J14':
            return Box(u, v-.75, 9, 10.5), Box(u, v+.775, 10.5, 13.95)
        if self.jack:
            # Tip points out, sleeve lug points in on the staggered column.
            side = 1 if u <= 9.5 else -1
            return Box(u-.75*side, v, 10.5, 9), Box(u+.775*side, v, 13.95, 10.5)
        if self.large:
            return Box(u+.825, v, 11.35, 9.5), Box(u+1.775, v, 13.75, 12.82)
        return Box(u, v, 6.71, 6.78), Box(u, v, 2*R, 2*R)


JACKS = (
    Bank('J9', 9, 12, '9 straight', 'Nine jacks at 12 mm pitch leave 4.00 mm between Ø8 plugs.'),
    Bank('J10', 10, 10.75, '10 staggered', 'Ten jacks with a 6 mm offset leave 4.31 mm between plugs.'),
    Bank('J14', 7, 15, '14 trial', 'Fourteen bodies fit. Their PCB courtyards overlap by 1.00 mm.'),
)
KNOBS = (
    Bank('K7', 7, 15.50, '7 named', 'Seven Alpha knobs leave 7.00 mm between Ø8.5 grips.'),
    Bank('K8', 8, 13.25, '8 numbered', 'Eight Alpha knobs leave 4.75 mm between grips.'),
    Bank('K16', 8, 13.50, '16 trims', 'Sixteen Bourns trims leave about 2.31 mm between grip sweeps.'),
)
REACH = (
    Bank('K6', 6, 18, '6 spaced', 'Six Alpha knobs leave 2.00 mm between Ø16 finger zones.'),
    Bank('T8', 8, 13.50, '8 staggered', 'Eight Bourns trims at a 9 mm offset clear Ø16 zones by 0.22 mm.'),
    Bank('K18', 9, 12.30, '18 trial', 'Eighteen trims leave only 2.13 mm of label height on 4 HP.'),
)
ALL = JACKS+KNOBS+REACH
DEST = PDF.with_name('dual-format-banks.pdf')


def clearance(rectangles):
    """Signed axis-aligned edge margin and worst pairwise separating axis."""
    edge = min(min(b.x-b.w/2, 19-b.x-b.w/2, b.y-b.h/2, 108-b.y-b.h/2) for b in rectangles)
    pair = min(max(abs(a.x-b.x)-(a.w+b.w)/2, abs(a.y-b.y)-(a.h+b.h)/2)
               for a, b in combinations(rectangles, 2))
    return edge, pair


def review(bank):
    upright, turned = (list(bank.controls(w)) for w in (False, True))
    assert len(upright) == len(turned) == int(bank.code[1:])
    for a, b in zip(upright, turned):
        assert a.label == b.label
        assert abs((a.y-64.25)-(b.x-55.7)) < 1e-6
        assert abs((10-a.x)-(b.y-19.825)) < 1e-6
    distance = min(hypot(a.x-b.x, a.y-b.y) for a, b in combinations(upright, 2))
    grip = 8 if bank.jack else (8.5 if bank.large else 7.19)
    print(f'{bank.code}  nearest centers {distance:.3f}, grip or plug gap {distance-grip:.3f}')
    for wide, group in enumerate((upright, turned)):
        margin = check_fields(group, wide)
        f = group[0].field
        print(f'  {1 if wide else 3}U  field {f.w:.3f} × {f.h:.3f}, ink to hardware ≥ {margin:.3f}')
    bodies, reserves = zip(*(bank.envelopes(u, v) for u, v, _ in bank.points()))
    assert min(clearance(bodies)) > 0
    edge, pair = clearance(reserves)
    if bank.code == 'J14':
        assert abs(edge+.5) < 1e-6 and abs(pair+1) < 1e-6
        print('  REJECT unchanged J14 footprint. Body-only trial.')
    else:
        assert min(edge, pair) > 0
    print(f'  PCB envelope to edge {edge:+.3f}, to neighbor {pair:+.3f}')


def panel(s, bank, wide, x, y):
    w, h = size(wide)
    s.group(x, y, props=f'id="{bank.code}-{int(wide)}"')
    s.rect(0, 0, w, h, FACE, .32)
    for sx, sy in slots(wide):
        s.rect(sx-2.7, sy-1.6, 5.4, 3.2, WHITE, 1.6)
    for i, c in enumerate(bank.controls(wide)):
        s.hardware(c, bank.large, -90 if wide else 0, i)
        s.ink(c)
    s.end()


def fronts(page, title, banks, name):
    footer = ('The Ø16 finger zones are a spacing guide. The staggered knobs sit near the panel edges, so test them beside other modules.'
              if page == 3 else
              'Print at 100% on US Letter. Rotate the board a quarter turn counterclockwise to read the channels from left to right in 1U.')
    s = Sheet(page, title, footer, 'ACTUAL SIZE', pages=4)
    scale_bar(s)
    s.line(14, 31, 265.4, 31, LINE)
    s.text(14, 38.4, '3U   /   4 HP', 4.45, bold=True)
    s.text(120, 38.4, '20.00 × 128.50', 3.7, SUB, 'end')
    s.text(136, 38.4, 'Intellijel 1U   /   22 HP', 4.45, bold=True)
    s.text(265.4, 38.4, '111.40 × 39.65', 3.7, SUB, 'end')
    s.line(128, 34, 128, 191.5, LINE)
    for i, bank in enumerate(banks):
        cx, yy = 29.5+i*37.5, 43+i*51.25
        s.text(cx, 48.8, bank.title, 4.1, bank.color, 'middle', True)
        panel(s, bank, False, cx-10, 53.6)
        s.text(cx, 190.0, f'{bank.pitch:g} mm step', 3.45, SUB, 'middle')
        panel(s, bank, True, 145, yy)
        s.text(200.7, yy+45.45, bank.caption, 3.60, bank.color, 'middle', True)
    return s.save(name)


def rear(s, bank, u, v):
    """Look through the plate from the front. Pin positions are schematic."""
    body, boundary = bank.envelopes(u, v)
    s.rect(body.x-body.w/2, body.y-body.h/2, body.w, body.h, '#24635e', .22)
    if bank.jack:
        s.disk(u, v, 1.8, '#eef5f5')
        for off, length in [(-4.92, 2.4), (3.38, 2.4), (6.48, 2.2)]:
            vertical = bank.double
            x = u if vertical else u+off*(1 if u <= 9.5 else -1)
            y = v+off if vertical else v
            dx, dy = (length, 1.5) if vertical else (1.5, length)
            s.rect(x-dx/2, y-dy/2, dx, dy, '#ffcf79', .75)
            dx, dy = (1.8, .90) if vertical else (.90, 1.8)
            s.rect(x-dx/2, y-dy/2, dx, dy, '#0e323a', .45)
        s.rect(boundary.x-boundary.w/2, boundary.y-boundary.h/2, boundary.w, boundary.h,
               'none', 0, 'stroke="#91f3da" stroke-width=".14" stroke-dasharray=".7 .38"')
    else:
        # Front view of the rear hex with its flats facing the board edges.
        s.put(f'<path d="M{u} {v-R} l{R*3**.5/2} {R/2} v{R} l{-R*3**.5/2} {R/2} '
              f'l{-R*3**.5/2} {-R/2} v{-R} Z" fill="#c2d2d2" fill-opacity=".55"/>')
        s.disk(u, v, 3.175, '#234b50')
        s.disk(u, v, R, 'none', '#a4f9ed', .14, 'stroke-dasharray=".63 .3"')
        for dx, dy in ((-2.54, 0), (2.54, 0), (0, -2.54)):
            s.disk(u+dx, v+dy, .40, '#ffcf79')


def detail(s, x, bank, rows):
    # Crop at the halfway planes between successive rows for a clean repeat.
    span = bank.pitch*rows + (1 if bank.code == 'J14' else 0)
    start = 54-bank.rows*bank.pitch/2
    centers = list(bank.points())[:rows*(2 if bank.double else 1)]
    cy = 85
    y = cy-span
    left = x+1
    s.text(x+21, 47, 'PATCHED FACE' if bank.jack else 'FACE', 3, SUB, 'middle', True, .20)
    s.text(x+62, 47, 'PCB THROUGH PANEL', 3, SUB, 'middle', True, .20)
    s.group(left, y, 2)
    s.rect(0, 0, 20, span, FACE)
    for i, c in enumerate(list(bank.controls(False))[:len(centers)]):
        s.group(0, -10.25-start)
        if c.jack:
            s.disk(c.x, c.y, 4, '#b8c9ce')
            s.disk(c.x, c.y, 3.68, '#3b505d')
            s.disk(c.x, c.y, 3.20, 'none', '#879ca5', .28, 'stroke-dasharray=".22 .4"')
            s.disk(c.x, c.y, 2.64, '#1d2f39')
            s.disk(c.x, c.y, 1.55, '#718893')
        else:
            s.hardware(c, False, 0, i)
            s.disk(c.x, c.y, R, 'none', WHITE, .11, 'stroke-dasharray=".52 .34"')
        f = c.field
        # For bottom labels the last line is beyond the half-pitch crop.
        if f.y-start-10.25+1.10 < span:
            s.ink(c)
        s.end()
    s.end()
    s.group(left+42, y, 2)
    s.rect(0, 0, 19, span, '#10373c')
    for u, v, _ in centers:
        rear(s, bank, u, v-start)
    if bank.code == 'J14':
        for _, v, _ in centers[::2]:
            for dx, width in ((-.5, .50), (9, 1), (19, .50)):
                s.rect(dx, v-start-6.2, width, 13.95, '#fc743f', 0, 'fill-opacity=".85"')
    s.end()


def limits():
    s = Sheet(4, 'What sets the spacing?',
              'Nominal geometry only. Check the nut driver, plug boots, collar screws and finger access with real hardware before committing to a board.',
              'DETAILS  2×', pages=4)
    s.text(265.4, 25, 'Matching front and rear details, viewed from the front', 3.65, SUB, 'end')
    s.line(14, 31, 265.4, 31, LINE)
    items = [
        (JACKS[1], 3, '10 staggered jacks', '4.31 mm between Ø8 plugs',
         ['Turn alternate jacks 180° so the sleeve pins',
          'point inward. The 6 mm sideways offset raises',
          'the diagonal pitch to 12.31 mm.',
          'Dashed outlines show the PCB courtyards.',
          'They clear each other by 0.25 mm and the',
          'nearest board edge by 0.30 mm.']),
        (JACKS[2], 2, '14 jacks in two columns', '1.50 mm between Ø8 plugs',
         ['Two 9 mm housings fit with a 0.50 mm gap',
          'and 0.25 mm at each board edge. Their PCB',
          'courtyards require 21 mm across a 19 mm board.',
          'Orange shows 1.00 mm of overlap and 0.50 mm',
          'beyond each edge. This needs a measured trial',
          'and a different footprint before layout.']),
        (KNOBS[2], 2, '16 compact trims', '2.31 mm between grip sweeps',
         ['Each Ø7 collar has an estimated Ø7.19 sweep',
          'on its shaft. The metal nuts take more space.',
          'Dashed circles show their Ø9.17 corner sweep.',
          'The nuts clear each other by 0.33 mm at worst',
          'clocking. Turn rear flats toward the PCB edges.',
          'Reserve this grid for occasional adjustment.'])
    ]
    for i, (bank, rows, heading, result, lines) in enumerate(items):
        x = 14 + i*85.2
        if i:
            s.line(x-2.2, 36, x-2.2, 189, LINE)
        s.text(x+41, 40, heading, 4.5, bank.color, 'middle', True)
        detail(s, x, bank, rows)
        s.text(x+1, 128, result, 4.45, bank.color, bold=True)
        for j, line in enumerate(lines):
            s.text(x+1, 137+j*5.8+(3 if j>=3 else 0), line, 3.47, SUB)
        f, g = next(bank.controls(False)).field, next(bank.controls(True)).field
        s.line(x+1, 174, x+79.5, 174, LINE)
        s.text(x+1, 180, '4 HP lettering', 3.47, INK, bold=True)
        s.text(x+78.8, 180, f'{f.w:.2f} × {f.h:.2f} mm', 3.47, INK, 'end')
        s.text(x+1, 187, '22 HP lettering', 3.47, INK, bold=True)
        s.text(x+78.8, 187, f'{g.w:.2f} × {g.h:.2f} mm', 3.47, INK, 'end')
    return s.save('bank-clearances')


def generate():
    TYPE.update(type_samples({name for b in ALL for _, _, name in b.points()})[0])
    for bank in ALL:
        review(bank)
    export((fronts(1, 'Switched jacks across two formats', JACKS, 'jacks'),
            fronts(2, 'Knobs across two formats', KNOBS, 'knobs'),
            fronts(3, 'Knob spacing and finger access', REACH, 'reach'),
            limits()), DEST)


if __name__ == '__main__':
    generate()
