# Shared rack audio path

The left AD823ANZ stage is on the [shared processor](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro).
Stereo and the mated Dev reference each carry the right AD823ANZ stage on their I/O PCB.
All mated I/O boards carry the jacks and physical normaling. J2 carries left
rack-level audio and right codec-level audio. Single-board Dev v1 runs the same two stages
locally with independent bench isolation. The previous Dev-only OPA1652
prototype is available in the [earlier review snapshot](https://github.com/tahoma/t3k-diy-euro/blob/562c9de/docs/eurorack/left-audio-path.md).
[Dev left jack preview](figures/dev-v1-left-audio-draft.png) · [Shared left stage preview](figures/processor-left-audio-draft.png) · [Dev right stage preview](figures/dev-v1-right-audio-stage-draft.png)

## Input and output

The left input uses 100 kΩ into an inverting amplifier with 75 kΩ feedback,
BAT46 input limiting and a 1.3 kΩ / 200 Ω codec divider. Its nominal small-signal
gain is −0.1 V/V. The −10 V/V output amplifier feeds the rack output through
82 Ω, making the nominal end-to-end inversion cancel and the unloaded dry
gain approximately unity. Both stages use the protected bipolar rails.
The right channel repeats the circuit with its own gain, protection and driver.
[Headroom calculation and modeled load](product-io-draft.md#audio-headroom-and-loading)

These reference designators and contacts describe the mated schematic.

| Stage       | Left                             | Right                              |
| ----------- | -------------------------------- | ---------------------------------- |
| Rack input  | J2.2 before R201                 | I/O jack before R211               |
| Codec input | TP201 and Seed H16               | I/O TP211 through J2.3 to Seed H17 |
| Codec out   | H18 and TP203 directly to driver | Seed H19 through J2.7 to I/O TP212 |
| Rack output | After R207, then J2.6            | After R217 on I/O                  |

Mono shorts the unused right codec input to AGND through J2.3 and leaves
J2.7 open. The Seed3 input is AC-coupled. Verify termination and absence of
transients on the assembled board.
[Seed3 datasheet, p. 4](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=4)
Stereo LEFT/MONO normaling remains a #17 task. Check input impedance with the
right normalled: directly paralleling the two 100 kΩ stages would give only
50 kΩ at the left jack. Qualify right-only, both patched and neither patched.

## Optional Dev v1 analog bypass

Standalone Dev v1 uses JP6 for the Seed command and JP7 for the independent analog
switch command. The optional DG419 fixture connects its wet, selected and dry signals
to TP203, TP202 and TP201. Open the normally closed Dev v1 copper link JP201
to isolate H18 from the driver during the comparison. Restore it after testing.
Disconnect all power before altering the bridge or fixture leads. For standalone
Dev v1 dry tests, remove the Seed or open JP201. The product processor connects
H18 directly to the left output stage.
[Analog fixture](dev-v1-bypass-controls.md#adapter-connections)

## First bench pass

1. With the Seed removed, probe the two bipolar rails and check the stage input and output at
   their test points. On a mated assembly, verify the connector pinout first.
2. Open the Dev shunts for jack continuity and isolated stage checks. Close them for assembled
   measurements. [Bench audio and ID guide](dev-v1-audio-and-id.md#audio-links)
3. Measure no-signal offset, nominal 10 Vpp, clean 20 Vpp, 10 kΩ and cable
   loads, audio bandwidth, noise, THD+N, crosstalk and fixed dry gain.
   Exercise ±15 V input faults with rack and USB power in each allowed state.
4. Check actual rail drop, test access and right-channel termination. Record the standalone
   Dev v1 measurements in #109. Check connector seating and record #17 results before
   qualifying the routed product carrier in #39.
