# T3K Eurorack PCB projects

Open the projects in KiCad 10. The four main board projects have PCB sources
alongside the schematics. Each main project uses landscape US Letter
(8.5 × 11 in) throughout its schematic. Select **Actual size** when printing.

| Project                                                           | Role                                                                                     |
| ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| [Shared processing board](processor/t3k-euro-processor.kicad_pro) | Seed3 and the common processing circuitry. Includes the provisional 28 × 113 mm outline. |
| [Dev v1 I/O](dev-v1-io/t3k-euro-dev-v1-io.kicad_pro)              | Direct-mate bench I/O with test access. Front-end ID 0x0.                                |
| [Mono v1 I/O](mono-v1-io/t3k-euro-mono-v1-io.kicad_pro)           | 6 HP product front end. Front-end ID 0x1.                                                |
| [Stereo v1 I/O](stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pro)     | 8 HP product front end. Front-end ID 0x2.                                                |

Use the [inter-board draft](../../docs/eurorack/dev-v1-board-interface.md) for board ownership,
candidate connector numbering and spacing. Use the [panel studies](../../docs/eurorack/front-panel-sketch.md)
for control positions and provisional envelopes.

The [10 mm fit coupon](fit-coupon/README.md) has small unpowered Mono and Stereo layouts,
1:1 drill sheets, fabrication exports and bench checks.

Each project opens on **Board overview** (page 1). Open a child by double-clicking
its sheet box or selecting it in the schematic hierarchy. The shared processor
has **Rack power and service**, **Front-end connectors**, **Seed3 carrier and power**,
two **Audio stage** sheets, and **Bypass receivers**. The I/O projects use the same
Rev B mating assignments. The [interface draft](../../docs/eurorack/dev-v1-board-interface.md)
records the change from the earlier power and signal directions.

Overview previews for [Dev v1](../../docs/eurorack/figures/dev-v1-io-overview-draft.png),
[Mono v1](../../docs/eurorack/figures/mono-v1-io-overview.png),
[Stereo v1](../../docs/eurorack/figures/stereo-v1-io-overview.png) and
[the shared processor](../../docs/eurorack/figures/processor-overview.png).

Dev v1 provides **Processing board interface**, left and right audio jack and bypass sheets, and **Panel ID selector**. The Dev v1 bench shunts are
documented in the [#14 power draft](../../docs/eurorack/dev-v1-board-interface.md#dev-v1-bench-power-draft-14),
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
