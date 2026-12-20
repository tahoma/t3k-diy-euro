"""Inventory KiCad 10 library-mismatch markers. Output CSV, never a pass verdict."""

import argparse
import csv
import json
from pathlib import Path
import sys
from uuid import UUID

RULE = "lib_footprint_mismatch"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def saved_exclusions(project):
    saved = {}
    for key, comment in read(project)["board"]["design_settings"]["drc_exclusions"]:
        fields = key.split("|")
        if fields[0] != RULE:
            continue
        _, x, y, uid, second = fields
        uid = UUID(uid)
        if not uid.int or UUID(second).int or uid in saved:
            raise ValueError(f"ambiguous footprint exclusion: {key}")
        saved[uid] = comment
    return saved


def markers(path, board):
    report = read(path)
    if (report["source"] != board or not report["kicad_version"].startswith("10.")
            or set(report["included_severities"]) != {"error", "warning", "exclusion"}):
        raise ValueError(f"{path}: need KiCad 10 all-severity DRC for {board}")
    if any(item["key"] == RULE for item in report["ignored_checks"]):
        raise ValueError(f"{path}: {RULE} is disabled")
    found = {}
    for marker in report["violations"]:
        if marker["type"] != RULE:
            continue
        item, = marker["items"]
        uid = UUID(item["uuid"])
        if not uid.int or uid in found:
            raise ValueError(f"{path}: ambiguous footprint UUID {uid}")
        state = "excluded" if marker.get("excluded", False) else "active"
        found[uid] = (item["description"], state, marker.get("comment", ""))
    return found


def inventory(project, report, prior=None):
    board = project.with_suffix(".kicad_pcb").name
    saved = saved_exclusions(project)
    current = markers(report, board)
    previous = markers(prior, board) if prior else {}
    for uid in sorted(saved.keys() | current.keys() | previous.keys()):
        old_name, old_state, old_reason = previous.get(uid, ("", "absent", ""))
        name, state, reason = current.get(uid, ("", "absent", ""))
        yield (str(uid), name or old_name, old_state if prior else "unknown", state,
               "yes" if uid in saved else "no", saved.get(uid, ""), reason, old_reason)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="current .kicad_pro")
    parser.add_argument("report", type=Path, help="--severity-all DRC JSON")
    parser.add_argument("--prior", type=Path, help="earlier all-severity DRC, same board name")
    args = parser.parse_args()
    try:
        rows = list(inventory(args.project, args.report, args.prior))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        parser.error(f"cannot inventory footprint exclusions: {error}")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("uuid", "item", "prior", "current", "saved", "saved_reason",
                     "reported_reason", "prior_reason"))
    writer.writerows(rows)


if __name__ == "__main__":
    main()
