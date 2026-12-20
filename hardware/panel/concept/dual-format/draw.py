"""Draw and check the independent 4 HP / Intellijel 22 HP faceplate study."""
from dataclasses import dataclass
from itertools import combinations
import json
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path
from runpy import run_path
import subprocess
from tempfile import TemporaryDirectory
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
PDF = HERE.parents[3] / 'output/pdf/dual-format-panels.pdf'
INK, SUB, LINE = '#132837', '#455e6b', '#b5c4c9'
A, B, WHITE = '#007569', '#ac431b', '#ffffff'
FACE = '#151b22'
NUT_AF, NUT_T = 25.4 * 5/16, 25.4/16
R = NUT_AF / sqrt(3)  # swept P1975 corner
HEAD = 3.5 + .10 + .65  # head radius, slot play, print allowance
PLATE = PCB = 1.6
NAMES = {4: ['RATE', 'DEPTH', 'MIX', 'SHAPE'],
         6: ['RATE', 'DEPTH', 'MIX', 'BIAS', 'LEVEL', 'SHAPE']}


def type_samples(extra=()):
    author = run_path(str(HERE.parent / 'artwork/generate_assets.py'))
    labels = sorted({'CV'} | set(extra) | {n + suffix for n in NAMES[6] for suffix in ('', '.CV')})
    data = json.loads(author['typeset_labels'](author['FONT_DEFAULT'], labels, set(), set()))
    scale = (data['print']['cap_height_mm'] - data['print']['stroke_mm']) / data['cap_height']
    return data['labels'], scale, data['print']['stroke_mm']


TYPE, SCALE, STROKE = type_samples()


def extent(s):
    entry = TYPE[s]
    return (entry['print']['ink_width'] * SCALE,
            (entry['bounds'][3] - entry['bounds'][1]) * SCALE + STROKE)


@dataclass(frozen=True)
class Box:
    x: float  # center
    y: float
    w: float
    h: float

    def gap(self, x, y):
        return hypot(max(abs(x-self.x)-self.w/2, 0), max(abs(y-self.y)-self.h/2, 0))


@dataclass(frozen=True)
class Control:
    x: float
    y: float
    radius: float
    jack: bool
    label: str
    field: Box


def size(wide):
    return (111.4, 39.65) if wide else (20., 128.5)


def slots(wide):
    w, h = size(wide)
    left = w/2 - (9.5 if wide else .5)*5.08
    return [(x, y) for x in ([left, w-left] if wide else [left]) for y in (3, h-3)]


def controls(count, wide):
    """One board per arrangement. Clockwise rotation in the front view."""
    w, h = size(wide)
    for i, name in enumerate(NAMES[count]):
        for jack in (False, True):
            if count == 4:
                u, v = (12.25 if jack else 7.75), 7.25 + 27*i + 13.5*jack
                radius = 4 if jack else 6
            else:
                u, v = (13.50 if jack else 4.25), 11.50 + 17*i
                radius = 4 if jack else R
            text = name + ('.CV' if jack else '')
            if wide:
                x, y = w/2 + 54-v, h/2 + u-9.5
                low, high = ((y+radius+.5, h-3-HEAD) if jack else
                             (3+HEAD, y-radius-.5))
                field = Box(x, (low+high)/2, (13.5 if count == 4 else 17)-.30, high-low)
            else:
                x, y = w/2 + u-9.5, h/2 + v-54
                if count == 4:
                    field = Box(x, y+radius+1.75, 2*min(x-1, w-x-1), 13.5-6-4-1)
                else:
                    col = (w-2-.30)/2
                    field = Box(w-1-col/2 if jack else 1+col/2, y+8.5, col, 17-2*R-1)
                    if jack:
                        text = 'CV'
            yield Control(x, y, radius, jack, text, field)


