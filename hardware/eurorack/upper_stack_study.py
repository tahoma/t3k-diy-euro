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
from usb_j1_stack_study import CORE_BACK, CORE_FRONT, CORE_TOP, FACE_BACK, IO_BACK, IO_FRONT, box, centered, panel_geometry
from usb_seed_route_study import PORT_Y, PORT_Z, SEED_UNDERSIDE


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


def trial(width, placements, name, revised, output, display_lift=0, processor_step=None,
          seed_step=None, processor_j1_x=None):
    mono = name == 't3k-mono'
    core_left = (width - 28.0) / 2
    dx, dy = [placements['display'][key] for key in ('x_mm', 'y_mm')]
    dy -= display_lift
    ux = 25.55 if mono else 35.50
    sx, sy = ((12.55 if mono else 22.50), 27.40) if revised else ((14.30 if mono else 24.25), 26.90)
    local_jx, jy = (9.80, 17.64) if revised else (10.50, 17.20)
    if processor_j1_x is not None:
        local_jx = processor_j1_x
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

    boards = {'face': face, 'I/O_with_notch': io, 'processor_with_notch': processor}
    processor_models = {}
    if processor_step is not None:
        # KiCad STEP uses y up and exports the back board surface at z=0.
        # The supplied STEP has its XY origin at the top left of the PCB outline.
        processor = processor_step.rotate((0, 0, 0), (1, 0, 0), 180).translate(
            (core_left, CORE_TOP, CORE_BACK)
        )
        del boards['processor_with_notch']
        processor_models['KiCad_processor'] = processor
        measured['kicad_processor_depth_mm'] = processor.BoundingBox().zmax
        measured['kicad_processor_to_prog_boot_overlap_mm3'] = processor.intersect(boot).Volume()
        measured['kicad_processor_to_seed_plug_sweep_overlap_mm3'] = max(
            processor.intersect(plug).Volume() for plug in plugs.values()
        )
        if seed_step is not None:
            seed = seed_step.translate((seed_x - 9, PORT_Y + 1.28, SEED_UNDERSIDE))
            processor_models['Seed3_Rev5'] = seed
            measured['kicad_processor_to_seed_distance_mm'] = processor.distance(seed)

    if output:
        if processor_step is not None:
            study = 'kicad-processor'
        else:
            study = 'raised-window' if display_lift else ('clearance-trial' if revised else 'initial-trial')
        groups = (
            ((0.65, 0.68, 0.70), boards),
            ((0.82, 0.52, 0.26), {'J1': j1}),
            ((0.20, 0.52, 0.74), {'display': display, 'socket_tails': display_tails, **sockets}),
            ((0.38, 0.55, 0.45), {'encoder': encoder, 'encoder_pads': encoder_pads, **selector_cv}),
            ((0.58, 0.28, 0.28), {'flange': flange, 'boot_budget': boot, 'bend': bend,
                                   'upper_screw': screws[0], 'lower_screw': screws[1], 'seed_plug': plugs['seed_plug_withdrawal_0mm']}),
        )
        if processor_models:
            groups += (((0.24, 0.48, 0.35), processor_models),)
        export_assembly(output / f'{name}-{study}.step', groups)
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
    parser.add_argument('--processor-step', type=Path, help='also export both upper assemblies with the KiCad processor STEP, origin at the outline top left')
    parser.add_argument('--processor-j1-x', type=float, metavar='MM',
                        help='J1 center from the left edge for the KiCad processor assembly (default 9.80 mm)')
    args = parser.parse_args()
    if args.processor_j1_x is not None and args.processor_step is None:
        parser.error('--processor-j1-x requires --processor-step')
    args.output.mkdir(parents=True, exist_ok=True)
    processor_step = cq.importers.importStep(str(args.processor_step)).val() if args.processor_step else None
    seed_step = None
    if processor_step is not None:
        bounds = processor_step.BoundingBox()
        if any(abs(a - b) > 0.05 for a, b in zip(
            (bounds.xmin, bounds.xmax, bounds.ymin, bounds.ymax), (0.0, 28.0, -113.0, 0.0)
        )):
            parser.error('processor STEP must use the outline top-left origin and the 28 × 113 mm trial envelope')
        seed_file = Path(__file__).resolve().parents[1] / 'pcb' / '3d-models' / 'ES_Daisy_Seed3_Rev5.step'
        seed_step = cq.importers.importStep(str(seed_file)).val()
    results = {}
    for file, layout, name in VARIANTS:
        width, placements = panel_geometry(file, layout)
        results[name] = {
            'initial': trial(width, placements, name, False, args.output if args.step else None),
            'clearance_trial': trial(width, placements, name, True, args.output if args.step else None),
            'raised_window': trial(width, placements, name, True, args.output if args.step else None, display_lift=0.70),
        }
        if processor_step is not None:
            results[name]['kicad_processor'] = trial(
                width, placements, name, True, args.output, processor_step=processor_step,
                seed_step=seed_step, processor_j1_x=args.processor_j1_x
            )
    (args.output / 'measurements.json').write_text(json.dumps(results, indent=2) + '\n')


if __name__ == '__main__':
    main()
