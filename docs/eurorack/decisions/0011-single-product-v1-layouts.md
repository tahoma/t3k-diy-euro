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
capacitor. Keep the native boards and their assembly views synchronized.

Dev v1 is the standalone bench board with alternate passive lands and
shared hand-solderable SMT parts under [UX-27](../requirements.md). Dev v2 remains the separate mated I/O fixture and mates
to Processing v1 in the second fabrication wave. The product IDs
are `0x1` Mono and `0x2` Stereo. Dev v1 is `0x0` and Dev v2 is `0x3`.
Codes `0x4`–`0xF` remain unassigned.
[Front-end ID map](../frontend-identification.md) ·
[Fabrication waves](../fabrication-waves.md)

## Evidence and release gates

The [routed boards](../two-board-cv-feasibility.md) show that the shared
Processing PCB and each front end can fit the required control circuits
on one SMT face each. Use the [physical pad and support map](../product-placement.md#mating-and-panel-registration)
for the three common mates. Recheck placement and routing whenever a
sourcing or mechanical change alters these interfaces.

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
