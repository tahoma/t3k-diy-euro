# Electrical and logical interfaces

The accepted product inventory is in [requirements](requirements.md). This document separates accepted
electrical/behavior targets and ADR reservations, verified pedal assignments, and the **frozen v1
Seed3 resource allocation** below. `TBD` marks downstream choices such as component values,
connector contact numbers and firmware implementation. Hardware checks remain in #80 and #81.

The [v1 inter-board draft](dev-v1-board-interface.md) assigns PCB ownership, numbered contact
candidates and trial connector spacing for the shared processor and three I/O boards.

## Panel names and parameter order

The Eurorack panel labels are **GAIN, THRSH, VOL** and **LOW, MID, HIGH**, in the pedal's order.
Matching CV legends append `.CV`. `THRSH` controls the noise-gate threshold. The following panel
labels preserve the inherited firmware names, net names, and ADC scan order:

| UI order | Panel label | Existing firmware / ADC net alias                 | ADC index | Daisy GPIO / ADC alias |
| ---      | ---         | ---                                               | ---       | ---                    |
| 1        | GAIN        | `INPUT_GAIN` / `CONTROL_INPUT_GAIN_ADC`           | 0         | D15 / A0               |
| 2        | THRSH       | `NOISE_GATE_THRESHOLD` / `CONTROL_NOISE_GATE_ADC` | 5         | D20 / A5               |
| 3        | VOL         | `OUTPUT_VOLUME` / `CONTROL_OUTPUT_ADC`            | 1         | D16 / A1               |
| 4        | LOW         | `BASS` / `CONTROL_BASS_ADC`                       | 2         | D17 / A2               |
| 5        | MID         | `MID` / `CONTROL_MID_ADC`                         | 3         | D18 / A3               |
| 6        | HIGH        | `TREBLE` / `CONTROL_TREBLE_ADC`                   | 4         | D19 / A4               |

On both active variants, the `PRESET` display and the USB-C port marked `PROG` sit side by side
above a centered selector row. Mono has SEL alone in that row and SEL.CV in the bottom jack bank. Stereo centers
SEL.CV and SEL as a pair. The panel legends refer to the preset encoder and CV interface
documented below. Mono uses three pot rows with GAIN/THRSH/VOL down the left and LOW/MID/HIGH down
the right. Stereo puts GAIN/THRSH/VOL above LOW/MID/HIGH.

The shared lower rows place bypass and FX nearest the knobs, with switch/gate centers at
`y = 82.85`. Mono labels the pair `BYP` and puts FX to its right at `(24.68, 82.85)`.
Stereo places `BYP.L` and `BYP.R` beneath their respective pairs and centers the indicators above
them at `(10.15, 73.75)` and `(30.15, 73.75)`. Octagonal outlines identify the gate jacks.
The next rows hold parameter CV at `y = 94.10` and EQ CV at `y = 104.85`.
The audio row is at `y = 115.60`. Mono has `IN` at `(5.5, 115.60)`, `SEL.CV` at
`(15.09, 115.60)`, and `OUT` at `(24.68, 115.60)`. Stereo has `IN.L`, `IN.R`, `OUT.L`,
and `OUT.R` in that row.
The [working panel study](front-panel-sketch.md) owns the geometry. #20 verifies the component
fit, USB cable path, processing-board stack, and access with a patched prototype.

## Accepted electrical design targets

The user selected the following targets in
[ADR 0002](decisions/0002-electrical-interface-contract.md). They guide the carrier design;
they are not measurements or claims that the pedal, reference DevKit, or a prototype meets them.

| Interface                 | Accepted target                                                                                                                                                                     | Remaining engineering / owner                                                                                                                                    |
| ---                       | ---                                                                                                                                                                                 | ---                                                                                                                                                              |
| LOW, MID and HIGH CV      | -5 to +5 V, with 0 V flat; retain the musical mappings below.                                                                                                                       | #15/#24 allocate conditioning, calibration accuracy, source-impedance error and ADC margins.                                                                     |
| INPUT, GATE and OUTPUT CV | 0 to +5 V; retain the musical mappings below.                                                                                                                                       | #15/#24 implement calibrated replacement and response targets.                                                                                                   |
| PRESET CV                 | 0 to +5 V; 61 fixed note-centered addresses under ADR 0008, clamped at slots 1/61.                                                                                                  | #7/#28 specify remaining hysteresis/dwell/error budget; #15/#24 qualify conditioning and insertion detection; #4/#27/#28 measure sequencing.                     |
| Audio L/R                 | 10 Vpp nominal; clean 20 Vpp input/output target. Nominal 100 kohm input impedance, total output impedance <=100 ohm, rated load >=10 kohm.                                         | #17 verifies converter full scales, complete analog transfer and dry-path quality; #14 fixes the qualified rail window.                                          |
| Fixed dry path            | Parameter-independent matching input/output transfer; 0 dB +/-0.5 dB dry gain at 1 kHz.                                                                                             | #17 implements and measures the quality table below; fixed calibration is separate from user gain controls.                                                      |
| Bypass gates              | LOW <=1 V, HIGH >=3 V; explicit hysteresis, floating patched cable LOW. Capture high and low intervals >=1 ms; audible response onset <=2 ms when the requested route is available. | #18 derives trip points/tolerances; #29 verifies pulse capture/live command resolution during loading and ready-engine route timing; #27 measures dry occupancy. |
| Input fault envelope      | All audio/CV/bypass-gate inputs tolerate sustained -15 to +15 V, powered, unpowered and partially powered.                                                                          | #15/#17/#18 verify protection, component pin/rail limits, injection/leakage, recovery and no unintended back-powering.                                           |
| Rack power                | Rack +12 V, ground and -12 V; generate digital power locally. No rack +5 V requirement.                                                                                             | #14/#21 specify connector, qualified rail window, local supply voltage, regulation, current/inrush/heat, protection and USB coexistence.                         |

