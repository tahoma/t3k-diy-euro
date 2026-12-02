# Full CV placement study

This placement run compared the compact through-hole drafts with separate
SMT overlays. The assemblies share circuit values, control
behavior, the Seed pin map and the mechanical J1/J2 datums. Fixed panel
parts and the rack and board-to-board connectors keep their through-hole
mounting. The SMT trial uses exact SOIC package geometry from #143 in
copied board files.
[#15 circuit design](https://github.com/tahoma/t3k-diy-euro/issues/15) ·
[#16 control integration](https://github.com/tahoma/t3k-diy-euro/issues/16) ·
[#35 placement](https://github.com/tahoma/t3k-diy-euro/issues/35)

The [two-board feasibility study](two-board-cv-feasibility.md) advances
the fixed-control screen with a shared two-face Processor layout for
both products and a separate PROG service-clearance comparison.
[ADR 0011](decisions/0011-single-product-v1-layouts.md) adopts 8 HP T3K Mono
and 10 HP euT3Ks Stereo with one SMT assembly face per PCB. The
6 HP and 8 HP dimensions below are inputs to the compact placement run.

## Compact placement inputs

| Board        | Assembly role                                                                        |
| ------------ | ------------------------------------------------------------------------------------ |
| Dev v1       | Standalone through-hole bench for all circuitry and local stimulus and probe access. |
| Dev v2       | Mated bench I/O. Processor v2 supplies common circuitry in the SMT trial.            |
| Processor v1 | Shared through-hole core for Mono v1 and Stereo v1.                                  |
| Mono v1      | Through-hole 6 HP Mono I/O with panel ID 0x1.                                        |
| Stereo v1    | Through-hole 8 HP Stereo I/O with panel ID 0x2.                                      |
| Processor v2 | SMT core overlay for the same mechanical datums.                                     |
| Mono v2      | SMT overlay for the 6 HP Mono fit screen.                                            |
| Stereo v2    | SMT overlay for the 8 HP Stereo fit screen.                                          |

Dev v1 includes rack power conversion, Seed3 and both audio stages. In every
mated case, rack power, Seed3, left audio, encoder filtering and the core
bypass receiver stay on the Processor. Dev v2 keeps its bench-specific shunts
and probes, physical controls and local right audio and bypass. Place each
candidate CV group on one board in each assembly. The shared group appears
once on its assigned board, including when a candidate is still in the
unplaced tray.
[Mated power and signal boundary](dev-v1-board-interface.md#power-service-and-reference) ·
[Panel identity contract](frontend-identification.md)

## What is physically represented

The candidate inventory has **247 CV sites**. It includes the six
21-site parameter cells, three dual wiper buffers with decoupling, both
pot references, the 42-site SEL.CV buffer and D26 detector, and 58 shared
rail and reference sites including sequencing, holdoff and clamp-drive
reserves. The shared reserves give unresolved protection circuitry a
physical cost in each trial. The through-hole and SMT courtyard sums
are about **6,616 mm²** and **3,148 mm²**, before local spacing and
routing. Surface-mount PhotoMOS packages retain broad molded bodies.
[Full candidate inventory](../../hardware/eurorack/cv-placement/candidate-parts.json) ·
[#15 candidate circuit and qualification](through-hole-cv-study.md)

The bases carry existing audio, power and control components alongside
the panel pots, CV jacks, encoder, display and FX bodies. Stereo starts
with all 76 existing schematic sites represented, with any that lack a
position shown beside the outline. Future display-driver integration is
separate from this CV inventory. The screen uses the native outline,
fixed footprints and existing copper, with rectangular keepouts for
the projected Seed3, USB, and applicable connector access. The results
are from largest-first placement with circuit-region and part anchors,
a 0.50 mm grid, a 0.5 mm board-edge setback, and 0.15 mm around
opposite-face plated pad projections.

![Through-hole Dev v1 full CV placement](figures/dev-v1-full-cv-top.png)

![Dev v2 I/O control and display placement before adding the candidate CV circuitry](figures/dev-v2-cv-overlay.png)

## Compare the placement approaches

The **Processor-only** comparison puts all 247 candidate sites on the
core and tests the current outline. It is an area screen. The **core
partition** puts six conditioning cells and shared reference and
protection on the core, with the wiper references and SEL.CV near
the panel. The **I/O partition** moves the six conditioning cells
onto the I/O PCB as well, for 189 panel-side and 58 Processor-side sites.
The mated Dev v2 run uses the I/O partition with the same 58 Processor
positions as the product v2 I/O comparison.

<!-- CV_PLACEMENT_RESULTS_START -->
| Layout trial              | CV on core or Dev v1 | CV on I/O | CV in tray | Other sites in tray |
| ------------------------- | -------------------- | --------- | ---------- | ------------------- |
| Standalone Dev v1         | 247                  | —         | 0          | 0                   |
| All CV on Processor v1    | 4                    | —         | 243        | 0                   |
| All CV on Processor v2    | 46                   | —         | 201        | 0                   |
| Mono v1, core partition   | 5                    | 3         | 239        | 0                   |
| Mono v1, I/O partition    | 5                    | 3         | 239        | 0                   |
| Mono v2, core partition   | 48                   | 59        | 140        | 0                   |
| Mono v2, I/O partition    | 58                   | 72        | 117        | 0                   |
| Stereo v1, core partition | 5                    | 4         | 238        | 32                  |
| Stereo v1, I/O partition  | 5                    | 4         | 238        | 32                  |
| Stereo v2, core partition | 48                   | 63        | 136        | 30                  |
| Stereo v2, I/O partition  | 58                   | 121       | 68         | 30                  |
| Dev v2 and Processor v2   | 58                   | 189       | 0          | 0                   |
<!-- CV_PLACEMENT_RESULTS_END -->

Dev v1 reuses 34 existing sites and places 213 new through-hole footprints.
The best Dev v2 trial places all 247 sites as 58 on Processor v2 and 189 on
Dev v2. The I/O-oriented v2 trials leave 117 CV sites in the Mono tray and
68 in the Stereo tray. The Stereo v2 base also has 30 existing schematic
sites awaiting placement. Fixed jack and display/mating conflicts remain
visible in the base overlays. The current fixture placement provides a
starting point for schematic integration and routing; compare parts and
partitions afresh for the compact products.

Each overlay includes its assigned candidates, with the remainder in
a labeled tray outside Edge.Cuts. Placement counts measure this
fixed-control screen. Release requires a routed placement, return and
reference continuity, inter-board Z clearance, and access to solder,
rework, plug, and unplug the assembly.

For the core partition, resolve where the selected rack-level CV
crosses J2. For the I/O partition, resolve how shared references and
rail-valid signals reach the conditioners and how the final Seed ADC
and D26 links stay protected whenever one side loses power. In both
cases preserve the quiet SEL.CV input guard and startup ID thresholds.
Run the existing board-mating check and review the pin domains before
changing the schematic interface.

## Dual-land passive placement

![Dev v1 full-CV placement bare, with through-hole passives, and with SMT passives](figures/dev-v1-dual-land-assembly.png)

The standalone Dev v1 mockup uses the full 542-footprint CV overlay and
shows both package choices at **260 resistor and 71 capacitor sites** on
the same 220 × 155 mm outline. Both assemblies include the Seed3. The
two leaded and SMT options share one copper and drill design. Five
unnetted CV trial sites move slightly, and the two power-capacitor
alternates are offset to clear the existing rail trace and nearby lands.
The four SMT bulk-capacitor bodies illustrate package envelopes.

The four-layer copy had **zero DRC errors**. The 499 open connections
from the original overlay remain and 213 added CV parts still have no
pad nets. KiCad reports 257 library and 203 silkscreen warnings. The
render demonstrates provisional fit. Package equivalence, guarded-node
leakage, solder access, silkscreen and routing still need design review.
[Dev v1 renderer and review-board generator](../../hardware/eurorack/cv-placement/dev-v1-dual-land-study.mjs)

The product trial added 92 local ties across 46 placed axial resistor
sites. Processor had 21 sites, Mono had 13, and the provisional Stereo
base had 12 of 34 inside the outline. KiCad reported no added physical
findings after offsetting Mono R22's SMT lands by 0.19 mm and 0.65 mm
and adjusting that courtyard and silkscreen. The through-hole location
stayed fixed. The 22 parked Stereo resistor sites still need placement.
The complete through-hole CV screens above still leave 239 sites out
on Mono and 238 on Stereo. Product capacitor footprints stay single-package.
[Product resistor trial](../../hardware/eurorack/cv-placement/product-v1-dual-land-study.mjs) ·
[Mono R22 adjustment](../../hardware/eurorack/cv-placement/mono-r22-dual-land-offset.json)

### Dev v2

![Dev v2 bench board bare, with through-hole passives, and with SMT passives](figures/dev-v2-dual-land-assembly.png)

Dev v2 puts the Seed3 and shared core on the separate Processor PCB.
The bare and two populated Dev v2 views use the same captured bench
I/O placement with its control-body proxies and dual lands at **34
resistor and 10 capacitor sites**. Nine sites already have alternate
lands, including the fixed front-end ID resistor footprint. The trial adds
35 alternate sites and 86 temporary same-net ties alongside R305's two
native ties. All three assembly views have identical copper and drills.
KiCad reported zero physical errors in the baseline and trial, with
81 warnings and 190 unrouted pairs in the trial. The alternate packages
still need electrical and assembly checks.

![Dev v2 and the Processor with the full CV placement overlay](figures/dev-v2-processor-full-cv-placement.png)

The separate full-CV view shows **189 provisional sites on Dev v2**
and **58 on Processor v2**. It reuses the earlier SMT candidate XY
positions with the updated fixed-ID hardware. Its candidate pads
have no net assignments. Combining that placement with the 44-site
dual-land trial needs a routing and physical clearance review.
The Processor v1 rack-face view shows its separate native layout
with the Daisy Seed3 STEP model installed.

The render generator reads the saved overlays from the replay above.
It takes the repository root, installed KiCad STEP library and an
output directory. Run the contact-sheet script with that same output
directory to compose the previews.
[Dev v2 review-board generator](../../hardware/eurorack/cv-placement/render-dev-v2-dual-land.mjs) ·
[Contact-sheet script](../../hardware/eurorack/cv-placement/dev-v2-dual-land-contact-sheets.sh)

## Processor-heavy two-board views

This comparison keeps direct J1/J2 mating on both products. The I/O
boards retain the physical pot and jack selection, jack-side fault
components, and the guarded SEL.CV buffer. The proposed move puts
the six ordinary gain and offset stages on the I/O-facing side of the
shared Processor. Low-profile parts can be tried on its rack face
beside Seed3 and in the screened pocket between its socket rows.

![KiCad renders of both faces of Mono I/O, Stereo I/O, and the Processor](figures/processor-cv-board-faces.png)

The renders use the saved SMT placement bases, including modeled panel
controls. They omit the parts still in the Stereo tray and remove Seed3
to reveal its socket area. The placement maps use the same top-up panel
projection on both faces to align coordinates across the stack.
[Annotated face maps](figures/processor-cv-face-map.png) ·
[Editable face-map fragment](figures/processor-cv-face-map.html)

![Assembled and exploded two-board compact mockups for Mono and Stereo](figures/processor-cv-stack-mockup.png)

The stack mockups use two carrier PCBs and the removable Seed3 module.
The assembled depth uses the FR-4 faceplate trial, 10 mm between the
inward PCB faces and the 7.11 mm Seed3 seating trial. Proposed CV
regions represent spaces to investigate. Their outlines do not imply
placed, routed, or mechanically qualified circuit blocks. Check
component heights, solder tails, and the actual PROG sweep before using
the under-Seed pocket.
[Editable 3D mockup fragment](figures/processor-cv-stack-mockup.html) ·
[Front-panel Z stack](front-panel-z-stackup.md#usb-c-and-j1-3d-stack-trial) ·
[PROG and Seed3 motion](usb-c-adapter.md#moving-the-seed3-toward-the-face)

## Optional Params daughterboard

If the two-board repack still runs short, compare this physical order:
`faceplate → Mono I/O → Params → Processor → Seed3`. Put Params in a
clear pocket of the existing 10 mm I/O-to-Processor gap while J1/J2
continue to mate directly. A 1.6 mm daughterboard leaves 8.4 mm in that
gap for both facing component heights, leads, mounts and tolerances.
Another full 10 mm board spacing plus a 1.6 mm PCB would move the
modeled 35.39 mm rear Processor assembly to about 47 mm before the USB
cable. The current depth target is 39.8 mm.
[Current stack and rear depth](front-panel-z-stackup.md#moving-the-preset-display-upward) ·
[PROG cable depth and service](usb-c-adapter.md#moving-the-seed3-toward-the-face)

A 28 × 113 mm face provides 3,164 mm² gross. The entire SMT CV inventory
already requires about 3,148 mm² of courtyards. Reserving the full J1 and
J2 courtyards reduces the simple in-gap rectangle to about 28 × 76 mm,
or 2,137 mm² before cable, mounting and routing clearances. The six
ordinary cells need about 1,711 mm² in SMT. Their pot buffers and references
bring that to about 2,008 mm². Compare a shaped daughterboard with shorter
circuits or some support on the existing PCBs. Keep the pot and jack
mechanics on Mono I/O. Keep the high-impedance SEL.CV guard and input
buffer at its jack and the final ADC limiter and clamp near Seed3. Review
the added ground, low-impedance signal, power and qualification connections
under both rail orders before choosing the partition.

Mount and directly mate Params to the Mono I/O PCB as a daughterboard.
The pot and switched-jack signals enter Params from Mono I/O and the
conditioned outputs return to Mono I/O for J2. Supply the daughterboard
from the qualified rails and returns already carried to the I/O side.
Keep the direct Mono-to-Processor J1/J2 path and keep raw rack CV off the
ADC-ready output contacts. A 24-position through-hole pair gives six
selected inputs and six conditioned returns room for supply, reference
and ground contacts. The Harwin M50 candidate has a 15.64 × 3.40 mm body
envelope and mates at 5.40 mm. With a 1.6 mm Params PCB in the existing
10 mm gap, 3.0 mm remains behind Params before solder tails and opposing
parts. Its unpolarized mate would need an asymmetric mounting datum.
[Connector drawings and mating chart](component-datasheets.md#optional-params-connector)

A static 0.25 mm XY screen checked both axial orientations of that body
between J1 and J2 in the common 6 HP Processor span. It used existing
rear courtyards, opposite-face solder-tail projections and the PROG
reserve. The Mono base had no opening even for the bare body. Stereo
had a rear pocket in its base with a 0.5 mm reserve around the body.
Both I/O-side SMT trials ran out of openings once their provisional CV
placements were included. Any Params layout needs to reserve the header
before repacking and check its exact pad clearances on the front, mounting
hardware, opposing Processor heights and straight withdrawal access.
For example, a horizontal reservation at (110, 88) mm in the shared
board datum would move Mono D20, D21, D22 and R20 on the base. The same
reservation overlaps Processor D201, D202 and some Seed socket tails in
projection. Resolve those overlaps in Z before choosing that location.

Compare this envelope against a repacked two-board assembly with smaller
protection parts or redistributed references. Check screws, solder joints,
stack access, rack rails and PROG withdrawal in the same 3D model. The
daughterboard remains an unbudgeted option for the placement review.

## Regenerate the KiCad overlays

Run with KiCad 10.0.8 Python and the installed footprint directory.
The replay pins the leaded comparison to the #144 merge and the SOIC
geometry to PR #143. It writes each trial PCB and a per-reference
`placement.json` into the chosen output directory. Open the
`.kicad_pcb` copies in PCB Editor and enable the Fab and Dwgs.User layers
to see the candidate references and tray labels. The candidate footprints
carry no signal nets and are excluded from BOM and position exports.

```sh
sh hardware/eurorack/cv-placement/replay.sh \
  /Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3.9 \
  /Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints \
  build/eurorack-cv-fit
```

Report the remaining groups and their part references before revising
either PCB outline or changing circuit ownership. Use #106 and #128
for assembled measurements.
