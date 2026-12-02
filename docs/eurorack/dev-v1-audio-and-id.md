# Dev v1 audio and panel ID

Single-board Dev v1 brings out separate left and right rack jacks and isolation shunts for
[#17](https://github.com/tahoma/t3k-diy-euro/issues/17). Leave sections open
for bench injection, configure a single codec channel to emulate T3K Mono,
or connect both for ST3K Stereo. Dev v1 houses both stages on its own PCB. Reuse the
audio cells and all 16 ID coding resistor values below when capturing local links and
returns in #108. Measure the assembled board under #109.
The [Dev v1 control-section plan](dev-v1-control-sections.md)
covers the rest of the Mono/Stereo front-panel inventory and isolation
points.

The diagrams, designators and J2 references below describe the earlier mated Dev draft,
retained for Dev v2. Open the [mated reference project](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-io.kicad_pro).
From **Board overview**, open **Left audio bench** or **Right audio bench** for jacks
and isolation, **Processing board interface** for J2, or **Panel ID selector** for
the 16 settings. The bypass circuits have separate left and right sheets.

- [Dev v1 board overview preview](figures/dev-v1-io-overview-draft.png)
- [Left audio and test points](left-audio-path.md)
- [Right audio schematic](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-audio-right.kicad_sch) · [Preview](figures/dev-v1-right-audio-draft.png)
- [ID selector schematic](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-panel-id.kicad_sch) · [Preview](figures/dev-v1-panel-id-draft.png)
- [Shared processor project](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro) · [Audio stages and codec pins](left-audio-path.md#input-and-output)

## Audio links

The common processor and Dev I/O each carry one through-hole AD823 stage.
Dev JP3/JP4 isolate the left rack jacks and JP8/JP9 isolate the right. TP108
and TP118 probe the jack-side rack inputs. TP106 and TP116 probe the rack
outputs with their respective links closed. TP107 and TP117 provide AGND.
Use product TP201 for the left codec input and TP203 for the left codec output.
Use TP211/TP212 on the mated Dev draft for the corresponding right signals. Inject at a
product output test point only with the Seed removed. On standalone Dev v1, open JP201
before injecting at the left driver input TP202 with a Seed fitted.
[Shared stage and test points](left-audio-path.md)

| Bench setup                  | JP10 ID   | JP8 right input                 | JP9 right output |
| ---------------------------- | --------- | ------------------------------- | ---------------- |
| Bench ID, isolated power-up  | 1–2 · 0x0 | Open                            | Open             |
| Emulate Mono v1              | 3–4 · 0x1 | 2–3 · right stage input to AGND | Open             |
| Emulate Stereo v1            | 5–6 · 0x2 | 1–2 · route IN.R                | Closed           |
| Invalid-ID startup check     | Open      | Open                            | Open             |

Fit the left shunts when the processor stages are qualified and the jack
path is needed. Change shunts with audio, USB and bench sources disconnected.
The standalone analog experiment still uses the separately powered #18 adapter.
[Bypass fixture](dev-v1-bypass-controls.md)

## Panel ID shunt

JP10 is a through-hole **2 × 16** header with one removable 2.54 mm shunt.
Each numbered row connects J2.19 through its own coding leg to J2.20 AGND.
Place the shunt **across one row** labeled `0`–`F`. Seed3 reads the divider
at H29 (A7 / D22 / PA5, ADC index 7). The 10 kΩ upper resistor on the
shared processor uses H21 / 3V3A as its provisional reference. In the mated draft the I/O
board supplies the lower leg. In single-board Dev v1 both legs are local.

| Code  | JP10 pins | Refdes | Coding resistor | Nominal % FS | Initial tolerance % FS |
| ---   | ---       | ---    | ---             | ---          | ---                    |
| `0x0` | 1–2       | R40    | 330 Ω           | 3.195        | 3.160–3.229            |
| `0x1` | 3–4       | R41    | 1 kΩ            | 9.091        | 9.000–9.182            |
| `0x2` | 5–6       | R42    | 1.8 kΩ          | 15.254       | 15.111–15.397          |
| `0x3` | 7–8       | R303   | 2.7 kΩ          | 21.260       | 21.075–21.444          |
| `0x4` | 9–10      | R304   | 3.9 kΩ          | 28.058       | 27.835–28.280          |
| `0x5` | 11–12     | R305   | 5.1 kΩ          | 33.775       | 33.528–34.021          |
| `0x6` | 13–14     | R306   | 6.8 kΩ          | 40.476       | 40.210–40.741          |
| `0x7` | 15–16     | R307   | 9.1 kΩ          | 47.644       | 47.368–47.918          |
| `0x8` | 17–18     | R308   | 12 kΩ           | 54.545       | 54.271–54.817          |
| `0x9` | 19–20     | R309   | 15 kΩ           | 60.000       | 59.734–60.263          |
| `0xA` | 21–22     | R310   | 20 kΩ           | 66.667       | 66.420–66.910          |
| `0xB` | 23–24     | R311   | 27 kΩ           | 72.973       | 72.754–73.189          |
| `0xC` | 25–26     | R312   | 36 kΩ           | 78.261       | 78.072–78.447          |
| `0xD` | 27–28     | R313   | 56 kΩ           | 84.848       | 84.705–84.989          |
| `0xE` | 29–30     | R314   | 100 kΩ          | 90.909       | 90.817–91.000          |
| `0xF` | 31–32     | R315   | 300 kΩ          | 96.774       | 96.739–96.809          |
| Open  | No shunt  | —      | Open circuit    | Near 100     | High fault band        |

Each JP10 position uses one standard E24 1% axial resistor on 7.62 mm lead pitch.
The fixed product boards use 1 kΩ for Mono and 1.8 kΩ for Stereo. The shared 10 kΩ
pull-up is an axial ±0.1% part with a ±15 ppm/°C TCR.
[TE YR1B10KCC specifications](https://www.te.com/en/product-1622796-6.html) ·
[DigiKey pull-up listing](https://www.digikey.com/en/products/detail/te-connectivity-passive-product/YR1B10KCC/2389737)

The complete Dev coding set uses one of each listed value. The links are quantity-one
listings. Check stock when ordering. [Yageo MFR body and lead dimensions](https://yageogroup.com/content/datasheet/asset/file/YAGEO-MFR_DATASHEET)

| Value  | 1% axial source                                                                               | Value  | 1% axial source                                                                               |
| ---    | ---                                                                                           | ---    | ---                                                                                           |
| 330 Ω  | [MFR-25FBF52-330R](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-330R/9138136) | 12 kΩ  | [MFR-25FRF52-12K](https://www.digikey.com/en/products/detail/yageo/MFR-25FRF52-12K/9138865)   |
| 1 kΩ   | [MFR-25FBF52-1K](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-1K/13011)       | 15 kΩ  | [MFR-25FBF52-15K](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-15K/13252)     |
| 1.8 kΩ | [MFR-25FBF52-1K8](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-1K8/9138063)   | 20 kΩ  | [MFR-25FBF52-20K](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-20K/13276)     |
| 2.7 kΩ | [MFR-25FBF52-2K7](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-2K7/9138110)   | 27 kΩ  | [MFR-25FBF52-27K](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-27K/9138106)   |
| 3.9 kΩ | [MFR-25FBF52-3K9](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-3K9/9138150)   | 36 kΩ  | [MFR-25FBF52-36K](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-36K/9138141)   |
| 5.1 kΩ | [MFR-25FBF52-5K1](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-5K1/9138194)   | 56 kΩ  | [MFR-25FBF52-56K](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-56K/9138192)   |
| 6.8 kΩ | [MFR-25FRF52-6K8](https://www.digikey.com/en/products/detail/yageo/MFR-25FRF52-6K8/9139107)   | 100 kΩ | [MFR-25FBF52-100K](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-100K/13473)   |
| 9.1 kΩ | [MFR-25FBF52-9K1](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-9K1/9138215)   | 300 kΩ | [MFR-25FBF52-300K](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-300K/9138131) |

The initial tolerance ranges use ±0.1% for the pull-up and ±1% for the coding resistor.
The broader design check uses ±0.25% and ±1.5% respectively for initial tolerance,
temperature and aging. It also allows eight counts on a 10-bit scale for combined
reference, return, leakage, converter and acquisition error, plus one count for
quantization. All 16 ratios fit the [guarded windows](frontend-identification.md)
under these assumptions. The smallest full-budget margin is about 2.9 mV at a 3.3 V
reference, at the existing Stereo `0x2` acceptance edge. The tightest reserved-code
margin is about 6.7 mV, at `0x8`. Bench verification remains open.

Fit exactly one shunt with all power and USB disconnected. Do not bridge
adjacent rows along either column. Parallel selections can alias valid
codes. Leave the header empty to test open/invalid-high. TP301 measures
the ID and TP302 is AGND. Mark each row with its hex code and mark pin 1
on the PCB. The candidate header is about 41 × 5 mm before silkscreen
and shunt access. Reserve room for the axial bodies and clipped leads during placement.
[Samtec header](https://www.samtec.com/products/tsw-116-07-g-d) ·
[Handled shunt](https://www.samtec.com/products/snt-100-bk-g-h)

Code `0xF` has a source impedance near 9.7 kΩ. A 10 MΩ probe to AGND shifts
it down by about 3.1 mV at 3.3 V. Verify with the probe removed. In the open
state the source is 10 kΩ. About 5.2 µA of leakage to ground can push that
state out of the invalid-high zone at a 3.3 V reference. Measure H21/ADC
reference tracking, leakage, temperature drift and settling in the actual
eight-channel scan. Sweep A6 immediately before A7. Start with C2 DNP and
compare a longer per-channel A7 sample time if the default 8.5-cycle
acquisition does not meet the error budget. [Seed3 ADC example, p. 29](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=29)

With C2 fitted, the 100 nF filter would give an ideal 1 ms time constant at
open. The open state and `0xF` would take roughly 4 ms to enter their final
windows after an ideal rail step from zero. Keep C2 DNP until the real startup
and shutdown ramps are measured and PA5 stays within its input limits through
USB and VIN power changes. ST specifies zero injected current for PA5. Latch
only after the rail has settled and the ADC has returned fresh, stable samples.
[STM32H750 current limits, Table 108](https://www.st.com/resource/en/datasheet/stm32h750ib.pdf#page=198)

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
3. Measure the settled ID in all sixteen positions. Under [#24](https://github.com/tahoma/t3k-diy-euro/issues/24),
   log raw samples, normalized ratios and distance to the window edge at boot
   and during scans with A6 swinging across its range. Positions `0x3` and `0x4` emulate Mono v2
   and Stereo v2. Confirm that firmware diagnoses those identities as unsupported until it has
   explicit support for them. Exercise assigned Dev v2 `0x5` independently and confirm that
   reserved `0x6`–`0xF` report unsupported codes.
   Test open/high, a deliberate short/low and power/USB
   sequencing. Repeat on the assembled carrier under [#81](https://github.com/tahoma/t3k-diy-euro/issues/81).

The mated KiCad draft covers both analog channels and all sixteen ID settings. Single-board
capture and bench measurements are tracked in #108 and #109. Product evidence remains open in
#17, #24, #34 and #39.
