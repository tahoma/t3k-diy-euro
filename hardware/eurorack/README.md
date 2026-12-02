# T3K Eurorack PCB projects

Open the projects in KiCad 10. Each main project uses landscape US Letter
(8.5 × 11 in) throughout its schematic. Select **Actual size** when printing.

| Project                                                                | Role                                                                                     |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| [Single-board Dev v1](dev-v1/t3k-euro-dev-v1.kicad_pro)                | Bench Seed3, power and Mono/Stereo I/O in one schematic draft. Selectable front-end ID.  |
| [Shared processing board](processor/t3k-euro-processor.kicad_pro)      | Seed3 and the common processing circuitry. Includes the provisional 28 × 113 mm outline. |
| [Mono v1 I/O](mono-v1-io/t3k-euro-mono-v1-io.kicad_pro)                | 6 HP product front end. Front-end ID 0x1.                                                |
| [Stereo v1 I/O](stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pro)          | 8 HP product front end. Front-end ID 0x2.                                                |
| [Processor-mated Dev v2](dev-v2/t3k-euro-dev-v2.kicad_pro)             | Bench I/O, section isolation, fixed ID 0x5 and the common Processor mating pattern.                    |
| [Mated Dev reference](dev-v1-io/t3k-euro-dev-v1-io.kicad_pro)          | Earlier direct-mate bench draft, retained as the starting point for Dev v2.              |

Use the [inter-board draft](../../docs/eurorack/dev-v1-board-interface.md) for board ownership,
candidate connector numbering and spacing. Use the [panel studies](../../docs/eurorack/front-panel-sketch.md)
for control positions and provisional envelopes.

[Early 3D board previews](../../docs/eurorack/board-mockups.md) ·
[Fabrication waves](../../docs/eurorack/fabrication-waves.md) ·
[Dev v2 fixture](../../docs/eurorack/dev-v2-mated-fixture.md)

## Placement alongside schematic capture

Open the [processor placement draft](processor/t3k-euro-processor.kicad_pcb) in KiCad.
The 28 × 113 mm outline now has a rough-in of the Seed3 sockets, J1/J2,
power, left audio and the encoder support. The board has no routing. Reconcile edits with the schematic
using **Update PCB from Schematic**. Review additions and removals before applying
them so existing footprints keep their placement and schematic identity.

Use schematic-linked footprints when the package is known. Keep unselected
connector bodies, cable paths and other mechanical reservations on drawing or
mechanical layers. Fit the fixed hardware and access volumes first, then place
enough audio, power and CV components to see whether the return paths and routing
channels are credible. Use the 6 HP stack to size the shared processor.
Continue the existing Processing v1, Mono v1 and Stereo v1 projects as the
three product layouts. Develop both Processing SMT faces and one SMT face on
each I/O board using the [two-board study](../../docs/eurorack/two-board-cv-feasibility.md).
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
**Left audio stage**, and **Left bypass receiver**. The mated Dev reference and Stereo carry their own
right audio stage and right bypass receiver. **Front-end connectors** includes
the processor-side bias and optional edge filtering for the **SEL encoder** sheet
on each mated I/O board. The mated projects use the same J1/J2 pinout and mating arrangement. See the
[interface draft](../../docs/eurorack/dev-v1-board-interface.md).

The product processor hardwires the protected rack-derived feed to Seed3 VIN and
the left codec output to its driver. Power-source selection, VIN isolation and the
left codec output bridge are on standalone Dev v1 for the
[bench checks](../../docs/eurorack/dev-v1-board-interface.md#dev-v1-bench-power-draft-14).

Overview previews for [single-board Dev v1](../../docs/eurorack/figures/dev-v1-standalone-overview.png),
the [mated Dev reference](../../docs/eurorack/figures/dev-v1-io-overview-draft.png),
[Mono v1](../../docs/eurorack/figures/mono-v1-io-overview.png),
[Stereo v1](../../docs/eurorack/figures/stereo-v1-io-overview.png) and
[the shared processor](../../docs/eurorack/figures/processor-overview.png).

Use the single-board Dev v1 project to develop the bench power, Seed3 carrier and left audio
first. After assembly, run the stock audio and USB smoke tests before the four-slot encoder
milestone. [#108 design](https://github.com/tahoma/t3k-diy-euro/issues/108) ·
[#109 assembly and checks](https://github.com/tahoma/t3k-diy-euro/issues/109) ·
[#3 stock smoke test](https://github.com/tahoma/t3k-diy-euro/issues/3) ·
[#95 encoder milestone](https://github.com/tahoma/t3k-diy-euro/issues/95)

For stock bring-up, set defined levels at all six pedal ADCs and isolate new circuits from the
pedal's D1–D4 selector and D24–D27 LED outputs. The stock code starts on preset 1 with no
selector position asserted. An isolated pedal-compatible selector can exercise the other three
positions before #95. See the [pedal pin definitions](../../t3k_pedal.h) and
[#108](https://github.com/tahoma/t3k-diy-euro/issues/108)'s planned bench configuration.

The schematic captures both audio and bypass paths, the SEL encoder and all 16 ID positions.
Review the [standalone placement draft](../../docs/eurorack/dev-v1-placement.md)
and [first-power plan](../../docs/eurorack/dev-v1-bringup.md) before layout release.
The six parameter pots and normalled CV jacks have separate raw and return
probe posts and default-open ADC shunts. SEL.CV retains independent probe
posts and shunts for A6 and D26. Use the existing posts for bounded bench
stimuli while the through-hole conditioner designs are developed.
The optional left analog bypass shares the gate or toggle command. The [onboard FX and two-digit display](../../docs/eurorack/dev-v1-indicators.md)
use independent shunts. The optional 3.3 V I²C accessory branch uses a
stock Qwiic adapter cable. The ordinary control bank retains its onboard pot
references. The optional
[serial receiver](../../docs/eurorack/dev-v1-midi-select-bus.md#standalone-dev-v1)
supports isolated MIDI and a conditioned Select Bus input. See the
[#14 power draft](../../docs/eurorack/dev-v1-board-interface.md#dev-v1-bench-power-draft-14),
[audio and ID guide](../../docs/eurorack/dev-v1-audio-and-id.md) and
[#18 bypass guide](../../docs/eurorack/dev-v1-bypass-controls.md). The [control-section plan](../../docs/eurorack/dev-v1-control-sections.md)
tracks stage isolation for the full Mono/Stereo input inventory. The
[product I/O drafts](../../docs/eurorack/product-io-draft.md) use **Processing board interface**,
fixed jack and gate circuits, and exposed probe pads.

The [#15 parameter and SEL.CV prototypes](../../docs/eurorack/protected-cv-prototypes.md),
[#18 plug-in analog bypass adapter](../../docs/eurorack/dev-v1-bypass-controls.md), and
optional [MIDI and Select Bus receivers](../../docs/eurorack/dev-v1-midi-select-bus.md)
open as separate KiCad projects. The parameter and SEL.CV prototypes use landscape
US Tabloid (11 × 17 in) to keep their circuits and annotations legible. The bypass,
MIDI and Select Bus prototypes use landscape US Letter.

The [PROG assembly](../../docs/eurorack/usb-c-adapter.md) uses a
factory-terminated extender with a direct faceplate mount. Selection and
physical fit remain open. The [V1 design BOM](../../docs/eurorack/v1-design-bom.md)
budgets the circuit boards and front art. The PROG extender and screws are
unpriced until fit is verified. Product I/O outlines, placement and routing are open.
