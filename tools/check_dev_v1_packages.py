#!/usr/bin/env python3
"""Check complete Dev v1 passive land coverage with KiCad's pcbnew Python."""

import argparse
from collections import Counter
from math import hypot
from pathlib import Path
import re

import pcbnew


DEFAULT_BOARD = (
    Path(__file__).resolve().parents[1]
    / "hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb"
)
PASSIVE_REFERENCE = re.compile(r"[RC]\d+[A-Za-z0-9_]*")
PANEL_ID_RESISTORS = {"R40", "R41", "R42"} | {f"R{number}" for number in range(303, 316)}
PANEL_ID_FOOTPRINT = "T3K_Dev_Tuning:R_Axial_P7.62mm_or_1206_IDBank"


def passive_lands_match(footprint, pads, smd):
    plated = [pad for pad in pads if pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
    if len(pads) != 4 or len(plated) != 2 or len(smd) != 2:
        return False
    if sorted(pad.GetNumber() for pad in plated) != ["1", "2"]:
        return False

    plated_nets = {pad.GetNumber(): pad.GetNetname() for pad in plated}
    smd_nets = {pad.GetNumber(): pad.GetNetname() for pad in smd}
    if not all(plated_nets.values()) or plated_nets != smd_nets:
        return False

    copper = (pcbnew.F_Cu, pcbnew.B_Cu)
    faces = [
        [layer for layer in copper if pad.GetLayerSet().Contains(layer)]
        for pad in smd
    ]
    if len(faces[0]) != 1 or faces[0] != faces[1]:
        return False
    mask = pcbnew.F_Mask if faces[0][0] == pcbnew.F_Cu else pcbnew.B_Mask
    for pad in smd:
        layers = pad.GetLayerSet()
        if not layers.Contains(mask) or layers.Contains(pcbnew.F_Paste) or layers.Contains(pcbnew.B_Paste):
            return False
        if min(pad.GetSize().x, pad.GetSize().y) < pcbnew.FromMM(0.6):
            return False
    return footprint.GetFPIDAsString().startswith("T3K_Dev_Tuning:")


def capacitor_lands_use_centered_cross(pads):
    plated = [pad.GetPosition() for pad in pads if pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
    surface = [pad.GetPosition() for pad in pads if pad.GetAttribute() == pcbnew.PAD_ATTRIB_SMD]
    leads = plated[1] - plated[0]
    lands = surface[1] - surface[0]
    midpoint_delta = plated[0] + plated[1] - surface[0] - surface[1]
    if hypot(midpoint_delta.x, midpoint_delta.y) > pcbnew.FromMM(0.002):
        return False
    dot = abs(leads.x * lands.x + leads.y * lands.y)
    return dot <= 0.01 * hypot(leads.x, leads.y) * hypot(lands.x, lands.y)


def check(board):
    footprints = tuple(board.GetFootprints())
    if not footprints:
        raise ValueError("board has no footprints")
    invalid = []
    alternates = Counter()
    seen_passives = set()
    for footprint in footprints:
        ref = footprint.GetReference()
        library_id = footprint.GetFPIDAsString()
        pads = list(footprint.Pads())
        smd = [pad for pad in pads if pad.GetAttribute() == pcbnew.PAD_ATTRIB_SMD]

        if PASSIVE_REFERENCE.fullmatch(ref):
            if ref in seen_passives:
                invalid.append(f"{ref} is duplicated")
            seen_passives.add(ref)
            if passive_lands_match(footprint, pads, smd):
                alternates[ref[0]] += 1
                is_radial_ceramic = ref.startswith("C") and not library_id.startswith(
                    "T3K_Dev_Tuning:CP_"
                )
                if is_radial_ceramic and not capacitor_lands_use_centered_cross(pads):
                    invalid.append(f"{ref} needs centered perpendicular ceramic lands [{library_id}]")
                if ref in PANEL_ID_RESISTORS and library_id != PANEL_ID_FOOTPRINT:
                    invalid.append(f"{ref} needs the common front 1206 footprint [{library_id}]")
            else:
                invalid.append(f"{ref} needs matching through-hole and hand-solder SMT lands [{library_id}]")
            continue
        if not smd:
            continue
        if ref == "NT1" and footprint.IsNetTie():
            # The AGND–DGND bond is part of the PCB copper.
            continue
        disposition = " DNP" if footprint.IsDNP() else ""
        invalid.append(f"{ref}{disposition} has SMT lands outside the passive library [{library_id}]")
    if not alternates["R"] or not alternates["C"]:
        invalid.append("expected both resistors and capacitors")
    if invalid:
        raise ValueError(
            f"{len(invalid)} Dev v1 assembly package violations\n"
            + "\n".join(sorted(invalid))
        )
    print(
        "Through-hole assembly verified. Each of "
        f"{alternates['R']} resistors and {alternates['C']} capacitors has an SMT alternate."
    )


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
