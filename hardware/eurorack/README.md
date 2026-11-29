# T3K Eurorack PCB projects

Open the projects in KiCad 10. The four main board projects have PCB sources
alongside the schematics. The Dev v1 USB-C coupler is a stand-alone project.
The earlier USB-C harness project includes separate carrier and paddle designs.

| Project                                                                 | Role                                                                                     |
| ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| [Shared processing board](processor/t3k-euro-processor.kicad_pro)       | Seed3 and the common processing circuitry. Includes the provisional 28 × 113 mm outline. |
| [Dev v1 I/O](dev-v1-io/t3k-euro-dev-v1-io.kicad_pro)                    | Bench fixture with harnesses and test access. Front-end ID 0x0.                          |
| [Mono v1 I/O](mono-v1-io/t3k-euro-mono-v1-io.kicad_pro)                 | 6 HP product front end. Front-end ID 0x1.                                                |
| [Stereo v1 I/O](stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pro)           | 8 HP product front end. Front-end ID 0x2.                                                |
| [Dev v1 USB-C coupler](usb-c-adapter/t3k-euro-usb-c-coupler.kicad_pro)  | Through-hole receptacles and stock cable for a marked-orientation PROG bench trial.      |
| [Earlier USB-C harness](usb-c-adapter/t3k-euro-usb-c-adapter.kicad_pro) | Front receptacle carrier and Seed3 plug paddle for bench comparison.                     |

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
for the full Mono/Stereo input inventory. See also the
[#18 control and adapter draft](../../docs/eurorack/dev-v1-bypass-controls.md).
Each [product I/O draft](../../docs/eurorack/product-io-draft.md) uses the matching fixed circuits
and exposed probe pads. [MIDI and Select Bus bench receiver](../../docs/eurorack/dev-v1-midi-select-bus.md)
and [Dev v1 USB-C coupler](../../docs/eurorack/usb-c-adapter.md) have separate projects.
The USB guide records the fit and electrical checks alongside the preterminated kit option.
The [I/O-mounted PROG clip and cable route](../../docs/eurorack/front-panel-z-stackup.md#ut2d-ut4d-clip-and-cable-route)
are a separate mechanical study with the preterminated ADT-Link assembly.
The [V1 design BOM and cost model](../../docs/eurorack/v1-design-bom.md) includes the circuit PCBs,
the two front art panels, and the small adapter boards. Product I/O outlines, placement and routing
are still open.
