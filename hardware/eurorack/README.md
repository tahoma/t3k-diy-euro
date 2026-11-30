# T3K Eurorack PCB projects

Open the projects in KiCad 10. The four main board projects have PCB sources
alongside the schematics.

| Project                                                                 | Role                                                                                     |
| ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| [Shared processing board](processor/t3k-euro-processor.kicad_pro)       | Seed3 and the common processing circuitry. Includes the provisional 28 × 113 mm outline. |
| [Dev v1 I/O](dev-v1-io/t3k-euro-dev-v1-io.kicad_pro)                    | Bench fixture with harnesses and test access. Front-end ID 0x0.                          |
| [Mono v1 I/O](mono-v1-io/t3k-euro-mono-v1-io.kicad_pro)                 | 6 HP product front end. Front-end ID 0x1.                                                |
| [Stereo v1 I/O](stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pro)           | 8 HP product front end. Front-end ID 0x2.                                                |

Use the [inter-board draft](../../docs/eurorack/dev-v1-board-interface.md) for board ownership,
candidate connector numbering and spacing. Use the [panel studies](../../docs/eurorack/front-panel-sketch.md)
for control positions and provisional envelopes.

The [10 mm fit coupon](fit-coupon/README.md) has small unpowered Mono and Stereo layouts,
1:1 drill sheets, fabrication exports and bench checks.

The shared processing and Dev v1 I/O schematics contain the
[#14 bench power draft](../../docs/eurorack/dev-v1-board-interface.md#dev-v1-bench-power-draft-14).
The Dev v1 schematic opens on bench power. Double-click the sheet boxes at upper right
for **Left audio bench**, **Right audio bench**, **Panel ID selector**, or either **bypass controls** sheet.
The [audio and ID guide](../../docs/eurorack/dev-v1-audio-and-id.md) maps the jumpers.
The [control-section plan](../../docs/eurorack/dev-v1-control-sections.md) tracks stage isolation
for the full Mono/Stereo input inventory. The
[#15 CV prototype guide](../../docs/eurorack/protected-cv-prototypes.md) links the
parameter cell and the separate buffered SEL.CV and insertion-sense project. See also the
[#18 control and adapter draft](../../docs/eurorack/dev-v1-bypass-controls.md).
Each [product I/O draft](../../docs/eurorack/product-io-draft.md) uses the matching fixed circuits
and exposed probe pads. The optional [MIDI and Select Bus bench receiver](../../docs/eurorack/dev-v1-midi-select-bus.md)
has a separate project. The [PROG assembly](../../docs/eurorack/usb-c-adapter.md) uses a factory
extender and a mechanical clip on the I/O board. Its fit study includes the
proposed slot in the shared processor board.
The [V1 design BOM](../../docs/eurorack/v1-design-bom.md) budgets the circuit boards, front art,
and the cable and clip. Product I/O outlines, placement and routing are still open.
