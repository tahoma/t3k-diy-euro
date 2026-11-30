#!/usr/bin/env python3
"""Screen the UF006446 heel, axial withdrawal, and processor relief from scaled photos."""

import argparse
import json
import math
from pathlib import Path

from upper_stack_study import DEPTH, J1_LENGTH, J1_WIDTH, PROG_Y
from usb_adt_13p_route_study import BOARD_WINDOW_X, BOARD_WINDOW_Y, VARIANTS
from usb_j1_stack_study import CORE_BACK, CORE_FRONT, FACE_BACK, IO_BACK, panel_geometry
from usb_seed_route_study import PORT_Y, PORT_Z, SEED_UNDERSIDE


# Bounded estimates from the USBFever listing photos, not supplier dimensions.
HEEL_RISE = (3.1, 3.5)
U_TURN_FORWARD = 15.0
ELBOW_AHEAD_OF_MOUTH = 15.0
CABLE_EXIT_BELOW_MOUTH = 3.0
CABLE_AXIS_OFFSET = 10.1
FRONT_FIRST_FLEX = (26.0, 28.0)  # From the back of the faceplate.

# Screening assumptions. The supplier does not publish a bend or service envelope.
CABLE_RADIUS = 2.2
BEND_RADIUS = 8.6
RESERVE = 0.5
STROKE = 10.0
NEW_SEAT = 7.11
DOWN_PANEL = 4.5
J1_LOCAL_X, J1_Y = 9.80, 17.64  # The revised combined stack, before the display-up trial.
SEED_SOCKET_X = 7.62
SEED_SOCKET_HALF_WIDTH = 1.53


def screen(seat, down, stroke):
    port_y = PORT_Y + down
    port_z = PORT_Z - (SEED_UNDERSIDE - CORE_BACK - seat)
    first_flex_y = port_y + CABLE_EXIT_BELOW_MOUTH
    cable_z = port_z - CABLE_AXIS_OFFSET
    rear_z = [port_z + heel for heel in HEEL_RISE]
    toe_z = port_z - U_TURN_FORWARD
    elbow_y = port_y - ELBOW_AHEAD_OF_MOUTH - stroke
    j1_edge = J1_Y + J1_WIDTH / 2

    # Turn toward the rear as soon as the jacket flexes. Reserve a full jacket
    # radius past the clearance point to bound material around that centerline.
    rise = CORE_BACK + RESERVE + CABLE_RADIUS - cable_z
    climb = max(0.0, rise)
    if climb > BEND_RADIUS:
        raise ValueError("rearward turn does not lift the cable clear of the processor PCB")
    cable_run = math.sqrt(climb * (2 * BEND_RADIUS - climb))
    cut_y_max = first_flex_y + cable_run + CABLE_RADIUS + RESERVE
    return {
        'port_y': port_y, 'port_z': port_z,
        'heel_z': rear_z, 'heel_margin': DEPTH - rear_z[1], 'toe_z': toe_z,
        'first_flex_y': first_flex_y, 'cable_center_z': cable_z,
        'cable_front_z': cable_z - CABLE_RADIUS,
        'withdrawn_elbow_y': elbow_y, 'j1_gap': elbow_y - j1_edge,
        'relief_y': [elbow_y - RESERVE, cut_y_max],
    }


