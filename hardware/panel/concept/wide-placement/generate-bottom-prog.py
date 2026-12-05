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
    wide = baseline[variant]
    model = panel.load_model(HERE.parent / ("mono-layout.json" if variant == "mono" else "layout.json"))
    (layout,) = model["layouts"]
    rack = baseline["common"]["rack_mount"]
    assert len(rack["row_y_mm"]) == len(wide["rack_slot_width_mm"])
    layout.update(id=variant, hp=wide["hp"])
    layout["panel_mark"].update(wide["panel_mark"])
    layout["rack_mount"] = {
        **rack,
        "slots": [(x, y, span) for y, span in zip(rack["row_y_mm"], wide["rack_slot_width_mm"])
                  for x in wide["rack_slot_x_mm"]],
    }
    layout["prog_mount"].update(horizontal=True, screw_pitch_mm=study["prog_screw_pitch_mm"])
    indicator = model["envelopes"]["led"]
    indicator["front"].update(width_mm=2.00, height_mm=2.00)
    indicator["mounting"] = {"shape": "circle", "width_mm": 2.70, "height_mm": 2.70}
    lift = study["control_bank_lift_mm"]
    parameters = (
        ("pot_drive", "pot_noise_gate", "pot_level"),
        ("pot_bass", "pot_mid", "pot_treble"),
    )
    mono_pots = {
        name: (x, y)
        for row, y in zip(parameters, study["mono_parameter_rows_mm"], strict=True)
        for name, x in zip(row, study["mono_parameter_columns_mm"], strict=True)
    }
    for part in layout["placements"]:
        name = part["id"]
        x, y = wide["centers"][name]
        if name == "usb":
            x, y = wide["width_mm"] / 2, study["prog_y_mm"]
            part.update(rotation_deg=0, label_x_mm=x, label_y_mm=study["prog_label_y_mm"])
        elif name in study[variant]:
            x, y = study[variant][name]
            part.update(label_x_mm=x, label_y_mm=study["preset_label_y_mm"])
        else:
            y -= lift
            if "label_y_mm" in part:
                part["label_y_mm"] -= lift
            if "label_x_mm" in part:
                part["label_x_mm"] = wide["label_centers"].get(name, x)
        if name in wide["jack_angles_deg"]:
            part["rotation_deg"] = -wide["jack_angles_deg"][name]
        if name in ("led_l", "led_r"):
            part["label"] = ""
            if variant == "stereo":
                side = name[-1]
                switch_x, switch_y = wide["centers"][f"toggle_{side}"]
                jack_x, jack_y = wide["centers"][f"gate_{side}"]
                x = (switch_x + jack_x) / 2
                y = (switch_y + jack_y) / 2 - lift
        if variant == "mono" and name in ("toggle_l", "gate_l", "led_l"):
            bypass = study["mono_bypass"]
            center_column = wide["centers"]["cv_noise_gate"][0]
            y = bypass["row_y_mm"]
            if name == "gate_l":
                x = (center_column + wide["centers"]["cv_level"][0]) / 2
                part["rotation_deg"] = -bypass["gate_jack_angle_deg"]
            elif name == "led_l":
                x = center_column
            else:
                x = (wide["centers"]["cv_drive"][0] + center_column) / 2
                part.update(label_x_mm=center_column, label_y_mm=bypass["legend_y_mm"])
        if variant == "mono" and name in mono_pots:
            x, y = mono_pots[name]
            part.update(label_x_mm=x, label_y_mm=y + 8.40)
        if name in ("led_l", "led_r"):
            x -= study["bypass_led_toward_toggle_mm"]
        if name in ("toggle_l", "toggle_r"):
            part["rotation_deg"] = study["bypass_toggle_angle_deg"]
        if variant == "stereo" and name.startswith("pot_") and name != "pot_preset":
            pot_drop = study["stereo_pot_drop_mm"]
            y += pot_drop
            part["label_y_mm"] += pot_drop
        part.update(x_mm=x, y_mm=y)
    return model


def render_variant(variant, baseline, study, x_offset):
    model = panel_model(variant, baseline, study)
    (layout,) = model["layouts"]
    wide = baseline[variant]

    report = panel.diagnostic(model, layout)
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
