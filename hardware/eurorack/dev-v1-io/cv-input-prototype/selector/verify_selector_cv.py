#!/usr/bin/env python3
"""Check the nominal SEL.CV transfer and the allocated 61-slot voltage margin."""

import math
from itertools import product


INPUT_OHM = 2.20e6
REFERENCE_A_V = 2.5 * 3600 / (1400 + 3600)
REFERENCE_B_V = 2.5 * 2870 / (2100 + 2870)
BUFFER_GAIN = 1.10e6 / INPUT_OHM
BUFFER_OFFSET_V = 2 * REFERENCE_B_V - (1 + BUFFER_GAIN) * REFERENCE_A_V
ADC_LOAD_RATIO = 10_000 / (10_000 + 100 + 0.7)
ADC_LSB_V = 3.3 / 4095
SLOT_COUNT = 61
SLOT_STEP_V = 1 / 12
STATIC_ERROR_V = 0.008
NOISE_V = 0.004
HYSTERESIS_V = 0.006
INPUT_CURRENT_LIMIT_A = 4e-6


def input_current(tip_v):
    """Positive current flows from the attached CV source into the jack."""
    return (tip_v - REFERENCE_A_V) / INPUT_OHM


def loaded_tip(source, resistance):
    return (source * INPUT_OHM + REFERENCE_A_V * resistance) / (INPUT_OHM + resistance)


def adc_voltage(tip_v):
    return ADC_LOAD_RATIO * (BUFFER_OFFSET_V + BUFFER_GAIN * tip_v)


def readback(tip_v):
    code = round(adc_voltage(tip_v) / ADC_LSB_V)
    assert 0 <= code <= 4095, "ADC headroom lost in the nominal model"
    return (code * ADC_LSB_V / ADC_LOAD_RATIO - BUFFER_OFFSET_V) / BUFFER_GAIN


def check_slots():
    minimum_guard = math.inf
    worst_load_shift = 0.0
    trials = 0
    for index, resistance, source_error, read_error in product(
        range(SLOT_COUNT), (0, 100, 1000), (-0.010, 0, 0.010),
        (-(STATIC_ERROR_V + NOISE_V), STATIC_ERROR_V + NOISE_V),
    ):
        center = index * SLOT_STEP_V
        source = center + source_error
        tip = loaded_tip(source, resistance)
        indicated_voltage = readback(tip) + read_error
        distance = abs(indicated_voltage - center)
        guard = SLOT_STEP_V / 2 - HYSTERESIS_V - distance
        assert guard > 0, (index + 1, resistance, source_error, read_error, guard)
        indicated_slot = max(0, min(SLOT_COUNT - 1, math.floor(indicated_voltage / SLOT_STEP_V + 0.5)))
        assert indicated_slot == index, (index + 1, indicated_slot + 1)
        minimum_guard = min(minimum_guard, guard)
        worst_load_shift = max(worst_load_shift, abs(tip - source))
        trials += 1
    return trials, minimum_guard, worst_load_shift


def main():
    trials, margin, shift = check_slots()
    current_low = input_current(-0.015)
    current_high = input_current(5.015)
    assert max(abs(current_low), abs(current_high)) < INPUT_CURRENT_LIMIT_A
    assert adc_voltage(-0.030) > 0.0 and adc_voltage(5.030) < 3.0
    rounding = ADC_LSB_V / (2 * ADC_LOAD_RATIO * BUFFER_GAIN)
    assert rounding < 0.001

    # Ideal limits at the comparator decision boundary, where its clamp has zero bias.
    detector_reference = 2.5
    normal_pullup_ohm = 6.8e6
    protection_ohm = 1e6
    empty_normal = (3 * INPUT_OHM + REFERENCE_A_V * normal_pullup_ohm) / (INPUT_OHM + normal_pullup_ohm)
    empty_ohm = 1 / (1 / INPUT_OHM + 1 / normal_pullup_ohm) + protection_ohm
    empty_sink = (detector_reference - empty_normal) / empty_ohm
    patched_source = (3 - detector_reference) / (normal_pullup_ohm + protection_ohm)
    assert empty_sink > 0 and patched_source > 0

    conservative_guard = SLOT_STEP_V / 2 - 0.010 - 0.004 - STATIC_ERROR_V - NOISE_V - 0.001 - HYSTERESIS_V
    assert conservative_guard > 0
    print(f"{trials} modeled cases across all {SLOT_COUNT} slots, including offsets and 0/100/1000 Ω sources")
    print(f"Minimum nominal switching margin {margin*1e3:.3f} mV with hysteresis and readback allowances")
    print(f"Worst modeled load shift {shift*1e3:.3f} mV")
    print(f"Patched 0 V from 1 kΩ gives {loaded_tip(0, 1000)*1e3:.3f} mV at TIP")
    print(f"Nominal ADC endpoints {adc_voltage(0):.6f}, {adc_voltage(5):.6f} V")
    print(f"Nominal modeled ADC rounding bound {rounding*1e3:.3f} mV input-referred")
    print(f"Ideal jack load from {current_low*1e6:+.3f} to {current_high*1e6:+.3f} µA")
    print(f"Conservative guard with the full 4.0 µA jack load {conservative_guard*1e3:.3f} mV")
    print(f"2 nA summing leakage allocation corresponds to {2e-9*INPUT_OHM*1e3:.3f} mV")
    print(f"Detector threshold drive {empty_sink*1e9:.1f} nA empty sink, {patched_source*1e9:.1f} nA patched source")


if __name__ == "__main__":
    main()
