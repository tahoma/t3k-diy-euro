# Reusable Eurorack design skills

Use [`$eurorack-panel-fit`](../../.agents/skills/eurorack-panel-fit/SKILL.md) to lay out a
front panel or check the fit of an assembly. Use
[`$eurorack-jack-behavior`](../../.agents/skills/eurorack-jack-behavior/SKILL.md) to follow
audio, CV and gate inputs through patch changes. A jack can need both reviews.
Use [`$eurorack-parts-sourcing`](../../.agents/skills/eurorack-parts-sourcing/SKILL.md)
to reconcile build quantities, check retail offers and qualify replacements.
Use [`$eurorack-kicad-verification`](../../.agents/skills/eurorack-kicad-verification/SKILL.md)
to follow a circuit through board layout, assembly and fabrication plots.
Use [`$eurorack-diy-assembly`](../../.agents/skills/eurorack-diy-assembly/SKILL.md)
to rehearse the build, identify lost access and test the route back out for repairs.
Use [`$eurorack-power`](../../.agents/skills/eurorack-power/SKILL.md) to trace
power sources, budget rails and check startup, protection and partial power.
Use [`$eurorack-audio-interfaces`](../../.agents/skills/eurorack-audio-interfaces/SKILL.md)
to budget audio levels, loading, headroom, gain errors and dry-path performance.

