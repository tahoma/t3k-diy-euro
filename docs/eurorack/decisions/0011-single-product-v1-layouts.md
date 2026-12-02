# Use one feasible v1 layout per product PCB

- Status: Accepted design direction. Native layout, package and assembly review remain open.
- Owning issue: [#35](https://github.com/tahoma/t3k-diy-euro/issues/35)
- Date: 2026-12-02
- Decision owner: Tahoma

## Decision

Develop one shared **Processing v1** PCB, one **6 HP T3K Mono v1** I/O
PCB and one **8 HP ST3K Stereo v1** I/O PCB in the existing KiCad
projects. Use the two-board placement candidate as the product starting
point. It uses hand-solderable SMT on both faces of the Processing PCB,
one SMT face on each I/O PCB, and through-hole fitted connectors, pots,
switches, jacks and other mechanically loaded parts. Keep projected
Processing rack-face packages low profile where required by the Seed3
and depth budget. Use 0603 or larger passives and review each active
package for hand soldering and rework access.

Retain [ADR 0010](0010-dual-land-passives-and-four-layer-routing.md)'s
four copper layers. Keep dual-land resistor sites where the actual
product layout can support both packages. Use single-land SMT where
required for fit, routing or rework and one package per product
capacitor. Keep the leaded comparison and separate SMT experiments as
placement evidence. Their package styles do not define another set of
product PCB releases.

Dev v1 remains the standalone through-hole bench board with alternate
passive lands. Dev v2 remains the separate mated I/O fixture and mates
to Processing v1 in the second fabrication wave. The product IDs
remain `0x1` Mono and `0x2` Stereo. The earlier product study codes
`0x3` and `0x4` are retired and unsupported. Keep their original voltage
bands and historical assignments. Dev v1 stays `0x0` and Dev v2 stays
fixed at `0x5`. [Front-end ID map](../frontend-identification.md) ·
[Fabrication waves](../fabrication-waves.md)

## Evidence and release gates

The fixed all-through-hole compact trial provides about 4,244 mm²
for 6,381 mm² of CV footprint courtyards. The one-SMT-face-per-board
trial places 135 of 247 candidate sites. Using both Processing faces
puts 73 sites on the I/O face and 93 on the rack face, with 81 sites
on either panel PCB. The full installed PROG service reserve reduces
the Mono trial to 216 of 247. This supports evolving one product set
and keeping a partial Params PCB as a fallback.
[Two-board placement and service-sweep evidence](../two-board-cv-feasibility.md) ·
[Placement review #148](https://github.com/tahoma/t3k-diy-euro/pull/148)

Resolve the PROG path and assembled Z clearances in #20/#21. Finish
the protected CV and fixed mating-domain design in #15/#16/#34.
Review native placement and route escape, small-quantity parts,
hand assembly, rework and any quoted assembly charges under #35.
Two-face assembly has a separate setup cost consideration for
outsourced builds. Select exact product packages and release files
after the layout and assembly review. Powered checks remain with
the separate fabrication milestones.
