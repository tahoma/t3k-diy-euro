#!/usr/bin/env python3
"""Publish the KiCad board and Blender stack views with labeled comparisons."""

import argparse
import os
from pathlib import Path
import subprocess
import tempfile


BOARD_VIEWS = (
    "dev-v1", "dev-v1-back", "dev-v2", "dev-v2-back", "processor-mating",
    "processor-seed", "mono-io", "mono-io-back", "stereo-io", "stereo-io-back",
)
STACK_VIEWS = (
    "mono-mated", "mono-mated-front", "mono-mated-exploded",
    "stereo-mated", "stereo-mated-front", "stereo-mated-exploded",
)
PROG_VIEWS = ("mono-prog-00", "mono-prog-10", "stereo-prog-00", "stereo-prog-10")
FONT = Path("/System/Library/Fonts/Supplemental/Arial.ttf")
PAPER = "#f2f5f4"


def magick(*args):
    subprocess.run(["magick", *(str(arg) for arg in args)], check=True)


def sheet(images, destination, name, columns, tiles, height=535, width=700, trim=False, heading=None):
    font = os.environ.get("T3K_PREVIEW_FONT", str(FONT) if FONT.is_file() else "DejaVu-Sans")
    with tempfile.TemporaryDirectory(prefix="t3k-assembly-sheet-") as work:
        paths = []
        for i, (key, label) in enumerate(tiles):
            tile = Path(work) / f"tile-{i}.png"
            crop = ("-trim", "+repage") if trim else ()
            magick(images[key], *crop, "-resize", f"{width - 40}x{height}", "-background", PAPER, "-alpha", "remove",
                   "-gravity", "center", "-extent", f"{width}x{height + 15}", "-font", font,
                   "-fill", "#142729", "-pointsize", "28", "-gravity", "north",
                   "-background", PAPER, "-splice", "0x54", "-annotate", "+0+14", label, tile)
            paths.append(tile)
        output = destination / f"{name}.webp"
        montage = Path(work) / "montage.png" if heading else output
        magick("montage", *paths, "-background", PAPER, "-tile", f"{columns}x",
               "-geometry", "+10+10", "-quality", "90", montage)
        if heading:
            magick(montage, "-gravity", "north", "-background", PAPER,
                   "-splice", "0x62", "-font", font, "-pointsize", "38", "-fill", "#142729",
                   "-annotate", "+0+12", heading, "-quality", "90", output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("images", nargs="+", type=Path)
    parser.add_argument("--products", action="store_true")
    args = parser.parse_args()
    images = {}
    for directory in args.images:
        for image in directory.glob("*.png"):
            images.setdefault(image.stem, image)
    views = tuple(name for name in BOARD_VIEWS + STACK_VIEWS
                  if not args.products or not name.startswith("dev-"))
    missing = sorted(set(views) - images.keys())
    if missing:
        parser.error(f"Missing board or stack renders: {', '.join(missing)}")
    args.output.mkdir(parents=True, exist_ok=True)
    for name in views:
        settings = ("-define", "webp:lossless=true", "-define", "webp:method=6") if name in BOARD_VIEWS else ("-quality", "90")
        magick(images[name], *settings, args.output / f"{name}.webp")
    if not args.products:
        sheet(images, args.output, "dev-v1-isometric-pair", 2,
              (("dev-v1", "Dev v1 · component side"), ("dev-v1-back", "Dev v1 · rear side")))
    sheet(images, args.output, "product-stacks", 2,
          (("mono-mated", "euT3K Mono · mated"), ("stereo-mated", "euT3Ks Stereo · mated")))
    if all(view in images for view in PROG_VIEWS):
        sheet(images, args.output, "product-prog-stacks", 4,
              zip(PROG_VIEWS, ("Mono · seated", "Mono · 10 mm pull", "Stereo · seated", "Stereo · 10 mm pull")),
              height=780, width=440, trim=True,
              heading="Short side-exit clearance study · 72 mm free span")
    sheet(images, args.output, "native-stack-overview", 2,
          (("mono-mated", "euT3K Mono · mated"), ("stereo-mated", "euT3Ks Stereo · mated"),
           ("mono-mated-exploded", "euT3K Mono · exploded"),
           ("stereo-mated-exploded", "euT3Ks Stereo · exploded")))



if __name__ == "__main__":
    main()
