"""Reproduce the design sensitivities in docs/eurorack/audio-interface-review.md.

Uses fixed snapshot inputs. Recheck the CAD and Seed3 mode before reuse.
Voltages are AC peak except for the noise calculation. Gains are magnitudes.
"""

from itertools import product
from math import inf, log10, pi, sqrt


# R201–207 or R211–217, followed by R222–224 on the Stereo normal.
DIRECT = (100_000, 75_000, 1300, 200, 10_000, 100_000, 82)
NORMAL = (100_000, 4700, 4700)
LOAD = 10_000


def db(ratio):
    return 20 * log10(ratio)


def gains(resistors, receiver):
    """Tip to ADC and DAC to loaded jack, with an optional normal buffer."""
    rin, rf, top, bottom, drive, feedback, series, *normal = resistors
    shunt = 1 / (1 / bottom + 1 / receiver)
    if normal:
        ground, boost, isolation = normal
        # R211 terminates R224 AND sets the gain. Count its tolerance once.
        preamp = (1 + boost / ground) * rf / (isolation + rin)
    else:
        preamp = rf / rin
    return preamp * shunt / (top + shunt), feedback / drive * LOAD / (LOAD + series)


def dry_range(normal, receivers):
    values = DIRECT + (NORMAL if normal else ())
    corners = product(*[(r * .99, r * 1.01) for r in values])
    levels = []
    for resistors in corners:
        for receiver in receivers:
            adc, dac = gains(resistors, receiver)
            levels.append(db(adc * dac))
    return min(levels), max(levels)


def output(frequency, capacitance):
    """Return magnitudes for 10 V peak at the jack. Assume an ideal summing node."""
    jw = 2j * pi * frequency
    load_current = 10 * (1 / LOAD + jw * capacitance)
    amp = 10 + load_current * DIRECT[6]
    feedback_current = amp * (1 / DIRECT[5] + jw * 15e-12)
    return abs(amp), abs(feedback_current * DIRECT[4]), abs(load_current + feedback_current)


def main():
    for z in (inf, 5000):
        adc, dac = gains(DIRECT, z)
        print(f"Receiver {z:g} ohm, 20 Vpp at each jack, midband")
        print(f"  ADC {10*adc:.6f} Vpk, DAC {10/dac:.6f} Vpk, "
              f"dry {db(adc*dac):+.5f} dB, unity trim {1/(adc*dac):.6f}")
    for normal in (False, True):
        for loads in ((5000,), (4000, 6000)):
            lo, hi = dry_range(normal, loads)
            print(f"Normal {normal}, ohm {loads}, dry {lo:+.5f} to {hi:+.5f} dB, "
                  f"span {hi-lo:.5f} dB")
    for f, c in ((0, 0), (20_000, 2e-9)):
        amp, dac, current = output(f, c)
        print(f"Driver (f={f} Hz, C={c:g} F, zero denotes midband approximation) "
              f"{amp:.5f} Vpk, DAC {dac:.5f} Vpk, {current*1000:.4f} mA peak")
    gain = 10 ** (.5 / 20)
    peak = 10 * gain * (1 + DIRECT[6] * 1.01 / LOAD)
    print(f"+0.5 dB, high series resistance, 10.70 V swing: {1000*(10.7-peak):.2f} mV left")
    # Output amplifier and gain network only. White, independent, rectangular band.
    thermal = 4 * 1.380649e-23 * 300 / (1 / DIRECT[4] + 1 / DIRECT[5])
    noise_gain = 1 + DIRECT[5] / DIRECT[4]
    noise = sqrt(((16e-9)**2 + thermal) * (20_000 - 20)) * noise_gain * LOAD / (LOAD + DIRECT[6])
    ceiling = .775 * 10 ** (-80 / 20)
    print(f"Output subset {noise*1e6:.2f} uV RMS, "
          f"independent remainder {sqrt(ceiling**2-noise**2)*1e6:.2f} uV RMS")


if __name__ == "__main__":
    main()
