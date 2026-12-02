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

A core-side pull-up and a front-end coding leg to analog return form a divider.
Decode the ratio `x = V_ID / V_REF`. The reference is the ADC reference domain. The processor
pull-up uses Seed3 H21/3V3A, whose tracking of the actual ADC reference is a bench check.

Each code uses one standard E24 coding resistor against the 10 kΩ pull-up. The ratio in
the table is the nominal divider output. The original `0x0`–`0x2` acceptance windows stay fixed.
For `0x3`–`0xF`, the existing windows use the nominal divider output rounded to
the nearest 10-bit count, with bounds 16 counts on either side. Each window includes
its lower bound and excludes its upper bound. Windows span 32 counts (3.125% of full
scale). The closest neighboring windows have 22 invalid counts (2.15% of full scale)
between them. The [Dev v1 divider table](dev-v1-audio-and-id.md#panel-id-shunt) lists the
fitted parts, tolerance corners and sourcing.

The pinned libDaisy `AdcHandle` configures ADC1 for 16-bit conversion. Its default 32×
oversampling right-shifts the sum by five bits. `Get()` returns a `uint16_t` and `GetFloat()`
divides by 65,536. The 16-bit column below describes that API scale. The table also shows the
equivalent 10-bit thresholds. Each threshold is a multiple of one 10-bit count.
ST reports about 12 effective bits under its single-ended characterization conditions.
Board-level error, noise and settling still require
measurement. The current pedal firmware only scans A0–A5.
[Pinned libDaisy ADC driver](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/per/adc.cpp#L228) ·
[STM32H750 datasheet, Table 174](https://www.st.com/resource/en/datasheet/stm32h750ib.pdf#page=268)

## Permanent code map

The following table is generated from [resource-allocation.json](resource-allocation.json).
Code `0x0` is **Dev v1**, the initial development-board identity for the modules. Its channel count
and sensing capabilities remain to be defined; assigning its identity does not qualify an operational
profile or enable MIDI. Codes `0x1` and `0x2` identify **Mono v1 (T3K)** and **Stereo v1 (ST3K)**.
Codes `0x3` and `0x4` identify **Mono v2** and **Stereo v2** using the existing 2.7 kΩ and 3.9 kΩ
bands. Distinct identities let firmware select each panel revision's profile explicitly once it is
supported. Both revisions require PRESET CV insertion detection for the push-encoder selector.
Hardware qualification and firmware support for the v2 identities remain open. The eight other
parameter/bypass presence flags require separate qualification before use.
Code `0x5` identifies the Processor-mated **Dev v2** fixture. Populate one 5.1 kΩ E24 coding
resistor to AGND using the existing `0x5` window. Keep the selectable divider on Dev v1 for
experiments. Use resistor rework on Dev v2 if an experiment requires a different identity on a
mated stack. [Fixture design #112](https://github.com/tahoma/t3k-diy-euro/issues/112)

Codes `0x6`–`0xF` remain reserved. Firmware must reject a recognized band as unsupported unless
it has an explicitly supported profile for that identity.

The machine map separates `preset_cv_presence_required` from `preset_cv_presence_qualified`.
For both revisions of the mono and stereo front ends these are `true` and `false`, respectively.
Dev v1, Dev v2 and unassigned codes keep both unspecified. The older `presence_sensing` field records qualification of future MIDI sensing,
not whether PRESET detection is required. Its `false` values must not cause firmware to ignore the
required PRESET flag or claim that it is already usable. #24/#28 must qualify patched-0 V-safe PRESET
detection before an operational module profile can claim that capability. #56 owns qualification of
the additional future MIDI sensing and arbitration.

On 2026-11-28, the initial plan inserted Dev v1 at `0x0`, shifting Mono v1 from `0x0` to
`0x1` and Stereo v1 from `0x1` to `0x2` while retaining the original windows. The 2026-11-29
one-resistor revision moved the unassigned windows around the actual E24 ratios before
board fabrication or ID firmware implementation. Adding Mono v2 and Stereo v2 keeps all 16
window edges, coding resistors and invalid rail bands as defined by that revision. The push-encoder
and required PRESET detection remain tied to issue #7.

<!-- FRONTEND_ID_BANDS_START -->
| Code  | Coding resistor | Nominal (% Vref) | Accepted V_ID / V_REF   | libDaisy sample (16-bit) | 10-bit example | Assignment                                                                                      |
| ---   | ---             | ---              | ---                     | ---                      | ---            | ---                                                                                             |
| `0x0` | 330 Ω           | 3.1946%          | `[1/64, 3/64)`          | `[1024, 3072)`           | `[16, 48)`     | `dev_v1`; capabilities TBD; no automatic profile enablement                                     |
| `0x1` | 1 kΩ            | 9.0909%          | `[5/64, 7/64)`          | `[5120, 7168)`           | `[80, 112)`    | `mono_v1`; 1 channel; PRESET presence required, unqualified; future MIDI sensing unqualified    |
| `0x2` | 1.8 kΩ          | 15.2542%         | `[9/64, 11/64)`         | `[9216, 11264)`          | `[144, 176)`   | `stereo_v1`; 2 channels; PRESET presence required, unqualified; future MIDI sensing unqualified |
| `0x3` | 2.7 kΩ          | 21.2598%         | `[101/512, 117/512)`    | `[12928, 14976)`         | `[202, 234)`   | `mono_v2`; 1 channel; PRESET presence required, unqualified; future MIDI sensing unqualified    |
| `0x4` | 3.9 kΩ          | 28.0576%         | `[271/1024, 303/1024)`  | `[17344, 19392)`         | `[271, 303)`   | `stereo_v2`; 2 channels; PRESET presence required, unqualified; future MIDI sensing unqualified |
| `0x5` | 5.1 kΩ          | 33.7748%         | `[165/512, 181/512)`    | `[21120, 23168)`         | `[330, 362)`   | `dev_v2`; capabilities TBD; no automatic profile enablement                                     |
| `0x6` | 6.8 kΩ          | 40.4762%         | `[199/512, 215/512)`    | `[25472, 27520)`         | `[398, 430)`   | Reserved; unassigned                                                                            |
| `0x7` | 9.1 kΩ          | 47.644%          | `[59/128, 63/128)`      | `[30208, 32256)`         | `[472, 504)`   | Reserved; unassigned                                                                            |
| `0x8` | 12 kΩ           | 54.5455%         | `[543/1024, 575/1024)`  | `[34752, 36800)`         | `[543, 575)`   | Reserved; unassigned                                                                            |
| `0x9` | 15 kΩ           | 60%              | `[299/512, 315/512)`    | `[38272, 40320)`         | `[598, 630)`   | Reserved; unassigned                                                                            |
| `0xA` | 20 kΩ           | 66.6667%         | `[667/1024, 699/1024)`  | `[42688, 44736)`         | `[667, 699)`   | Reserved; unassigned                                                                            |
| `0xB` | 27 kΩ           | 72.973%          | `[731/1024, 763/1024)`  | `[46784, 48832)`         | `[731, 763)`   | Reserved; unassigned                                                                            |
| `0xC` | 36 kΩ           | 78.2609%         | `[785/1024, 817/1024)`  | `[50240, 52288)`         | `[785, 817)`   | Reserved; unassigned                                                                            |
| `0xD` | 56 kΩ           | 84.8485%         | `[853/1024, 885/1024)`  | `[54592, 56640)`         | `[853, 885)`   | Reserved; unassigned                                                                            |
| `0xE` | 100 kΩ          | 90.9091%         | `[915/1024, 947/1024)`  | `[58560, 60608)`         | `[915, 947)`   | Reserved; unassigned                                                                            |
| `0xF` | 300 kΩ          | 96.7742%         | `[975/1024, 1007/1024)` | `[62400, 64448)`         | `[975, 1007)`  | Reserved; unassigned                                                                            |
<!-- FRONTEND_ID_BANDS_END -->

At a 3.3 V reference the acceptance windows are about 103.1 mV wide and adjacent
windows are separated by at least 70.9 mV. Verify the ratios against the actual reference.

The [Dev v1 panel ID selector](dev-v1-audio-and-id.md#panel-id-shunt) provides
one shunt position for each of the 16 voltage bands. Positions `0x0`–`0x5`
emulate the six assigned identities. Positions `0x6`–`0xF` let the bench
fixture exercise the reserved codes and their rejection path. An empty
selector exercises invalid-high.

## Invalid and unsupported readings

Ratios below `1/64` or at or above `63/64` are invalid rail zones. In the libDaisy scale those are
`raw < 1024` and `raw >= 64512`. Open and short divider connections are intended to land near those
rails. A rail reading alone does not diagnose its physical cause. Every gap
between accepted windows is also invalid. An unstable reading must not choose a profile. Distinguish
an invalid level from a valid but unassigned/unsupported code in diagnostics.

#24 samples a stable supported code before enabling variant-specific audio operation, latches it
for the boot and defines explicit invalid-ID startup behavior. Continued ADC scans must not change
the selected profile during use. Front ends are exchanged only with power off. Never round a gap to
the closest code or fall back silently to another channel count or capability set.

## Processor identity provision

[ADR 0009](decisions/0009-processor-id-on-spi-select.md) adopts a local
pull-up and coding-resistor footprint on the Processor from the first
layout. A fitted pull-up and unstuffed coding resistor define
**Processor ID `0x0`**. Later fitted values may define other windows.
Read and latch A10/D25/PA0/Seed header 32 only at startup when decoding
is enabled, then release it for its preferred runtime software CS role
on `EXP_GPIO_D25` at J1.30. Keep the continuous A0–A7 scan and the
independent front-end ID table above. The exact bias, coding windows,
boot implementation and future SPI peripheral remain open.
[Internal expansion](interfaces.md#required-encoder-and-internal-spare-gpio-connector)

## Assignment and qualification rules

- Keep assigned codes and windows stable. Never reuse an assigned code for a different front-end
  revision or capability set. Leave unused codes unassigned until needed.
- Assign a future code through a reviewed update to this map, the machine-readable profile table
  and firmware support. Record channel count and explicit capabilities; a number alone does not
  enable source-aware MIDI behavior.
- Both revisions of Mono and Stereo require PRESET insertion detection, including a patched 0 V. #24/#28 qualify
  this capability; an identity match alone is not evidence that its detector works. The accepted
  61-slot selector retains PRESET CV at index 6, with nominal slot centers `V = stable_id / 12`
  from 0 to +5 V. Manual/CV behavior is accepted in ADR 0008; capture, display, persistence and
  physical qualification remain implementation work in #7/#28/#69/#70.
- A future front end with additional MIDI source sensing requires explicit qualification under #56.
  An inactive LOW from an unequipped or unqualified presence interface means unknown, not unpatched.
  Do not infer additional sensing support from the required PRESET capability.
- #14/#20/#34 choose the reference/return, divider parts, inter-board contact and safe powered/unpowered
  implementation. #24 qualifies acquisition impedance, sample time, startup stability and decoding.
- Check resistor, reference and converter error, leakage, loading, noise and temperature corners
  against the windows and guard bands. For a new assignment, use a stocked single coding resistor
  and qualify the full error range.

Run `python3 tools/check_eurorack_resources.py --self-test --check` after changes. Regenerate this
marked table with `--frontend-id-table` and the interface pin table with `--table`. The checker
validates the digital contract; electrical measurements and supported-profile timing remain open.
