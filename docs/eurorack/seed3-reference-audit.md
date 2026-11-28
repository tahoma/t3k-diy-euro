# Seed3 Eurorack Dev Kit reference audit

Issue owner: [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6). Reviewed 2026-11-28.

This note records schematic evidence and ideal calculations for interface planning. Electrical
targets for this module require a separate accepted contract; no circuit here has been measured
on our hardware. The [accepted UX](decisions/0001-stereo-ux-contract.md) remains authoritative.
The kit is also a candidate R&D carrier for firmware, stereo DSP, and interface experiments;
see [development hardware compatibility](hardware-compatibility.md).

## Sources and reproducibility

- [Official documentation and assets](https://docs.daisy.audio/product/Seed3-Euro-Dev-Kit/).
- [Rev3 schematic PDF](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed-3-euro/Seed3-DevKit-Eurorack-Rev3.pdf),
  SHA-256 `dc3248b04f366be44345a8153c36b653140766714d34b1f3a7d2e44382f1e32d`.
- [Native Rev3 source](https://github.com/daisyaudio/Seed3-DevKit-Eurorack/tree/b4479f9938ebb5b6cdeb446fa8534d8f54540957/pcb/Seed3-DevKit-Eurorack-Rev3),
  tag `Rev3`, commit `b4479f9938ebb5b6cdeb446fa8534d8f54540957`.
- [Seed3 datasheet v2.1.0](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf),
  SHA-256 `c4c13c15713f8c32432917afb79a75c09c0d4f69d9cb48ee02cadcfb82fb2ede`.
- [TI TAC5242 datasheet](https://www.ti.com/lit/ds/symlink/tac5242.pdf), single-ended ADC/DAC
  full-scale specifications and hardware mode selection (Table 7-10).

Review used PDF text extraction and rendered schematic pages, cross-checked against native KiCad
sources. PDF page 2 is the Daisy/audio/CV sheet (`Seed3-DevKit-Eurorack_1.kicad_sch`);
page 3 is peripherals (`_2`); page 4 is power (`_4`).

## Analog control inputs

On page 2, CV1 uses R33 = 100 kohm, R35 = 200 kohm to the -10 V reference, and
R34 = 33 kohm in parallel with C14 = 1 nF around U2A. Ideal summing-amplifier math gives:

`V_ADC = 1.65 V - 0.33 * V_CV`

Thus -5 V maps to 3.3 V, 0 V to 1.65 V, and +5 V to 0 V. Firmware must account for the
inversion. The feedback RC pole is approximately `1/(2*pi*33k*1n) = 4.823 kHz`; this is an
analog pole, not a measured ADC scan rate or guaranteed end-to-end modulation bandwidth.

All four channels use the same nominal resistor ratios: R33/R37/R41/R46 are 100 kohm,
R34/R38/R42/R47 are 33 kohm, and R35/R36/R39/R45 are 200 kohm. C14/C15/C16/C18 are 1 nF.

The CV normal contacts are unconnected; eight separate pots are multiplexed through U12.
Our seven replacement pairs need explicit switched-source behavior. Simply putting a pot onto
the existing CV normal contact also requires matched voltage range and source impedance: a
10 kohm pot has up to 2.5 kohm wiper impedance, which changes a nominal 100 kohm input ratio
by about 2.44% in the worst ideal case. A 0-3.3 V pot through the original bipolar conditioner
does not cover the full control travel. Fixed bias used for level shifting is distinct from
the unrequested addition of the user's pot value to CV.

The conditioner operates near its supply endpoints. Usable rail margins, component tolerances,
ADC settling, overrange protection, and powered-off behavior require calculations and testing in
[#15](https://github.com/tahoma/t3k-diy-pedal/issues/15); a nominal transfer equation does not
establish those limits.

## Audio paths

Page 2 inputs use 100 kohm input and 10 kohm feedback resistors (left R61/R62, right R64/R65),
giving ideal gain -0.1. Outputs use 10 kohm input and 100 kohm feedback (left R67/R73,
right R68/R78), giving -10, followed by 100 ohm series resistors R79/R80. Two inversions
cancel in a nominal digital dry path if ADC/DAC voltage calibration matches. LEFT-to-RIGHT
input normaling is visible in the reference; separate processing still belongs to our firmware.

Using a 1 Vrms converter full-scale value, ideal extrapolation of these ratios gives 10 Vrms
at a jack, or 28.28 Vpp for a sine. That output requires 14.14 V peak,
which exceeds the reference's +/-12 V supplies before allowing any op-amp output headroom.
The actual clean output range must therefore be established separately from that extrapolated
digital full-scale number. [ADR 0002](decisions/0002-electrical-interface-contract.md) selects
10 Vpp nominal/clean 20 Vpp swing and fixed dry-gain/quality targets;
[#17](https://github.com/tahoma/t3k-diy-pedal/issues/17) determines actual converter full scales,
gain realization and fixed calibration and validates the complete path.

Keep ADC and DAC full-scale calibration independent. The Seed3 datasheet's +/-1.8 V input rating
appears in its absolute-maximum table; it is not the ADC's 0 dBFS calibration. TI specifies 1 Vrms
for the applicable single-ended ADC/DAC mode, subject to confirming the actual Seed3 hardware mode.
Measure both converters and the complete carrier path before adopting voltage/dBu constants.

The input 10 kohm/330 pF and output 100 kohm/33 pF feedback networks each have an ideal pole near
48.23 kHz. Cascaded, they attenuate approximately 1.38 dB at 20 kHz before codec filters and loading.
Any tighter full-path bandwidth target requires deliberate verification/adaptation.

## Bypass gate inputs

Page 3 gate inputs use a resistor-fed MMBT3904 transistor and pull-up, inverting external level
at the GPIO. Gate1 has R17 = 100 kohm in series, R18 = 1 Mohm base-to-ground, R19 = 10 kohm
pull-up, and R23 = 100 ohm at the GPIO. The normal contact is unconnected. This does not
implement our maintained-toggle override or distinguish a valid patched low from an unplugged jack.

The schematic gives neither an explicit Schmitt threshold/hysteresis contract nor a reverse-base
clamp. Negative patch tolerance and power-off isolation need explicit evidence. Define guaranteed
low/high levels, the hysteresis band, bias of a floating patched cable, minimum high/low durations,
and audible response together in #6/[#18](https://github.com/tahoma/t3k-diy-pedal/issues/18).
Apply high=BYPASS/low=PROCESS at the logical interface even if the conditioned GPIO is inverted.

## USB and power boundaries

The reference's J7 USB-C data nets connect to physical Seed header pins 36/37 (logical D29/D30,
the separate USB peripheral). Our accepted front-panel USB is an extension of the **on-Seed
programming/data connector**. Do not infer an interchangeable programming or VBUS-power topology
from J7; [#21](https://github.com/tahoma/t3k-diy-pedal/issues/21) owns that implementation.

Rack rails, local regulation, reverse-polarity protection, USB/rack power interaction, current,
inrush and thermal limits require the power interface contract and measured budget in
[#14](https://github.com/tahoma/t3k-diy-pedal/issues/14). The reference provides a starting circuit;
its schematic alone is not a measurement of this module's power demand or fault tolerance.

Page 4 uses rack +/-12 V and ground, with ferrites, polarity-protection diodes and filtering.
Filtered positive rack power reaches `DSY_VIN` through R5/R9; the Seed supplies its local regulated
rails. The reference requires no rack +5 V. Local supply voltage/regulation and thermal budgeting
for our carrier remain #14 design work.
