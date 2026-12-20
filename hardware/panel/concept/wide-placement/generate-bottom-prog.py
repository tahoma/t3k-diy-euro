#!/usr/bin/env python3
"""Render current wide panels with bottom PROG and matching parameter rows."""

import importlib.util
import json
import math
from pathlib import Path


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("panel_generator", HERE.parent / "generate.py")
panel = importlib.util.module_from_spec(spec)
spec.loader.exec_module(panel)


def read(name):
    return json.loads((HERE / name).read_text())


def panel_model(variant, baseline, study):
    """Use one set of working centers for the sketches, stack, KiCad and artwork."""
    wide = baseline[variant]
    common = baseline["common"]
    mono = variant == "mono"
    model = json.loads((HERE.parent / "controls.json").read_text())
    model["panel"]["height_mm"] = baseline["height_mm"]
    for kind, window in (("usb", "PROG_aperture_mm"), ("display", "PRESET_window_mm")):
        w, h = common[window]
        model["envelopes"][kind]["front"].update(width_mm=w, height_mm=h)

    inventory = {}
    for item in model["inventory"]:
        if mono and item.get("channel") == "r":
            continue
        if mono and "mono_label" in item:
            item["label"] = item["mono_label"]
        item["label_style"] = item.get(f"{variant}_style", "print")
        inventory[item["id"]] = item
    model["inventory"] = list(inventory.values())

    rack = common["rack_mount"]
    assert len(rack["row_y_mm"]) == len(wide["rack_slot_width_mm"])
    slots = [(x, y, span) for y, span in zip(rack["row_y_mm"], wide["rack_slot_width_mm"])
             for x in wide["rack_slot_x_mm"]]
    layout = {
        "id": variant, "hp": wide["hp"],
        "panel_mark": wide["panel_mark"],
        "rack_mount": {**rack, "slots": slots},
        "prog_mount": {
            "screw_pitch_mm": study["prog_screw_pitch_mm"],
            "illustrative_head_diameter_mm": common["PROG_head_diameter_mm"],
        },
    }
    placements = {}

    def place(name, x, y, label_y=None, label_x=None, **extra):
        if name in placements:
            raise ValueError(f"Duplicate {variant} placement for {name}")
        part = {"id": name, "x_mm": x, "y_mm": y, **extra}
        if inventory[name]["label"]:
            assert label_y is not None
            part.update(label_x_mm=x if label_x is None else label_x, label_y_mm=label_y)
        if inventory[name]["kind"] in panel.JACK_KINDS:
            part["rotation_deg"] = -study["signal_jack_angle_deg"]
        placements[name] = part

    for name, x in study["preset_columns_mm"][variant].items():
        y = study["preset_display_y_mm"] if name == "display" else study["preset_control_y_mm"]
        place(name, x, y, study["preset_label_y_mm"])

    rows = (("drive", "noise_gate", "level"), ("bass", "mid", "treble"))
    jacks = study["signal_jack_rows_mm"]
    pot_x = study["parameter_columns_mm"][variant]
    cv_x = study["cv_columns_mm"][variant]
    jack_rows = (("parameter_cv", 6.50), ("eq_cv", 6.25))
    assert len(rows) == len(study["parameter_rows_mm"]) == len(jack_rows)
    assert all(len(row) == len(pot_x) == len(cv_x) for row in rows)
    for names, pot_y, (row, offset) in zip(rows, study["parameter_rows_mm"], jack_rows):
        for key, x, jack_x in zip(names, pot_x, cv_x):
            place(f"pot_{key}", x, pot_y, pot_y + 8.40)
            place(f"cv_{key}", jack_x, jacks[row], jacks[row] + offset)

    if mono:
        audio = dict(zip(("audio_in_l", "cv_preset", "audio_out_l"), cv_x))
        # Center the toggle and jack between adjacent signal columns.
        pairs = {"l": ((cv_x[0] + cv_x[1]) / 2, cv_x[1], (cv_x[1] + cv_x[2]) / 2)}
    else:
        audio = study["stereo_audio_columns_mm"]
        pairs = {}
        for side in ("l", "r"):
            left, right = audio[f"audio_in_{side}"], audio[f"audio_out_{side}"]
            pairs[side] = (left, (left + right) / 2, right)
    for name, x in audio.items():
        place(name, x, jacks["audio"], jacks["audio"] + 6.55)
    for side, (toggle, center, gate) in pairs.items():
        y = study["bypass_row_y_mm"]
        place(f"toggle_{side}", toggle, y, study["bypass_legend_y_mm"], center,
              rotation_deg=study["bypass_toggle_angle_deg"])
        place(f"led_{side}", center - study["bypass_led_toward_toggle_mm"], y)
        place(f"gate_{side}", gate, y)

    place("usb", wide["width_mm"] / 2, study["prog_y_mm"], study["prog_label_y_mm"])
    order = model["draw_order"][variant]
    assert placements.keys() == inventory.keys() == set(order) and len(order) == len(placements)
    layout["placements"] = [placements[name] for name in order]
    model["layouts"] = [layout]
    return model


