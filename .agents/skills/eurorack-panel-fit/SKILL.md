---
name: eurorack-panel-fit
description: Lay out or review a Eurorack front panel against the rack, fitted controls and PCB stack. Use for 3U or 1U dimensions, 4 HP control layouts, HP tradeoffs, rail clearance, case depth, aperture registration, tolerance stacks, assembly or access while patched.
---

# Eurorack panel fit

Answer the mechanical question at the fidelity the evidence permits. For an
early layout, propose dimensioned centers and name the assumed envelopes.
For a fit review, start with the tightest conflict or missing dimension.
Follow the project's approved controls, spacing constraints and release criteria.

## Choose the rack interface

- Use [rack dimensions and drawings](references/rack-dimensions.md) for
  the IEC framework, Doepfer 3U, Intellijel 1U and Pulp Logic 1U Tiles.
  Identify the row before sizing a panel. If only “1U” is known, compare
  both mounting patterns or obtain the screw-row spacing.
- For a module that could change formats with just a faceplate swap,
  consider [4 HP in 3U and 22 HP in Intellijel 1U](references/rack-dimensions.md#one-assembly-two-faceplates).
  Check the same populated assembly upright and rotated 90° before
  committing to the control layout.
- For a 4 HP sketch, compare the [knob and jack layout studies](references/4hp-layouts.md).
  Match the inventory, frequency of adjustment and longest legend to a
  starting pattern. Recheck both the front hardware and the PCB courtyards
  with the proposed parts. Use the 1U comparison when a swap is useful.
- Use [commercial case depths](references/case-depths.md) for published
  limits by model, row and location. Report both rigid and fully cabled
  depths from the rail seating plane. Check local obstructions under the
  actual occupied area, including at the edges of a case.

## Establish a common frame

- Identify the variant, panel and board revisions, rack or case drawing,
  finished dimensions and part drawings. Derive the HP allocation from the
  rack pitch. Check the finished width and side clearance against it. Include
  the attachment grid, screw travel, neighboring modules and the case depth
  datum. Check each board, mate and cable against the rail section along
  its insertion path. Distinguish a drawing's illustrative edge band from
  the opening behind the panel. If the rack is unknown, give the minimum
  opening and label any reference rack as a comparison.
- Declare units, origin, view, positive axes and the two surfaces defining each
  gap. Transform the panel, placed boards and part drawings into that frame.
  Verify scale, rotation and any reflection with asymmetric landmarks such as
  a keyed flat and pin 1. A footprint origin may be an electrical pad.
- Match each required feature to its opening and its actual shaft, bushing,
  lens, emitting area or connector mouth. Account for intentional offsets,
  faceplate-only parts, shared windows and unused options. Report missing or
  ambiguous matches. Compare native cutouts and drill exports with the layout
  when available. Two views generated from the same centers can agree even
  when the manufactured hole is wrong.
- Compare installed Z offsets, rotations and seating surfaces across repeated
  parts and variants. Check that the model actually seats against the intended
  stop. Locate loose nuts and washers independently of the body.

## Check the holes that locate the hardware

Follow each shaft back through the panel to the PCB. Include unnumbered
mounting tabs, keys, blades and lead swages. Check each placed pad's drill
size and direction in the manufacturing output, even when footprint angles
match or library differences were reviewed. Distinguish the supplier's
recommended opening, the actual part limits and any simplified model.

For a round-ended slot of overall length L and width W, its cutter travels
L − W between end centers. Transform the tab corners into the slot frame.
For a rectangular tab, the signed clearance is W/2 minus the greatest
distance from a corner to that **finite segment**. A round hole has zero
travel. Include relative offsets and rotation. Use finished sizes and
recheck pad rings, edge clearance and routes before changing a drill.

Use [slot_fit.py](scripts/slot_fit.py) for a sharp rectangular tab. Supply
the tab's local X and Y sizes, center and rotation in degrees from +X toward
+Y. Supply both cutter **centers** in that same frame, coincident for a
round hole. Width is the finished diameter. Check the largest tab against
the smallest opening and adverse alignment. Reserve any additional radial
clearance with `--allowance`. Count each tolerance once.

```sh
python3 scripts/slot_fit.py --tab 1.4 0.6 --center 0 0 --angle 0 \
  --start -0.4 0 --end 0.4 0 --width 1.2 --allowance 0.1
```

## Find the limiting fit

1. For new layouts, reserve rail and rack fastener space. Group controls by
   use and place the most constrained parts with their plug, hand and tool
   envelopes. Trace a typical patch. Keep frequently adjusted controls
   reachable across the cable bundle. Compare alternatives with the same
   inventory and allowances. If centers move, recheck supports, connectors
   and shared variants.
2. Check outlines at the depths where they coexist. Include cutout corner radii,
   anti-rotation features, nut and washer seats, knob skirts, full travel,
   bodies, tabs, solder fillets, tails and opposite-face mates. Intersecting
   projections need a section through the parts. For circular openings, the
   radial margin is (minimum hole diameter − maximum inserted diameter) / 2
   minus worst relative center displacement. Keep CAD mismatch separate from
   fabrication and assembly variation, counting each contribution once.
3. Identify what locates each part and what carries insertion and knob loads.
   Reconcile all seating heights at the same PCB spacing. Check board bow,
   connector engagement, thread runout, minimum solder projection and maximum
   rear protrusion. Intersect the spacing ranges allowed by the bodies and
   contact insertion limits of all mates. Compare that interval with the
   full standoff tolerance range. A partial overlap needs a way to control
   seating without preload.
4. Walk through assembly and service in order. Sweep fasteners and tools,
   mating motion, cable bends and strain relief. Check full plug seating,
   grasp and removal with adjacent jacks occupied. For a cabled socket such
   as USB-C, include the internal plug and relaxed cable path if present.
   Recheck the motion and local bends after changing a seat height.
5. Sweep screw heads and washers over the entire allowed shank motion,
   including transverse play at rounded slot ends. Check all plotted ink,
   including symbols and arcs. Verify each lettering style at final scale
   and match the visible labels to the required controls and indicators.
   Separate rigid interference, touching envelopes, obscured markings
   and assumed finger space in the findings.

## Board-to-board connectors

Use [connector_fit.py](scripts/connector_fit.py) when several mates share
one gap between facing board surfaces. For each `--mate` give its name,
total opposing housing height, contact reach at zero gap, and minimum and
maximum permitted insertion. Reach is the sum of pin tip height and socket
entry height from the respective boards. Insertion is reach minus gap.
Use the manufacturer's engagement limits, independent of the modeled pocket.

```sh
python3 scripts/connector_fit.py --gap 8.9,9,9.1 \
  --mate A 8.5,8.6,8.7 11.4,11.5,11.6 2.2 2.8 \
  --mate B 8.3 11.0 1.8 2.2
```

Gap, housing height and reach accept `min,nominal,max` or a single nominal
value with unknown limits. Check the entire standoff range against the
intersection. A zero margin meets an inclusive limit but leaves no reserve.
Treat the result as conditional on the supplied dimensions.

Both scripts use Python 3 and mm. Run them from the skill directory. Exit
1 means a slot touches, interferes or misses its allowance, or a connector
limit is violated. Exit 2 indicates invalid input. Exit 0 covers only the
geometry and limits tested.

## Optional calculation for panel-clamped through-hole controls

Use [control_stack.py](scripts/control_stack.py) with Python 3 when the PCB
is parallel to the panel, the shoulder locates the part and the leads run
straight into the board. Re-derive the stack for PCB-seated, angled or
floating parts.

- Body gap = panel back to PCB front − rear spacer − shoulder to body bottom.
- Lead projection = lead length below body − body gap − PCB thickness.
- Gross bushing exposure = shoulder to bushing end − rear spacer − panel
  thickness. Check usable thread separately.

Run from the skill directory. Supply each dimension in mm as `min,nominal,max`
or a single nominal value when limits are unknown. Use `0,0,0` for no spacer.
The calculator combines independent limits. For dimensions sharing a datum,
check whether the extreme values can occur together. These values are examples.

```sh
python3 scripts/control_stack.py --spacing 9.9,10,10.1 --body 8.4,8.6,8.8 \
  --spacer 0,0,0 --lead 3.1,3.3,3.5 --pcb 1.5,1.6,1.7 \
  --bushing 5.8,6,6.2 --panel 1.9,2,2.1
```

## Deliver the review

Give a dimensioned layout or a list of limiting pairs with sources, signed
nominal and worst-case gaps, required allowance and disposition. Report
unbounded inputs explicitly. A negative body gap means interference and a
negative lead projection means a buried end. A positive value still needs
comparison with the required margin. Name the smallest change or measurement
that resolves each conflict. Separate calculated fit from a scale print,
unpowered trial assembly and patched rack observations.
