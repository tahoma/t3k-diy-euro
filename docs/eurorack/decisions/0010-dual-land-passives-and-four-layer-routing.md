# Offer passive package choices and route on four copper layers

- Status: Accepted design direction. Footprint coverage and artwork release are pending.
- Owning issue: [#35](https://github.com/tahoma/t3k-diy-euro/issues/35)
- Date: 2026-12-02
- Decision owner: Tahoma

[ADR 0011](0011-single-product-v1-layouts.md) updates the product footprint
policy for the compact layouts. Keep alternate resistor lands where the
verified product placement supports them. Use single-land SMT at constrained
sites. The four-layer and Dev-board decisions below still apply.

## Decision

Dev v1 carries through-hole and hand-solderable SMT lands on every fixed
resistor and capacitor, including optional and DNP positions. Verify that
both pad pairs are routed. Place and check both footprint options before
committing to routing. Set the land patterns to suit the components and
leave the traces enough room to pass. Use centered 1206 pads for the
Panel ID resistor bank and as the default on other axial resistors.
Place each capacitor SMT pair perpendicular to the plated leads.
Center radial ceramic pads. Keep the polarized cans on their own manufacturer-derived
land pattern and offset it where needed for plated-hole clearance.
Place all components and alternate lands on the front face of Dev v1.
Adjust placement and routing to clear both assembly options. Apply this coverage to the native board,
schematic, and purchasing BOM under
[#108](https://github.com/tahoma/t3k-diy-euro/issues/108).

Dev v1 also provides leaded and front SMT lands at all axial diode sites,
including optional sites. Keep the plated holes and use separate mask openings.
Connect both pad 1 lands to the schematic cathode and both pad 2 lands to the
anode. Use the package’s cathode mark to map vendor terminal numbers. Select
SMT alternatives by circuit function and fit one part per position. FX LEDs
and the numeric display carry their own optical footprints.

Plan through-hole or hand-solderable SMT resistor lands on the product
PCBs where [ADR 0011](0011-single-product-v1-layouts.md) permits. Include
fixed-value resistors and document sites with a fit, electrical or
rework-access constraint. Prefer same-face SMT pads between lead holes
where the layout supports both. Give each product capacitor one
footprint. The kit carries one chosen part per reference.

Dev v2 uses SMT-only at equivalent Mono and Stereo SMT-only circuit
positions so the mated fixture can test the production package
technology. Keep its bench isolation and probes, along with through-hole
mechanical and product through-hole positions. The review adopted this
Dev v2 package scope in [PR #175](https://github.com/tahoma/t3k-diy-euro/pull/175).

Use four copper layers as the routing baseline for Dev v1, Dev v2,
shared Processor, Mono and Stereo circuit layouts. Keep the
1.6 mm nominal board thickness in the fit models. Assign the copper in
order from the component face.

| Layer  | Primary role                         |
| ------ | ------------------------------------ |
| F.Cu   | Components and signal                |
| In1.Cu | Ground                               |
| In2.Cu | Power with opportunistic ground fill |
| B.Cu   | Signal                               |

Reserve In1.Cu for the primary ground reference. Put almost all signal
routing on the outer layers. Lay out the In2.Cu supply domains first,
then fill useful spare copper with the appropriate ground. An AGND fill
can provide a local reference under B.Cu analog routes. Give codec audio, ADC inputs and
edge-sensitive signals a continuous reference. Review crossings of the
boundaries between copper regions and provide a nearby return where a
signal changes layers. Document the reason and the return path for any
short signal escape on In2.Cu. Preserve each board's ground bonds
and the deliberate isolation and high-impedance keepouts. Verify the
fabricator's physical stackup before release. Faceplate artwork uses its
separate construction.

## Applying the choice

- Use the [bench alternate footprint library](../../hardware/eurorack/dev-v1-io/T3K_Dev_Tuning.pretty)
  where it matches. Tie both pad pairs directly to the same two
  schematic nets. Keep SMT lands independent of the drilled holes
  for controllable soldering, and retain one installed part per reference.
- Prioritize axial resistors with room for the SMT pads between leads.
  Check adjacent components, solder joints and iron/tweezer access.
  On boards other than Dev v1, use a single resistor footprint where the alternate would crowd placement,
  compromise a guarded node, or move a critical bypass or filter part.
  Check electrical equivalence in the two packages, including voltage,
  power and tolerance. For Dev capacitor alternates, check capacitance
  under bias and package clearance as applicable.
- Track each assembly option in the BOM and check continuity, routing
  and DRC for the chosen footprint. Keep the separate approvals for
  SMT active devices and conventional through-hole panel mechanics.
  Retain actual package-and-process cost comparisons before fabrication.

The [current Dev v1 passive audit](../dev-v1-placement.md#passive-package-audit-before-fabrication)
records which footprints implement this decision. Four copper layers add
routing channels and return options. Through-hole pads need drill and
solder-tail clearance, so placement remains a per-site choice.

On the existing 7.62 mm axial/1206 footprint, each SMT land is roughly
0.81 mm from its plated pad. Against a typical 5.08 mm axial part with
1.40 mm lands, an inline 0805 hand-solder pattern leaves roughly
0.24 mm before mask expansion, while the inline 1206 pattern overlaps
the drilled lands. Only 0.90 mm separates the opposing plated lands on
the 2.50 mm radial example. The existing radial/1206 footprint instead
adds 2.70 mm of courtyard depth. Use these as geometry screens, then
check actual mask, parts and solder access.

A compact Dev experiment centers a hand-solder 0603 at 90° between the
2.50 mm radial holes. With 1.40 mm plated pads and the existing 0.80 mm
drills, its nominal clearance from each chip land to the plated pads is
0.22 mm. The courtyard grows 0.30 mm in depth. A standalone KiCad screen
found zero physical violations and zero unconnected items, plus one
warning for the experimental footprint library. Keep the solder-mask
openings separate because an open plated hole within the SMT joint can
wick away molten solder. Soldering, rework and exact part suitability
still require a Dev test.
[Open-hole solder wicking](https://jlcpcb.com/help/article/via-in-pad-pofv-guide)

![Radial-only, offset 1206, and centered 0603 capacitor footprints at the same scale](../figures/compact-capacitor-plan.png)

![The centered 0603 footprint unpopulated, with a radial capacitor, and with a 0603 capacitor](../figures/compact-capacitor-assembly.png)

[Editable plan](../figures/compact-capacitor-plan.svg) ·
[KiCad study board](../../../hardware/eurorack/cv-placement/dual-land-capacitor-study.kicad_pcb) ·
[Assembly renderer](../../../hardware/eurorack/cv-placement/render-dual-land-capacitor.mjs)

Use the current Dev v1 PCB drawings to review the assembly options and
every capacitor land pair at a common scale. The standalone experiment
above records the geometry that led to the centered ceramic pattern.
[Native assembly views](../dev-v1-placement.md#current-assembly-and-copper-views) ·
[Capacitor footprint review](../figures/dev-v1-capacitor-lands.svg)

The five KiCad circuit drafts declare four copper layers. KiCad
exported all four copper layers on each draft and existing open
connection counts were unchanged. Mono's five existing overlapping
pad pairs are now reported on the two inner layers as well. The
Stereo draft still has its existing invalid-outline finding. Routing,
the fab stack and the full alternate footprint audit remain open.

[#108](https://github.com/tahoma/t3k-diy-euro/issues/108) and
[#112](https://github.com/tahoma/t3k-diy-euro/issues/112) own the Dev
footprint coverage. #35 owns compact placement and clearances. Design
review uses schematic/PCB parity, DRC and a BOM that lists permitted
alternates. Assembly and measurements belong to the fabricated-board
issues.
