#!/usr/bin/env python3
"""Check the Dev v1 PCB assembly packages with KiCad's pcbnew Python."""

import argparse
from collections import Counter
from pathlib import Path

import pcbnew


DEFAULT_BOARD = (
    Path(__file__).resolve().parents[1]
    / "hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb"
)
TUNING_FOOTPRINTS = {
    "T3K_Dev_Tuning:R_Axial_P7.62mm_or_1206": "R",
    "T3K_Dev_Tuning:C_Radial_P2.50mm_or_1206": "C",
    "T3K_Dev_Tuning:C_Disc_D5.0mm_W2.5mm_P2.50mm_or_0603_RightAngle": "C",
    "T3K_Dev_Tuning:C_Rect_L4.0mm_W2.5mm_P2.50mm_or_0603_RightAngle": "C",
    "T3K_Dev_Tuning:R_Axial_P7.62mm_or_1206_3p26_0_0": "R",
    "T3K_Dev_Tuning:R_Axial_P7.62mm_or_1206_4p76_0_0": "R",
    "T3K_Dev_Tuning:R_Axial_P7.62mm_or_0603_2p86_0_0": "R",
}


def check(board):
    footprints = tuple(board.GetFootprints())
    if not footprints:
        raise ValueError("board has no footprints")
    invalid = []
    alternates = 0
    for footprint in footprints:
        ref = footprint.GetReference()
        library_id = footprint.GetFPIDAsString()
        pads = list(footprint.Pads())
        smd = [pad for pad in pads if pad.GetAttribute() == pcbnew.PAD_ATTRIB_SMD]
        if not smd:
            continue
        if ref == "NT1" and footprint.IsNetTie():
            # The AGND–DGND bond is part of the PCB copper.
            continue
        pth = [pad for pad in pads if pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
        tuning_type = TUNING_FOOTPRINTS.get(library_id)
        if tuning_type and ref.startswith(tuning_type):
            smd_nets = Counter((pad.GetNumber(), pad.GetNetname()) for pad in smd)
            pth_nets = Counter((pad.GetNumber(), pad.GetNetname()) for pad in pth)
            if smd_nets == pth_nets and sorted(pad.GetNumber() for pad in smd) == ["1", "2"]:
                alternates += 1
                continue
        disposition = " DNP" if footprint.IsDNP() else ""
        invalid.append(f"{ref}{disposition} {footprint.GetValue()} [{library_id}]")
    if invalid:
        raise ValueError(
            f"{len(invalid)} SMT component footprints outside approved passive tuning sites\n"
            + "\n".join(sorted(invalid))
        )
    print(f"Through-hole assembly verified, with {alternates} passive tuning alternates.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", nargs="?", type=Path, default=DEFAULT_BOARD)
    args = parser.parse_args()
    try:
        check(pcbnew.LoadBoard(str(args.board)))
    except (OSError, RuntimeError, ValueError) as error:
        parser.exit(1, f"Dev v1 package check failed. {error}\n")


if __name__ == "__main__":
    main()
