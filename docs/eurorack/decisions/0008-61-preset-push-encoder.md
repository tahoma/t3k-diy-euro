# Adopt 61 preset slots with a push encoder and semitone CV addressing

- Status: Accepted v1 selector hardware, catalog/CV map and manual behavior; engineering implementation and qualification pending
- Owning issue: [#7](https://github.com/tahoma/t3k-diy-euro/issues/7)
- Resource allocation: [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)
- Date: 2026-11-28
- Decision owner: Tahoma
- Partially supersedes: [ADR 0001](0001-stereo-ux-contract.md) for the PRESET pot/current-pot-return contract; [ADR 0005](0005-seed3-resource-allocation.md) for encoder/PRESET-presence allocation and all-presence-deferred wording; [ADR 0007](0007-encoder-option-and-spi-pin-preference.md) for conditional encoder adoption and its GPIO counts
- Preserves: [ADR 0002](0002-electrical-interface-contract.md) voltage/response targets, [ADR 0003](0003-front-usb-updates-and-service-recovery.md) update/recovery workflow, [ADR 0004](0004-midi-expansion-reservation.md) MIDI reservation and [ADR 0006](0006-defer-sd-expansion.md) SD deferral

## Problem and rationale

A large preset catalog makes precise manual selection with a linear pot difficult. An encoder
provides discrete local selection, while an external sequencer still needs stable CV addresses.
At 1 V/octave, adjacent semitones are `1/12 V` apart: the inclusive 0–5 V range contains 61 such
levels. Extending the same mapping to 64 levels would put the final center at 5.25 V, beyond the
accepted nominal range and the reach of a source limited to 5 V.

The user accepted **61 supported logical preset slots, a rotary encoder with a push switch, and
one preset per semitone over 0–5 V**. Manual selection turns to browse and uses a short push to
request loading. Unpatched startup restores the last successful manual selection, including same-active confirmation, defaulting
to preset 1 only when no valid saved selection identity exists. Removing CV keeps the committed
active preset. The complete v1 manual/source behavior is specified below; persistence, debounce,
indication and electrical/timing implementation still require engineering work.

## Accepted catalog and CV map

Use one stable v1 catalog with **logical slots 0–60**, shown to the user as **1–61**. Manual and CV
selection address those same slots; there is no separate CV performance bank or implicit remapping.

For logical slot `i`, the nominal external CV center is:

`V_i = i / 12 V`, for `i = 0, 1, …, 60`.

| Logical slot | Display number | Nominal CV center  |
| ---          | ---            | ---                |
| 0            | 1              | 0 V                |
| 1            | 2              | 1/12 V ≈ 83.333 mV |
| 12           | 13             | 1 V                |
| 24           | 25             | 2 V                |
| 36           | 37             | 3 V                |
| 48           | 49             | 4 V                |
| 60           | 61             | 5 V                |

CV below 0 V saturates to slot 0; CV above 5 V saturates to slot 60. These are nominal musical
endpoints, not a promise of accurate conversion beyond the qualified range or permission to
exceed the input protection contract. The analog design must preserve the final center and its
threshold margin under its complete tolerance/calibration budget; a nominal range is not the same
as an ADC or conditioner hard-clipping voltage.

An empty, invalid or unsupported slot retains its address. Adding/removing presets must not compact
holes or rescale the remaining CV addresses. An unavailable request follows the existing failure
rules rather than silently requesting a neighboring slot.

Adjacent centers are **83.333… mV** apart. The nominal center-to-midpoint distance is
**41.666… mV** for interior boundaries. Combined source/conditioner error, loading, noise and
hysteresis allowance must fit a qualified budget within that margin. Nominal midpoints alone do
not specify production thresholds: exact threshold/tie treatment, hysteresis, stable dwell,
calibration tolerances and endpoint handling remain #7/#15/#24/#28 work. No hardware accuracy,
noise performance or particular sequencer compatibility has been measured by accepting this map.

## Accepted selector and resource changes

Replace the PRESET potentiometer with a rotary encoder **including its push switch**. The six
parameter pot/CV paths remain hardware-normalled replacements with their existing current-pot
return behavior. The PRESET CV input remains present and automatically takes priority while a
cable is patched, including a valid **0 V** command.

| Required selector signal | Logical Daisy GPIO | MCU pad | Physical Seed header | ADC-array index |
| ---                      | ---                | ---     | ---                  | ---             |
| `PRESET_ENCODER_A`       | D3                 | PC9     | 4                    | —               |
| `PRESET_ENCODER_B`       | D4                 | PC8     | 5                    | —               |
| `PRESET_ENCODER_PUSH`    | D5                 | PD2     | 6                    | —               |
| `CV_PRESET_PRESENT`      | D26                | PD11    | 33                   | —               |
| `CONTROL_PRESET_ADC`     | D21 / A6           | PC4     | 28                   | 6               |

D3/D4/D5 and D26 move from reserved to **required**. Qualified zero-safe PRESET insertion detection,
its inter-board signal/contact/route and firmware use are now v1 requirements; D26's previous
reservation or an inactive LOW bias does not constitute that detection. A patched 0 V must own the
selector without being mistaken for an unplugged jack. When unpatched, an unused ADC reading must
not continually overwrite encoder state. Exact detector, bias, protection and power-state behavior
remain circuit/implementation work, with explicit capability qualification for supported front ends.

The pot and CV already shared one ADC. **No ADC is freed by selecting an encoder.** PRESET CV
retains A6/D21 at index 6; the startup-latched front-end ID retains A7/D22 at index 7. There are
still eight ADC scan channels: six parameters, PRESET CV and front-end ID. This decision does not
alter the fixed ID voltage bands or claim that an identity/profile has passed hardware qualification.

The updated GPIO budget is **18 required + 9 reserved + 4 functionally spare = 31**. The other
**eight** presence inputs (six parameter CV and two bypass) and USART1 RX remain reserved for future
arbitration/MIDI. They do not become v1 sensing implementations through this decision. ADR 0007's
four generic internal exposures `EXP_GPIO_D1/D2/D6/D25` and nearby DGND remain required, while those
GPIOs remain functionally spare with the same preferred SPI3 roles. No SPI peripheral, target,
add-on power, expander, bus CV/gate, Select Bus or SD feature is adopted.

## Accepted manual browsing and confirmation

When manual selection owns the selector, **turning browses a candidate; a short push requests its
load**. Clockwise advances one slot per detent, counterclockwise decreases one slot per detent,
and browsing clamps at display presets **1 and 61**. V1 has **no wrap or acceleration**. Browsing
alone does not request a new audible preset or change the saved manual selection. Keep the browse
candidate, authorized load request and committed active preset distinct; a requested or displayed
candidate is not active until successful coherent publication. Existing last-working and latest-request
rules apply to confirmed requests.

A push on the **already-active preset confirms it as the manual selection without reloading**.
It cancels any different authorized load that is still pending, under the existing return-to-active
contract. Preserve/resume the committed preset rather than publishing the canceled request; if
exclusive preparation disturbed readiness, apply the existing bounded recovery contract rather
than interpreting the confirmation as a redundant new load.

V1 supports **ordinary push confirmation only, at most once per physical push**. Do not add a
double-click action, long-press action or hold repeat. Recognition/debounce timing remains an
implementation decision, without adding further gestures. Long-press cancellation
[#71](https://github.com/tahoma/t3k-diy-euro/issues/71) and encoder acceleration
[#72](https://github.com/tahoma/t3k-diy-euro/issues/72) are optional post-v1 investigations, each
blocked by [#40](https://github.com/tahoma/t3k-diy-euro/issues/40), with no outgoing v1 release gate.
Neither is an enabled v1 feature.

The saved manual identity records **only successful manual confirmations**: either a manual load
that has been coherently published or confirmation of the already-active preset without a reload.
CV selections, browsing turns, uncompleted load requests, failed loads and superseded requests
must not replace it. This includes confirming a preset that became active through CV: a subsequent
valid manual confirmation can remember it, while CV ownership/removal alone cannot.

Choosing that stored identity is accepted; storage backend, write scheduling/endurance, integrity
handling and the guaranteed save window around power loss remain implementation/qualification
work. [#69](https://github.com/tahoma/t3k-diy-euro/issues/69) selects the persistence design before
[#34](https://github.com/tahoma/t3k-diy-euro/issues/34)'s PCB freeze; implementation
[#70](https://github.com/tahoma/t3k-diy-euro/issues/70) blocks the selector implementation in
[#28](https://github.com/tahoma/t3k-diy-euro/issues/28). This record does not promise that an
uncompleted save survives an immediate power interruption.

## Accepted CV ownership, startup and removal

While PRESET CV is patched, **ignore both encoder turns and pushes**. The display continues to
show CV-requested/active/error state under the existing indication contract; do not queue encoder
gestures or update a hidden browse candidate for later replay. A push ignored under CV ownership
must not become a deferred confirmation after unplugging.

At startup with qualified PRESET CV present, follow its live stable address. At startup with CV
unpatched, **request the last successful manual selection, including same-active confirmation**. If no valid saved selection
identity exists, request **logical slot 0/display preset 1**. Identity validity is separate from
payload availability: if a valid remembered slot now contains missing, invalid or incompatible
assets, request that same slot, report its failure and use the accepted initial dry fallback. Do
not silently substitute preset 1 or a neighboring populated slot.

On CV removal, cancel/invalidate unpublished CV loads so a completion after removal cannot change
the sound. Resolve the manual state as follows:

| State at removal                 | Audio and pending work                                                                                                               | Manual browse candidate                                                                |
| ---                              | ---                                                                                                                                  | ---                                                                                    |
| A committed active preset exists | Keep/resume that preset; do not load a remembered or pending CV slot. No new load is needed when the committed preset remains ready. | Start from the committed active slot; discard the old pre-CV candidate.                |
| No preset has ever become active | Remain dry; cancel pending CV work and wait for a **fresh manual push** before requesting a load.                                    | Seed from the valid remembered manual identity, or logical 0/display 1 if none exists. |

Any recovery after exclusive preparation follows the existing bounded dry/last-working contract.
CV removal and candidate seeding do not themselves rewrite the saved manual identity. In the
no-active case, seeding an unavailable remembered slot still preserves its identity; a later push
requests it and follows the existing failure rules rather than choosing a neighboring slot.

## Preserved behavior and remaining engineering work

While PRESET CV is patched, it owns preset requests, including 0 V; encoder activity must not
override that ownership. CV takeover must prevent unpublished manual work from publishing afterward.
Retain coherent shared publication, initial dry fallback, the last working preset on later failure,
distinct requested/active/error indication and latest-stable-request wins from ADR 0001. Per-channel
bypass commands and the parameter-independent dry path remain unchanged.

The v1 manual gestures, scroll bounds, startup and CV-removal policies above are accepted.
Remaining work includes button/encoder debounce and timing, display presentation, numerical CV
thresholds/tie treatment/hysteresis/dwell, detector qualification, loading/publication measurements
and the persistence design/implementation in #69/#70. These engineering details must implement the
accepted behavior rather than inventing new gestures, startup defaults or source priorities.

Short push is accepted for manual preset loading; a REC/DFU role is not adopted. Dedicated front REC,
RUN/BOOT or RESET controls remain optional under ADR 0003. Routine front-USB preset/software updates
and removal for forced recovery retain their existing contract.

## Capacity and implementation limits

**61 is the supported logical slot cap, not a guarantee that 61 arbitrary worst-case payloads fit
or execute.** The [capacity study](../preset-capacity-and-selection.md) distinguishes example storage
sizes from accepted container bounds, firmware/asset partitions and qualified processing profiles.
#7/#4/#25 must settle/enforce those limits and negotiate/report the module's catalog capability in
the firmware, bank tooling and browser UI. Unsupported payloads must not be made acceptable by the
slot count alone. The inherited pedal variant retains its four-slot behavior unless separately changed.

The 16-step/s preset-sequencing objective remains an R&D target with 62.5 ms holds. Quantization/dwell,
source settling, loading/publication, actual playback and skipped requests need separate measurement;
61 reliable voltage addresses do not establish a preset-load rate. No encoder part, physical fit,
fast-turn performance, detector circuit or new selector firmware is implemented by this record.

## Handoff and acceptance

- #5 updates the machine map/checker and interfaces for the four promoted required inputs, unchanged
  ADC indices, reserved/spare counts and fixed profile semantics. #24 acquires encoder/presence/CV
  without interpreting unqualified front-end capabilities as valid detection.
- #7 records numerical threshold/error/dwell allocations and remaining engineering acceptance.
  #69 selects persistence before #34 freezes the board; #70 implements it as a blocker of #28.
  #28 implements clamped one-slot browsing, ordinary push confirmation, successful-manual startup,
  both CV-removal cases, same-active confirmation without a reload, stable slot identities, saturation,
  patched-0 V priority and latest-request handling. Verify that failed/superseded requests cannot
  overwrite manual memory or publish after an ownership change, and that ignored CV-owned gestures
  cannot replay later.
- #15/#34 provide the protected PRESET CV path and qualified cable-presence circuit/connector routes.
  Verify unplugged, patched 0 V, all centers, boundaries, noise/offset/loading and powered/unpowered
  cases; #29 checks that preset work preserves bypass commands and timing.
- #20 validates an actual push-encoder body, footprint, knob/push access, board support and depth in
  the mono/stereo front ends. #8/#19/#30 provide readable 1–61 display and requested/active/error
  behavior without silently adding GPIOs.
- #4/#25/#27/#31/#32 reconcile storage/profile limits, 61-slot capability-aware bank/UI behavior,
  coherent loading and maintenance updates. Keep the inherited pedal compatible with its own limit.

Revisit this decision through an explicit contract revision if measured control accuracy, source
compatibility, physical fit or supported asset budgets cannot meet it. Preserve stable slot identities
and the accepted failure/ownership behavior while reviewing any proposed change.
