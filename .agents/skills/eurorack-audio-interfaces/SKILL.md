---
name: eurorack-audio-interfaces
description: Design or review analog Eurorack audio inputs, outputs and dry paths. Use for gain staging, jack and line levels, loading, normal connections, clipping, converter calibration, protection, noise, distortion or a bench plan for an audio interface.
---

# Eurorack analog audio interfaces

Give the limiting stage, its margin at the specified load and what would change the
answer. Separate a calculated shortfall, missing evidence and a measured failure.
Return a pin-to-pin path, a level budget for each distinct route and a measurement
plan that can distinguish competing explanations. Keep module data in the project.

## Establish the paths

- Identify the revision, stuffed options, signal reference, allowed supply range at
  each device, firmware or switch state, and supported patches. Get the actual
  nominal, clean maximum and fault levels, loads, frequencies and acceptance limits.
  Label any trial values. For a sketch, compare plausible topologies conditionally.
- Trace jack tip, sleeve and switching contacts through protection, AC coupling,
  bias, buffers, gain, filtering, conversions, summing and drivers to each load.
  Work back from the required output as well. Name the board, ref, pin, net and
  probe return. Check physical mates, fitted links and copper against the schematic.
  An open route makes this a review of intent.
- Compare independent inputs, normals, plugs carrying silence, empty inputs and
  simultaneous operation. Follow branches that stay attached when a switch opens.
  Report an overloaded but disconnected branch separately from clipping on
  the selected path. Check coupling back into the path through shared supplies
  and inputs. For balanced paths check differential, per-leg and common-mode
  limits. Distinguish intentional feed from leakage.
- Trace dry, processed, startup, fallback and power-off routes where present. Check
  the actual relay state or test image, channel mapping, polarity, latency, gain
  and control independence. Check firmware pin directions against the fixture
  and installed links for possible driver conflicts before use.
  An audio pass-through can still depend on converters and software.
  Document a missing or inapplicable route explicitly.

## Budget the signal

1. State waveform, frequency, DC center and measurement plane. Distinguish source
   open circuit, loaded tip, internal pin and loaded output. Use volts peak for
   excursions, RMS for noise and the actual crest factor for conversions. Keep a
   voltage level and a gain ratio separate. See [calculations](references/budgets.md)
   for loading, calibration, headroom and uncertainty.
2. Solve the loaded gains and signs at each node, including feedback, source
   impedance, probe loading, receiving impedance and parallel destinations.
   Calculate required peak current and slew as well as voltage. For a mix, check
   simultaneous attainable phases and peaks. Bound dry/wet overlap during switching.
3. For converters establish strapping, analog supply, mode, gain, filters, sample
   rate, format, differential convention and independent measured full scales.
   Check the selected high-pass corner at the actual sample rate together
   with the coupling capacitors against the low-frequency allocation.
   Map both analog peaks and digital codes. Check saturation on both sides of any
   trim or DSP gain. A digital clip indicator can miss analog overload.
4. Compare the two excursions with local swing, input common mode, linear and
   current limits at the relevant rail, load and temperature. Refer each margin
   to the same source. Test the combined high-gain, offset and low-rail corner.
   Report the limiting stage in each state and any unbounded stages.
5. Reconcile passband, error, mismatch, idle noise, distortion and isolation with
   their own test conditions. Show what margin remains for unmodeled contributors.
   Qualify typical data and simulations by their conditions. Treat headroom and
   distortion as separate tests, including near input-pair transitions.

For a repeatable numerical screen, use [headroom.py](scripts/headroom.py) with
loaded gains and local limits. Label conditional runs when the gains or DC
centers are unknown. It can check biased nodes and parallel branches.
[Input conventions and example](references/budgets.md#voltage-screen) explain
the required calculations and what the script leaves open.

## Fault and measurement handoff

- Separate clean operation from survivability. Follow both polarities of overdrive,
  insertion overlap, output contention and shorts, with supplies on, missing,
  sequencing or externally back-powered. Include stored charge, rail rise, pin
  injection, reverse drive, resistor pulse and steady dissipation, and recovery.
  Recalculate when the amplifier saturates and virtual ground is lost. Identify
  the current return and check every affected rating before powered fault tests.
- Specify stimulus and probe at each boundary, source impedance, load and cable,
  supplies at the IC, mode, temperature, instrument bandwidth and residual floor.
  Record DC first. Isolate stages before injecting test signals. Identify any
  active driver that must be disconnected. Never infer a safe injection point
  from a matching test pad number on a different board.
- Measure gain and phase with a small signal, then sweep amplitude and frequency
  for compression, clipping and recovery at the worst load. Check output impedance,
  offset and stability. Compare loaded and unloaded results. Repeat with matched
  loads, alternate normal states, controls at extremes, and all channels active.
  Test dry polarity, delay and transients separately from intentional processing.
  Use distinct tones on linked paths. Compare a muted plug, a floating cable
  and removal at the module while watching both inputs before the dry switch.
- Assign each unresolved quantity a decision, test or owner. State what a pass
  would establish, which limits remain open and which results require hardware.
  Keep product choices, fixture scripts and case-specific findings outside the skill.
