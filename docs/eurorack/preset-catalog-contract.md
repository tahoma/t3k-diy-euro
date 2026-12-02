# Proposed Eurorack preset catalog contract

[#7](https://github.com/tahoma/t3k-diy-euro/issues/7) owns this proposal.
[ADR 0008](decisions/0008-61-preset-push-encoder.md) has settled the 61 stable
addresses and the selector behavior. #7 accepts the 8 KiB packed NAM cap,
the 4,096-tap mono IR cap at 48 kHz, the 1.75 MiB V2 bank limit and
single-bank recovery by re-uploading over front USB. Legacy V2 migration
repackages banks on the host, preserving slot numbers and holes. Target
preflight blocks a flash before erase if any populated preset is unsupported.
Other format and admission rules remain under review. euT3Ks Stereo runtime limits are pending
[#4](https://github.com/tahoma/t3k-diy-euro/issues/4).

## Keep V2 and fixed directory rows

A native Eurorack writer emits 61 little-endian V2 rows in logical slot
order. Row 0 is display preset 1 and row 60 is display preset 61. Use
an all-zero row for an unassigned slot and preserve it on export, import
and sync. The pedal continues to use its four-slot path.

Each occupied row has one NAM and an optional second NAM or IR. The
second block occupies exactly one of those roles. Each row stores a
name and up to two unsigned 32-bit TONE3000 model IDs. Zero means an
unknown ID for a present asset, and absent assets carry zero IDs. IDs
are metadata. The loader uses the stored bytes.

Writers emit up to 31 printable ASCII bytes for a name, NUL-terminated
and zero-padded to 32 bytes. The proposed source conversion replaces
each Unicode scalar outside ASCII 0x20–0x7E with one question mark,
then truncates to 31 bytes. The current Python and TypeScript builders
disagree on non-ASCII astral characters and control characters, so carry
this rule into both implementations with a shared fixture.

## Admit payloads against a bounded profile

The accepted V2 bank limit is **1.75 MiB (1,835,008 bytes)** in the
preset-only QSPI window from `0x90600000` inclusive to `0x907C0000`
exclusive. A native V2
image starts with a 64-byte header and exactly 61 directory rows of
64 bytes each. Check the magic, version and count before walking the directory.
Check every complete range before addition, multiplication or pointer
access. Present assets start after the directory and use four-byte-aligned,
nonoverlapping ranges. An absent asset has zero offset and size or tap
count. Canonical writers pack in row order, with zero reserved header
bytes and only the required zero alignment padding.

The canonical image ends at the four-byte-rounded maximum of the
directory end and present asset ends. CLI and browser check the complete
file against that extent and the region cap. On the device, V2 has
no recorded total length. Bound reads to the mapped preset region,
derive the extent from checked directory ranges, and ignore any
flash bytes beyond it. Firmware image placement and the full USB erase
and write plan must fit their respective regions. Preflight the
complete image and the target's full erase-page plan before the first
erase.

- **NAM.** The v1 limit is **8 KiB (8,192 bytes) inclusive per
  canonically packed NAM**. Count the whole `.namb` container, including
  headers, configuration, padding and weights. In a two-NAM chain,
  apply the limit to each NAM separately. For A2-Lite NAMB v1, check the
  exact declared total size against the directory length, the CRC, the
  complete generated-engine configuration
  signature, and all 1,871 finite float32 weights. Reconcile the model
  block and weights offsets, allowing only the required four-byte
  alignment padding and no trailing bytes. The initial 48 kHz profile
  would emit an explicit 48 kHz sample rate. A source with missing or
  mismatched rate stays a compatibility error unless import can
  establish a supported rate explicitly.
- **IR.** The accepted limit is one optional mono kernel with **1–4,096
  finite little-endian float32 taps at 48 kHz**, at most 16,384 bytes
  and about 85.3 ms of impulse response. It occupies block 2 in place
  of NAM2. V2 stores a tap count. A change to the playback sample
  rate would require explicit rate conversion or a contract revision.
  Reject a malformed, non-finite or overlength packed IR before
  preparing DSP state. Verify that the finite-value test stays active
  in the firmware build, which uses fast-math.
- **Stereo.** Share immutable coefficient bytes and keep independent
  L/R convolution and DSP histories. The supported euT3Ks chains, usable
  runtime tap ceilings and switching performance are pending
  [#4](https://github.com/tahoma/t3k-diy-euro/issues/4). If a chain can run only a shorter IR, advertise
  that runtime limit and report an incompatible request instead of
  shortening a packed IR. Two distinct 4,096-tap kernels plus one
  cap-sized NAM per slot would require new V2 semantics or a new
  representation and 2,502,528 bytes for 61 rows.

Treat WAV preparation as an import step. The proposed Eurorack path
resamples to 48 kHz, makes the channel choice explicit for multichannel
WAVs and reports any trim/taper applied to fit an overlong source. Keep
short IRs at their prepared length. Empty or non-finite selected
inputs are import errors. The inherited converters take the first
channel and apply minimum-phase conversion, a tail taper when
truncating and peak normalization. The byte-parity fixtures below use
prepared taps. Source conversion parity is separate work for #26/#32.
[CLI importer](../../pack_models.py) · [Browser importer](../../app/src/lib/bank.ts)

The 61-entry directory and header consume 3,968 bytes. With one
4,096-tap IR per occupied row, 61 rows have these bounds.

| Canonical NAM cap per model   | Bank bytes | Bytes left |
| ---                           |       ---: |       ---: |
| 8 KiB (v1 limit)              |  1,503,104 |    331,904 |
| 10 KiB                        |  1,628,032 |    206,976 |
| 12 KiB                        |  1,752,960 |     82,048 |
| 13,632 B (arithmetic ceiling) |  1,834,944 |         64 |

At the accepted NAM and IR limits, 61 NAM-plus-IR presets occupy at
most **1,503,104 bytes** in a canonically packed bank. That image
touches 23 nominal 64 KiB erase sectors
and leaves 331,904 bytes in the 28-sector preset window. The window
remains the hard read, write and erase boundary. At 8 KiB, 61 dual-NAM
chains would occupy 1,003,392 bytes. These are storage comparisons.
The pilot's eleven compatible models used 7,980 bytes and shared a
single configuration encoding.
The accepted cap covers all eleven observed encodings. Revisit the cap
if an otherwise compatible capture still exceeds 8 KiB after canonical
packing. The fixture sample is limited. Bank slack remains part of the
preset window until a separate firmware and erase-layout decision allocates it.
[Capacity calculations](preset-capacity-and-selection.md#capacity-guarantees-and-historical-6475-slot-targets) ·
[Container-size audit](model-container-size-audit.md)

## Accepted legacy pedal V2 import

Import legacy V2 pedal banks explicitly in the editor or CLI. The
browser normally writes four rows and legacy CLI banks may contain
fewer. Accept one to four rows in this import path and preserve them
in display presets 1–4. Fill every unassigned position through preset
61 with a hole. Produce a separate 61-row image for the module and
leave the source bank available for the pedal. Other bank versions
need their own import policy.

Validate the source header and directory and resolve occupied rows against its
actual file length before reading their payloads. Preserve the original slot
numbers, display names where representable, and model IDs. Legacy browser banks
can use `(empty)` as the name of a row with zero payload references and zero
IDs. Canonicalize these rows to all zeros. Treat a claimed second block without
a first NAM as an invalid row.

Rebuild all offsets when writing the Eurorack image. The payload area starts at
byte 320 in a four-row bank and at byte 3,968 in a 61-row bank. Carry checked
embedded models and IR taps through the repack. Already canonical payloads
retain their bytes and a packed IR retains its prepared taps. A model ID of
zero means local or unknown provenance, and its embedded payload can still be
imported. The legacy USB `B` directory only supplies metadata. Report any
unresolved assets if attempting reconstruction from that directory and keep
the original slot identity. [Browser writer](../../app/src/lib/flash.ts) ·
[Legacy serial directory](../../app/src/lib/serial.ts) · [Pedal sync](../../app/src/lib/sync.ts)

## Proposed USB capability negotiation

### Mono design scope

First bring up 8 HP euT3K Mono audio and USB loading with the unchanged
pedal firmware and companion app, using a four-slot pedal V2 bank on a
[verified bench fixture](dev-v1-board-interface.md#first-mono-audio-with-the-pedal-firmware).
Start with a known working preset in slot 1. If the fixture cannot exercise
a needed hardware path with the pedal image, record the mismatch and adapt
only that path.

Next, use the physical push encoder to browse and load those same four presets
in [#95](https://github.com/tahoma/t3k-diy-euro/issues/95), using the existing
loader and companion app. Bench diagnostics can show the browsed and active slot.
The full 61-slot selector and PRESET CV are part of
[#28](https://github.com/tahoma/t3k-diy-euro/issues/28).

Plan the 61-slot catalog, preserve the accepted payload limits, and keep
validation before erase as a requirement for the expanded workflow. Implement
legacy-bank repacking and target preflight when the Mono hardware is available
for iteration. Prefer the CLI while it meets those needs. Expanded serial
reporting and browser support can follow.

### Capability reply

If existing tools cannot establish the target and its capabilities,
use a small app-mode USB serial query for Mono preflight. The proposed request is the
single byte `C`, with one `T3K-CAPS `-prefixed JSON line in response.
Use a fresh serial session, one outstanding query and a bounded response
of at most 2,048 bytes including framing. Accept normal stream
fragmentation and ignore unrelated log lines. Reply even when the
installed bank is blank or unreadable. The inherited firmware scans
received bytes for `B` (directory) and `D` (enter DFU), so discovery
should use only the designated byte. [Current serial path](../../app/src/lib/serial.ts)

The proposed Mono reply contains the protocol version, family, active
front-end profile, capability-record revision, write readiness and
qualified DFU identity. The CLI resolves the exact `(profile, profile_revision)`
pair to a known record holding the V2 region, slot and payload limits,
and qualified chain allowlist. Change the revision when those limits
change. An unknown record or unqualified target blocks writing.

```json
{
  "protocol": {"major": 1, "minor": 0},
  "family": "t3k-eurorack",
  "profile": "mono_v1",
  "profile_revision": 1,
  "preset_write_ready": true,
  "dfu_serial": "123456789ABC"
}
```

This reply is a fixture. #21 still needs to qualify DFU identity on
hardware, and the host record must reflect measured Mono capabilities.

### Follow-on capability fields

Defer dynamic limits and chain reporting, full 61-row catalog sync,
the Eurorack browser editor and Stereo-specific behavior until after
the Mono design. The fuller reply below is a follow-on fixture. Its
chain list and USB identity illustrate the format.

```json
{
  "protocol": {"major": 1, "minor": 1},
  "family": "t3k-eurorack",
  "profile": "mono_v1",
  "profile_revision": 1,
  "firmware_build": "fixture-mono",
  "preset_write_ready": true,
  "dfu_serial": "123456789ABC",
  "bank": {"versions": [2], "rows": 61, "base": 2422210560, "max_bytes": 1835008},
  "nam": {"engine": "a2-lite", "namb_versions": [1], "max_bytes": 8192},
  "ir": {"encoding": "f32le", "channels": 1, "rate_hz": 48000, "max_packed_taps": 4096},
  "chains": [
    {"id": "nam"},
    {"id": "nam-nam"},
    {"id": "nam-ir", "max_ir_taps": 4096}
  ]
}
```

An expanded reply can report the active profile's enabled chains. The
per-chain IR limit controls playback admission, while the packed IR cap
controls storage. A chain missing from the allowlist is unavailable.
An unqualified profile can answer for diagnostics with writes disabled.
The final euT3Ks allowlist and tap limits come from #4.

The protocol version governs the reply schema. A newer major fails
closed. Within a recognized major, minor revisions may add optional
fields with existing meanings preserved. Ignore unfamiliar optional
fields and require valid values for every field used in admission.
A missing, truncated, conflicting or unqualified response prevents
Eurorack flashing. Match the bank version and NAMB version independently.
The firmware build string is for diagnostics. A release tag, the old
`B` directory and USB VID/PID are insufficient to establish capabilities.
Keep the explicitly chosen legacy Pedal workflow separate.

### Preflight and DFU handoff

1. Query the selected running module. Check its profile against the
   intended target and resolve its capability record for the Mono path.
   Preflight the exact bank image for structure, version,
   61 rows, payload size and processing support, collecting all affected
   slot numbers. Keep that validated image and capability snapshot together
   for the write. Send `D` over the same serial session only after preflight
   succeeds.
2. After re-enumeration, require the qualified DFU identity of that same
   physical unit. The proposed `dfu_serial` value is the serial that the
   qualified bootloader exposes over USB. Verify the mapping under #21
   before enabling writes, including when two otherwise identical devices
   are connected. Web Serial's port info supplies VID/PID for USB, while
   WebUSB can expose the DFU serial descriptor. Missing, ambiguous or
   mismatched identity blocks the operation. Refresh capabilities after a
   reconnect or firmware/profile change. [Web Serial port info](https://serial.spec.whatwg.org/#dom-serialport-getinfo) ·
   [WebUSB serial descriptor](https://usb.spec.whatwg.org/#dom-usbdevice-serialnumber)
3. Check the selected DfuSe alternate and compute **all** touched erase
   pages and write ranges before the first erase. Each page must be
   erasable and each write range writable according to the DFU
   descriptor, within the independently known preset window
   `[0x90600000, 0x907C0000)`. The resolved or reported region must
   agree with the project's v1 region. A matching USB identity cannot authorize ROM
   DFU, the firmware region or any other alternate. [Existing DFU writer](../../app/src/lib/webdfu.ts) ·
   [ST DFU protocol](https://www.st.com/resource/en/application_note/cd00264379.pdf)

Keep directory sync separate from the Mono preflight. A complete
catalog snapshot needs its
declared count and unique explicit slot identities, including holes.
Reject a partial or inconsistent snapshot before replacing editor state.
The inherited `B` command stops at 16 rows. #31 owns the new directory
framing and reporting, as well as the capability reply.

### Shared USB and preflight fixtures

Share one fixture manifest between the C++ reader, Python CLI and
TypeScript app. Run each case against the layer it exercises. Record
expected slot errors and instrument the host transport to verify
that failed cases issue zero erase or write calls. Start with the compact
Mono reply, an unknown or mismatched record revision, V2 bank validation,
and DFU target and range checks. The expanded-reply and catalog-sync cases
remain follow-on coverage.

| Layer            | Fixture                                                                                                                                  | Expected result                                                                                                                                                               |
| ---              | ---                                                                                                                                      | ---                                                                                                                                                                           |
| Reply            | Valid 1.0 and an additive 1.1 reply, split across reads; compatible reply with a different build tag.                                    | Parse and use the same limits. Preview and flash eligibility depend on capabilities.                                                                                          |
| Reply            | Legacy timeout, unknown major, oversized or truncated reply, missing required field, conflicting limits, unqualified profile.            | Stop before requesting DFU. An explicitly chosen legacy Pedal flow has its own rules.                                                                                         |
| Bank and profile | Sparse 61 rows with 1 = dual NAM, 17 = NAM + 2,048 taps, 61 = NAM + 2,049 taps.                                                          | Pass the test Mono allowlist above. A synthetic Stereo limit of 2,048 taps and no dual NAM reports slots 1 and 61. Slot 17 passes. Stop before DFU for the mixed Stereo case. |
| Bank validation  | Legacy four rows with holes, unknown bank or NAMB version, corrupt CRC or offset, missing asset, and cap/cap-plus-one cases.             | Legacy binary passes through host repacking; reject other invalid inputs with the correct version, bank or slot reason.                                                       |
| Directory        | 61 rows with holes versus 16 of 61, duplicate or missing row IDs, or a changed snapshot during sync.                                     | Only the complete consistent snapshot may replace the editor catalog.                                                                                                         |
| DFU identity     | Matching unit versus a second Daisy with the same VID/PID and map, missing or duplicate serial, ROM DFU or wrong alternate.              | Only the matching qualified identity and preset alternate may proceed.                                                                                                        |
| DFU ranges       | A multi-page bank with its first sector writable but a later sector absent or protected; a rounded erase page crosses the bank boundary. | Reject the whole plan with zero erase/write calls. Exercise the exact region end and end-plus-one with range-only fixtures.                                                   |

The mixed bank uses the bundled 7,980-byte A2-Lite model. Names are
`Preset 1`, `Preset 17` and `Preset 61`; IDs are zero. Slot 1 has two
copies of the NAM. Slots 17 and 61 each have one NAM and a synthetic
mono impulse with first tap 1.0 and all remaining taps zero, at
2,048 and 2,049 taps, respectively. The other 58 rows are all-zero holes.
The existing Python and TypeScript writers produced identical **52,276
bytes** with SHA-256
`cbf7858a7e95e943b1ebb165a662624232bade15ebd9027f4e386d1c3e63b289`.
The byte match verifies the fixture layout. The proposed capability
and transport checks are the expected results for future implementations.

## Report compatibility and preserve sound on failed requests

V2 describes the layout and has no target tag. Use a published, versioned
profile for offline validation where one exists. Treat an unqualified or
unknown target as unverified. Device writes follow the live capability
and DFU checks above.

- An empty slot keeps its number and CV address.
- An invalid bank header or unsafe directory fails bank-level validation.
  Report missing or corrupt assets against their original slot when the
  directory is safe to read.
- A structurally valid preset that exceeds the target's capabilities stays
  intact in the editor and is flagged with the reason at its original slot,
  such as a second NAM or an IR longer than the advertised maximum. Keep
  its full recipe available for use with a compatible profile. Replacing
  assets, shortening an IR or clearing the slot requires an explicit edit.

If the module encounters an empty, invalid or unsupported requested slot,
report that requested slot and leave the last committed preset active. If
nothing has loaded, keep the dry route. A failed request retains its slot
number and supersedes older unpublished requests. Preserve the remembered
manual preset and the latest-stable CV policy. Treat the whole requested
chain as the unit of activation. [Selector contract](decisions/0008-61-preset-push-encoder.md) ·
[Load and indication contract](decisions/0001-stereo-ux-contract.md)

### Accepted target flash policy

Block the entire flash before the first erase if any populated preset
is unsupported by the target or otherwise fails validation. Report each
affected slot and its blocking error. Keep the editable catalog and its packed assets
available for repair. A user can explicitly replace or clear affected
slots while keeping the other preset numbers.

### Accepted USB bank update recovery

The existing front USB/QSPI updater replaces one bank in place.
V2 provides a per-NAM CRC. Structure and IR validation catch invalid
ranges and non-finite taps, while a finite changed IR or a mix of old
and new data can still pass. The browser currently checks DFU status
after writing. An end-to-end verification claim needs a qualified
readback or equivalent check.

V1 keeps single-bank V2. Recover an interrupted upload by re-uploading
the bank over front USB. Whole-bank detection and automatic rollback
are beyond this recovery policy. Holding both the old and incoming
maximum-size banks would require 3,006,208 bytes before erase alignment. [#21](https://github.com/tahoma/t3k-diy-euro/issues/21)
verifies the transfer and recovery on hardware. [#69](https://github.com/tahoma/t3k-diy-euro/issues/69)
owns settings and erase-unit allocation. These decisions are separate
from retaining a working preset when a live load fails.
[Current browser updater](../../app/src/lib/webdfu.ts) ·
[Daisy bootloader erase geometry](https://github.com/daisyaudio/libDaisy/blob/master/doc/md/_a7_Getting-Started-Daisy-Bootloader.md#detailed-behavior)

## Shared fixture cases

The existing Python and TypeScript writers produced byte-identical
banks for the rows below. Use the pinned 7,980-byte A2-Lite fixture
from `embedded/weights/a2lite.namb` and a synthetic mono impulse of
4,096 samples with tap 0 set to 1 and all others zero. For populated
logical slot `i`, the probe used `Preset {i+1}`, NAM ID `1001+i`,
and block-2 ID `2001+i` if present. This probe covers writer parity.
Admission checks and Seed behavior need separate tests.
[Python writer](../../pack_models.py) · [TypeScript writer](../../app/src/lib/bank.ts)

| Directory rows | Occupied logical slots and chains | Bank bytes |
|           ---: | ---                               |       ---: |
|              4 | 0 NAM, 3 NAM + IR                 |     32,664 |
|             17 | 0 NAM, 16 dual NAM                |     25,092 |
|             61 | 3 NAM, 16 dual NAM, 60 NAM + IR   |     52,272 |
|             61 | Every slot NAM + IR               |  1,490,172 |

A packing probe using the existing Python writer rebuilt a four-row
pedal fixture as 61 rows. It grew from 24,276 to 27,924 bytes,
including the 3,648 additional directory bytes. Presets 1 and 4
retained their packed assets, names and model IDs, including a local
asset with ID zero. The 59 empty rows became canonical all-zero rows.
This checks repacking mechanics. Target admission and migration
still need their own tests.

Use the [mixed bank fixture](#shared-usb-and-preflight-fixtures)
for a direct device request as well. Request slot 1 against the
synthetic Stereo capabilities and confirm the last committed sound
continues, or the device stays dry at startup. Confirm that unsupported
and missing assets retain their slot identity when reported or edited.

The shared negative corpus should cover count 62, a truncated table,
an unsupported V2 version, a misaligned or overlapping blob, a range
overrun, a second NAM and IR in the same row, a CRC-mismatched NAM,
an oversized or incompatible NAM, a claimed but empty IR, a 4,097-tap
IR, NaN and infinity taps, and a truncated serial directory at row 16.
Check a valid one-tap IR alongside the 4,096-tap case. The 17-row case exercises
layout and reporting past the inherited truncation. The canonical
native writer still emits 61 rows.

[#25](https://github.com/tahoma/t3k-diy-euro/issues/25) implements the
bounded firmware reader, [#26](https://github.com/tahoma/t3k-diy-euro/issues/26)
the CLI validation, [#31](https://github.com/tahoma/t3k-diy-euro/issues/31)
capabilities and directory reporting, and
[#32](https://github.com/tahoma/t3k-diy-euro/issues/32) editor and migration.
[#69](https://github.com/tahoma/t3k-diy-euro/issues/69) and
[#70](https://github.com/tahoma/t3k-diy-euro/issues/70) own settings durability.
