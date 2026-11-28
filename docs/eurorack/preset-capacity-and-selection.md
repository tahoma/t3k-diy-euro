# Preset selection and storage capacity study

- Date: 2026-11-28
- Owners: [#7](https://github.com/tahoma/t3k-diy-euro/issues/7) (catalog/selection contract),
  [#28](https://github.com/tahoma/t3k-diy-euro/issues/28) (selector implementation),
  [#9](https://github.com/tahoma/t3k-diy-euro/issues/9) (optional SD decision)
- Status: Investigation and proposals; no accepted change from the preset pot/CV contract
- Source revision: `27361285e5f46b4bd3449bc5f882536dc470f7b8`

## Findings

A linear pot and ADC are plausible for a modest performance bank. Large catalogs make hand
positioning difficult even when nominal ADC resolution is ample. CV has its own source/conditioner
accuracy limit; it is not inherently exact. Library capacity, manually/CV-selectable slots and
qualified preset activation rate need separate limits.

The current app and rotary UI expose four presets. The inherited bank window is 1.75 MiB and can
physically hold approximately 75 example NAM-plus-full-IR presets, or 228 NAM-only presets. Those
are storage calculations, not implemented catalog sizes or guaranteed processing profiles.

## Linear pot, CV and encoder

Assume **270° usable pot travel**, equally spaced bins across 0–5 V, and ideal use of the full
16-bit ADC span. The selected part's effective electrical angle and actual protected ADC range
must replace these assumptions before acceptance.

| Slots across the sweep | Angle per slot | CV bin width | Ideal ADC counts per bin |
| --- | --- | --- | --- |
| 16 | 16.875° | 312.500 mV | 4,096 |
| 32 | 8.438° | 156.250 mV | 2,048 |
| 64 | 4.219° | 78.125 mV | 1,024 |
| 128 | 2.109° | 39.062 mV | 512 |
| 256 | 1.055° | 19.531 mV | 256 |
| 1,024 | 0.264° | 4.883 mV | 64 |

Pot total-resistance tolerance is largely removed by ratiometric measurement, but track linearity,
endpoint travel, wiper noise/wear, loading and hand positioning remain. ADC bit depth alone does
not establish usable accuracy. Filtering, hysteresis and stable-bin qualification suppress chatter;
they do not enlarge angular targets. Long qualification also consumes the 62.5 ms holds in the
accepted 16-step/s R&D objective and cannot make slow preset loads meet it.

CV must fit the same quantization budget. At 256 bins, center-to-boundary distance is 9.766 mV;
at 1,024 it is 2.441 mV. A conservative budget requires combined source/conditioner gain/offset/loading
error, peak noise and hysteresis allowance to remain below `5 V / (2N)`. Real thresholds and endpoint
bins depend on #7's mapping. Characterize the agreed 0/100/1,000 ohm CV sources under #15/#24.

**Engineering proposal:** prototype 16–32 pot/CV slots first; require a convincing patched ergonomic
and noise test at 64. For direct manual selection across 64–128 or more presets, evaluate an encoder
before panel/resource freeze. An encoder gives definite adjacent steps, but very large libraries
still need explicit bank/jump/acceleration behavior and readable requested/active indication.
No numerical limit or encoder choice is accepted by this study.

An encoder changes the interface contract:

- Its local selection is software state rather than an absolute pot position. Startup, CV priority,
  turning while CV is patched, unplug return, persistence and optional push/confirmation need a
  recorded decision replacing the relevant parts of [ADR 0001](decisions/0001-stereo-ux-contract.md).
- PRESET CV still needs A6/D21. A normal quadrature encoder adds two digital inputs, plus a third
  for an optional push. The later [pin plan](decisions/0007-encoder-option-and-spi-pin-preference.md)
  reserves D3/D4/D5 for that option, leaving D1/D2/D6/D25 spare with internal exposure and preferred
  SPI3 roles. This reservation does not adopt encoder UX or enable it. A bus-connected interface
  remains another option; a shared I2C bus would also need budget review.
- CV replacement through firmware needs qualified insertion detection or another reviewed source
  selection scheme. Reserved D26/PRESET-presence is not yet implemented or qualified, and valid 0 V
  must retain CV ownership. A plain normalled jack cannot turn encoder events into an analog pot voltage.
- The pinned encoder helper samples A/B/click with debounce at 1 kHz; actual fast-turn capture and
  interference from storage/display/USB need testing, not just successful helper initialization.

Another proposal is a small fixed performance bank backed by a larger internal/SD library. Bank
selection then becomes an explicit UX choice. Keep slot identities/CV boundaries stable when files
are added or removed; silently compacting holes would change the voltage/knob-position-to-preset mapping.
Unavailable requested slots retain their identity and follow the accepted failure behavior.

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

| Layer | Current behavior |
| --- | --- |
| App creation/state/sync | `NUM_PRESETS = 4`; sync imports at most that count. |
| Physical rotary selection | Returns indices 0–3. |
| USB bank-directory output | Truncates at 16 entries. |
| V2 bank representation | Variable entry count and 32-bit offsets/sizes; expansion does not itself require a new version. Bounds/capability handling still need #25/#31. |
| Musical preset payload | Block one NAM; block two is either a second NAM or a cab IR. IR maximum 4,096 float32 taps, about 85.33 ms at 48 kHz. |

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
| --- | ---: | ---: | ---: |
| One NAM | 8,044 | 228 | 133,483 |
| NAM + 1,024-tap IR | 12,140 | 151 | 88,446 |
| NAM + 2,048-tap IR | 16,236 | 113 | 66,133 |
| NAM + 4,096-tap IR | 24,428 | 75 | 43,955 |
| Two NAMs | 16,024 | 114 | 67,008 |

**64 example full-length NAM+IR presets** occupy 1,563,456 bytes, leaving 271,552 bytes (265.19 KiB,
about 14.8%). This is a plausible internal storage target to investigate. The absolute 75-example
count leaves just 2,844 bytes. Different containers, integrity metadata, future stereo payloads,
alignment or update staging reserves can lower these counts. Shared stereo processing need not
double stored blobs when the same immutable model/IR assets serve both channels; independent DSP
histories and supported runtime profiles remain mandatory.

## Capacity guarantees and a 64-slot target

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

| Scenario with full 4,096-tap IR | Total bank bytes | Bytes remaining in 1.75 MiB |
| --- | ---: | ---: |
| 75 × example 7,980-byte NAM | 1,832,164 | 2,844 |
| 75 × 8,016-byte NAM | 1,834,864 | 144 |
| 75 × 8,192-byte NAM | 1,848,064 | -13,056 |
| 74 × 8,192-byte NAM | 1,823,424 | 11,584 |
| 64 × 8,192-byte NAM | 1,577,024 | 257,984 |

8,016 bytes is the largest four-byte-aligned per-model cap that would guarantee 75 full-IR examples
in the inherited bank. A hypothetical 8 KiB canonical container cap would support 74, while a
64-slot target leaves about 252 KiB. **No new container cap is accepted by these calculations.**
#7/#25/#26/#32 must agree explicit model/IR/bank byte limits and canonicalization/rejection behavior
before promising a fixed fully populated count. Validate total bank bytes as well as individual blobs.
Supporting 75 logical entries that fit is technically possible, but it gives no guarantee of 75 full
payloads and makes selection targets narrower. 64 is a reasonable design target to qualify, not an
intrinsic firmware index limit.

Unused capacity within the preset bank is not automatically available for firmware growth. The bank
start and firmware/update layout are separate contracts; the current linker memory region must also
be bounded against the bank boundary. Any space transfer requires an explicit layout/erase/update
review, rather than counting the same bytes as both preset and firmware headroom.

For two-block chains with a model cap `M` and IR cap `I`, the largest payload is
`M + max(M, I)` before directory/alignment overhead. NAM+IR is the storage worst case only when
`M <= I`; two large NAM containers can otherwise be larger. Under a hypothetical 8 KiB model cap
and the current 16 KiB IR cap, NAM+IR is the larger supported chain. DSP cost remains a separate
question; two NAMs are computationally heavier in the inherited mono measurements.

## Expanding the browser and firmware beyond four

This is bounded cross-layer work, rather than a new bank format or USB transport merely for 64 slots.
The existing V2 builder accepts variable entry counts and the DFU writer operates on byte ranges.
The current firmware holds only its active processing chain; a 64-slot catalog does not allocate
64 NAM engines, and the browser also previews only the selected preset.

| Owner | Required work |
| --- | --- |
| #7 / #25 | Define and enforce catalog/payload/region limits, stable slots, valid profiles and capability negotiation. Reject invalid indices instead of silently loading slot zero. |
| #28 / #30 | Replace four-position selection/LED assumptions, qualify pot or encoder behavior and display requested versus active identity. A 64-slot pot is possible but needs ergonomic proof; an encoder is a strong candidate for direct access. |
| #31 | Replace the firmware's 16-row directory truncation with validated complete reporting and device capabilities. Bound work and errors rather than dropping the safety cap without replacement. |
| #32 | Keep the four-slot pedal UI; add a module picker, variant/catalog-aware versioned persistence and migration. Validate directory version/count/indices/completeness instead of truncating to four. |
| #26 / #32 | Apply the same limits in Python/browser packing; bound/cancel/cache asset preparation and show progress for larger banks. |

`NUM_PRESETS = 4` controls creation, restore and sync, but the illustrated pedal selector separately
hardcodes four angles. Changing the constant alone is insufficient and would break legacy pedal
interaction/state. Most chain/detail/preview components already work with a selected array index and
can be reused. Existing sync ignores declared count/version/slot indices; incomplete directories
must not silently overwrite a larger browser catalog. At 64 dual-NAM slots, preparation can involve
128 assets and hundreds of metadata requests; concurrency/progress/caching deserve explicit design.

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

#7 must still decide supported catalog size versus performance-bank size, slot stability, pot versus
encoder UX and storage semantics. #28 implements the accepted selector after that decision; #9/#33
own the optional storage choice/backend. The accepted preset pot/CV contract remains in force until
an explicit change is recorded. This investigation does not complete #7 or its hardware dependencies.
