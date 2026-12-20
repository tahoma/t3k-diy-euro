# Mono and Stereo jack behavior review

[Issue #183](https://github.com/tahoma/t3k-diy-euro/issues/183) ·
[Repeatable cases](agent-skills.md#jack-behavior) ·
[Jack behavior skill](../../.agents/skills/eurorack-jack-behavior/SKILL.md)

Reviewed the 8 HP euT3K Mono and 10 HP euT3Ks Stereo I/O boards with their
shared Processing board at [`a1d59eb`](https://github.com/tahoma/t3k-diy-euro/tree/a1d59ebbfcaba6d886381928922c16caa9af7ba7).
The review covers all 10 Mono and 13 Stereo patch jacks. It compares native
connections and the inherited pedal code with [routing](decisions/0001-stereo-ux-contract.md),
[electrical targets](decisions/0002-electrical-interface-contract.md) and
[SEL ownership](decisions/0008-61-preset-push-encoder.md). All voltages and
timings below are predictions or acceptance targets. No hardware was exercised.

| Finding                                          | First place to check                                                   | Follow-up                                                                                                                                          |
| ------------------------------------------------ | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| Stereo LEFT alone cannot feed both channels      | J211.TN has no net                                                     | [#17](https://github.com/tahoma/t3k-diy-euro/issues/17) needs a normal that preserves loading                                                      |
| Both boards select the pot or patch mechanically | A driven zero still produces a nonzero ADC voltage                     | [#24](https://github.com/tahoma/t3k-diy-euro/issues/24) needs calibrated endpoints                                                                 |
| SEL.CV insertion is observable separately        | A probe can suppress the detector, and its flag can precede settled A6 | [#15](https://github.com/tahoma/t3k-diy-euro/issues/15) and [#28](https://github.com/tahoma/t3k-diy-euro/issues/28) need simultaneous traces       |
| All three gates select a held command            | A 1 ms input can be shorter at the receiver                            | [#18](https://github.com/tahoma/t3k-diy-euro/issues/18) and [#29](https://github.com/tahoma/t3k-diy-euro/issues/29) need both edges during loading |

Use **physical** J1/J2/J3 pads below. H numbers are J30 on Processing.
[Logical allocations](dev-v1-board-interface.md#draft-numbered-pinout) use
different connector names. Start with the [Qingpu drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf)
and [trial footprint](../../hardware/eurorack/dev-v1/T3K_Dev_Controls.pretty/Jack_Qingpu_WQP518MA_Normalled.kicad_mod).
Check the drawing's top view against 3 = T, 2 = TN and 1 = S. On an
unpowered sample verify T–TN continuity empty, isolation with a fully
inserted TS plug, tip to T and sleeve to S. Check break order, bounce and
momentary shorts separately. Audio and CV sleeves use AGND, gate sleeves DGND.

## Stereo input normal and Mono termination

**Shortest failure.** From empty, drive just LEFT with a tone. Expect the
tone at both codec inputs. The path reaches J201.T, J1.2, R201 and Processing
TP201/H16. [J211](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-audio-right.kicad_sch)
exposes only T and S. Its [PCB](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pcb)
has an unassigned TN pad. No LEFT signal reaches R211, Stereo TP211, J1.3
and H17. This is the [known #17 gap](left-audio-path.md#input-and-output).
Simply wiring TN to the left tip would put two 100 kΩ loads in parallel,
about 50 kΩ against the 100 kΩ nominal target.

| LEFT  | RIGHT | Required inputs L, R | Draft inputs L, R  |
| ----- | ----- | -------------------- | ------------------ |
| Empty | Empty | quiet, quiet         | undriven, undriven |
| X     | Empty | X, X                 | X, undriven        |
| Empty | Y     | quiet, Y             | undriven, Y        |
| X     | Y     | X, Y                 | X, Y               |

Use distinct X and Y tones. Observe **Processing** TP201 and **I/O** TP211
together before DSP. I/O TP201 is a bypass probe. With X held, insert a
driven-zero RIGHT plug, apply Y, disconnect only its far end, then remove it.
Only removal should restore X on the right. An open lead still breaks a
working normal. The 100 kΩ paths to powered summing nodes predict no driven
signal on an open input. Measure pickup, noise, crosstalk and insertion
transients. Removing a source need not erase a processing tail.

On Mono, repeat empty → zero → X → open lead → empty at IN. J1.3 grounds
the unused right input and J1.7 is open. Check OUT from H18/TP203 through
R207 and J1.6 to J202. Stereo adds H19 through J1.7, TP212 and R217 to J212.
Both drivers use 82 Ω series resistors. Measure total source impedance
(≤100 Ω) and fixed dry gain into 10 kΩ with VOL at zero. Unplugging one
output must leave the other independent. Use opposite bypass commands on
Stereo to expose copied outputs.

## Six shared parameter controls

Both I/O boards use the same [normal and divider](interboard-cv-review.md#six-ordinary-cv-links).
RV701–706 feed U700–702 buffers, then 2.2 kΩ to TN. T feeds 86.6 kΩ in
series and 20 kΩ to AGND. The Processor PhotoMOS contacts isolate the
receiver on invalid power. The jack decides which source reaches it.

| Control | Jack | Raw / attenuated TP | Mate  | ADC      | Required at driven 0 V |
| ------- | ---- | ------------------- | ----- | -------- | ---------------------- |
| GAIN    | J701 | 701 / 702           | J1.9  | H22 / A0 | Minimum drive          |
| THLD    | J702 | 703 / 704           | J1.16 | H27 / A5 | Gate off               |
| VOL     | J703 | 705 / 706           | J1.10 | H23 / A1 | Processed mute         |
| LOW     | J704 | 707 / 708           | J1.12 | H24 / A2 | Flat                   |
| MID     | J705 | 709 / 710           | J1.13 | H25 / A3 | Flat                   |
| HIGH    | J706 | 711 / 712           | J1.14 | H26 / A4 | Flat                   |

Run each row on both widths. The first three controls span 0–5 V and EQ
spans −5 to +5 V. Example with nominal 2 V and 3 V pot **buffer** settings,
stiff patch sources, powered receivers and negligible ADC loading, in volts.

| Step               | Source        |     T | Attenuated | Unipolar ADC | EQ ADC |
| ------------------ | ------------- | ----: | ---------: | -----------: | -----: |
| Empty              | Pot at 2      | 1.960 |      0.404 |        1.142 |  1.910 |
| Drive zero         | Patch         |     0 |      0.147 |        0.193 |  1.430 |
| Turn pot to 3      | Patch         |     0 |      0.147 |        0.193 |  1.430 |
| Drive +1           | Patch         |     1 |      0.278 |        0.677 |  1.675 |
| Disconnect far end | Receiver bias | 0.169 |      0.169 |        0.275 |  1.472 |
| Remove plug        | Pot at 3      | 2.939 |      0.533 |        1.615 |  2.150 |

To reproduce, solve the attenuated node with 20 and 47 kΩ to ground,
193.1 kΩ to 2.5 V and 86.6 kΩ to the source (add 2.2 kΩ for the pot,
omit the source leg for an open lead). With resistances in kΩ, let
`P = (93.1 × Vatt + 100 × 2.5) / 193.1`. The ideal ADC input is
`P + (Rf / 10) × (P − Vbias)`. Use Rf = 66.5 and Vbias = 2.5 × 16.9/27.4
for GAIN/THLD/VOL, or 28.7 and 2.5 × 13.7/25.5 for EQ. A driven +169 mV
can look like an open cable. Neither measurement says the pot owns the input.

**Shortest firmware mismatch.** Drive VOL.CV to 0 V. T is correct, yet
[raw pedal scaling](../../t3k_pedal.cpp#L1095) at 3.3 V full scale gives
about 5.8% volume. The same ratio misses THLD's 2% off band. EQ reads
43.3% instead of its 50% midpoint. Verify calibrated endpoints for both
sources, pot direction, clamping and smooth return to the current pot
without pickup. Log the applied parameter through preset work. Require 95%
of a step within 10 ms for GAIN/VOL and 20 ms for EQ/THLD, including off.
Check the shared value on both processing channels and leave dry gain fixed.

## SEL.CV ownership and late loads

On both widths [J1101](../../hardware/eurorack/common-io/sel-cv-io.kicad_sch)
sends T through R1107 (2.2 MΩ) and U1102 to J1.17. Processing U1103 and
the 1.5 kΩ / 10 kΩ load feed H28/A6. TN drives [a separate detector](../../hardware/eurorack/common-io/sel-cv-presence.kicad_sch)
through U1104 and U1105 to J2.10. With valid rails,
[Processing U1106](../../hardware/eurorack/processor/t3k-euro-processor-selector-receiver.kicad_sch)
gives H33/D26 = panel flag AND NOT `CV_RX_RELAY_N`
([TI tables 4-1 and 7-1](https://www.ti.com/lit/ds/symlink/sn74lvc1g98.pdf#page=10)).
That qualifies the relay **command**. Measure actual switch closure, shunt
release and ADC settling. Rail loss can drop D26 with the plug still in.

With nominal references, relay closed and shunt released,
`A6 ≈ (0.1873 + 0.5 × Vtip) × 10/11.5` in volts. For illustration take
the local detector supply Q as 4.7 V. With T and TN joined, the 1.8 MΩ
pull-up to Q and 2.2 MΩ to 1.8 V set both to 3.395 V, below the
`100/122 × Q` trip point. Insert a plug and TN rises toward Q.

| Plug state   | A6 estimate | D26  | Required result            |
| ------------ | ----------: | ---- | -------------------------- |
| Empty        |     1.639 V | LOW  | Manual, ignore A6          |
| Driven 0 V   |     0.163 V | HIGH | Request display 1          |
| Driven 2 V   |     1.032 V | HIGH | Request 25                 |
| Far end open |     0.945 V | HIGH | CV still owns selection    |
| Driven 5 V   |     2.337 V | HIGH | Request 61                 |
| Removed      |     1.639 V | LOW  | Cancel unpublished CV work |

An open lead tends toward 1.8 V, like a driven 1.8 V source. No fixed
floating slot is guaranteed. A driven 3.395 V can also mimic the empty
jack at A6. Only qualified presence distinguishes manual ownership.

**Probe-induced failure.** Consider a 0 V patch with a 10 MΩ probe at
U1104 pin 3. The 1.8 MΩ pull-up and 1 MΩ series resistor give
`10/(10+2.8) × Q = 0.781 Q`, below the 0.820 Q threshold. The detector
can falsely report removal. Compare J2.10 before and after probing. Use
[high-impedance metrology](protected-cv-prototypes.md#bench-verification)
with at least 1 GΩ at the detector where practical and record leakage.
Capture J2.10, relay command, D26, A6 and qualified
requests together during insertion, bounce and both power sequences.
Sweep all 61 centers `(display − 1)/12 V` in both directions from 1 kΩ.
Verify the 4 µA settled jack-current limit and [address margin](preset-capacity-and-selection.md#address-margin).

Exercise [manual and CV handover](decisions/0008-61-preset-push-encoder.md#accepted-cv-ownership-startup-and-removal)
with distinct saved, active and pending display numbers. Trace SW31 through
J2.7/8/9 to D3/D4/D5. Log request, display, publication to both channels
and persistent identity separately.

1. Start saved and active at 9 with manual 10 loading. Patch settled 0 V.
   Request 1 and reject a late 10. Ignore turns and pushes throughout CV
   ownership. Publish 1, then 25 at 2 V. Saved identity stays 9.
2. With 25 active, drive 5 V and unplug before 61 publishes. Finish 61
   late. Keep or resume 25 and start browsing there. No late publication,
   queued gesture or recall of 9 is allowed. A fresh same-active push
   remembers 25 without a reload.
3. Boot patched with saved 9 and no active preset. Hold a push across
   removal before publication. Stay dry, seed 9 (1 if no saved identity),
   reject late completion and wait for a fresh push. Repeat with an empty
   catalog slot. Preserve its address and show failure. A failed request
   with an active preset keeps the last working preset.

## Bypass gates and FX

The left path is common. Stereo adds the right path. SW1/SW2 select up
(PROCESS) or down (BYPASS) through the local debounce network and R21/R51
to J21/J27 TN. T drives the U3/U5 comparator and Q1/Q3 inversion. Observe
both sides of the [different receiver placements](product-io-draft.md#bypass-thresholds-and-timing).

| Side  | I/O command probe | Sink and mate              | Seed input | Active-high FX         |
| ----- | ----------------- | -------------------------- | ---------- | ---------------------- |
| Left  | TP201             | J2.12 then Processing Q701 | H30/D23    | D28 via J2.14 to D1200 |
| Right | TP251             | I/O Q702 then J2.13        | H31/D24    | D27 via J3.1 to D1210  |

Run independently on each channel. Hold the other Stereo side in the
opposite mode and check that it does not follow. The command probe is
HIGH for PROCESS, which pulls the Seed input LOW. The reverse requests dry.

| Step                         | Command probe | Seed input | Required route and FX             |
| ---------------------------- | ------------- | ---------- | --------------------------------- |
| Empty, toggle down           | LOW           | HIGH       | Dry, off                          |
| Patch 0 V before ready       | HIGH          | LOW        | Dry, off until ready              |
| Engine becomes ready         | HIGH          | LOW        | Process, lit even in silence      |
| Move toggle up, drive +5 V   | LOW           | HIGH       | Dry, off                          |
| Disconnect far end only      | HIGH          | LOW        | Biased LOW gate, process if ready |
| Drive +5 V again             | LOW           | HIGH       | Dry, off                          |
| Remove plug, toggle still up | HIGH          | LOW        | Process if ready, lit             |

At an open far end R24/R54 (22 kΩ) pull the sense node toward DGND.
Check release after HIGH, including cable capacitance and pickup. While
patched, move the toggle against each gate level and verify no change.
Repeat with HIGH present at boot, both slow crossing directions and
alternating 1 ms HIGH and LOW intervals during preset loading. At ≤1 V
request PROCESS, at ≥3 V request BYPASS within the supported range. In
the hysteresis band retain the last qualified level, initially LOW. Follow
the live level through temporary dry fallback. A pulse ends on release.
Capture both transitions and measure audible onset within 2 ms of each
available route, including return to processing when available and still
requested. Log FX against the actual route separately.

The [corner model](../../hardware/eurorack/product-io-verification/bypass-corners.py)
gives 1.429–2.940 V rising and 1.085–2.479 V falling, with minimum paired
hysteresis 0.332 V. For settled 1 V ↔ 3 V steps, compute high width at
each corner as `1 ms + fall delay − rise delay` and low width with the
two delays reversed. The minima are **926 µs high and 930 µs low**,
rounded, from RC delay alone. A 1 kHz level poll can miss either.
Sweep phase at the jack and measure edge times all the way to firmware.
Recheck the model bounds for the fitted LM2903DR and D22/D52 variants,
including leakage, pickup on an open lead and startup in the mid-band.

## What the current checks establish

- The [pedal callback](../../t3k_pedal.cpp#L844) copies left to both outputs
  and scales dry by VOL. Listening alone can hide the missing normal.
  [Pedal control code](../../t3k_pedal.cpp#L1089) debounces D23 and toggles
  a latch on an edge. Start processing, apply HIGH and then LOW. Both
  transitions must change the route, but only one can toggle the latch.
  The status LED can blink on clips. The pedal
  scans A0–A5 and [drives D24, D26 and D27](../../t3k_pedal.h#L66) as LEDs.
  Keep the [stock bring-up isolation](dev-v1-bringup.md). These are
  inherited behaviors. No product firmware handover was run.
- J3.2–9 are open on both product I/O boards. Processing connects them
  directly to H1/8/9/10/11/14/36/37 with no explicit pull-downs in these
  nets. Verify the [reserved LOW defaults](decisions/0005-seed3-resource-allocation.md#preset-detection-and-future-midi-source-presence-provision)
  through reset and partial power in #20/#34. V1 uses none of those flags
  for pot or toggle selection.
- Export the three [product projects](product-io-draft.md) with the shared
  sheets in place. Compare the listed contacts with native PCB pads including
  unassigned pads. KiCad 10.0.9 gave 167/217/196 components across 18/23/15
  sheets for Mono/Stereo/Processing respectively.
  Configured DRC with schematic parity found zero violations, unrouted
  items or parity differences. ERC reported 8/8/2 `same_local_global_label`
  warnings. All-severity DRC exposed 37/40/4 library footprint mismatch
  warnings. The [mating check](../../tools/check_dev_v2_mating.py) matched
  all 50 positions per pair. These checks cannot infer a missing normal.
- Re-run `python3 -B hardware/eurorack/product-io-verification/bypass-corners.py`
  for the trip and delay ranges. Widths above pair the two delays inside
  the same iteration, before the script takes separate extrema. Physical
  continuity, patch transients, loading, rail sequencing and the ±15 V
  input survival tests remain with the [hardware qualification issues](roadmap.md).

To repeat the exports and configured checks from the repository root,
keep one report per board. Inspect the ERC warnings separately.

```sh
out=$(mktemp -d)
for board in mono-v1-io stereo-v1-io processor
do
    p="hardware/eurorack/$board/t3k-euro-$board"
    kicad-cli sch export netlist --format kicadxml -o "$out/$board.xml" "$p.kicad_sch"
    kicad-cli sch erc --severity-error --severity-warning -o "$out/$board.erc" "$p.kicad_sch"
    kicad-cli pcb drc --schematic-parity --severity-error --severity-warning \
        -o "$out/$board.drc" "$p.kicad_pcb"
done
printf 'Review the reports in %s\n' "$out"
```
