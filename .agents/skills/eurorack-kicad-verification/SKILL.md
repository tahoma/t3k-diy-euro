---
name: eurorack-kicad-verification
description: Plan or review a Eurorack KiCad PCB from schematic to fabricated geometry. Use for layout and routing reviews, ERC/DRC and exclusion audits, stacked boards and fixtures, solder access, or checking drill, Gerber and stencil outputs against the placed design.
---

# Verify a KiCad layout

Establish which question the evidence can answer. Placement can be reviewed with open
connections. Routing needs continuous copper and return paths. Fabrication also needs
verified plots, parts and processes. A review alone grants no authority to edit, order or release.

## Freeze the inputs

1. Identify each variant, shared board, fixture, face, stuffing option and stage. Obtain
   the intended circuit, physical pin map, fit drawings, assembly order, stack and fab rules.
   Distinguish accepted limits from proposals. Record missing inputs as open checks.
2. Record commit, dirty state including new files, input hashes and prior findings. For
   work in motion, copy and verify one coherent snapshot. Keep relative hierarchy,
   project, rules, symbol and footprint tables, custom libraries, stack and models together.
   Use a second copy of the last routed revision for comparison. Never refresh from a
   library, save a refill or plot into the source tree during review.
3. Record `kicad-cli version`, library search paths, global configuration, resolved
   library revisions, model substitutions and unresolved links. Run both copies in the
   same environment. Distinguish an environment change from a design change.

## Trace the circuit before judging placement

For each top-level schematic and PCB use a fresh output directory. Example for KiCad 10
with `sch` and `pcb` set to the paired files. Check the installed command help for other
versions. Run every command independently and record stderr and exit status. Findings can
return nonzero. Verify the report actually exists, parses and names the intended source.

```sh
out=$(mktemp -d)
kicad-cli sch export netlist --format kicadxml -o "$out/nets.xml" "$sch"
kicad-cli sch erc --format json --severity-all --exit-code-violations -o "$out/erc.json" "$sch"
kicad-cli pcb drc --format json --severity-all --schematic-parity --exit-code-violations -o "$out/all.json" "$pcb"
kicad-cli pcb drc --format json --severity-error --severity-warning --schematic-parity --exit-code-violations -o "$out/active.json" "$pcb"
kicad-cli pcb drc --format json --severity-error --severity-warning --refill-zones --exit-code-violations -o "$out/refill.json" "$pcb"
```

- Compare netlists by sets of (hierarchical reference, pin) on each net. Also compare
  labels, parts, values, footprints and intended opens. Inspect splits, merges, swapped
  pins, repeated pad numbers, power flags, net ties, DNP and unnumbered hardware.
  Follow a critical path from source to load across sheet and board boundaries.
  Check each physical pad on the PCB. Parity can agree with a wrong schematic.
- Separate ERC per sheet, DRC rule violations, unconnected items, parity, exclusions and
  globally ignored rules. Record the actual parity command. An empty JSON section alone
  does not establish that it ran. Compare saved fill with a temporary refill. Check
  the plot's fill state separately. Label inherited, changed, new and unresolved findings.
- For **each** exclusion, locate the rule and objects, read the saved reason and confirm
  whether the current report actually excludes it. A movement, replacement, removed
  waiver or library revision can change that result. For KiCad 10 single-footprint
  library mismatches, run the bundled read-only helper with Python 3.10+.

  ```sh
  python3 scripts/footprint_exclusions.py "$project" "$out/all.json" --prior "$previous/all.json"
  ```

  Supply the current `.kicad_pro` and all-severity JSON reports. Omit `--prior` for a
  first review. The helper inventories these markers by UUID. Review other rule types
  directly. Compare each instance in footprint-local coordinates with the resolved
  library and part drawing. Check pad number, shape, offsets, slots, plating, mask and
  paste before graphics, courtyard and body. Record a disposition and retest trigger.
  Do not bulk-clear warnings or carry approvals across revisions.

