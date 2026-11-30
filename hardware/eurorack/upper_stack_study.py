#!/usr/bin/env python3
"""Screen the socketed display, through-hole J1, and direct-mount PROG together."""

import argparse
import json
import math
from pathlib import Path
import runpy

import cadquery as cq

from display_stack_study import houkem_body, houkem_lead_positions
from usb_adt_13p_clip_study import VARIANTS, export_assembly
from usb_j1_stack_study import CORE_BACK, CORE_FRONT, FACE_BACK, IO_BACK, IO_FRONT, box, centered, panel_geometry
from usb_seed_route_study import PORT_Y, PORT_Z


DEPTH = 39.8
RECESS = 1.75
SOCKET_HEIGHT = 3.35
WIDTH_AT_PCB = 8.0  # Screening envelope. SparkFun dimensions the flange width only.
HEIGHT_AT_PCB = 14.0  # Bounds the tapered section in the side view.
PROG_Y = 20.25
BOOT_FIRST_FLEX = FACE_BACK + 32.0
BEND_RADIUS = 8.6
CABLE_RADIUS = 2.2  # Upper end of the drawing's cable OD tolerance.
J1_LENGTH, J1_WIDTH = 19.28, 5.08

# Add worst-direction allowances, in mm, without assuming cancellation.
DISPLAY_ALLOWANCE = 0.45  # PTH registration, fillet spread, J1 edge and seating.
ENCODER_ALLOWANCE = 0.50  # PTH registration, tab/pad and connector edge/seat.
PROG_ALLOWANCE = 0.55  # Fastener/aperture float, part envelope and PCB registration.
J1_EDGE_ALLOWANCE = 0.48  # SLM cut flash, length tolerance and board registration.

FIT_HOLES = runpy.run_path(str(Path(__file__).with_name('fit-coupon') / 'generate.py'))['IO_HOLES']


def screw(x, y):
    # 10 mm under the head. Insert stop and actual engagement must be checked.
    return cq.Solid.makeCylinder(1.5, 10.0, cq.Vector(x, y, 0))


def front_bend(x):
    start = cq.Vector(x, PROG_Y, BOOT_FIRST_FLEX)
    mid = start + cq.Vector(0, BEND_RADIUS * (1 - math.sqrt(0.5)), BEND_RADIUS * math.sqrt(0.5))
    end = start + cq.Vector(0, BEND_RADIUS, BEND_RADIUS)
    path = cq.Wire.assembleEdges([cq.Edge.makeThreePointArc(start, mid, end)])
    return cq.Workplane('XY', origin=start.toTuple()).circle(CABLE_RADIUS).sweep(path).val()


def round_result(value):
    return round(value, 3)


