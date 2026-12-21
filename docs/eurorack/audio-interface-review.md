# Analog audio interface review of Mono and Stereo

[Issue #194](https://github.com/tahoma/t3k-diy-euro/issues/194) ·
[Audio skill](../../.agents/skills/eurorack-audio-interfaces/SKILL.md) ·
[Review cases](agent-skills.md#analog-audio-interfaces)

The shared Processing board with either the 8 HP euT3K Mono or the 10 HP euT3Ks
Stereo has a plausible nominal path to 20 Vpp. **Clean swing and fixed dry
performance are unproven.** Three checks should precede a choice of gain trim.

1. **Both builds.** At unity, the output amplifier has 618 mV of trial
   reserve. At the positive edge of the dry gain tolerance it can have just
   **20 mV** before DC offset. Check gain, offset and minimum rail together.
2. **Stereo.** The working design now has the missing LEFT-to-RIGHT normal.
   Its buffer has **230 mV** of trial reserve. It can enter a common-mode
   transition even earlier. Separate normalled distortion from direct input
   distortion and test the attached branch with RIGHT patched too.
3. **Both builds.** The receiver loads the input divider. A 5 kΩ sensitivity
   case gives **−0.367 dB** dry gain before calibration. Opposing trial
   component corners can exceed the 0.2 dB Stereo matching budget. Measure
   actual pin impedances and full scales before setting independent trims.

These are design calculations and model results. No boards or firmware were
changed, fabricated, flashed or powered.

## What was reviewed

A disposable copy of `tahoma/21-prog-stock-fit` at
`448892d784ce1ce36081330cbd2b87b18e1a33a4` **plus uncommitted work**
on 2026-12-20 supplied KiCad 10.0.9 XML exports and refilled DRC reports.
The SHA alone cannot recreate the working files. The table fingerprints the
sorted schematic contents in each board directory and the PCB. The circuit
below and [calculation inputs](../../tools/review_audio_interfaces.py) preserve
the reviewed assumptions independently of a checkout.

| Board      | Schematic set SHA-256                                              | PCB SHA-256                                                        | Opens | Warnings |
| ---------- | ------------------------------------------------------------------ | ------------------------------------------------------------------ | ----: | -------: |
| Processing | `6fe83077a7402f4faa78207b9110f423c2a92418dc7194c15d71ba77732bc0b7` | `f30eca7e8476a5fc90a448cdaf1b9eb681676bfa6be1e0fe6c11bdf7e2383ea2` | 49    | 2        |
| Mono       | `336320248b5524bc201e36dfa368b84e36fe36ca4ff57b651ba1189d322aad3a` | `e618500a19fa531bb8b0808e4c2b61bf437e6ebe6dd0cdba6739863c6e90238f` | 25    | 21       |
| Stereo     | `23f88c34bffe9953be9ecb6f5a55b82404c4f6a9632af6aee8ccc0b820363352` | `082e4c3e3b695fee367f1ffd5ed54d0094b5f677773027e18c37d68b761bf336` | 26    | 32       |

All three returned zero schematic parity issues. The warnings concern library
footprint mismatches, including audio jacks. Opens are board totals. Neither
parity nor the absence of an audio net name in the open list proves an operating
path. Re-export in a disposable copy of the board revision being reviewed.
Compare each XML component value and the net nodes for the physical pins below.

```sh
dest=$(mktemp -d)
for b in processor mono-v1-io stereo-v1-io
do
  d="hardware/eurorack/$b"
  f="$d/t3k-euro-$b"
  (export LC_ALL=C && cat "$d"/*.kicad_sch | shasum -a 256)
  shasum -a 256 "$f.kicad_pcb"
  kicad-cli sch export netlist --format kicadxml -o "$dest/$b.xml" "$f.kicad_sch"
  kicad-cli pcb drc --refill-zones --schematic-parity -o "$dest/$b.rpt" "$f.kicad_pcb"
done
```

## Follow each signal

Use physical J1 contacts. H numbers are Processing J30. Reference audio to
AGND at the device under test and check the return to H20 and jack sleeves.
**Processing TP201 is audio. Both I/O boards use TP201 for PROCESS_CMD_L.**

| Route            | Tip to converter                                                                   | Converter to loaded tip                                            |
| ---------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Mono or Stereo L | I/O J201.T → J1.2 → Processing R201 → U20.2/.1 → R203/R204 → Processing TP201, H16 | H18, Processing TP203 → R205 → U20.6/.7 → R207 → J1.6 → I/O J202.T |
| Stereo R         | Stereo J211.T → R211 → U21.2/.1 → R213/R214 → Stereo TP211 → J1.3 → H17            | H19 → J1.7 → Stereo TP212 → R215 → U21.6/.7 → R217 → J212.T        |

The audio nets at H16–19 are `SEED_AUDIO_IN_L`, `SEED_AUDIO_IN_R`,
`SEED_AUDIO_OUT_L` and `SEED_AUDIO_OUT_R` respectively. Mono grounds
J1.3 and leaves J1.7 open. Check termination transients. Do not assign
an active right channel to Mono.

On Stereo, LEFT also reaches U22.3 through 10 kΩ R221. U22.1 drives
J211.TN through 4.7 kΩ R224. With RIGHT empty its switch connects TN to T.
This changes the [earlier jack review](jack-behavior-review.md#stereo-input-normal-and-mono-termination).
R223/R222 set noninverting gain `1 + 4.7/100 = 1.047`.
Into 100 kΩ R211, `1.047 × 100/(100 + 4.7) = 1` nominally.
Use R211 **once** in the combined inverting gain `−1.047 × R212/(R224 + R211)`.
A RIGHT plug disconnects the buffer output from R211. U22 still follows
LEFT. A stressed U22 then warrants a coupling check even if the selected
RIGHT path stays clean.

The [jack check](../../.agents/skills/eurorack-jack-behavior/SKILL.md)
uses the prior [Qingpu contact map](jack-behavior-review.md#stereo-input-normal-and-mono-termination)
and the current J211 PCB pads. Verify S (1) to AGND, TN (2) to
`RIGHT_NORMAL` and T (3) to `RACK_AUDIO_IN_R` with an unpowered sample
and TS plug. The footprint warning still merits inspection. J201 has no
grounded tip switch in the export. These are expected sources before DSP.

| LEFT  | RIGHT          | Expected H16 / H17 excitation | Continuity or probe check            |
| ----- | -------------- | ----------------------------- | ------------------------------------ |
| Empty | Empty          | Quiet / quiet                 | Check idle pickup on both channels   |
| L     | Empty          | L / L                         | Verify U22.1 and T–TN closure        |
| Empty | R              | Quiet / R                     | Check J201.T noise with no plug      |
| L     | R              | L / R                         | Verify T–TN isolation and both tones |
| L     | Driven zero    | L / quiet                     | No L copied onto H17                 |
| L     | Floating cable | L / undriven                  | No normal, measure pickup on R211    |

Drive LEFT at 400 Hz. Insert a muted RIGHT cable, then drive it at 1 kHz.
Disconnect only the far end, then remove the plug at J211. LEFT should
return to H17 only on that last step. Observe switch overlap, bounce and
settling at both codec inputs. A duplicated output can hide a fault. Keep
independent histories and tails under [ADR 0001](decisions/0001-stereo-ux-contract.md).
Exercise both dry, either dry and both processed. The fixed digital dry path
skips drive, gate, EQ, model, IR and VOL. Check startup and preset fallback
with VOL at zero. Processed gain can intentionally overload DSP. Reducing
GAIN downstream of the ADC cannot undo an analog clip.

## Levels and calibration

[ADR 0002](decisions/0002-electrical-interface-contract.md) sets jack levels.
Use a centered sine measured at the **loaded** input tip, low source impedance,
10 kΩ per output, and the actual supply at each IC. Nominal 10 Vpp is
5 V peak, 3.5355 V RMS, +13.18 dBu. Clean 20 Vpp is 10 V peak, 7.0711 V RMS,
+19.20 dBu. The 6.02 dB difference is a requirement.

- R201/211 give nominal 100 kΩ into virtual earth. A 100 Ω or 1 kΩ source
  loses 0.009 or 0.086 dB at that tip. On Stereo include the R221 branch.
  With the [OPA197 typical input](https://www.ti.com/lit/ds/symlink/opa197.pdf#page=7)
  of 10 TΩ in parallel with 6.4 pF, `100k || (10k + Zin)` is about 99.6 kΩ
  in magnitude at 20 kHz before board and cable parasitics.
- Processing U20 and Stereo U21 are AD823ARZ-R7. Pins 3 and 5 reference
  AGND. In linear operation both pairs see approximately 0 V common mode
  with ±10.95 V trial rails. Recheck at startup and saturation when pins
  2 and 6 can move away from virtual ground. R202/212 are 75 kΩ.
  The inverting input stage demands 7.50 V peak at 20 Vpp and about
  5.10 mA peak into the unloaded divider plus feedback. R203/213 are
  1.30 kΩ, R204/214 are 200 Ω. Before receiver loading, H16/H17 see
  −0.100 V/V with a 173.33 Ω Thévenin source. For AC load Z, multiply by
  `Z/(Z + 173.33 Ω)`. The amplifier sees slightly more current under load.
- R205/215 are 10 kΩ, R206/216 are 100 kΩ. The inverting output gain is
  −10 before the 82 Ω R207/217. At +1% this series part leaves 17.18 Ω
  of the 100 Ω total source impedance budget for everything else. Measure
  open and loaded complex output voltage across the band.

The [Seed3 datasheet, pp. 4–7](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=4)
describes AC-coupled inputs. The ±1.8 V rating and the approximate RMS
description cannot calibrate the ADC. The [TAC5242, pp. 7–9 and 24](https://www.ti.com/lit/ds/symlink/tac5242.pdf#page=7)
gives 5 kΩ typical per input pin with ±20% variation. The impedance at the
**module header** includes the intervening network. The following is a
midband sensitivity study with equal ADC and DAC volts per digital peak,
unity digital dry coefficient and negligible DAC source loss.

| Trial input load | ADC V peak for 20 Vpp in | DAC V peak for 20 Vpp out | Dry gain  | Unity multiplier |
| ---------------- | -----------------------: | ------------------------: | --------: | ---------------: |
| High impedance   | 1.0000                   | 1.0082                    | −0.071 dB | 1.0082           |
| 5 kΩ             | 0.9665                   | 1.0082                    | −0.367 dB | 1.0432           |

With independent ±1% trial ratios and series parts, 4–6 kΩ receivers and
fixed 10 kΩ loads, untrimmed direct gain spans **−0.936 to +0.178 dB**.
The normalled right path spans **−0.943 to +0.186 dB**. Opposite direct
corners can differ by 1.114 dB even before converter mismatch. With a
fixed 5 kΩ the direct spread is still 0.993 dB. Only the 100 kΩ input
and 82 Ω output resistors among R201–207 and R211–217 explicitly name
1% in the XML values. Repeat the sweep with confirmed grades and drift.

At 1 V RMS single-ended full scale on each side (3.3 V codec trial), the
5 kΩ case puts the ADC at −3.31 dBFS and requires −2.94 dBFS at the DAC.
Measure ADC peak volts per unit sample A and loaded DAC peak volts per
unit sample D separately on each channel. Measure loaded input and output
gains at the same planes. Check the sign of both inversions. For unity use
`A/(D × |Gin × Gout|)` as the initial dry coefficient, then verify trim
range, rounding, persistence, drift and clipping. Do not bake in the trial
multiplier.

## What limits clean swing

Use the [power review](power-review.md) trial of ±10.95 V local rails
and reserve 250 mV at either rail, giving ±10.70 V. These are proposals.
At 20 Vpp with centered, calibrated unity dry, before offsets and tolerances:

- **Mono and direct paths.** The output amplifier needs 10.082 V peak
  for 10 V peak at the jack. It draws 1.101 mA peak into load and feedback.
  The 618 mV reserve implies a 10.613 V peak input ceiling at unity. The
  driver can saturate at just 1.070 V peak at its input (−2.42 dBFS in
  the trial). A software clip flag near full scale can miss this.
- **Stereo normal.** U22 needs 10.47 V peak. Its 230 mV reserve gives a
  10.220 V peak source ceiling. U22 inputs follow ±10 V instead of the
  near-ground AD823 summing nodes. At +10.95 V the [OPA197 input pair
  transition](https://www.ti.com/lit/ds/symlink/opa197.pdf#page=24) typically
  falls around +7.95 to +9.45 V. Compare distortion on the normal with
  direct injection at equal R211 levels, including a rising amplitude sweep.
  A nominal 10 Vpp test never reaches that interval.
- **Combined corner.** If +0.5 dB persists at 20 Vpp in,
  `10 × 10^(0.5/20) × (1 + 82.82/10000) = 10.6803 V` peak at the driver.
  That leaves 19.7 mV. This checks compatibility between accepted tolerances,
  without imposing a new output level. The [AD823 Rev E, Table 3](https://www.analog.com/media/en/technical-documentation/data-sheets/ad823.pdf#page=5)
  gives 3.5 mV initial maximum offset at ±15 V. With noise gain 11 that
  alone could contribute 38.5 mV. Using 7 mV and 5 nA temperature limits
  gives `11 × 7 mV + 100 kΩ × 5 nA = 77.5 mV`. At the input amplifier,
  `1.75 × 7 mV + 75 kΩ × 5 nA = 12.625 mV` before division. Include
  noninverting source resistance, clamp imbalance, actual DAC bias,
  ground offsets and drift. The data at ±15 V do not certify these rails.

Run from the review branch. The first command enumerates the resistor
corners and both receiver endpoints. The second uses **total** signed gains
for a calibrated unity run, with unknown converter windows. Expect exit 3
and U22 limiting the known stages. Omit U22 for Mono and for the independent
right tip path. Keep it in the separate Stereo LEFT loading check.

```sh
python3 -B tools/review_audio_interfaces.py
python3 -B .agents/skills/eurorack-audio-interfaces/scripts/headroom.py \
  --wave sine --vpp 20 --node input_amp -0.75 0 -10.7 10.7 \
  --node ADC -0.0966495 0 '?' '?' --node DAC -0.10082 0 '?' '?' \
  --node driver 1.0082 0 -10.7 10.7 --node U22 1.047 0 -10.7 10.7
```

## Band edges, distortion and noise

- At 20 Hz a single first-order high-pass corner at 12 Hz loses about
  1.33 dB relative to 1 kHz, already outside ±1 dB. At 1 Hz the loss is
  0.011 dB. [TAC5242 Table 7-11](https://www.ti.com/lit/ds/symlink/tac5242.pdf#page=28)
  describes both at 48 kHz in target I²S/LJ mode. Verify actual mode,
  sample rate, MD3 and coupling capacitors before attributing any loss.
- C203/213 (20 pF) across 75 kΩ and C204/214 (15 pF) across 100 kΩ
  give two 1.50 µs time constants. Ideal combined loss at 20 kHz relative
  to 1 kHz is 0.303 dB. At that frequency with a trial 2 nF across 10 kΩ,
  20 Vpp at the jack needs 10.084 V peak and 2.763 mA peak at the driver
  including feedback, with 1.267 V/µs slew. U22 needs 1.316 V/µs.
  Verify swing, ringing and distortion under these loads.
- Run `ngspice -b hardware/eurorack/product-io-verification/audio-output.cir`.
  With ngspice 47 the [first-order output model](../../hardware/eurorack/product-io-verification/audio-output.cir)
  gave 19.996 Vpp at 1 kHz and 19.573 Vpp at 20 kHz. Raising its DAC
  stimulus to 1.026 V peak yielded 19.917 Vpp at 20 kHz. It already
  includes the output feedback pole. It omits input, converters, real
  clipping, distortion and cable parasitics beyond the trial load.
- At 10 Vpp unity and 1 kHz, 0.1% THD+N allows about 3.54 mV RMS residual.
  A −70 dB crosstalk ratio allows 1.12 mV RMS on the quiet output.
  Use actual fundamental and driven levels for acceptance. Component
  distortion at other gains, loads and frequencies cannot bound the chain.
  Specify analyzer bandwidth and residual, then compare isolated stage
  spectra with the complete loop. Confirm the compression criterion for
  the separate clean-level test before declaring a pass.
- The −80 dBu idle ceiling is 77.5 µV RMS unweighted from 20 Hz to 20 kHz.
  A flat 16 nV/√Hz AD823 trial (typical at 10 kHz) plus 300 K Johnson
  noise of 10 kΩ in parallel with 100 kΩ, noise gain 11 and output
  loading gives 31.1 µV RMS. That leaves 71.0 µV RMS for independent
  contributors. This subset omits the input, converters, 1/f noise, bias
  currents, other resistors and shared returns. Check spurs separately.

## Fault paths and qualification

1. **Before power.** Verify parts, sleeves, contacts, AGND, returns and pin
   ownership. At ±15 V a linear input stage would demand 11.25 V peak,
   beyond the trial swing. With the summing node approximated at ground,
   15 V through 99 kΩ gives 152 µA. Recompute clamp current with feedback
   and saturation. Inspect both [BAT46W](https://www.vishay.com/docs/86406/bat46w.pdf)
   pairs D201/202 and D211/212 to AGND, divider output, charge steps at
   H16/H17 and recovery. On Stereo check U22.3 injection via R221 (1.52 mA
   with a grounded clamp and 9.9 kΩ), even with RIGHT plugged. A hypothetical
   30 V differential across 4.653 kΩ R224 during contact overlap gives
   6.45 mA and 0.194 W. Check transient ratings and reverse drive.
2. **Plan current limits with [#14](https://github.com/tahoma/t3k-diy-euro/issues/14).**
   Cover both input fault polarities simultaneously, normal insertion,
   rack off, USB only, both sources and missing rails. Record injection,
   rail rise, stored charge and return to service. For output shorts,
   the ±15 V AD823 table's typical 80/60 mA source/sink would put
   0.525/0.295 W into 82 Ω if sustained. Check the actual 0603 part,
   package dissipation, pulse rating and safe test duration before any
   contention test. Safe operating limits still need verification.
3. **Select the fixture and image.** Keep the unchanged pedal build on
   the [isolated compatible fixture](dev-v1-board-interface.md#first-mono-audio-with-the-pedal-firmware).
   [Its bypass](../../t3k_pedal.cpp#L873) sends LEFT × volume to both
   outputs. [Preset LED pins](../../t3k_pedal.h#L69) D24/D26 are outputs
   there but H31/H33 receive bypass and preset presence on Processing.
   Use a pin-compatible independent dry loopback for calibration. Product
   H18/H19 feed drivers without Dev v1 injection shunts. Do not drive
   an active DAC output from an instrument.
4. **Design handoff to [#17](https://github.com/tahoma/t3k-diy-euro/issues/17)
   and [#23](https://github.com/tahoma/t3k-diy-euro/issues/23).** Capture
   DC, continuous and peak levels at the named probes, U20/U21 pins 1
   and 7, U22 pins 3 and 1 and both jack ends. Record firmware, gain
   settings, supply extremes, source and probe impedances, sample rate,
   analyzer residual, bandwidth, temperature and calibration coefficients.
   Sweep from small signal to compression with minimum rails and real
   cables. Check 20 Vpp clean operation separately from nominal THD+N.
5. **Powered evidence belongs to [#105](https://github.com/tahoma/t3k-diy-euro/issues/105).**
   Apply the [fixed dry tests](interfaces.md#input-protection-and-dry-path-quality)
   with both Stereo inputs patched and equal 10 kΩ loads. Require unity
   ±0.5 dB at 1 kHz, ≤0.2 dB mismatch and 20 Hz–20 kHz within ±1 dB of
   1 kHz. Require ≤0.1% THD+N at 1 kHz and 10 Vpp into 10 kΩ. For idle
   terminate each input in 100 Ω and require ≤−80 dBu RMS unweighted
   over 20 Hz–20 kHz. For isolation require ≤−70 dB in each direction. Drive
   one with 10 Vpp at 1 kHz and terminate the other in 100 Ω, then reverse.
   Apply single-channel tests on Mono. Separately exercise the normal,
   control extremes, linked gate, fallback and handoff. Log polarity,
   phase, latency, pops and recovery. No physical pass is claimed.
