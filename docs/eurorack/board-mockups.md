# T3K Eurorack board previews

## 8 HP Mono and 10 HP Stereo

![8 HP euT3K and 10 HP euT3Ks front panel mockups](../../hardware/panel/concept/wide-placement/wider-fronts.png)

Both panels use centered wordmarks, four rack slots, the right-edge
screw-mounted PROG position and the centered selector layout. [Panel drawing and control centers](front-panel-sketch.md#single-sided-assembly-study)

![Both PCB faces for Mono I/O, shared Processing, and Stereo I/O](figures/wide-product-pcb-faces.png)

Each I/O PCB puts SMT on the Processing-facing side. The shared
39 × 113 mm Processing PCB puts its SMT on the I/O-facing side. The
rack-facing side carries the Seed3 sockets and rack power connector.
The Processing preview groups the left-audio feedback and bypass
passives with their IC and uses the CV circuit blocks as placement guides.
The board images illustrate provisional placement.
[Circuit-local placement measurements](two-board-cv-feasibility.md#processing-circuit-locality) ·
[Editable PCB face drawing](figures/wide-product-pcb-faces.svg)

![Assembled and exploded 3D views of euT3K and euT3Ks](figures/wide-product-stacks.png)

The assembled views use the nominal 10 mm faceplate-to-I/O gap, 10 mm
I/O-to-Processing gap and 7.11 mm Seed3 seating height. The exploded
views add space between layers for inspection. Both stacks use the
same shifted J1/J2 datums and Seed3 position. Both I/O boards have
the same right-edge PROG socket notch. The shared Processing PCB has
a separate cable withdrawal cutout. The board faces and stacks use
the same cutout outlines. On euT3Ks, C50 and C212 mount on the
Processing-facing side and their plated tails are visible on the
panel side. Component bodies illustrate the placement footprints. Routing, hardware
tolerances and the installed PROG bend and withdrawal at 39.8 mm remain
open. [Editable stack drawing](figures/wide-product-stacks.svg) ·
[Placement results](two-board-cv-feasibility.md#8-hp-mono-and-10-hp-stereo-one-smt-face-per-pcb)

The PCB and stack renderers use the same [placement geometry](../../hardware/eurorack/cv-placement/two-board/wide-placement.json).
Regenerate both figures from the repository root with Node and `rsvg-convert`.

```sh
node docs/eurorack/figures/render-wide-product-pcb-faces.mjs
node docs/eurorack/figures/render-wide-product-stacks.mjs
```

## Native KiCad references

The native KiCad views retain the compact placement references and include
datasheet-derived STEP models for the bench controls and trial mating connectors. The exploded Mono and Stereo studies
use provisional I/O envelopes and exaggerated spacing.
[Mechanical models and sources](../../hardware/eurorack/3d-models/README.md)

### Standalone Dev v1

![Standalone Dev v1 quote baseline bare board and both assemblies, including axial diode alternates](figures/dev-v1-current-assembly.png)

These views show the [quote baseline](dev-v1-placement.md#assembly-and-copper-views).
The active PCB uses the [shared PCA9531 display circuit](dev-v1-indicators.md#display-circuit-and-assembly).

[Full-size bare board](figures/dev-v1-current-bare.png) ·
[Through-hole assembly](figures/dev-v1-current-through-hole.png) ·
[SMT resistor, capacitor and diode assembly](figures/dev-v1-current-smt-passives.png) ·
[Seed3 installed and bench probes](dev-v1-placement.md#seed3-seating-and-probe-access) ·
[Oblique socket detail](figures/dev-v1-dip-socket-detail.png) ·
[Four-layer routing view](figures/dev-v1-routing-layout.png)

[KiCad board](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb) ·
[Placement and routing notes](dev-v1-placement.md)

### Processor-mated Dev v2

![Dev v2 control side and Processor mating side with the J1 and J2 trial sockets](figures/dev-v2-with-control-models.png)

[KiCad board](../../hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pcb) ·
[Fixture notes](dev-v2-mated-fixture.md) ·
[Earlier render](figures/dev-v2-placement-isometric.png)

### Shared Processor v1

![Processor I/O-facing side with J1 and J2 trial stackers and rack-facing side with Seed3 sockets](figures/processor-with-trial-mates.png)

[KiCad board](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pcb) ·
[Stack placement study](dev-v1-board-interface.md#placement-and-spacing-study) ·
[Current courtyard screen](mono-processor-placement-trial.md#processor-v1-fit) ·
[Earlier render](figures/processor-v1-placement-isometric.png)

### Native T3K Mono placement

![Native KiCad Mono I/O trial with Alpha pots, jacks and J1/J2 sockets](figures/mono-v1-native-placement.png)

[Fit findings and editable drawing](mono-processor-placement-trial.md#mono-io-fit)

### T3K Mono and ST3K Stereo

![Exploded Mono and Stereo stacks showing the panel, I/O board envelope, and shared Processor](figures/t3k-mono-st3k-stereo-early-3d.png)

[Large T3K Mono view](figures/mono-v1-early-3d.png) ·
[Large ST3K Stereo view](figures/stereo-v1-early-3d.png) ·
[Panel design](front-panel-sketch.md) ·
[Mesh and rendering source](figures/render-early-panel-stacks.py)
