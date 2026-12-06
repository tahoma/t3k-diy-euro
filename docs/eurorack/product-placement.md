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

| Board      | Unrouted connections | Physical geometry errors |
| ---------- | -------------------: | -----------------------: |
| Processing |                  444 |                        0 |
| Mono       |                  330 |                        0 |
| Stereo     |                  419 |                        0 |

The Mono GAIN pot’s isolated RV701 tab has a 2.72 × 2.70 mm land around its
existing 1.10 × 1.80 mm plated slot. The land has 0.70 mm nominal edge clearance
against a 0.50 mm rule, with at least 0.45 mm nominal annular ring. The
drill, panel registration and routed outline stay as specified in the placement
checkpoint. Check the inherited product plated slots against the selected fab
process under [#37](https://github.com/tahoma/t3k-diy-euro/issues/37).

Stereo J21, J27 and J1101 use courtyards with 0.35 mm lateral allowance per side
around the Qingpu drawing’s nominal 9.00 mm body. The longitudinal terminal
allowance stays in the courtyard. The two LED/gate pairs have 0.10 mm nominal
courtyard clearance and the encoder/SEL.CV pair 0.20 mm. The corresponding
nominal body gaps are 0.75 mm and 1.70 mm. Check the body width, raised LED fit,
and solder access on the assembled coupon.
[Qingpu drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf)

Stereo RV705 follows the installed body and tab near H102, with 0.25 mm nominal
clearance from the courtyard to the standoff drill. Both stacks use the stock
4 mm across-flats Würth standoff. It clears the nearest I/O pad by 0.64 mm
nominal at any clocking, or about 0.39 mm after a 0.25 mm allowance for
mounting-hole play, registration, spacer variation and solder fillet. The
button head has 0.70 mm nominal clearance to the Stereo pot. Install with a
straight 1.3 mm hex key before fitting the faceplate. Route RV705.1 to the
west, away from the Ø5.90 mm keepout. Verify the hardware and solder-tail fit
in [#111](https://github.com/tahoma/t3k-diy-euro/issues/111) and
[#107](https://github.com/tahoma/t3k-diy-euro/issues/107).
[Standoff hardware](usb-c-adapter.md#shared-mechanical-placement-and-seating)

The rear projection puts the display lands 1.365 mm from J1 on both boards
and the Stereo right gate land 0.570 mm from J3. These are native XY
clearances. Verify the terminal and solder-tail clearances in the mated stack.
The 2.40 mm Mono name uses the strip below the upper controls. Its
9.20 × 3.00 mm writable serial field sits lower on the board beside SW1.
The 2.20 mm Processing name is high on its rear, beside the rack inlet.
Its 15.85 × 4.45 mm writable field is below the upper mate's solder tails.
The 2.75 mm Stereo name is centered below the upper controls. Its
11.35 × 3.00 mm writable serial field runs vertically beside the right CV
jack column, 0.75 mm in from the routed edge.
Mark the I/O boards before fitting the front plates.

The control faces outline the jack bodies, pots, displays and encoders.
The Mono jack outlines extend past the sleeve lands. The display outlines
identify pin 1, and the pot outlines detour around the mounting tabs.

The DIY assembly faces carry the through-hole references. They are
Processing B.SilkS and Mono and Stereo F.SilkS. On the SMT faces, give
IC and test-point labels priority over passive labels. Use the fabrication
view to identify parts without a readable position in the printed legend.
Check both the plotted legend next to the solder-mask openings and the
assembled view next to the installed bodies. [Native board faces](board-mockups.md#bare-and-assembled-board-faces) · [Footprint-library audit](#footprint-library-audit)

The I/O boards' fixed passives fit on their rear SMT faces. Mono moves D21,
C21, C22, R25 and R26, and Stereo moves D22. The Schottky diodes use the
same SOD-123 BAT46 already used in the bypass circuits. The capacitors and
divider keep their values and use hand-solderable 0603 lands. Check clamp
leakage and gate timing on the assembled boards. [Substitutions and order codes](v1-design-bom.md#current-product-assembly-substitutions)

The Processing bulk filter C80–C82 stays on the rack face at this placement
checkpoint. The stock 5 × 5.8 mm SMT can has a 7.90 × 5.80 mm maximum courtyard
extent. A quarter-millimetre screen around the three power neighborhoods
found no legal seat within 24 mm of the existing body centers with neighboring
parts and the mated hardware pinned. Revisit the power cluster together if
moving the bulk capacitors. Include the C83 local return in that review.
[Processing soldering faces](dev-v1-board-interface.md#product-soldering-faces)

## Mechanical qualification

- The stock PROG cable remains open in [#21](https://github.com/tahoma/t3k-diy-euro/issues/21).
  With the updated socket seat and assumed 7 mm plug envelope, the route sizing
  reaches 42.13 mm against the 39.8 mm depth target and uses about 103.5 mm of
  exposed ribbon. Refit the cable, boots and bend in the actual rack envelope
  with the power ribbon. Keep the local reliefs provisional.
- Two single-row Samtec `SSW-120-01-G-S` strips on Processing give a nominal
  10.565 mm Seed3 seat. Verify stock header projection against the receptacle
  insertion range, seating with the internal cable attached and solder-tail
  clearance. Check the three Samtec DWM/SLM mates, same-number continuity,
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

## Footprint-library audit

The #174 routing checkpoint compared each flagged footprint with its
library copy in KiCad 10.0.8. Pad geometry, routed copper, outline and
component poses stayed the same. Processing restored the library
PhotoMOS graphics at U2800, U2802, U2804, U2806 and U2808. At U20 it
matched the library fabrication text angle and equivalent orientation
of the symmetric pads. Mono restored the library PhotoMOS graphics at
U1105. All seven now pass the library comparison.

| Board      | Original warnings | Restored matches | Reviewed exceptions |
| ---------- | ----------------: | ---------------: | ------------------: |
| Processing |                10 |                6 |                   4 |
| Mono       |                38 |                1 |                  37 |
| Stereo     |                40 |                0 |                  40 |

The three native KiCad projects record the remaining library-parity
exceptions by footprint UUID and marker location, with a reason on
each entry. Other DRC checks remain enabled. Include
`--severity-exclusions` in a DRC report to show the reviewed exceptions
and their comments. A moved footprint can need a fresh review when the
marker moves. Check changes to the footprint itself before carrying any
exception forward. Closing Mono’s body outlines moves 11 review
markers. Their existing UUIDs and exclusion reasons still apply
because only the printed outlines changed.

- Processing H101 keeps its 5.90 mm copper keepout around the 2.20 mm M2
  hole. J5 and J30 keep their board-specific fabrication graphics. U2810
  keeps the exterior pin-1 dot that clears D2900's silkscreen.
- Mono and Stereo keep their panel-specific reference, outline, pin-1
  and polarity markings. Mono H101 uses a reduced courtyard at the
  retainer and U1100 uses a courtyard that follows the TO-92 body. Check
  the fitted hardware envelopes in [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).
- The product jack sleeves use 1.60 × 0.90 mm slots, the Alpha pot tabs
  use 1.80 × 1.10 mm slots, and the encoder tabs use 3.10 × 2.20 mm slots.
  Mono J1101 also narrows its tip land and Mono RV701 has a smaller tab
  land. Keep those layout differences visible through the fit review in
  [#20](https://github.com/tahoma/t3k-diy-euro/issues/20) and confirm
  the final slot geometry with the chosen board shop in
  [#37](https://github.com/tahoma/t3k-diy-euro/issues/37). If the shop
  requires aspect ratio ≥2:1, the nominal dimensions above need revision.
