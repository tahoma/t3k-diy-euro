#!/usr/bin/env python3
"""Check same-number KiCad pads in the Dev v2 and Processor assembly frame."""

import argparse
from pathlib import Path

import pcbnew


HARDWARE = Path(__file__).resolve().parents[1] / 'hardware' / 'eurorack'
RAILS = {1: 'DGND', 2: 'AUDIO_+12V', 3: 'DGND', 4: 'AUDIO_-12V', 5: 'CTRL_5V'}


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


def check(processor, fixture):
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
            if core_net != io_net:
                raise ValueError(f'{contact} net mismatch: {core_net!r} vs {io_net!r}')
            if reference == 'J1' and pin in RAILS and core_net != RAILS[pin]:
                raise ValueError(f'{contact} expected {RAILS[pin]}, got {core_net!r}')
            if core_net is not None:
                connected += 1
    print(f'50 same-number pad centers and net assignments match '
          f'({connected} wired, {50 - connected} open on both boards).')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--processor', type=Path,
                        default=HARDWARE / 'processor' / 't3k-euro-processor.kicad_pcb')
    parser.add_argument('--fixture', type=Path,
                        default=HARDWARE / 'dev-v2' / 't3k-euro-dev-v2.kicad_pcb')
    args = parser.parse_args()
    try:
        check(pcbnew.LoadBoard(str(args.processor)), pcbnew.LoadBoard(str(args.fixture)))
    except (OSError, RuntimeError, ValueError) as exc:
        parser.exit(1, f'Mating check failed: {exc}\n')


if __name__ == '__main__':
    main()
