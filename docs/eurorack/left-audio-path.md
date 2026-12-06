# Shared rack audio path

The left AD823 stage is on the [shared processor](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro).
Stereo and the mated Dev fixture each carry the right AD823 stage on their I/O PCB.
Use the [product package review](product-io-draft.md#package-review) for the captured order codes.
All mated I/O boards carry the jacks and physical normaling. The upper physical
J1 mate carries left rack-level audio and right codec-level audio. Single-board
Dev v1 runs the same two stages locally with independent bench isolation. The previous Dev-only OPA1652
prototype is available in the [earlier review snapshot](https://github.com/tahoma/t3k-diy-euro/blob/562c9de/docs/eurorack/left-audio-path.md).
[Dev v1 audio and probes](dev-v1-audio-and-id.md) ·
[Shared left stage schematic](../../hardware/eurorack/processor/t3k-euro-processor-audio-left.kicad_sch)

## Input and output

The left input uses 100 kΩ into an inverting amplifier with 75 kΩ feedback,
BAT46 input limiting and a 1.3 kΩ / 200 Ω codec divider. Its nominal small-signal
gain is −0.1 V/V. The −10 V/V output amplifier feeds the rack output through
82 Ω, making the nominal end-to-end inversion cancel and the unloaded dry
gain approximately unity. Both stages use the protected bipolar rails.
The right channel repeats the circuit with its own gain, protection and driver.
[Headroom calculation and modeled load](product-io-draft.md#audio-headroom-and-loading)

These contacts use the physical J1 numbering in the native mated layouts.

| Stage       | Left                             | Right                              |
| ----------- | -------------------------------- | ---------------------------------- |
| Rack input  | J1.2 before R201                 | I/O jack before R211               |
| Codec input | TP201 and Seed H16               | I/O TP211 through J1.3 to Seed H17 |
| Codec out   | H18 and TP203 directly to driver | Seed H19 through J1.7 to I/O TP212 |
| Rack output | After R207, then J1.6            | After R217 on I/O                  |

Mono shorts the unused right codec input to AGND through J1.3 and leaves
J1.7 open. The Seed3 input is AC-coupled. Verify termination and absence of
transients on the assembled board.
[Seed3 datasheet, p. 4](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=4)
Stereo LEFT/MONO normaling remains a #17 task. Check input impedance with the
right normalled: directly paralleling the two 100 kΩ stages would give only
50 kΩ at the left jack. Qualify right-only, both patched and neither patched.

## Dev v1 codec output isolation

Use JP6 to enable the left Seed3 gate command. TP203, TP202 and TP201
expose codec output, driver input and conditioned codec input. With all
supplies off, fit JP201 to connect the left codec output to its driver.
Open it before isolated driver injection at TP202. The product processor
connects H18 directly to its output stage.
[Gate and bypass checks](dev-v1-bypass-controls.md#bench-verification)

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
