#!/usr/bin/env python3
"""Plot the current product footprint positions on both faces at one scale."""
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)
HERE = Path(__file__).resolve().parent
HARDWARE = HERE.parents[2] / "hardware/eurorack"
BOARDS = (
    ("mono-v1-io", "euT3K Mono v1", "Panel side", "Processing side"),
    ("processor", "Processing v1", "I/O side", "Rack side"),
    ("stereo-v1-io", "euT3Ks Stereo v1", "Panel side", "Processing side"),
)
PALETTE = {"Fab": "#e1efe7", "Courtyard": "#639889"}
EDGE = "#13382e"
BOARD = "#18483a"
GUTTER = "#f6eddd"


def node(parent, tag, **attrs):
    return ET.SubElement(parent, f"{{{SVG}}}{tag}", {key: str(value) for key, value in attrs.items()})


def label(parent, x, y, size, value, color="#1b3730", weight=400):
    node(parent, "text", x=x, y=y, **{
        "text-anchor": "middle", "font-family": "sans-serif", "font-size": size,
        "font-weight": weight, "fill": color,
    }).text = value


def prepare_layer(path, color, references):
    plot = ET.parse(path).getroot()
    for parent in plot.iter():
        for child in list(parent):
            tag = child.tag.rsplit("}", 1)[-1]
            if tag in {"title", "desc"} and parent is plot:
                parent.remove(child)
            elif child.get("class") == "stroked-text":
                text = child.findtext(f"{{{SVG}}}desc")
                if text not in references:
                    parent.remove(child)
            elif tag == "g" and len(child) == 1 and child[0].tag == f"{{{SVG}}}text":
                parent.remove(child)
        style = parent.get("style")
        if style:
            parent.set("style", re.sub(
                r"#[0-9A-Fa-f]{6}",
                lambda hit: EDGE if hit[0].upper() == "#D0D2CD" else color,
                style,
            ))
    return plot


def plot_faces(board, output):
    command = ["kicad-cli", "pcb", "export", "svg", "--mode-multi",
               "--fit-page-to-board", "--exclude-drawing-sheet"]
    for options in (
        ("--layers", "F.CrtYd,F.Fab,B.CrtYd,B.Fab", "--common-layers", "Edge.Cuts"),
        ("--layers", "Edge.Cuts", "--drill-shape-opt", "0"),
    ):
        subprocess.run([*command, *options, "-o", str(output), str(board)],
                       check=True, stdout=subprocess.DEVNULL)


def board_outline(path):
    plot = ET.parse(path).getroot()
    number = r"(-?\d+(?:\.\d+)?)"
    line = re.compile(rf"M\s*{number}\s+{number}\s+L\s*{number}\s+{number}\s*")
    edges = set()
    for item in plot.iter(f"{{{SVG}}}path"):
        matched = line.fullmatch(item.get("d", ""))
        if not matched:
            raise ValueError(f"{path.name} contains a non-linear Edge.Cuts item")
        ax, ay, bx, by = map(float, matched.groups())
        edges.add(tuple(sorted(((ax, ay), (bx, by)))))
    if not edges:
        raise ValueError(f"{path.name} has no outline")
    first, second = min(edges)
    edges.remove((first, second))
    ring = [first, second]
    while edges:
        neighbors = [edge for edge in edges if ring[-1] in edge]
        if len(neighbors) != 1:
            raise ValueError(f"{path.name} does not form a single closed perimeter")
        (edge,) = neighbors
        edges.remove(edge)
        ring.append(edge[1] if edge[0] == ring[-1] else edge[0])
    if ring[-1] != ring[0]:
        raise ValueError(f"{path.name} has an open perimeter")
    return ring[:-1]


def draw_board(sheet, index, work, design):
    name, title, front, back = design
    board = HARDWARE / name / f"t3k-euro-{name}.kicad_pcb"
    references = set(re.findall(r'\(property "Reference" "([^"]+)"', board.read_text()))
    plot_faces(board, work)
    outline = board_outline(work / f"{board.stem}-Edge_Cuts.svg")
    center = 256 + index * 512
    scale = 4.20
    label(sheet, center, 129, 26, title, weight=700)
    for face, side, offset in (("F", front, -123), ("B", back, 123)):
        cap = f"{side} · {face}.Cu"
        label(sheet, center + offset, 166, 17, cap, "#416059")
        node(sheet, "rect", x=center + offset - 113, y=184, width=226,
             height=502, rx=10, fill=GUTTER, stroke="#decaae")
        plots = [prepare_layer(work / f"{board.stem}-{face}_{layer}.svg", PALETTE[layer], references)
                 for layer in ("Courtyard", "Fab")]
        view, following = (plot.get("viewBox") for plot in plots)
        if view != following:
            raise ValueError(f"{title} {face} plots have different coordinate frames")
        _, _, width, height = map(float, view.split())
        left, top = center + offset - width * scale / 2, 194
        points = " ".join(f"{left + x * scale:.4f},{top + y * scale:.4f}" for x, y in outline)
        node(sheet, "polygon", points=points, fill=BOARD, stroke=EDGE, **{"stroke-width": 1.5})
        for plot in plots:
            plot.attrib.update({
                "x": str(left), "y": str(top),
                "width": str(width * scale), "height": str(height * scale),
            })
            sheet.append(plot)


def main():
    width, height = 1536, 736
    sheet = ET.Element(f"{{{SVG}}}svg", width=str(width), height=str(height),
                       viewBox=f"0 0 {width} {height}", role="img")
    node(sheet, "title").text = "Native product footprint placement"
    node(sheet, "rect", width=width, height=height, fill="#f1f6f2")
    label(sheet, width / 2, 47, 34, "Native product footprint placement", weight=700)
    label(sheet, width / 2, 77, 18, "Both faces at one scale, top edge up and unmirrored")
    with TemporaryDirectory(prefix="t3k-footprint-plots-") as scratch:
        for index, design in enumerate(BOARDS):
            draw_board(sheet, index, Path(scratch), design)
    label(sheet, width / 2, 716, 16, "Green laminate · light footprints · muted courtyard outlines")
    vector = HERE / "processor-cv-face-map.svg"
    raw = ET.tostring(sheet, encoding="unicode", xml_declaration=True)
    vector.write_text("\n".join(line.rstrip() for line in raw.splitlines()) + "\n", encoding="utf-8")
    subprocess.run(["rsvg-convert", "-z", "2", str(vector), "-o", str(vector.with_suffix(".png"))], check=True)


if __name__ == "__main__":
    main()
