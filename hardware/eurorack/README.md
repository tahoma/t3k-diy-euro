# T3K Eurorack PCB projects

Open the projects in KiCad 10. Each main project uses landscape US Letter
(8.5 × 11 in) throughout its schematic. Select **Actual size** when printing.

| Project                                                                | Role                                                                                     |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| [Shared processing board](processor/t3k-euro-processor.kicad_pro)      | Seed3 and the common processing circuitry. Includes the provisional 28 × 113 mm outline. |
| [Mono v1 I/O](mono-v1-io/t3k-euro-mono-v1-io.kicad_pro)                | 6 HP product front end. Front-end ID 0x1.                                                |
| [Stereo v1 I/O](stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pro)          | 8 HP product front end. Front-end ID 0x2.                                                |
| [Mated Dev reference](dev-v1-io/t3k-euro-dev-v1-io.kicad_pro)          | Earlier direct-mate bench draft, retained as the starting point for Dev v2.              |

Use the [inter-board draft](../../docs/eurorack/dev-v1-board-interface.md) for board ownership,
candidate connector numbering and spacing. Use the [panel studies](../../docs/eurorack/front-panel-sketch.md)
for control positions and provisional envelopes.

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
If the through-hole trial exposes a routing or fit constraint, capture a targeted large or
medium hand-solderable SMT passive placement for comparison. Record the routing, cost and
kit assembly trade-offs before owner selection.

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

Overview previews for the [mated Dev reference](../../docs/eurorack/figures/dev-v1-io-overview-draft.png),
[Mono v1](../../docs/eurorack/figures/mono-v1-io-overview.png),
[Stereo v1](../../docs/eurorack/figures/stereo-v1-io-overview.png) and
[the shared processor](../../docs/eurorack/figures/processor-overview.png).

Start stock audio and USB smoke tests with a pedal-compatible bench fixture. Use the
[first Mono audio checklist](../../docs/eurorack/dev-v1-board-interface.md#first-mono-audio-with-the-pedal-firmware)
before the push-encoder test in [#95](https://github.com/tahoma/t3k-diy-euro/issues/95).
The [product I/O drafts](../../docs/eurorack/product-io-draft.md) describe the
fixed jack and gate circuits, exposed probe pads, and processor board interface.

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
