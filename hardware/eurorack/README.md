# T3K Eurorack PCB projects

Open the projects in KiCad 10. Each main project uses landscape US Letter
(8.5 × 11 in) throughout its schematic. Select **Actual size** when printing.

| Project                                                           | Role                                                                                     |
| ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| [Single-board Dev v1](dev-v1/t3k-euro-dev-v1.kicad_pro)           | Routed bench PCB with Seed3, full Mono/Stereo I/O and all 16 front-end IDs.              |
| [Shared processing board](processor/t3k-euro-processor.kicad_pro) | Seed3 and the common processing circuitry. Uses the 39 × 113 mm placement outline.       |
| [Mono v1 I/O](mono-v1-io/t3k-euro-mono-v1-io.kicad_pro)           | 8 HP product front end target. Front-end ID 0x1.                                         |
| [Stereo v1 I/O](stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pro)     | 10 HP euT3Ks front end target. Front-end ID 0x2.                                         |
| [Processor-mated Dev v2](dev-v2/t3k-euro-dev-v2.kicad_pro)        | Bench I/O, section isolation, fixed ID 0x3 and the common Processor mating pattern.      |

Use the [inter-board draft](../../docs/eurorack/dev-v1-board-interface.md) for board ownership,
candidate connector numbering and spacing. Use the [panel studies](../../docs/eurorack/front-panel-sketch.md)
for control positions and provisional envelopes. Open the native [FR-4 front plates](front-panels/README.md)
for the faceplate artwork and [product stencils](stencils/README.md) for the paste-layer
Gerbers and aperture review.

[Board and assembly views](../../docs/eurorack/board-mockups.md) ·
[Fabrication waves](../../docs/eurorack/fabrication-waves.md) ·
[Dev v2 fixture](../../docs/eurorack/dev-v2-mated-fixture.md)

## Placement alongside schematic capture

Open the [processor placement draft](processor/t3k-euro-processor.kicad_pcb) in KiCad.
The 39 × 113 mm placement draft includes the Seed3 sockets, J1/J2/J3, power,
audio, CV and control circuitry. Routing follows the placement review. Reconcile edits with the schematic
using **Update PCB from Schematic**. Review additions and removals before applying
them so existing footprints keep their placement and schematic identity.

Use schematic-linked footprints when the package is known. Keep unselected
connector bodies, cable paths and other mechanical reservations on drawing or
mechanical layers. Fit the fixed hardware and access volumes first, then place
enough audio, power and CV components to see whether the return paths and routing
channels are credible. Use the 8 HP Mono stack to size the shared processor.
Continue the existing Processing v1, Mono v1 and Stereo v1 projects as the
three product layouts. Apply the widened placement, targeting one SMT assembly
face per PCB. [Two-board study](../../docs/eurorack/two-board-cv-feasibility.md)
Keep fitted connectors and panel mechanics through-hole. Review routing, rework
access and assembly cost before selecting the exact parts and freezing the layout.
Use the [earlier full CV study](../../docs/eurorack/full-cv-placement.md) to compare
the archived trials. [Product layout decision](../../docs/eurorack/decisions/0011-single-product-v1-layouts.md)

