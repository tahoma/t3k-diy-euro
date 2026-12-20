---
name: eurorack-jack-behavior
description: Design or review Eurorack input jack normaling, CV and manual control interaction, gate or trigger response, and audio routing. Trace plug states and transitions through the circuit and any firmware to testable outcomes.
---

# Eurorack jack behavior

Start with what a musician expects on insertion, while patched and on
removal. Identify the module revision, jack and plug type, accepted behavior
and actual circuit or firmware under review. When designing from scratch,
propose a specific routing rule and explain the musical tradeoff. Keep open
choices visible, especially replacement, offset, attenuation and summing.

## Trace the signal and the decision

1. Draw the empty and fully inserted connections from the exact part's
   contact diagram. Map tip, ring, sleeve, normals and independent switches
   to symbol pins, footprint pads and nets. Check the drawing's viewing side
   and each supported plug type. Verify that the exported design includes
   shared sheets and both sides of each connector. Follow physical pads
   across boards. A normal terminal can exist on a footprint with no net,
   and an isolated terminal can still touch the tip. Agreement between
   schematic and PCB can still miss a required path omitted from both.
   List the continuity pairs to verify on an unpowered sample. Flag possible
   source contention during insertion or removal when contact order is unknown.
2. Follow each selected source through bias, protection, scaling, switching,
   inversions and the receiving circuit. For digital designs continue through
   sampling, calibration, filtering and routing to the observable result.
   Preserve units and polarity at each boundary. Check source loading when
   one normal feeds several inputs and when plugging breaks that fan-out.
3. Distinguish physical insertion, electrical value and what the consumer
   can observe. A normal contact can select a source without reporting
   insertion. Find two situations producing the same reading. If they need
   different behavior, identify the missing information or a hardware
   selection that resolves it. Check whether a presence signal actually
   reaches and is used by the intended circuit or firmware revision.
   For a detector, check its inactive bias through reset, whether supply
   loss looks like removal, and whether the value is valid when presence
   first asserts. For a hardware selector, show why the selected value
   alone suffices. For a sum, trace both contributions with a plug in.

## Exercise the behavior

Make a compact state table for the relevant inputs. Include the plug state,
local control, external signal, selected source or combination, receiver
value, requested action and observable outcome. Mark separately what the
contract requires, what the design predicts and what was measured. Use
distinct stimuli so an incorrect path cannot produce the same result by
coincidence. Include empty, driven zero, plugged with a floating far end
and representative nonzero inputs. Derive floating behavior from bias and
loading or mark it unresolved. On high-impedance nodes, calculate the
reading with the probe attached. Could the probe itself change a decision?

Run this sequence with the same cable, adapting it to the available controls.
Record the expected and predicted result at each step before testing.

1. Start empty at a recognizable local setting. Insert a source driving
   zero. Would the local contribution survive, disappear or change scale?
2. Move the local control while patched. Drive a distinct nonzero value
   inside the working range. Avoid clipping that could hide a missing path.
3. Disconnect **only the far end**. A break contact at the jack stays open.
   Compare the settled reading with a driven source at that same voltage.
4. Remove the plug at the module. Check the resulting value and who now
   controls it. Repeat in reverse where contact order or history matters.

- **Audio** — For linked jacks, exercise all patch combinations with
  distinguishable sources. Follow normals in order, check fan-out, summing
  and gain, and distinguish selected inputs from output routing and any
  stored audio or decaying tails. Change only the receiving jack from
  empty to driven silence, then apply a second signal. Probe both inputs
  before processing. A copied output can hide a missing normal.
- **CV and manual controls** — Compare ranges, impedances and transfer
  functions at the selection or summing point. Check endpoints, zero,
  polarity, saturation and settling. Move the local control while patched,
  then unplug. Determine whether the current position, retained state,
  pickup or another rule applies. Compare the sensed endpoints with the
  calibrated values needed for mute, off or center. For deferred changes,
  start work under one owner, change ownership, then finish the old work
  late. Check requested, active, displayed and saved states separately.
  Repeat with and without a prior active state.
- **Gates and triggers** — Establish level, edge, latch or retrigger
  semantics. Trace a signal already high at startup and on insertion,
  slow crossings in both directions, and minimum high and low intervals
  at adverse sampling phases. Separate guaranteed input bands from actual
  trip points and hysteresis. Unequal edge delays can shorten an interval.
  Compare the shortest high and low at the receiver with the longest gap
  between samples, including debounce and other work. Distinguish event
  capture from audible or visual response.

Add short ordered test sequences where a static row is insufficient. Include
the prior state, change, observation point, expected value and any deadline.
Cover insertion and withdrawal at conflicting local settings, contact bounce,
and startup or temporary unavailability when relevant. Check what happens
to commands received during fallback and which state an indicator reports.
Review partial-power and out-of-range behavior against the specified limits.

## Report the first divergence

Trim a failing sequence until removing another step would hide the fault.
Give the last matching observation and the first contact, net or decision
that disagrees with the intended behavior. If a choice is unsettled, show
the outcomes it changes. Separate continuity checks, schematic calculations,
logic tests and powered measurements. For unresolved cases specify the
stimulus, probes, simultaneous observations and pass criterion. Leave
missing limits and unmeasured timing explicit.
