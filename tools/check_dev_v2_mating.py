#!/usr/bin/env python3
"""Check same-number KiCad pads in the shared Processor assembly frame."""

import argparse
from pathlib import Path

import pcbnew


HARDWARE = Path(__file__).resolve().parents[1] / 'hardware' / 'eurorack'
BENCH_MIRROR_X_MM = 114.0
FIXED_LOGICAL_NETS = {
    'J1.1': 'DGND', 'J1.2': 'AUDIO_+12V', 'J1.3': 'DGND', 'J1.4': 'AUDIO_-12V',
    'J1.5': 'CTRL_5V', 'J1.27': 'MIDI_RX_EXP', 'J1.29': 'MIDI_PLUG_PRESENT',
}
THREE_MATE_CONTACTS = {
    'J1': tuple(f'J2.{pin}' for pin in range(1, 21)) + ('J1.5', 'J1.8'),
    'J2': tuple(f'J1.{pin}' for pin in (1, 2, 3, 4, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16)),
    'J3': tuple(f'J1.{pin}' for pin in range(17, 31)),
}
TWO_MATE_CONTACTS = {
    'J1': tuple(f'J1.{pin}' for pin in range(1, 31)),
    'J2': tuple(f'J2.{pin}' for pin in range(1, 21)),
}
PRODUCT_RESERVED = {
    f'J1.{pin}': None for pin in (*range(18, 26), 28, 30)
}
MONO_CONTACTS = {
    **PRODUCT_RESERVED, 'J1.15': None, 'J1.17': None,
    'J2.3': 'AGND', 'J2.7': None,
}


def contacts_for(board):
    j1 = board.FindFootprintByReference('J1')
    count = len(list(j1.Pads())) if j1 is not None else 0
    if count == 22:
        return THREE_MATE_CONTACTS
    if count == 30:
        return TWO_MATE_CONTACTS
    raise ValueError('Expected a 22-contact product or 30-contact trial J1')


def pads_for(board, reference, layer, count):
    footprint = board.FindFootprintByReference(reference)
    if footprint is None or footprint.GetLayer() != layer:
        raise ValueError(f'{reference} must be on {board.GetLayerName(layer)}')
    pads = list(footprint.Pads())
    numbered = {pad.GetNumber(): pad for pad in pads if pad.GetNumber()}
    expected = {str(number) for number in range(1, count + 1)}
    if set(numbered) != expected or len(pads) != count:
        raise ValueError(f'{reference} must have one pad per contact, 1–{count}')
    return numbered


def signal_name(pad):
    name = pad.GetNetname()
    return None if not name or name.startswith('unconnected-') else name.rsplit('/', 1)[-1]


def mating_position(position, top_mount):
    if top_mount:
        return pcbnew.VECTOR2I(2 * pcbnew.FromMM(BENCH_MIRROR_X_MM) - position.x,
                              position.y)
    return position


def check(processor, fixture, exceptions=None, *, top_mount=False):
    exceptions = exceptions or {}
    fixture_face = pcbnew.F_Cu if top_mount else pcbnew.B_Cu
    contacts = contacts_for(fixture)
    if contacts != contacts_for(processor):
        raise ValueError('Processor and I/O board must use the same physical connector layout. '
                         'Use --processor with the current #35 Processing board.')
    connected = 0
    for reference, logical_pins in contacts.items():
        core = pads_for(processor, reference, pcbnew.F_Cu, len(logical_pins))
        io = pads_for(fixture, reference, fixture_face, len(logical_pins))
        for pin, logical_pin in enumerate(logical_pins, 1):
            pin_id = str(pin)
            a, b = core[pin_id], io[pin_id]
            contact = f'{reference}.{pin} (logical {logical_pin})'
            for pad in (a, b):
                if pad.GetAttribute() != pcbnew.PAD_ATTRIB_PTH:
                    raise ValueError(f'{contact} must have a plated through-hole land')
            expected_position = mating_position(a.GetPosition(), top_mount)
            if b.GetPosition() != expected_position:
                raise ValueError(f'{contact} should mate at {expected_position}, got {b.GetPosition()}')
            core_net, io_net = signal_name(a), signal_name(b)
            expected_io = exceptions.get(logical_pin, core_net)
            if io_net != expected_io:
                raise ValueError(f'{contact} I/O net {io_net!r} should be {expected_io!r}')
            if logical_pin in FIXED_LOGICAL_NETS and core_net != FIXED_LOGICAL_NETS[logical_pin]:
                raise ValueError(f'{contact} expected {FIXED_LOGICAL_NETS[logical_pin]}, got {core_net!r}')
            if expected_io is not None:
                connected += 1
    print(f'50 same-number pad centers and net assignments match '
          f'({connected} assigned, {50 - connected} intentionally open on the I/O board).')


def check_support(processor, fixture, reference, *, top_mount=False):
    def support_pad(board, reference):
        footprint = board.FindFootprintByReference(reference)
        pads = list(footprint.Pads()) if footprint is not None else []
        drill = pcbnew.FromMM(2.2)
        if (len(pads) != 1 or pads[0].GetAttribute() != pcbnew.PAD_ATTRIB_NPTH
                or pads[0].GetDrillSize() != pcbnew.VECTOR2I(drill, drill)):
            raise ValueError(f'{reference} must have one 2.2 mm non-plated support hole')
        return pads[0]

    processor_reference = 'H101' if contacts_for(processor) == THREE_MATE_CONTACTS else reference
    expected = mating_position(support_pad(processor, processor_reference).GetPosition(), top_mount)
    if support_pad(fixture, reference).GetPosition() != expected:
        raise ValueError(f'{reference} support hole should align at {expected}')
    print(f'Processor {processor_reference} and I/O {reference} support holes align.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--processor', type=Path,
                        default=HARDWARE / 'processor' / 't3k-euro-processor.kicad_pcb')
    parser.add_argument('--fixture', type=Path,
                        default=HARDWARE / 'dev-v2' / 't3k-euro-dev-v2.kicad_pcb')
    parser.add_argument('--mono', type=Path, help='Also check the Mono front end.')
    parser.add_argument('--stereo', type=Path, help='Also check the Stereo front end.')
    args = parser.parse_args()
    try:
        processor = pcbnew.LoadBoard(str(args.processor))
        fixture = pcbnew.LoadBoard(str(args.fixture))
        check(processor, fixture, top_mount=True)
        check_support(processor, fixture, 'H102', top_mount=True)
        for name, layout, exceptions, support in (
            ('Mono', args.mono, MONO_CONTACTS, 'H101'),
            ('Stereo', args.stereo, PRODUCT_RESERVED, 'H102'),
        ):
            if layout is not None:
                print(f'{name}: ', end='')
                io = pcbnew.LoadBoard(str(layout))
                check(processor, io, exceptions)
                check_support(processor, io, support)
    except (OSError, RuntimeError, ValueError) as exc:
        parser.exit(1, f'Mating check failed: {exc}\n')


if __name__ == '__main__':
    main()
