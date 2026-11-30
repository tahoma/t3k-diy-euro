#!/usr/bin/env python3
"""Check common connector placements against the active front-panel drill sites."""

from itertools import combinations
import json
import math
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
PANEL = HERE.parent / 'panel' / 'concept'
HOLES = runpy.run_path(str(HERE / 'fit-coupon' / 'generate.py'))['IO_HOLES']
LAYOUTS = (
    ('mono-layout.json', '6hp-mono', 30.18),
    ('layout.json', '8hp-compact', 40.34),
)
CV_BANK = ('cv_drive', 'cv_noise_gate', 'cv_level', 'cv_bass', 'cv_mid', 'cv_treble')
LOWER_BANKS = {
    '6hp-mono': CV_BANK + ('audio_in_l', 'cv_preset', 'audio_out_l'),
    '8hp-compact': CV_BANK + ('audio_in_l', 'audio_in_r', 'audio_out_l', 'audio_out_r'),
}
J2_TRIALS = {
    99.50: {
        '6hp-mono': (180, 90, 180, 150, 90, 210, 150, 90, 210),
        '8hp-compact': (180, 90, 30, 135, 90, 30, 180, 180, 90, 180),
    },
    110.25: {
        '6hp-mono': (225, 0, 135, 180, 90, 180, 150, 90, 210),
        '8hp-compact': (180, 0, 90, 135, 90, 30, 180, 315, 270, 180),
    },
}


def rectangle(x, y, width, height):
    return x - width / 2, x + width / 2, y - height / 2, y + height / 2


def gap(a, b):
    x = max(a[0] - b[1], b[0] - a[1])
    y = max(a[2] - b[3], b[2] - a[3])
    if x >= 0 or y >= 0:
        return math.hypot(max(0, x), max(0, y))
    return max(x, y)


def pad_bounds(x, y, part, angle):
    cos = math.cos(math.radians(angle))
    sin = math.sin(math.radians(angle))
    for hole in HOLES[part]:
        cx, cy = x + hole.x * cos - hole.y * sin, y + hole.x * sin + hole.y * cos
        # Enlarged axis-aligned copper bounds. The circular relief is angle-independent.
        if hole.plated:
            width, height = hole.width + 0.7, hole.height + 0.7
            yield rectangle(cx, cy, width * abs(cos) + height * abs(sin),
                            width * abs(sin) + height * abs(cos))
        else:
            yield rectangle(cx, cy, hole.width, hole.height)


def main():
    for file, layout, width in LAYOUTS:
        model = json.loads((PANEL / file).read_text())
        poses = next(row['placements'] for row in model['layouts'] if row['id'] == layout)
        positions = {p['id']: (p['x_mm'], p['y_mm']) for p in poses}
        core_left = (width - 28) / 2
        mono = layout == '6hp-mono'

        j1 = rectangle(core_left + 15.25, 36.60, 19.28, 5.08)
        # Use the upper study's revised shaft center and 90-degree footprint rotation.
        sel = list(pad_bounds(12.55 if mono else 22.50, 27.40, 'encoder', 90))
        pot_ids = (name for name in positions if name.startswith('pot_') and name != 'pot_preset')
        pot_pads = [pad for name in pot_ids for pad in pad_bounds(*positions[name], 'pot', 0)]
        print(f'{layout}: middle J1 to nearby SEL/pot pads {min(gap(j1, p) for p in sel + pot_pads):.2f} mm')

        gate_limit = max(pad[3] for name in positions if name.startswith('gate_')
                         for angle in (0, 90, 180, 270)
                         for pad in pad_bounds(*positions[name], 'jack', angle))
        for y, rotations in J2_TRIALS.items():
            j2 = rectangle(core_left + 14.75, y, 12.93, 5.08)
            pads = [list(pad_bounds(*positions[name], 'jack', angle))
                    for name, angle in zip(LOWER_BANKS[layout], rotations[layout], strict=True)]
            j2_gap = min(gap(j2, p) for part in pads for p in part)
            pad_gap = min(gap(a, b) for first, second in combinations(pads, 2) for a in first for b in second)
            side_inset = 0.5 if y == 99.50 else 0.22
            edge_gap = min(min(p[0] - side_inset, width - side_inset - p[1], 122.0 - p[3])
                           for part in pads for p in part)
            print(f'  J2 y={y:.2f}: to pad/relief {j2_gap:.2f}, pad pair {pad_gap:.2f}, '
                  f'pad to I/O edge {edge_gap:.2f}, to bypass at least {j2[2] - gate_limit:.2f}, '
                  f'to lower rail {122.5 - j2[3]:.2f} mm')
            assert j2_gap >= 1.0
            assert edge_gap >= 0.35


if __name__ == '__main__':
    main()
