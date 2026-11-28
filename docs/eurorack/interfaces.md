# Electrical and logical interfaces

The accepted product inventory is in [requirements](requirements.md). This document separates accepted
electrical/behavior targets, verified pedal assignments and **unassigned future pins/resources**. `TBD` means the corresponding decision issue
must provide a value and evidence before dependent design work treats it as fixed. Pin/resource
allocation is not complete; no peripheral group below is reserved merely by appearing in this document.

## Accepted electrical design targets

The user selected the following targets in
[ADR 0002](decisions/0002-electrical-interface-contract.md). They guide the carrier design;
they are not measurements or claims that the pedal, reference DevKit, or a prototype meets them.

| Interface | Accepted target | Remaining engineering / owner |
| --- | --- | --- |
| BASS, MID and TREBLE CV | -5 to +5 V, with 0 V flat; retain the musical mappings below. | #15/#24 allocate conditioning, calibration accuracy, source-impedance error and ADC margins. |
| INPUT GAIN, OUTPUT and noise-gate-threshold CV | 0 to +5 V; retain the musical mappings below. | #15/#24 implement calibrated replacement and response targets. |
| PRESET CV | 0 to +5 V, clamped to the lowest/highest selector bins. | #7/#28 justify finite catalog size, numbering and stable quantization; #4/#27/#28 measure the sequencing objective. |
| Audio L/R | 10 Vpp nominal; clean 20 Vpp input/output target. Nominal 100 kohm input impedance, total output impedance <=100 ohm, rated load >=10 kohm. | #17 verifies converter full scales, complete analog transfer and dry-path quality; #14 fixes the qualified rail window. |
| Fixed dry path | Parameter-independent matching input/output transfer; 0 dB +/-0.5 dB dry gain at 1 kHz. | #17 implements and measures the quality table below; fixed calibration is separate from user gain controls. |
| Bypass gates | LOW <=1 V, HIGH >=3 V; explicit hysteresis, floating patched cable LOW. Capture high and low intervals >=1 ms; audible response onset <=2 ms when the requested route is available. | #18 derives trip points/tolerances; #29 verifies pulse capture/live command resolution during loading and ready-engine route timing; #27 measures dry occupancy. |
| Input fault envelope | All audio/CV/bypass-gate inputs tolerate sustained -15 to +15 V, powered, unpowered and partially powered. | #15/#17/#18 verify protection, component pin/rail limits, injection/leakage, recovery and no unintended back-powering. |
| Rack power | Rack +12 V, ground and -12 V; generate digital power locally. No rack +5 V requirement. | #14/#21 specify connector, qualified rail window, local supply voltage, regulation, current/inrush/heat, protection and USB coexistence. |

