#!/usr/bin/env python3
"""Check candidate SEL.CV loading, quantization and D26 decision currents."""

import math
from itertools import product

from verify_selector_cv import (
    ADC_LSB_V,
    BUFFER_GAIN,
    BUFFER_OFFSET_V,
    HYSTERESIS_V,
    INPUT_CURRENT_LIMIT_A,
    INPUT_OHM,
    NOISE_V,
    REFERENCE_A_V,
    SLOT_COUNT,
    SLOT_STEP_V,
    STATIC_ERROR_V,
    loaded_tip,
)

ADC_DIVIDER = 10_000 / (10_000 + 1_500 + 2.5)
NORMAL_PULLUP_OHM = 1.8e6
DETECTOR_SERIES_OHM = 1e6


def tolerance_corners(nominal, tolerance):
    return nominal * (1 - tolerance), nominal * (1 + tolerance)


def selector_margin():
    minimum_guard = math.inf
    trials = 0
    for slot, resistance, source_error, error_sign in product(
        range(SLOT_COUNT), (0, 100, 1000), (-0.010, 0, 0.010), (-1, 1),
    ):
        center = slot * SLOT_STEP_V
        tip = loaded_tip(center + source_error, resistance)
        adc = ADC_DIVIDER * (BUFFER_OFFSET_V + BUFFER_GAIN * tip)
        code = round(adc / ADC_LSB_V)
        assert 0 < code < 4095
        indicated = (code * ADC_LSB_V / ADC_DIVIDER - BUFFER_OFFSET_V) / BUFFER_GAIN
        error = abs(indicated + error_sign * (STATIC_ERROR_V + NOISE_V) - center)
        minimum_guard = min(minimum_guard, SLOT_STEP_V / 2 - HYSTERESIS_V - error)
        trials += 1
    assert minimum_guard > 0
    return trials, minimum_guard


def detector_corners():
    patched_drive = math.inf
    empty_drive = math.inf
    overlap_current = 0
    stable_tip_current = 0
    for rail, bias, r_tip, r_pull, r_series, r_high, r_low, threshold_offset in product(
        (4.7, 5.3), (REFERENCE_A_V - 0.020, REFERENCE_A_V + 0.020),
        tolerance_corners(INPUT_OHM, 0.001),
        tolerance_corners(NORMAL_PULLUP_OHM, 0.01),
        tolerance_corners(DETECTOR_SERIES_OHM, 0.01),
        tolerance_corners(22_000, 0.01), tolerance_corners(100_000, 0.01),
        (-0.020, 0.020),
    ):
        threshold = rail * r_low / (r_low + r_high) + threshold_offset
        empty_voltage = (rail * r_tip + bias * r_pull) / (r_tip + r_pull)
        empty_resistance = r_tip * r_pull / (r_tip + r_pull)
        patched_drive = min(patched_drive, (rail - threshold) / (r_pull + r_series))
        empty_drive = min(empty_drive, (threshold - empty_voltage) / (empty_resistance + r_series))
        for tip in (-0.015, 5.015):
            i_tip = (tip - bias) / r_tip
            stable_tip_current = max(stable_tip_current, abs(i_tip))
            overlap_current = max(overlap_current, abs(i_tip + (tip - rail) / r_pull))
    assert patched_drive > 0 and empty_drive > 0
    assert stable_tip_current < INPUT_CURRENT_LIMIT_A
    return patched_drive, empty_drive, overlap_current, stable_tip_current


def main():
    trials, guard = selector_margin()
    patched, empty, overlap, stable = detector_corners()
    rounding = ADC_LSB_V / (2 * ADC_DIVIDER * BUFFER_GAIN)
    assert rounding < 0.001
    conservative_guard = (
        SLOT_STEP_V / 2 - 0.010 - INPUT_CURRENT_LIMIT_A * 1000
        - STATIC_ERROR_V - NOISE_V - rounding - HYSTERESIS_V
    )
    assert conservative_guard > 0
    print(f"{trials} selector cases, minimum modeled margin {guard * 1e3:.3f} mV")
    print(f"Full 4.0 uA loading allowance, guard {conservative_guard * 1e3:.3f} mV")
    print(f"Selector stable resistor current at worst endpoint {stable * 1e6:.3f} uA")
    print(f"Transient contact overlap, resistor current only {overlap * 1e6:.3f} uA")
    print(f"D26 decision current before leakage: {patched * 1e9:.0f} nA patched, "
          f"{empty * 1e9:.0f} nA empty")


if __name__ == "__main__":
    main()
