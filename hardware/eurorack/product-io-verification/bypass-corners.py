"""Bound the product LM2903P divider threshold and gate-input RC delay."""

from itertools import product
from math import log


def corners(reference_bottom, resistor_tolerance, capacitor_tolerance):
    # Voltages at the shutdown/rail-ramp boundaries require separate bench tests.
    resistors = (100e3, reference_bottom, 100e3, 100e3, 22e3, 2.2e6, 4.7e3, 100e3)
    capacitor_bounds = tuple(1e-9 * (1 + sign * capacitor_tolerance) for sign in (-1, 1))
    limits = [
        (4.70, 5.30),   # Control supply
        (0, 1e3),       # Gate source resistance
        (-15e-3, 15e-3),  # Input offset
        (0, 500e-9),    # Each bipolar comparator input sources bias current
        (0, 500e-9),
        (0, 500e-9),
        (0, 5e-6),      # BAT46 at up to 1.5 V reverse and 60 C junction
        (0, 0.7),       # Open-collector low voltage
        (0, 1e-6),      # Open-collector leakage in the high state
        capacitor_bounds,
    ]
    minimum = [float('inf')] * 7
    maximum = [float('-inf')] * 7
    factors = (1 - resistor_tolerance, 1 + resistor_tolerance)
    for errors in product(factors, repeat=len(resistors)):
        (
            ref_top, ref_bottom, tip_series, sense_series, sense_bottom,
            feedback, pull_up, pull_down,
        ) = (resistance * factor for resistance, factor in zip(resistors, errors, strict=True))
        for supply, source, offset, bias_a, bias_b, bias_sense, diode, low, leakage, cap in product(*limits):
            tip_resistance = tip_series + source
            ladder = tip_resistance + sense_series
            conductance = 1 / ladder + 1 / sense_bottom + 1 / feedback
            reference = (supply / ref_top + bias_a + bias_b) / (1 / ref_top + 1 / ref_bottom)
            trip = reference + offset
            high = (supply / pull_up + trip / feedback - leakage) / (
                1 / pull_up + 1 / pull_down + 1 / feedback
            )

            thresholds = []
            delays = []
            midpoints = []
            for output, start, end in ((low, 1, 3), (high, 3, 1)):
                # Until the transition, the comparator holds its previous output.
                injection = output / feedback + bias_sense - tip_resistance * diode / ladder
                initial = (start / ladder + injection) / conductance
                final = (end / ladder + injection) / conductance
                midpoint = trip + sense_series * (
                    trip / sense_bottom + (trip - output) / feedback - bias_sense
                )
                threshold = midpoint + tip_resistance * ((midpoint - trip) / sense_series + diode)
                thresholds.append(threshold)
                midpoints.append(midpoint)
                delay = float('inf')
                if min(initial, final) < trip < max(initial, final):
                    delay = -cap / conductance * log((trip - final) / (initial - final))
                delays.append(delay)

            readings = (*thresholds, thresholds[0] - thresholds[1], *delays, *midpoints)
            for index, value in enumerate(readings):
                minimum[index] = min(value, minimum[index])
                maximum[index] = max(value, maximum[index])
    return list(zip(minimum, maximum, strict=True))


if __name__ == '__main__':
    # 1% marking plus a 0.65% allowance for 100 ppm/C over a 65 C change.
    results = corners(4020, 0.0165, 0.20)
    names = ('rise V', 'fall V', 'hysteresis V', 'rise s', 'fall s',
             'rise clamp midpoint V', 'fall clamp midpoint V')
    for name, (lower, upper) in zip(names, results, strict=True):
        print(f'{name}: {lower:.6g} .. {upper:.6g}')
    for lower, upper in results[:2]:
        assert 1 < lower <= upper < 3
    assert results[2][0] > 0
    assert all(upper < 1e-3 for _, upper in results[3:5])
    assert all(upper < 1.5 for _, upper in results[5:])
