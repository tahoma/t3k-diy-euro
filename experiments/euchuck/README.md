# euChucK and euChucKs feasibility experiments

[Optional study #178](https://github.com/tahoma/t3k-diy-euro/issues/178) ·
[Roadmap](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/roadmap.md#independent-euchuck-and-euchucks-investigation) ·
[Bench plan](#bench-plan)

The design links below refer to the [public snapshot](https://github.com/tahoma/t3k-diy-euro/tree/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack)
from before the split. Check current board compatibility in the hardware checkout before testing.

The proposal replaces the entire NAM/IR chain with one programmable ChucK runtime on the
proposed 8 HP Mono or 10 HP Stereo hardware. Both target the Seed3 65 MB variant.
The euT3K MVP and euT3Ks qualification proceed independently.
This directory has no role in the pedal build, firmware releases or bank uploads.

**Do not flash the sizing images.** The 2026-12-20 experiments established static fit and
exercised program changes on a Mac. Neither a Daisy Patch nor a Seed3 ran these tests.
Callback headroom, peak memory use and recovery from a faulty program remain open.

## Bench plan

Use the available [Daisy Patch](https://docs.daisy.audio/product/Daisy-Patch/) for an early engine
prototype once [#3](https://github.com/tahoma/t3k-diy-euro/issues/3) identifies and qualifies that
unit. Follow the [hardware checklist](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/hardware-compatibility.md#board-qualification-checklist)
and establish how to restore the installed firmware and data first. Confirm the full Patch model,
Seed revision, codec paths, bootloader, clock, QSPI layout and SDRAM before choosing a build.

1. Build a separate board adapter using the pinned [DaisyPatch support](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/daisy_patch.cpp#L170-L245).
   It sets up two codecs and a multichannel callback. Start with pass-through, select one
   audio pair, define the unused outputs and verify each channel before running the VM.
   Keep the shared [engine bindings](host/core.hpp) independent of those pin assignments.
2. Map the four knob/CV controls to A–D. Supply known E/F values, then scripted sweeps.
   Use the encoder for selection, the OLED for diagnostics and the two gates for bypass
   exercises. Record any simulated inputs. Exercise the selector logic with generated requests
   without claiming physical SEL.CV calibration or insertion detection.
3. Compare Mono and independent L/R paths at 48 kHz, 48 frames. Start with a gain patch and
   filtered delay. Compare default and adaptive scheduling during six-control sweeps, cold
   loads, cached recalls and heavy programs. Measure worst-case full callback cycles, overruns,
   stack and heap peaks, drift, switch time and dry intervals. Derive the budget from observed
   clock and audio settings. At 480 MHz a 1 ms period holds 480,000 cycles. A proposed 20%
   reserve would leave 384,000 cycles for all audio work.
4. Keep compilation, allocation and program startup outside the audio callback. Test a
   bounded stop and recovery path before trying arbitrary programs. A program that never
   yields could prevent a post-render watchdog check from running. Check dry fallback,
   last-working recovery and the ability to restart with a bad program disabled.

Prefer [Dev v1](https://github.com/tahoma/t3k-diy-euro/issues/109) for integrated checks after
the stock pedal bring-up. Repeat with all six physical control pairs, 61 fixed selector addresses
including patched 0 V, the display, individual toggle/gate priority, FX indications and PROG.
Exercise 1 ms gate intervals and the 2 ms available-route response target throughout switching.
Repeat target-sensitive tests on the actual Seed3 carrier. The Patch measurements establish
only what its carrier and firmware exercised.

## ARM link results

[Linker excerpts and image SHA-256 values](results/arm.txt) give static sizes in bytes.
The firmware limit below stops at the preset bank even where the stock linker allows more.

| Region            | Pedal   | Pedal + VM | euChucK    | euChucKs   | Capacity   |
| ----------------- | ------: | ---------: | ---------: | ---------: | ---------: |
| Firmware QSPI     | 147,564 |  1,366,796 |  1,333,448 |  1,333,512 |  6,029,312 |
| AXI SRAM          | 295,592 |    423,332 |    155,588 |    155,972 |    524,288 |
| D2 DMA            |  16,704 |     16,704 |     16,704 |     16,704 |     32,768 |
| DTCM before stack |  30,008 |     30,008 |          0 |          0 |    131,072 |
| ITCM              |  23,448 |     23,448 |          0 |          0 |     65,536 |
| External SDRAM    |       0 | 42,204,432 | 42,204,432 | 42,204,432 | 67,108,864 |

- The [combined probe](arm/probe.cpp) retains the compiler and VM by linker flags. The pedal
  never calls them. The first link exceeded AXI SRAM by 160,436 bytes. The successful links
  move the 261,388-byte [symbol table](https://github.com/ccrma/chuck/blob/chuck-1.5.5.8/src/core/chuck_symbol.cpp#L56-L83)
  to SDRAM with [explicit initialization](arm/sdram.hpp). The 40 MiB heap is reserved space.
  The experimental allocator masks interrupts and can fall back to internal RAM.
- The [standalone fixture](arm/board.cpp) calls [one VM](arm/dsp.cpp) and includes ADC,
  USB CDC, a gain program, 61 cache entries and a retained recall function. It omits NAM,
  convolution, calibrated controls, physical selection, display, per-channel bypass, a bank
  loader, persistence and production recovery. Its bare Seed configuration cannot drive a Patch.
  The size difference from the combined probe also reflects the change in application code.
  Both standalone links leave 23.75 MiB of SDRAM beyond the reservation and static data.
- The [preset window](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/preset-catalog-contract.md) remains 1,835,008 bytes.
  A 64-byte header plus 61 records of 64 bytes and 16 KiB of source each would take 1,003,392
  bytes. This is a sizing example. V2 has no script type. Define firmware and bank identities,
  pre-erase checks and restoration of the user's other bank before switching families.

## Host results

Each bank ran in a fresh process with one VM and synthetic audio, without real-time pacing
or USB traffic. The [gain](host/host.cpp) and [filtered-delay](host/effect.cpp)
tests each compile 61 parameterizations of one patch structure, then visit the bank another
20 times in permuted order. That gives 1,281 activations, including 1,220 cached recalls.
The examples for [Mono](host/example1.ck) and [Stereo](host/example2.ck) require the host's
read-only `Panel` fields. A–C span 0 to 1 and D–F span −1 to 1. These proposed bindings
leave the [physical ADC order and voltage families](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/interfaces.md) intact.

The gain runs checked 20,496 blocks each. Maximum absolute sample error was 3.7e-9.
Each delay run checked 30,744 blocks with changing controls. Impulses appeared after the
expected 2–12 ms with finite output and zero signal on the unexcited stereo side. The test
checks onset and separation, without a reference comparison of the filter response.

### Switching and heap growth

The table gives the change in process-wide live heap bytes after the first pass, measured
with `malloc_zone_statistics`. Each cell links to all pass boundaries.

| Test                                     | Mono                                  | Stereo                                |
| ---------------------------------------- | ------------------------------------: | ------------------------------------: |
| Forced removal, default                  |    [917,440](results/ch1-ad0-co0.log) |  [1,834,880](results/ch2-ad0-co0.log) |
| Forced removal, adaptive 48              | [1,385,920](results/ch1-ad48-co0.log) | [2,771,840](results/ch2-ad48-co0.log) |
| Cooperative exit, default                |          [0](results/ch1-ad0-co1.log) |          [0](results/ch2-ad0-co1.log) |
| Cooperative exit, adaptive 48            |         [0](results/ch1-ad48-co1.log) |         [0](results/ch2-ad48-co1.log) |
| Filtered delay, cooperative, adaptive 48 |                  [0](results/fx1.log) |                  [0](results/fx2.log) |

Caching alone did not stop heap growth with `removeAllShreds()`. Letting the loop observe
`Panel.active` at its next 1 ms boundary kept sampled usage flat for these programs.
The extra frame used to stop these fixtures cannot guarantee termination of an arbitrary
program, cleanup of child shreds or bounded real-time execution.

### Scheduling comparison

[Mono timing harness](host/hostprobe.cpp) on macOS arm64 with a 1 kHz sine at 48 kHz.
Times are nanoseconds per 48-frame block, taking the median of three run medians
([first](results/timing-1.txt), [second](results/timing-2.txt), [third](results/timing-3.txt)).
Each run warms up for 500 blocks and times nine batches of 10,000 blocks.
The per-sample loop lost the benefit of batching. These ratios do not predict Seed3 timing.

| Program                  | Default | Adaptive 48 | Speed ratio |
| ------------------------ | ------: | ----------: | ----------: |
| Pass-through             |   920.4 |       242.3 |       3.80× |
| LPF                      | 1,438.8 |       857.6 |       1.68× |
| DelayL                   | 1,432.3 |       525.0 |       2.73× |
| JCRev                    | 3,382.4 |     1,866.1 |       1.81× |
| LPF updated every ms     | 1,534.7 |       970.6 |       1.58× |
| LPF updated every sample | 7,052.6 |     7,481.2 |       0.94× |

## Reproduce

Run from the repository root. The original T3K inputs are at
[5772e7ae](https://github.com/tahoma/t3k-diy-euro/tree/5772e7ae290c6895329b3056ca7c7515ff7c7cf7)
with libDaisy `08087203`, embedded `b84b60c6` and daisyConvol `1d82ae75`.
Use the [checkout instructions](../../docs/development.md#prepare-the-checkout) for the ARM run.
Keep third-party checkouts and build outputs outside this repo. Both experiments use
[ChucK 1.5.5.8](https://github.com/ccrma/chuck/tree/9d36c8dd7f45a75f375adff781f4cf7deb0ad910).

```sh
work=$(mktemp -d)
git clone --depth 1 --branch chuck-1.5.5.8 https://github.com/ccrma/chuck.git "$work/chuck"
export CHUCK_DIR="$work/chuck"
```

For the [host run](host/run.sh), use macOS with Apple Clang, pkg-config and libsndfile
(tested on arm64 with Clang 21.0.0 and libsndfile 1.2.2). Each fresh run writes
`hostruns.log` and ten bank logs. Use three runs to repeat the timing comparison.

```sh
bash experiments/euchuck/host/run.sh "$CHUCK_DIR" "$work/host"
```

For the [ARM run](arm/build.py), use Python 3 (tested with 3.9.6), GNU Make and Arm GNU
16.2.1 with newlib and C++ libraries. The script reads compatibility shims and compile settings
from the pinned [sk-engines source](https://github.com/shakfu/sk-engines/tree/05e37369e9b553a4de421b54bd08975bcd3a9161)
and uses its allocator. It verifies the three input files, disables MIDI and builds copied
pedal sources in a fresh output directory. The probes omit networking, dynamic plug-ins,
threads and device file I/O.

```sh
git clone --no-checkout https://github.com/shakfu/sk-engines.git "$work/sk-engines"
git -C "$work/sk-engines" checkout --detach 05e37369e9b553a4de421b54bd08975bcd3a9161
export SK_DIR="$work/sk-engines" PEDAL_DIR="$PWD"
python3 experiments/euchuck/arm/build.py "$work/arm"
```

The ARM check expects the initial SRAM overflow, verifies retained symbols and writes
ELFs, binaries, maps and logs under `$work/arm`. A clean rebuild reproduced all four image
hashes. All ten host bank logs matched the archived runs byte for byte. Timings vary.
The host compiler warned about `memset` on `Chuck_Msg`. ARM logs include libDaisy type and
interrupt warnings, newlib system-call stubs and RWX load segments. These need review
before hardware work. No device was attached or programmed by the scripts.
