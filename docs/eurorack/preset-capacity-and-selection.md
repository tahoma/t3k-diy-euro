# Preset selection and storage capacity study

- Date: 2026-11-28
- Owners: [#7](https://github.com/tahoma/t3k-diy-euro/issues/7) (catalog/selection contract),
  [#28](https://github.com/tahoma/t3k-diy-euro/issues/28) (selector implementation),
  [#9](https://github.com/tahoma/t3k-diy-euro/issues/9) (optional SD decision)
- Status: 61-position push-encoder/CV selector accepted in [ADR 0008](decisions/0008-61-preset-push-encoder.md); storage examples and earlier alternatives remain qualification evidence
- Source revision: `27361285e5f46b4bd3449bc5f882536dc470f7b8`

## Accepted selector and remaining work

[ADR 0008](decisions/0008-61-preset-push-encoder.md) accepts **61 supported preset positions**, one
shared PRESET push encoder and an overriding 0–5 V PRESET CV input. Logical indices `i = 0…60`
display as 1–61; CV centers are `V_i = i / 12 V`. Thus 0 V selects display 1, 5 V selects display 61,
and each semitone step advances one preset. Slot identities and centers remain fixed when slots
are empty, invalid or incompatible; do not compact holes or rescale the map. No CV bank layer is
required for this range. Exact boundaries, hysteresis, dwell and requested/active/error indication
remain #7/#28 work.

Six shared parameter pot/CV pairs remain. PRESET retains ADC A6/D21/index6, alongside the six
parameter ADCs and front-end ID A7/D22/index7: eight ADC inputs, with none freed by the encoder.
Required encoder A/B/PUSH use D3/D4/D5. Required PRESET presence uses D26; patched CV owns selection
even at 0 V, so voltage-only inference is insufficient. The actual detector and hardware validation
remain pending. The other eight source-presence inputs and MIDI remain reserved. The GPIO budget
is 18 required, 9 reserved and 4 spare. Generic D1/D2/D6/D25 expansion exposure and SPI3 preference
remain unchanged, without adopting a bus, device, expander or SD backend.

Unpatched encoder turns only browse; a short push requests loading the candidate. Unpatched startup
requests the last successfully activated or explicitly confirmed manual selection, using display 1
(logical ID 0) only when the saved identity is missing/invalid. A valid saved ID whose payload is now unavailable stays the
requested ID with dry/error, not a neighboring preset. CV unplugging keeps the committed active
preset rather than restoring an older manual selection; pending requests from the former CV owner
must not publish after unplug. While CV is patched, ignore encoder turns and pushes, keep the display
following CV selection, and do not queue gestures or update a hidden manual candidate.

On CV unplug, seed the candidate from the committed active preset and discard the pre-CV manual
candidate. If no preset is active, stay dry, seed from the remembered manual selection (or display 1
without a valid saved identity), and require a fresh short push before loading. Clockwise advances
one slot per detent and counterclockwise retreats one, clamped at display 1/61 without wrapping or
acceleration. Browsing alone does not change an authorized load request: pushed B continues loading
while C is browsed; only a subsequent push requesting C supersedes B. Pushing the already active
candidate cancels any other pending load and confirms/remembers that preset without reloading.
V1 uses one ordinary push action at most once per physical push, with no added double/long/hold-repeat
action. The encoder push has no REC or updater role. Active panel sketches draw the push encoder,
and #20 owns the physical fit check.

The saved manual bookmark changes only from successful manual activation or explicit confirmation
of the already active preset, never CV selection, browsing, failed loads or superseded requests.
This is new persistent-state work: the current pedal has no manual bookmark. Storage backend/location, safe write/erase while firmware executes from QSPI,
wear/power-failure handling, save timing and bank-update policy are unresolved. No flash location,
extra storage IC or power allocation is selected, and existing bank free-space arithmetic does not
allocate persistence storage. [Backend decision #69](https://github.com/tahoma/t3k-diy-euro/issues/69)
precedes schematic/PCB freeze #34; [implementation #70](https://github.com/tahoma/t3k-diy-euro/issues/70)
blocks selector implementation #28. [Long-press cancel #71](https://github.com/tahoma/t3k-diy-euro/issues/71)
and [acceleration #72](https://github.com/tahoma/t3k-diy-euro/issues/72) are investigations blocked by
v1 acceptance #40; they do not gate v1 work.

The current app and rotary UI still expose four presets, and pedal compatibility remains unchanged.
The inherited bank window is 1.75 MiB and can physically hold approximately 75 example
NAM-plus-full-IR presets, or 228 NAM-only presets. Those historical storage calculations are not
implemented catalog sizes or guaranteed processing profiles. The accepted 61 positions do not
promise that every worst-case set of 61 payloads fits, nor that every requested step activates within
the 16-step/s R&D objective. CV accuracy, library bytes and activation rate require separate qualification.

## Proposed preset-CV qualification budget

For [#7](https://github.com/tahoma/t3k-diy-euro/issues/7), the proposed allocations below are
starting points for circuit and selector bring-up. [ADR 0008](decisions/0008-61-preset-push-encoder.md)
sets the 61 fixed addresses. [ADR 0002](decisions/0002-electrical-interface-contract.md) sets the
nominal 0–5 V range and R&D timing objective. #15 will prototype a buffered 2.2 MΩ nominal
input for PRESET CV only, with a low-impedance driver for the Seed ADC. The six parameter
CV inputs retain their nominal 100 kΩ target. Production PRESET impedance depends on
qualification. Use loaded, jack-referred voltages for accuracy measurements and record
source compatibility separately.

### Address margin

Centers are 83.333 mV apart. For every center, require the worst-case jack error, calibrated
readback error, peak noise, quantization, and boundary hysteresis to total less than 41.667 mV.
The table proposes a starting allocation in input-referred millivolts.

| Contributor                      | Proposed absolute limit | Scope                                                                                                                                   |
| ---                              |                    ---: | ---                                                                                                                                     |
| Delivered source error           |                   15 mV | Difference between the requested center and the steady DC voltage measured at the connected jack. Includes source accuracy and loading. |
| Calibrated static readback error |                    8 mV | Conditioner and ADC offset, gain, nonlinearity, and drift over the qualified operating envelope.                                        |
| Peak stationary noise            |                    4 mV | Post-filter measurement at the selector input, including expected digital and load activity.                                            |
| Quantization allowance           |                    1 mV | Maximum input-referred rounding error from ADC representation through the selector's fixed-point conversion.                            |
| Hysteresis offset                |                    6 mV | Offset on each side of the nominal boundary. The full band is 12 mV.                                                                    |
| **Total / reserve**              |    **34 mV / 7.667 mV** | Sum of absolute contributions and remaining margin to the nearest nominal boundary.                                                     |

Use the nominal 100 kΩ only for the loading estimate below. Measure the real input impedance
and the unloaded and loaded source voltages. For source resistance `R_s` and input impedance
`R_in`, the unloaded voltage drops by the fraction `R_s / (R_s + R_in)` when patched.

| Source resistance | Drop from an unloaded 5.000 V into 100 kΩ | Loaded voltage |
| ---               |                                      ---: |           ---: |
| 0 Ω               |                                  0.000 mV |     5.000000 V |
| 100 Ω             |                                  4.995 mV |     4.995005 V |
| 1 kΩ              |                                 49.505 mV |     4.950495 V |

The nominal boundary between display presets 60 and 61 is 4.958333 V. A 1 kΩ source set
to 5.000 V unloaded can therefore address preset 60 at 100 kΩ. At 2.2 MΩ, the nominal
divider drops 2.272 mV. At the proposed low extreme of 4.990 V for the 5 V center, the
nominal divider delivers 4.987733 V. This leaves 2.733 mV in the draft source allocation
before accounting for tolerances and leakage.

### Impedance comparison for the prototype

Limit the magnitude of total settled DC current to **4.0 µA at the populated PRESET jack**
across the intended powered temperature and supply range. Check the nominal 0–5 V span
and the endpoint excursions of −15 mV and 5.015 V. With a 1 kΩ source, this bounds source
loading to 4 mV. Combined with the proposed ±10 mV unloaded-source error, it leaves at
least 1 mV inside the draft ±15 mV delivered-source allocation.

The two lower impedances show the trade-off that led to the 2.2 MΩ prototype target.

| Nominal resistive path | Current at 5 V, with resistance 1% low | Additional same-direction current allowed under 4.0 µA |
| ---                    |                                   ---: |                                                   ---: |
| 1.2 MΩ                 |                                4.21 µA |               Exceeds target by 0.21 µA before leakage |
| 1.5 MΩ                 |                                3.37 µA |                                                0.63 µA |
| 2.2 MΩ                 |                                2.30 µA |                                                1.70 µA |

These are divider calculations. Measure the actual net current in both directions with
protection, sensing and buffer populated. Record supplier maximum leakage over the relevant
voltage and temperature, including any series-resistor drop at the buffer input in the
separate 8 mV readback allocation. Use buffered or verified ≥100 MΩ metrology, or account
for the instrument load. At 5 V, a 100 MΩ probe draws about 0.05 µA. Verify the ±15 V
protection and power-off/partial-power behavior separately.

Use the measured results to choose the PRESET CV impedance for production. Verify the
current limit, source and readback budgets, and all 61 selector checks on the prototype.

For the prototype check, connect one characterized 1 kΩ source directly. Verify all 61
unloaded centers at `i/12 V`, then record loaded jack voltages and calibrated ADC samples
in both directions. Exercise the proposed ±10 mV unloaded source error. With the source
set to unloaded 0 V, physically patch it and verify D26 qualifies CV presence and that CV
takes ownership and selects display preset 1. Confirm 5 V selects display preset 61. Verify
accepted requests 1–61 on the qualified selector. Measure preset activation timing separately.

### Thresholds, dwell, and endpoints

- Use nominal boundary `B_i = (2i + 1) / 24 V` between logical slots `i` and `i+1`.
  On initial valid CV acquisition, choose the nearest slot, with an exact midpoint assigned
  to the upper slot. For a qualified slot `i`, retain that request from `B_(i−1) − 6 mV`
  through `B_i + 6 mV`, including equality. Omit the lower threshold at slot 0 and the
  upper threshold at slot 60. Beyond that band, qualify the nearest slot directly. A
  large step can skip intermediate addresses.
- Prototype a 4 ms continuous dwell for one candidate. Restart dwell when the candidate
  changes, and clear it on return to the retained band or loss of qualified CV presence.
  Start fresh on the next insertion, including patched 0 V. Measure at most 10 ms from a
  valid settled jack step to an accepted request, as proposed in ADR 0002. The remaining 6 ms
  allocation covers acquisition, filtering, and sample phase. Storage and processing
  activation are measured separately under the 62.5 ms sequence test.
- Prototype unclipped calibrated readback over at least −30 mV to 5.030 V input-referred.
  This covers the 28 mV pre-hysteresis sum with a small guard. Measure the actual analog
  limits and calibration residual before setting their acceptance values. Selector output
  clamps at slots 1 and 61 outside the nominal 0–5 V span. Qualify D26 independently so
  patched 0 V requests slot 1 and an unplug event follows the accepted manual handoff.

### Arithmetic checks

A host check using exact rational voltages evaluated 60,512 center cases covering every slot,
every initial or retained state, and all sign combinations of the proposed source, readback,
noise and quantization limits. All selected the intended address. It also checked 300 exact
midpoint and hysteresis edge cases, including immediately outside each retained band, and
366 nominal resistive loading cases for the 2.2 MΩ input across all 61 centers, both
source-error extremes and 0 Ω, 100 Ω and 1 kΩ source resistances. #15/#24/#28 qualify
the ADC, timing, insertion detection and source behavior on hardware.

### Qualification handoff

| Owner                                                                                                                                                                     | Evidence                                                                                                                                                                                                                                                                                                                                         |
| ---                                                                                                                                                                       | ---                                                                                                                                                                                                                                                                                                                                              |
| [#15](https://github.com/tahoma/t3k-diy-euro/issues/15) / [#24](https://github.com/tahoma/t3k-diy-euro/issues/24)                                                         | Verify the 4.0 µA populated jack-current limit and characterize loaded jack voltage, input impedance, calibrated residual, post-filter noise, effective quantization, rail headroom, and patched 0 V for the buffered PRESET prototype. Compare 0 Ω, 100 Ω, and 1 kΩ source cases. Measure the complete 61-center transfer from the 1 kΩ source. |
| [#28](https://github.com/tahoma/t3k-diy-euro/issues/28)                                                                                                                   | Verify all 61 accepted requests from the characterized 1 kΩ source. Check up/down boundary sweeps, tie behavior, endpoint clamping, dwell resets, and jumps across multiple slots. Time the accepted request independently of preset activation.                                                                                                 |
| [#4](https://github.com/tahoma/t3k-diy-euro/issues/4) / [#27](https://github.com/tahoma/t3k-diy-euro/issues/27) / [#39](https://github.com/tahoma/t3k-diy-euro/issues/39) | Measure the complete sequence on qualified hardware, including load/activation latency, output dwell, superseded requests, and the calibration and electrical results of the assembled carrier.                                                                                                                                                  |

## Historical linear-pot, CV and encoder comparison

This comparison predates the accepted encoder and semitone-spaced CV map. Its equal-width bins
are historical arithmetic, not the accepted center/endpoint quantizer. Assume **270° usable pot
travel**, equally spaced bins across 0–5 V, and ideal use of the full 16-bit ADC span. The selected part's effective electrical angle and actual protected ADC range
must replace these assumptions before acceptance.

| Slots across the sweep | Angle per slot | CV bin width | Ideal ADC counts per bin |
| ---                    | ---            | ---          | ---                      |
| 16                     | 16.875°        | 312.500 mV   | 4,096                    |
| 32                     | 8.438°         | 156.250 mV   | 2,048                    |
| 64                     | 4.219°         | 78.125 mV    | 1,024                    |
| 128                    | 2.109°         | 39.062 mV    | 512                      |
| 256                    | 1.055°         | 19.531 mV    | 256                      |
| 1,024                  | 0.264°         | 4.883 mV     | 64                       |

Pot total-resistance tolerance is largely removed by ratiometric measurement, but track linearity,
endpoint travel, wiper noise/wear, loading and hand positioning remain. ADC bit depth alone does
not establish usable accuracy. Filtering, hysteresis and stable-bin qualification suppress chatter;
they do not enlarge angular targets. Long qualification also consumes the 62.5 ms holds in the
accepted 16-step/s R&D objective and cannot make slow preset loads meet it.

CV must fit the same quantization budget. At 256 bins, center-to-boundary distance is 9.766 mV;
at 1,024 it is 2.441 mV. A conservative budget requires combined source/conditioner gain/offset/loading
error, peak noise and hysteresis allowance to remain below `5 V / (2N)`. Real thresholds and endpoint
bins depend on #7's mapping. Characterize the agreed 0/100/1,000 ohm CV sources under #15/#24.

**Historical proposal, superseded by ADR 0008:** prototype 16–32 pot/CV slots first and require a
patched ergonomic/noise test at 64; evaluate an encoder for direct manual selection across 64–128
or more presets. The accepted choice is now a 61-position push encoder/CV selector, with readable
requested/active indication still to specify. Larger-library bank/jump/acceleration proposals were
not adopted.

The accepted encoder changes manual selection from absolute pot position to software state.
Unpatched turning browses and a short push requests loading; startup restores the last successful
manual selection, and CV unplug retains the committed active preset. While patched, CV owns selection
and the display; ignore encoder turns/pushes without queuing gestures or hidden candidate updates.
On unplug, seed the candidate from the active preset and discard the pre-CV candidate; with none
active, remain dry with the remembered manual/default-1 candidate until a fresh push. Clamped single
steps without acceleration replace earlier wrap/acceleration proposals. Persistence implementation
still needs decisions in #7/#28. Patched CV priority, including 0 V, is accepted. A plain normalled jack
cannot turn encoder events into an analog pot voltage; the required D26 detector must be real and
qualified. The pinned encoder helper samples A/B/click with debounce at 1 kHz; fast-turn capture and
interference from storage/display/USB need testing, not just successful helper initialization.

A small fixed performance bank backed by a larger internal/SD library was another historical proposal.
No CV bank layer is needed for the accepted 61 positions, and SD remains deferred. Unavailable requested
slots retain their identity and follow the accepted failure behavior.

## Current storage layout and actual software limits

[Seed3 documentation](https://docs.daisy.audio/hardware/Seed3/) advertises 8 MB flash. Application
firmware and preset assets share the external QSPI layout, including its reserved and transport-limited
regions. The Daisy bootloader itself occupies MCU internal flash, not that
external 8 MB. RAM is separate volatile working memory and does not expand power-off storage.

The current app uses bank start `0x90600000`, maximum size `0x1c0000` = **1,835,008 bytes = 1.75 MiB**.
Its documented bootloader-writable endpoint is `0x907BFFFF`. See
[bank.ts](../../app/src/lib/bank.ts), [flash.ts](../../app/src/lib/flash.ts) and
[the architecture](architecture.md). Moving boundaries could gain space, but requires a reviewed
firmware/update/erase-layout change. Do not count all physical flash as an available preset bank.

Existing limits are independent:

| Layer                     | Current behavior                                                                                                                               |
| ---                       | ---                                                                                                                                            |
| App creation/state/sync   | `NUM_PRESETS = 4`; sync imports at most that count.                                                                                            |
| Physical rotary selection | Returns indices 0–3.                                                                                                                           |
| USB bank-directory output | Truncates at 16 entries.                                                                                                                       |
| V2 bank representation    | Variable entry count and 32-bit offsets/sizes; expansion does not itself require a new version. Bounds/capability handling still need #25/#31. |
| Musical preset payload    | Block one NAM; block two is either a second NAM or a cab IR. IR maximum 4,096 float32 taps, about 85.33 ms at 48 kHz.                          |

## Capacity calculation

V2 uses a 64-byte global header, a 64-byte entry per preset, and individually four-byte-aligned blobs.
The current packers repeat assets and do not deduplicate them. The bundled
[example A2-Lite container](../../embedded/weights/a2lite.namb) is **7,980 bytes**; its float32 weight
payload is 7,484 bytes, with 496 bytes of container/configuration/alignment. Container configuration
and offsets can vary, so this example is not a universal fixed NAM size.

A 4,096-tap float32 IR adds 16,384 bytes. For identical-size example presets:

`bank_bytes = 64 + N × (64 + align4(NAM1) + align4(NAM2) + align4(IR))`

`count = floor((available_bytes - 64) / bytes_per_preset)`

| Example preset contents | Bytes/preset including entry | In current 1.75 MiB | Per GiB of packed storage |
| ---                     |                         ---: |                ---: |                      ---: |
| One NAM                 |                        8,044 |                 228 |                   133,483 |
| NAM + 1,024-tap IR      |                       12,140 |                 151 |                    88,446 |
| NAM + 2,048-tap IR      |                       16,236 |                 113 |                    66,133 |
| NAM + 4,096-tap IR      |                       24,428 |                  75 |                    43,955 |
| Two NAMs                |                       16,024 |                 114 |                    67,008 |

**61 example full-length NAM+IR presets** occupy `64 + 61 × 24,428 = 1,490,172` bytes, leaving
344,836 bytes (336.75 KiB) in the inherited window. This is an example using the bundled 7,980-byte
NAM, not a guarantee for all supported containers or stereo profiles.

For historical comparison, **64 example full-length NAM+IR presets** occupy 1,563,456 bytes, leaving
271,552 bytes (265.19 KiB, about 14.8%). The historical absolute 75-example count leaves just
2,844 bytes. Different containers, integrity metadata, future stereo payloads, alignment or update
staging reserves can lower these counts. Shared stereo processing need not
double stored blobs when the same immutable model/IR assets serve both channels; independent DSP
histories and supported runtime profiles remain mandatory.

## Capacity guarantees and historical 64/75-slot targets

The 75-example result is **not a guaranteed worst-case slot count**. V2 packs variable-size blobs;
only the directory entry is fixed at 64 bytes. The IR cap is fixed at 4,096 float32 taps (16,384
bytes), and the A2-Lite engine fixes weights at 1,871 float32 values (7,484 bytes). The container also
has configuration/metadata and may include padding. Neither the reader nor the bank format enforces
7,980 bytes as its maximum file size.

The reader's declared total-size field is `u32` (a format-level ceiling of 4 GiB minus one byte,
not a useful device budget). The current browser writer caps configuration at 65,535 bytes, so its
serialization envelope for 1,871 weights reaches `align4(32 + 48 + 4 + 65535) + 7484 = 73,104` bytes.
Synthetic input can reach that boundary; that does not establish a trained-model size distribution.
Direct `.namb` inputs may have larger padding than the browser emits. The
[container-size audit](model-container-size-audit.md) separates those bounds from a bounded public pilot.

| Scenario with full 4,096-tap IR          | Total bank bytes | Bytes remaining in 1.75 MiB |
| ---                                      |             ---: |                        ---: |
| 61 × example 7,980-byte NAM              |        1,490,172 |                     344,836 |
| 61 × 8,192-byte canonical NAM (v1 cap)   |        1,503,104 |                     331,904 |
| 61 × 73,104-byte browser-envelope NAM    |        5,462,736 |                  -3,627,728 |
| 75 × example 7,980-byte NAM (historical) |        1,832,164 |                       2,844 |
| 75 × 8,016-byte NAM                      |        1,834,864 |                         144 |
| 75 × 8,192-byte NAM                      |        1,848,064 |                     -13,056 |
| 74 × 8,192-byte NAM                      |        1,823,424 |                      11,584 |
| 64 × 8,192-byte NAM                      |        1,577,024 |                     257,984 |

8,016 bytes is the largest four-byte-aligned per-model cap that would guarantee 75 full-IR examples
in the inherited bank. At the accepted 8 KiB packed NAM cap, the arithmetic would allow 74
full-IR slots, while 64 would leave about 252 KiB. The 61-position design leaves 331,904 bytes
with 8 KiB models and full IRs, before any additional partition or staging requirements.
The [catalog contract](preset-catalog-contract.md#admit-payloads-against-a-bounded-profile)
records the accepted storage limits and when to revisit the NAM cap. #7/#25/#26/#32
must enforce those limits and finish defining canonicalization behavior. The euST3K
Stereo runtime limits still depend on #4.
The accepted product count is 61 logical positions. The historical 64/75 comparisons do not change
that count, and 61 itself does not guarantee that every combination of full payloads fits. The example
browser-envelope row demonstrates why an explicit payload/total-bank admission policy is still needed.
The variable-count V2 format does not require a power-of-two count; 64 was never an intrinsic index limit.

Unused capacity within the preset bank is not automatically available for firmware growth. The bank
start and firmware/update layout are separate contracts; the current linker memory region must also
be bounded against the bank boundary. Any space transfer requires an explicit layout/erase/update
review, rather than counting the same bytes as both preset and firmware headroom.

For two-block chains with a model cap `M` and IR cap `I`, the largest payload is
`M + max(M, I)` before directory/alignment overhead. NAM+IR is the storage worst case only when
`M <= I`; two large NAM containers can otherwise be larger. Under the accepted 8 KiB NAM cap
and the current 16 KiB IR cap, NAM+IR is the larger supported chain. DSP cost remains a separate
question; two NAMs are computationally heavier in the inherited mono measurements.

The [catalog contract](preset-catalog-contract.md) records the accepted NAM, mono IR and V2
bank limits, host-side legacy migration with slot preservation, and preflight that blocks
flashing unsupported presets before erase. It includes cross-writer evidence for banks larger
than the inherited app and serial-directory limits.

## Expanding the browser and firmware beyond four

This is bounded cross-layer work, rather than a new bank format or USB transport merely for 61 slots.
The existing V2 builder accepts variable entry counts and the DFU writer operates on byte ranges.
The current firmware holds only its active processing chain; a 61-position catalog does not allocate
61 NAM engines, and the browser also previews only the selected preset.

| Owner     | Required work                                                                                                                                                                                                                                                                                          |
| ---       | ---                                                                                                                                                                                                                                                                                                    |
| #7 / #25  | Enforce the accepted 61 stable positions (indices 0–60/display 1–61), payload/region limits, valid profiles and capability negotiation. Reject out-of-range indices instead of silently loading slot zero; preserve holes without rescaling CV.                                                        |
| #28 / #30 | Replace four-position selection/LED assumptions with the accepted push encoder and semitone-spaced CV map; qualify required D26 presence including patched 0 V, and display requested versus active identity. Implement the accepted manual behavior in ADR 0008 and verify the numerical CV contract. |
| #31       | Replace the firmware's 16-row directory truncation with validated complete reporting and device capabilities. Bound work and errors rather than dropping the safety cap without replacement.                                                                                                           |
| #32       | Keep the four-slot pedal UI; add a module picker, variant/catalog-aware versioned persistence and migration. Validate directory version/count/indices/completeness instead of truncating to four.                                                                                                      |
| #26 / #32 | Apply the same limits in Python/browser packing; bound/cancel/cache asset preparation and show progress for larger banks.                                                                                                                                                                              |

`NUM_PRESETS = 4` controls creation, restore and sync, but the illustrated pedal selector separately
hardcodes four angles. Changing the constant alone is insufficient and would break legacy pedal
interaction/state. Most chain/detail/preview components already work with a selected array index and
can be reused. Existing sync ignores declared count/version/slot indices; incomplete directories
must not silently overwrite a larger browser catalog. At 61 dual-NAM positions, preparation can
involve 122 assets and hundreds of metadata requests; concurrency/progress/caching deserve explicit design.

## SD capacity and loading limits

[ADR 0006](decisions/0006-defer-sd-expansion.md) defers SD beyond v1 and releases its GPIO/inter-board
reservations. The following estimates remain future-reference evidence, not a current socket or
backend commitment. V1 preset-bank exchange uses front USB/QSPI.

One GiB is 1,073,741,824 bytes. The table estimates packed binary payload capacity before filesystem
metadata, allocation losses and reserved free space. It is not a qualified SD library/selector limit.
Original `.nam` JSON and WAV source files have different sizes; choose import/packed storage policy
before quoting a product capacity.

For example, one single-preset NAM+4,096-IR bank is 24,492 bytes including its own header. With 4 KiB
allocation units it occupies 24,576 bytes (at most 43,690/GiB before other overhead); with 32 KiB
units it occupies 32,768 bytes (32,768/GiB). Multiple separate asset/metadata files can waste more.
V2's 32-bit offsets also require a reviewed segmentation/catalog policy for libraries beyond a
single approximately 4 GiB address space; a large card is not permission to widen offsets silently.

The SD backend does not exist yet. Current QSPI reads initially supply contiguous mapped source
buffers; the NAM loader already copies/repacks weights into RAM and the convolver prepares IR
spectra in RAM. SD needs bounded read/staging/validation or import-to-QSPI work under #33. It need
not keep the entire catalog in RAM. Directory indexing, cold load time, caches, removal/errors and
16-step/s activation remain separate memory/timing/acceptance questions.

## Evidence and remaining decisions

Inspected [pack_models.py](../../pack_models.py), [bank.ts](../../app/src/lib/bank.ts),
[namb.ts](../../app/src/lib/namb.ts), [namb_reader.c](../../embedded/namb/namb_reader.c),
[t3k_pedal.cpp](../../t3k_pedal.cpp), [sync.ts](../../app/src/lib/sync.ts),
[encoder.cpp](../../libDaisy/src/hid/encoder.cpp) and
[convolver preparation](../../daisyConvol/src/daisyconvol/conv_engine.cpp).
The model fixture SHA-256 is `0fa82c41815f7553b6f02820b12827a3a09ac22101e090ba82cc55aa191baa1d`.
Submodule pins are unchanged: libDaisy `08087203debc646d3710ec8caa35bac6cf20ab5e`,
embedded `b84b60c652cb386ea341be50b8c665ae8a489cff`,
daisyConvol `1d82ae752bf2a9a1b01fc5b4280a93559a65b414`.

Verify byte counts through `pack_models.build_bank()` using that fixture plus float32 IR bytes;
check largest-fitting and next-too-large examples for each profile. Derive per-GiB counts
arithmetically without allocating a GiB-sized bank. No flashing, pot ergonomics, ADC/CV accuracy,
SD filesystem/load behavior or preset-activation measurements have been performed for this study.

ADR 0008 settles the 61 supported positions, stable numbering, push encoder, semitone-spaced CV
centers, unpatched browse/short-push loading, restore-last-successful-manual startup, active-preset
retention on CV unplug, ignored encoder gestures while CV is patched, same-active confirmation without
reload, and at most one ordinary action per physical push. #7/#28 still must specify numerical
quantization/qualification, display/error presentation and storage/admission semantics; #69/#70 own
persistence backend/save timing/bank-update implementation. Active/no-active unplug candidate seeding,
fresh-push loading after no-active unplug, clamped single-step detents and browsing without request
changes are accepted. V1 has no additional double/long/hold-repeat action; later
[long-press cancel #71](https://github.com/tahoma/t3k-diy-euro/issues/71) and
[acceleration #72](https://github.com/tahoma/t3k-diy-euro/issues/72) studies are blocked by v1 acceptance
#40, without gating v1 work.
#20 must fit a real encoder and #15/#24 qualify real PRESET presence, including patched 0 V.
#9/#33 own any later optional storage choice/backend. This study and accepted selector do not
complete #7 or its hardware dependencies, and do not modify the current pedal firmware/app/artwork.
