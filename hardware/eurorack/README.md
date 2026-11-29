# T3K Eurorack PCB projects

Open each project in KiCad 10. Its schematic and PCB are alongside the project file.

| Project                                                           | Role                                                                                     |
| ---                                                               | ---                                                                                      |
| [Shared processing board](processor/t3k-euro-processor.kicad_pro) | Seed3 and the common processing circuitry. Includes the provisional 28 × 113 mm outline. |
| [Dev v1 I/O](dev-v1-io/t3k-euro-dev-v1-io.kicad_pro)              | Bench fixture with harnesses and test access. Front-end ID 0x0.                          |
| [Mono v1 I/O](mono-v1-io/t3k-euro-mono-v1-io.kicad_pro)           | 6 HP product front end. Front-end ID 0x1.                                                |
| [Stereo v1 I/O](stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pro)     | 8 HP product front end. Front-end ID 0x2.                                                |

Use the [inter-board draft](../../docs/eurorack/dev-v1-board-interface.md) for board ownership,
candidate connector numbering and spacing. Use the [panel studies](../../docs/eurorack/front-panel-sketch.md)
for control positions and provisional envelopes.

The [10 mm fit coupon](fit-coupon/README.md) has small unpowered Mono and Stereo layouts,
1:1 drill sheets, fabrication exports and bench checks.

The shared processing and Dev v1 I/O schematics contain the
[#14 bench power draft](../../docs/eurorack/dev-v1-board-interface.md#dev-v1-bench-power-draft-14).
The three I/O PCB outlines are open pending bench and packaging work. The remaining schematic
blocks, connector footprint review, stack-up, placement and routing are pending.