These are accepted design and test requirements from
[#6](https://github.com/tahoma/t3k-diy-euro/issues/6), with component-dependent allocations owned
by the issues above and the downstream table in ADR 0002. Pin/resource allocation remains
[#5](https://github.com/tahoma/t3k-diy-euro/issues/5); no target assigns a pin or selects the override circuit.
Characterize CV source dependence at least at 0 ohm, 100 ohm and 1 kohm. For the accepted 61-slot preset
capacity, #7 records an error/noise budget supported by reference/component estimates; #15/#24
then verify/refine those allocations in the circuit and firmware. This does not require delaying
the initial catalog contract until prototype hardware exists.

## Logical signal names and units

Use these names consistently in the new schematic, firmware interface and verification fixtures.
They identify logical interfaces, not Seed pins or an adopted conditioning topology. Jack voltages
are relative to module signal ground; conditioned ADC voltage/polarity, GPIO polarity, reference
levels and calibration remain #5/#15/#18 allocations, with #17 owning audio calibration.

| Logical interface                    | Boundary and units                                             | Contract                                                                                                                                                          |
| ---                                  | ---                                                            | ---                                                                                                                                                               |
| `CV_INPUT_GAIN`, `CV_OUTPUT`         | Jack input, V DC                                               | 0 to +5 V nominal; applied amplitude gain is dimensionless.                                                                                                       |
| `CV_BASS`, `CV_MID`, `CV_TREBLE`     | Jack input, V DC                                               | -5 to +5 V nominal; applied EQ setting is dB, with 0 V flat.                                                                                                      |
| `CV_NOISE_GATE`                      | Jack input, V DC                                               | 0 to +5 V nominal; selects detector threshold in the power/dB convention below. This is distinct from bypass gate logic.                                          |
| `CV_PRESET`                          | Jack input, V DC                                               | 0 to +5 V nominal; fixed logical ID 0–60 at centers `V=id/12`, displayed as presets 1–61.                                                                         |
| `AUDIO_IN_L`, `AUDIO_IN_R`           | LEFT/MONO and RIGHT jack inputs, instantaneous V; level in Vpp | AC-coupled audio, 10 Vpp nominal and clean 20 Vpp target; source normaling is defined below.                                                                      |
| `AUDIO_OUT_L`, `AUDIO_OUT_R`         | Corresponding jack outputs, instantaneous V; level in Vpp      | Separate channels; clean 20 Vpp target, total impedance <=100 ohm into loads >=10 kohm.                                                                           |
| `BYPASS_GATE_L`, `BYPASS_GATE_R`     | Jack input, V DC; qualified logical LOW/HIGH                   | HIGH requests BYPASS, LOW requests PROCESS, independent of conditioned GPIO inversion.                                                                            |
| `BYPASS_TOGGLE_L`, `BYPASS_TOGGLE_R` | Maintained logical request: BYPASS or PROCESS                  | Effective only when the corresponding gate jack is unpatched; electrical levels/pins remain unassigned.                                                           |
| `PROCESS_LED_L`, `PROCESS_LED_R`     | Logical indication: ON or OFF                                  | ON for the processing route; OFF for dry/bypassed, including fallback/handoff. Drive polarity/current remain open; the assigned GPIOs are D28 left and D27 right. |

## Musical mappings and response

Let `p` be calibrated pot travel from 0 to 1, `u = clamp(V/5 V, 0, 1)` for unipolar CV,
and `b = clamp(V/5 V, -1, 1)` for bipolar EQ CV. An unpatched pot supplies `u=p` or `b=2p-1`.
The associated pot covers the same musical range; its internal voltage span is a circuit choice.
Clamp after calibration so explicit mute/off/endpoints do not depend on a raw ADC float reaching 1.0.

| Parameter | Accepted mapping                                                      | Reference / endpoint                                                                                    |
| ---       | ---                                                                   | ---                                                                                                     |
| INPUT     | Applied linear amplitude gain `g=2u`                                  | Zero drive at 0 V; unity at 2.5 V; x2 (+6.0206 dB) at 5 V.                                              |
| GATE      | Off for `u<=0.02`; otherwise `T=-80+50u`, power threshold `10^(T/10)` | 0-0.1 V off; first active threshold approaches -79 dB; -30 dB at 5 V.                                   |
| OUTPUT    | Applied linear amplitude gain `g=u`                                   | Processed mute at 0 V; x0.5 (-6.0206 dB) at 2.5 V; unity at 5 V.                                        |
| LOW       | `20b` dB                                                              | -20 to +20 dB; 0 V/mid pot travel flat.                                                                 |
| MID       | `15b` dB                                                              | -15 to +15 dB; 0 V/mid pot travel flat.                                                                 |
| HIGH      | `10b` dB                                                              | -10 to +10 dB; 0 V/mid pot travel flat.                                                                 |
| PRESET    | 61 note-centered addresses, `V=id/12` V for logical IDs 0–60          | 0 V = preset 1, 1 V = 13, 5 V = 61; required encoder/manual selector plus overriding CV under ADR 0008. |

### Accepted PRESET addresses

[ADR 0008](decisions/0008-61-preset-push-encoder.md) selects a push encoder and one shared catalog
of **61 stable slots**, logical IDs 0–60/display numbers 1–61. Nominal center voltage is `id/12` V:
0 V selects 1, 1 V selects 13, 2 V selects 25, 3 V selects 37, 4 V selects 49 and 5 V selects 61.
Adjacent centers are 83.333 mV apart; ideal interior boundaries are halfway between them, leaving
41.667 mV for the combined source/conditioner/noise/hysteresis budget. Exact threshold tie handling,
hysteresis, stable dwell and calibrated endpoint margins remain #7/#15/#24/#28 work; these figures
are not measured accuracy or source-error allowances. Negative/overrange CV saturates at the nearest
endpoint. Do not rescale addresses to the number of populated presets or compact holes.

PRESET CV retains A6/D21 at scan index 6. Require encoder A/B/push D3/D4/D5 and qualified D26
insertion sensing: patched 0 V selects preset 1 and must not return ownership to the encoder.
There is no PRESET pot. Manual turning browses a candidate without loading; a short push requests
its load. Unpatched startup requests the last successfully loaded manual slot, or preset 1 only
when no valid saved selection identity exists. With CV patched, ignore encoder turns/pushes and
continue CV requested/active/error indication; no gesture is queued. CV removal cancels unpublished
CV loads and keeps/resumes the committed active preset without reloading the old manual slot.
It seeds browsing from that active preset and discards the pre-CV candidate. If no preset has ever
committed, stay dry, seed the remembered manual identity (or 1 when none is valid), and wait for a
fresh push. CW advances/CCW decrements one preset per detent; clamp at 1/61, with no wrap/acceleration.
Browsing changes no authorized request: a previously confirmed load may continue while another
candidate is browsed, until a new push or source-ownership change supersedes it.

Pushing the active candidate is a successful manual confirmation without reload; cancel any different
pending request and make this slot eligible for manual persistence. Each physical push confirms at
most once. No additional long-press/double-click/hold-repeat action is assigned in v1.

Browse candidate, authorized request, committed active preset and saved manual identity are separate
states. Save only successful manual activation or same-active confirmation, not CV events,
browsing, unplug retention or failed/superseded requests.
A valid saved identity with unavailable content fails visibly/dry; it does not silently fall back to
preset 1. Backend/storage ownership, safe QSPI execution/write handling, update compatibility and
persistence write/power-loss policy remain unselected. #69 selects that contract before #34 freeze;
#70 implements persistence before #28 completion. #8/#28 still specify exact display/capture/debounce/
threshold timing and qualification. [#71](https://github.com/tahoma/t3k-diy-euro/issues/71) and
[#72](https://github.com/tahoma/t3k-diy-euro/issues/72) investigate long-press cancel/acceleration only
after v1 acceptance #40, with no outgoing v1 gate. No REC gesture is adopted.

The noise gate compares filtered normalized `x*x` against a power threshold. A full-scale sine has
mean-square 0.5 (-3.0103 dB on this detector scale); do not substitute `10^(T/20)` or assume a
full-scale-sine RMS reference. The linked detector observes eligible processing-channel audio
before the `GAIN` stage. #23 specifies the linked gate's combination and attack/hold/release.
The `GAIN` control sets post-ADC DSP drive, so it cannot recover a clipped analog input.
Turning `VOL` to zero leaves dry routes audible.

| Control        | Accepted end-to-end target                                                                                                  |
| ---            | ---                                                                                                                         |
| INPUT/OUTPUT   | Applied amplitude gain reaches 95% of a commanded step within 10 ms.                                                        |
| LOW/MID/HIGH   | Applied dB setting reaches 95% of a commanded step within 20 ms.                                                            |
| GATE threshold | Applied threshold in its dB convention reaches 95% of a step within 20 ms; the off endpoint takes effect within that bound. |
| PRESET         | R&D objective: 16 stable voltage steps/s, held 62.5 ms each; not a measured activation or per-step playback guarantee.      |

Continuous-control timing includes conditioning, acquisition, publication and smoothing from a
valid settled jack voltage to the applied parameter. Gate detector/envelope timing and audible
processed waveforms are separate. These are envelope/LFO targets; audio-rate parameter modulation
is outside v1. #24 implements the response; #15 supplies acquisition/conditioning budgets.

For preset sequencing, #4/#27/#28 must measure qualification, preparation/prewarm, publication,
dry intervals and actual processed dwell, including cold loads and cache conditions. Report
superseded/skipped steps; retain latest-stable-request behavior rather than queued playback.
The previous preset may remain if requests are never held long enough. Cancellation must not
extend a dry interval indefinitely, and all preset work must preserve bypass timing.

Gate capture and command resolution remain live during loading. HIGH selects dry within 2 ms once
audio I/O runs; LOW selects processing within 2 ms when a valid engine is ready and no exclusive
handoff prevents it. Otherwise retain the live PROCESS request and stay dry under ADR 0001, then
apply the current command when processing becomes available. Do not replay stale gate pulses.
Test audible timing with distinguishable ready-engine routes and record preset-induced dry time separately.

## Input protection and dry-path quality

The +/-15 V sustained envelope applies to **all audio, parameter/preset CV and bypass-gate inputs**,
including unpowered and partially powered USB/rack states. It is survivability, not clean audio
operation or a wider CV mapping. Saturate musical CV to the nearest valid endpoint without wrap,
non-finite values or a source-ownership change. Software clamping is not electrical protection.
#15/#17/#18 must verify both polarities, simultaneous driven inputs, insertion transients, recovery,
and pin/rail injection, leakage and rail rise against actual component limits. Output short/load
protection and power sequencing remain #17/#14 engineering work.

Measure the following on the powered digital dry route, independent of all user parameters.
Patch both inputs so intentional LEFT-to-RIGHT normaling is not measured as crosstalk. Use equal
10 kohm output loads and a low-impedance source, recording actual impedances and rails. These
targets exclude intentional NAM distortion, EQ and noise-gate processing.

| Property           | Accepted design target / condition                                                                                                                       |
| ---                | ---                                                                                                                                                      |
| Fixed dry gain     | 0 dB +/-0.5 dB at 1 kHz.                                                                                                                                 |
| L/R gain mismatch  | <=0.2 dB at 1 kHz with equal input amplitudes and output loads.                                                                                          |
| Frequency response | 20 Hz-20 kHz within +/-1 dB relative to 1 kHz.                                                                                                           |
| THD+N              | <=0.1% at 1 kHz, 10 Vpp input, into 10 kohm.                                                                                                             |
| Idle output noise  | <=-80 dBu RMS, 20 Hz-20 kHz unweighted; both inputs patched and terminated in 100 ohm, outputs loaded in 10 kohm.                                        |
| Crosstalk          | <=-70 dB at 1 kHz; drive one input at 10 Vpp, terminate the other in 100 ohm; compare quiet-channel to driven-channel output and repeat both directions. |
| Audio coupling     | AC-coupled through the Seed3 codec path; parameter/preset CV and bypass gates are DC-coupled.                                                            |

#17 measures ADC and DAC full scale independently and records hardware mode and calibrated
volts/dBFS/dBu mappings. Qualify clean 20 Vpp operation separately from the nominal-level THD+N
test, including compression/clipping and minimum-rail output swing under load. #14 must fix the
qualified rail window; its proposed +/-5% test window in ADR 0002 is not an accepted rail tolerance.

## Accepted source behavior

The following behavior is accepted in [ADR 0001](decisions/0001-stereo-ux-contract.md), independently
of the eventual pin assignments and electrical implementation.

| LEFT/MONO jack | RIGHT jack | Left channel input source | Right channel input source |
| ---            | ---        | ---                       | ---                        |
| Unpatched      | Unpatched  | Silence                   | Silence                    |
| Patched        | Unpatched  | LEFT/MONO                 | LEFT/MONO                  |
| Unpatched      | Patched    | Silence                   | RIGHT                      |
| Patched        | Patched    | LEFT/MONO                 | RIGHT                      |

LEFT/MONO normaling supplies two separate DSP channels. It does not permit copying one processed
output in place of maintaining independent left/right state and bypass paths. The jack-detection
or normaling circuit is not selected by this table. Silence describes input excitation only;
the table does not require zero output samples or clearing processing histories/tails.

For the six parameter pot/CV pairs, a patched CV replaces the pot and the pot is ignored. Unplugging
returns to the current pot value with smoothing, including movement while patched. No pickup,
soft-takeover or retained-pot latch is used. The accepted mappings and response bounds above
apply; #15/#24 specify the circuit, calibration and smoothing implementation.

Dry bypass takes the corresponding selected input source and skips `GAIN`, noise gate,
EQ, NAM, IR and `VOL` processing. Turning `VOL` to zero leaves dry bypass audible.
The matching fixed analog/calibration transfer and clean 20 Vpp headroom target require validation in
[#17](https://github.com/tahoma/t3k-diy-euro/issues/17). Each channel's LED is lit while processing
and off while dry/bypassed, including initial fallback and temporary dry handoff. Silence from
the noise gate or OUTPUT at zero does not turn a processing LED off.

The noise gate uses a common decision/gain envelope across channels currently processing.
Exclude bypassed channels from the detector and leave their dry audio ungated. The linked
detector/gain control is an explicit
shared-control exception; EQ/NAM/convolver histories remain separate. Detector combination and
gain-envelope timing require #23 implementation specifications and verification; the
threshold-control mapping above is accepted.

## Accepted preset lifecycle

- Startup follows settled live PRESET CV when patched; otherwise request the last successful manual
  slot, using preset 1 only when no valid saved identity exists. Manual browsing requires short-push
  confirmation; CV owns requests and ignores encoder actions while patched. CV removal retains the
  committed active preset and invalidates unpublished CV work. Until the first valid preset is ready,
  route the parameter-independent dry path; a later failed load retains the last working preset
  and reports an error.
- The latest stable request wins. With A active, B loading and C newly selected, B cannot publish;
  keep A committed and recoverable while preparing C. Returning to A cancels B without unnecessary
  reload. Required exclusive preparation may temporarily route dry.
- Keep each channel's bypass commands effective during loading. Publish the shared preset
  coherently to both channels without merging their mutable DSP histories.
- Prefer continuing the active preset's processing where safe. Required exclusive preparation or
  activation may use bounded temporary dry routing rather than intentional silence, then publish
  the latest candidate or restore the prior good preset on failure. Apply the same dry path and
  failure/latest-request rules; do not assume memory for two engines. Safe synchronization and
  measured handoff bounds belong to
  [#27](https://github.com/tahoma/t3k-diy-euro/issues/27); copying the pedal's fixed delay is not
  an accepted synchronization mechanism.

Preset-bin qualification, storage validation, maximum dry intervals and safe publication mechanics
remain #4/#27/#28 allocations; the 16 steps/s R&D objective is not a loader deadline. Lifecycle
and routing follow [ADR 0001](decisions/0001-stereo-ux-contract.md), with accepted electrical/response
targets and explicit downstream allocations in [ADR 0002](decisions/0002-electrical-interface-contract.md).

## Pin namespaces and current controls

`T3kPedal::Knob` is an ADC-array index; `seed::A*` is an analog alias; `seed::D*` is a logical Daisy
GPIO; a Seed header number is a physical connector position. They are different namespaces.
The following mapping is verified in current [`t3k_pedal.h`](../../t3k_pedal.h),
[`kKnobPins`](../../t3k_pedal.cpp), and pinned [`daisy_seed.h`](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/daisy_seed.h).

| Parameter  | Current ADC index          | Analog / logical pin | Physical header | Current net      | Future assignment                                                                   |
| ---        | ---                        | ---                  | ---             | ---              | ---                                                                                 |
| INPUT GAIN | 0                          | A0 / D15             | 22              | `/INPUT_VOL`     | TBD: shared pot/CV pair                                                             |
| OUTPUT     | 1                          | A1 / D16             | 23              | `/OUTPUT_VOL`    | TBD: shared pot/CV pair                                                             |
| BASS       | 2                          | A2 / D17             | 24              | `/BASS`          | TBD: shared pot/CV pair                                                             |
| MID        | 3                          | A3 / D18             | 25              | `/MID`           | TBD: shared pot/CV pair                                                             |
| TREBLE     | 4                          | A4 / D19             | 26              | `/TREBLE`        | TBD: shared pot/CV pair                                                             |
| GATE       | 5                          | A5 / D20             | 27              | `/NOISE_GATE`    | TBD: shared pot/CV pair                                                             |
| PRESET     | None: digital rotary today | None assigned        | None assigned   | Four rotary nets | Required push encoder plus CV on A6/D21/index6 under ADR 0008; see the v1 map below |

| Current function     | Logical pins                          | Physical header positions | Planning consequence                                                                |
| ---                  | ---                                   | ---                       | ---                                                                                 |
| Rotary positions 1–4 | D1, D2, D3, D4                        | 2, 3, 4, 5                | Removed selector may release these pins; current net order is mirrored in firmware. |
| Footswitch           | D23                                   | 30                        | Replaced by two bypass paths; future pin assignments TBD.                           |
| Preset LEDs 1–4      | D24, D25, D26, D27                    | 31, 32, 33, 34            | Replacement display can release pins, but has its own power/interface needs.        |
| Status LED           | D28                                   | 35                        | Two channel indications required; exact reuse TBD.                                  |
| Codec audio          | Dedicated audio IN1/IN2 and OUT1/OUT2 | 16/17 and 18/19           | These are audio pins, not ADC-array channels; final carrier paths/calibration TBD.  |

Seed3 has twelve direct ADC aliases. The adopted architecture uses six hardware-normalled parameter
paths, PRESET CV and front-end ID: eight ADC channels. Independently sampling six parameter pots
plus all seven CVs would already require thirteen channels before ID; that architecture is not selected.
See [the source audit](pinout-evidence.md) for aliases and source limitations.

<a id="proposed-seed3-resource-allocation"></a>

## Seed3 resource allocation

The v1 allocation accepted in [#5](https://github.com/tahoma/t3k-diy-euro/issues/5) preserves all six pedal ADC
pins and their array order, D23 for left bypass, and D28 for left FX/status. It adds PRESET on
A6/D21/index6, reuses D27 for right FX, and retires the rotary/preset-indicator roles. See
[ADR 0005](decisions/0005-seed3-resource-allocation.md) for architecture, timing/DMA and population
limits, and [source evidence](pinout-evidence.md) for the official reference diagram, native carrier
cross-check and original pedal schematic. Use this header contract for design. The module-native
schematic remains unavailable. [#80](https://github.com/tahoma/t3k-diy-euro/issues/80) verifies the
received Seed3 before #37 fabrication-package approval, and
[#81](https://github.com/tahoma/t3k-diy-euro/issues/81) verifies wiring and timing on the carrier
before #39 bring-up completion.

[resource-allocation.json](resource-allocation.json) is the machine-readable table below. Run
`python3 tools/check_eurorack_resources.py --check` from the repository root to check its pinned-source
consistency and this rendered table. `required` is an assigned v1 role. `reserved` holds a pad for an
optional/future feature without asserting a populated circuit. Status here is not GitHub workflow.

<!-- RESOURCE_ALLOCATION_START -->
| Header | Daisy | MCU  | ADC alias / array index | Original pedal                     | Eurorack allocation                                             | Status   | IRQ   |
| ---    | ---   | ---  | ---                     | ---                                | ---                                                             | ---      | ---   |
| 1      | D0    | PB12 | —                       | Unassigned                         | INPUT CV presence (`CV_INPUT_GAIN_PRESENT`)                     | reserved | —     |
| 2      | D1    | PC11 | —                       | ROTARY_1 (/ROTARY4)                | Spare GPIO (`unassigned`)                                       | spare    | —     |
| 3      | D2    | PC10 | —                       | ROTARY_2 (/ROTARY3)                | Spare GPIO (`unassigned`)                                       | spare    | —     |
| 4      | D3    | PC9  | —                       | ROTARY_3 (/ROTARY2)                | PRESET encoder phase A (`PRESET_ENCODER_A`)                     | required | —     |
| 5      | D4    | PC8  | —                       | ROTARY_4 (/ROTARY1)                | PRESET encoder phase B (`PRESET_ENCODER_B`)                     | required | —     |
| 6      | D5    | PD2  | —                       | Unassigned                         | PRESET encoder push (`PRESET_ENCODER_PUSH`)                     | required | —     |
| 7      | D6    | PC12 | —                       | Unassigned                         | Future MIDI plug presence (`MIDI_PLUG_PRESENT`)                 | reserved | —     |
| 8      | D7    | PG10 | —                       | Unassigned                         | OUTPUT CV presence (`CV_OUTPUT_PRESENT`)                        | reserved | —     |
| 9      | D8    | PG11 | —                       | Unassigned                         | LOW CV presence (`CV_BASS_PRESENT`)                             | reserved | —     |
| 10     | D9    | PB4  | —                       | Unassigned                         | MID CV presence (`CV_MID_PRESENT`)                              | reserved | —     |
| 11     | D10   | PB5  | —                       | Unassigned                         | HIGH CV presence (`CV_TREBLE_PRESENT`)                          | reserved | —     |
| 12     | D11   | PB8  | —                       | Unassigned                         | Display I2C1 clock (`DISPLAY_SCL`)                              | required | —     |
| 13     | D12   | PB9  | —                       | Unassigned                         | Display I2C1 data (`DISPLAY_SDA`)                               | required | —     |
| 14     | D13   | PB6  | —                       | Unassigned                         | GATE threshold CV presence (`CV_NOISE_GATE_PRESENT`)            | reserved | —     |
| 15     | D14   | PB7  | —                       | Unassigned                         | Future USART1 receive (`MIDI_RX_EXP`)                           | reserved | —     |
| 22     | D15   | PC0  | A0 / 0                  | INPUT_GAIN (/INPUT_VOL)            | INPUT pot/CV selected value (`CONTROL_INPUT_GAIN_ADC`)          | required | —     |
| 23     | D16   | PA3  | A1 / 1                  | OUTPUT_VOLUME (/OUTPUT_VOL)        | OUTPUT pot/CV selected value (`CONTROL_OUTPUT_ADC`)             | required | —     |
| 24     | D17   | PB1  | A2 / 2                  | BASS (/BASS)                       | LOW pot/CV selected value (`CONTROL_BASS_ADC`)                  | required | —     |
| 25     | D18   | PA7  | A3 / 3                  | MID (/MID)                         | MID pot/CV selected value (`CONTROL_MID_ADC`)                   | required | —     |
| 26     | D19   | PA6  | A4 / 4                  | TREBLE (/TREBLE)                   | HIGH pot/CV selected value (`CONTROL_TREBLE_ADC`)               | required | —     |
| 27     | D20   | PC1  | A5 / 5                  | NOISE_GATE_THRESHOLD (/NOISE_GATE) | GATE threshold pot/CV selected value (`CONTROL_NOISE_GATE_ADC`) | required | —     |
| 28     | D21   | PC4  | A6 / 6                  | Unassigned                         | PRESET CV-only ADC (`CONTROL_PRESET_ADC`)                       | required | —     |
| 29     | D22   | PA5  | A7 / 7                  | Unassigned                         | Startup-latched resistor-coded frontend ID (`FRONTEND_ID_ADC`)  | required | —     |
| 30     | D23   | PA4  | —                       | FOOTSWITCH (/FTSW)                 | Left effective toggle/gate command (`BYPASS_EFFECTIVE_L`)       | required | EXTI4 |
| 31     | D24   | PA1  | —                       | LED_PRESET_1 (/LED1)               | Right effective toggle/gate command (`BYPASS_EFFECTIVE_R`)      | required | EXTI1 |
| 32     | D25   | PA0  | —                       | LED_PRESET_2 (/LED2)               | Spare GPIO (`unassigned`)                                       | spare    | —     |
| 33     | D26   | PD11 | —                       | LED_PRESET_3 (/LED3)               | PRESET CV insertion detection (`CV_PRESET_PRESENT`)             | required | —     |
| 34     | D27   | PG9  | —                       | LED_PRESET_4 (/LED4)               | Right FX processing indicator (`PROCESS_LED_R`)                 | required | —     |
| 35     | D28   | PA2  | —                       | LED_STATUS (/LED5)                 | Left FX processing indicator (`PROCESS_LED_L`)                  | required | —     |
| 36     | D29   | PB14 | —                       | Unassigned                         | Left bypass-gate presence (`BYPASS_GATE_PRESENT_L`)             | reserved | —     |
| 37     | D30   | PB15 | —                       | Unassigned                         | Right bypass-gate presence (`BYPASS_GATE_PRESENT_R`)            | reserved | —     |

| Header | Fixed connection   | Function                  | Direction  |
| ---    | ---                | ---                       | ---        |
| 16     | `SEED_AUDIO_IN_L`  | Dedicated codec input L   | analog_in  |
| 17     | `SEED_AUDIO_IN_R`  | Dedicated codec input R   | analog_in  |
| 18     | `SEED_AUDIO_OUT_L` | Dedicated codec output L  | analog_out |
| 19     | `SEED_AUDIO_OUT_R` | Dedicated codec output R  | analog_out |
| 20     | `AGND`             | Analog ground             | ground     |
| 21     | `SEED_3V3A`        | Seed analog 3.3 V output  | power_out  |
| 38     | `SEED_3V3D`        | Seed digital 3.3 V output | power_out  |
| 39     | `SEED_VIN`         | Seed power input          | power_in   |
| 40     | `DGND`             | Digital ground            | ground     |
<!-- RESOURCE_ALLOCATION_END -->

The table's analog alias/index columns describe active ADC assignments, not every alternate
function. A0–A6 retain six shared parameter controls plus PRESET CV and A7/D22 adds the front-end ID at ADC-array index 7.
A8/A9/A11 are assigned digitally; **A10/D25 is spare and ADC-capable**.
[ADR 0006](decisions/0006-defer-sd-expansion.md) released D1–D6/D25 and all SD-specific reservations.
[ADR 0007](decisions/0007-encoder-option-and-spi-pin-preference.md) subsequently reserves D3/D4/D5
for the original encoder option. [ADR 0008](decisions/0008-61-preset-push-encoder.md) promotes
D3/D4/D5 and D26 to required. With the MIDI plug-detect reservation, the current budget is
**18 required + 10 reserved = 28 held GPIO pads, with three functionally spare**. D1 is spare
on Processing. D2 and D25 cross J1 as generic GPIO. MIDI RX uses D14 and MIDI jack plug
detect uses D6, alongside the nine dedicated CV and bypass presence inputs.

### Hardware pot/CV selection

For the six parameter pairs, `CONTROL_*_ADC` carries one selected, conditioned source per control at a protected ADC-domain
voltage. A switched CV jack selects the buffered/range-matched pot while unplugged and external CV
while patched, then the common protection/scaling path feeds one ADC. A patched 0 V still owns the
control; unplugging restores the current pot, with firmware smoothing. V1 source replacement works
independently of all reserved presence signals.

Pot and CV sources are compatible after range and impedance matching. For normaling before a common
conditioner, the pot source must span the equivalent external range: -5 to +5 V for EQ, 0 to +5 V
for the other controls. Do not feed a raw 0–3.3 V pot through a bipolar CV conditioner and assume
matching travel. Separately conditioning pot and CV into the ADC domain before local analog switching
is another circuit option. #15 owns the protected cell, buffering, source loading, switching transients
and validation; a local switch-control detector would not itself require a Seed GPIO.

`BYPASS_EFFECTIVE_*` carries each qualified current toggle-or-gate request. Debounce the manual toggle
before hardware source selection; never apply mechanical-switch debounce to the combined fast gate
input. This preserves short external HIGH and LOW intervals without consulting bypass-presence flags.
Existing `PROCESS_LED_*` electrical names remain; the faceplate legend is **FX**.

### Reserved source-presence interface for future MIDI

All nine GPIO contacts/routes remain present, but [ADR 0008](decisions/0008-61-preset-push-encoder.md)
changes their scope: **PRESET presence is required in v1** for encoder/CV arbitration; the other
six parameter and two bypass-presence flags remain reserved for future MIDI and ignored in v1.
Six parameter pot/CV normals and two toggle/gate normals still operate independently of flags.

| Signal                  | Logical / MCU / physical Seed header | Scope                        |
| ---                     | ---                                  | ---                          |
| `CV_INPUT_GAIN_PRESENT` | D0 / PB12 / 1                        | Reserved future MIDI         |
| `CV_OUTPUT_PRESENT`     | D7 / PG10 / 8                        | Reserved future MIDI         |
| `CV_BASS_PRESENT`       | D8 / PG11 / 9                        | Reserved future MIDI         |
| `CV_MID_PRESENT`        | D9 / PB4 / 10                        | Reserved future MIDI         |
| `CV_TREBLE_PRESENT`     | D10 / PB5 / 11                       | Reserved future MIDI         |
| `CV_NOISE_GATE_PRESENT` | D13 / PB6 / 14                       | Reserved future MIDI         |
| `CV_PRESET_PRESENT`     | D26 / PD11 / 33                      | Required v1 PRESET ownership |
| `BYPASS_GATE_PRESENT_L` | D29 / PB14 / 36                      | Reserved future MIDI         |
| `BYPASS_GATE_PRESENT_R` | D30 / PB15 / 37                      | Reserved future MIDI         |

Use qualified active-HIGH 3.3 V internal logic with core-side default LOW; raw rack signals must
never reach it. #15/#16 design and qualify PRESET insertion detection, including patched 0 V,
floating cable ends, insertion/removal and powered/unpowered behavior. A TS normal contact or
voltage heuristic alone is not an independent presence detector. #20/#34 include one required plus
eight reserved contacts/routes, their bias/returns and actual connector numbers in the first board.

The known mono/stereo v1 profile definitions now require PRESET-only detection; their code/windows
stay unchanged. This is a pre-implementation requirement change, not a claim that sensing is
qualified. #24 enables PRESET ownership only through the implemented, qualified profile contract;
an unqualified/unequipped LOW is unknown, not proof of unplugging. #56 remains responsible for any
later MIDI ownership and other eight sensing capabilities; it must not become a post-v1 blocker
of the required PRESET detector. Dev v1 capabilities remain unspecified.


### Analog front-end identification

The user accepted a single firmware image with an analog resistor-divider ID to distinguish more
than two front-end variants. Assign **A7 / D22 / PA5 / physical Seed header 29**, net `FRONTEND_ID_ADC`,
as ADC-array index **7**. Keep the required `CV_PRESET_PRESENT` input to **D26 / PD11 / header 33**.
The original seven control ADC indices 0–6 remain unchanged; there are eight scan channels total.
The ID can remain in the scan after startup, but its selected profile is latched for the boot.

Use a core-side resistor to the qualified ADC-reference-domain rail and a front-end coding resistor
to analog return. Evaluate the result ratiometrically against the ADC reference. A table of known,
non-overlapping voltage windows identifies mono/stereo and front-end revision/capabilities, allowing
later expansion without another ID wire. Leave tolerance/noise guard bands between codes and reserve
near-zero/near-full-scale readings for short/open or invalid configurations. Do not guess a profile
from an unsupported or unstable reading.

#14/#20/#34 select the divider rail, resistor values, connector contact/return and tolerance budget;
#24 checks ADC source impedance/acquisition settling, implements the fixed supported-code windows
and explicit invalid-ID behavior, and samples/latches a stable supported identity before audio startup.
The [permanent 16-code map](frontend-identification.md) assigns `0x0` to Dev v1 for the initial
development board, `0x1` to Mono v1, `0x2` to Stereo v1 and `0x3` to Dev v2.
Dev v2 fits 2.7 kΩ between J2.19 (ID) and J2.20 (AGND). Reject unassigned bands `0x4`–`0xF`.
Both Dev identities have unspecified capabilities. Mono and Stereo require PRESET
insertion detection. Use the existing E24 resistors, voltage windows and invalid rail
thresholds. A profile must explicitly state qualified presence support before #56 uses it.
Front-board exchange is power-off only. One image selects the mono left-channel or independent stereo
left/right profile, with six shared parameter pot/CV mappings and one PRESET encoder/CV mapping. Identity does not establish
measured stereo DSP capacity or sensing reliability. See [ADR 0005](decisions/0005-seed3-resource-allocation.md).

D29/D30 are reserved presence inputs; initializing secondary USB on them would conflict. Onboard
USB uses separate PA11/PA12. No additional USB port is reserved. PRESET push hardware is required on D5; its ordinary-push-only behavior is accepted under ADR 0008. BOOT/RESET are not on the 40-pin header.

## Required encoder and internal spare-GPIO connector

Require the following push encoder under ADR 0008; #20 still selects and qualifies the actual part.
Six parameter pot/CV pairs remain hardware-normalled. PRESET CV retains A6/D21 and required D26
insertion detection, including patched 0 V. These are design requirements, not implemented firmware.

| Option signal         | Seed logical / MCU / physical header | Status      |
| ---                   | ---                                  | ---         |
| `PRESET_ENCODER_A`    | D3 / PC9 / 4                         | Required v1 |
| `PRESET_ENCODER_B`    | D4 / PC8 / 5                         | Required v1 |
| `PRESET_ENCODER_PUSH` | D5 / PD2 / 6                         | Required v1 |

Use the existing J1.6/J1.7 I²C1 bus for future platform expansion, with nearby DGND. J1.28
and J1.30 remain generic internal 3.3 V GPIO contacts. D1 remains a Processor-local spare.
Mate boards with power off. Review pull-up ownership, addressing, bus loading, panel power
and unpowered pin injection for each future I²C device.

| Exposure net   | J1 contact | Seed logical / MCU / physical header | Later use                    |
| -------------- | ---------- | ------------------------------------ | ---------------------------- |
| `EXP_GPIO_D2`  | 28         | D2 / PC10 / 3                        | Generic internal GPIO        |
| `EXP_GPIO_D25` | 30         | D25 / PA0 / 32                       | Startup ID and optional GPIO |

[ADR 0009](decisions/0009-processor-id-on-spi-select.md) keeps D25 on J1.30 with local
footprints for startup-only Processor ID on A10. A fitted bias with the coding site unstuffed
defines ID `0x0`. Qualify acquisition and off-state loading before enabling any external
J1.30 device.

## Peripheral and physical resource ledger

| Interface               | Verified starting point                                                                                                                                     | Required decision / future assignment                                                                                                                                                                                                                                                                                                          |
| ---                     | ---                                                                                                                                                         | ---                                                                                                                                                                                                                                                                                                                                            |
| Shared analog control   | Six parameter ADC paths A0–A5 plus PRESET CV A6 and ID A7.                                                                                                  | Six parameter normals need no flags; PRESET encoder arbitration requires D26. Other eight presence contacts/routes remain future reservations. #15/#24 implement conditioning/calibration/filtering.                                                                                                                                           |
| Deferred SDMMC          | Historical D1–D6 mapping. D3/D4/D5 serve the encoder and D6 serves MIDI plug detect.                                                                        | No v1 bus, detect signal or inter-board contact/route reservation. Later #22 requires fresh resource, power, connector and signal-integrity review under ADR 0006.                                                                                                                                                                             |
| Preset display          | Current indicator is four LEDs.                                                                                                                             | Technology, digits, bus, addressing/chip-select, scan/refresh timing, GPIO and current budget: TBD.                                                                                                                                                                                                                                            |
| Bypass L/R              | One current switch and LED.                                                                                                                                 | Two conditioned gate inputs and two toggles/LEDs. Accepted source priority, voltage bounds and response targets apply; #5/#18 allocate pins, conditioned polarity, exact trip points and source-detection/normaling resources; #29 verifies behavior.                                                                                          |
| Front USB-C             | Extend the existing on-Seed device port; the running application can request Daisy DFU over USB serial.                                                     | Verify routine preset/firmware updates while mounted, cable/data/shield and VBUS coexistence. Forced BOOT/RESET recovery may use a removed module; front REC/PRESET push is optional under [ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md). Do not reserve unrelated GPIO/USB peripheral pins without a reason.           |
| Internal MIDI expansion | Dedicated J1.27 RX to D14/PB7/H15 and J1.29 plug detect to D6/PC12/H7.                                                                                      | #55 routes both signals using existing panel power and DGND. #14 checks power and #56 owns the optional isolated receiver and MIDI behavior. See [ADR 0004](decisions/0004-midi-expansion-reservation.md).                                                                                                                                     |
| Front SD                | Deferred beyond v1; Seed3 has no built-in card slot to extend.                                                                                              | No v1 socket/pads, cutout, card-access keepout, media-power allowance or backend. Later expansion may need board/connector revisions.                                                                                                                                                                                                          |
| Rack power              | New carrier uses rack +/-12 V with a locally generated digital supply; rack +5 V is not required.                                                           | Connector/polarity, regulation/protection/current/inrush/heat and USB interaction: TBD.                                                                                                                                                                                                                                                        |
| Panel                   | Six shared pots plus a push encoder, thirteen signal jacks, two toggles/LEDs, indication and USB; no v1 SD.                                                 | HP, depth, component/plug clearance, stack, mounting and cable paths: TBD. Forced recovery may require removal; a front recovery control is not part of the required inventory.                                                                                                                                                                |

**Historical SD reference; no v1 SD data wires are assigned.** Published header ordering was
corroborated, while module routing evidence remains open. DAT0/1/2/3 are
PC8/9/10/11 = D4/3/2/1 = physical5/4/3/2; CMD is PD2/D5/physical6 and CLK is PC12/D6/physical7.
The datasheet pinout, official CSV/diagram, pinned BSP and native Dev Kit Rev3 carrier connectivity
agree. The p33 trace-length table reverses the data names, and Figure5.1 mislabels contact21 as
digital3.3V: **21 is analog3V3A, 38 is digital3V3D**. Official CSV contact40's PG3 label is also
wrong: **40 is DGND**. The [evidence note](pinout-evidence.md) records source hashes, netlist checks
and limitations. No bare-module schematic/layout was inspected; do not reuse its disputed per-DAT
length/via values until manufacturer/layout evidence resolves them. #22/#39 retain wiring and
signal-integrity qualification for any later SD revision. No bus is reserved in v1.

## Internal UART expansion connection

[ADR 0004](decisions/0004-midi-expansion-reservation.md) defines the dedicated internal MIDI
routes. A future I/O board isolates and protects the external TRS Type A MIDI input and
generates the two 3.3 V logic signals below. The input current loop stays on that board.

| J1 contact | Net                 | Direction and boundary                                                |
| ---------- | ------------------- | --------------------------------------------------------------------- |
| 5          | `CTRL_5V`           | Existing switched panel power, subject to receiver-load qualification |
| 26         | `DGND`              | Nearby digital return to the receiver's logic side                    |
| 27         | `MIDI_RX_EXP`       | I/O to D14/PB7/H15 USART1 RX through Processing conditioning          |
| 29         | `MIDI_PLUG_PRESENT` | I/O to D6/PC12/H7, active HIGH with a Processing pull-down            |

R4 is 1 kΩ in series with RX and R5 is a 100 kΩ idle-HIGH pull-up to digital 3.3 V.
R6 is a 100 kΩ pull-down on MIDI plug detect. Use 31,250 baud, 8N1 for the future decoder.
Reserve USART1 RX only. PB6/D13 stays assigned to THRSH.CV presence. Adapt libDaisy before
initializing MIDI because its default is TX_RX.

V1 has no MIDI jack or receiver. Leave the corresponding I/O contacts undriven. #55 verifies
the paths, #14 reviews load, and #39 verifies continuity, idle levels and powered-off backfeed.
#56 owns receiver qualification, plug detection, control arbitration and software enablement.
Mate only with power off.

## Signal and behavior implementation ledger

| Interface                  | Nominal musical range / mapping                                                                                                                                                                                                                      | Allowed design envelope and performance                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Fault / unplugged / unpowered behavior                                                                                                                                                                                                                 |
| ---                        | ---                                                                                                                                                                                                                                                  | ---                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | ---                                                                                                                                                                                                                                                    |
| Six parameter CVs and pots | Accepted mixed voltage families and musical mappings above; patched CV replaces the ignored pot.                                                                                                                                                     | Nominal 100 kohm CV inputs; 95% applied gain <=10 ms, EQ/threshold-dB <=20 ms. #15/#24 allocate accuracy, stationary noise, source dependence, ADC margins and implementation.                                                                                                                                                                                                                                                                                                              | Current-pot return with smoothing/no pickup; musical endpoint saturation; sustained +/-15 V powered/off/partial-power protection. #15 verifies insertion, injection and recovery.                                                                      |
| Preset encoder/CV          | 61 stable slots; 0 to +5 V centers `id/12`, required push encoder and D26 CV priority. Manual turn browses/short push loads; unpatched startup restores manual selection; CV unplug keeps active. Remaining edges and quantization stay #7/#28 work. | #15 prototypes a **buffered 2.2 MΩ nominal input for PRESET CV only** and verifies **≤4.0 µA total settled jack-current magnitude** across powered operating conditions. Qualify all 61 addresses with a characterized 1 kΩ source, including patched 0 V taking ownership and selecting preset 1, in collaboration with #24/#28. 16 steps/s at 62.5 ms remains an unmeasured R&D objective. #4/#27/#28 qualify bins and measure activation, dry interval, actual dwell and status latency. | Initial fallback dry; later failure keeps/restores the last working preset with error. Superseded loads cannot publish; return to a still-ready active preset avoids redundant reload. +/-15 V protection and endpoint saturation apply.               |
| Audio L/R                  | Accepted input normaling, 10 Vpp nominal and clean 20 Vpp target. #17 determines independent ADC/DAC volts/dBFS/dBu calibration.                                                                                                                     | Nominal 100 kohm inputs; total output impedance <=100 ohm into loads >=10 kohm. Accepted dry quality table above; #17 verifies clipping/headroom and all quality targets.                                                                                                                                                                                                                                                                                                                   | Unpatched source cases above; sustained +/-15 V input fault envelope, including partial power. #17/#14 specify output shorts, overload recovery and power transients.                                                                                  |
| Dry bypass                 | Skip INPUT GAIN, noise gate, EQ, NAM, IR and OUTPUT; use the selected input source with fixed matching transfer.                                                                                                                                     | 0 dB +/-0.5 dB at 1 kHz and the full quality table require #17 calibration/validation. #27 defines safe temporary dry preparation/handoff and measured bounds.                                                                                                                                                                                                                                                                                                                              | Dry before the first valid preset; preserve/restore prior good preset on later failure. LED off for dry; OUTPUT=0 never mutes bypass, fallback or handoff.                                                                                             |
| Bypass L/R                 | Unpatched follows current toggle; patched HIGH requests BYPASS, LOW requests PROCESS. LOW <=1 V, HIGH >=3 V; floating patched cable LOW.                                                                                                             | Capture both high/low intervals >=1 ms; audible onset <=2 ms when the requested route is available. Keep commands live during loading and measure dry occupancy separately. #18 derives exact thresholds; #29 verifies timing; toggle debounce and LED latency are separate allocations.                                                                                                                                                                                                    | Ignore toggle while patched; removal restores its current position. Initial LOW until qualified HIGH, including already-high boot/insertion. Sustained +/-15 V powered/off/partial-power protection applies; #18/#29 qualify insertion/noise behavior. |
| Rack and USB power         | Rack +/-12 V with locally generated digital power; no rack +5 V requirement.                                                                                                                                                                         | #14/#21 specify qualified rail tolerance, local voltage, current/inrush, regulation noise and thermal budgets.                                                                                                                                                                                                                                                                                                                                                                              | #14/#21 specify reversal, missing rails, USB-only/rack-only/both, startup and recovery; input fault testing includes partial-power states.                                                                                                             |

Bypass gate behavior is a level-controlled source selection, not an edge-latched toggle. A short
pulse bypasses only while high. Left and right resolve their gate/toggle inputs independently.
In particular, a patched 0 V/low input is an external PROCESS command; it cannot be treated as
an unplugged jack merely because the voltage is low. The circuit must realize that precedence
through an explicitly selected source-detection or normaling design. Explicit hysteresis retains
the last qualified state between guaranteed LOW/HIGH bounds. Initialize LOW until a qualified
HIGH is present; an already-high input needs no new edge. Bias a floating patched cable LOW,
so it owns the channel and requests PROCESS regardless of the toggle. #18 derives the actual
trip points/tolerances inside the accepted bounds. HIGH compatibility includes 3.3, 5, 8, 10 and
12 V; the +/-15 V envelope is a separate survivability requirement. #29 verifies pulse preservation
and audible onset even during preset work. Do not reuse mechanical-switch debounce for external gates or
collapse a valid high/low pair to one final sampled level. See
[ADR 0001](decisions/0001-stereo-ux-contract.md) and [ADR 0002](decisions/0002-electrical-interface-contract.md).

Raw Seed ADC signals use the board's 0–3.3 V domain; rack-level signals require a designed interface.
Nominal examples such as bipolar audio, unipolar envelopes, and gates are not one universal “Eurorack
CV standard.” Use [Doepfer's signal/power conventions](https://www.doepfer.de/a100_man/a100t_e.htm)
and the [Seed3 datasheet v2.1.0](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf)
as evidence when engineering and validating this module's accepted limits. Sources were checked on
2026-11-28; recheck revisions and relevant errata before committing component values or board routing.
