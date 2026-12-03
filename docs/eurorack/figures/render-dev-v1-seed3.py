#!/usr/bin/env python3
"""Render Dev v1 with the official Seed3 model seated in the trial sockets."""

import argparse
from pathlib import Path
import re
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont


FIGURES = Path(__file__).resolve().parent
ROOT = FIGURES.parents[2]
PCB = ROOT / "hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb"
ASSEMBLY_RENDERER = ROOT / "hardware/eurorack/cv-placement/dev-v1-dual-land-study.mjs"
KICAD_MODELS = Path("/Applications/KiCad/KiCad.app/Contents/SharedSupport/3dmodels")
RENDER_REGION = (108, 22, 181, 103)
POWER_PROBES = ("TP1", "TP2", "TP3", "TP4")


def footprint(board, reference):
    for match in re.finditer(r"(?ms)^\t\(footprint .*?^\t\)", board):
        block = match.group()
        if f'(property "Reference" "{reference}"' in block:
            return block
    raise ValueError(f"Missing footprint {reference}")


def render_pcb(source, models, out, work):
    subprocess.run([
        "node", str(ASSEMBLY_RENDERER), str(source.resolve()), str(models.resolve()), str(work),
        "--native", "--boards-only",
    ], check=True)
    render_board = work / "dev-v1-dual-land-through-hole.kicad_pcb"
    assembly = render_board.read_text()
    for reference in POWER_PROBES:
        post = footprint(assembly, reference)
        assembly = assembly.replace(post, post.replace(" through_hole dnp)", " through_hole)"), 1)
    render_board.write_text(assembly)
    render = ["kicad-cli", "pcb", "render", "--width", "2200", "--height", "1550"]
    subprocess.run(render + [
        "--rotate", "325,0,340", "--background", "opaque", "--floor",
        "-o", str(out / "dev-v1-seed3-installed.png"), str(render_board),
    ], check=True)
    top_path = work / "top.png"
    subprocess.run(render + [
        "--side", "top", "--background", "transparent",
        "-o", str(top_path), str(render_board),
    ], check=True)
    return source.read_text(), top_path


def position(board, reference):
    match = re.search(r"(?m)^\t\t\(at ([\d.]+) ([\d.]+)", footprint(board, reference))
    assert match, reference
    return tuple(map(float, match.groups()))


def board_outline(board):
    edges = [
        rectangle for rectangle in re.findall(r"(?ms)^\t\(gr_rect\b.*?^\t\)", board)
        if '(layer "Edge.Cuts")' in rectangle
    ]
    if len(edges) != 1:
        raise ValueError("Expected one rectangular Dev v1 board outline")
    return tuple(map(float, re.search(
        r"\(start ([-\d.]+) ([-\d.]+)\)\s+\(end ([-\d.]+) ([-\d.]+)\)",
        edges[0],
    ).groups()))


def annotate(board, top, out, font_file):
    art = Image.open(top).convert("RGBA")
    x0, y0, x1, y1 = art.getchannel("A").getbbox()
    left, top, right, bottom = board_outline(board)
    expected_aspect = (right - left) / (bottom - top)
    if abs((x1 - x0) / (y1 - y0) - expected_aspect) >= 0.02:
        raise ValueError("Rendered bounds do not match the native board outline")

    def pixel(x, y):
        return (x0 + (x - left) * (x1 - x0) / (right - left),
                y0 + (y - top) * (y1 - y0) / (bottom - top))

    cx0, cy0 = pixel(*RENDER_REGION[:2])
    cx1, cy1 = pixel(*RENDER_REGION[2:])
    cropped = art.crop(tuple(map(round, (cx0, cy0, cx1, cy1))))
    cropped = cropped.resize((690, round(cropped.height * 690 / cropped.width)),
                             Image.Resampling.LANCZOS)
    start_x, start_y = 330, 116
    canvas = Image.new("RGB", (1460, start_y + cropped.height + 82), "#141c29")
    canvas.paste(cropped, (start_x, start_y), cropped.getchannel("A"))
    draw = ImageDraw.Draw(canvas)
    x_span, y_span = cx1 - cx0, cy1 - cy0

    def anchor(x, y):
        px, py = pixel(x, y)
        return (start_x + (px - cx0) * cropped.width / x_span,
                start_y + (py - cy0) * cropped.height / y_span)

    title = ImageFont.truetype(font_file, 42)
    label = ImageFont.truetype(font_file, 24)
    note = ImageFont.truetype(font_file, 20)
    text = "#eaf3fa"
    muted = "#b4c4d4"
    draw.text((36, 22), "Dev v1  /  Seed3 probe access", font=title, fill=text)
    draw.text((37, 75), "Top view of the installed module and surrounding posts", font=note, fill=muted)

    def callout(point, name, detail, tx, ty, color):
        px, py = point
        right = tx > start_x + cropped.width
        elbow_x = tx - 12 if right else tx + 261
        draw.line((px, py, elbow_x, ty + 11), fill=color, width=3)
        draw.ellipse((px - 6, py - 6, px + 6, py + 6), outline=color, width=3)
        draw.text((tx, ty), name, font=label, fill=color)
        draw.text((tx, ty + 30), detail, font=note, fill=muted)

    blue, amber = "#9ae7fd", "#ffce7d"
    seed_x, seed_y = position(board, "J3")
    callout(anchor(seed_x + 7.67, seed_y - 2.73), "USB-C", "cable enters from board edge", 36, 120, blue)
    callout(anchor(*position(board, "TP301")), "TP301", "Panel ID ADC", 36, 225, blue)
    callout(anchor(*position(board, "TP302")), "TP302", "Analog ground", 36, 302, blue)
    callout(anchor(*position(board, "JP201")), "JP201", "Left output jumper", 1055, 551, amber)
    callout(anchor(*position(board, "TP201")), "TP201", "Left codec input probe", 1055, 633, amber)
    callout(anchor(*position(board, "TP2")), "TP1 / TP2 / TP3", "Core VIN, Seed VIN, DGND", 1055, 710, blue)
    callout(anchor(*position(board, "TP4")), "TP4", "Seed analog 3.3 V", 1055, 785, blue)
    draw.text((36, canvas.height - 51),
              "Nominal CAD spacing  |  Optional power probes fitted  |  JP201 shown without its shunt",
              font=note, fill=muted)
    canvas.save(out / "dev-v1-seed3-probe-access.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--board", type=Path, default=PCB)
    parser.add_argument("--models", type=Path, default=KICAD_MODELS)
    parser.add_argument("--output-dir", type=Path, default=FIGURES)
    parser.add_argument("--font", default="/System/Library/Fonts/Supplemental/Arial.ttf")
    args = parser.parse_args()
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="t3k-dev-v1-seed3-") as temp:
        board, top = render_pcb(args.board, args.models, out, Path(temp))
        annotate(board, top, out, args.font)


if __name__ == "__main__":
    main()
