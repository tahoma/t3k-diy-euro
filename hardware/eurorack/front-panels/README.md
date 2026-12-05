# FR-4 front plates

| Front plate   | Outline (mm)   | Native KiCad project                                | PCB source                                          |
| ------------- | -------------- | --------------------------------------------------- | --------------------------------------------------- |
| euT3K Mono    | 40.34 × 128.50 | [8 HP project](euT3K-mono-panel.kicad_pro)          | [8 HP board](euT3K-mono-panel.kicad_pcb)            |
| euT3Ks Stereo | 50.50 × 128.50 | [10 HP project](euT3Ks-stereo-panel.kicad_pro)      | [10 HP board](euT3Ks-stereo-panel.kicad_pcb)        |

![euT3K Mono and euT3Ks Stereo FR-4 front plate artwork](fr4-front-panels.png)

Use 1.6 mm FR-4 with black solder mask and white front silkscreen. Nested paisley teardrops, scalloped borders and curling vines are all
in covered front copper. The white outlines, wordmarks and legends are silkscreen.
The rear has no printed artwork. The [editable preview](fr4-front-panels.svg)
exaggerates the small difference between covered copper and the surrounding
black field. Verify the finish and contrast on the first physical plate.

The [working panel layout](../../../docs/eurorack/front-panel-sketch.md) supplies
the shaft centers, jack grid and 5.4 × 3.2 mm rack slots. Both plates use a
16 × 8.5 mm display window. The PROG cutout and 16 mm mounting-screw pitch are
provisional and the mounting holes allow for M2 screws. Confirm the actual
extender flange, toggle fit and routed corner radii with the stock hardware and
board shop before fabrication. [Mechanical fit #20](https://github.com/tahoma/t3k-diy-euro/issues/20)

Regenerate both KiCad plates and the vector preview from the active outline
artwork and [paisley source](paisley.py). Run these commands from the repository
root. The generated artwork uses the existing outlined wordmarks and labels.

```sh
uv run --script hardware/eurorack/front-panels/generate.py
rsvg-convert -w 890 -o hardware/eurorack/front-panels/fr4-front-panels.png hardware/eurorack/front-panels/fr4-front-panels.svg
```

Run KiCad DRC for each plate and review the plotted front copper, solder mask and
silkscreen against the cutouts and nonplated drill export. Follow the
[panel print requirements](../../../docs/eurorack/panel-print-requirements.md)
for the finished artwork.