def render_variant(variant, baseline, study, x_offset):
    model = panel_model(variant, baseline, study)
    (layout,) = model["layouts"]
    wide = baseline[variant]

    report = panel.diagnostic(model, layout)
    assert report["panel_width_mm"] == wide["width_mm"]
    assert not report["inventory_errors"]
    for face in ("front", "mounting"):
        result = report["layers"][face]
        assert not result["out_of_panel"], (variant, face, result["out_of_panel"])
        assert not result["overlaps"], (variant, face, result["overlaps"])
        assert not result["illustrative_rail_band_intrusions"], (variant, face, result["illustrative_rail_band_intrusions"])

    # The screws are separate from the receptacle envelope in the panel renderer.
    px, py = wide["width_mm"] / 2, study["prog_y_mm"]
    common = baseline["common"]
    pitch = layout["prog_mount"]["screw_pitch_mm"]
    radius = common["PROG_head_diameter_mm"] / 2
    inventory = {part["id"]: part for part in model["inventory"]}
    for sx in (px - pitch / 2, px + pitch / 2):
        head = {"shape": "circle", "x": sx, "y": py, "w": 2 * radius, "h": 2 * radius}
        for part in layout["placements"]:
            shape = panel.shape(part, model["envelopes"][inventory[part["id"]]["kind"]], "mounting")
            assert not panel.intersects(head, shape), (variant, part["id"], "PROG screw")
        for rx, ry, slot in layout["rack_mount"]["slots"]:
            travel = (slot - 3.0) / 2
            distance = math.hypot(max(0, abs(rx - sx) - travel), ry - py)
            assert distance >= radius + 3.5 + 0.50, (variant, "PROG screw to rack screw")

    center = x_offset + wide["width_mm"] / 2
    return [
        panel.text(center, 6, f'{wide["panel_mark"]["name"]} · {wide["hp"]} HP {variant.title()}',
                   2.5, extra='font-weight="700"'),
        panel.text(center, 9.8, f'{wide["width_mm"]:.2f} × {baseline["height_mm"]:.2f} mm', 1.55),
        panel.panel_svg(model, layout, report, x=x_offset, y=13),
    ]


def main():
    baseline, study = read("layout-centers.json"), read("bottom-prog.json")
    width, height = 113, 151
    drawing = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" '
        f'viewBox="0 0 {width} {height}">',
        '<title>euT3K and euT3Ks with bottom PROG</title>', panel.SVG_DEFS, panel.SVG_STYLE,
        f'<rect width="{width}" height="{height}" fill="#f6f8fa"/>',
        *render_variant("mono", baseline, study, 7),
        *render_variant("stereo", baseline, study, 55),
        panel.text(width / 2, 147, 'Bottom PROG placement trial · cable fit pending', 1.45),
        '</svg>',
    ]
    (HERE / "bottom-prog-fronts.svg").write_text("\n".join(drawing) + "\n")


if __name__ == "__main__":
    main()
