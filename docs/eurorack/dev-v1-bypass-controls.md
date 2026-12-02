# Dev v1 optional gate-controlled bypass

Use two independent command links after resolving the gate or toggle. JP6
drives the Seed3 bypass receiver. JP7 drives the optional analog selector on
[single-board Dev v1](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro).
The analog experiment uses the left audio path and is unpopulated by default.
The earlier [mated Dev schematic](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-io.kicad_pro)
retains its original plug-in fixture as a design reference.

Open **Left bypass command** or **Right bypass command** in the standalone
Dev v1 project. The [mated Dev reference](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-io.kicad_pro)
retains the corresponding earlier bench sheets.

- [Dev v1 left bypass command](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-bypass-left.kicad_sch) · [Earlier mated preview](figures/dev-v1-bypass-controls-draft.png)
- [Onboard analog switch](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-analog-bypass.kicad_sch) · [Schematic preview](figures/dev-v1-analog-bypass-draft.png)
- [Earlier plug-in adapter project](../../hardware/eurorack/dev-v1-io/optional-bypass-adapter/t3k-euro-dev-v1-bypass-adapter.kicad_pro) · [Schematic preview](figures/dev-v1-bypass-adapter-draft.png)
- [Plug-in adapter schematic](../../hardware/eurorack/dev-v1-io/optional-bypass-adapter/t3k-euro-dev-v1-bypass-adapter.kicad_sch)
- [Shared processor project](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro), **Bypass receivers** · [Receiver preview](figures/processor-left-bypass-draft.png)

## One command, two links

The normally closed jack contact selects the debounced maintained toggle
with no plug. Inserting a plug gives the gate tip priority, even when the
gate is low. The gate has its own divider, negative clamp and hysteresis.
The toggle-only RC leaves short external gate pulses on the fast path.
On standalone Dev v1, JP202 connects the onboard CTRL_5V supply to the
left bypass conditioner. Start with it open. Use the local supply and ground posts for checking the rail.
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

JP7 independently sends the PROCESS command to the onboard DG419LDJ+
(U610). With valid analog supplies, LOW or an open JP7 selects the conditioned
dry input and HIGH selects the codec output. JP610 and JP611 isolate the codec
and dry inputs. Leave them open until the optional circuit has been populated
and checked. J23 provides PROCESS and DGND probe access.
[DG419L datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/DG417L-DG419L.pdf)

| Comparison                 | JP6 Seed command  | JP7 switch command | JP610 codec input | JP611 dry input | JP201 left driver     |
| -------------------------- | ----------------- | ------------------ | ----------------- | --------------- | --------------------- |
| Seed3 only                 | 1–2, follow       | Open               | Open              | Open            | 1–2, codec            |
| Analog only                | 2–3, force FX     | Closed             | Closed            | Closed          | 2–3, selector output  |
| Both commands              | 1–2, follow       | Closed             | Closed            | Closed          | 2–3, selector output  |
| Standalone analog dry      | Open              | Open               | Open              | Closed          | 2–3, selector output  |
| Output driver isolation    | As needed         | Open               | Open              | Open            | Open                  |

Use one shunt on JP201 and change configuration with all sources removed.
TP203 probes the codec output, TP202 the driver input and TP201 the conditioned
dry signal. The stock pedal firmware treats D23 as a momentary footswitch.

## Right Seed3 command

The right conditioner drives the open-drain Q702 receiver. Its drain circuit
connects to H31/D24 locally on Dev v1, or through J1.15 in the mated design, with
the 10 kΩ pull-up at the Seed. On standalone Dev v1, JP252 enables the
right bypass conditioner from the onboard CTRL_5V supply. Start with it open.
JP11 pins 1–2 follow the
conditioned right command. Pins 2–3 force PROCESS. With JP11 open, the
processor pull-up requests dry when firmware uses the right input. Keep
JP11 open with the stock pedal firmware, which uses D24 for an LED.
TP251/252 expose PROCESS_H and BYPASS_H, TP253 GATE_REF, TP254 local
+5 V and TP255 DGND. The analog experiment uses the left path.
[Dev v1 right bypass schematic](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-bypass-right.kicad_sch) ·
[Earlier gate and toggle preview](figures/dev-v1-right-bypass-draft.png) ·
[Earlier right open-drain output preview](figures/dev-v1-right-bypass-output-draft.png)

## Optional selector checkout

Populate U610, C610/C611 and R610/R611 only for the experiment. With JP201,
JP610 and JP611 open, verify both protected analog rails and the U610 command.
Then compare TP201 and TP203 levels before connecting the switch inputs. With
JP201 open, TP202 can exercise the isolated output driver. Qualify the switch
output, source loading, click and break-before-make timing in #109 before using
JP201 on 2–3. Restore JP201 to 1–2 for regular codec tests.

## Calculated thresholds

Both standalone Dev v1 channels use LM2903P PDIP-8. Dev v2, Mono and
Stereo carry the matching LM2903DR SOIC-8 circuit. R26/R56 are 4.02 kΩ ±1%.
The unused comparator half has 4.7 kΩ in series with its grounded input,
at R33/R69 on standalone Dev v1 or R33/R63 on Dev v2. The bench links select
the source of the same circuit's power and expose its signals for probing.

The common corner check predicts 1.43–2.94 V rising, 1.09–2.48 V falling,
and at least 0.33 V hysteresis. Check actual 5 V rail limits, jack overlap,
and high/low pulse timing on the assembled fixture.
[Product circuit and timing](product-io-draft.md#bypass-thresholds-and-timing) ·
[TI comparator datasheet](https://www.ti.com/lit/ds/symlink/lm2903.pdf)

## Bench verification

1. With JP6, JP7, JP610 and JP611 open, check the conditioned
   waveform for rising and falling thresholds between 1 V and 3 V.
   Exercise slow edges, 1 ms highs and lows, insertion and removal,
   the floating patched tip, and toggle bounce. Measure the gate input
   node, comparator output and the supply during the ±15 V tests.
2. With JP6 fitted and the analog links open, confirm `PROCESS_CMD_L`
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
