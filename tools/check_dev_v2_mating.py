#!/usr/bin/env python3
"""Check same-number KiCad pads in the shared Processor assembly frame."""

import argparse
from pathlib import Path

import pcbnew


HARDWARE = Path(__file__).resolve().parents[1] / 'hardware' / 'eurorack'
FIXED_J1_NETS = {
    1: 'DGND', 2: 'AUDIO_+12V', 3: 'DGND', 4: 'AUDIO_-12V', 5: 'CTRL_5V',
    27: 'MIDI_RX_EXP', 29: 'MIDI_PLUG_PRESENT',
}
PRODUCT_RESERVED = {
    f'J1.{pin}': None for pin in (*range(18, 26), 28, 30)
}
MONO_CONTACTS = {
    **PRODUCT_RESERVED, 'J1.15': None, 'J1.17': None,
    'J2.3': 'AGND', 'J2.7': None,
}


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


def check(processor, fixture, exceptions=None):
    exceptions = exceptions or {}
    connected = 0
    for reference, count in (('J1', 30), ('J2', 20)):
        core = pads_for(processor, reference, pcbnew.F_Cu, count)
        io = pads_for(fixture, reference, pcbnew.B_Cu, count)
        for pin in range(1, count + 1):
            pin_id = str(pin)
            a, b = core[pin_id], io[pin_id]
            contact = f'{reference}.{pin}'
            if a.GetPosition() != b.GetPosition():
                raise ValueError(f'{contact} pad centers differ: {a.GetPosition()} vs {b.GetPosition()}')
            core_net, io_net = signal_name(a), signal_name(b)
            expected_io = exceptions.get(contact, core_net)
            if io_net != expected_io:
                raise ValueError(f'{contact} I/O net {io_net!r} should be {expected_io!r}')
            if reference == 'J1' and pin in FIXED_J1_NETS and core_net != FIXED_J1_NETS[pin]:
                raise ValueError(f'{contact} expected {FIXED_J1_NETS[pin]}, got {core_net!r}')
            if expected_io is not None:
                connected += 1
    print(f'50 same-number pad centers and net assignments match '
          f'({connected} wired, {50 - connected} open on the I/O board).')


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
        check(processor, pcbnew.LoadBoard(str(args.fixture)))
        for name, layout, exceptions in (
            ('Mono', args.mono, MONO_CONTACTS),
            ('Stereo', args.stereo, PRODUCT_RESERVED),
        ):
            if layout is not None:
                print(f'{name}: ', end='')
                check(processor, pcbnew.LoadBoard(str(layout)), exceptions)
    except (OSError, RuntimeError, ValueError) as exc:
        parser.exit(1, f'Mating check failed: {exc}\n')


if __name__ == '__main__':
    main()
