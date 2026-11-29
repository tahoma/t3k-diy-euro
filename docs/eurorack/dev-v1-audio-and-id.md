# Dev v1 audio and panel ID

Dev v1 provides separate left and right analog input and output stages for
[#17](https://github.com/tahoma/t3k-diy-euro/issues/17). Leave sections open
for bench injection, configure a single codec channel to emulate T3K Mono,
or connect both for ST3K Stereo. The [Dev v1 control-section plan](dev-v1-control-sections.md)
covers the rest of the Mono/Stereo front-panel inventory and isolation
points.

Open the [Dev v1 project](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-io.kicad_pro).
The sheet boxes at upper right open **Left audio bench** on page 2,
**Left bypass controls** on page 3, **Right audio bench** on page 4 and
**Panel ID selector** on page 5, and **Right bypass controls** on page 6.

- [Six-sheet Dev v1 overview](figures/dev-v1-io-overview-draft.png)
- [Left audio and test points](left-audio-path.md)
- [Right audio schematic](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-audio-right.kicad_sch) · [Preview](figures/dev-v1-right-audio-draft.png)
- [ID selector schematic](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-panel-id.kicad_sch) · [Preview](figures/dev-v1-panel-id-draft.png)
- [Shared processor schematic](../../hardware/eurorack/processor/t3k-euro-processor.kicad_sch) · [Preview](figures/processor-stereo-id-draft.png)

## Audio links

The right stage duplicates the left OPA1652 Audio circuit, including
proposed BAT46 input clamps, the divider before the codec, a separate
output amplifier and an 82 Ω output resistor. Both channels use the same
bench ±12 V analog supply at J5. They have independent input/output links
and probes. The optional gate-controlled analog bypass remains a left
channel experiment. [Bypass fixture](dev-v1-bypass-controls.md)

JP8 links the conditioned right input or an AGND termination to J2.3
and Seed3 H17. The termination is for Mono emulation and must be checked
with the actual codec. JP9 isolates J2.7 / Seed3 H19 from the right output
amplifier. With both links open, use TP114 to probe the right input stage and
TP115 to inject a codec-level test signal into the right output driver.
Use TP116 for rack OUT.R, TP117 for AGND, and TP118 for rack IN.R.

| Bench setup                  | JP10 ID   | JP8 right input              | JP9 right output |
| ---------------------------- | --------- | ---------------------------- | ---------------- |
| Dev v1, isolated first power | 1–2 · 0x0 | Open                         | Open             |
| Emulate Mono v1              | 3–4 · 0x1 | 2–3 · terminate H17 at AGND  | Open             |
| Emulate Stereo v1            | 5–6 · 0x2 | 1–2 · route conditioned IN.R | Closed           |
| Invalid-ID startup check     | Open      | Open                         | Open             |

Keep JP3 and JP4 open for the first isolated left-stage tests. Fit them
with JP5 at 1–2 when the left stages are qualified and the codec path is
wanted. Change shunts with the audio, USB and bench sources off. The
Stereo fixture provides independent inputs for calibration and crosstalk
measurements. The automatic LEFT-to-RIGHT normalization of the ST3K
front panel remains a #17 circuit and acceptance task.

## Panel ID shunt

JP10 is a through-hole **2 × 16** header with one removable 2.54 mm shunt.
Each numbered row connects J2.19 to a separate coding resistor to J2.20 AGND.
Place the shunt **across one row** labeled `0`–`F`. Seed3 reads the divider
at H29 (A7 / D22 / PA5, ADC index 7). The 10 kΩ upper resistor on the
shared processor uses H21 / 3V3A as its provisional reference. The Dev v1
fixture supplies only the lower resistor.

| Code  | JP10 pins | Resistor | Value        | Nominal raw     | ±0.1% corners   |
| ----- | --------- | -------- | ------------ | --------------- | --------------- |
| `0x0` | 1–2       | R40      | 324 Ω        | 2057            | 2052–2061       |
| `0x1` | 3–4       | R41      | 1.02 kΩ      | 6066            | 6054–6077       |
| `0x2` | 5–6       | R42      | 1.87 kΩ      | 10325           | 10307–10342     |
| `0x3` | 7–8       | R303     | 2.8 kΩ       | 14336           | 14313–14359     |
| `0x4` | 9–10      | R304     | 3.92 kΩ      | 18456           | 18429–18483     |
| `0x5` | 11–12     | R305     | 5.23 kΩ      | 22505           | 22475–22535     |
| `0x6` | 13–14     | R306     | 6.81 kΩ      | 26550           | 26518–26582     |
| `0x7` | 15–16     | R307     | 8.87 kΩ      | 30806           | 30773–30839     |
| `0x8` | 17–18     | R308     | 11.3 kΩ      | 34768           | 34735–34801     |
| `0x9` | 19–20     | R309     | 14.7 kΩ      | 39003           | 38971–39035     |
| `0xA` | 21–22     | R310     | 19.1 kΩ      | 43015           | 42985–43045     |
| `0xB` | 23–24     | R311     | 25.5 kΩ      | 47075           | 47048–47102     |
| `0xC` | 25–26     | R312     | 35.7 kΩ      | 51196           | 51173–51218     |
| `0xD` | 27–28     | R313     | 53.6 kΩ      | 55232           | 55214–55249     |
| `0xE` | 29–30     | R314     | 97.6 kΩ      | 59445           | 59434–59457     |
| `0xF` | 31–32     | R315     | 309 kΩ       | 63482           | 63477–63486     |
| Open  | No shunt  | —        | Open circuit | Near full scale | High fault band |

The existing three axial parts and pin pairs carry forward. The additional
13 resistors use hand-solderable 0805 footprints. All coding resistors
are specified at ±0.1%. The intervals above round the independent resistor
corners outward for both legs of the divider. Across all 16 positions,
the closest corner is about **901 raw counts** from a window edge (code
`0x9`). The 16 [permanent guarded windows](frontend-identification.md)
and profile assignments still apply. Codes `0x3`–`0xF` exercise
valid-but-unsupported readings in firmware.

Fit exactly one shunt with all power and USB disconnected. Do not bridge
adjacent rows along either column. Parallel selections can alias valid
codes. Leave the header empty to test open/invalid-high. TP301 measures
the ID and TP302 is AGND. Mark each row with its hex code and mark pin 1
on the PCB. The candidate header is about 41 × 5 mm before silkscreen
and shunt access. [Samtec header](https://www.samtec.com/products/tsw-116-07-g-d) ·
[Handled shunt](https://www.samtec.com/products/snt-100-bk-g-h)

Treat the calculated margin as resistor-only. Code `0xF` has a source
impedance near 9.7 kΩ and a nominal raw reading near 63,482. A 10 MΩ meter
to AGND lowers it by about 61 raw counts at the ideal divider ratio.
Verify with the probe removed. At an illustrative exact 3.3 V, about
5 µA of leakage to ground can push the unshunted node out of the
invalid-high zone. Measure the H21/ADC reference ratio, leakage,
temperature drift, and settling during the actual ADC scan on the
received Seed3. [Seed3 datasheet, ADC example p. 29](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=29)

The DNP 100 nF filter has a worst-case ideal step time constant of
about 1 ms open. The open fault and `0xF` each take roughly 4 ms to
enter their final band from zero in that model. Test startup with the
actual power ramp, ADC sample time and scan order. Keep the startup latch.
A resistor can emulate an identity for bench work. Qualified routing and
PRESET presence still determine which functions the fixture can exercise.

## Bring-up checks

1. With the Seed removed and power off, verify J2 continuity, its
   analog return and all open/closed audio jumpers. Check that one JP10
   selection gives the expected resistance to AGND.
2. Qualify the left and right analog stages with the codec isolated.
   Check ±15 V fault behavior, 20 Vpp headroom, output load and offsets.
   With both channels connected, exercise L-only, R-only and both
   inputs and measure noise, mismatch and crosstalk.
3. Measure the settled ID in all sixteen positions. Under #24, log
   raw samples at boot and during scans with the previous ADC input
   swinging across range. Confirm that `0x3`–`0xF` report unsupported
   codes. Test open/high, a deliberate short/low and power/USB sequencing.
   Use #81 to repeat the checks with the assembled hardware.

The KiCad draft covers both analog channels and all sixteen ID settings. Component fit, assembly, firmware and bench evidence remain
open under #17, #24, #34 and #39.
