# Product PCB placement checkpoint

[#35](https://github.com/tahoma/t3k-diy-euro/issues/35) carries the approved 8 HP euT3K Mono
and 10 HP euT3Ks Stereo layout into the three product KiCad projects. Check the
[component floorplan](figures/product-floorplan.svg) and the
[gallery](board-mockups.md#native-product-placement) alongside the
[Processing](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pcb),
[Mono](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-io.kicad_pcb), and
[Stereo](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pcb) boards.
The four-layer layouts place SMT on Processing F.Cu and the two I/O boards’ B.Cu.
Jacks, panel controls and mating connectors are through-hole. This is a draft
placement for review. Copper routing starts in [#36](https://github.com/tahoma/t3k-diy-euro/issues/36) after placement acceptance.

## Mating and panel registration

The coordinate frame below is in millimetres. For both product stacks the panel top
is native Y22.00 and the panel centerline is X114.00. Physical pin numbers below use
the native three-way interface. Logical pin numbers use the
[signal allocation table](dev-v1-board-interface.md#draft-numbered-pinout).

| Mate    | KiCad center (X, Y) | Physical pads  | Logical contacts, in order       |
| ------- | ------------------- | -------------- | -------------------------------- |
| J1      | 102.400, 41.000     | 1–20, 21, 22   | J2.1–20, J1.5 (5 V), J1.8 (DGND) |
| J2      | 97.525, 137.850     | 1–4, 5–6, 7–14 | J1.1–4, J1.6–7, J1.9–16          |
| J3      | 130.475, 137.850    | 1–14           | J1.17–30                         |
| M2 hole | 120.350, 62.900     | Ø2.20 NPTH     | Ø5.90 all-layer copper clearance |

J1 carries audio, analog controls and panel 5 V. J2 carries rack rails and panel
logic, with I²C at J2.5/.6 beside DGND at J2.3. J3 contains the reserved presence
and expansion contacts, including MIDI RX at J3.11, plug detect at J3.13 and the
Processor ID/GPIO path at J3.14. Seed3 physical H1–H40 are on Processing J30.
KiCad 10.0.8 netlist comparison preserved all 50 mate assignments and every net
endpoint after applying the pin permutation and renaming the Seed socket. ERC
found zero errors and the same inherited same-name local/global-label warnings
as the baseline (8 Mono, 8 Stereo and 2 Processing).

The panel registration check matches all 20 Mono and 25 Stereo board-mounted
parts to the panel centers. The six pots share one orientation per board, the
jack bodies share a squared orientation and the bypass toggles move vertically.
The Processing PCB is 39 × 113 mm with an 8 × 4.36 mm local PROG relief. The Mono
and Stereo I/O PCBs are 39.34 and 49.50 mm wide and 115.50 mm long. Their two
local PROG reliefs each measure 13.50 × 8.50 mm. The working ribbon runs above
Processing between the Seed3 socket rows. The [dimensioned stack and assembly order](usb-c-adapter.md#shared-mechanical-placement-and-seating)
show the support, connector and Seed3 seating clearances.

## Clearance review before routing

The I/O placement groups support parts by circuit around the controls and the
display. Processing groups the left audio circuits near J1 and the rack supply
near J5. The median distance from a passive to the nearest active part in its
own Processing CV group fell from 16.1 to 6.7 mm for GAIN, from 16.3 to 6.2 mm for
LOW, from 17.7 to 7.7 mm for HIGH and from 16.9 to 12.6 mm for MID. These are
placement distances. Review decoupling and feedback directly against their IC
pins, then check mate and Seed3 escape, ADC/audio return continuity, power
distribution, display-switching separation and soldering and probe access.

Native KiCad DRC reports zero schematic-parity findings and zero pad shorts
or drill separation errors. The open items reflect the unrouted floorplan.

| Board      | Open items | Outstanding physical DRC findings                                      |
| ---------- | ---------- | ---------------------------------------------------------------------- |
| Processing | 444        | None                                                                   |
| Mono       | 330        | RV701 tab to board edge is 0.430 mm against the 0.500 mm rule          |
| Stereo     | 419        | D1200/J21, D1210/J27 and SW31/J1101 courtyard overlaps, and H102/RV705 |

The Stereo findings are planar checks. Verify the LED/jack and encoder/jack bodies
and the standoff/tool clearance at RV705 in the assembled geometry. The
rear projection puts the display lands 1.365 mm from J1 on both boards and
the Stereo right gate land 0.570 mm from J3. These distances describe the
native XY layout. Check component height, terminals and solder tails against
the actual mating stack. Repair the Mono edge clearance or justify a specific
rule change. Resolve or document the placement findings before starting #36.
I/O silkscreen and footprint comparison warnings remain. Review silk after
placement is settled. Processing reports nine footprint comparison warnings,
including the native all-layer M2 clearance on the embedded mounting-hole
footprint.

## Mechanical qualification

- The stock PROG cable remains open in [#21](https://github.com/tahoma/t3k-diy-euro/issues/21).
  The model reaches 38.62 mm within the 39.8 mm depth target with a 100 mm
  **exposed** ribbon, R3.50 mm bends and an early first-flex point. Verify the
  exact cable’s boot cross-section, free length, bend radius and relaxed run
  with the rack power ribbon before fixing the local reliefs.
- The nominal 7.06 mm Harwin M20-7852042 seat uses separate factory-pin clearance
  bores and plated tail holes. Daisy’s two published pin lengths differ by
  0.84 mm. Verify the received module’s pin projection, the loose Seed3 seating
  motion with USB connected and the sample’s underside clearance. The lower
  mate has 0.535 mm of modeled lateral margin to the nearest Harwin tail
  envelope. Check the Samtec DWM/SLM contacts, same-number continuity,
  offset and reversal protection, and M2 screw access and clamping force on the
  [#110](https://github.com/tahoma/t3k-diy-euro/issues/110) coupon and through
  [#111](https://github.com/tahoma/t3k-diy-euro/issues/111).
- [#107](https://github.com/tahoma/t3k-diy-euro/issues/107)
  owns fabricated fit, fully patched access and assembly evidence.

Run [the panel registration checker](../../tools/check_eurorack_panel_registration.py)
in KiCad’s Python environment
and use `kicad-cli pcb drc --schematic-parity` on each native board. The
schematic checks use `kicad-cli sch erc` and
`kicad-cli sch export netlist --format kicadxml`.

## Dev v2 handoff

[#112](https://github.com/tahoma/t3k-diy-euro/issues/112) reflects the product
connector and support geometry onto the upward-facing fixture across X114.00.
The new centers are J1 (125.600, 41.000), J2 (130.475, 137.850), J3 (97.525,
137.850) and M2 (107.650, 62.900). Preserve Dev v2’s bench probes and retest
same-number pads with the three-mate checker. The new J3 envelope intersects
the R1122, C1101, R1101 and C1103 courtyards. Move those SEL.CV parts as a group
and give nearby C1100 clearance. Use the bench-accessible Seed3 USB port.
