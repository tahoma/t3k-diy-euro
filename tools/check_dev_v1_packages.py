#!/usr/bin/env python3
"""Check Dev v1 front assembly and component lands with KiCad's Python."""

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
PRODUCT_BOARD_NAMES = ("dev-v2", "processor", "mono-v1-io", "stereo-v1-io")
PASSIVE_REFERENCE = re.compile(r"[RC]\d+[A-Za-z0-9_]*")
ELECTRICAL_REFERENCE = re.compile(r"(?:[CDQRU]|DS)\d+[A-Za-z0-9_]*")
AXIAL_DIODE = re.compile(r"(?:Diode_THT|T3K_Dev_Tuning):D_DO-?(?:35|41)_")
PANEL_ID_RESISTORS = {"R40", "R41", "R42"} | {f"R{number}" for number in range(303, 316)}
PANEL_ID_FOOTPRINT = "T3K_Dev_Tuning:R_Axial_P7.62mm_or_1206_IDBank"
PRODUCT_SMT = {
    "Q1232": ("AO3400A", "Package_TO_SOT_SMD:SOT-23", 3),
    "U1107": ("SN74LVC1G98DBVR", "Package_TO_SOT_SMD:SOT-23-6", 6),
    "U1230": ("PCA9531D,118", "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm", 16),
}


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


def product_lands_match(footprint, pads, smd, part, library_id, pin_count):
    if footprint.GetFPIDAsString() != library_id:
        return False
    if footprint.GetValue() != part or footprint.IsDNP():
        return False
    if len(pads) != pin_count or len(smd) != pin_count:
        return False
    pin_numbers = {str(pin) for pin in range(1, pin_count + 1)}
    smd_nets = {pad.GetNumber(): pad.GetNetname() for pad in smd}
    if set(smd_nets) != pin_numbers or not all(smd_nets.values()):
        return False
    return front_smt_lands_match(smd)


def front_smt_lands_match(smd):
    for pad in smd:
        layers = pad.GetLayerSet()
        front_layers = (pcbnew.F_Cu, pcbnew.F_Mask, pcbnew.F_Paste)
        if not all(layers.Contains(layer) for layer in front_layers):
            return False
        if any(layers.Contains(layer) for layer in (pcbnew.B_Cu, pcbnew.B_Mask, pcbnew.B_Paste)):
            return False
    return True


def package_key(footprint, pads):
    return (
        footprint.GetValue(),
        footprint.GetFPIDAsString(),
        tuple(sorted(pad.GetNumber() for pad in pads)),
    )


def product_smt_packages(products_root):
    packages = set()
    for name in PRODUCT_BOARD_NAMES:
        path = products_root / name / f"t3k-euro-{name}.kicad_pcb"
        if not path.is_file():
            raise ValueError(f"missing product board {path}")
        board = pcbnew.LoadBoard(str(path))
        for footprint in board.GetFootprints():
            if not ELECTRICAL_REFERENCE.fullmatch(footprint.GetReference()):
                continue
            pads = list(footprint.Pads())
            if pads and all(pad.GetAttribute() == pcbnew.PAD_ATTRIB_SMD for pad in pads):
                packages.add(package_key(footprint, pads))
    return packages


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


def check(board, product_packages):
    footprints = tuple(board.GetFootprints())
    if not footprints:
        raise ValueError("board has no footprints")
    invalid = []
    alternates = Counter()
    seen_alternates = set()
    product_smt_counts = Counter()
    shared_smt_count = 0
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

        if ref in PRODUCT_SMT:
            product_smt_counts[ref] += 1
            part, expected_library, pin_count = PRODUCT_SMT[ref]
            if not product_lands_match(footprint, pads, smd, part, expected_library, pin_count):
                invalid.append(f"{ref} needs one front {part} land per pin [{library_id}]")
            continue

        if (
            ELECTRICAL_REFERENCE.fullmatch(ref)
            and len(smd) == len(pads)
            and package_key(footprint, pads) in product_packages
        ):
            if not front_smt_lands_match(smd):
                invalid.append(f"{ref} needs front-only shared SMT lands [{library_id}]")
            else:
                shared_smt_count += 1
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
        invalid.append(f"{ref}{disposition} has unrecognized SMT lands [{library_id}]")
    if not all(alternates[kind] for kind in "RCD"):
        invalid.append("expected resistor, capacitor and axial diode alternates")
    for ref in PRODUCT_SMT:
        if product_smt_counts[ref] != 1:
            invalid.append(f"expected one {ref}, found {product_smt_counts[ref]}")
    if invalid:
        raise ValueError(
            f"{len(invalid)} Dev v1 assembly package violations\n"
            + "\n".join(sorted(invalid))
        )
    print(
        "Verified front SMT alternates on "
        f"{alternates['R']} resistors, {alternates['C']} capacitors and "
        f"{alternates['D']} axial diodes. "
        f"Verified product SMT packages at {', '.join(PRODUCT_SMT)} and "
        f"{shared_smt_count} other shared SMT sites. Front-only assembly verified."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", nargs="?", type=Path, default=DEFAULT_BOARD)
    parser.add_argument("--products-root", type=Path, default=DEFAULT_BOARD.parents[1])
    args = parser.parse_args()
    try:
        check(pcbnew.LoadBoard(str(args.board)), product_smt_packages(args.products_root))
    except (OSError, RuntimeError, ValueError) as error:
        parser.exit(1, f"Dev v1 package check failed. {error}\n")


if __name__ == "__main__":
    main()