def check_fields(group, wide):
    """Check actual expanded ink bounds and all allocated rectangles, in mm."""
    w, h = size(wide)
    margins = []
    for c in group:
        f = c.field
        iw, ih = extent(c.label)
        assert iw <= f.w and ih <= f.h, (c, iw, ih)
        ink = Box(f.x, f.y, iw, ih)
        assert min(f.x, w-f.x) >= f.w/2+1-1e-6 and min(f.y, h-f.y) >= f.h/2+1-1e-6
        assert min(c.x, w-c.x, c.y, h-c.y) > c.radius
        for other in group:
            assert f.gap(other.x, other.y)-other.radius >= .50-1e-6
            margins.append(ink.gap(other.x, other.y)-other.radius)
        for x, y in slots(wide):
            # Finite 2.2 mm center travel plus 0.10 transverse shank play.
            assert Box(f.x, f.y, f.w+2.2, f.h).gap(x, y) >= HEAD-1e-6
            assert Box(x, y, 2.2, 0).gap(c.x, c.y) > HEAD + c.radius
    for a, b in combinations(group, 2):
        assert hypot(a.x-b.x, a.y-b.y) > a.radius+b.radius
        f, g = a.field, b.field
        assert Box(f.x, f.y, f.w+g.w, f.h+g.h).gap(g.x, g.y) >= .30-1e-6
    return min(margins)


def check(count, wide):
    group = list(controls(count, wide))
    margin = check_fields(group, wide)
    print(count, '1U' if wide else '3U', 'fields',
          ' + '.join(f'{c.field.w:.3f} x {c.field.h:.3f}' for c in group[:2]),
          f'min ink box to control {margin:.3f} mm')


DEFS = '''<defs>
<linearGradient id="steel" x2="95%" y2="55%">
<stop stop-color="#8d9ca6"/><stop offset=".27" stop-color="#f9faf9"/>
<stop offset=".55" stop-color="#aab6bd"/><stop offset=".83" stop-color="#e8eded"/>
<stop offset="1" stop-color="#8d9ca6"/></linearGradient>
<linearGradient id="sleeve" x2="25%" y2="100%">
<stop stop-color="#d1dadc"/><stop offset="1" stop-color="#687985"/></linearGradient>
<linearGradient id="teal" x2="65%" y2="100%">
<stop stop-color="#7eebd6"/><stop offset="1" stop-color="#12a793"/></linearGradient>
<linearGradient id="orange" x2="45%" y2="100%">
<stop stop-color="#ffc78b"/><stop offset="1" stop-color="#ee7842"/></linearGradient>
</defs>'''
STEEL, TEAL, ORANGE = 'url(#steel)', 'url(#teal)', 'url(#orange)'


