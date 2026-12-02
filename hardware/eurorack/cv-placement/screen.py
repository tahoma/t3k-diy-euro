#!/usr/bin/env python3
"""Place CV candidate footprints on copies of KiCad boards for an XY fit review."""

import argparse
from collections import Counter
from itertools import groupby
import json
from math import ceil, floor, hypot
from pathlib import Path

import pcbnew as k


HERE = Path(__file__).resolve().parent
GRID = 0.50
EDGE = 0.5
TAIL = 0.15
OPPOSITE = {"F": "B", "B": "F"}
COURTYARD = {"F": k.F_CrtYd, "B": k.B_CrtYd}


def point(x, y):
    return k.VECTOR2I(k.FromMM(x), k.FromMM(y))


def rectangle(box):
    return tuple(k.ToMM(value) for value in (box.GetX(), box.GetY(), box.GetRight(), box.GetBottom()))


def courtyard(footprint, side):
    footprint.BuildCourtyardCaches()
    polygons = footprint.GetCourtyard(COURTYARD[side])
    return rectangle(polygons.BBox() if polygons.OutlineCount()
                     else footprint.GetBoundingBox(False, False))


def surroundings(box, margin):
    x0, y0, x1, y1 = box
    return x0 - margin, y0 - margin, x1 + margin, y1 + margin


def holes(footprint):
    return [surroundings(rectangle(pad.GetBoundingBox()), TAIL) for pad in footprint.Pads()
            if pad.GetAttribute() in (k.PAD_ATTRIB_PTH, k.PAD_ATTRIB_NPTH)]


class Plane:
    """Covered courtyard and hole projections, rounded out to grid cells."""

    def __init__(self, origin, size):
        self.x, self.y = origin
        self.width, self.height = size
        self.rows = [0] * self.height
        self.full = (1 << self.width) - 1

    def mark(self, rectangle_mm):
        x0, y0, x1, y1 = rectangle_mm
        left = max(0, floor((x0 - self.x) / GRID))
        top = max(0, floor((y0 - self.y) / GRID))
        right = min(self.width, ceil((x1 - self.x) / GRID))
        bottom = min(self.height, ceil((y1 - self.y) / GRID))
        if right > left and bottom > top:
            self.fill(left, top, right - left, bottom - top)

    def fill(self, x, y, w, h):
        mask = ((1 << w) - 1) << x
        for row in range(y, y + h):
            self.rows[row] |= mask

    def starts(self, y, w, h):
        """Return start columns where a w by h rectangle has free cells."""
        if y + h > self.height or w > self.width:
            return 0
        free = self.full
        for row in self.rows[y:y + h]:
            free &= ~row
            if not free:
                return 0
        starts = free
        for offset in range(1, w):
            starts &= free >> offset
        return starts


def load_footprint(board, part, technology, library_dirs, side):
    lib_id = part[technology]
    library, name = lib_id.split(":", maxsplit=1)
    for directory in library_dirs:
        location = directory / f"{library}.pretty"
        if (location / f"{name}.kicad_mod").is_file():
            footprint = k.FootprintLoad(str(location), name)
            if footprint is None:
                break
            footprint.SetFPID(k.LIB_ID(library, name))
            footprint.SetReference(part["ref"])
            footprint.SetValue(part["value"])
            footprint.SetPosition(point(0, 0))
            footprint.SetAttributes(footprint.GetAttributes() | k.FP_EXCLUDE_FROM_BOM |
                                    k.FP_EXCLUDE_FROM_POS_FILES)
            # KiCad 10's Flip reads the owning board's layer map.
            board.Add(footprint)
            if side == "B":
                footprint.Flip(point(0, 0), k.FLIP_DIRECTION_LEFT_RIGHT)
            footprint.Reference().SetLayer(k.F_Fab if side == "F" else k.B_Fab)
            return footprint
    raise ValueError(f'{part["ref"]}: cannot load {lib_id}')


def orientations(footprint, side):
    options = []
    for angle in (0, 90):
        footprint.SetOrientationDegrees(angle)
        x0, y0, x1, y1 = courtyard(footprint, side)
        width, height = ceil((x1 - x0) / GRID), ceil((y1 - y0) / GRID)
        pad_rects = [(floor((px0 - x0) / GRID), floor((py0 - y0) / GRID),
                      ceil((px1 - x0) / GRID), ceil((py1 - y0) / GRID))
                     for px0, py0, px1, py1 in holes(footprint)]
        options.append((angle, x0, y0, width, height, pad_rects))
    return options