These are accepted design and test requirements from
[#6](https://github.com/tahoma/t3k-diy-euro/issues/6), with component-dependent allocations owned
by the issues above and the downstream table in ADR 0002. Pin/resource allocation remains
[#5](https://github.com/tahoma/t3k-diy-euro/issues/5); no target assigns a pin or selects the override circuit.
Characterize CV source dependence at least at 0 ohm, 100 ohm and 1 kohm. Before accepting preset
capacity, #7 records an error/noise budget supported by reference/component estimates; #15/#24
then verify/refine those allocations in the circuit and firmware. This does not require delaying
the initial catalog contract until prototype hardware exists.

## Logical signal names and units

Use these names consistently in the new schematic, firmware interface and verification fixtures.
They identify logical interfaces, not Seed pins or an adopted conditioning topology. Jack voltages
are relative to module signal ground; conditioned ADC voltage/polarity, GPIO polarity, reference
levels and calibration remain #5/#15/#18 allocations, with #17 owning audio calibration.

| Logical interface | Boundary and units | Contract |
| --- | --- | --- |
| `CV_INPUT_GAIN`, `CV_OUTPUT` | Jack input, V DC | 0 to +5 V nominal; applied amplitude gain is dimensionless. |
| `CV_BASS`, `CV_MID`, `CV_TREBLE` | Jack input, V DC | -5 to +5 V nominal; applied EQ setting is dB, with 0 V flat. |
| `CV_NOISE_GATE` | Jack input, V DC | 0 to +5 V nominal; selects detector threshold in the power/dB convention below. This is distinct from bypass gate logic. |
| `CV_PRESET` | Jack input, V DC | 0 to +5 V nominal; maps to normalized selection and then a discrete catalog bin. |
| `AUDIO_IN_L`, `AUDIO_IN_R` | LEFT/MONO and RIGHT jack inputs, instantaneous V; level in Vpp | AC-coupled audio, 10 Vpp nominal and clean 20 Vpp target; source normaling is defined below. |
| `AUDIO_OUT_L`, `AUDIO_OUT_R` | Corresponding jack outputs, instantaneous V; level in Vpp | Separate channels; clean 20 Vpp target, total impedance <=100 ohm into loads >=10 kohm. |
| `BYPASS_GATE_L`, `BYPASS_GATE_R` | Jack input, V DC; qualified logical LOW/HIGH | HIGH requests BYPASS, LOW requests PROCESS, independent of conditioned GPIO inversion. |
| `BYPASS_TOGGLE_L`, `BYPASS_TOGGLE_R` | Maintained logical request: BYPASS or PROCESS | Effective only when the corresponding gate jack is unpatched; electrical levels/pins remain unassigned. |
| `PROCESS_LED_L`, `PROCESS_LED_R` | Logical indication: ON or OFF | ON for the processing route; OFF for dry/bypassed, including fallback/handoff. Drive polarity/current and pins remain unassigned. |

## Musical mappings and response

Let `p` be calibrated pot travel from 0 to 1, `u = clamp(V/5 V, 0, 1)` for unipolar CV,
and `b = clamp(V/5 V, -1, 1)` for bipolar EQ CV. An unpatched pot supplies `u=p` or `b=2p-1`.
The associated pot covers the same musical range; its internal voltage span is a circuit choice.
Clamp after calibration so explicit mute/off/endpoints do not depend on a raw ADC float reaching 1.0.

| Parameter | Accepted mapping | Reference / endpoint |
| --- | --- | --- |
| INPUT GAIN | Applied linear amplitude gain `g=2u` | Zero drive at 0 V; unity at 2.5 V; x2 (+6.0206 dB) at 5 V. |
| OUTPUT | Applied linear amplitude gain `g=u` | Processed mute at 0 V; x0.5 (-6.0206 dB) at 2.5 V; unity at 5 V. |
| BASS | `20b` dB | -20 to +20 dB; 0 V/mid pot travel flat. |
| MID | `15b` dB | -15 to +15 dB; 0 V/mid pot travel flat. |
| TREBLE | `10b` dB | -10 to +10 dB; 0 V/mid pot travel flat. |
| Noise-gate threshold | Off for `u<=0.02`; otherwise `T=-80+50u`, power threshold `10^(T/10)` | 0-0.1 V off; first active threshold approaches -79 dB; -30 dB at 5 V. |
| PRESET | Normalized `u`, followed by stable discrete quantization | Lowest bin at 0 V; highest at 5 V; finite `N` and numbering belong to #7. |

The noise gate compares filtered normalized `x*x` against a power threshold. A full-scale sine has
mean-square 0.5 (-3.0103 dB on this detector scale); do not substitute `10^(T/20)` or assume a
full-scale-sine RMS reference. The linked detector observes eligible processing-channel audio
before INPUT GAIN; #23 specifies its combination and attack/hold/release. INPUT is post-ADC DSP
drive and cannot recover a clipped analog input. OUTPUT=0 never mutes any dry route.

| Control | Accepted end-to-end target |
| --- | --- |
| INPUT/OUTPUT | Applied amplitude gain reaches 95% of a commanded step within 10 ms. |
| BASS/MID/TREBLE | Applied dB setting reaches 95% of a commanded step within 20 ms. |
| Noise-gate threshold | Applied threshold in its dB convention reaches 95% of a step within 20 ms; the off endpoint takes effect within that bound. |
| PRESET | R&D objective: 16 stable voltage steps/s, held 62.5 ms each; not a measured activation or per-step playback guarantee. |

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

| Property | Accepted design target / condition |
| --- | --- |
| Fixed dry gain | 0 dB +/-0.5 dB at 1 kHz. |
| L/R gain mismatch | <=0.2 dB at 1 kHz with equal input amplitudes and output loads. |
| Frequency response | 20 Hz-20 kHz within +/-1 dB relative to 1 kHz. |
| THD+N | <=0.1% at 1 kHz, 10 Vpp input, into 10 kohm. |
| Idle output noise | <=-80 dBu RMS, 20 Hz-20 kHz unweighted; both inputs patched and terminated in 100 ohm, outputs loaded in 10 kohm. |
| Crosstalk | <=-70 dB at 1 kHz; drive one input at 10 Vpp, terminate the other in 100 ohm; compare quiet-channel to driven-channel output and repeat both directions. |
| Audio coupling | AC-coupled through the Seed3 codec path; parameter/preset CV and bypass gates are DC-coupled. |

#17 measures ADC and DAC full scale independently and records hardware mode and calibrated
volts/dBFS/dBu mappings. Qualify clean 20 Vpp operation separately from the nominal-level THD+N
test, including compression/clipping and minimum-rail output swing under load. #14 must fix the
qualified rail window; its proposed +/-5% test window in ADR 0002 is not an accepted rail tolerance.

## Accepted source behavior

The following behavior is accepted in [ADR 0001](decisions/0001-stereo-ux-contract.md), independently
of the eventual pin assignments and electrical implementation.

| LEFT/MONO jack | RIGHT jack | Left channel input source | Right channel input source |
| --- | --- | --- | --- |
| Unpatched | Unpatched | Silence | Silence |
| Patched | Unpatched | LEFT/MONO | LEFT/MONO |
| Unpatched | Patched | Silence | RIGHT |
| Patched | Patched | LEFT/MONO | RIGHT |

LEFT/MONO normaling supplies two separate DSP channels. It does not permit copying one processed
output in place of maintaining independent left/right state and bypass paths. The jack-detection
or normaling circuit is not selected by this table. Silence describes input excitation only;
the table does not require zero output samples or clearing processing histories/tails.

For all seven pot/CV pairs, a patched CV replaces the pot and the pot is ignored. Unplugging
returns to the current pot value with smoothing, including movement while patched. No pickup,
soft-takeover or retained-pot latch is used. The accepted mappings and response bounds above
apply; #15/#24 specify the circuit, calibration and smoothing implementation.

Dry bypass takes the corresponding selected input source and skips INPUT GAIN, noise gate,
EQ, NAM, IR and OUTPUT pot/CV processing. Processed OUTPUT at zero must not mute bypass.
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

- Startup follows the live preset pot/CV after settling. Until the first valid preset is ready,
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

| Parameter | Current ADC index | Analog / logical pin | Physical header | Current net | Future assignment |
| --- | --- | --- | --- | --- | --- |
| INPUT GAIN | 0 | A0 / D15 | 22 | `/INPUT_VOL` | TBD: shared pot/CV pair |
| OUTPUT | 1 | A1 / D16 | 23 | `/OUTPUT_VOL` | TBD: shared pot/CV pair |
| BASS | 2 | A2 / D17 | 24 | `/BASS` | TBD: shared pot/CV pair |
| MID | 3 | A3 / D18 | 25 | `/MID` | TBD: shared pot/CV pair |
| TREBLE | 4 | A4 / D19 | 26 | `/TREBLE` | TBD: shared pot/CV pair |
| GATE | 5 | A5 / D20 | 27 | `/NOISE_GATE` | TBD: shared pot/CV pair |
| PRESET | None: digital rotary today | None assigned | None assigned | Four rotary nets | TBD: seventh shared pot/CV pair; do not infer a physical pin from this ordinal |

| Current function | Logical pins | Physical header positions | Planning consequence |
| --- | --- | --- | --- |
| Rotary positions 1–4 | D1, D2, D3, D4 | 2, 3, 4, 5 | Removed selector may release these pins; current net order is mirrored in firmware. |
| Footswitch | D23 | 30 | Replaced by two bypass paths; future pin assignments TBD. |
| Preset LEDs 1–4 | D24, D25, D26, D27 | 31, 32, 33, 34 | Replacement display can release pins, but has its own power/interface needs. |
| Status LED | D28 | 35 | Two channel indications required; exact reuse TBD. |
| Codec audio | Dedicated audio IN1/IN2 and OUT1/OUT2 | 16/17 and 18/19 | These are audio pins, not ADC-array channels; final carrier paths/calibration TBD. |

Seed3 has twelve direct ADC inputs. Seven normalized, normalled override paths could use seven ADC
channels. Independently sampling all seven pots and all seven CVs would require fourteen channels,
exceeding that direct-input pool and needing an explicitly budgeted alternative. This is a resource
comparison, not adoption of a particular switched-jack, multiplexer, or detector circuit.
See [Seed3 specifications](https://docs.daisy.audio/hardware/Seed3/) and the `pin-budget` workstream.

## Peripheral and physical resource ledger

| Interface | Verified starting point | Required decision / future assignment |
| --- | --- | --- |
| Shared analog control | Six current A0–A5 reads; ADC/GPIO share pins. | Seven channel assignments and any jack-detect resources remain #5; #15/#24 implement conditioning/calibration/filtering within the accepted mapping and response bounds. |
| Optional SDMMC | Pinned libDaisy uses logical D1–D6; only D1–D4 overlap the old rotary. D5 is PD2 and D6 is PC12. | SD inclusion, width/clock/socket, pin conflicts and signal integrity: TBD. Reconcile exact signal-to-pin mapping with board schematic before layout. |
| Preset display | Current indicator is four LEDs. | Technology, digits, bus, addressing/chip-select, scan/refresh timing, GPIO and current budget: TBD. |
| Bypass L/R | One current switch and LED. | Two conditioned gate inputs and two toggles/LEDs. Accepted source priority, voltage bounds and response targets apply; #5/#18 allocate pins, conditioned polarity, exact trip points and source-detection/normaling resources; #29 verifies behavior. |
| Front USB-C | Extend the existing on-Seed device port; the running application can request Daisy DFU over USB serial. | Verify routine preset/firmware updates while mounted, cable/data/shield and VBUS coexistence. Forced BOOT/RESET recovery may use a removed module; front REC/PRESET push is optional under [ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md). Do not reserve unrelated GPIO/USB peripheral pins without a reason. |
| Internal MIDI expansion | [ADR 0004](decisions/0004-midi-expansion-reservation.md) reserves USART1 RX on PB7 / D14 / physical header 15, `MIDI_RX_EXP`, `+3V3_EXP` and `DGND`; no TX. | #55 provides/reviews a DNP keyed 3-pin connector, conditioning and keepouts before #34; #5 must preserve this peripheral/pin while allocating display/SD/controls. #14 budgets 10 mA at digital 3.3 V; #20 validates the 10 × 8 mm PCB zone and 10 mm free Z target. MIDI operation is deferred to #56 and later accepted implementation work. |
| Front SD | The Seed3 provides an SD interface, not the proposed front socket. | New carrier socket/access, power/protection, detection policy and routing: TBD if included. |
| Rack power | New carrier uses rack +/-12 V with a locally generated digital supply; rack +5 V is not required. | Connector/polarity, regulation/protection/current/inrush/heat and USB interaction: TBD. |
| Panel | Seven shared pots, thirteen signal jacks, two toggles/LEDs, indication and USB; SD optional. | HP, depth, component/plug clearance, stack, mounting and cable paths: TBD. Forced recovery may require removal; a front recovery control is not part of the required inventory. |

**Source discrepancy to resolve:** in Seed3 datasheet v2.1.0 printed page 33, the SDMMC trace-length
table reverses the DATA0–DATA3 physical-pin associations relative to Figure 5.1 on that same page.
Figure 5.1 and pinned [`sdmmc.h`](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/per/sdmmc.h) agree on PC8/9/10/11 as
DATA0/1/2/3 (logical D4/3/2/1, physical 5/4/3/2). Do not copy the conflicting table into a netlist;
check the actual Seed3 schematic/pinout and record the resolved mapping and trace-length evidence.

## Internal UART expansion connection

Follow [ADR 0004](decisions/0004-midi-expansion-reservation.md) for the accepted future-only
reservation. This is an internal 3.3 V logic/power connection; it is not a rack or MIDI current-loop
input and has no ±15 V external-jack fault guarantee.

| Expansion contact | Net | Direction / boundary |
| --- | --- | --- |
| 1 | `DGND` | Digital return to the add-on's logic/output side; not a raw MIDI cable-shield connection. |
| 2 | `MIDI_RX_EXP` | Into USART1 RX / PB7 / `seed::D14` / physical Seed header 15 through the #55 conditioning path. Future intent is idle HIGH, 31,250 baud, 8N1. |
| 3 | `+3V3_EXP` | Nominal digital 3.3 V, 10 mA allocation target. #14 selects/qualifies the source and total current; do not use `3V3A` or assume spare Seed-regulator capacity. |

Reserve USART1 for this protocol and PB7 from competing functions, including alternate I2C use.
PB6/`D13` remains free for GPIO/other peripherals; no TX contact or signal is promised. The pinned
MIDI helper defaults to TX_RX, so future firmware must explicitly use an RX-only adaptation.

The first PCB retains the keyed connector footprint, routing, conditioning provision and keepouts;
the connector is DNP by default. The JST SH BM03B-SRSS-TB / SHR-03V-S candidate sets an initial
8 × 6 mm connector zone within a total 10 × 8 mm connector/conditioning zone. A minimum 10 mm
free outward Z target covers mating/extraction/wiring only provisionally; #20 verifies the actual
part, harness, adjacent bodies and access before freeze. Check contact numbering from both mating
views. No front-panel MIDI hole is allocated, including in the mono studies.

Connect only with power off and use no independently powered add-on. #55 defines idle bias,
conditioning, power/injection limits and the prototype check plan; #39 tests continuity, unloaded
idle and loaded rail/powered-off backfeed on the actual carrier. The future add-on must provide
isolated/protected TRS MIDI circuitry; raw rack signals or 5 V logic must not reach this header.
No MIDI event/control priority or shipping support is introduced by this reservation.

## Signal and behavior implementation ledger

| Interface | Nominal musical range / mapping | Allowed design envelope and performance | Fault / unplugged / unpowered behavior |
| --- | --- | --- | --- |
| Six parameter CVs and pots | Accepted mixed voltage families and musical mappings above; patched CV replaces the ignored pot. | Nominal 100 kohm CV inputs; 95% applied gain <=10 ms, EQ/threshold-dB <=20 ms. #15/#24 allocate accuracy, stationary noise, source dependence, ADC margins and implementation. | Current-pot return with smoothing/no pickup; musical endpoint saturation; sustained +/-15 V powered/off/partial-power protection. #15 verifies insertion, injection and recovery. |
| Preset CV/pot | 0 to +5 V, normalized/clamped endpoints, replacement/current-pot return and live startup. #7/#28 define finite `N`, numbering and stable quantization. | Nominal 100 kohm input; 16 steps/s at 62.5 ms is an unmeasured R&D objective. #4/#27/#28 qualify bins and measure activation, dry interval, actual dwell and status latency. | Initial fallback dry; later failure keeps/restores the last working preset with error. Superseded loads cannot publish; return to a still-ready active preset avoids redundant reload. +/-15 V protection and endpoint saturation apply. |
| Audio L/R | Accepted input normaling, 10 Vpp nominal and clean 20 Vpp target. #17 determines independent ADC/DAC volts/dBFS/dBu calibration. | Nominal 100 kohm inputs; total output impedance <=100 ohm into loads >=10 kohm. Accepted dry quality table above; #17 verifies clipping/headroom and all quality targets. | Unpatched source cases above; sustained +/-15 V input fault envelope, including partial power. #17/#14 specify output shorts, overload recovery and power transients. |
| Dry bypass | Skip INPUT GAIN, noise gate, EQ, NAM, IR and OUTPUT; use the selected input source with fixed matching transfer. | 0 dB +/-0.5 dB at 1 kHz and the full quality table require #17 calibration/validation. #27 defines safe temporary dry preparation/handoff and measured bounds. | Dry before the first valid preset; preserve/restore prior good preset on later failure. LED off for dry; OUTPUT=0 never mutes bypass, fallback or handoff. |
| Bypass L/R | Unpatched follows current toggle; patched HIGH requests BYPASS, LOW requests PROCESS. LOW <=1 V, HIGH >=3 V; floating patched cable LOW. | Capture both high/low intervals >=1 ms; audible onset <=2 ms when the requested route is available. Keep commands live during loading and measure dry occupancy separately. #18 derives exact thresholds; #29 verifies timing; toggle debounce and LED latency are separate allocations. | Ignore toggle while patched; removal restores its current position. Initial LOW until qualified HIGH, including already-high boot/insertion. Sustained +/-15 V powered/off/partial-power protection applies; #18/#29 qualify insertion/noise behavior. |
| Rack and USB power | Rack +/-12 V with locally generated digital power; no rack +5 V requirement. | #14/#21 specify qualified rail tolerance, local voltage, current/inrush, regulation noise and thermal budgets. | #14/#21 specify reversal, missing rails, USB-only/rack-only/both, startup and recovery; input fault testing includes partial-power states. |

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
