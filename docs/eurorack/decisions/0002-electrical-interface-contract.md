# Eurorack electrical and control interface contract

- Status: Accepted; downstream engineering allocations and unmeasured targets are identified below.
- Owning issue: [#6](https://github.com/tahoma/t3k-diy-euro/issues/6)
- Date: 2026-11-28
- Decision owner: Tahoma
- Builds on: [ADR 0001: stereo UX](0001-stereo-ux-contract.md)

## Purpose and evidence

Define the musical mappings and measurable electrical interfaces before choosing parts or pins.
The [Seed3 reference audit](../seed3-reference-audit.md) records Rev3 circuit values, ideal transfer
calculations, sources and adaptation needs. The dev kit is also a candidate R&D carrier, as described
in [hardware compatibility](../hardware-compatibility.md). No measurements have been made on a
physical board during this decision. Specification targets below are acceptance work for later issues.

## Accepted: CV voltage families

| Control jack   | Nominal voltage for full control travel | Meaning of 0 V                                         |
| ---            | ---                                     | ---                                                    |
| INPUT GAIN     | 0 to +5 V                               | Minimum input drive                                    |
| OUTPUT         | 0 to +5 V                               | Processed-route mute                                   |
| BASS           | -5 to +5 V                              | Flat                                                   |
| MID            | -5 to +5 V                              | Flat                                                   |
| TREBLE         | -5 to +5 V                              | Flat                                                   |
| GATE threshold | 0 to +5 V                               | Off; the retained off zone is 0-0.1 V                  |
| PRESET         | 0 to +5 V                               | First selector bin; finite catalog/numbering remain #7 |

These are nominal **jack** ranges, separate from the conditioned ADC voltage. A patched CV replaces
the corresponding pot, including at 0 V. There is no user-pot offset, summing, or attenuation while
patched. Physical pot travel covers the same musical parameter range as its associated CV family;
the pot's internal voltage range and conditioner are circuit choices in #15.

The mixed families were selected over uniform 0-5 V or uniform -5/+5 V. They give EQ a directly usable
flat 0 V while preserving a unipolar minimum-to-maximum range for gain, threshold and discrete selection.

## Accepted: audio operating level and headroom

- Stereo audio nominal level: **10 Vpp**, or +/-5 V for a centered waveform.
- Clean input and output design target: **20 Vpp**, or +/-10 V for a centered waveform.
- This gives `20*log10(20/10) = 6.0206 dB` of headroom above the nominal level.
- Fixed dry-route gain must match input to output independently of all user parameters. Accepted
  gain tolerance, frequency response, loading and noise targets are specified below; measured
  ADC/DAC full-scale calibration and component implementation remain #17 work. Matching dry gain
  does not imply an analog relay path.

These are jack-level targets for the new carrier. Confirm achievable output swing at the minimum
qualified supply rails and specified load in #14/#17. Preserve independent ADC and DAC calibration
constants, including hardware mode, analog transfer and tolerances. A reference amplifier ratio or
an absolute-maximum input rating does not establish converter full scale.

## Accepted: rack power

The module operates from rack **+12 V, ground and -12 V**, with digital power generated locally.
It must not require the optional rack +5 V rail. Supply topology, Seed VIN operating target,
connector implementation, current/inrush/thermal budgets, USB coexistence and protection are owned
by #14/#21 and must be recorded before circuit integration.

## Accepted: retain the initial musical ranges

Use the pedal's initial gain/EQ/threshold ranges with the new jack voltage families. Define `p` as
calibrated pot travel from 0 to 1. Define `u = clamp(V/5 V, 0, 1)` for unipolar CV, and
`b = clamp(V/5 V, -1, 1)` for bipolar EQ CV. An unpatched pot supplies `u=p` or `b=2p-1`.
Linear electrical pot travel and these software laws separate taper from the actual pot resistance.

| Parameter      | Mapping                                                                        | Endpoints / reference                                                     |
| ---            | ---                                                                            | ---                                                                       |
| INPUT GAIN     | Linear amplitude `g=2u`                                                        | 0 drive at 0 V; unity at 2.5 V/mid travel; x2 (+6.0206 dB) at 5 V         |
| OUTPUT         | Linear amplitude `g=u`                                                         | Processed mute at 0 V; x0.5 (-6.0206 dB) at 2.5 V; unity at 5 V           |
| BASS           | Gain `20b` dB                                                                  | -20 to +20 dB; 0 V/mid travel flat                                        |
| MID            | Gain `15b` dB                                                                  | -15 to +15 dB; 0 V/mid travel flat                                        |
| TREBLE         | Gain `10b` dB                                                                  | -10 to +10 dB; 0 V/mid travel flat                                        |
| GATE threshold | Off for `u<=0.02`; otherwise `T=-80+50u`, detector-power threshold `10^(T/10)` | 0-0.1 V/off zone; first active threshold approaches -79 dB; -30 dB at 5 V |
| PRESET         | Normalized `u`, then stable discrete quantization                              | Lowest bin at 0 V; highest at 5 V; finite `N` and numbering remain #7     |

The GATE law preserves the legacy numeric power convention: filtered normalized `x*x` is compared
against the threshold, so a full-scale sine has mean-square 0.5 (-3.0103 dB on that detector scale).
Do not substitute amplitude conversion `10^(T/20)` for its power threshold or label the scale as a
full-scale-sine RMS reference without converting it. Input jack/ADC calibration and this convention
must be included when deriving a threshold in volts/dBu. The linked gate observes eligible
processing-channel audio before INPUT GAIN; dry routes remain ungated. Its detector combination
and opening/hold/closing timing remain #23 implementation details.

INPUT is DSP drive after the ADC; reducing it cannot recover a clipped analog/ADC input. INPUT=0
does not require clearing existing DSP tails. OUTPUT=0 mutes processed audio and does not mute dry
bypass, startup fallback, or temporary preset handoff. Clamp normalized endpoints after calibration;
raw ADC floats need not ever equal exactly 1.0.

## Accepted: sequencer-driven bypass gates

Treat both bypass jacks as sequencer-capable held-gate inputs. The design target is reliable capture
of each high **and** low interval of at least **1 ms**, preserving both transitions, with the requested
route beginning its audible response within **2 ms** when that route is available. HIGH requests dry,
which is available once audio I/O is running. LOW requests processing; if no engine is ready or an
exclusive dry handoff is active, retain the live PROCESS command and follow ADR 0001's dry fallback.
Return to processing within 2 ms once that route becomes available and is still requested. Capture
and command resolution remain responsive throughout loading; do not replay stale gate events after
recovery. This is a target for #18/#29 to
measure together with transition shaping; it is not a measured dev-kit capability.

Do not debounce external gates using the pedal's mechanical-switch filter or collapse both edges
into one sampled final level. Timestamping/queueing or other implementation choices must preserve
bounded work and the accepted held-level behavior. Mechanical toggle debounce is specified separately.

PRESET CV must also be tested with sequencer-held voltages. It selects the shared stereo preset;
qualification latency, preparation/activation latency, useful processed dwell and temporary-dry
duration need separate budgets. Fast bypass response does not establish fast preset loading.

## Accepted: parameter response and preset-sequencer objective

| Control              | End-to-end design target                                                                                                            |
| ---                  | ---                                                                                                                                 |
| INPUT/OUTPUT         | Applied amplitude gain reaches 95% of a commanded step within 10 ms                                                                 |
| BASS/MID/TREBLE      | Applied dB setting reaches 95% of a commanded step within 20 ms                                                                     |
| Noise-gate threshold | Applied threshold setting in its dB convention reaches 95% of a step within 20 ms; off endpoint also takes effect within that bound |
| Preset sequencing    | R&D objective: 16 stable voltage steps/s, each held for 62.5 ms                                                                     |

The continuous-control targets include conditioning, ADC acquisition, publication and smoothing
from a valid settled voltage at the jack to the applied parameter. They are envelope/LFO targets;
audio-rate parameter modulation is outside the v1 requirement. Noise-gate detector envelope,
attack/hold/release, audible output waveforms and preset activation have different timing.
For reference, a one-pole time constant is not its settling time: `t95=ln(20)*tau`, before adding
acquisition/publication delay. Preserve the explicit mute/off endpoints after conditioning.

The 62.5 ms preset period is an R&D objective, not a measured per-step playback guarantee.
#4/#27/#28 must measure the whole CV-to-active path: conditioning/acquisition, stable-bin
qualification, storage/validation/model setup/prewarm, coherent publication and any dry handoff.
Report actual processed dwell and superseded/skipped steps. A display/index change is not activation.
Do not infer a guaranteed loader deadline or minimum processed dwell from step duration alone.

Retain latest-stable-request behavior under faster traffic. If every preparation is superseded,
report that the previous preset may remain until a request is held longer; do not queue playback
of old steps. Cancellations must not extend a dry interval indefinitely. Test cold loads, warm
cache hits/misses, alternating small working sets and arbitrary catalog jumps separately, recording
CPU/memory costs. Prepared-state caching is an investigation, not an adopted architecture.
Concurrent bypass sequencing must keep its edge-capture/command-resolution contract during all
preset work. Measure the 2 ms audible response with a ready engine and distinguishable dry/processed
test routes; record preset-induced dry occupancy separately. Unavailable processing cannot satisfy
an audible PROCESS transition merely by changing a status bit.

## Accepted: gate voltage compatibility

- Guaranteed LOW: at or below **+1 V**; guaranteed HIGH: at or above **+3 V** through the normal
  supported high levels of 3.3, 5, 8, 10 and 12 V.
- Provide explicit hysteresis with actual rising/falling thresholds between the guaranteed bounds.
  #18 documents thresholds/tolerances and confirms no chatter for the specified noise/edge tests.
- Within the hysteresis region retain the last qualified state. Initialize LOW until a qualified
  HIGH is present; a valid HIGH already present at boot/insertion requires no new edge.
- A patched cable with a floating far end is biased LOW. It still owns the channel, so it requests
  PROCESS regardless of the panel toggle. An unplugged jack restores the current toggle instead.
- Conditioned GPIO polarity may be inverted electrically; the logical interface is always
  HIGH=BYPASS and LOW=PROCESS. Gate voltages are referenced to the module signal ground.

## Accepted: loading, overrange and fault envelope

| Interface                                    | Design/test requirement                                                                                                             |
| ---                                          | ---                                                                                                                                 |
| Audio and parameter/preset CV inputs         | Nominal 100 kohm input impedance; characterize tolerance and source-impedance dependence                                            |
| Audio outputs                                | Total source impedance <=100 ohm; rated load >=10 kohm; verify the complete driver, series resistance and tolerances                |
| Audio/CV/bypass-gate inputs                  | Tolerate sustained -15 to +15 V patching, powered and unpowered; include partially powered USB/rack states                          |
| Parameter/preset CV outside its musical span | Saturate to the nearest valid endpoint; do not wrap, become non-finite, or switch source ownership                                  |
| Unpowered/partially powered interfaces       | No damage or unintended operation/back-powering; document pin/rail injection, leakage and rail rise against actual component limits |

The 100 kΩ row records the original baseline. [#7](https://github.com/tahoma/t3k-diy-euro/issues/7)
and [#15](https://github.com/tahoma/t3k-diy-euro/issues/15) specify a PRESET-only prototype with
a buffered 2.2 MΩ nominal input and a 4.0 µA settled jack-current limit across powered operating
conditions. Prototype measurements inform the production impedance.

Normal audio remains within the accepted clean 20 Vpp target. The +/-15 V envelope is survivability,
not linear audio operation or a wider parameter range. #15/#17/#18 must demonstrate protection,
recovery and device pin limits; software saturation is not electrical protection. Include insertion
transients, both polarities, all required inputs driven together, and recovery to ordinary operation.
Output short/load protection and power sequencing remain #17/#14 implementation work.

## Accepted: dry-path audio quality targets

Use the powered digital dry route, which ignores all user parameters. Measure both inputs patched
to prevent intentional LEFT-to-RIGHT normaling from being counted as crosstalk. Use equal 10 kohm
output loads and a low-impedance signal source; record actual source/load impedances and rail values.
Intentional NAM distortion, EQ and noise-gate operation are excluded from these dry-path measurements.

| Property           | Design target / condition                                                                                                                                   |
| ---                | ---                                                                                                                                                         |
| Fixed dry gain     | 0 dB +/-0.5 dB at 1 kHz                                                                                                                                     |
| L/R gain mismatch  | <=0.2 dB at 1 kHz with equal input amplitudes and output loads                                                                                              |
| Frequency response | 20 Hz-20 kHz within +/-1 dB relative to 1 kHz                                                                                                               |
| THD+N              | <=0.1% at 1 kHz, 10 Vpp input, into 10 kohm                                                                                                                 |
| Idle output noise  | <=-80 dBu RMS, 20 Hz-20 kHz unweighted; both input jacks connected and terminated in 100 ohm, outputs loaded in 10 kohm                                     |
| Crosstalk          | <=-70 dB at 1 kHz; drive one input at 10 Vpp, terminate the other in 100 ohm; compare quiet-channel output to driven-channel output; repeat both directions |
| Audio coupling     | AC-coupled audio through the Seed3 codec path; parameter/preset CV and bypass gates are DC-coupled                                                          |

For a sine, 10 Vpp is 3.5355 Vrms (about +13.18 dBu), and 20 Vpp is 7.0711 Vrms
(about +19.20 dBu), using 0 dBu = 0.775 Vrms. These are jack levels, not assumed codec
full-scale constants. #17 measures ADC and DAC full scale independently, verifies hardware mode
and headroom, and records the resulting calibrated volts/dBFS/dBu mappings. Qualify clean 20 Vpp
operation separately from the nominal-level THD+N test, including gain compression/clipping and
minimum-rail output swing under load. Power rail tolerance must be fixed with #14 before that test.

## Downstream allocations and open component-dependent values

These entries have named owners and explicit status; they do not silently become product defaults.

| Detail                                                                                                            | Status and owner                                                                                                                                                                                                                                                 |
| ---                                                                                                               | ---                                                                                                                                                                                                                                                              |
| ADC rail margins, input impedance tolerance, calibration error, stationary noise and source-impedance budget      | #7 records the error/noise allocation and supporting reference/component estimates before accepting N; #15/#24 validate/refine it through circuit and firmware work. Characterize at least 0/100 ohm/1 kohm source resistance; record gate input loading in #18. |
| Preset-bin qualification deadline                                                                                 | Initial R&D allocation proposed: <=10 ms from a valid settled CV step to accepted request; #4/#28 must accept/refine this with the 62.5 ms sequence measurements.                                                                                                |
| Preset request-to-active, maximum dry interval, processed dwell and supported sequence rate                       | #4/#27 measure and publish per processing/storage/cache profile; 16 steps/s remains the R&D objective.                                                                                                                                                           |
| Rack voltage tolerance, connector, local supply voltage, current/inrush/thermal budgets and USB-only capabilities | #14/#21 specify before circuit integration. Initial rail test-window proposal: +/-12 V with +/-5% magnitude tolerance; this is a proposed module envelope, not a universal rack standard.                                                                        |
| Exact gate trip points/hysteresis and conditioning                                                                | #18 derives component-dependent values inside the accepted LOW/HIGH bounds; #29 verifies timing, pulse preservation and route-derived LEDs.                                                                                                                      |
| Mechanical-toggle debounce and LED update latency                                                                 | #18/#29 specify separately from the fast external-gate contract.                                                                                                                                                                                                 |
| Startup/rail-valid qualification and power transients                                                             | #14/#17/#24/#39 define acquisition validity and safe sequencing; initialize from live sources, not zero-filled ADC buffers or nonzero-voltage cable detection.                                                                                                   |
| Display and optional SD electrical requirements                                                                   | #8/#19 and #9/#22 own selected devices/interfaces and budgets; their pins and power remain unassigned here.                                                                                                                                                      |

## Ownership and acceptance

- #5 owns exact Seed pins/resources; this decision does not allocate pins or select a multiplexer.
- #15/#16 own protected pot/CV cells and replication; #24 owns calibrated mappings/conditioning.
- #17 owns complete stereo analog paths and measured ADC/DAC/dry calibration; #23 owns DSP routing
  and the approved linked noise gate.
- #18/#29 own conditioned bypass hardware, timing, state and effective-route LEDs.
- #7/#28 own finite preset capacity/IDs and stable quantization; #27 owns bounded transactional
  preparation/publication, recoverable prior state and measured dry-handoff limits.
- #8/#19/#30 own display electrical requirements and implementation; #20 owns the panel.
- #14/#21 own power, front USB and recovery; #9 owns optional SD inclusion.

Acceptance of #6 requires one consistent interface table with units, nominal versus fault/test
envelopes, startup/patch behavior and explicit owners for remaining component-dependent details.
It does not require completing downstream circuit builds or claiming hardware tests have passed.
