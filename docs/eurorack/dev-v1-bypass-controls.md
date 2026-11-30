# Dev v1 optional gate-controlled bypass

Use two independent command links after resolving the gate or toggle. The
optional analog adapter uses the local test nodes and isolation bridge on
[single-board Dev v1](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro).
Keep the adapter independently powered for testing. The mated Dev design
below documents the origin of the two command circuits.

In the mated design,
JP6 controls the Seed path over J1.14 through the processor receiver and
JP7 controls the separate analog switch adapter. The shared processor carries the
left rack audio stage and the I/O board carries the right. See the [audio checkout](left-audio-path.md)
and [issue #18](https://github.com/tahoma/t3k-diy-euro/issues/18).

Open **Left bypass command** or **Right bypass command** in the standalone
Dev v1 project. The [mated Dev reference](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-io.kicad_pro)
retains the corresponding earlier bench sheets.

- [Dev v1 left bypass command](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-bypass-left.kicad_sch) · [Earlier mated preview](figures/dev-v1-bypass-controls-draft.png)
- [Plug-in adapter project](../../hardware/eurorack/dev-v1-io/optional-bypass-adapter/t3k-euro-dev-v1-bypass-adapter.kicad_pro) · [Schematic preview](figures/dev-v1-bypass-adapter-draft.png)
- [Plug-in adapter schematic](../../hardware/eurorack/dev-v1-io/optional-bypass-adapter/t3k-euro-dev-v1-bypass-adapter.kicad_sch)
- [Shared processor project](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro), **Bypass receivers** · [Receiver preview](figures/processor-left-bypass-draft.png)

## One command, two links

The normally closed jack contact selects the debounced maintained toggle
with no plug. Inserting a plug gives the gate tip priority, even when the
gate is low. The gate has its own divider, negative clamp and hysteresis.
The toggle-only RC leaves short external gate pulses on the fast path.
JP202 selects core CTRL_5V on 1–2 or current-limited +5 V at J22 on 2–3. Leave it open for off and fit only one shunt.
On standalone Dev v1, use TP401 to probe BYPASS_H and TP402 to probe PROCESS_H.

The shared command is high for PROCESS after inversion. JP6 sends the
bounded 0–5 V `PROCESS_CMD_L` command to the left receiver on Dev v1.
In the mated design the command crosses J1.14. The receiver transistor sinks
D23 when PROCESS is requested. The 10 kΩ pull-up comes from Seed3 H38, its own
digital 3.3 V output. Physical D23 remains HIGH for BYPASS and LOW for
PROCESS. A weak gate pulldown leaves the transistor off when JP6 is open,
giving powered Seed3 HIGH/dry. The bench 5 V rail drives the transistor gate and stays separate from
H30 and H38. The 2.2 kΩ drain resistor limits contention current and
predicts about 0.60 V at D23 when sinking against the 10 kΩ pull-up.
Check that low level with the selected GPIO configuration.

JP7 independently sends the PROCESS command to the analog adapter.
The adapter's DG419LDJ+ connects COM to the normally closed dry input
for LOW and the normally open codec input for HIGH. Its control
pulldown selects analog dry with JP7 open while the adapter has valid
analog supplies. Leave JP7 open until both analog rails are stable and
the codec is ready for any wet comparison. See the
[DG419L datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/DG417L-DG419L.pdf).

| Comparison                                  | JP6 Seed3 command  | JP7 adapter command | Analog audio path             |
| ------------------------------------------- | ------------------ | ------------------- | ----------------------------- |
| Seed3 only                                  | 1–2, follow        | Open                | JP201 closed                  |
| Analog switch only, with Seed3 FX available | 2–3, force PROCESS | Closed              | JP201 open, adapter connected |
| Both commands from toggle or gate           | 1–2, follow        | Closed              | JP201 open, adapter connected |
| Standalone buffered analog dry              | Open               | Open                | Isolated Dev v1 driver        |

The two command paths are separate. Open Dev v1 JP201 before inserting
the adapter so its output cannot drive H18. The stock pedal firmware treats
D23 as a momentary footswitch.

## Right Seed3 command

The right conditioner drives the open-drain Q702 receiver. Its drain circuit
connects to H31/D24 locally on Dev v1, or through J1.15 in the mated design, with
the 10 kΩ pull-up at the Seed. JP252 selects core CTRL_5V on 1–2 or separate current-limited +5 V at
J26 on 2–3. J26.2 is DGND. JP11 pins 1–2 follow the
conditioned right command. Pins 2–3 force PROCESS. With JP11 open, the
processor pull-up requests dry when firmware uses the right input. Keep
JP11 open with the stock pedal firmware, which uses D24 for an LED.
TP251/252 expose PROCESS_H and BYPASS_H, TP253 GATE_REF, TP254 local
+5 V and TP255 DGND. Fit the analog adapter to the left path only.
[Dev v1 right bypass schematic](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-bypass-right.kicad_sch) ·
[Earlier gate and toggle preview](figures/dev-v1-right-bypass-draft.png) ·
[Earlier right open-drain output preview](figures/dev-v1-right-bypass-output-draft.png)

## Adapter connections

The normally closed Dev v1 copper link JP201 connects H18 to the left output driver.
Open it on powered-off Dev v1, verify separation and attach the DG419 adapter
using stock bench leads. Restore the bridge after testing. With the Seed removed,
the driver can also be exercised directly on TP202. Check both rails and both
source levels before fitting the adapter. The product processor has a fixed
left codec path.
[Shared audio stages](left-audio-path.md#optional-dev-v1-analog-bypass)

| Adapter P1 | Dev v1 tap | Signal            |
| ---------- | ---------- | ----------------- |
| 1          | TP203      | Seed3 H18 / wet   |
| 2          | TP202      | Left driver input |
| 3          | TP201      | Conditioned dry   |

| Adapter J20 | Connect to                      | Function          |
| ----------- | ------------------------------- | ----------------- |
| 1           | Current-limited analog + supply | Analog +12 V      |
| 2           | Fixture analog return           | AGND              |
| 3           | Current-limited analog − supply | Analog −12 V      |
| 4           | Dev v1 J23.1 through JP7        | PROCESS_H command |

J23.2 is the control reference. Verify the fixture return before attaching
control or signal links. Disconnect the adapter for USB-only tests until
its analog rails and partial-power behavior are qualified.

## Calculated thresholds

The 100 kΩ + 100 kΩ series path and 22 kΩ leg scale the gate. A 2.2 MΩ
feedback resistor sets hysteresis around the 100 kΩ / 4.7 kΩ reference.
With 5.00 V power and the nominal comparator-output levels, calculated
trip points are 2.28 V rising and 1.85 V falling. A corner calculation
with 1% resistors, 4.75–5.25 V and ±5 mV offset gives 2.01–2.54 V
rising and 1.63–2.09 V falling. The model omits diode leakage, jack
contact overlap and parasitics. The 1 nF gate-sense capacitor gives
about 20 µs with its nominal source resistance. Confirm the trip
pairs and complete high/low pulse timing on the actual fixture.

## Bench verification

1. With JP6 and JP7 open and the adapter unplugged, check the conditioned
   waveform for rising and falling thresholds between 1 V and 3 V.
   Exercise slow edges, 1 ms highs and lows, insertion and removal,
   the floating patched tip, and toggle bounce. Measure the gate input
   node, comparator output and the supply during the ±15 V tests.
2. With the Seed3 link fitted and the adapter absent, confirm `PROCESS_CMD_L`
   HIGH=PROCESS and LOW/open=dry. Verify the inverse 3.3 V behavior at D23. Check Seed3-only and
   control-only power states for rail rise and unexpected current, including
   a powered Seed3 while the control board loses power.
3. Test the adapter with a dummy load at codec level first. Verify pin
   orientation, both analog rails, powered default dry, independence
   from the Seed3 link, absence of shorts between throws, and selection
   delay with the same gate stimulus. Measure injection and output
   transients against the actual fixture load.
4. With both audio routes qualified, test each mode in the table. Capture
   the gate, conditioner, D23 and the audible transition. Compare dry
   gain, offset, headroom and pops. With both commands on, measure the
   handoff to an available FX route and keep LED indication tied to
   the route actually heard under #18/#29.

Thresholds, 1 ms pulse preservation, 2 ms available-route response,
partial-power behavior and the final FX indicator still need bench evidence.
