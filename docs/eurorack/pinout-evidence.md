# Seed3 pinout evidence and source discrepancies

Issue owner: [#5](https://github.com/tahoma/t3k-diy-euro/issues/5). Audited 2026-11-28.
The frozen v1 header assignments live in [the resource allocation](resource-allocation.json).
This note establishes the published header contract, its independent cross-checks and its limits.
It does not claim an owned board, a bare-module PCB revision or SD signal integrity was measured.

## Reference versions

| Source                                                                                                                                                              | Version / SHA-256                                                              |
| ---                                                                                                                                                                 | ---                                                                            |
| [Seed3 datasheet](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf)                                                           | v2.1.0; `c4c13c15713f8c32432917afb79a75c09c0d4f69d9cb48ee02cadcfb82fb2ede`     |
| [Official pinout diagram](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Seed3-Pinout.pdf)                                                            | PDF v1.0.0; `2c05ec15123505b7a06f4dd123816eab76adc71cf3e9c2e380db93b3954a180c` |
| [Official pinout CSV](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Seed3_pinout.csv)                                                                | `5cc072ec99f4120a933112e6968d1d73ae3e39481d5e7ff10008ac82f2b82075`             |
| [Official KiCad package](https://daisy.nyc3.cdn.digitaloceanspaces.com/libraries/DaisyKiCad-main.zip)                                                               | `e8ef59ae90b7c1c9fb24b4efc259f09ebc3ea71db44447c8bd065e4624df114d`             |
| Pinned libDaisy                                                                                                                                                     | `08087203debc646d3710ec8caa35bac6cf20ab5e` (`v9.0.0`)                          |
| [Native Eurorack Dev Kit carrier](https://github.com/daisyaudio/Seed3-DevKit-Eurorack/tree/b4479f9938ebb5b6cdeb446fa8534d8f54540957/pcb/Seed3-DevKit-Eurorack-Rev3) | Rev3; commit `b4479f9938ebb5b6cdeb446fa8534d8f54540957`                        |

The diagram shows selected alternate functions, not every MCU alternate function and not functions
that can all operate concurrently. A physical header position, logical `D*` pin, analog `A*` alias,
MCU pad, ADC hardware channel and application ADC-array index are different namespaces.

## Header and ADC cross-check

Together these groups account for all 40 physical contacts:

| Physical Seed header contacts | Published function                                               |
| ---                           | ---                                                              |
| 1–15                          | Logical `D0`–`D14`, respectively; header = logical D number + 1  |
| 16 / 17                       | Audio input 1 / 2, corresponding to left / right                 |
| 18 / 19                       | Audio output 1 / 2, corresponding to left / right                |
| 20                            | AGND                                                             |
| 21                            | **3V3A, analog regulator output**                                |
| 22–37                         | Logical `D15`–`D30`, respectively; header = logical D number + 7 |
| 38                            | **3V3D, digital regulator output**                               |
| 39                            | VIN, supply input; the published operating range is 4–17 V       |
| 40                            | **DGND**, not a GPIO                                             |

Every exposed GPIO's MCU pad in the official CSV agrees with pinned `seed::D0`–`D30` in
[`daisy_seed.h`](../../libDaisy/src/daisy_seed.h), lines 210–240. Correct the CSV's malformed final
row using the ground identification above. The resource file carries individual contacts.

All twelve exposed ADC aliases are cross-checked against the same header definitions and pinned
[`adc.cpp`](../../libDaisy/src/per/adc.cpp), lines 12–28, 228. The hardware channel below is the
pinned driver's **ADC1** channel; it is not the application's zero-based control index.

| Analog alias | Logical pin | Physical header | MCU pad | ADC1 hardware channel |
| ---          | ---         | ---             | ---     | ---                   |
| A0           | D15         | 22              | PC0     | 10                    |
| A1           | D16         | 23              | PA3     | 15                    |
| A2           | D17         | 24              | PB1     | 5                     |
| A3           | D18         | 25              | PA7     | 7                     |
| A4           | D19         | 26              | PA6     | 3                     |
| A5           | D20         | 27              | PC1     | 11                    |
| A6           | D21         | 28              | PC4     | 4                     |
| A7           | D22         | 29              | PA5     | 19                    |
| A8           | D23         | 30              | PA4     | 18                    |
| A9           | D24         | 31              | PA1     | 17                    |
| A10          | D25         | 32              | PA0     | 16                    |
| A11          | D28         | 35              | PA2     | 14                    |

`A12/A13` and `D31/D32` in the shared header are Seed2 DFM-only definitions, not additional Seed3
contacts. Physical pins 16–19 are dedicated codec audio I/O and do not consume these ADC channels.

## SDMMC logical mapping resolved

Use the following bit ordering. It agrees with datasheet Table 2 and Figure 5.1, the official
pinout CSV/diagram, pinned [`sdmmc.h`](../../libDaisy/src/per/sdmmc.h) lines 23–29 and
[`sdmmc.cpp`](../../libDaisy/src/per/sdmmc.cpp) lines 46–76, and the exact Rev3 carrier's native
schematic connectivity:

| SD signal | MCU pad | Logical pin | Physical Seed contact | Native carrier connection |
| ---       | ---     | ---         | ---                   | ---                       |
| DAT0      | PC8     | D4          | 5                     | A1.5 → U7.7 (`DAT0`)      |
| DAT1      | PC9     | D3          | 4                     | A1.4 → U7.8 (`DAT1`)      |
| DAT2      | PC10    | D2          | 3                     | A1.3 → U7.1 (`DAT2`)      |
| DAT3      | PC11    | D1          | 2                     | A1.2 → U7.2 (`CD/DAT3`)   |
| CMD       | PD2     | D5          | 6                     | A1.6 → U7.3 (`CMD`)       |
| CLK       | PC12    | D6          | 7                     | A1.7 → U7.5 (`CLK`)       |

A1 is the carrier's Seed component; U7 is its `MICRO_SD_CARD`. Its embedded Seed symbol retains
the legacy name `Electrosmith_Daisy_Seed_Rev4`; the reference kit is advertised for the pin-compatible
Seed3. This native carrier netlist is independent connectivity evidence, not the Seed3 module's
internal schematic/layout.

### Errors and unresolved routing evidence

- The datasheet v2.1.0 printed-page-33 trace-length table associates physical contacts 2/3/4/5 with
  DAT0/1/2/3, reversing the ordering established above. Its per-DAT lengths and via counts cannot
  safely be reassigned by assuming either the contact column or signal-name column is correct.
- The same page's Figure 5.1 correctly shows the SD data wires, but labels contact **21** as
  `+3V3_D`. Table 2/Table 3 and the standalone diagram identify **21 as 3V3A** and **38 as 3V3D**.
  Do not copy the figure's supply-label error into the carrier design.
- The official CSV's contact-40 row names `PG3`; that row's primary function is ground. The
  datasheet, standalone diagram and native carrier identify **DGND**, not an available MCU pad.
- No native bare-Seed3-module schematic/layout was found among the linked official module assets
  or inspected public official repositories. The downloadable KiCad package contains symbols and
  footprints, not that module circuit/layout. The checklist's “exact board schematic” cross-check
  is supplied only at carrier level here; there is **no module-native verification result**.

The verified published header/MCU contract is the basis for the v1 design freeze. The received-
module test is tracked in [#80](https://github.com/tahoma/t3k-diy-euro/issues/80) and carrier testing
in [#81](https://github.com/tahoma/t3k-diy-euro/issues/81). Keep per-bit internal trace/via provenance,
socket wiring and SD signal-integrity qualification in later [#22](https://github.com/tahoma/t3k-diy-euro/issues/22) work. Obtain a corrected manufacturer mapping or
module-layout evidence before using the conflicting per-DAT trace/via values as routing constraints.
Do not infer a card socket, operating clock or tested bus rate from a reserved SDMMC pin set.

## Native carrier reproduction

At the pinned carrier commit, download these five files from
`pcb/Seed3-DevKit-Eurorack-Rev3/` into one temporary directory:

| File                                   | SHA-256                                                            |
| ---                                    | ---                                                                |
| `Seed3-DevKit-Eurorack-Rev3.kicad_sch` | `10d099cd7d21035489742c4d48fbbec953506f01e12c8ea331a187117e291bc0` |
| `Seed3-DevKit-Eurorack_1.kicad_sch`    | `29fbde68952bfcf78a4c87db90351b95efe57074110ce190137801b6b9cea76c` |
| `Seed3-DevKit-Eurorack_2.kicad_sch`    | `45e73cb06cb7fc859d9757d6e998b860a174310e07dead177b4aefdc5676ded1` |
| `Seed3-DevKit-Eurorack_3.kicad_sch`    | `434aa6dd6ad148478c653b26e4781fccce3af533a368e37b357aeaa1fc05ca4f` |
| `Seed3-DevKit-Eurorack_4.kicad_sch`    | `f9205ffb4b92cf09e4988baf4ec71fe4ccbf8dfdbe702bf126e2a943dd758126` |

Export in that directory with the installed KiCad CLI:

```sh
KICAD_CONFIG_HOME="$PWD/kicad-config" kicad-cli sch export netlist \
  --format kicadxml --output netlist.xml Seed3-DevKit-Eurorack-Rev3.kicad_sch
```

Inspect/verify the six `SDMMC_*` nets' A1/U7 node pairs against the table above. On this audit,
KiCad/Eeschema **10.0.8** exported successfully. Fontconfig warnings did not prevent the XML export.
Generated netlist metadata contains the source path and export time, so connectivity checks are
more reproducible than comparing the generated XML's byte hash. No ERC, physical board inspection,
card operation or signal-integrity pass is implied by this export.

The official pinout PDF was also rendered, without image editing, using:

```sh
pdftoppm -f 1 -l 1 -scale-to 2400 -png -singlefile \
  Seed3-Pinout.pdf Seed3-Pinout-official
```

## Pedal comparison evidence

The existing [pedal header](../../t3k_pedal.h), [`kKnobPins`](../../t3k_pedal.cpp) and native
[schematic](../../hardware/pcb/nam-pedal-diy.kicad_sch) were read at fork commit
`d0fbf397b016d2461e869113f488d38f819c678c`:

| Existing pedal role      | Verified connection                                                            |
| ---                      | ---                                                                            |
| Six control pots         | ADC-array indexes 0–5; A0–A5 / D15–D20 / physical 22–27                        |
| Rotary positions 1–4     | D1–D4 / physical 2–5; PCB net names are reversed (`ROTARY4` through `ROTARY1`) |
| Footswitch               | D23 / physical 30                                                              |
| Preset LEDs 1–4          | D24–D27 / physical 31–34                                                       |
| Status LED               | D28 / physical 35                                                              |
| Audio input left         | A1 physical 16, `/IN_DSY`, connected to RV7 wiper                              |
| Audio output left        | A1 physical 18, `/OUT_DSY`, connected to C4                                    |
| Audio input/output right | A1 physical **17 and 19 explicitly no-connect** in the pedal schematic         |
| Analog supply            | A1.21 `+3.3VA`, supplying all six pots                                         |
| Digital supply           | A1.38 `+3.3V`, with no other nodes on that exported pedal net                  |
| Input power / returns    | A1.39 `/DSY_VIN` to R9/C11; A1.20 and A1.40 share GND                          |

The original firmware duplicates a mono processing result into output buffers, but that does not
make the pedal's unused right analog connections an existing stereo circuit. The new carrier must
provide both right input and output paths. Retaining a left contact's functional role likewise
does not retain its pedal gain/headroom circuitry for Eurorack use.

Pedal schematic SHA-256: `fc250ec6757bc16ad24c078214e8b747f7110a6fd3d9468416d5c8661ec3980e`.
The pedal XML was exported with the same KiCad CLI; it records physical 17/19 as `no_connect` nodes.
No firmware or native schematic was changed by this audit.
