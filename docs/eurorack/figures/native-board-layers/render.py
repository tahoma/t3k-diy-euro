#!/usr/bin/env python3
"""Plot all four physical copper layers directly from each native KiCad PCB."""

import argparse
import hashlib
import re
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from dataclasses import dataclass


SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)
DESTINATION = Path(__file__).resolve().parent
REPO = DESTINATION.parents[3]
PALETTE = (
    ("F.Cu", "Front copper", "#B04B36"),
    ("In1.Cu", "First inner copper", "#285A92"),
    ("In2.Cu", "Second inner copper", "#806817"),
    ("B.Cu", "Rear copper", "#087574"),
)
PAPER = "#F2F5F4"
TILE = "#FCFDFD"
TEXT = "#172B31"
SECONDARY = "#4B6267"
CONTOUR = "#65767A"
COLOR = re.compile(r"#[0-9A-Fa-f]{6}")


@dataclass(frozen=True)
class Board:
    name: str
    title: str
    path: str

    @property
    def pcb(self):
        return Path("hardware/eurorack") / self.path


BOARDS = (
    Board("dev-v1", "Dev v1", "dev-v1/t3k-euro-dev-v1.kicad_pcb"),
    Board("dev-v2", "Dev v2", "dev-v2/t3k-euro-dev-v2.kicad_pcb"),
    Board("processing-v1", "Processing v1", "processor/t3k-euro-processor.kicad_pcb"),
    Board("mono-v1", "euT3K Mono v1", "mono-v1-io/t3k-euro-mono-v1-io.kicad_pcb"),
    Board("stereo-v1", "euT3Ks Stereo v1", "stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pcb"),
)


def run(*command):
    completed = subprocess.run(command, cwd=REPO, capture_output=True)
    if completed.returncode:
        raise RuntimeError(f"{' '.join(map(str, command))}\n{completed.stderr.decode(errors='replace')}")
    return completed.stdout


def snapshot(board, dev_v1_ref):
    revision = run("git", "rev-parse", "--verify", dev_v1_ref).decode().strip() if board.name == "dev-v1" and dev_v1_ref else None
    project = board.pcb.with_suffix(".kicad_pro")
    if revision:
        pcb = run("git", "show", f"{revision}:{board.pcb}")
        pro = run("git", "show", f"{revision}:{project}")
    else:
        pcb = (REPO / board.pcb).read_bytes()
        pro = (REPO / project).read_bytes()
    return pcb, pro, revision


def element(parent, kind, attributes):
    return ET.SubElement(parent, f"{{{SVG}}}{kind}", {k: str(v) for k, v in attributes.items()})


def label(parent, x, y, content, size, color=TEXT, weight=400, **extra):
    settings = {"x": x, "y": y, "font-family": "sans-serif", "font-size": size,
                "font-weight": weight, "fill": color, **extra}
    element(parent, "text", settings).text = content


def native_plot(file, copper):
    layer = ET.parse(file).getroot()
    edge = "#D0D2CD"
    native_ink = set()
    for group in layer.iter():
        for attr in ("style", "stroke", "fill"):
            native_ink.update(match.upper() for match in COLOR.findall(group.get(attr, "")))
    native_ink -= {"#000000", "#FFFFFF", edge}
    if len(native_ink) != 1:
        raise ValueError(f"{file.name} has unexpected plot colors: {sorted(native_ink)}")
    shades = {next(iter(native_ink)): copper, edge: CONTOUR, "#FFFFFF": TILE}
    for node in layer.iter():
        for attr in ("style", "stroke", "fill"):
            if attr in node.attrib:
                node.set(attr, COLOR.sub(lambda hit: shades.get(hit[0].upper(), hit[0]), node.get(attr)))
    for node in list(layer):
        if node.tag in {f"{{{SVG}}}title", f"{{{SVG}}}desc"}:
            layer.remove(node)
    return layer