Use KiCad's **3D Viewer** for individual boards and STEP exports for the mechanical
assembly. KiCad's **Physical Stackup** describes the layers within one PCB. The
faceplate, board spacing, mating and withdrawal volumes are reviewed in the
separate [assembly model](../../docs/eurorack/dev-v1-board-interface.md#kicad-placement-and-assembly-preview).

The [10 mm fit coupon](fit-coupon/README.md) has small unpowered Mono and Stereo layouts,
1:1 drill sheets, fabrication exports and bench checks. The separate passive J1/J2 coupon
will check the product mating interface before the powered Dev v2 fixture.
[#110 coupon design](https://github.com/tahoma/t3k-diy-euro/issues/110) ·
[#111 physical checks](https://github.com/tahoma/t3k-diy-euro/issues/111) ·
[#112 Dev v2](https://github.com/tahoma/t3k-diy-euro/issues/112)

Each project opens on **Board overview** (page 1). Open a child by double-clicking
its sheet box or selecting it in the schematic hierarchy. The shared processor
has **Rack power**, **Front-end connectors**, **Seed3 carrier and power**,
**Left audio stage**, and **Left bypass receiver**. Dev v2 and Stereo carry their own
right audio stage and right bypass receiver. **Front-end connectors** includes
the processor-side bias and optional edge filtering for the **SEL encoder** sheet
on each mated I/O board. The product placement and Dev v2 use the same
50-contact J1/J2/J3 interface. Dev v2 mates upward to Processing. See the
[Dev v2 fixture guide](../../docs/eurorack/dev-v2-mated-fixture.md) and the
[interface draft](../../docs/eurorack/dev-v1-board-interface.md).

The product processor hardwires the protected rack-derived feed to Seed3 VIN and
the left codec output to its driver. Power-source selection, VIN isolation and the
left codec output bridge are on standalone Dev v1 for the
[bench checks](../../docs/eurorack/dev-v1-board-interface.md#dev-v1-bench-power-draft-14).

Overview previews for [Mono v1](../../docs/eurorack/figures/mono-v1-io-overview.png),
[Stereo v1](../../docs/eurorack/figures/stereo-v1-io-overview.png) and
[the shared processor](../../docs/eurorack/figures/processor-overview.png).

## Dev v1 bench board

Open the [Board overview](dev-v1/t3k-euro-dev-v1.kicad_sch) for the circuit
hierarchy and the [routed PCB](dev-v1/t3k-euro-dev-v1.kicad_pcb) for the native
layout. The [layout and fabrication review](../../docs/eurorack/dev-v1-placement.md)
links the current assembly and copper figures, drilling checks, and shop quote
specification. Use the [purchasing BOM](../../docs/eurorack/dev-v1-purchasing-bom.md)
to stage the first-power and full-fixture orders.

After assembly, use the [first-power and stock pedal smoke plan](../../docs/eurorack/dev-v1-bringup.md).
Qualify bench power, left audio and the Seed3 USB connection before exercising
the push encoder on the existing four-slot workflow. [#108 design](https://github.com/tahoma/t3k-diy-euro/issues/108) ·
[#109 assembly and checks](https://github.com/tahoma/t3k-diy-euro/issues/109) ·
[#3 stock smoke test](https://github.com/tahoma/t3k-diy-euro/issues/3) ·
[#95 encoder milestone](https://github.com/tahoma/t3k-diy-euro/issues/95)

- [Bench power and 16-pin rack inlet](../../docs/eurorack/dev-v1-board-interface.md#dev-v1-bench-power-draft-14)
- [Left and right audio and the 16-code Panel ID selector](../../docs/eurorack/dev-v1-audio-and-id.md)
- [Pot/CV conditioning, plug detection, SEL encoder and SEL.CV](../../docs/eurorack/dev-v1-control-sections.md)
- [Seed3 bypass controls and bench checks](../../docs/eurorack/dev-v1-bypass-controls.md)
- [Onboard display, FX indicators and I²C accessory provision](../../docs/eurorack/dev-v1-indicators.md)
- [Optional onboard MIDI and Select Bus experiments](../../docs/eurorack/dev-v1-midi-select-bus.md#standalone-dev-v1)

## Standalone circuit prototypes and product references

The [#15 parameter and SEL.CV prototypes](../../docs/eurorack/protected-cv-prototypes.md)
and optional [MIDI and Select Bus receivers](../../docs/eurorack/dev-v1-midi-select-bus.md)
open as separate KiCad projects. The parameter and SEL.CV prototypes use landscape
US Tabloid (11 × 17 in) to keep their circuits and annotations legible. The MIDI
and Select Bus prototypes use landscape US Letter.

The [working panel and stack](../../docs/eurorack/usb-c-adapter.md#shared-mechanical-placement-and-seating)
use a 39 × 113 mm Processing outline, three physical mates and the
bottom-PROG route. Review those datums in the current KiCad floorplan.

The [PROG assembly](../../docs/eurorack/usb-c-adapter.md) uses a stock
factory-terminated extender with a direct faceplate mount. Selection and
physical fit remain open. The [V1 design BOM](../../docs/eurorack/v1-design-bom.md)
budgets the circuit boards and front art. The PROG extender and screws are
unpriced until fit is verified. Product I/O outlines, placement and routing are open.
