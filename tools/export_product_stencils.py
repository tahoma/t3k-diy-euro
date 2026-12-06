#!/usr/bin/env python3
"""Export and audit the three product solder-paste stencils with KiCad CLI."""

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import json
from math import cos, hypot, radians, sin
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HARDWARE = Path("hardware/eurorack")
PRODUCTS = {
    "processing-v1": ("processor", "F", "Top"),
    "mono-v1": ("mono-v1-io", "B", "Bot"),
    "stereo-v1": ("stereo-v1-io", "B", "Bot"),
}
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|\(([^\s()]+)|[()]')
PASTE = re.compile(r'\(layers?\s+[^)]*"(?:F|B|\*)\.Paste"')
FLASH = re.compile(r"X(-?\d+)Y(-?\d+)D03\*")
APERTURE = re.compile(r"%ADD(\d+)(\w+),([^*]+)\*%")
D_CODE = re.compile(r"D(\d+)\*")
COMPONENT = re.compile(r'%TO\.C,([^*]+)\*%')


@dataclass(frozen=True)
class Form:
    tag: str
    start: int
    end: int


def children(source):
    """Yield the immediate S-expression children, retaining their source spans."""
    depth = 0
    for token in TOKEN.finditer(source):
        if token[0].startswith("("):
            depth += 1
            if depth == 2:
                start, tag = token.start(), token[1]
        elif token[0] == ")":
            if depth == 2:
                yield Form(tag, start, token.end())
            depth -= 1


def fields(record):
    return {form.tag: record[form.start:form.end] for form in children(record)}


def position(at):
    x, y, *angle = map(float, at.removeprefix("(at ").removesuffix(")").split())
    return x, y, angle[0] if angle else 0


def read_source(source, paste_face, verify_rack_header):
    """Remove DNP paste from a temporary copy and build the expected flash list."""
    expected = Counter()
    no_paste = set()
    plated = holes = 0
    edits = []
    rack_tails = None
    for record in children(source):
        footprint = source[record.start:record.end]
        if record.tag != "footprint":
            if PASTE.search(footprint):
                raise ValueError("Unexpected board graphic or zone on a paste layer")
            continue
        reference = re.search(r'\(property\s+"Reference"\s+"([^"]+)"', footprint)[1]
        metadata = fields(footprint)
        omitted = "dnp" in metadata.get("attr", "").rstrip(")").split()
        x, y, angle = position(metadata["at"])
        c, s = cos(radians(angle)), sin(radians(angle))
        rack_tails = [] if verify_rack_header and reference == "J5" else rack_tails
        for form in children(footprint):
            pad = footprint[form.start:form.end]
            if form.tag != "pad":
                if PASTE.search(pad):
                    raise ValueError(f"{reference} has a non-pad paste drawing")
                continue
            pad_number, pad_type = re.match(r'\(pad\s+"([^"]*)"\s+([\w_]+)', pad).groups()
            layers = re.search(r"\(layers [^)]+\)", pad)
            if pad_type == "thru_hole":
                plated += 1
            if pad_type == "np_thru_hole":
                holes += 1
            if verify_rack_header and reference == "J5":
                rack_tails.append(pad_type)
            if layers is None:
                if PASTE.search(pad):
                    raise ValueError(f"{reference}.{pad_number} has an unsupported paste configuration")
                continue
            layer_names = set(re.findall(r'"([^"]+)"', layers[0]))
            paste_layers = {layer for layer in layer_names if layer.endswith(".Paste")}
            if not paste_layers:
                continue
            if (
                pad_type != "smd"
                or paste_layers != {paste_face}
                or paste_face.replace(".Paste", ".Cu") not in layer_names
            ):
                raise ValueError(f"Unexpected paste at {reference}.{pad_number}: {pad_type}, {sorted(paste_layers)}")
            if omitted:
                start = record.start + form.start + layers.start()
                stop = record.start + form.start + layers.end()
                edits.append((start, stop, layers[0].replace(f' "{paste_face}"', "")))
                no_paste.add(reference)
                continue
            dx, dy, _ = position(fields(pad)["at"])
            # KiCad native coordinates are Y-down. The unmirrored Gerber is Y-up.
            gx = round(1_000_000 * (x + c * dx + s * dy))
            gy = round(-1_000_000 * (y - s * dx + c * dy))
            expected[(reference, gx, gy)] += 1
    if verify_rack_header and rack_tails != ["thru_hole"] * 10:
        raise ValueError("Expected ten plated through-hole rack power pins at Processing J5")
    for start, stop, replacement in reversed(edits):
        source = source[:start] + replacement + source[stop:]
    return source, expected, sorted(no_paste), plated, holes


def via_drills(source):
    for form in children(source):
        if form.tag != "via":
            continue
        via = fields(source[form.start:form.end])
        x, y, _ = position(via["at"])
        diameter = float(via["drill"].removeprefix("(drill ").removesuffix(")"))
        yield x, -y, diameter / 2


def aperture_core(kind, sizes):
    if kind == "RoundRect" and len(sizes) == 10 and sizes[-1] == 0:
        return list(zip(sizes[1:9:2], sizes[2:9:2])), sizes[0]
    if kind == "C" and len(sizes) == 1:
        return [(0, 0)], sizes[0] / 2
    if kind == "R" and len(sizes) == 2:
        x, y = (size / 2 for size in sizes)
        return [(-x, -y), (x, -y), (x, y), (-x, y)], 0
    if kind == "O" and len(sizes) == 2:
        radius = min(sizes) / 2
        x, y = (size / 2 - radius for size in sizes)
        if x or y:
            return [(-x, -y), (x, y)], radius
        return [(0, 0)], radius
    raise ValueError(f"Unsupported paste aperture {kind}, {sizes}")


def distance_to_core(x, y, corners):
    if len(corners) == 1:
        a, b = corners[0]
        return hypot(x - a, y - b)
    crosses = []
    closest = float("inf")
    for (a, b), (c, d) in zip(corners, corners[1:] + corners[:1]):
        dx, dy = c - a, d - b
        crosses.append(dx * (y - b) - dy * (x - a))
        norm = dx * dx + dy * dy
        fraction = max(0, min(1, ((x - a) * dx + (y - b) * dy) / norm)) if norm else 0
        closest = min(closest, hypot(x - a - fraction * dx, y - b - fraction * dy))
    if len(corners) > 2 and (min(crosses) >= 0 or max(crosses) <= 0):
        return 0
    return closest


def check_paste(path, side, expected, vias):
    """Match actual KiCad flashes to the populated native pad centers and side."""
    gerber = path.read_text()
    for declaration in (
        "%TF.SameCoordinates,Original*%",
        f"%TF.FileFunction,Paste,{side}*%",
        "%FSLAX46Y46*%",
        "%MOMM*%",
    ):
        if declaration not in gerber:
            raise ValueError(f"{path.name}: missing {declaration}")
    if "G36*" in gerber or re.search(r"(?m)^X.*D01\*$", gerber):
        raise ValueError(f"{path.name}: expected a flash-only paste layer")
    plotted = Counter()
    templates = {}
    under_paste = []
    active = None
    ref = None
    for line in gerber.splitlines():
        if definition := APERTURE.fullmatch(line):
            code, kind, values = definition.groups()
            corners, radius = aperture_core(kind, list(map(float, values.split("X"))))
            bounds = max(max(abs(x), abs(y)) for x, y in corners) + radius
            templates[code] = (corners, radius, bounds)
        elif selected := D_CODE.fullmatch(line):
            active = selected[1]
        elif component := COMPONENT.fullmatch(line):
            ref = component[1]
        elif line == "%TD*%":
            ref = None
        elif line.endswith("D03*"):
            flash = FLASH.fullmatch(line)
            if ref is None or flash is None:
                raise ValueError(f"{path.name}: unexpected aperture flash {line}")
            gx, gy = (int(value) for value in flash.groups())
            plotted[(ref, gx, gy)] += 1
            px, py = gx / 1_000_000, gy / 1_000_000
            corners, radius, bounds = templates[active]
            for x, y, drill_radius in vias:
                if max(abs(x - px), abs(y - py)) > bounds + drill_radius:
                    continue
                gap = distance_to_core(x - px, y - py, corners) - radius - drill_radius
                if gap <= 1e-8:
                    under_paste.append(f"{ref} at via ({x:.4f}, {-y:.4f}) mm")
    if not expected or plotted != expected:
        missed = list((expected - plotted).elements())[:8]
        extra = list((plotted - expected).elements())[:8]
        raise ValueError(f"{path.name}: missing flashes {missed}; extra flashes {extra}")
    if under_paste:
        sample = ", ".join(under_paste[:8])
        raise ValueError(f"{path.name}: {len(under_paste)} paste/via-drill overlaps: {sample}")


def export_board(output, executable, name, project, face, side):
    relative = HARDWARE / project / f"t3k-euro-{project}.kicad_pcb"
    pcb = ROOT / relative
    raw = pcb.read_bytes()
    source = raw.decode()
    paste_layer = f"{face}.Paste"
    filtered, expected, dnp, plated, holes = read_source(
        source, paste_layer, name == "processing-v1",
    )
    with tempfile.TemporaryDirectory(prefix=f"t3k-{name}-stencil-") as temp:
        work = Path(temp)
        adjusted = work / pcb.name
        adjusted.write_text(filtered)
        pro = pcb.with_suffix(".kicad_pro")
        shutil.copyfile(pro, adjusted.with_suffix(".kicad_pro"))
        result = subprocess.run(
            [executable, "pcb", "export", "gerbers", "--layers", f"{paste_layer},Edge.Cuts",
             "--output", f"{work}/", adjusted], check=True, capture_output=True, text=True,
        )
        paste = work / f"{pcb.stem}-{face}_Paste.{'gtp' if face == 'F' else 'gbp'}"
        edge = work / f"{pcb.stem}-Edge_Cuts.gm1"
        check_paste(paste, side, expected, tuple(via_drills(source)))
        if "%TF.FileFunction,Profile," not in edge.read_text():
            raise ValueError(f"{edge.name}: missing board-profile classification\n{result.stdout}")
        folder = output / name
        folder.mkdir()
        for artifact in (paste, edge):
            shutil.copyfile(artifact, folder / artifact.name)
    return {
        "board": relative.as_posix(),
        "board_sha256": hashlib.sha256(raw).hexdigest(),
        "project_sha256": hashlib.sha256(pro.read_bytes()).hexdigest(),
        "paste": f"{name}/{paste.name}",
        "profile": f"{name}/{edge.name}",
        "layer": paste_layer,
        "apertures": sum(expected.values()),
        "dnp_omitted": dnp,
        "plated_through_hole_pads_excluded": plated,
        "unplated_hole_pads_excluded": holes,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--kicad-cli", default="kicad-cli")
    args = parser.parse_args()
    version = subprocess.check_output([args.kicad_cli, "version"], text=True).strip()
    with tempfile.TemporaryDirectory(prefix="t3k-stencils-") as temp:
        scratch = Path(temp)
        records = {
            name: export_board(scratch, args.kicad_cli, name, *config)
            for name, config in PRODUCTS.items()
        }
        for name, record in records.items():
            output = args.output / name
            output.mkdir(parents=True, exist_ok=True)
            for artifact in (scratch / name).iterdir():
                shutil.copyfile(artifact, output / artifact.name)
            print(f"{name}: {record['layer']}, {record['apertures']} validated apertures")
        (args.output / "manifest.json").write_text(
            json.dumps({"kicad_cli": version, "boards": records}, indent=2) + "\n",
        )


if __name__ == "__main__":
    main()
