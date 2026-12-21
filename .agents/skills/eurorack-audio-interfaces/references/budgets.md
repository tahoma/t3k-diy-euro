# Audio calculations

## Levels and loading

For symmetric AC about a stated center, peak is half the peak-to-peak span.
Divide peak by √2 for a sine, √3 for a triangle or 1 for an ideal 50% square
to get AC RMS. For asymmetric or complex signals measure extrema and RMS over
a stated window. Record DC separately. Use `20 log10(Vrms / 0.775 V)` for dBu
and 1 V RMS for the dBV reference. State the digital full-scale convention.

- Model source resistance and input load at the same frequency. For a source
  driving a series impedance Zs into Zl, the ratio is `Zl / (Zs + Zl)`.
  Include every parallel branch and the actual receiver behind the coupling
  network. A generator calibrated into a termination may read differently
  on a high-impedance input. Measure at the jack.
- Calculate the **loaded** feedback and divider ratios before multiplying
  gains. Use one variable per physical component, including a resistor that
  both terminates one network and sets the next gain. Use nodal analysis for
  interacting stages. For a passive bypass, solve the new source and load
  circuit after switching.
- At the jack use `I = V (1/R + j 2π f C)` for a parallel load. Outside
  feedback, a series isolator needs `Vdriver = Vjack + I Rseries`. Add feedback
  and other branch currents as phasors. Verify the output impedance limit
  including the amplifier and interconnect. With a resistive test load and
  linear stages, `Zout = Rload (Vopen / Vloaded − 1)` using complex voltages.
- For a sine the required slew is `2π f Vpeak`. Check large-signal bandwidth,
  thermal limits and capacitive stability separately. Use the actual transfer
  at both band edges relative to the reference frequency. For a single pole
  `fc = 1/(2π RC)` use the resistance seen across the capacitor. Include each
  analog and digital filter once. Small high-pass losses can accumulate.

## Calibration and uncertainty

Measure each converter independently in its operating mode. For a known clean
sine at the ADC interface with sample peak fraction a, estimate `A = Vpk / a`.
For a known digital sine fraction d, measure `D = Vpk / d` at the loaded DAC
interface. Repeat at several safe levels to establish linearity and look for
earlier clipping. Record channel, firmware and calibration reference planes.
Under this peak convention the ADC level is `20 log10(Vpk / A)` dBFS.

For an actual digital dry path the magnitude is
`|Ginput| × (D/A) × |dry coefficient| × |Goutput|`. Account for polarity
and latency independently. Work out available coefficient range, quantization,
reset behavior and drift. A correction cannot restore clipped samples. Never
reuse an absolute maximum as full scale or apply a load loss twice.

Bound ratio errors with opposing extremes, preserving correlations and shared
components. Calculate channel spread as `20 log10(Gmax / Gmin)` for positive
magnitudes when opposing corners can coexist. Refer offsets through DC paths
and noise gain, including bias currents, leakage, grounds and references.
An inverting stage with a stiff source has noise gain `1 + Rf/Rin`.
AC coupling can remove incoming DC while leaving downstream offset and startup
transients. Check the input common-mode trajectory as well as the output swing.
Compute both margins from the actual DC center. An accepted gain tolerance can
still run into a swing limit at the largest input.

## Voltage screen

Run from the skill folder with Python 3.9 or later.

```sh
python3 scripts/headroom.py --wave sine --vpp 2 \
  --node buffer 1 0 -2 2 --node inverted -1.5 2.5 0.4 3.9
```

Use exactly one of `--vpp`, `--peak`, `--rms` (positive AC volts) and a
`--wave` of `sine`, `triangle` or `square`. Each node takes a unique label,
**total signed AC gain from the same source**, local DC center and low/high
linear limits in volts. Supply the solved DC center at every node. Use
`'?' '?'` if its limits are unknown. Run separate cases for different loads,
sources and corners. Add signed gains for copies of a common waveform that
are in phase or inverted. For same-frequency sines with other phase shifts,
use the magnitude of the phasor sum relative to the reference input.
Check each branch before the sum. Equal opposing gains
give zero AC, so the script still checks DC but reports null dBu and no source
ceiling there. Check residuals from gain and phase mismatch separately.

The JSON gives demanded levels before clipping, the smaller signed local margin
and the maximum source peak per known node. An out-of-range DC center has no
feasible source peak. Resolve such a violation before using the ranking of
finite source ceilings. In the example
the inverted stage needs 4.0 V at its upper extreme, 0.1 V too much. Exit 1
means exceeded, 3 means incomplete without a known violation, 0 means all
listed windows contain the demand and 2 means invalid arguments. Zero margin
gives no reserve. The script does not solve loading, distortion or stability.

## Noise and artifacts

Convert the specified noise ceiling to RMS at the named node. Integrate noise
density squared times squared transfer over the measurement bandwidth.
A flat resistor source at absolute temperature T contributes `√(4 k T R B)`
volts RMS over bandwidth B. Include amplifier voltage and current noise,
converters, references and returns. Sum independent powers. For a ceiling L
and modeled RSS N below L, the independent remainder is `√(L² − N²)`.
Handle coherent spurs separately. Match filters, weighting and terminations.

For THD+N compare residual RMS to fundamental RMS at the specified amplitude,
frequency, load and bandwidth. Budget known harmonics by phase or bound them
conservatively. Check analyzer residual with the same setup. For isolation,
break intentional normals, terminate quiet inputs, compare quiet to driven
outputs and reverse the channels. Verify empty-jack behavior separately.
Record startup, overload recovery, control feedthrough and switching artifacts
outside the steady-state noise measurement.
