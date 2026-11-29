# Analog front-end identification

Owner: [#5](https://github.com/tahoma/t3k-diy-euro/issues/5). This is the initial coding contract for
one firmware image supporting multiple front ends. It defines code assignments and voltage windows;
it does not claim a divider circuit, ADC accuracy or physical front end has been qualified.
See [interfaces](interfaces.md#analog-front-end-identification) and
[ADR 0005](decisions/0005-seed3-resource-allocation.md).

## Signal and decoding convention

`FRONTEND_ID_ADC` uses **A7 / D22 / PA5 / physical Seed header 29**, ADC-array index **7**.
The six parameter pot/CV pairs retain indices **0–5**. The PRESET CV-only path remains **A6 / D21 / PC4 / header 28**, at index **6**. Manual preset selection
uses the accepted push encoder on D3/D4/D5, with required `CV_PRESET_PRESENT` on
**D26 / PD11 / physical header 33**. Retaining PRESET CV does not release an ADC input. No extra
connector contact is needed for each additional identity code.

A core/reference-side resistor and a front-end coding resistor to analog return form a divider.
Design it ratiometrically: `x = V_ID / V_REF`, represented by a 16-bit ADC sample as `raw / 65536`.
The reference is the qualified ADC reference domain, not an assumed exact 3.300 V rail. Preserve
these fractions if the acquisition representation changes. Do not compare a raw ADC reading with
nominal millivolt thresholds while ignoring reference or converter errors.

For code `n` from 0 to 15:

- Nominal center: `(2n + 1) / 32` of full scale; 16-bit center `2048 + 4096n`.
- Accepted window: `[(4n + 1) / 64, (4n + 3) / 64)`; 16-bit interval
  `[1024 + 4096n, 3072 + 4096n)`.
- The lower bound is included; the upper bound is excluded. Each window is 3.125% of full scale,
  with a 3.125% guard gap to the next window. Half-width is 1.5625% of full scale.

## Permanent code map

The following table is generated from [resource-allocation.json](resource-allocation.json).
Code `0x0` is **Dev v1**, the initial development-board identity for the modules. Its channel count
and sensing capabilities remain to be defined; assigning its identity does not qualify an operational
profile or enable MIDI. Codes `0x1` and `0x2` identify **mono v1 (T3K)** and **stereo v1 (ST3K)**, respectively.
Both module profiles now **require PRESET CV insertion detection** for the accepted push-encoder
selector. This is a design requirement, not a claim that detection is implemented or qualified.
The eight other parameter/bypass presence flags stay reserved for future MIDI and are ignored by v1.
Codes `0x3`–`0xF` remain reserved without an assigned identity or capabilities; a decoder may recognize
their voltage band, but firmware must reject them as unsupported until an explicit assignment is adopted.

The machine map separates `preset_cv_presence_required` from `preset_cv_presence_qualified`.
For mono v1 and stereo v1 these are `true` and `false`, respectively; Dev v1 and unassigned codes keep
both unspecified. The older `presence_sensing` field records qualification of future MIDI sensing,
not whether PRESET detection is required. Its `false` values must not cause firmware to ignore the
required PRESET flag or claim that it is already usable. #24/#28 must qualify patched-0 V-safe PRESET
detection before an operational module profile can claim that capability. #56 owns qualification of
the additional future MIDI sensing and arbitration.

On 2026-11-28, the user revised the initial planning map to insert Dev v1 at `0x0`, shifting mono v1
from `0x0` to `0x1` and stereo v1 from `0x1` to `0x2`. All sixteen voltage windows remain unchanged.
This correction precedes the front-end ID firmware implementation. Issue #7 subsequently completed
the same initial module profiles with the push-encoder and required PRESET-detection contract, while
the hardware/firmware remain unimplemented. It does not allocate a new identity or change a voltage
window. Future assignments retain the stable-code policy below.

<!-- FRONTEND_ID_BANDS_START -->
| Code  | Nominal (% Vref) | 16-bit raw accepted [min, max) | Assignment                                                                                      |
| ---   | ---              | ---                            | ---                                                                                             |
| `0x0` | 3.125%           | `[1024, 3072)`                 | `dev_v1`; capabilities TBD; no automatic profile enablement                                     |
| `0x1` | 9.375%           | `[5120, 7168)`                 | `mono_v1`; 1 channel; PRESET presence required, unqualified; future MIDI sensing unqualified    |
| `0x2` | 15.625%          | `[9216, 11264)`                | `stereo_v1`; 2 channels; PRESET presence required, unqualified; future MIDI sensing unqualified |
| `0x3` | 21.875%          | `[13312, 15360)`               | Reserved; unassigned                                                                            |
| `0x4` | 28.125%          | `[17408, 19456)`               | Reserved; unassigned                                                                            |
| `0x5` | 34.375%          | `[21504, 23552)`               | Reserved; unassigned                                                                            |
| `0x6` | 40.625%          | `[25600, 27648)`               | Reserved; unassigned                                                                            |
| `0x7` | 46.875%          | `[29696, 31744)`               | Reserved; unassigned                                                                            |
| `0x8` | 53.125%          | `[33792, 35840)`               | Reserved; unassigned                                                                            |
| `0x9` | 59.375%          | `[37888, 39936)`               | Reserved; unassigned                                                                            |
| `0xA` | 65.625%          | `[41984, 44032)`               | Reserved; unassigned                                                                            |
| `0xB` | 71.875%          | `[46080, 48128)`               | Reserved; unassigned                                                                            |
| `0xC` | 78.125%          | `[50176, 52224)`               | Reserved; unassigned                                                                            |
| `0xD` | 84.375%          | `[54272, 56320)`               | Reserved; unassigned                                                                            |
| `0xE` | 90.625%          | `[58368, 60416)`               | Reserved; unassigned                                                                            |
| `0xF` | 96.875%          | `[62464, 64512)`               | Reserved; unassigned                                                                            |
<!-- FRONTEND_ID_BANDS_END -->

At a hypothetical exact 3.3 V reference, adjacent nominal centers are 206.25 mV apart and each
accepted window extends 51.5625 mV either side of its center. These are illustrations of the ratios,
not independent millivolt specifications or measured error margins.

The [Dev v1 panel ID selector](dev-v1-audio-and-id.md#panel-id-shunt) provides
one shunt position for each of the 16 voltage bands. Positions `0x0`–`0x2`
emulate the three assigned identities. Positions `0x3`–`0xF` let the bench
fixture exercise the reserved codes and their rejection path. An empty
selector exercises invalid-high.

## Invalid and unsupported readings

`raw < 1024` and `raw >= 64512` are invalid rail zones. Open/short divider connections are intended
to land near those rails, but a rail reading alone does not diagnose its physical cause. Every gap
between accepted windows is also invalid. An unstable reading must not choose a profile. Distinguish
an invalid level from a valid but unassigned/unsupported code in diagnostics.

#24 samples a stable supported code before enabling variant-specific audio operation, latches it
for the boot and defines explicit invalid-ID startup behavior. Continued ADC scans must not change
the selected profile during use. Front ends are exchanged only with power off. Never round a gap to
the closest code or fall back silently to another channel count or capability set.

## Assignment and qualification rules

- Keep the 16 code windows and adopted identities stable. Never reuse an assigned code for a
  different front-end revision or capability set. Leave unused codes unassigned until needed.
- Assign a future code through a reviewed update to this map, the machine-readable profile table
  and firmware support. Record channel count and explicit capabilities; a number alone does not
  enable source-aware MIDI behavior.
- Mono v1 and stereo v1 require PRESET insertion detection, including a patched 0 V. #24/#28 qualify
  this capability; an identity match alone is not evidence that its detector works. The accepted
  61-slot selector retains PRESET CV at index 6, with nominal slot centers `V = stable_id / 12`
  from 0 to +5 V. Manual/CV behavior is accepted in ADR 0008; capture, display, persistence and
  physical qualification remain implementation work in #7/#28/#69/#70.
- A future front end with additional MIDI source sensing requires explicit qualification under #56.
  An inactive LOW from an unequipped or unqualified presence interface means unknown, not unpatched.
  Do not infer additional sensing support from the required PRESET capability.
- #14/#20/#34 choose the reference/return, divider parts, inter-board contact and safe powered/unpowered
  implementation. #24 qualifies acquisition impedance, sample time, startup stability and decoding.
- Budget resistor/reference/converter error, leakage, loading, noise, temperature and tolerance
  corners against the fixed windows and guard bands. Pick resistor values after that analysis;
  nominal center placement alone does not establish reliable decoding.

Run `python3 tools/check_eurorack_resources.py --self-test --check` after changes. Regenerate this
marked table with `--frontend-id-table` and the interface pin table with `--table`. The checker
validates the digital contract; electrical measurements and supported-profile timing remain open.