def render(board, pcb, pro, revision, work, output, version):
    source = work / board.pcb.name
    source.write_bytes(pcb)
    source.with_suffix(".kicad_pro").write_bytes(pro)
    plotted = work / "plots"
    plotted.mkdir()
    run("kicad-cli", "pcb", "export", "svg", "--mode-multi", "--fit-page-to-board",
        "--exclude-drawing-sheet", "--layers", ",".join(layer for layer, _, _ in PALETTE),
        "--common-layers", "Edge.Cuts", "--check-zones", "-o", plotted, source)
    layers = [native_plot(plotted / f"{source.stem}-{layer.replace('.', '_')}.svg", color)
              for layer, _, color in PALETTE]
    view_boxes = {layer.get("viewBox") for layer in layers}
    if len(view_boxes) != 1:
        raise ValueError(f"{board.title} plotted with different layer datums")
    _, _, board_width, board_height = map(float, view_boxes.pop().split())
    if board_width >= board_height * .85:
        columns, tile_width, max_height = 2, 820, 600
    else:
        columns, tile_width, max_height = 4, 270, 720
    rows = 4 // columns
    scale = min((tile_width - 48) / board_width, max_height / board_height)
    plot_width, plot_height = round(board_width * scale), round(board_height * scale)
    tile_height = plot_height + 100
    margin, gap, top = 30, 14, 100
    width = 2 * margin + columns * tile_width + (columns - 1) * gap
    height = top + rows * tile_height + (rows - 1) * gap + 54
    digest = hashlib.sha256(pcb).hexdigest()
    source_label = f"Review commit {revision[:7]}" if revision else "Integration worktree"
    graphic = ET.Element(f"{{{SVG}}}svg", width=str(width), height=str(height),
                         viewBox=f"0 0 {width} {height}", role="img")
    element(graphic, "title", {}).text = f"{board.title} copper layers"
    element(graphic, "desc", {}).text = (
        f"{source_label}. {board.pcb}. PCB SHA-256 {digest}. "
        f"KiCad {version}. F.Cu through B.Cu in unmirrored native coordinates."
    )
    element(graphic, "rect", {"width": width, "height": height, "fill": PAPER})
    label(graphic, margin, 49, f"{board.title} copper layers", 37, weight=700)
    label(graphic, margin, 79, "Same view from the front on all four layers", 19, SECONDARY)
    for i, (plot, (layer, title, color)) in enumerate(zip(layers, PALETTE)):
        x = margin + (i % columns) * (tile_width + gap)
        y = top + (i // columns) * (tile_height + gap)
        element(graphic, "rect", {"x": x, "y": y, "width": tile_width,
                                  "height": tile_height, "rx": 12, "fill": TILE,
                                  "stroke": "#DAE3E1"})
        element(graphic, "circle", {"cx": x + 22, "cy": y + 28, "r": 5.5, "fill": color})
        label(graphic, x + 36, y + 35, layer, 24, weight=700)
        label(graphic, x + 36, y + 58, title, 16, SECONDARY)
        plot.attrib.update({"x": str(x + (tile_width - plot_width) / 2), "y": str(y + 72),
                            "width": str(plot_width), "height": str(plot_height)})
        graphic.append(plot)
    label(graphic, margin, height - 21, f"{source_label}  /  PCB SHA-256 {digest[:12]}", 15, SECONDARY)
    vector = output / f"{board.name}-copper.svg"
    svg = ET.tostring(graphic, encoding="unicode", xml_declaration=True)
    vector.write_text("\n".join(line.rstrip() for line in svg.splitlines()) + "\n", encoding="utf-8")
    png = output / f"{board.name}-copper.png"
    run("rsvg-convert", "--zoom", "2", "-o", png, vector)
    print(f"{board.title}: {digest}", vector, png, sep="\n", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--board", choices=[board.name for board in BOARDS], action="append")
    parser.add_argument("--dev-v1-ref", help="Use an explicit Dev v1 Git ref instead of the current board")
    parser.add_argument("--output", type=Path, default=DESTINATION)
    options = parser.parse_args()
    output = options.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    version = run("kicad-cli", "version").decode().strip()
    snapshots = [(board, snapshot(board, options.dev_v1_ref)) for board in BOARDS
                 if not options.board or board.name in options.board]
    with tempfile.TemporaryDirectory(prefix="t3k-board-copper-") as tmp:
        for board, (pcb, pro, revision) in snapshots:
            work = Path(tmp) / board.name
            work.mkdir()
            render(board, pcb, pro, revision, work, output, version)
    for board, (pcb, pro, revision) in snapshots:
        if revision is None and snapshot(board, options.dev_v1_ref)[:2] != (pcb, pro):
            raise SystemExit(f"{board.title} changed during export. Repeat with --board {board.name}.")


if __name__ == "__main__":
    main()
