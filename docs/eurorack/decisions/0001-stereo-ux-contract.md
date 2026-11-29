# Stereo control and audio behavior contract

- Status: Accepted
- Owning issue: [#2](https://github.com/tahoma/t3k-diy-euro/issues/2)
- Date: 2026-11-28
- Decision owner: Tahoma
- Supersedes: None
- Partially superseded by: [ADR 0008](0008-61-preset-push-encoder.md) for PRESET selector, count and manual startup/return policy.

## Problem and constraints

The module has six shared parameter pot/CV pairs and, under ADR 0008, one shared PRESET push encoder/CV selector,
true left/right audio paths, and two independent bypass controls. This record defines observable
behavior before the electrical and firmware implementations are selected. It does not assign
pins, component values, electrical limits, display parts, storage capacity, or processing profiles.
The current pedal firmware does not implement this module contract.

## Accepted: shared pot/CV source ownership

This table now applies independently to INPUT GAIN, OUTPUT, BASS, MID, TREBLE and GATE.
ADR 0008 replaces the original PRESET pot with a push encoder and required CV-presence detection.
The resulting value is shared across the stereo pair; bypass determines whether a parameter
affects a given channel's audible route.

| CV jack state                | Source                               | Role of panel pot                           |
| ---                          | ---                                  | ---                                         |
| Unpatched                    | Current pot position                 | Active                                      |
| Patched, including valid 0 V | External CV                          | Ignored; no offset, attenuation, or summing |
| Cable removed                | Current pot position, with smoothing | Returns without pickup/crossing requirement |

Insertion transfers ownership to CV; removal transfers it to the pot's position at that time,
including movement made while patched. Smoothing limits abrupt changes; it does not hold the old
source until the pot crosses its value. PRESET keeps patched-CV priority, including 0 V, but
its turn-to-browse/short-push-load, restore-manual startup and active-preset retention on CV removal
follow ADR 0008. Encoder turns/pushes are ignored while CV is patched. Exact filtering,
settling, voltage ranges, mappings, and clipping policies belong to
[#6](https://github.com/tahoma/t3k-diy-euro/issues/6) and
[#24](https://github.com/tahoma/t3k-diy-euro/issues/24); selector conditioning belongs to
[#28](https://github.com/tahoma/t3k-diy-euro/issues/28). No voltage-based cable-presence heuristic
may reinterpret a valid patched zero as the pot source. For the six parameter pairs, this contract permits switched-jack source
selection without independently digitizing both sources or a separate presence GPIO. PRESET instead
requires qualified D26 insertion detection under ADR 0008.

## Accepted: audio input normaling

`L` and `R` below are the two patched signals; `0` means silence at an unpatched input.

| LEFT/MONO jack | RIGHT jack | Left processing input | Right processing input |
| ---            | ---        | ---                   | ---                    |
| Unpatched      | Unpatched  | 0                     | 0                      |
| Patched        | Unpatched  | L                     | L                      |
| Unpatched      | Patched    | 0                     | R                      |
| Patched        | Patched    | L                     | R                      |

The LEFT-to-RIGHT normal is an intentional input connection for mono sources. Each input then
enters its own processing/bypass path; outputting one computed mono result twice does not implement
this requirement. Both outputs remain separate, even with only one input patched. There is no
automatic summing to the left output when the right output is unused. Circuit implementation,
normal-contact behavior, unpatched-input bias/noise, and jack calibration belong to
[#6](https://github.com/tahoma/t3k-diy-euro/issues/6) and
[#17](https://github.com/tahoma/t3k-diy-euro/issues/17).

The table specifies input sources, not an instruction to erase existing DSP tails/state when an
input is unplugged. Neither channel's dry route may use the other channel's processed output.

## Accepted: per-channel bypass source priority

Each channel has a maintained panel toggle and an overriding **gate** input. A short pulse bypasses
only while high; it does not latch a new state. In this table, `BYPASS` and `PROCESS` describe the
requested audio mode. Preset readiness determines whether requested processing is available;
the routing table below distinguishes the command from the effective route.

| Jack state    | Panel toggle | Requested mode |
| ---           | ---          | ---            |
| Unpatched     | PROCESS      | PROCESS        |
| Unpatched     | BYPASS       | BYPASS         |
| Patched, low  | Either       | PROCESS        |
| Patched, high | Either       | BYPASS         |

- Apply this table independently to left and right. Changing one bypass control does not change
  the other channel or the shared preset/control values.
- While patched, the panel toggle has no effect on the requested mode. Unplugging restores its
  **current physical position**, including any movement made while the gate owned the channel.
- A gate already high at power-up or on insertion requests bypass once the input is valid; a fresh
  rising edge is unnecessary. Source/level resolution, rather than event order, resolves simultaneous
  toggle and gate changes.
- A valid low gate is an external PROCESS command, not an unplugged jack. The circuit must implement
  the source priority even when the patched signal is 0 V. Do not infer cable presence from voltage.
- Electrical high/low thresholds, hysteresis, debounce, minimum useful pulse duration, response
  latency, insertion transients, and abnormal/unpowered behavior belong to
  [#6](https://github.com/tahoma/t3k-diy-euro/issues/6),
  [#18](https://github.com/tahoma/t3k-diy-euro/issues/18), and
  [#29](https://github.com/tahoma/t3k-diy-euro/issues/29).

## Accepted: dry bypass ignores parameter controls

For each channel, commanded bypass routes its corresponding normalled input through the digital
audio path without INPUT GAIN, noise gate, NAM, IR, EQ, or OUTPUT pot/CV gain. The shared controls
continue to update and affect any channel that is processing; they do not modify dry bypass audio.
OUTPUT at zero therefore silences a processing channel but **does not silence a bypassed channel**.
Toggling bypass may change level when the processed route has a different gain.

This is digital dry bypass through the powered codec/carrier, not a relay or a promise of
power-off signal continuity. The intended dry route has no user-controlled gain; exact jack-to-jack
gain, headroom, latency, calibration, and transition measurements must be specified in
[#6](https://github.com/tahoma/t3k-diy-euro/issues/6) and verified in
[#17](https://github.com/tahoma/t3k-diy-euro/issues/17),
[#23](https://github.com/tahoma/t3k-diy-euro/issues/23), and
[#29](https://github.com/tahoma/t3k-diy-euro/issues/29).

Continue tracking shared controls during bypass; returning to processing uses their current smoothed
values. Fixed input/output calibration compensation is distinct from OUTPUT attenuation. Transition
handling must not quietly reapply OUTPUT gain to the dry route to hide a processed-to-dry level change.

## Accepted: startup, loading, and failure behavior

Once control inputs are valid and settled, startup requests the **live PRESET CV** when patched.
ADR 0008 replaces the absolute preset pot: unpatched startup requests the last successful manual
selection, defaulting to preset 1 only when no valid saved identity exists. An unavailable saved
slot follows the failure policy without silently searching for another slot. Persistence storage/
write policy remains unimplemented and requires explicit ownership. Other controls
and both bypass sources also follow their live
physical states; there is no restored hidden bypass latch. Before controls/audio I/O are valid,
initialization must prevent uncontrolled output; exact startup sequencing and power-transient
limits belong to [#6](https://github.com/tahoma/t3k-diy-euro/issues/6) and
[#39](https://github.com/tahoma/t3k-diy-euro/issues/39).

Once audio I/O is operating, apply this routing table independently to each channel. `Ready`
means a successfully prepared and published shared stereo preset, not merely a readable catalog
entry. Dry means the parameter-independent route defined above, including ignoring OUTPUT.

| Bypass command | Active preset        | Required exclusive handoff | Effective route                                       |
| ---            | ---                  | ---                        | ---                                                   |
| BYPASS         | Ready or unavailable | Either                     | Dry corresponding normalled input                     |
| PROCESS        | Ready                | No                         | Corresponding channel's processed signal              |
| PROCESS        | Ready                | Yes                        | Dry corresponding normalled input (temporary handoff) |
| PROCESS        | None ready           | Either                     | Dry corresponding normalled input (fallback)          |

The previous preset remains the last published/committed identity during temporary dry handoff;
it must be recoverable until replacement succeeds. Active identity does not imply uninterrupted
processed audibility while this separate transition state is present.

- While a new candidate prepares, retain the previously active preset as the committed/recoverable
  preset. Its processing may temporarily yield to the bounded dry handoff defined below; retention
  does not promise uninterrupted processed audio. An empty, missing, corrupt,
  or incompatible candidate does not overwrite a working preset. Report failure separately from
  the active identity. With no previous valid preset, continue dry fallback and show the error.
- A successful publication changes the shared preset for **both** channels coherently, including
  a currently bypassed channel. Unbypassing uses the current shared preset, not an older one.
- Loading, failure, and publication do not reset either bypass command. Continue accepting bypass
  and shared control changes during loading. A preset cannot force a gated channel into processing.
- A selected-but-unavailable preset remains the requested identity; do not silently select a
  neighboring valid slot. Empty/catalog identity rules remain owned by
  [#7](https://github.com/tahoma/t3k-diy-euro/issues/7).

The loader's publication/lifetime mechanism belongs to
[#27](https://github.com/tahoma/t3k-diy-euro/issues/27). The retained-active behavior is a required
outcome, not permission to mutate its live DSP state while preparing a replacement or an assumption
that two complete engine allocations fit the hardware.

## Accepted: latest stable preset request wins

PRESET is a discrete control of a bounded catalog, not an audio-rate modulation promise. After
quantization and stability conditioning, the latest request replaces older pending requests.
Maintain bounded work and suppress redundant requests; do not queue playback of every crossed slot.

| Sequence                                               | Required observable outcome                                                                                            |
| ---                                                    | ---                                                                                                                    |
| A active, B requested and preparing                    | Retain A as committed/recoverable; any necessary exclusive handoff uses bounded dry audio                              |
| C becomes the latest stable request before B publishes | B must not become processed/active; retain A as committed/recoverable until C publishes, allowing required dry handoff |
| Return to A while B prepares                           | Retain/resume A; do not publish B or restart A unnecessarily                                                           |
| Latest candidate fails                                 | Retain the last valid active preset; indicate the failed requested identity                                            |
| No active preset, candidate pending or failed          | Continue dry fallback                                                                                                  |
| New request arrives after B has already published      | B is legitimately active; handle the new request normally                                                              |

Do not promise instantaneous cancellation of storage/preparation work. A superseded candidate may
finish internal cleanup, but a stale result must not publish. Recheck request identity/generation
at publication. Any required transition follows the dry-through handoff policy below.
Failure of the latest request must not resurrect an abandoned intermediate candidate.

Requested, preparing, active, and failed are distinct semantic states. Do not indicate a preset as
active before the audio engine has adopted it. If A is active while C prepares or fails, preserve A's
active identity and make C's pending/failed identity distinguishable. Exact numeric slot IDs, finite
capacity `N`, and catalog holes belong to [#7](https://github.com/tahoma/t3k-diy-euro/issues/7);
display hardware and actual status presentation belong to
[#8](https://github.com/tahoma/t3k-diy-euro/issues/8). Thresholds, dwell/hysteresis, response limits,
and measured selection reliability belong to [#6](https://github.com/tahoma/t3k-diy-euro/issues/6),
[#24](https://github.com/tahoma/t3k-diy-euro/issues/24), and
[#28](https://github.com/tahoma/t3k-diy-euro/issues/28).

## Accepted: processing LEDs

Each channel LED is **lit while processing** and **off while dry/bypassed**, including dry startup
fallback and any temporary dry preset handoff. It follows the effective audio route, not merely
the toggle position or low gate command. A failed first load cannot light the LED as if DSP were
available. A failed later load that retains a working processing route leaves that channel's LED lit;
the preset indicator communicates the load error separately.

Silence caused by the noise gate or OUTPUT at zero is still a processing route and does not turn
the processing LED off. Indicator update latency and transition synchronization belong to
[#29](https://github.com/tahoma/t3k-diy-euro/issues/29). Do not overload this binary indication with
clipping/error patterns that falsely imply a route change; any additional indication needs an
unambiguous scheme in [#8](https://github.com/tahoma/t3k-diy-euro/issues/8) and #29.

## Accepted: linked stereo noise gate

The shared GATE control sets a linked noise gate for the channels **currently processing**. When both
channels process, use a common gate decision/gain envelope to open/close them together and preserve
their stereo relationship. With only one channel processing, that channel controls the detector;
the bypassed channel must not hold the processing channel's gate open. Bypassed audio remains ungated.
With neither channel processing, the linked gate has no audible effect.

This is a deliberate shared control/envelope, not shared audio/model history. NAM state, EQ filters,
convolution delay lines, and channel sample buffers remain independent; do not mix the channels'
audio signals. Detector combination, attack/release/hold, calibration and gate/bypass re-entry
transitions belong to [#6](https://github.com/tahoma/t3k-diy-euro/issues/6) and
[#23](https://github.com/tahoma/t3k-diy-euro/issues/23). They must satisfy the linked behavior without
cross-channel nonlinear/filter/convolver state leakage.

Gate membership means channels eligible for the processing route, not channels whose gate is
already open or whose signal is nonzero. Closing the gate or setting OUTPUT to zero must not remove
a channel from its own detector. A channel on a dry handoff/fallback route is not currently processing.

## Accepted: dry-through preset handoff

Follow the pedal's audible policy: a required handoff may temporarily use dry audio rather than an
intentional silent interval. Do not promise gapless crossfades or introduce a deliberate mute as the
default. Keep the committed preset processing where safe and within the measured budget; if
preparation or activation needs exclusive engine access, use the corresponding normalled dry inputs
for that bounded interval while preserving the last working preset for recovery. For a
channel already bypassed, remain dry throughout. LEDs follow the actual route; preset status also
distinguishes the transition from successful activation.

The temporary dry path follows this module's accepted dry policy and **ignores OUTPUT**, unlike the
pedal's inherited dry route. OUTPUT at zero does not mute startup, handoff, or no-valid-preset fallback
dry audio. Consequently, handoff may temporarily change level if the processing route is attenuated.
Avoidable clicks need transition conditioning; exact technique, maximum dry
duration, latency and measurable artifact limits belong to
[#4](https://github.com/tahoma/t3k-diy-euro/issues/4),
[#6](https://github.com/tahoma/t3k-diy-euro/issues/6), and
[#27](https://github.com/tahoma/t3k-diy-euro/issues/27).

Preserve the last valid preset so it can resume after failed activation. A stale candidate cannot
publish during the dry handoff. Coherent publication, rollback, resource lifetime and exclusive
access require an explicit ownership protocol; **the inherited 3 ms delay is not that protocol**.
If measurements cannot satisfy these outcomes with a supported stereo profile, #4/#27 must bring
back a concrete tradeoff for review rather than silently changing the routing or failure policy.

## Downstream decision owners

These issues supply the remaining implementation detail; this record does not choose values or
parts on their behalf. Their electrical/performance choices must preserve the accepted behavior.

| Remaining detail                                                                                    | Owning issue(s)                                                                                                                                                         | Required handoff                                                                                        |
| ---                                                                                                 | ---                                                                                                                                                                     | ---                                                                                                     |
| CV/pot ranges, mappings, taper, endpoint/saturation behavior and calibration                        | [#6](https://github.com/tahoma/t3k-diy-euro/issues/6)                                                                                                                   | Per-control units/ranges, tolerances, fault envelope and measurable bandwidth                           |
| ADC resources and source selection/normal contacts                                                  | [#5](https://github.com/tahoma/t3k-diy-euro/issues/5), [#15](https://github.com/tahoma/t3k-diy-euro/issues/15), [#24](https://github.com/tahoma/t3k-diy-euro/issues/24) | Budgeted circuit/pins and settling/smoothing without zero-voltage presence inference                    |
| Audio levels, fixed dry calibration, jack normals, latency/headroom and power transients            | [#6](https://github.com/tahoma/t3k-diy-euro/issues/6), [#17](https://github.com/tahoma/t3k-diy-euro/issues/17), [#39](https://github.com/tahoma/t3k-diy-euro/issues/39) | Protected carrier and measured normal/dry/processed routing                                             |
| Gate thresholds, bias of floating patched cables, pulse response, debounce and insertion transients | [#6](https://github.com/tahoma/t3k-diy-euro/issues/6), [#18](https://github.com/tahoma/t3k-diy-euro/issues/18), [#29](https://github.com/tahoma/t3k-diy-euro/issues/29) | Minimum supported high/low duration, latency, stable source priority and transition artifacts           |
| Preset capacity, identities/numbering, holes, storage/format compatibility and bank changes         | [#7](https://github.com/tahoma/t3k-diy-euro/issues/7)                                                                                                                   | ADR 0008 fixes 61 stable slots; complete payload/compatibility and absent/corrupt/incompatible outcomes |
| Selection quantization, hysteresis/dwell, smoothing and measurable request-rate limits              | [#6](https://github.com/tahoma/t3k-diy-euro/issues/6), [#28](https://github.com/tahoma/t3k-diy-euro/issues/28)                                                          | Stable/reachable bins and documented response, without an audio-rate promise                            |
| Transaction publication/cancellation/lifetime, retry policy and transition implementation           | [#4](https://github.com/tahoma/t3k-diy-euro/issues/4), [#27](https://github.com/tahoma/t3k-diy-euro/issues/27)                                                          | Measured CPU/RAM and transition bounds; no stale publication or unbounded retries                       |
| Display digits/technology, exact status patterns, simultaneous active/request/error presentation    | [#8](https://github.com/tahoma/t3k-diy-euro/issues/8)                                                                                                                   | State-to-indication table preserving active versus pending/failed identities                            |
| Noise-gate detector/envelope, DSP tails, and supported stereo profiles                              | [#4](https://github.com/tahoma/t3k-diy-euro/issues/4), [#23](https://github.com/tahoma/t3k-diy-euro/issues/23)                                                          | Documented routing/state and measured response for supported profiles                                   |
| Panel layout/legends, front USB/recovery and optional SD                                            | [#20](https://github.com/tahoma/t3k-diy-euro/issues/20), [#21](https://github.com/tahoma/t3k-diy-euro/issues/21), [#9](https://github.com/tahoma/t3k-diy-euro/issues/9) | Unambiguous pot/CV and gate/bypass associations, accessible connectors and explicit SD decision         |

## Evidence and alternatives

Tahoma selected held-gate override during issue #2 review on 2026-11-28. Rising-edge toggle latching
was the alternative considered. Gate override keeps the external level authoritative and restores
the maintained toggle on removal without a persistent hidden latch.

During the same review, Tahoma accepted LEFT/MONO-to-RIGHT input normaling and immediate return to
the current pot with smoothing instead of pickup. Tahoma selected dry bypass that ignores OUTPUT
over the alternative of retaining master output gain in both routes. This preserves a dry route
independent of parameter settings, with the explicit volume-change consequence described above.

Tahoma also accepted startup following the live selector, dry fallback before any preset is ready,
retaining the last working preset on a later load failure, and skipping superseded requests in
favor of the latest stable selection. Remembering the previous selection, muting before the first
valid preset, and briefly activating superseded candidates were the alternatives considered.

Tahoma chose processing-lit LEDs and a linked gate across the currently processing channels.
The alternatives were dry-lit LEDs and independent gates sharing only the threshold. Tahoma directed
preset changes to follow the pedal's existing audible behavior. `SwitchToPreset` at the source
revision below clears `model_loaded`, waits 3 ms, then calls `LoadPreset` (including prewarm).
`AudioCallback` passes dry audio while the flag is false. That is a dry interval lasting the wait
**plus** loading/prewarm, not a measured 3 ms total, intentional silence, or a crossfade. The new
contract preserves dry-through behavior while replacing unsafe synchronization and retaining the
other accepted stereo/failure/OUTPUT requirements.

The inherited firmware at `6aaf48394b77b9a7256f93b7abd2f0f91b2628e2` has a single
`effect_active` latch and left-input duplication in `AudioCallback`; it is evidence of the starting
point, not validation of the new stereo behavior. No physical-device validation has been performed.

## Follow-up and acceptance

These scenarios are review/implementation acceptance cases, not claims of completed hardware tests:

| Scenario                                                             | Required result                                                                                                                | Verification owner |
| ---                                                                  | ---                                                                                                                            | ---                |
| Patch valid 0 V CV, move pot, then unplug                            | CV owns the control at zero; unpatch resumes the actual pot with smoothing and no pickup                                       | #15/#24/#28        |
| Both audio inputs patched; then remove RIGHT                         | Independent L/R sources become L/L input normaling before separate DSP; neither processed output is copied                     | #17/#23            |
| Gate high at startup, pulse, toggle moved while patched, then unplug | Resolve the held level; no latch; current toggle wins after removal; opposite channel unchanged                                | #18/#29            |
| OUTPUT zero, first channel processing and second bypassed            | First is silent with LED on; second remains dry with LED off                                                                   | #23/#29            |
| No valid startup preset                                              | Both channels use normalled dry sources, ignoring OUTPUT; LEDs off; no false active preset                                     | #27/#28/#30        |
| A committed, B preparing, C supersedes B                             | Retain A's identity/recoverability; B never publishes; any necessary exclusive interval is bounded dry                         | #27/#28            |
| C fails after exclusive preparation                                  | Restore/resume A as needed; keep requested C failure distinguishable; LEDs follow the recovered route                          | #27/#30            |
| Return to A while B prepares                                         | Cancel B; avoid redundant reload while A is still ready, but permit necessary restoration after exclusive work                 | #27/#28            |
| Hot bypassed RIGHT, quiet processing LEFT                            | RIGHT stays ungated and cannot hold LEFT's detector open                                                                       | #23/#29            |
| Both processing with opposite-polarity signals                       | Linked detection does not lose both channels through cancellation; a closed gate remains in processing membership with LEDs on | #23                |
| Sustained rapid requests during handoff                              | Bounded request/retry work and documented handoff bound; new requests cannot cause indefinite dry output                       | #4/#27/#28         |

Update [requirements](../requirements.md),
[interfaces](../interfaces.md), [architecture](../architecture.md), and affected issue acceptance
criteria together. Hardware and firmware must use the same tables. Host tests can verify the
behavioral model; electrical thresholds, audio artifacts, and target timing require later measured
acceptance on identified hardware.