class Sheet:
    def __init__(self, page, title, line, scale, pages=3):
        self.parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="279.4mm" height="215.9mm" '
                      'viewBox="0 0 279.4 215.9" font-family="Helvetica Neue, Arial, sans-serif">',
                      f'<title>{escape(title)}</title>', DEFS]
        self.rect(0, 0, 279.4, 215.9, WHITE)
        self.text(14, 14, 'EURORACK    /    FACEPLATE STUDY', 3.05, A, bold=True, tracking=.38)
        self.text(265.4, 14, f'{scale}     /     MM      •      {page:02}   OF   {pages:02}', 3.05,
                  SUB, 'end', True, .25)
        self.text(13.6, 26, title, 8.4, INK, bold=True)
        foot = 199 if page == 2 else 195
        self.line(14, foot, 265.4, foot, LINE)
        self.text(14, foot+6.5, line, 3.40, SUB)

    def put(self, markup):
        self.parts.append(markup)

    def save(self, name):
        path = HERE / (name + '.svg')
        path.write_text('\n'.join(self.parts+['</svg>'])+'\n')
        return path

    def text(self, x, y, s, fs=3.5, color=INK, align='start', bold=False, tracking=0):
        self.put(f'<text x="{x:g}" y="{y:g}" font-size="{fs:g}" text-anchor="{align}" '
                 f'font-weight="{700 if bold else 400}" fill="{color}" '
                 f'letter-spacing="{tracking:g}">{escape(s)}</text>')

    def rect(self, x, y, w, h, color, r=0, props=''):
        self.put(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
                 f'rx="{r:g}" fill="{color}" {props}/>')

    def line(self, x, y, xx, yy, color=SUB, sw=.25, props=''):
        self.put(f'<path d="M{x:g} {y:g} L{xx:g} {yy:g}" stroke="{color}" '
                 f'stroke-width="{sw:g}" {props}/>')

    def disk(self, x, y, radius, color, edge='none', stroke=.1, props=''):
        self.put(f'<circle cx="{x:g}" cy="{y:g}" r="{radius:g}" fill="{color}" '
                 f'stroke="{edge}" stroke-width="{stroke:g}" {props}/>')

    def group(self, x, y, scale=1, props=''):
        self.put(f'<g transform="translate({x:g} {y:g}) scale({scale:g})" {props}>')

    def end(self):
        self.put('</g>')

    def tag(self, x, y, count, title, fs=4.1):
        color = A if count == 4 else B
        self.rect(x, y-4.6, 6, 6, color, .8)
        self.text(x+3, y-.35, 'A' if count == 4 else 'B', 3.6, WHITE, 'middle', True)
        self.text(x+8.6, y, title, fs, color, bold=True)

    def ink(self, c):
        data = TYPE[c.label]
        field = c.field
        dx = field.x - (extent(c.label)[0]-STROKE)/2
        dy = field.y + (data['bounds'][1]+data['bounds'][3])*SCALE/2
        self.put(f'<path aria-label="{c.label}" transform="translate({dx:.6f} {dy:.6f}) '
                 f'scale({SCALE:.10f} -{SCALE:.10f})" fill="white" stroke="white" '
                 f'stroke-width="{STROKE/SCALE:.6f}" stroke-linejoin="round" '
                 f'd="{data["print"]["path"]}"/>')

    def hardware(self, c, large, turn, index):
        self.group(c.x, c.y)
        if c.jack:
            self.disk(0, 0, 3.9, STEEL)
            self.disk(0, 0, 3.68, 'none', '#566774', .35, 'stroke-dasharray=".12 .25"')
            self.disk(0, 0, 3.13, '#53606d')
            self.disk(0, 0, 3, STEEL)
            self.disk(0, 0, 2.12, 'url(#sleeve)')
            self.disk(0, 0, 1.8, '#05080e')
            self.disk(0, 0, 1.58, 'none', '#434b52', .11)
        else:
            if large:
                self.disk(0, 0, 6, 'url(#sleeve)')
                self.disk(0, 0, 5.9, 'none', '#e3eaea', .1)
            rad = 10/sqrt(3) if large else R
            pts = ' '.join(f'{rad*cos(t*pi/3):.4f},{rad*sin(t*pi/3):.4f}' for t in range(6))
            self.put(f'<polygon points="{pts}" fill="{STEEL}" transform="rotate({turn})"/>')
            # Pointer, collar mark and slot turn with the shaft and the entire board.
            self.put(f'<g transform="rotate({[-38, 30, -12, 58, -55, 16][index % 6]+turn})">')
            if large:
                self.disk(0, 0, 4.25, '#144e50')
                self.disk(0, 0, 3.97, 'none', '#59bcae', .46, 'stroke-dasharray=".22 .44"')
                self.disk(0, 0, 3.59, TEAL)
                self.line(0, -1.0, 0, -4.14, '#09313a', .52)
            else:
                self.disk(0, 0, 3.5, '#a74f2d')
                self.disk(0, 0, 3.32, ORANGE)
                self.disk(0, 0, 1.25, '#573926')
                self.disk(0, 0, 1.18, '#ebe6d8')
                self.rect(-.32, -1.13, .64, 2.26, '#303640')
                self.line(0, -1.62, 0, -3.31, '#402416', .45)
            self.end()
        self.end()

    def face(self, count, wide, x, y, detail=False):
        w, h = size(wide)
        self.group(x, y, 2 if detail else 1, f'id="panel-{count}-{int(wide)}"')
        if detail:
            cw = (28.2 if count == 4 else 38.7) if wide else w
            ident = f'clip-{count}-{int(wide)}'
            trim = .35 if not wide and count == 4 else 0
            self.put(f'<clipPath id="{ident}"><rect y="{trim}" width="{cw}" '
                     f'height="{39.65-trim}"/></clipPath>')
            self.put(f'<g clip-path="url(#{ident})">')
            self.group(0, 39.65-h)
        self.rect(0, 0, w, h, FACE, .32)
        for sx, sy in slots(wide):
            self.rect(sx-2.70, sy-1.6, 5.4, 3.2, WHITE, 1.6)
            if detail:
                self.rect(sx-1.1-HEAD, sy-HEAD, 2.2+2*HEAD, 2*HEAD, '#adb8c5', HEAD,
                          'fill-opacity=".24"')
        for i, c in enumerate(controls(count, wide)):
            self.hardware(c, count == 4, 90*wide, i//2)
            if detail:
                self.disk(c.x, c.y, c.radius, 'none', '#f6fbff', .10, 'stroke-dasharray=".48 .33"')
                f = c.field
                color = '#54dec9' if count == 4 else '#ff9857'
                self.rect(f.x-f.w/2, f.y-f.h/2, f.w, f.h, color, 0,
                          f'fill-opacity=".27" stroke="{color}" stroke-width=".1"')
            self.ink(c)
        if detail:
            self.end()
            self.end()
        self.end()


def scale_bar(s):
    s.line(215.4, 25, 265.4, 25, INK, .35)
    for i in range(11):
        s.line(215.4+5*i, 25, 215.4+5*i, 25-(3 if i%2 == 0 else 1.5), INK, .25)
    s.text(240.4, 20, '50 mm', 3.1, SUB, 'middle')


def fronts():
    s = Sheet(1, 'Four staggered pairs or six aligned pairs',
              'Print at 100% on US Letter. Check the 50 mm line before comparing real parts. The labels are examples.',
              'ACTUAL SIZE')
    scale_bar(s)
    s.line(14, 32, 265.4, 32, LINE)
    s.text(14, 40.6, '3U   /   4 HP', 4.7, bold=True)
    s.text(111, 40.6, '20.00 × 128.50', 3.7, SUB, 'end')
    s.text(136, 40.6, 'Intellijel 1U   /   22 HP', 4.7, bold=True)
    s.text(265.4, 40.6, '111.40 × 39.65', 3.7, SUB, 'end')
    s.line(123.5, 36, 123.5, 188, LINE)
    s.tag(22.5, 51.7, 4, 'Staggered')
    s.tag(76.5, 51.7, 6, 'Aligned')
    s.face(4, False, 28, 58.5)
    s.face(6, False, 78, 58.5)
    s.face(4, True, 145, 52)
    s.tag(145, 101.6, 4, 'Four pairs   /   27 mm pitch')
    s.text(145, 109, 'Ø8.5 knob with Ø12 washer. Each jack gets its full label.', 3.72, SUB)
    s.line(136, 117, 265.4, 117, LINE)
    s.face(6, True, 145, 125)
    s.tag(145, 174.6, 6, 'Six pairs   /   17 mm pitch')
    s.text(145, 182, 'Ø7 trial collar grip. The 1U panel has room for full jack names.', 3.72, SUB)
    s.text(265.4, 201.5, '90° clockwise  /  RATE moves to the right', 3.38, INK, 'end', True)
    return s.save('faceplates')


def legends():
    s = Sheet(2, 'How much space can the legends use?',
              'White outlines mark the hardware limits, including Ø8 plugs. Gray shows rack screw travel with a 0.65 mm allowance. Dimensions are nominal.',
              'DETAILS  2×')
    s.text(265.4, 25, 'Colored boxes show usable width × height', 3.6, SUB, 'end')
    s.text(23.4, 32, '4 HP   /   LOWER END', 2.8, SUB, bold=True, tracking=.15)
    s.text(74, 32, '22 HP   /   LEFT END', 2.8, SUB, bold=True, tracking=.15)
    for count, y in ((4, 34.5), (6, 116.5)):
        # Leave panel crops open on the continuation side.
        s.face(count, False, 23.4, y, True)
        s.face(count, True, 74, y, True)
        s.tag(162, y+6, count, 'Four staggered pairs' if count == 4 else 'Six aligned pairs', 4.8)
        s.text(162, y+15.3, 'PANEL', 3.1, SUB, bold=True)
        s.text(190, y+15.3, 'KNOB', 3.1, SUB, bold=True)
        s.text(231, y+15.3, 'JACK', 3.1, SUB, bold=True)
        s.line(162, y+18.2, 265.4, y+18.2, LINE)
        for j, wide in enumerate((False, True)):
            yy = y+25.3+j*10
            s.text(162, yy, '22 HP' if wide else '4 HP', 4.1, INK, bold=True)
            for x, c in zip((190, 231), controls(count, wide)):
                s.text(x, yy, f'{c.field.w:.2f} × {c.field.h:.2f}', 4.1)
            s.line(162, yy+3, 265.4, yy+3, LINE)
        if count == 4:
            s.text(162, y+48, 'SHAPE.CV fits on one line.', 4.2, A, bold=True)
            s.text(162, y+55.5, 'The letters span 12.13 mm. That leaves 0.37 mm', 3.72, SUB)
            s.text(162, y+61, 'across the 4 HP jack field. The narrowest vertical', 3.72, SUB)
            s.text(162, y+66.5, 'gap between the washer and next plug is 3.50 mm.', 3.72, SUB)
            s.text(162, y+76, 'Each field clears the controls by at least 0.50 mm.', 3.48, INK)
        else:
            s.text(162, y+48, 'Use short names or two lines on 4 HP.', 4.2, B, bold=True)
            s.text(162, y+55.5, 'SHAPE spans 7.95 mm. The two columns shift slightly', 3.72, SUB)
            s.text(162, y+61, 'right to share the width inside 1 mm edge margins.', 3.72, SUB)
            s.group(171, y+71.7, 2)
            s.rect(-4.425, -3.417, 8.85, 6.834, '#523d33')
            for label, center in [('SHAPE', -1.38), ('CV', 1.38)]:
                s.ink(Control(0, 0, 0, True, label, Box(0, center, 8.85, 2.3)))
            s.end()
            s.text(184, y+70, 'Two lines in one jack field at 2×', 3.56, INK, bold=True)
            s.text(184, y+75.7, '2.02 mm capitals, 0.30 mm between letters', 3.37, SUB)
    return s.save('legend-space')


def section(s, count, x, face_y):
    """Side elevation along the jack pin row. The three pot pins remain visible."""
    alpha = count == 4
    col = A if alpha else B
    scale = 4
    spacing = 10 if alpha else 9
    board = PLATE + spacing
    shoulder = PLATE if alpha else PLATE+2.20
    pot_bottom = shoulder + (10 if alpha else 4.70)
    jack_bottom = PLATE+9
    pitch = 13.50 if alpha else 9.25
    left, end = (-6, pitch+6) if alpha else (-4.75, 15.25)
    inset = 0 if alpha else .5
    s.group(x, face_y, scale)
    edge = 'stroke="#283f4c" stroke-width=".065"'
    case = '#334654'
    pin = '#c8a161'
    bushing = '#d1dce0'

    def block(cx, top, width, height, color, r=0):
        s.rect(cx-width/2, top, width, height, color, r, edge)

    def threads(cx, top, width, length, color, step, plain_root=0):
        block(cx, top, width, length, color)
        for n in range(int((length-plain_root)/step)):
            yy = top + step*(n+.5)
            s.line(cx-width/2, yy, cx+width/2, yy-.14, '#80939b', .07)

    def note(cx, y, name, size=.88, color=INK, bold=False):
        s.text(cx, y, name, size, color, 'middle', bold)

    def dimension(dx, ya, yb, label, offset):
        for yy in (ya, yb):
            s.line(dx-.7, yy, dx+.7, yy, col, .075)
        s.line(dx, ya, dx, yb, col, .085)
        for yy, sign in ((ya, 1), (yb, -1)):
            s.put(f'<path d="M{dx-.35} {yy+sign*.66} l.35 {-sign*.66} .35 {sign*.66}" '
                  f'fill="none" stroke="{col}" stroke-width=".10"/>')
        note(dx+offset, (ya+yb)/2+.32, label, .96, col, True)

    # Front-facing material is above z=0. All depths increase into the rack.
    for xx in (0, pitch):
        s.line(xx, -14.15 if alpha and xx == 0 else -9.75, xx, board+3.7, LINE, .055,
               'stroke-dasharray=".65 .35"')
    s.rect(left, 0, end-left, PLATE, '#20313d')
    s.rect(left+inset, board, end-left-2*inset, PCB, '#116659')
    for dd in (0, board):
        start = end-inset if dd else end
        s.line(start, dd, end+3.65, dd, SUB, .06)
        s.line(start, dd+1.6, end+3.65, dd+1.6, SUB, .06)
    note(end+1.97, 1.12, '1.60', .88)
    note(end+1.97, board+1.12, '1.60', .88)
    dimension(end+1, PLATE, board, f'{spacing:.2f}', 2.0)
    note(pitch/2, 1.12, 'PLATE', .82, WHITE, True)
    note(pitch/2, board+1.12, 'PCB', .82, WHITE, True)

    # The jack's three terminals coincide in this view. Show one projected profile.
    block(pitch, jack_bottom, 1.5, 3.5, pin)
    block(pitch, PLATE, 9, 9, case, .10)
    threads(pitch, PLATE-5.50, 6, 5.50, bushing, .50, plain_root=1.00)
    block(pitch, -1.25, 7.8, 1.25, STEEL, .06)
    for k in range(22):
        xx = pitch-3.62+k*.345
        s.line(xx, -.09, xx, -1.16, '#647985', .055)
    # An axial break indicates that barrel length and cable bend are unspecified.
    block(pitch, -9.75, 8, 5.85, '#e2e8e9', .15)
    s.put(f'<path d="M{pitch-4.1} -9.05 l2.0 -.4 2.2 .8 2.1 -.8 1.8 .4" '
          'fill="none" stroke="white" stroke-width=".47"/>')
    note(pitch, -6.20, 'Ø8 plug', 1, INK, True)
    note(pitch, 5.80, 'QINGPU', .86, '#c8d5db', True)
    note(pitch, 7.10, '518MA', 1.05, WHITE, True)
    if alpha:
        note(pitch+2.60, jack_bottom+.78, '1.00', .78, A, True)
    # Terminals at the outer edges of the Alpha housing are mechanical tabs.
    for xx in (-2.50, 0, 2.50) if alpha else (-2.54, 0, 2.54):
        block(xx, pot_bottom, .46 if not alpha else .74, 3.50 if alpha else 5.97, pin)
    if alpha:
        for xx in (-4.80, 4.80):
            block(xx, board-2.2, 1.5, 5, STEEL)
        block(0, PLATE, 9.5, 10, case, .1)
        block(0, PLATE, 9.5, .8, STEEL)
        note(0, 6.45, 'ALPHA', .90, '#c8d5db', True)
        note(0, 7.85, 'RD901F', 1.05, WHITE, True)
        threads(0, PLATE-5, 7, 5, bushing, .75)
        block(0, -.50, 12, .50, STEEL)
        block(0, -2.50, 10, 2.0, STEEL, .14)
        block(0, PLATE-15, 6, 10, bushing)
        block(0, -14.15, 8.5, 10, TEAL, .48)
        for j in range(15):
            xx = -3.84 + j*.55
            s.line(xx, -13.1, xx, -4.45, '#176960', .15)
        s.rect(-3.42, -10.33, 6.84, 2.38, '#b9f4e6', .20)
        note(0, -8.80, 'Ø8.5 grip', 1, INK, True)
        note(0, -1.18, 'M7 nut', .9, INK, True)
        note(pitch/2, -5.25, 'Ø12', .92, A, True)
        note(pitch/2, -4.21, 'washer', .86, A, True)
        s.line(6.70, -3.84, 5.6, -.25, A, .07)
    else:
        block(0, shoulder, 6.71, 4.7, case, .10)
        note(0, 5.84, 'BOURNS', .83, '#c8d5db', True)
        note(0, 7.17, '3360P', 1.03, WHITE, True)
        note(-1.27, 9.90, '2.10', .80, B, True)
        tip = shoulder-6.35
        threads(0, tip, 6.35, 6.35, '#d2d4cb', 25.4/32)
        block(0, -NUT_T, 2*R, NUT_T, STEEL, .095)
        block(0, PLATE, NUT_AF, NUT_T, STEEL, .095)
        note(0, -.48, 'P1975', .91, INK, True)
        note(0, PLATE+1.11, 'P1975', .91, INK, True)
        dimension(-5.20, PLATE, shoulder, '2.20', -1.85)
        block(0, shoulder-12.70, 2.36, 6.35, '#eae6d8')
        s.rect(-.32, shoulder-12.70, .64, .76, WHITE)
        block(0, tip-4.50, 7, 4, ORANGE, .16)
        note(0, -5.2, 'Ø7 collar', .97, INK, True)
        note(0, -4.05, '4.00 high', .82)
        note(0, -10.55, 'Ø2.36 shaft', .9, B, True)
        s.line(0, -10.15, 0, -9.23, B, .07)
    # Projection from solder side. The Alpha lead length is a model estimate.
    tail = pot_bottom+(3.50 if alpha else 5.97)-board-PCB
    note(0, board+PCB+tail+1.09, f'{tail:.2f}', .96, col, True)
    note(pitch, jack_bottom+4.59, f'{jack_bottom+3.50-board-PCB:.2f}', .96, col, True)
    s.end()


def mounting():
    s = Sheet(3, 'How the controls seat against the panel',
              'Side views with projected terminals. Both plates and PCBs are 1.60 mm thick. Check actual threads, plug seating and grip access before layout.',
              'SIDE VIEWS  4×')
    s.line(14, 31, 265.4, 31, LINE)
    s.line(141, 35, 141, 190, LINE)
    s.tag(14, 39.5, 4, '10 mm gap   /   Alpha pot sets the spacing', 4.55)
    s.tag(149, 39.5, 6, '9 mm gap   /   Jack sets the spacing', 4.55)
    section(s, 4, 41, 100)
    section(s, 6, 183, 100)
    s.text(126, 48, '13.50 mm projected pitch', 3.6, SUB, 'end')
    s.text(126, 54, '4.50 mm offset into the page', 3.6, SUB, 'end')
    s.text(265.4, 48, '9.25 mm center pitch', 3.6, SUB, 'end')
    s.text(265.4, 54, 'Rear nut flat toward jack', 3.6, SUB, 'end')
    for x, title, lines, color in (
        (14, 'The jack floats 1.00 mm above the PCB.', [
            'The pot sits on the PCB. Both shoulders contact the plate.',
            'The jack leads project 0.90 mm past the board. The pot',
            'model shows 1.90 mm on the pins and 1.20 mm on its tabs.'], A),
        (149, 'The pot floats 2.10 mm above the PCB.', [
            'Two nuts clamp the plate. Set the shoulder 2.20 mm behind',
            'the plate, leaving 0.61 mm behind the rear nut. The pot leads',
            'project 2.27 mm and the jack leads project 1.90 mm.'], B)):
        s.text(x, 171.4, title, 4.43, color, bold=True)
        for i, line in enumerate(lines):
            s.text(x, 178.6+5.6*i, line, 3.72, SUB)
    return s.save('mounting')


def export(sheets, destination):
    destination.parent.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory() as scratch:
        pages = []
        for svg in sheets:
            pdf = Path(scratch) / (svg.stem + '.pdf')
            pages.append(pdf)
            subprocess.run(['rsvg-convert', '-f', 'pdf', '-o', pdf, svg], check=True)
            subprocess.run(['rsvg-convert', '-w', '2200', '-o', svg.with_suffix('.png'), svg], check=True)
        subprocess.run(['pdfunite', *pages, destination], check=True)


def generate():
    for count in (4, 6):
        for wide in (False, True):
            check(count, wide)
    export((fronts(), legends(), mounting()), PDF)


if __name__ == '__main__':
    generate()
