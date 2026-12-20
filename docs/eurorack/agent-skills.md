# Reusable Eurorack design skills

Use [`$eurorack-panel-fit`](../../.agents/skills/eurorack-panel-fit/SKILL.md) to lay out a
front panel or check the fit of an assembly. Use
[`$eurorack-jack-behavior`](../../.agents/skills/eurorack-jack-behavior/SKILL.md) to follow
audio, CV and gate inputs through patch changes. A jack can need both reviews.

Each folder in [`.agents/skills/`](../../.agents/skills/) can be copied as a unit to another
project. An agent can also read its `SKILL.md` directly. Supply the receiving project's drawings,
requirements and part choices. For example, a front USB-C socket calls for checking plug access
and any internal cable sweep. The [PROG placement and assembly order](usb-c-adapter.md#shared-mechanical-placement-and-seating)
apply to this particular stack.

The [skills roadmap](roadmap.md#reusable-eurorack-design-skills) tracks
panel fit, jack behavior, parts sourcing and BOM review, KiCad layout and
verification, and DIY assembly and serviceability.

## Developing a skill here

When a review uncovers a repeatable problem, record the smallest case that exposes it.
Keep project data and CAD readers here. Put the general decision or calculation in the
skill. Try the changed skill on the project and on a module with a different constraint.
Give a fresh agent the prompt and inputs without the expected result. Compare its findings
with the checks below. Revise the skill if it misses a failure or assumes a T3K choice.
Keep calculated results separate from physical qualification.

## Front-panel fit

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

### Choosing a layout for a 4 HP sketch

Start with the [portable pattern and spacing reference](../../.agents/skills/eurorack-panel-fit/references/4hp-layouts.md).
The following project studies include the hardware, editable drawings and calculated
lettering fields. Each pattern uses one board for both orientations.

- [Four staggered or six aligned knob/jack pairs](../../hardware/panel/concept/dual-format/README.md)
  · [Print the panels, legend details and side views](../../output/pdf/dual-format-panels.pdf).
- [All-jack and all-knob layouts](../../hardware/panel/concept/dual-format/banks.md)
  · [Print the panels, hand spacing and PCB details](../../output/pdf/dual-format-banks.pdf).

> Use $eurorack-panel-fit on a 4 HP utility with five pairs of switched
> jacks. Use the example hardware and keep the first channel on the left
> in Intellijel 1U. Would two columns work? Locate the first input on
> both plates and check the closest plug and PCB gaps.

Two unmodified courtyards need 21 mm of width. Stagger ten jacks with
the sleeve pins inward. For a first input at board (12.50, 5.625), check
(13.00, 15.875) on 4 HP and (7.325, 16.825) after a counterclockwise
turn on 22 HP. Expect 4.31 mm between Ø8 plugs, 0.25 mm between
courtyards and 0.30 mm to the nearest board edge.

> A different 4 HP design has eight pots with shaft-centered courtyards
> 14 mm wide by 13 mm tall, Ø14 washers and 2.09 mm high labels. Can
> the offset eight-knob column be reused with 0.50 mm ink clearance?

The 13.25 mm pitch leaves 0.25 mm between courtyards but overlaps washers
by 0.75 mm. At U6.50, each courtyard also overhangs the PCB by 0.50 mm.
Side labels alone cannot fix the interference. Centered labels between
washers would need at least 17.09 mm pitch. Six centered controls at
18 mm pitch leave 3 mm for lettering.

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
