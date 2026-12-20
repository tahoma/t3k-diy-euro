# Development hardware compatibility

The product target is **Seed3 on the new Eurorack carrier**. Development carriers and owned older
hardware can support early DSP and control experiments. Results must name the board,
carrier, clock, codec and firmware profile that produced them; an older development platform
cannot establish final Seed3 electrical or mechanical acceptance.

As of 2026-12-20 an existing [Daisy Patch](https://docs.daisy.audio/product/Daisy-Patch/)
is available for early [euChucK engine trials](../../experiments/euchuck/README.md#bench-plan).
Confirm the unit and qualify its Seed, carrier, installed firmware and restoration path in
[#3](https://github.com/tahoma/t3k-diy-euro/issues/3) before use. Dev v1 remains the preferred
fixture for exercising all six controls and the integrated selector and bypass paths.
No device was flashed or measured in the feasibility study.

`dfu-util` 0.11 is installed and verified, superseding the missing-tool state recorded in the
historical [build baseline](baseline.md).

## Useful development targets

| Development hardware                     | Useful early work                                                                                                                | Required adaptation and remaining limits                                                                                                                                                                                                                    |
| ---                                      | ---                                                                                                                              | ---                                                                                                                                                                                                                                                         |
| Seed3 Eurorack Dev Kit                   | Stereo DSP/firmware, preset and control experiments with actual Seed3 and conditioned rack I/O; reusable circuit-block reference | Map the development BSP, pin map and ADC multiplexer. Its eight pots, four CV inputs, two gate inputs, stereo audio I/O and carrier microSD provide a useful fixture; prototype extra control cells as needed for the module's full control/jack inventory. |
| Original Kickstarter Seed / Rev4         | Mono/stereo DSP, callback and memory profiling, preset-loader experiments, ADC/control logic with a suitable fixture             | Identify the revision and use safe audio/control wiring. Its AK4556 codec and micro-USB connector differ from Seed3. Final codec noise/headroom, calibration, USB-C fit and carrier-power checks remain Seed3 work.                                         |
| Seed 1.1 / Rev5 (WM8731)                 | DSP, stereo-routing, control and preset-loader experiments                                                                       | Supported by the pinned library's codec detection. Record the actual board/carrier and rebuild its profile; analog calibration and micro-USB geometry differ from Seed3.                                                                                    |
| Seed 1.2 / Rev7 (PCM3060)                | DSP, stereo-routing, control and preset-loader experiments                                                                       | Supported by the pinned library's codec detection. Preserve board-specific calibration and USB/mechanical limits rather than assuming Seed3 equivalence.                                                                                                    |
| Seed-based Patch, Versio or Legio module | Existing conditioned rack audio/CV connections can make a useful experiment fixture                                              | Use the exact carrier support and pin mapping. Patch initializes a second audio codec; Versio and Legio have different control/LED wiring. The pedal binary is not a substitute for a carrier-specific build.                                               |
| Patch SM / patch.Init()                  | Portable DSP and modular-control experiments through its own support class                                                       | A different submodule/pinout with built-in modular conditioning; it is not a 40-pin Seed drop-in. Use `DaisyPatchSM` support and record the differences from the final carrier.                                                                             |
| Seed2 DFM-based hardware                 | Portable DSP and supported carrier experiments                                                                                   | Software compatibility does not imply physical interchangeability: Seed2 DFM is a low-profile manufacturing module with differential audio outputs and additional ADC/GPIO resources. Identify the carrier before applying a Seed pin map.                  |
| Seed3 on the new carrier                 | Final supported-profile timing, calibration, CV, power, display, storage and front-USB acceptance                                | Qualification still requires the actual carrier and its measured electrical/mechanical behavior. A bare Seed3 cannot validate circuits that have not been built.                                                                                            |

Development hardware/profile qualification remains open in [#3](https://github.com/tahoma/t3k-diy-euro/issues/3),
including any Seed3 Eurorack Dev Kit used as an R&D carrier.

The original 40-pin Seed has stereo audio and twelve ADC inputs; it is not limited to mono DSP.
The accepted module UX remains six shared parameter pot/CV pairs plus one shared preset pair,
with independent left/right NAM/EQ/convolver state, a linked noise-gate detector/envelope across
currently processing channels, and two bypass paths. A development carrier's available controls
may require a limited test mapping; that does not redefine the product interface.

## Firmware and bootloader compatibility

The pinned `libDaisy` v9 source detects original Rev4, Rev5, Rev7, Seed2 DFM and Seed3 and selects
the corresponding audio initialization. In `DaisySeed::ConfigureAudio()`, the default SAI path is
explicitly shared by Rev4, Rev7 and Seed3. This is useful compatibility support, not proof that a
complete application binary is suitable for every carrier.

The current `t3k_pedal.h` assignments describe the pedal's ADC, rotary, footswitch and LED wiring.
Before flashing another module, create or select an explicit development profile with correct
board initialization, pin modes, channel routing, calibration and flash-region assumptions.
Keep its changes separate from the portable DSP/control implementation. Identify the original
firmware restoration procedure and any calibration or preset data that flashing could replace.

Timing measurements need an additional check. The application requests `hw.Init(true)` for
480 MHz, while its current callback budget is a fixed 480,000 cycles per 1 ms block. Pinned
`DaisySeed::Init()` skips clock setup for pre-v6 bootloaders when an application runs from external
memory. Therefore, do not infer the actual clock from `Init(true)` alone on retrieved hardware.
Report `System::GetSysClkFreq()`, bootloader version, sample rate and block size, and calculate
the deadline from those measured/configured values. A suitable bootloader/profile must be
qualified before its timing results can support the final Seed3 processing decision.

## Board qualification checklist

- Record the module name, carrier revision, Seed/submodule revision, codec and accessible ports.
- Confirm the correct schematic/pin map, raw versus conditioned inputs, supply requirements,
  USB connection and physical BOOT/RESET access. Raw rack CV must not reach a bare Seed input.
- Identify the current firmware, bootloader, flash layout and any retained user/calibration data;
  document restoration before replacing firmware or writing a preset bank.
- Select and rebuild a matching development hardware profile. Start with the board's supported
  initialization and safe stereo pass-through before testing the NAM/IR chain.
- Report actual clock, bootloader, sample/block rates, memory placement and callback deadlines.
  Label measurements from legacy hardware as development evidence rather than final Seed3 signoff.
- Exercise left-only/right-only input, independent NAM/EQ/convolver state, linked noise-gate
  behavior, bounded control traffic and preset transitions. Record which physical controls and
  interfaces the fixture can actually test.
- Keep final Seed3 carrier power, analog transfer/calibration, protection, noise, thermal,
  mounted routine front-USB updates, service recovery and optional SD acceptance pending until
  representative hardware is available. Forced recovery may use the Seed's BOOT/RESET controls
  after module removal; see [ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md).

## Daisy Pod push-encoder reference

The [current Pod product](https://daisy.audio/products/pod) lists an installed Seed3. On the
[published Rev5 carrier schematic, sheet 2](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/pod/ES_Daisy_Pod_Rev5.pdf#page=2),
the PEC11 encoder's A/B contacts and momentary push each close to ground. The schematic shows
no external pull-ups or RC filters on those three lines. That drawing identifies the earlier
Seed Rev4 module, so match the carrier revision if using a physical Pod for comparisons.

The pinned libDaisy [Pod BSP](https://github.com/daisyaudio/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/daisy_pod.cpp#L15-L17)
maps A/B/push to D26/D25/D13. The [encoder](https://github.com/daisyaudio/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/hid/encoder.cpp)
and [switch](https://github.com/daisyaudio/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/hid/switch.cpp)
drivers enable MCU pull-ups and handle contact sampling in firmware.

Use the contact-to-ground circuit as a candidate for our PRESET input on D3/D4/D5. Check pull-up
strength and reset behavior over the actual interconnect, plus contact bounce, one count per detent
and CW/CCW direction with the chosen encoder. Part fit and implementation remain with
[#20](https://github.com/tahoma/t3k-diy-euro/issues/20) and [#24](https://github.com/tahoma/t3k-diy-euro/issues/24).
See [Daisy's Pod documentation and design assets](https://docs.daisy.audio/product/Daisy-Pod/?embed=1).

## References

- [Original Seed documentation](https://docs.daisy.audio/hardware/Seed/) and
  [datasheet with hardware revision history](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed/Daisy_Seed_datasheet.pdf).
- [Seed3 documentation](https://docs.daisy.audio/hardware/Seed3/) and
  [Seed3 datasheet v2.1.0](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf).
- [Seed3 Eurorack Dev Kit product](https://daisy.audio/products/seed-3-eurorack-dev-kit) and
  [official documentation, pinout and design assets](https://docs.daisy.audio/product/Seed3-Euro-Dev-Kit/).
- [Seed2 DFM documentation](https://docs.daisy.audio/hardware/Seed2-DFM/),
  [Patch documentation](https://docs.daisy.audio/product/Daisy-Patch/) and
  [Patch SM documentation](https://docs.daisy.audio/hardware/PatchSM/).
- [Noise Engineering's Seed-based Legio/Versio development information](https://noiseengineering.us/pages/faq/).
- Pinned sources: [`DaisySeed` initialization](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/daisy_seed.cpp),
  [`DaisySeed` pin/revision definitions](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/daisy_seed.h),
  [`DaisyPatch`](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/daisy_patch.cpp),
  [`DaisyVersio`](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/daisy_versio.cpp),
  [`DaisyLegio`](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/daisy_legio.cpp) and
  [`DaisyPatchSM`](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/daisy_patch_sm.cpp).
- Current application assumptions: [`t3k_pedal.h`](../../t3k_pedal.h),
  [`t3k_pedal.cpp`](../../t3k_pedal.cpp) and [development procedures](../development.md).
