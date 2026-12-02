# Provision startup Processor identity on SPI chip select

- Status: Accepted first-board provision. Firmware decoding and SPI coexistence qualification are deferred.
- Owning issue: [#34](https://github.com/tahoma/t3k-diy-euro/issues/34)
- Date: 2026-12-02
- Decision owner: Tahoma
- Related records: [ADR 0005](0005-seed3-resource-allocation.md), [ADR 0007](0007-encoder-option-and-spi-pin-preference.md)

## Decision

Provide two resistor footprints local to the Processor from the first
layout. Place a pull-up from D25/A10 to a qualified Seed-referenced rail
and an optional coding resistor from D25 to its quiet return. The first
ID-capable stuffing fits the bias and leaves the coding resistor
unstuffed. This produces a defined high reading for **Processor ID
`0x0`**, the baseline Processor profile. Later stuffed coding resistors
can set interior voltage bands. Processor codes are independent of the
[A7 front-end ID table](../frontend-identification.md).

Keep D25/PA0/Seed header 32 on `EXP_GPIO_D25` at internal J1.30. When
Processor ID is enabled, sample A10 after the bias and ADC reference
settle, latch one valid code for the boot, and finish that acquisition
before enabling SPI. Preload D25 high before changing it to a
chip-select output. The continuous A0–A7 scan and its indices remain
the same. An assembly without the bias fitted has no defined analog
identity, so leave decoding disabled for that assembly.

## Rationale and constraints

Startup sampling shares the existing pad with runtime software CS and
preserves the SPI connector. The external bias is needed because the
STM32's internal pulls switch off in analog mode. Size the bias and
divider for ADC acquisition, leakage, rail tracking, stock-pedal
`LED_PRESET_2` output loading and the eventual CS drive. An open coding
resistor or a high fault can read as `0x0`. Give other codes distinct
windows with invalid gaps and avoid inferring features from an
ambiguous reading. [Seed allocation](../interfaces.md#seed3-resource-allocation) ·
[STM32 GPIO guidance](https://www.st.com/resource/en/application_note/an4899-debouncing-techniques-for-buttons-and-switches-stmicroelectronics.pdf#page=12)

Any future SPI peripheral must see a guaranteed inactive CS through
reset, recovery and the ADC read. Use passive high-band sharing only
when every allowed voltage stays above the selected peripheral's
worst-case high threshold and its input loading preserves the ID
windows. Otherwise isolate CS during sampling with a default-disabled
path and a peripheral-side pull-up, or revisit the pin allocation.
Check both directions of partial-power injection with USB-only,
rack-only and mixed supplies. The exact rail, resistance values, code
windows, peripheral and isolation circuit remain design choices.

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
acquisition. Qualify SPI coexistence against the actual peripheral
before enabling it.
