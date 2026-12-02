# Offer passive package choices and route on four copper layers

- Status: Accepted design direction. Footprint coverage and artwork release are pending.
- Owning issue: [#35](https://github.com/tahoma/t3k-diy-euro/issues/35)
- Date: 2026-12-02
- Decision owner: Tahoma

## Decision

Give builders a through-hole or hand-solderable SMT choice at ordinary
passive sites wherever both packages fit without displacing other
parts, consuming needed placement clearance or making either option
harder to solder and rework. Apply this extensively on standalone
Dev v1 and processor-mated Dev v2, including fixed-value passives.
Use the same default for eligible sites on the compact through-hole
product layouts. Prefer same-face 1206 alternates where the lead
spacing allows. The kit carries one chosen part per reference.

Use four copper layers as the routing baseline for Dev v1, Dev v2,
shared Processor, Mono and Stereo circuit layouts. Keep the
1.6 mm nominal board thickness in the fit models. Plan a continuous
inner return reference under audio and control paths and use the
other inner layer for power and additional routing as needed.
Choose the fabrication stack and verify actual returns and trace
escape during layout. Faceplate artwork uses its separate construction.

## Applying the choice

- Use the [bench alternate footprint library](../../hardware/eurorack/dev-v1-io/T3K_Dev_Tuning.pretty)
  where it matches. Tie both pad pairs directly to the same two
  schematic nets. Keep SMT lands independent of the drilled holes
  for controllable soldering, and retain one installed part per reference.
- Prioritize axial resistors with room for the SMT pads between leads.
  Check adjacent components, solder joints and iron/tweezer access.
  Use single-land parts where the alternate would crowd placement,
  compromise a guarded node, or move a critical bypass or filter part.
  Check electrical equivalence in the two packages, including voltage,
  power, tolerance and capacitance under bias as applicable.
- Track each assembly option in the BOM and check continuity, routing
  and DRC for the chosen footprint. Keep the separate approvals for
  SMT active devices and conventional through-hole panel mechanics.
  Retain actual package-and-process cost comparisons before fabrication.

The [33 Dev v1 sites](../dev-v1-placement.md#through-hole-single-board-layout)
are the starting point. Four copper layers add routing channels and
return options. Through-hole pads still need drill and solder-tail
clearance, so placement remains a per-site choice. The [fab budget](../v1-design-bom.md)
retains earlier two-layer prices as a comparison until four-layer
quotes are available.

On the existing 7.62 mm axial/1206 footprint, each SMT land is roughly
0.81 mm from its plated pad. Against a typical 5.08 mm axial part with
1.40 mm lands, an inline 0805 hand-solder pattern leaves roughly
0.24 mm before mask expansion, while the inline 1206 pattern overlaps
the drilled lands. Only 0.90 mm separates the opposing plated lands on
the 2.50 mm radial example. The existing radial/1206 footprint instead
adds 2.70 mm of courtyard depth. Use these as geometry screens, then
check actual mask, parts and solder access.

![Same dual-land board shown bare, with through-hole parts, and with SMT parts](../figures/dual-land-surface.png)

This routed demonstration uses the actual Dev 7.62 mm axial and 2.50 mm
radial dual-land footprints and a proposed compact 5.08 mm axial/0805
footprint. The three KiCad renders change only the 3D model assignments.
The board geometry, copper, drills and mask share one source. Use it to
compare assembly access before assigning alternate footprints to the
actual boards. [Editable mockup generator](../../../hardware/eurorack/cv-placement/dual-land-surface.mjs)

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
