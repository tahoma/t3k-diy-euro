#!/usr/bin/env python3
"""Save the native Blender views and build the labeled comparison sheets."""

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
    "dev-v2-mated", "dev-v2-mated-back", "dev-v2-mated-exploded",
    "mono-mated", "mono-mated-front", "mono-mated-exploded",
    "stereo-mated", "stereo-mated-front", "stereo-mated-exploded",
)
PROG_VIEWS = ("mono-prog", "stereo-prog")
FONT = Path("/System/Library/Fonts/Supplemental/Arial.ttf")
PAPER = "#f2f5f4"


def magick(*args):
    subprocess.run(["magick", *(str(arg) for arg in args)], check=True)


def sheet(images, destination, name, columns, tiles, height=535):
    font = os.environ.get("T3K_PREVIEW_FONT", str(FONT) if FONT.is_file() else "DejaVu-Sans")
    with tempfile.TemporaryDirectory(prefix="t3k-assembly-sheet-") as work:
        paths = []
        for i, (key, label) in enumerate(tiles):
            tile = Path(work) / f"tile-{i}.png"
            magick(images[key], "-resize", f"660x{height}", "-background", PAPER, "-alpha", "remove",
                   "-gravity", "center", "-extent", f"700x{height + 15}", "-font", font,
                   "-fill", "#142729", "-pointsize", "28", "-gravity", "north",
                   "-background", PAPER, "-splice", "0x54", "-annotate", "+0+14", label, tile)
            paths.append(tile)
        magick("montage", *paths, "-background", PAPER, "-tile", f"{columns}x",
               "-geometry", "+10+10", "-quality", "90", destination / f"{name}.webp")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("images", nargs="+", type=Path)
    args = parser.parse_args()
    images = {}
    for directory in args.images:
        for image in directory.glob("*.png"):
            images.setdefault(image.stem, image)
    missing = sorted(set(BOARD_VIEWS + STACK_VIEWS) - images.keys())
    if missing:
        parser.error(f"Missing Blender renders: {', '.join(missing)}")
    args.output.mkdir(parents=True, exist_ok=True)
    for name in BOARD_VIEWS + STACK_VIEWS:
        magick(images[name], "-quality", "90", args.output / f"{name}.webp")
    sheet(images, args.output, "dev-v1-isometric-pair", 2,
          (("dev-v1", "Dev v1 · component side"), ("dev-v1-back", "Dev v1 · rear side")))
    sheet(images, args.output, "product-stacks", 2,
          (("mono-mated", "euT3K Mono · mated"), ("stereo-mated", "euT3Ks Stereo · mated")))
    if all(view in images for view in PROG_VIEWS):
        sheet(images, args.output, "product-prog-stacks", 2,
              (("mono-prog", "euT3K · 8 HP Mono"), ("stereo-prog", "euT3Ks · 10 HP Stereo")),
              height=850)
    sheet(images, args.output, "native-stack-overview", 3,
          (("dev-v2-mated", "Dev v2 · mated"), ("mono-mated", "euT3K Mono · mated"),
           ("stereo-mated", "euT3Ks Stereo · mated"), ("dev-v2-mated-exploded", "Dev v2 · exploded"),
           ("mono-mated-exploded", "euT3K Mono · exploded"),
           ("stereo-mated-exploded", "euT3Ks Stereo · exploded")))


if __name__ == "__main__":
    main()
