#!/usr/bin/env python3
"""Check the full candidate ledger for every replay and print the review table."""

import argparse
from collections import Counter
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
CASES = [
    ("dev-v1-tht", "Standalone Dev v1"),
    ("processor-tht", "All CV on Processor v1"),
    ("processor-smt", "All CV on Processor v2"),
    ("mono-core-partition-tht", "Mono v1, core partition"),
    ("mono-io-partition-tht", "Mono v1, I/O partition"),
    ("mono-core-partition-smt", "Mono v2, core partition"),
    ("mono-io-partition-smt", "Mono v2, I/O partition"),
    ("stereo-core-partition-tht", "Stereo v1, core partition"),
    ("stereo-io-partition-tht", "Stereo v1, I/O partition"),
    ("stereo-core-partition-smt", "Stereo v2, core partition"),
    ("stereo-io-partition-smt", "Stereo v2, I/O partition"),
    ("dev-v2-io-partition-smt", "Dev v2 and Processor v2"),
]


def counts(board):
    states = Counter(part["state"] for part in board["candidate_parts"])
    if states.keys() - {"placed", "existing", "unplaced"}:
        raise ValueError(f'Invalid state in {board["board"]}')
    return states["placed"] + states["existing"], states["unplaced"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replay", type=Path)
    args = parser.parse_args()
    candidate = json.loads((HERE / "candidate-parts.json").read_text())
    references = Counter(part["ref"] for group in candidate["groups"] for part in group["parts"])
    rows = []
    for key, label in CASES:
        boards = json.loads((args.replay / key / "placement.json").read_text())
        actual = Counter(part["ref"] for board in boards for part in board["candidate_parts"])
        if actual != references:
            raise ValueError(f"{key}: incomplete or duplicated CV inventory")
        core_count, not_placed = counts(boards[0])
        io_count, io_not_placed = counts(boards[1]) if len(boards) == 2 else ("—", 0)
        tray = sum(len(board["base_outside"]) for board in boards)
        rows.append((label, core_count, io_count, not_placed+io_not_placed, tray))
    header = ("Layout trial", "CV on core or Dev v1", "CV on I/O", "CV in tray", "Other sites in tray")
    widths = [max(len(str(row[i])) for row in [header, *rows]) for i in range(len(header))]
    print("| " + " | ".join(label.ljust(width) for label, width in zip(header, widths)) + " |")
    print("| " + " | ".join("-" * width for width in widths) + " |")
    for row in rows:
        print("| " + " | ".join(str(value).ljust(width) for value, width in zip(row, widths)) + " |")


if __name__ == "__main__":
    main()
