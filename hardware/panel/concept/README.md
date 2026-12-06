# Eurorack front-panel concepts

The working designs are **euT3K (8 HP Mono)** and **euT3Ks (10 HP Stereo)**.
Each has six parameter pots, a two-digit PRESET display, and a push encoder.
Both place PROG at the bottom. See the
[working panels and control centers](../../../docs/eurorack/front-panel-sketch.md#working-bottom-prog-layout)
and the [native FR-4 faceplates](../../eurorack/front-panels/README.md).

![euT3K and euT3Ks bottom-PROG front panels](wide-placement/bottom-prog-fronts.png)

## Source dimensions

[Bottom-PROG datums](wide-placement/bottom-prog.json) set the shared vertical
spacing, horizontal PROG, top PRESET group and jack rows.
[Shared dimensions and artwork](wide-placement/layout-centers.json) supply
panel widths, rack slots, wordmarks and the starting centers for the layout
generator. The [Mono](mono-layout.json) and [Stereo](layout.json) templates
supply the control inventory and modeled hardware envelopes.
[Artwork sources](artwork/README.md) explain the label and wordmark geometry.

## Edit and regenerate

From the repository root:

```sh
panel_artwork_dir=hardware/panel/concept/wide-placement
python3 "$panel_artwork_dir/generate-bottom-prog.py"
rsvg-convert -z 2 "$panel_artwork_dir/bottom-prog-fronts.svg" \
  -o "$panel_artwork_dir/bottom-prog-fronts.png"
```

Use KiCad's Python environment to verify the native mechanical centers and
the orientation of jacks and parameter pots.

```sh
python3 tools/check_eurorack_panel_registration.py
```

The [editable SVG](wide-placement/bottom-prog-fronts.svg) uses millimetres.
Print at 100% without page fitting for an actual-size review. The
[print requirements](../../../docs/eurorack/panel-print-requirements.md)
cover lettering, spacing and rack screw clearance. Final assembly
and access checks for actual parts belong to
[#20](https://github.com/tahoma/t3k-diy-euro/issues/20) and
[#107](https://github.com/tahoma/t3k-diy-euro/issues/107).