def svg(nominal, moved):
    scale = 7.8
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="530" viewBox="0 0 1080 530">',
             '<rect width="1080" height="530" fill="#fff"/>',
             '<g font-family="Arial,sans-serif" fill="#1b2833">']

    def text(x, y, value, size=15, weight='normal'):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}">{value}</text>')

    text(28, 38, 'UF006446 Seed-side withdrawal', 25, 'bold')
    text(28, 65, 'Shared longitudinal section · T3K Mono and ST3K Stereo · millimetres from the faceplate', 16)
    for offset, title, case in ((40, '8.50 mm seat · present position', nominal),
                                (560, '7.11 mm seat · Seed 4.5 mm down-panel', moved)):
        def x(y):
            return offset + (y - 12) * scale

        def y(z):
            return 120 + (42 - z) * scale

        def rect(y1, y2, z1, z2, color, opacity=1):
            parts.append(f'<rect x="{x(y1):.2f}" y="{y(z2):.2f}" width="{(y2-y1)*scale:.2f}" '
                         f'height="{(z2-z1)*scale:.2f}" fill="{color}" opacity="{opacity}"/>')

        def line(y1, y2, z, color):
            parts.append(f'<path d="M {x(y1):.2f} {y(z):.2f} H {x(y2):.2f}" stroke="{color}" stroke-dasharray="5 4"/>')

        text(offset, 104, title, 17, 'bold')
        line(12, 71, DEPTH, '#9a3232')
        text(x(61), y(DEPTH) - 6, '39.8 limit', 12)
        for a, b in ((12, BOARD_WINDOW_Y[0]), (BOARD_WINDOW_Y[1], 71)):
            rect(a, b, CORE_FRONT, CORE_BACK, '#506b79')
        rect(J1_Y - J1_WIDTH / 2, J1_Y + J1_WIDTH / 2, IO_BACK, CORE_FRONT, '#c48843')
        rect(case['port_y'] - ELBOW_AHEAD_OF_MOUTH, case['first_flex_y'],
             case['toe_z'], case['heel_z'][1], '#0b8a83', 0.27)
        rect(case['withdrawn_elbow_y'], case['first_flex_y'] - STROKE,
             case['toe_z'], case['heel_z'][1], '#7452a1', 0.28)
        rect(case['first_flex_y'], case['first_flex_y'] + 7,
             case['cable_front_z'], case['cable_center_z'] + CABLE_RADIUS, '#0b8a83', 0.65)
        lo, hi = case['relief_y']
        line(lo, hi, CORE_FRONT - 1.0, '#158477')
        text(x(lo), y(CORE_FRONT - 1.0) + 17, f'Screened relief Y {lo:.1f}–{hi:.1f}', 12)
        text(offset, 374, f'Rear clearance at largest heel estimate   {case["heel_margin"]:+.2f} mm', 15)
        text(offset, 397, f'J1 axial gap at 10 mm withdrawal   {case["j1_gap"]:+.2f} mm', 15)

    text(40, 447, 'Gray: processor PCB with existing ADT ribbon relief    Amber: J1    Teal: seated envelope and cable tail', 15)
    text(40, 470, 'Purple: rigid envelope at 10 mm withdrawal    Dashed green: proposed processor relief span', 15)
    text(40, 503, 'The shaded envelopes bound the plug. The front receptacle, slack and grip are separate fit checks.', 14)
    return '\n'.join(parts + ['</g></svg>', ''])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    nominal = screen(SEED_UNDERSIDE - CORE_BACK, 0, STROKE)
    moved = screen(NEW_SEAT, DOWN_PANEL, STROKE)
    assert nominal['heel_margin'] < 0 < RESERVE < moved['heel_margin']
    assert nominal['withdrawn_elbow_y'] < J1_Y + J1_WIDTH / 2 < moved['withdrawn_elbow_y']
    assert moved['toe_z'] < CORE_FRONT and moved['cable_front_z'] < CORE_BACK
    variants = {}
    for file, layout, name in VARIANTS:
        width, _ = panel_geometry(file, layout)
        board_left = (width - 28) / 2
        seed_x = board_left + 10.5
        j1_x = board_left + J1_LOCAL_X
        assert abs(seed_x - j1_x) < J1_LENGTH / 2
        variants[name] = {'panel_width': width, 'seed_x': seed_x,
                          'prog_x': 25.55 if name == 't3k-mono' else 35.50}
    result = {
        'variants': variants, 'prog_y': PROG_Y, 'current': nominal, 'forward_trial': moved,
        'previous_relief_y': BOARD_WINDOW_Y, 'previous_relief_width': 2 * BOARD_WINDOW_X,
        'socket_channel_width_with_reserve': 2 * (SEED_SOCKET_X - SEED_SOCKET_HALF_WIDTH - RESERVE),
        'front_bend_depth': [FACE_BACK + f + BEND_RADIUS + CABLE_RADIUS for f in FRONT_FIRST_FLEX],
        'max_front_first_flex_with_reserve': DEPTH - RESERVE - FACE_BACK - BEND_RADIUS - CABLE_RADIUS,
    }
    (args.output / 'measurements.json').write_text(json.dumps(result, indent=2) + '\n')
    (args.output / 'uf006446-seed-clearance.svg').write_text(svg(nominal, moved))


if __name__ == '__main__':
    main()
