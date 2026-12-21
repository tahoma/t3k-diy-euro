---
name: eurorack-power
description: Review Eurorack module power architecture and protection from a concept, schematic, PCB or bench plan. Use for rack or USB coexistence, reverse polarity, regulator choice, rail budgets, startup, heat, backfeed, grounding and partial-power faults.
---

# Eurorack power architecture and protection

Return a source map, a budget per operating mode, a fault matrix and an ordered list of
findings. Lead with the narrowest margin or the most consequential unknown. Give the
observation, consequence, evidence and next check for each. Separate intended behavior,
calculated bounds, routed connections, assembly observations and measured performance.

## Establish the evidence

- Identify the revision, installed population, optional boards, firmware modes and actual
  power cable. For a sketch, separate visible functions from proposed circuit blocks. Offer
  conditional comparisons and identify which missing decisions change the answer.
- Read the project's supply, signal, load, fault and temperature requirements. Identify
  available rack rails, connector limits, allowed rail window **at a stated location** and
  the loads required to operate together. Mark unknowns explicitly. Do not assume rack
  +5 V, a universal rail tolerance, USB power, a particular bypass circuit or a processor.
- Use primary drawings and electrical tables for exact fitted variants. Record test
  conditions, recommended operating range, guaranteed limits and absolute limits separately.
  A typical value is useful for sensitivity analysis. It cannot establish worst-case margin.

## Trace the complete circuit

1. For each source draw the connector and cable from both mating views. Follow pin numbers,
   stripe, key, exposed copper, protected and unprotected forks, switch and diode polarity,
   fuses, bulk capacitance, conversion, local decoupling and return. Check sign on negative
   rails and polarized parts. Inspect the **plotted** marking with hardware fitted. Verify
   cable continuity separately. A keyed shell cannot establish the crimp orientation.
2. Resolve logical labels to board, physical pin and reference. Use the netlist and fitted
   options, then compare to routed copper. Record opens and shorts before interpreting
   a circuit. Trace high-current and pulsed returns to their sources, including links
   between ground domains, jack sleeves, shields, USB host and instrument earth.
3. List every path into each unpowered domain. Include signal pins, pull-ups, protection
   clamps, divider references, converter reverse conduction, stored charge, debug headers
   and expanders. Resolve whether each USB port supplies, accepts, senses or isolates VBUS.
   Establish source priority, current limits and reverse blocking separately for each
   direction. A series diode only addresses its own branch.

## Calculate per mode and rail

Use signed voltages and positive current magnitudes for demand. Keep reverse current
separate. Show source, voltage range, direct loads, reflected loads, demand, derated
limit, remaining margin and provenance. Preserve missing inputs as unknown.

- Compare idle, peak sustained, startup and correlated transitions. Count each shared
  circuit once and each fitted channel even when unpatched. Trace switched loads through
  their enable signals. Check common enable steps, maximum brightness, processing and
  accessory peaks where applicable. Check minimum load when another source takes over.
  For bipolar loads count current through both rails without cancelling it. Check output
  sourcing and sinking in separate realizable cases, including simultaneous outputs.
  Label peak, average and continuous limits with their time windows. If swing runs
  out, show demand at the requested level separately from the attainable level.
  For example, two grounded loads taking 1 mA each at positive peaks add 2 mA to
  the positive rail in an ideal push-pull model. At negative peaks put those 2 mA
  on the negative rail instead. Retain both quiescent entries in both runs.
- Propagate from loads toward inputs. Linear regulator input current is output current
  plus ground current. A switcher's input current is output power divided by input
  voltage magnitude and efficiency at that operating point. Include overhead once.
  Use the [calculator](scripts/rail_budget.py) below for independent supply trees.
- Compare direct protected rails, linear and switching options at the **same** load.
  Include dropout, allowed input range, reverse current, ripple, layout, quiescent demand,
  output capacitance, stability, space and heat. Derate for ambient, enclosure, copper
  and nearby sources. Compute loss as input power less delivered power. Use junction rise
  only with applicable thermal data, otherwise name the required case or board measurement.
- At low input subtract cable, contact, protection, trace and return drops plus ripple.
  Compare against converter startup, supervisor release, analog common mode, reference
  headroom, required loaded swing and logic thresholds separately. Solve divider trips
  with the signed rail. Carry tolerances, bias and hysteresis. The most restrictive
  requirement can be a remote sense circuit. At high input check stress and dissipation.
- For each capacitor use its actual terminal voltage change and effective capacitance.
  Charge is C × ΔV and average charging current is charge divided by rise time. Peak
  requires source impedance, ramp, current limits or waveform evidence. Keep local charge
  separate across conversion stages. Include discharge, retry and startup into prebias.

## Exercise faults and transitions

Build rows for all off, each source alone, permitted combinations, each missing rail,
both removal orders, delayed ramps, dips and recovery. Consider reversed or displaced
headers, output overloads and external patch signals during each relevant state. Mark
impossible states with the reason. Include cycling and loss of a return in analysis.

For every row give the conducting path and return, live and dark nodes, expected
route or reset state, applicable limit, bound or unknown, and a discriminating check.
Bound injection per pin and in aggregate. Check the receiving rail's ability to sink it.
Compare a discharged rail held low with a floating rail. Check the real receiver's
rising and falling thresholds and startup defaults. A clamp or weak pull can set an
ambiguous logic level even when current is small.

Trace **which rail starts each timer**. Compare comparator trips, enable delays, switch
release, shunt action, signal decay and receiver validity for both slow and fast ramps.
Check whether enabling several loads together can drop the rail back across its trip.
A static power-good indication cannot bound that transient.

## Hand off verification

Separate design changes from tests requiring hardware. Start with unpowered pin,
polarity, return and continuity checks. For powered work specify approved current
limits and stop criteria from the design, fixture isolation, load steps, probe reference,
bandwidth, uncertainty and pass bounds. Identify missing prerequisites. Start with
limited sources and surrogate loads before exposing valuable modules, hosts or converters.
Keep reversal and excessive fault scenarios analytical until a protected fixture and
limits have been reviewed. Request rail and current traces across the transition, noise
at sensitive outputs and a thermal soak in the intended enclosure. Record revision,
state, setup and residual risks. Never mark an unperformed test as passed.

## Run a steady-state budget

From this skill directory run `python3 scripts/rail_budget.py mode.json` with Python 3.9+
or pass `-` for stdin. Use one file per simultaneous operating point. For example, the
following illustrative inputs give 10.417 mA into the converter, 25 mW loss and
12.417 mA total on the positive rail. The negative rail stays incomplete.

```json
{
  "rack+": {"v": 12, "loads_ma": {"analog": 2}},
  "rack-": {"v": -12, "loads_ma": {"analog": 2, "driver": null}},
  "local": {"v": 5, "parent": "rack+", "efficiency": 0.8,
            "loads_ma": {"display": 20}, "limit_ma": 500}
}
```

Supply direct loads only. For same-polarity step-down stages use either total
`efficiency` as a fraction or `iq_ma` for linear ground current (zero for a specified
series drop). Enter upstream idle current directly for a dormant converter. Use `null`
for missing loads and `{}` only for an explicitly unloaded node. Omit unknown limits.
`known_ma` shows the modeled subtotal. Inspect `total_ma`, `margin_ma`, `input_ma`,
`loss_mw` and `over_limit`. Null means incomplete or inapplicable. Exit 1 means a
known overload, 2 invalid input and 0 neither, including incomplete cases. Model
shared-source arbitration, inverting stages, injection and transients separately.
