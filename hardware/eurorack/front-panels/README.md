# FR-4 front plates

## Layered paisley

| Front plate   | Outline (mm)   | Native KiCad project                                | PCB source                                          |
| ------------- | -------------- | --------------------------------------------------- | --------------------------------------------------- |
| euT3K Mono    | 40.34 × 128.50 | [8 HP project](euT3K-mono-panel.kicad_pro)          | [8 HP board](euT3K-mono-panel.kicad_pcb)            |
| euT3Ks Stereo | 50.50 × 128.50 | [10 HP project](euT3Ks-stereo-panel.kicad_pro)      | [10 HP board](euT3Ks-stereo-panel.kicad_pcb)        |

![euT3K Mono and euT3Ks Stereo FR-4 front plate artwork](fr4-front-panels.png)

The paisley uses covered front copper for the nested teardrops, scalloped
borders and curling vines. [Editable paisley preview](fr4-front-panels.svg)

## Speaker grille weave

The alternate pattern pairs diagonal copper strands and changes direction at
each crossing, like woven speaker grille cloth. The strands are 0.46 mm wide
with nominal 0.30 mm gaps. [Editable grille preview](speaker-grille/fr4-speaker-grille-front-panels.svg)

| Front plate   | Native KiCad project                                                                | PCB source                                                                        |
| ------------- | ----------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| euT3K Mono    | [8 HP grille project](speaker-grille/euT3K-mono-speaker-grille-panel.kicad_pro)     | [8 HP grille board](speaker-grille/euT3K-mono-speaker-grille-panel.kicad_pcb)     |
| euT3Ks Stereo | [10 HP grille project](speaker-grille/euT3Ks-stereo-speaker-grille-panel.kicad_pro) | [10 HP grille board](speaker-grille/euT3Ks-stereo-speaker-grille-panel.kicad_pcb) |

![euT3K Mono and euT3Ks Stereo with the speaker grille weave](speaker-grille/fr4-speaker-grille-front-panels.png)

## Shared fabrication geometry

Both patterns use 1.6 mm FR-4, black solder mask over the patterned copper
and white front silkscreen for the outlined wordmarks and legends. The rear
has no printed artwork. The previews simulate the subtle contrast. Verify
the finish and visibility on a physical plate.

The [working panel layout](../../../docs/eurorack/front-panel-sketch.md) supplies
the shaft centers, jack grid and 5.4 × 3.2 mm rack slots. Both plates use a
16 × 8.5 mm display window. The PROG cutout and 16 mm mounting-screw pitch are
provisional and the mounting holes allow for M2 screws. Confirm the actual
extender flange, toggle fit and routed corner radii with the stock hardware and
board shop before fabrication. [Mechanical fit #20](https://github.com/tahoma/t3k-diy-euro/issues/20)

Regenerate the native plates and vector previews from the active outline
artwork and the [paisley](paisley.py) or [grille](speaker_grille.py) copper
source. Run these commands from the repository root.

```sh
uv run --script hardware/eurorack/front-panels/generate.py
rsvg-convert -w 890 -o hardware/eurorack/front-panels/fr4-front-panels.png hardware/eurorack/front-panels/fr4-front-panels.svg
uv run --script hardware/eurorack/front-panels/generate.py --texture grille
rsvg-convert -w 1650 -o hardware/eurorack/front-panels/speaker-grille/fr4-speaker-grille-front-panels.png hardware/eurorack/front-panels/speaker-grille/fr4-speaker-grille-front-panels.svg
```

Run KiCad DRC for each plate and review the plotted front copper, solder mask and
silkscreen against the cutouts and nonplated drill export. Follow the
[panel print requirements](../../../docs/eurorack/panel-print-requirements.md)
for the finished artwork.