def best_location(planes, side, options, anchor):
    face, back = planes[side], planes[OPPOSITE[side]]
    best = None
    for angle, x0, y0, width, height, pad_rects in options:
        for y in range(face.height - height + 1):
            bitset = face.starts(y, width, height)
            for px0, py0, px1, py1 in pad_rects:
                if not bitset or y + py0 < 0:
                    bitset = 0
                    break
                allowed = back.starts(y + py0, px1 - px0, py1 - py0)
                bitset &= allowed >> px0 if px0 >= 0 else allowed << -px0
            while bitset:
                low = bitset & -bitset
                x = low.bit_length() - 1
                cx = face.x + (x + width / 2) * GRID
                cy = face.y + (y + height / 2) * GRID
                score = hypot(cx - anchor[0], cy - anchor[1])
                if best is None or score < best[0]:
                    best = score, x, y, angle, x0, y0, width, height, pad_rects
                bitset ^= low
    return best


def board_planes(board, reserves):
    x0, y0, x1, y1 = rectangle(board.GetBoardEdgesBoundingBox())
    if min(x1 - x0, y1 - y0) <= 2 * EDGE:
        raise ValueError("The base board needs a defined Edge.Cuts outline")
    origin = x0 + EDGE, y0 + EDGE
    size = (floor((x1 - x0 - 2 * EDGE) / GRID), floor((y1 - y0 - 2 * EDGE) / GRID))
    planes = {side: Plane(origin, size) for side in COURTYARD}
    for footprint in board.GetFootprints():
        side = "B" if footprint.IsFlipped() else "F"
        planes[side].mark(courtyard(footprint, side))
        for pad in holes(footprint):
            planes[OPPOSITE[side]].mark(pad)
    for track in board.GetTracks():
        for side, copper in (("F", k.F_Cu), ("B", k.B_Cu)):
            if track.IsOnLayer(copper):
                planes[side].mark(surroundings(rectangle(track.GetBoundingBox()), TAIL))
    for reserve in reserves:
        planes[reserve["side"]].mark(reserve["box"])
    return planes, (x0, y0, x1, y1)


def add_title(board, content, x, y):
    caption = k.PCB_TEXT(board)
    caption.SetLayer(k.Dwgs_User)
    caption.SetPosition(point(x, y))
    caption.SetText(content)
    caption.SetTextSize(point(1.6, 1.6))
    board.Add(caption)


def check_result(board, results, current):
    expected = current | {row["ref"] for row in results}
    refs = [footprint.GetReference() for footprint in board.GetFootprints()]
    if set(refs) != expected or len(refs) != len(expected):
        raise ValueError("Duplicate or missing references in output board")


