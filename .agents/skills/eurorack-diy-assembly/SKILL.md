---
name: eurorack-diy-assembly
description: Review a DIY Eurorack module from loose parts through installation, patching, fault isolation and repair. Use for solder and fastening order, faceplate alignment, tool reach, cable handling, component replacement, recovery access or planning an unpowered build trial.
---

# Review DIY assembly and serviceability

Follow a builder's hands in both directions. Start with a named variant, assembly
option, revision and task. Use the actual parts, cutouts, board faces, drawings,
available tools, plugs and case. Record anything available only as a nominal model.
Keep the review and proposed trials unpowered. Distinguish desk evidence, trial
observations and later functional qualification.

## Map the constraints

- Mark the locating surfaces, shoulders, keys, load-bearing faces, free play and
  travel. Trace forces from plugs, knobs, buttons and cable pulls to the structure.
  Check what takes the reaction while the assembly is only partly supported.
  Look for loads transferred into a solder joint, connector or fragile lens.
- Inventory loose pieces, captive pieces, orientation marks and one-use retainers.
  For each fastener identify its bearing area, tool, counterhold, engagement,
  bottoming risk and escape path. Check eccentric washers, chamfers and shims
  at adverse positions. Use verified tightening limits when supplied.
- Use the panel fit method for installed geometry and KiCad verification
  for pad, hole, marking and connectivity evidence when available. Carry
  the dimensional frame, allowances and missing measurements into this review.

## Walk the build

Write the proposed operations in order. For each record **what supports the work,
what must already be fitted, where hands and tools enter, what becomes inaccessible
and the last inspection before that happens**. If two steps each need the other
finished first, describe the blocked sequence and try a reversible intermediate step.

1. Record board IDs while visible. Verify stuffing options, polarity, pin 1,
   front/back orientation and connector numbering against the physical parts.
   Use an assembly drawing for marks that disappear under parts.
2. Plan soldering by joint access on both faces. Project the fillet, iron, cutters
   and lead ends into neighboring bodies. Trial the awkward joints before populating
   their neighbors. Inspect, clean and check isolated connections before covering
   them. Identify the last opportunity to use each essential probe point.
3. Dry-locate controls with the intended panel and hardware. Check axial support,
   shortest lead, lens recess, nut engagement and full travel. If the plate sets
   solder height, rehearse removing and refitting it **after** the leads become
   fixed. Account for loose pieces behind it. Tack, inspect alignment and finish
   joints only after a workable sequence is known.
4. Check keying, offset and reversal before contacts engage. Support both sides,
   approach along the insertion axes and check all rows together. Measure relaxed
   spacing before tightening. Never draw an incompletely seated mate home with
   screws. Recheck bow, control freedom, cable loads and alignment as clamps take up.
5. Route complete cables including both terminated ends. Try the unsupported cable
   first. Check bend, abrasion, slack and relief at every intermediate pose. A guide
   may need threading before closure and fastening much later. Demonstrate a way to
   release, retrieve and replace it before making it captive. For a tied cable
   simulate the first few millimetres of withdrawal with the tie still in place.
   Prove cutter and shield access before assuming movement can create tool room.

## Check the swept path

Inspect entry, full motion and exit including the hand, socket wall and depth,
counterhold, screwdriver swing, latch, cutter jaws, guards and neighboring modules.
A tool that fits over a nut may still fail to pass over the shaft or lever.
Try both detents, combinations of adjacent controls and the number of hands needed
to hold unstable positions while moving the panel.

For a parallel plate crossing several fixed parts, take a slice at a common lift
where those parts still overlap the plate thickness. Project each part and its hole
onto the same signed lateral axis in mm. Use a common datum within each pair.
Run the bundled Python 3 helper from this directory. Repeat for other axes, lift
positions and tolerance limits. Recompute the crossing height when a lever moves.
Check shaft flats at the allowed rotation extremes. Use `--fixed` for zero lateral shift.
To rule out a path, use the smallest guaranteed occupied span inside a part
and the largest usable opening. Avoid claiming a blockage from an oversized
bounding box. To screen a candidate fit, use the opposite tolerance extremes.

```sh
python3 scripts/panel_passage.py --clearance 0.1 \
  --pair shaft -2 2 -3 3 --pair lever 1 3.5 -3 3
```

Arguments per pair are name, part min/max and opening min/max. With clearance
`c`, the plate must shift by at least `part_max + c − opening_max` and at most
`part_min − c − opening_min`. Intersect the ranges. This example requires a
common shift of +0.6 to +0.9 mm.
Exit 1 rules out the specified motion at this slice, 2 means bad input and 0
leaves a candidate. A shared interval does not prove continuous travel, corner
clearance, tilting, tool access or achievable tolerances. Test the real path.

## Walk the return trip

- **Mounted use.** Fill the patch field with representative plugs, fit neighbors
  and test control travel, sight lines, grip, unplugging and routine external
  access. Identify any controls or cables that must move first.
- **Rack removal.** Identify every power source and tether. Plan isolation,
  support and screw capture. Check how far the module can move before the first
  lead goes taut and how far it must move to reach the release. Identify which
  end can actually be disconnected. Include the case rail and adjacent panels.
- **Bench service.** Pick a likely fault and a hard-to-replace part. Trace an
  accessible test on each side of the suspect interface. Separate contact,
  harness and board faults where possible. Account for normal contacts and
  parallel paths. State what still requires powered diagnosis. For forced recovery
  identify the first stage that exposes the controls and their connection.
- **Replacement.** Work from the closed unit. Back the part directly when removing
  a press-fit cap. Support the board before releasing the last structural nut.
  Check whether a latch, restraint, hidden screw or rigid plug prevents even the
  first movement. Record the actual withdrawal stroke, support, stopping point
  and replaceable consumables.
  Distinguish access to remove an old part from access to install a new one.
  Replay alignment, inspection and isolation checks on reassembly.

## Report and test

Lead with the first blocked operation per variant. Give the references, dimensions,
margin and evidence, consequence, feasible alternative or required measurement.
Return changed clearance assumptions to the fit review. Provide an unpowered
trial with tools, initial state, build, removal, refit, observations and explicit
stop conditions. Capture the tight pose and measured clearances. Stop for force,
board flex, cable tension, trapped tools, lost hardware or ambiguous orientation.
Leave unsupported fits and powered behavior open.