def trial(width, placements, name, revised, output, display_lift=0):
    mono = name == 't3k-mono'
    core_left = (width - 28.0) / 2
    dx, dy = [placements['display'][key] for key in ('x_mm', 'y_mm')]
    dy -= display_lift
    ux = 25.55 if mono else 35.50
    sx, sy = ((12.55 if mono else 22.50), 27.40) if revised else ((14.30 if mono else 24.25), 26.90)
    local_jx, jy = (9.80, 17.64) if revised else (10.50, 17.20)
    jy -= display_lift / 2
    jx = core_left + local_jx

    window = centered(dx, dy, 16.0, 8.5, -0.1, FACE_BACK + 0.1)
    opening = centered(ux, PROG_Y, 4.0, 9.55, -0.1, FACE_BACK + 0.1)
    screws = [screw(ux, PROG_Y + sign * 9) for sign in (-1, 1)]
    face = box(0, width, 0, 50, 0, FACE_BACK).cut(window, opening, *screws)
    rail = box(0, width, 0, 6, FACE_BACK, CORE_FRONT)
    flange = centered(ux, PROG_Y, 8.0, 26.4, FACE_BACK, FACE_BACK + 6)
    boot = centered(ux, PROG_Y, WIDTH_AT_PCB, HEIGHT_AT_PCB, FACE_BACK + 6, BOOT_FIRST_FLEX)
    notch = box(ux - WIDTH_AT_PCB / 2 - 0.25, width + 0.1,
                PROG_Y - HEIGHT_AT_PCB / 2 - 0.25, PROG_Y + HEIGHT_AT_PCB / 2 + 0.25,
                IO_FRONT - 0.1, CORE_BACK + 0.1)
    io = box(0.5, width - 0.5, 8, 50, IO_FRONT, IO_BACK).cut(notch)
    processor = box(core_left, core_left + 28, 8, 50, CORE_FRONT, CORE_BACK).cut(notch)
    j1 = centered(jx, jy, J1_LENGTH, J1_WIDTH, IO_BACK, CORE_FRONT)

    display = houkem_body(dx, dy, RECESS)
    sockets = {f'display_socket_{sign}': centered(dx, dy + sign * 1.27, 12.93, 2.54,
                                                    IO_FRONT - SOCKET_HEIGHT, IO_FRONT)
               for sign in (-1, 1)}
    # Include the unused tenth position when both socket strips have five contacts.
    positions = houkem_lead_positions(dx, dy) + [(dx + 5.08, dy + 1.27)]
    display_tails = cq.Compound.makeCompound([
        cq.Solid.makeCylinder(0.65, 1.2, cq.Vector(px, py, IO_BACK)) for px, py in positions
    ])
    encoder = centered(sx, sy, 14.0, 13.0, FACE_BACK, IO_FRONT)
    selector_cv = {} if mono else {
        'SEL_CV_body': centered(9.70 if revised else 10.26, 26.90, 9.5, 10.5, FACE_BACK, IO_FRONT)
    }
    # +90 degrees puts the shorter D/E row near PROG. Use the coupon's pad bounds.
    encoder_pads = cq.Compound.makeCompound([
        centered(sx - h.y, sy + h.x, h.height + 0.7, h.width + 0.7, IO_FRONT, IO_BACK + 1.4)
        for h in FIT_HOLES['encoder']
    ])
    # Seat and withdraw in Y. The section normal to the Seed mouth stays the same.
    seed_x = core_left + 10.5
    plugs = {f'seed_plug_withdrawal_{travel}mm': centered(seed_x, PORT_Y - 11 - travel, 12.4, 22,
                                                          PORT_Z - 3.7, PORT_Z + 3.7)
             for travel in (0, 5)}
    bend = front_bend(ux)
    bounds = {
        'display_to_j1': jy - J1_WIDTH / 2 - (dy + 1.27 + 0.65),
        'encoder_pad_to_j1': sy - 4.7 - (2.2 + 0.7) / 2 - (jy + J1_WIDTH / 2),
        'prog_boot_to_j1': ux - WIDTH_AT_PCB / 2 - (jx + J1_LENGTH / 2),
        'prog_boot_to_encoder_pad': ux - WIDTH_AT_PCB / 2 - (sx + 7 + 0.95),
        'prog_flange_to_encoder_body': ux - 4.0 - (sx + 7.0),
        'j1_body_to_processor_edge': local_jx - J1_LENGTH / 2,
        'j1_end_pin_center_to_processor_edge': local_jx - 7 * 1.27,
    }
    allowances = {
        'display_to_j1': DISPLAY_ALLOWANCE,
        'encoder_pad_to_j1': ENCODER_ALLOWANCE,
        'prog_boot_to_j1': PROG_ALLOWANCE,
        'prog_boot_to_encoder_pad': PROG_ALLOWANCE,
        'prog_flange_to_encoder_body': PROG_ALLOWANCE,
        'j1_body_to_processor_edge': J1_EDGE_ALLOWANCE,
    }
    measured = {
        'display_to_j1': display_tails.distance(j1),
        'encoder_pad_to_j1': encoder_pads.distance(j1),
        'prog_boot_to_j1': boot.distance(j1),
        'prog_boot_to_encoder_pad': boot.distance(encoder_pads),
        'screw_to_j1': min(part.distance(j1) for part in screws),
        'boot_encoder_pad_overlap_mm3': boot.intersect(encoder_pads).Volume(),
        'minimum_bend_depth': bend.BoundingBox().zmax,
        'seed_plug_depth': max(part.BoundingBox().zmax for part in plugs.values()),
        'window_to_rail_in_plan': dy - 8.5 / 2 - 6.0,
    }
    if selector_cv:
        measured['sel_body_to_sel_cv_body'] = encoder.distance(selector_cv['SEL_CV_body'])
    assert display.intersect(face).Volume() < 1e-6
    assert all(part.intersect(rail).Volume() < 1e-6 for part in (*screws, flange, display))
    assert all(boot.intersect(board).Volume() < 1e-6 for board in (io, processor))
    if revised:
        assert measured['boot_encoder_pad_overlap_mm3'] < 1e-6
    else:
        assert measured['boot_encoder_pad_overlap_mm3'] > 1e-6
    assert measured['minimum_bend_depth'] > DEPTH and measured['seed_plug_depth'] > DEPTH

    if output:
        study = 'raised-window' if display_lift else ('clearance-trial' if revised else 'initial-trial')
        export_assembly(output / f'{name}-{study}.step', (
            ((0.65, 0.68, 0.70), {'face': face, 'I/O_with_notch': io, 'processor_with_notch': processor}),
            ((0.82, 0.52, 0.26), {'J1': j1}),
            ((0.20, 0.52, 0.74), {'display': display, 'socket_tails': display_tails, **sockets}),
            ((0.38, 0.55, 0.45), {'encoder': encoder, 'encoder_pads': encoder_pads, **selector_cv}),
            ((0.58, 0.28, 0.28), {'flange': flange, 'boot_budget': boot, 'bend': bend,
                                   'upper_screw': screws[0], 'lower_screw': screws[1], 'seed_plug': plugs['seed_plug_withdrawal_0mm']}),
        ))
    return {
        'j1_processor_x_panel_y_mm': [local_jx, jy],
        'sel_center_mm': [sx, sy], 'display_center_mm': [dx, dy],
        'nominal_signed_axis_gap_mm': {k: round_result(v) for k, v in bounds.items()},
        'screening_reserve_mm': {k: round_result(bounds[k] - a) for k, a in allowances.items()},
        'solid_checks': {k: round_result(v) for k, v in measured.items()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--step', action='store_true', help='also export the STEP studies')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    results = {}
    for file, layout, name in VARIANTS:
        width, placements = panel_geometry(file, layout)
        results[name] = {
            'initial': trial(width, placements, name, False, args.output if args.step else None),
            'clearance_trial': trial(width, placements, name, True, args.output if args.step else None),
            'raised_window': trial(width, placements, name, True, args.output if args.step else None, display_lift=0.70),
        }
    (args.output / 'measurements.json').write_text(json.dumps(results, indent=2) + '\n')


if __name__ == '__main__':
    main()