def place_board(source, target, groups, technology, library_dirs, output):
    board = k.LoadBoard(str(source))
    if board is None:
        raise ValueError(f"Cannot read {source}")
    original = list(board.GetFootprints())
    current = {footprint.GetReference() for footprint in original}
    planes, bounds = board_planes(board, target.get("reserves", []))
    x0, y0, x1, y1 = bounds
    side = target["side"]
    face = planes[side]
    reused = target.get("reuse", {})
    anchors = target.get("anchors", {})
    part_anchors = target.get("part_anchors", {})
    parts = []
    for group in groups:
        for part in group["parts"]:
            if part["ref"] in reused:
                if not reused[part["ref"]] or any(ref not in current for ref in reused[part["ref"]]):
                    raise ValueError(f'Reuse reference missing on {target["id"]}: {part["ref"]}')
                parts.append((group, part, None, []))
                continue
            footprint = load_footprint(board, part, technology, library_dirs, side)
            parts.append((group, part, footprint, orientations(footprint, side)))

    # Find locations for the largest packages first. Within that constraint
    # prefer the center of their own circuit's region over open remote space.
    parts.sort(key=lambda item: -item[3][0][3] * item[3][0][4] if item[3] else 0)
    results, pending = [], []
    for group, part, footprint, options in parts:
        ref = part["ref"]
        row = {"ref": ref, "group": group["id"], "package": part[technology], "value": part["value"]}
        if ref in reused:
            row.update({"state": "existing", "represented_by": reused[ref]})
            results.append(row)
            continue
        anchor = part_anchors.get(ref, anchors.get(group["id"], ((x0+x1)/2, (y0+y1)/2)))
        location = best_location(planes, side, options, anchor)
        if location is None:
            row["state"] = "unplaced"
            pending.append((group, row, footprint))
        else:
            _, x, y, angle, px0, py0, width, height, pad_rects = location
            face.fill(x, y, width, height)
            for bx0, by0, bx1, by1 in pad_rects:
                planes[OPPOSITE[side]].fill(x+bx0, y+by0, bx1-bx0, by1-by0)
            X, Y = face.x + x * GRID - px0, face.y + y * GRID - py0
            footprint.SetOrientationDegrees(angle)
            footprint.SetPosition(point(X, Y))
            row.update({"state": "placed", "x_mm": round(X, 3), "y_mm": round(Y, 3),
                        "side": side, "angle_deg": angle})
        results.append(row)

    outside = [footprint for footprint in original
               if not (x0 <= k.ToMM(footprint.GetPosition().x) <= x1 and
                       y0 <= k.ToMM(footprint.GetPosition().y) <= y1)]
    rightmost = max([x1, *(rectangle(footprint.GetBoundingBox(False, False))[2]
                           for footprint in outside)])
    tray_x = rightmost + 18
    tray_y = y0 + 8
    for group_id, entries in groupby(sorted(pending, key=lambda item: item[0]["id"]),
                                     key=lambda item: item[0]["id"]):
        add_title(board, f"UNPLACED {group_id.upper()}", tray_x + 29, tray_y - 5)
        for index, (_, row, footprint) in enumerate(entries):
            X, Y = tray_x + index % 5 * 15, tray_y + index // 5 * 12
            footprint.SetOrientationDegrees(0)
            footprint.SetPosition(point(X, Y))
            row.update({"x_mm": round(X, 3), "y_mm": round(Y, 3)})
        tray_y = Y + 23
    add_title(board, "CV PLACEMENT STUDY - NO FABRICATION", (x0+x1)/2, y0-4)
    check_result(board, [row for row in results if row["state"] != "existing"], current)
    path = output / f'{target["id"]}.kicad_pcb'
    if not k.SaveBoard(str(path), board):
        raise ValueError(f"Cannot save {path}")
    return {"board": target["id"], "bounds_mm": bounds, "base_footprints": len(current),
            "base_outside": sorted(footprint.GetReference() for footprint in outside),
            "candidate_parts": sorted(results, key=lambda row: row["ref"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path, help="Trial JSON with source paths relative to this file.")
    parser.add_argument("--inventory", type=Path, default=HERE / "candidate-parts.json")
    parser.add_argument("--technology", choices=["tht", "smt"], default="tht")
    parser.add_argument("--libraries", required=True, type=Path, help="Installed KiCad footprint directory.")
    parser.add_argument("--lib-extra", action="append", default=[], type=Path)
    parser.add_argument("--base", action="append", default=[], metavar="BOARD=PATH",
                        help="Override a trial base with a different package variant.")
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    case = json.loads(args.case.read_text())
    inventory = json.loads(args.inventory.read_text())["groups"]
    references = [part["ref"] for group in inventory for part in group["parts"]]
    if len(references) != len(set(references)):
        parser.error("Candidate inventory must use unique references")
    overrides = {}
    for option in args.base:
        board_id, separator, path = option.partition("=")
        if not separator or not path or board_id in overrides:
            parser.error("--base expects one BOARD=PATH entry per board")
        overrides[board_id] = Path(path)
    if overrides.keys() - {target["id"] for target in case["boards"]}:
        parser.error("--base refers to an unknown trial board")

    args.out.mkdir(parents=True, exist_ok=True)
    assigned, reports = [], []
    for target in case["boards"]:
        groups = [group for group in inventory
                  if target["groups"] == ["*"] or group["id"] in target["groups"]]
        assigned.extend(group["id"] for group in groups)
        source = overrides.get(target["id"], args.case.parent / target["source"])
        if args.technology == "smt" and target.get("smt_anchors_file"):
            anchors = json.loads((args.case.parent / target["smt_anchors_file"]).read_text())
            target = {**target, **anchors}
        reports.append(place_board(source, target, groups,
                                   args.technology, [args.libraries, *args.lib_extra], args.out))
    if Counter(assigned) != Counter(group["id"] for group in inventory):
        parser.error("Each trial must represent every candidate group exactly once")
    for report in reports:
        counts = Counter(part["state"] for part in report["candidate_parts"])
        print(report["board"], dict(counts))
    (args.out / "placement.json").write_text(json.dumps(reports, indent=2) + "\n")


if __name__ == "__main__":
    main()
