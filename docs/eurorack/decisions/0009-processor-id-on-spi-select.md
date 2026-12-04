# Provision startup Processor identity on D25

- Status: Accepted first-board provision. Firmware decoding and external loading qualification are deferred.
- Owning issue: [#34](https://github.com/tahoma/t3k-diy-euro/issues/34)
- Date: 2026-12-02
- Decision owner: Tahoma
- Related records: [ADR 0005](0005-seed3-resource-allocation.md), [ADR 0004](0004-midi-expansion-reservation.md)

## Decision

Provide two resistor footprints local to the Processor from the first
layout. Place a pull-up from D25/A10 to a qualified Seed-referenced rail
and an optional coding resistor from D25 to its quiet return. The first
ID-capable stuffing fits the bias and leaves the coding resistor
unstuffed. This produces a defined high reading for **Processor ID
`0x0`**, the baseline Processor profile. Later stuffed coding resistors
can set interior voltage bands. Processor codes are independent of the
[A7 front-end ID table](../frontend-identification.md).

Keep D25/PA0/Seed header 32 as generic GPIO on `EXP_GPIO_D25` at J1.30. When Processor
ID is enabled, sample A10 after the bias and ADC reference settle and latch one valid code
for the boot before driving D25 or enabling an attached device. The continuous A0–A7 scan
and its indices stay the same. An assembly without fitted bias has no defined analog
identity. Leave decoding disabled in that case.

## Rationale and constraints

The external bias provides a known startup value when the STM32 internal pulls are off in
analog mode. Size the bias and divider for ADC acquisition, input leakage, rail tracking,
and stock-pedal `LED_PRESET_2` loading. An open coding resistor or high fault can read as
`0x0`; avoid inferring capability from an ambiguous reading.

Any future circuit using J1.30 must preserve the qualified ID voltage bands and input
limits during reset, recovery and ADC acquisition. Review both directions of partial-power
injection with USB-only, rack-only and mixed supplies. Exact new codes and attached device
requirements remain design choices. [Seed allocation](../interfaces.md#seed3-resource-allocation)

## Handoff

[#34](https://github.com/tahoma/t3k-diy-euro/issues/34) captures the
footprints, stuffing and continuity in the Processor schematic.
[#35](https://github.com/tahoma/t3k-diy-euro/issues/35) reserves the
lands and space in both Processor placement variants. Check the
populated bias, unstuffed code position and J1.30 continuity during
mated bring-up under [#128](https://github.com/tahoma/t3k-diy-euro/issues/128)
and assembled-carrier verification under [#81](https://github.com/tahoma/t3k-diy-euro/issues/81).
Whenever decoding is adopted, add boot-latch fixtures under
[#24](https://github.com/tahoma/t3k-diy-euro/issues/24) for `0x0`,
a representative later code, invalid readings and unchanged A0–A7
acquisition. Qualify the actual J1.30 device and its startup loading before enabling it.
