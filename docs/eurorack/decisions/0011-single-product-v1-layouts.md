# Use one feasible v1 layout per product PCB

- Status: Accepted design direction. Native layout, package and assembly review remain open.
- Owning issue: [#35](https://github.com/tahoma/t3k-diy-euro/issues/35)
- Date: 2026-12-02
- Decision owner: Tahoma

## Decision

Develop one shared **Processing v1** PCB, one **8 HP euT3K Mono v1** I/O
PCB and one **10 HP euT3Ks Stereo v1** I/O PCB in the existing KiCad
projects. Mono remains the first product build. Default nonmechanical
parts to hand-solderable SMT on **Processing F.Cu** and **I/O B.Cu**.
These are the two faces inside the product stack. Keep connectors,
pots, switches, jacks and other mechanically loaded parts through-hole.
Insert retained through-hole parts from the opposite face wherever
the mechanical fit permits so their solder joints share the SMT
assembly face. Use 0603 or larger passives and review active packages
for hand soldering and rework access.

The through-hole bodies in the
[working bottom-PROG floorplan](../usb-c-adapter.md#shared-mechanical-placement-and-seating)
must face their mates. This floorplan assigns 50 logical contacts to three
physical connectors and uses one M2 standoff. Their connector
solder tails emerge on the opposite face from SMT. Resolve connector
solder access and any other remaining assembly exceptions before
claiming one-sided soldering in the released board instructions.
Verify fitting, contact engagement, solder access and continuity with
the passive mating coupon.
[Placement #35](https://github.com/tahoma/t3k-diy-euro/issues/35) ·
[Mating coupon #110](https://github.com/tahoma/t3k-diy-euro/issues/110) ·
[Physical checks #111](https://github.com/tahoma/t3k-diy-euro/issues/111)

Retain [ADR 0010](0010-dual-land-passives-and-four-layer-routing.md)'s
four copper layers. Populate SMT at verified dual-land resistor sites
in the normal product build. Use single-land SMT where
required for fit, routing or rework and one package per product
capacitor. Keep the leaded comparison and separate SMT experiments as
placement evidence. Their package styles do not define another set of
product PCB releases.

Dev v1 remains the standalone through-hole bench board with alternate
passive lands. Dev v2 remains the separate mated I/O fixture and mates
to Processing v1 in the second fabrication wave. The product IDs
are `0x1` Mono and `0x2` Stereo. Dev v1 is `0x0` and Dev v2 is `0x3`.
Codes `0x4`–`0xF` remain unassigned.
[Front-end ID map](../frontend-identification.md) ·
[Fabrication waves](../fabrication-waves.md)

## Evidence and release gates

The fixed all-through-hole compact trial provides about 4,244 mm²
for 6,381 mm² of CV footprint courtyards. The one-SMT-face-per-board
trial places 135 of 247 candidate sites. Using both Processing faces
puts 73 sites on the I/O face and 93 on the rack face, with 81 sites
on either panel PCB. The full installed PROG service reserve reduces
the Mono trial to 216 of 247. In the widened study, all 208 movable
Processing sites fit on one side with the withdrawal reserve, and both
I/O boards fit on one SMT assembly face each. These results support the
wider target. Recheck the native product layouts using the working
three-body mating datums and lower edge relief before detailed routing.
[Two-board placement and service-sweep evidence](../two-board-cv-feasibility.md) ·
[Placement review #148](https://github.com/tahoma/t3k-diy-euro/pull/148)

Resolve the stock PROG bend, bench seating order and assembled 39.8 mm
depth in #20/#21. The working sequence seats the connected Seed3 with its
flange free and ends by fastening the flange to the faceplate. Routine
host plugging and unplugging occur at the face. Finish
the protected CV and fixed mating-domain design in #15/#16/#34.
Review native placement and route escape, small-quantity parts,
hand assembly, rework and any quoted assembly charges under #35.
Quote the widened PCBs and assembly together before estimating savings.
Review the exact packages and release files after placement and routing. Powered checks remain with
the separate fabrication milestones.