## Review the placed and routed assembly

- Establish a common physical frame with units, origin, face and axis directions.
  Derive the translation, rotation or reflection from the mounting arrangement and
  keyed landmarks. Check pin 1, row order, far end and an off-axis feature. A back
  footprint can already be transformed. Map **every** contact by position, including
  unused pins, grounds and connector-specific numbering. Check both drill sizes,
  pitch, polarity, seating height, insertion sweep and key. Recompute for fixtures.
- Place constrained interfaces and supports first. Check actual housings, overhangs,
  tolerances, hardware, cable bends and access throughout assembly. Hand dimensions,
  datums and margins to `$eurorack-panel-fit` if available. Otherwise bound clearance
  from the drawings and list missing measurements. Inspect numerical margins even
  when a checker exits successfully. Intersect allowable ranges for the same variable
  across all mates and the enclosure before proposing a spacer change. Check whether
  keepouts actually forbid pads, vias, tracks and pours. Test exempt objects separately.
- Group parts by circuit and review escape space, input protection, local bypass loops,
  high-impedance nodes, noisy edges, rail widths and return currents. Inspect filled
  copper on each layer beneath critical routes, at splits, necks, stitching and layer
  transitions. Explain any plane used for signal escape. Track missing routes by net.
  Defer conclusions about return continuity until routing and refill support them.
- Identify insertion and solder faces per reference. Project the **whole exposed
  joint** onto the solder face against other bodies and courtyards. Allow for fillet,
  lead trim, tool angle, sequence and later rework with sockets and mates installed.
  Test all alternate lands. Flag a courtyard incursion for investigation and measure
  actual body clearance before calling a collision. For each test point record the
  build stage and direction from which a probe can actually reach it.

## Read the outputs as the fabricator would

1. In fresh directories per board and option, export Gerbers for the actual copper
   stack, mask, paste, silk and profile, plus separate plated and nonplated Excellon.
   Record origin, units, precision, mirroring, slot mode, DNP settings and hashes.
   Check the actual order files as well as raw plots. A script may stop at the first
   failed board. Exercise its remaining variants separately.
2. Read the emitted geometry independently. Restore coordinates using file headers and
   asymmetric landmarks. Match features one-to-one, preserving duplicates. Compare
   centers, extents, shape, layer and polarity at stated plotting precision. A slot
   includes cutter diameter plus travel between endpoints. Check plated status, ring,
   closed outer profile, cutouts, edge clearance and support holes. Include both sides
   of a mate. Equal counts can hide shifted openings.
3. Inspect copper and mask at critical pads, vias and keepouts. Check actual paste
   against the stuffing plan. Intersect **drilled bores** with paste even on the same
   net. For a circular drill outside a rectangular opening subtract the drill radius
   from the shortest center-to-rectangle distance. Use the plotted shape for rounded
   corners, slots and complex apertures. Report containment separately. Distinguish
   signed gap from margin. A −0.02 mm gap against a +0.08 mm requirement misses by
   0.10 mm. When comparing plots, hold the bore fixed only if stated. Require the
   agreed process margin or evidence of a qualified via treatment.
4. Compare actual plotted strokes with mask openings, fitted bodies and seating tools.
   Check face, readability, reference coverage, connector orientation, pin 1 and polarity
   against the physical part after assembly. Distinguish orientation dots in illustrative
   models from keying and printed ink. Name any references needing a drawing.
   Check that designations and marks survive plotting and clipping.

## Deliver the review

Lead with blockers for the requested stage. For each discrepancy give board, variant,
reference and pin, face or layer, coordinates and frame, expected versus observed
value with units, evidence, baseline status, consequence and next test. Distinguish
observations from risks. Include commands, versions, input identity and coverage
limits. Separate CAD checks, fabrication constraints and hands-on qualification.
Rerun affected checks on all mates and variants after any change.
