# Adopt 61 preset slots with a push encoder and semitone CV addressing

- Status: Accepted hardware, catalog size and CV addressing; remaining selector gestures/state policy open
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
one preset per semitone over 0–5 V**. This chooses the selector hardware and address map without
choosing the push gesture or the encoder's unpatched startup/persistence policy.

## Accepted catalog and CV map

Use one stable v1 catalog with **logical slots 0–60**, shown to the user as **1–61**. Manual and CV
selection address those same slots; there is no separate CV performance bank or implicit remapping.

For logical slot `i`, the nominal external CV center is:

`V_i = i / 12 V`, for `i = 0, 1, …, 60`.

| Logical slot | Display number | Nominal CV center |
| --- | --- | --- |
| 0 | 1 | 0 V |
| 1 | 2 | 1/12 V ≈ 83.333 mV |
| 12 | 13 | 1 V |
| 24 | 25 | 2 V |
| 36 | 37 | 3 V |
| 48 | 49 | 4 V |
| 60 | 61 | 5 V |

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
| --- | --- | --- | --- | --- |
| `PRESET_ENCODER_A` | D3 | PC9 | 4 | — |
| `PRESET_ENCODER_B` | D4 | PC8 | 5 | — |
| `PRESET_ENCODER_PUSH` | D5 | PD2 | 6 | — |
| `CV_PRESET_PRESENT` | D26 | PD11 | 33 | — |
| `CONTROL_PRESET_ADC` | D21 / A6 | PC4 | 28 | 6 |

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

## Preserved behavior and open UX

While PRESET CV is patched, it owns preset requests; encoder activity must not override that
ownership. At startup with qualified CV present, follow its live stable address. Retain coherent
shared preset publication, initial dry fallback, the last working preset on later failure, distinct
requested/active/error indication and latest-stable-request wins from ADR 0001. Per-channel bypass
commands and the parameter-independent dry path also remain unchanged.

Choosing a push encoder does **not** choose turn-to-browse/press-to-load or a recovery gesture.
#7 still must decide:

- Whether turning loads immediately or browses a candidate, and what short/long push actions do.
- Whether turning/pushing while CV owns the selector changes a pending manual value or only its
  display, without stealing CV ownership.
- The manual startup slot/state when CV is unpatched and whether/how manual state persists.
- The manual return policy after PRESET CV removal, including pending/active selection and any
  confirmation behavior. The removed pot's “current position” cannot define this policy.
- Any acceleration, wrap/end-stop behavior and requested-versus-active indication needed for
  scrolling 61 slots.

The encoder push is required hardware; its use for REC/DFU is not adopted. Dedicated front REC,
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
- #7 records the remaining gestures/manual-state policies and the numerical threshold/error/dwell
  contract. #28 implements common slot identities, exact-center selection, saturation, stable holes,
  automatic patched-0 V priority, latest-request handling and the accepted manual policy.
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