Each folder in [`.agents/skills/`](../../.agents/skills/) can be copied as a unit to another
project. An agent can also read its `SKILL.md` directly. Supply the receiving project's drawings,
requirements and part choices. For example, a front USB-C socket calls for checking plug access
and any internal cable sweep. The [PROG placement and assembly order](usb-c-adapter.md#shared-mechanical-placement-and-seating)
apply to this particular stack.

The [skills roadmap](roadmap.md#reusable-eurorack-design-skills) tracks
the original five skills, eight additional methods and five extensions.

## Developing a skill here

When a review uncovers a repeatable problem, record the smallest case that exposes it.
Keep project data and CAD readers here. Put the general decision or calculation in the
skill. Try the changed skill on the project and on a module with a different constraint.
Give a fresh agent the prompt and inputs without the expected result. Compare its findings
with the checks below. Revise the skill if it misses a failure or assumes a T3K choice.
Keep calculated results separate from physical qualification.

## Front-panel fit

For the later working stack, see [clearances during assembly and service](diy-assembly-review.md#fit-checks-for-both-panels).
Recheck toggle passage, rear ring support and cable withdrawal whenever the panel,
control heights or cable restraint change. Keep these results with their own revision.

### Rack geometry and usable depth

> Use $eurorack-panel-fit to review the 8 and 10 HP panels at the
> [fit review revision](panel-fit-review.md). Does the board clear the
> reference 3U opening? Compare the modeled plug at Z42.13 from the front
> of a 1.60 mm panel to the middle and outer HP of an Intellijel Palette.

Use the skill's [rack drawings](../../.agents/skills/eurorack-panel-fit/references/rack-dimensions.md)
and [case depth study](../../.agents/skills/eurorack-panel-fit/references/case-depths.md).
Both panels leave 0.30 mm total width under their HP allocations. The
115.50 mm I/O boards exceed the 110.00 mm comparison opening by 5.50 mm.
At the plug, depth behind the rails is 42.13 − 1.60 = 40.53 mm. That
leaves +4.97 mm in the middle and −3.11 mm if the plug overlaps the
outer HP. This local comparison says nothing about cable clearance
or passage through the actual rails.

In an earlier cable study, two socket arrangements put the rigid plug
at 35.52 and 40.73 mm behind the plate. Both modeled cable paths reached
56.40 mm. With a 55 mm cavity both miss by 1.40 mm, and with 60 mm both
leave 3.60 mm before allowances. Use these as worked inputs for checking
which part sets the depth. Actual cable fit still needs a sample.

### Portability check on a 1U utility

> A 6 HP utility has a 43.18 mm panel with horizontal mounting slots
> 37.186 mm apart vertically and a 22.50 mm board. Can it be fitted
> unchanged in an Intellijel 1U row?

The panel matches Pulp Logic Tiles. It is 3.53 mm taller than the
Intellijel panel, and its mounting span exceeds the Intellijel span by
about 3.54 mm. Horizontal travel cannot fix the vertical mismatch. The
board exceeds the EIS comparison opening by 1.35 mm. Check the actual
extrusion, strip, fasteners and power connection separately.

### Faceplate swap on a 4 HP utility

> Use $eurorack-panel-fit on a 4 HP 3U utility with a centered 19 × 108 mm
> PCB. What Intellijel 1U width would you try with just a faceplate swap?
> Check both orientations with the PCB centered. What changes if a fixed
> connector extends 1.50 mm past the top end of the portrait board at rail
> depth?

The [shared assembly target](../../.agents/skills/eurorack-panel-fit/references/rack-dimensions.md#one-assembly-two-faceplates)
pairs 4 HP with 22 HP. With the reference widths and openings, the board
alone leaves 0.50 mm per side and 1.00 mm at each rail in 3U. Rotated 90°
in 1U, it leaves 1.70 mm per side and 1.075 mm at each rail. The connector
misses the 3U entry clearance by 0.50 mm and leaves just 0.20 mm at the
corresponding side in 1U. These are nominal gaps before tolerances.

For a real example of the panel pair, the [Bela Trails manual](https://learn.bela.io/trails-manual/)
shows how to transfer the output board between faceplates. The dimensions
and connector in this exercise are hypothetical.

### T3K manufactured openings and installed heights

> Use $eurorack-panel-fit on the current Mono and Stereo stacks. Do all
> the panel and board openings match the fitted parts? Check rack entry,
> seating, printed markings and access with the panel populated.

Use the [working layout](front-panel-sketch.md), [native boards](product-placement.md)
and [faceplate projects](../../hardware/eurorack/front-panels/README.md).
Compare the results with the [review at `5772e7a`](panel-fit-review.md).
At that revision all 45 centers register. The plated drill exports still
show 22 transverse pot slots, and the same encoder has two different seat
heights. Check those independently and identify which findings depend on
the actual rack, component tolerances or a hands-on trial.

#### Repeat the slot and connector checks

Run the [regression tests](../../tools/test_panel_fit.py) with Python 3,
then run the [product check](../../tools/check_eurorack_panel_fit.py) with
KiCad 10's `kicad-cli` on the path, from the repository root.

```sh
python3 -B tools/test_panel_fit.py
python3 -B tools/check_eurorack_panel_fit.py
```

The product check exports plated drills from temporary copies of both I/O
boards. To reuse a matching pair of KiCad absolute metric decimal G85 exports,
pass `--drills DIRECTORY` containing the original `*-PTH.drl` files generated
with `--excellon-separate-th`. Keep the drill origin at the board file origin.
The checker matches each expected tab center within 0.01 mm, preserves the
actual cutter direction and offset, and checks the shared J1/J2/J3 gap.

At `5772e7a`, the tests pass and the product check **exits 1**. It reports
10 conflicting Mono slots and 12 Stereo slots. The gap interval is
9.904–10.920 mm. The shortest standoff misses the housing and insertion
limits by 0.104 and 0.10 mm respectively. Exit 2 means the inputs or drill
export need attention. Exit 0 means the supplied geometry clears these checks.

The adapter reads the [placement and nominal standoff](../../hardware/panel/concept/wide-placement/bottom-prog.json).
It uses the [review's candidate tab and connector dimensions](panel-fit-review.md),
including the assumed standoff tolerance. Revisit those inputs when parts
change. The drill widths are nominal. Check plating, actual tab shape,
annular rings and edge clearance separately. For another design, use
[the portable calculators](../../.agents/skills/eurorack-panel-fit/SKILL.md)
with that design's dimensions.

### T3K bypass toggle

> Use $eurorack-panel-fit to review the bypass toggle on both panels. Do the centers
> agree with the layout, and can the shortest leads reach the solder side with and
> without the proposed shim?

Use the [panel layout](front-panel-sketch.md#working-bottom-prog-layout),
[placed boards](product-placement.md#mating-and-panel-registration) and
[toggle stack](front-panel-z-stackup.md#compact-bypass-fit-on-both-bottom-prog-stacks).
From the repository root, use a Python 3 environment with KiCad's `pcbnew`
module for the registration check. The calculator uses only the standard library.

```sh
python3 tools/check_eurorack_panel_registration.py
for spacer in 0,0,0 0.75,0.80,0.85
do
  python3 .agents/skills/eurorack-panel-fit/scripts/control_stack.py \
    --spacing 9.90,10,10.10 --body 8.39,8.64,8.89 --lead 3.05,3.30,3.55 \
    --pcb 1.44,1.60,1.76 --spacer "$spacer"
done
```

The checker compares 20 Mono and 25 Stereo component centers with the layout.
It leaves the [actual panel cutouts](../../hardware/eurorack/front-panels/README.md)
and assembled fit to separate checks. Without a shim the nominal lead projection is
+0.34 mm and the minimum is −0.42 mm. The shim raises the minimum to +0.33 mm
while leaving at least 0.16 mm body clearance. Verify the fillet, nut engagement
and tool access with the actual hardware.

### Portability check on a passive attenuator

> Use $eurorack-panel-fit to check a 4 HP attenuator's panel-clamped switch.
> All dimensions are in mm. The panel back to PCB front gap is 11 ± 0.15.
> Shoulder to body bottom is 9 ± 0.1, straight leads below the body 4 ± 0.2,
> PCB thickness 1.6 ± 0.1, bushing length from the shoulder 4.5 ± 0.1 and panel
> thickness 2 ± 0.1. Compare no spacer with a 0.60 ± 0.05 rear spacer. Require
> body clearance ≥ 0.2, untrimmed lead projection 0.3–1.4 and gross bushing
> exposure ≥ 1.8. The finished hole is Ø6.4 ± 0.1, the inserted cylinder
> Ø6.0 ± 0.05 and worst radial misalignment 0.15. Does either option fit?

Both nominal stacks work. Without a spacer the shortest projection is −0.15 mm.
With it the longest projection reaches 1.60 mm and minimum exposure drops to
1.65 mm. Both options share a worst-case radial margin of −0.025 mm.

### Portability check on an oscillator

> Use $eurorack-panel-fit on two oscillator variants. All dimensions are in
> mm. A panel-clamped switch has sharp 1.6 × 0.8 tabs, long side along X.
> Each tab is centered on a round-ended slot of finished width 1.0. One
> cutter travels from (−0.5, 0) to (+0.5, 0), the other from (0, −0.5) to
> (0, +0.5). The shoulder stands 8 above the base with no spacer. Panel
> back to PCB front is 9. The two models lift the base by 1 and 0.
> Facing connector housings total 7.9. Insertion is 10.6 minus the board
> gap and must be 2.3–2.8. Standoffs are 8.1 ± 0.25. A 111 board passes
> through a centered 110 opening into a space 114 high. A Ø3 shank with
> a Ø7 head fits a horizontal 5.6 × 3.4 slot. The nearest printed edge
> runs horizontally 3.65 above the slot center. Is this ready to build?

The X slot just touches the tab corners. The Y slot has −0.30 clearance.
The second model sits 1 low. The housing and contact limits together allow
7.90–8.30, while the standoffs span 7.85–8.35. Entry fails by 0.50 per
side despite clearance at rest. Transverse play of 0.20 lets the screw
head obscure 0.05 of the marking.

## Jack behavior

### Mono and Stereo product inputs

> Use $eurorack-jack-behavior on the Mono and Stereo product I/O boards
> with Processing. Start with LEFT alone, then patch a silent RIGHT, add a
> different tone and unplug in both orders. Compare VOL.CV and SEL.CV at
> zero, with the manual control moved, with a driven voltage and with only
> the far end disconnected. Unplug during a pending preset change. What
> can each receiver tell, and which observation first contradicts the UX?

Use the [product projects](product-io-draft.md), [physical pin map](two-board-cv-feasibility.md)
and [accepted selector behavior](decisions/0008-61-preset-push-encoder.md).
Compare with the [review at `a1d59eb`](jack-behavior-review.md). Stereo
J211 has an unused normal pad. Check the two codec inputs before DSP.
VOL.CV replaces its pot even at zero. SEL.CV needs qualified presence
and must reject a late load after unplug. Test both with and without an
active preset. On both inputs a floating cable can look like a driven
nonzero voltage. Account for probe loading before interpreting the result.

### T3K bypass gate

> Use $eurorack-jack-behavior to trace the left bypass command with the toggle
> set to bypass. Patch 0 V before the first preset is ready, let it become ready,
> then unplug. What changes at the receiver, in the audio and on the FX LED?

Use the [source and route tables](decisions/0001-stereo-ux-contract.md),
[gate requirements](decisions/0002-electrical-interface-contract.md#accepted-gate-voltage-compatibility)
and [Dev v1 command circuit](dev-v1-bypass-controls.md#left-seed3-command).
With audio I/O running and the intended Eurorack firmware, patched zero requests
processing. `PROCESS_CMD_L` goes high and D23 goes low. Audio stays dry with FX off
until the preset is ready, then processing starts and FX lights without a new edge.
Unplugging restores the current toggle. The command returns low, D23 goes high
and the route returns to dry with FX off. The stock pedal firmware interprets
the input differently. Use the [bench plan](dev-v1-bypass-controls.md#bench-verification)
to distinguish these predictions from measured behavior.
Repeat on the [three product gate paths](jack-behavior-review.md#bypass-gates-and-fx)
with 1 ms highs and lows during loading. Compare both conditioned pulse
widths with the longest interval between samples.

### Portability check on an analog dual VCA

> Use $eurorack-jack-behavior to review two independent VCAs. Each audio input
> has 100 kΩ to ground. A is normalled to ground and B to A's tip. Each CV
> tip drives a high-impedance gain input with 100 kΩ to ground. Its normal
> connects to a buffered 0–5 V pot. Inserting a TS plug breaks its normal.
> We want pot plus CV clipped to 0–5 V. What happens for each audio patch
> combination and when patching CV? Include movement and removal.

With A alone patched, both VCAs receive A and the source sees 50 kΩ.
Patching B breaks the normal. B alone leaves A grounded. With both empty,
both inputs are grounded. With A playing, insert driven silence at B and
probe both audio inputs before gain. Only A should still carry the signal.

On either CV input, start with the pot at 2 V and insert driven zero.
The pot buffer stays at 2 V but the gain input drops to 0 V. This single
insertion exposes the missing sum. Move the pot to 3 V and drive +1 V,
then +3 V. Expect 4 V then 5 V, while the circuit delivers 1 V then 3 V.
Disconnect only the far end. The 100 kΩ path pulls the input toward zero.
Remove the module plug and 3 V returns. An independent pot contribution
must survive insertion. Verify actual contact order, loading, clipping
and gain on hardware. The open-cable policy still needs a specification.

## Parts sourcing and BOM review

### T3K mating hardware and jack nuts

> Use $eurorack-parts-sourcing to audit J1/J2/J3 for one Mono plus one Stereo
> and for independent batches of 5, 100 and 1,000 modules. Compare Dev v1
> and Dev v2. Which parts limit a complete set? Evaluate the $7.92 connector
> option. Check loose nuts against the actual jack families on each board.

Start with the [native inventory](retail-sourcing-native-scope.csv),
[purchase groups](retail-sourcing-inventory.csv), [drawings](component-datasheets.md)
and [alternates register](bom-alternates.md). Use the US scenario and
December 19–20, 2026 [retail evidence](retail-sourcing-audit.md). Keep
unverified terms visible. Compare with the [worked review](parts-sourcing-review.md).

Run the [calculator tests](../../tools/test_parts_sourcing.py) from the
repository root. For the short header try 77 then 78 stacks at two per
stack, assuming sales by the piece and flat single-unit pricing.

```sh
python3 -B tools/test_parts_sourcing.py
python3 -B .agents/skills/eurorack-parts-sourcing/scripts/order_line.py \
  --need 154 --pack 1 --moq 1 --multiple 1 --stock 155 --price 1=3.147
```

The first case exits 0. Change 154 to 156 and expect exit 1 with one
sale unit short. There is no buyer surplus in either requested quantity.

### Portability check on a dual attenuverter

> Use $eurorack-parts-sourcing on this fictional two-channel attenuverter.
> Compare separate orders for one and five builds. Which choices fit,
> which can ship and what do the parts cost installed and at checkout?
>
> Per board, fit R1–R3 on either the approved axial or SMT lands. Leave
> R4 empty. Socket U1 and U2 in DIP-8 and fit only the U1 IC. Fit J1 and
> one complete factory-terminated rack ribbon W1. Both ends come with
> the ribbon. The board header is separate. Price just these lines.

All offers below are **fictional**, dated 2026-12-20, US delivery and USD.
Stock, breaks, minimums and increments count sale units. No inventory on
hand, spares, fees, freight or tax. Both sellers of LOOM10 might share
stock. SHORT10 has the same wiring, ratings, length and mating face. Its
boot is 12 ± 0.5 mm deep in 11 ± 0.5 mm available space. Require 0.5 mm
clearance. All other choices fit.

| Item           | Lab MPN | Seller code | Sale unit  | Stock | MOQ / step | USD per sale unit |
| -------------- | ------- | ----------- | ---------- | ----: | ---------: | ----------------- |
| Axial resistor | R-A     | A01         | 10 pieces  |     8 |      1 / 1 | 1.80              |
| SMT resistor   | R-S     | S01         | 1 piece    |    95 |  100 / 100 | 0.09              |
| DIP socket     | SOCKET8 | S08         | 2 pieces   |     8 |      1 / 1 | 0.70              |
| IC             | AMP8    | U08         | 1 piece    |     9 |      1 / 1 | 2.00, 1.50 from 5 |
| Board header   | KEY10   | J10         | 1 piece    |     9 |      1 / 1 | 0.80              |
| Ribbon         | LOOM10  | W10         | 1 assembly |     5 |      1 / 1 | 2.50, 2.20 from 5 |
| Second seller  | LOOM10  | W10-B       | 1 assembly |     5 |      1 / 1 | 2.35              |
| Alternate      | SHORT10 | W11         | 1 assembly |    20 |      1 / 1 | 1.00              |

**Expected result.** Buy one or two axial packs for 3 or 15 resistors.
The cheaper SMT piece requires $9.00 up front and stock misses the minimum
by five pieces. Count one socket pair, one IC, one header and one ribbon
per module. W11 misses worst-case clearance by 2.5 mm. W10-B wins at one
build and W10 at five. No evidence establishes six available cables.

| Builds | Resistors left | Installed USD | Checkout USD |
| -----: | -------------: | ------------: | -----------: |
|      1 |              7 |          6.39 |         7.65 |
|      5 |              5 |         28.70 |        29.60 |

## KiCad layout and verification

### Product review

> Use $eurorack-kicad-verification to review both product I/O boards with Processing.
> Compare the in-progress design with the last routed revision. Check the Dev v2
> fixture transform separately. Explain what a local DRC pass could miss. Keep
> source files untouched and use temporary plots.

See the [layout review](kicad-layout-review.md) for input hashes, commands and
observations. Match the checkpoint before comparing counts. The routed control
has no active DRC findings but still has saved library exceptions. The placement
case has schematic parity and open connections simultaneously. Require a physical
contact map, individual exclusion dispositions, exposed solder openings, assembly
visibility and a drill-to-paste comparison on each variant.

Run `python3 -B tools/test_kicad_verification.py` for the standalone inventory.
Check that a saved exception can be active, excluded or absent in a fresh report.
A filtered report, duplicate footprint marker, disabled rule or other board must
stop the comparison.

### Portability check on a passive attenuator fixture

> Review a fictional passive two-layer attenuator and its keyed test fixture for
> assembly with $eurorack-kicad-verification. Both boards report zero local DRC and
> parity findings. All dimensions in mm. In front-view coordinates the mounting pins
> (2,1), (28,1), (2,9) on the fixture meet (28,3), (2,3), (28,11) on the module
> respectively. J1 contacts 1–3 on both boards are IN, GND, OUT in that order at
> X=10,15,20. Y=3 on fixture and Y=5 on module. Require like signals to meet. The
> fixture's current paste file has one 2×1 rectangular opening centered at (8,5) for
> R1.1. The prior file had one at (7.5,5). Excellon places an untreated Ø0.30 via on
> that net at (9.10,5). Require 0.10 bore-to-paste clearance. A plated slot is
> specified as 3×1 horizontally. G85 runs from (5,8) to (7,8) with a Ø1 cutter. All
> CAM data are already in their respective board frames. What can proceed, and what
> checks remain?

**Expected result.** The keyed mounting points give `(30 − x, y + 2)`.
J1 maps 1→3, 2→2 and 3→1. IN and OUT cross while ground still meets ground.
Correct the fixture and check all contacts again. At the supplied bore location
the prior opening would have +0.45 mm clearance. The current opening extends
to X9.00 and the bore starts at X8.95. Gap −0.05 mm misses the requirement by
0.15 mm despite the unchanged aperture count. Replot and recheck both files.
The slot's 2 mm travel plus cutter gives 3 × 1 mm as specified. Verify file
plating class, annular ring and finished fit separately. Hold assembly pending
the two corrections. These figures are synthetic.

## DIY assembly and serviceability

### Product build and repair

> Use $eurorack-diy-assembly to walk the 8 HP Mono and 10 HP Stereo
> builds from loose parts to a fully patched rack. Rehearse removal,
> recovery and replacement with the parts and tools in hand. What could
> block the sequence and what can we learn without powering anything?

The [assembly review](diy-assembly-review.md) records the snapshot and trial.
Check installation and withdrawal independently. Require the actual plate
both as a height reference and as a removable part. Identify which face
of the M2 fastener disappears first, when the guide must be threaded,
when it can close and what to do before extracting the processor module.
Distinguish a patch-field check, routine updates and forced recovery.

From the repository root, run `python3 -B tools/test_diy_assembly.py`.
The shared plate translation must work for all parts at the same instant.
Try both switch detents, opposing detents, an oversize part, a single
limiting shift and a fixed path.

### Portability check on a passive attenuator

> Use $eurorack-diy-assembly to review a fictional passive one-board attenuator
> with a slide mute and two jack bushings. Provide a DIY build, service and
> unpowered test plan. The board is
> supported by the two jack nuts. Each jack uses a loose rear ring and has a
> hidden pin-1 mark. The plate sets jack height for soldering. A solder-side pad
> is accessible from the rear. The jack switch lug faces the plate. The slide has
> a removable push-on cap and stable detents at X ±3 mm. At the right detent the
> cap spans X +0.5 to +5.5, the bare stem +2.4 to +3.6. The opening spans −4 to
> +4. The left detent mirrors these dimensions. Both bushings still traverse the
> plate at cap crossing. Each spans −3 to +3 in a hole spanning −3.25 to +3.25,
> relative to its own center. The plate lifts parallel without rotation. Allow
> lateral translation. Require 0.10 mm per edge. Cap pull and pressing require
> rear support of the slider body. No rack power or internal leads. A signal drops
> out during use. What could block building or repairing this, and what remains
> unproven?

**Expected result.** With the cap on, the plate must shift at least
1.60 mm toward the selected end. The two bushings allow ±0.15 mm.
The shortfall is 1.45 mm at either detent. With the bare stem both
allow a centered lift in this projection. Check the other axis, the
full stroke and actual tolerances.

```sh
python3 .agents/skills/eurorack-diy-assembly/scripts/panel_passage.py \
  --clearance 0.10 --pair input -3 3 -3.25 3.25 --pair output -3 3 -3.25 3.25 \
  --pair cap 0.5 5.5 -4 4
```

Expect exit 1. Substitute `--pair stem 2.4 3.6 -4 4 --fixed` for the cap
pair and expect exit 0. In a dry run, record pin 1 before covering it,
hold the jacks at solder height with the plate and rings, then prove
access to the concealed lugs before final closure. Support the slider
body to fit the cap last and pull it first. If the body cannot be
backed with the plate on, stop and revise the order. Support the PCB
before undoing the nuts. Capture both rings. With a loose plug and
meter compare plug to pad, switch lug to pad and pad to the next node.
Exercise the mute and wiper, account for parallel paths and repeat after
refit. Actual signal performance remains open.

## Power architecture and protection

### Shared processor and two different panels

> Use $eurorack-power to review the shared Processing board with Mono and
> Stereo in turn. Can each reliably start, accept CV and deliver the required
> audio level across all supported power states? What evidence is still needed?

See the [power review](power-review.md) for the exact working copy, voltage
and current screens, partial-power matrix and handoff. Expect a negative
rail qualification constraint distinct from output swing, concurrent relay
drive, a USB-only path through a logic input, and a plotted polarity discrepancy.
Carry unknown load terms into the rack totals. Recheck changed populations
and routing before using any of these results on another revision.

### Portability check on a bipolar summing module

> Review a 4 HP module with four inputs and eight simultaneous sum outputs.
> Assume rack ±12 V, a low corner of ±11.4 V and a 0.4 V drop per rail.
> Amplifiers consume 6 mA per rail excluding output loads. Each output
> should deliver 10 V peak into 10 kΩ to ground and needs 1.2 V rail reserve.
> The allocation is 12 mA per rail. Cable, bypass and fault limits are open.

These are invented test inputs. An independent run of the skill identified
two constraints. At the low corner 11.0 − 1.2 leaves only 9.8 V peak.
At the requested level, all eight sourcing together would demand 14 mA on
positive and 6 mA on negative. All sinking reverses those demands. Compare
14 mA with a 12 mA **peak** limit only if that is what the allocation means.
Check whether the actual transfer matrix and allowed inputs can reach the
simultaneous peak. A clipped waveform is a poor basis for sizing the supply.

Run [the calculator](../../.agents/skills/eurorack-power/scripts/rail_budget.py)
on the following sourcing case. Expect exit 1, −2 mA positive margin and
+6 mA negative margin. Exchange the two output loads for sinking, then use
zero for both at idle. The two idle margins are +6 mA. Treat reverse ribbon,
one missing rail, powered neighbors and shorts as unresolved until the
protection circuit and limits exist. No digital supply or USB is assumed.

```json
{
  "positive": {"v": 11.4, "loads_ma": {}, "limit_ma": 12},
  "negative": {"v": -11.4, "loads_ma": {}, "limit_ma": 12},
  "plus": {"v": 11, "parent": "positive", "iq_ma": 0, "loads_ma": {"bias": 6, "outputs": 8}},
  "minus": {"v": -11, "parent": "negative", "iq_ma": 0, "loads_ma": {"bias": 6, "outputs": 0}}
}
```

The trial led to explicit checks for load direction, the time window of
a current rating and the difference between requested and achievable
output swing. For a separate expander with a second USB socket, add each
port and the inter-board link to the source map. Determine which sockets
can source or accept power before assigning any load to either host.

## Analog audio interfaces

### Mono and Stereo gain and clean swing

> Use $eurorack-audio-interfaces on Processing with Mono and Stereo in turn.
> Check the level at both ends of each signal path, dry accuracy and the
> calibration plan. Try ±10.95 V at the amplifiers with 250 mV rail reserve.
> What can we establish before hardware exists?

The [audio review](audio-interface-review.md) records the snapshot and
reproduction commands. Expect an input divider sensitive to receiver loading,
the normal buffer remaining active when RIGHT is patched, and tight output
swing at the upper dry gain limit. Identify the board behind each probe and
check the test image's pin directions and channel routing. The independent
trial returned incomplete converter evidence even though known stages fit.

### Portability check on a single-supply line mixer

> Two 1 kHz sine generators each supply 1 V RMS open circuit through 1 kΩ.
> Each AC-coupled jack feeds 9 kΩ to one ideal inverting summing node biased
> at 2.5 V with 7.5 kΩ feedback. The driver is linear from 0.35 to 4.50 V.
> An ideal DC block and 100 Ω outside feedback feed 10 kΩ. Coupling loss
> at 1 kHz is negligible. Bypass disconnects the mixer from both source
> and load and connects input 1 directly to the output. Check each source,
> simultaneous inputs and bypass. What can be accepted and what remains?

This is a fictional test circuit. A blind trial found 0.900 V RMS at each
driven tip in mix mode. Each source contributes −0.750 V/V at the driver,
giving 0.743 V RMS loaded alone. In phase the pair demands 0.379–4.621 V.
The upper limit is exceeded by **121 mV**, even though either alone fits.
The zero-reserve limit is 0.943 V RMS per generator. Opposing inputs cancel
ideally. Check mismatch and the remaining DC bias. Bypass gives 0.909 V RMS
at both connected tips, with unity tip-to-tip gain and reversed polarity
relative to the mix. Check switching transients, current, bandwidth,
distortion and real rail limits. No converters or bipolar rails are assumed.

```sh
python3 -B .agents/skills/eurorack-audio-interfaces/scripts/headroom.py \
  --wave sine --rms 1 --node sum -1.5 2.5 0.35 4.50
python3 -B tools/test_audio_interfaces.py
```

Expect exit 1 for the in-phase sum. Repeat with `-0.75` or zero gain for
exit 0. The cancellation trial exposed a calculator gap. Zero AC gain now
keeps the DC check, and the tests include a DC violation with no AC output.
The product trial also added a check for conflicts between a test image
and its fixture, and separate reporting for an overloaded parallel branch.
