#!/usr/bin/env python3
"""Check Dev v1 front assembly, passive lands, and display alternatives with KiCad's Python."""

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
AXIAL_DIODE = re.compile(r"(?:Diode_THT|T3K_Dev_Tuning):D_DO-?(?:35|41)_")
PANEL_ID_RESISTORS = {"R40", "R41", "R42"} | {f"R{number}" for number in range(303, 316)}
PANEL_ID_FOOTPRINT = "T3K_Dev_Tuning:R_Axial_P7.62mm_or_1206_IDBank"
DISPLAY_REF = "U1230"
DISPLAY_FOOTPRINT = "T3K_Dev_Controls:PCA9531D_SOIC-16_DIP-16_DualLand"


def dual_lands_match(footprint, pads, smd):
    plated = [pad for pad in pads if pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
    if len(pads) != 4 or len(plated) != 2 or len(smd) != 2:
        return False
    if sorted(pad.GetNumber() for pad in plated) != ["1", "2"]:
        return False

    plated_nets = {pad.GetNumber(): pad.GetNetname() for pad in plated}
    smd_nets = {pad.GetNumber(): pad.GetNetname() for pad in smd}
    if not all(plated_nets.values()) or plated_nets != smd_nets:
        return False

    for pad in smd:
        layers = pad.GetLayerSet()
        if not layers.Contains(pcbnew.F_Cu) or not layers.Contains(pcbnew.F_Mask):
            return False
        forbidden = (pcbnew.B_Cu, pcbnew.B_Mask, pcbnew.F_Paste, pcbnew.B_Paste)
        if any(layers.Contains(layer) for layer in forbidden):
            return False
        if min(pad.GetSize().x, pad.GetSize().y) < pcbnew.FromMM(0.6):
            return False
    return footprint.GetFPIDAsString().startswith("T3K_Dev_Tuning:")


def display_lands_match(footprint, pads, smd):
    if footprint.GetFPIDAsString() != DISPLAY_FOOTPRINT:
        return False
    if footprint.GetValue() != "PCA9531D,118" or footprint.IsDNP():
        return False
    plated = [pad for pad in pads if pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
    if len(pads) != 32 or len(plated) != 16 or len(smd) != 16:
        return False
    pin_numbers = {str(pin) for pin in range(1, 17)}
    plated_nets = {pad.GetNumber(): pad.GetNetname() for pad in plated}
    smd_nets = {pad.GetNumber(): pad.GetNetname() for pad in smd}
    if set(plated_nets) != pin_numbers or not all(plated_nets.values()):
        return False
    if plated_nets != smd_nets:
        return False
    for pad in smd:
        layers = pad.GetLayerSet()
        if not layers.Contains(pcbnew.F_Cu) or not layers.Contains(pcbnew.F_Mask):
            return False
        if any(layers.Contains(layer) for layer in (pcbnew.B_Cu, pcbnew.B_Mask, pcbnew.B_Paste)):
            return False
    return True


def capacitor_land_geometry(pads):
    plated = [pad.GetPosition() for pad in pads if pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
    surface = [pad.GetPosition() for pad in pads if pad.GetAttribute() == pcbnew.PAD_ATTRIB_SMD]
    leads = plated[1] - plated[0]
    lands = surface[1] - surface[0]
    midpoint_delta = plated[0] + plated[1] - surface[0] - surface[1]
    centered = hypot(midpoint_delta.x, midpoint_delta.y) <= pcbnew.FromMM(0.002)
    dot = abs(leads.x * lands.x + leads.y * lands.y)
    perpendicular = dot <= 0.01 * hypot(leads.x, leads.y) * hypot(lands.x, lands.y)
    return centered, perpendicular


def check(board):
    footprints = tuple(board.GetFootprints())
    if not footprints:
        raise ValueError("board has no footprints")
    invalid = []
    alternates = Counter()
    seen_alternates = set()
    display_count = 0
    for footprint in footprints:
        ref = footprint.GetReference()
        library_id = footprint.GetFPIDAsString()
        pads = list(footprint.Pads())
        smd = [pad for pad in pads if pad.GetAttribute() == pcbnew.PAD_ATTRIB_SMD]
        if ref == "NT1" and footprint.IsNetTie():
            # The AGND–DGND bond is part of the PCB copper.
            continue
        if footprint.GetLayer() != pcbnew.F_Cu:
            invalid.append(f"{ref} is mounted on the rear face")

        if ref == DISPLAY_REF:
            display_count += 1
            if not display_lands_match(footprint, pads, smd):
                invalid.append(f"{ref} needs matching front SOIC-16 and DIP-16 lands [{library_id}]")
            continue

        if PASSIVE_REFERENCE.fullmatch(ref) or AXIAL_DIODE.match(library_id):
            if ref in seen_alternates:
                invalid.append(f"{ref} is duplicated")
            seen_alternates.add(ref)
            if dual_lands_match(footprint, pads, smd):
                alternates[ref[0]] += 1
                if ref.startswith("C"):
                    centered, perpendicular = capacitor_land_geometry(pads)
                    polarized = library_id.startswith("T3K_Dev_Tuning:CP_")
                    if not perpendicular:
                        invalid.append(f"{ref} needs perpendicular capacitor lands [{library_id}]")
                    elif not polarized and not centered:
                        invalid.append(f"{ref} needs centered ceramic lands [{library_id}]")
                if ref in PANEL_ID_RESISTORS and library_id != PANEL_ID_FOOTPRINT:
                    invalid.append(f"{ref} needs the common front 1206 footprint [{library_id}]")
            else:
                invalid.append(
                    f"{ref} needs matching through-hole and front hand-solder SMT lands [{library_id}]"
                )
            continue
        if not smd:
            continue
        disposition = " DNP" if footprint.IsDNP() else ""
        invalid.append(f"{ref}{disposition} has SMT lands outside the dual-land library [{library_id}]")
    if not all(alternates[kind] for kind in "RCD"):
        invalid.append("expected resistor, capacitor and axial diode alternates")
    if display_count != 1:
        invalid.append(f"expected one {DISPLAY_REF} display driver, found {display_count}")
    if invalid:
        raise ValueError(
            f"{len(invalid)} Dev v1 assembly package violations\n"
            + "\n".join(sorted(invalid))
        )
    print(
        "Verified front SMT alternates on "
        f"{alternates['R']} resistors, {alternates['C']} capacitors and "
        f"{alternates['D']} axial diodes, and matching SOIC/DIP pads at {DISPLAY_REF}. "
        "Single-sided assembly verified."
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
