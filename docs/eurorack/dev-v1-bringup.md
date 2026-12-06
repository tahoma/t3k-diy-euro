# Standalone Dev v1 first power and stock pedal smoke

Use this sequence on an assembled, reviewed standalone Dev v1 under
[#109](https://github.com/tahoma/t3k-diy-euro/issues/109). The first milestone
is conditioned left-channel audio and the unchanged four-slot pedal workflow
under [#3](https://github.com/tahoma/t3k-diy-euro/issues/3). Hand that evidence to
[#95](https://github.com/tahoma/t3k-diy-euro/issues/95) before exercising the
encoder with Eurorack firmware.

Start from the [Dev v1 KiCad project](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro),
the as-built BOM and the [hardware qualification checklist](hardware-compatibility.md#board-qualification-checklist).
Record the PCB/Seed3 revision, stuffing options, approved supply/load limits, bench
instruments, host and app version, pedal binary hash, bootloader version, and a
known recovery procedure. Back up any existing user bank and identify independent
firmware and bank regions before writing either. Schematics, models and host checks
are design evidence. This worksheet records hardware measurements after assembly.

## Unpowered inspection and initial link state

Remove the Seed, USB, bench power and all patches. Inspect orientation, solder joints,
electrolytic and diode polarity, feedback part values, and the power connector key.
Measure rail-to-return resistance, regulator shorts, connector pin continuity,
and the carrier's intended AGND–DGND bond. Use one controlled scope ground reference
or isolated probes so instrumentation preserves the measured return path.

Align each DIP socket's pin-1 mark to the PCB, then align the IC to the
socket. The first-power audio build uses a socket at U20. In the full
fixture, leave U1701 and U1720 empty until the MIDI and Select Bus
experiments are exercised. Check that the received parts seat fully and that there is
room to lift each DIP before wiring the neighboring probes. Use the
socketed analog circuit for the SEL.CV leakage and slot-selection
checks. Inspect the front SMT lands and pin-1 orientation at U1230,
U1107 and Q1232. Verify the U1701 socket assembly against the MIDI isolation boundary
when enabling that optional circuit.

| Circuit                     | Initial state and stock compatibility                                                                                                                                                            |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Power                       | Start with JP82, JP80 and JP1 open, and JP83 on 1–2 for local regulation. Disconnect J5, J6 and USB before changing any power shunt.                                                             |
| Left audio                  | Start with JP3, JP4 and JP201 open. Fit JP3, JP4 and JP201 after checking the isolated stages.                                                                                                   |
| Right audio                 | JP8 and JP9 open at inspection. For the stock Mono run, use JP8 2–3 to terminate the right input stage at AGND once verified. Leave JP9 open.                                                    |
| Bypass                      | JP6 open for the stock run. Keep JP11 open, as stock drives D24/H31 as a preset LED output. JP202 and JP252 open during the stock run to isolate both gate-command supply sections.              |
| Encoder and SEL.CV          | JP31–JP33, JP1101 and JP1102 open. Stock uses D3/D4 as rotary inputs and drives D26/H33 as a preset LED output.                                                                                  |
| FX, display and expansion   | Leave JP1200, JP1210, JP1220–JP1223, JP1701, JP1702, JP1710, JP1720 and JP1721 open. Check all drivers on the stock LED pins D24–D27/H31–H34 before installing shunts.                           |
| Panel ID                    | JP10 open during inspection. The stock application reads six ADCs and ignores this ID. After the section is checked, fit one JP10 shunt at 1–2 for Dev code 0x0 if capturing the ID measurement. |
| Parameter and SEL.CV splits | Leave JP2701–JP2707 open during inspection, first power and stock smoke. The ADC and presence shunts remain independent.                                                                         |
| Plug detection              | Leave JP3000 and JP3001–JP3008 open for first power and stock smoke. Fit JP3000 after checking the detector rail, then exercise the eight outputs from their isolated shunt pins.                |
| Parameter ADCs              | Start with the receivers isolated. Use 2–3 for the 47 kΩ pull-down or remove the shunt to connect a qualified source to pin 2. Leave CV jacks empty for the first smoke.                         |

Confirm references, pad numbers and shunt orientation against the assembled variant.
The [split-jumper table](dev-v1-control-sections.md#io-and-processing-split-jumpers)
identifies the separate I/O, Processing and AGND probe posts. Join each
analog path after both halves have been assembled and checked independently.
Use DGND for digital switches and AGND for audio and ADC stimulus. Preserve the
documented [return and section-isolation plan](dev-v1-control-sections.md).

## Seed3 bench breakouts

Disconnect both headers and leave JP2 open during first power and the
stock pedal smoke test. Stock firmware uses D1 and D2 as preset switch
inputs and drives D25 as a preset LED output. The breakouts expose
unbuffered Seed pins in the 0–3.3 V logic domain. D25 is also A10
for analog-input tests. Use the ADC limit and its analog reference.

| J8 pin | Signal            | Seed3 contact |
| -----: | ----------------- | ------------- |
| 1      | SPI3 MISO         | H2 / D1       |
| 2      | SPI3 MOSI         | H7 / D6       |
| 3      | SPI3 SCLK         | H3 / D2       |
| 4      | Software CS / A10 | H32 / D25     |
| 5      | SPI_3V3           | H38 via JP2   |
| 6      | DGND              | H40           |

| J9 pin | Presence use        | Seed3 contact |
| -----: | ------------------- | ------------- |
| 1      | GAIN.CV presence    | H1 / D0       |
| 2      | VOL.CV presence     | H8 / D7       |
| 3      | LOW.CV presence     | H9 / D8       |
| 4      | MID.CV presence     | H10 / D9      |
| 5      | HIGH.CV presence    | H11 / D10     |
| 6      | THRSH.CV presence   | H14 / D13     |
| 7      | Left gate presence  | H36 / D29     |
| 8      | Right gate presence | H37 / D30     |
| 9      | DGND                | H40           |
| 10     | DGND                | H40           |

Treat J8.5 as an accessory supply output with JP2 fitted and leave it
unconnected for a separately powered accessory. Use a common DGND.
Connect and disconnect with both circuits powered off. Configure only
the pins the experiment owns and keep external drivers disabled when
the Seed or accessory loses power.
Keep JP1702 open when using SPI3. The optional MIDI plug detector uses D6/H7
and J8.2 when that shunt is fitted. Exercise detection with D6 configured as
a GPIO input and the SPI accessory disconnected.
[MIDI plug presence](dev-v1-midi-select-bus.md#trs-midi-plug-presence)

For #109, with power off and the Seed removed, verify all pin paths,
DGND continuity, absence of shorts and isolation from Seed H38 to J8.5
with JP2 open. With the Seed installed, meter the supply and fit the
JP2 shunt with power removed. Use a current-limited load to qualify
J8.5 up to the provisional 10 mA shared expansion target. Count
simultaneous I²C and MIDI accessory loads against the same board margin.
Record rail voltage, ripple, startup/shutdown, noise and lack of
back-powering in USB-only, VIN-only and combined power configurations
before using a bus-powered accessory. Check SCLK, data and chip-select
at the chosen harness length and speed. The Seed3 datasheet identifies
H38 as an output but does not specify an accessory current rating.
[Seed3 datasheet, Tables 2–3](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=7)

## Plug-insertion checks

Check the six parameter CV jacks and both bypass gate jacks individually
before enabling diagnostic firmware. Fit JP3000 with power off after checking
the isolated detector rail. Keep JP3001–JP3008 open while checking the output
at its detector-side pin. Once enabled and qualified, the eight flags reach
J9 in the same order as those shunts and are active HIGH. Check SEL.CV
independently at its existing receiver and JP1102, with JP1102 open for the
stock pedal run. Keep the analog CV and bypass command connections isolated
while checking presence. On the bypass controls, scope presence and the
command separately so an edge on one does not stand in for an edge on the other.

1. With power off, verify the unpatched tip-to-tip-normal and
   ring-to-ring-normal continuity at each Same Sky jack. Use an unpowered
   plug to verify both contacts open on full insertion. Check TS and TRS
   seating, pad mapping and continuity to the intended sleeve return.
2. Check, at each input, an empty jack, a TS lead at 0 V, a floating lead,
   and an actively driven TS lead. Each fully inserted case should assert
   the flag. At bypass, include a patched LOW gate and verify the normalled
   toggle still controls the bypass when unplugged. Check that the 1 ms
   gate timing survives on the separate command path.
3. Scope the ring-normal node and the conditioned output during slow and
   quick insertion and removal. Include a TRS lead with a driven ring to
   capture switching order, leakage, bounce and recovery. Repeat the checks
   through power-up, shutdown and partial power states. Record any injected
   current or rail rise. Test #109 against the project fault envelope under
   a separately reviewed limit because the jack is rated 12 VDC.
4. Repeat patched 0 V and a floating cable at SEL.CV using its separate
   qualification procedure. Connect a single qualified output to the Seed
   with power off, then verify its state with a diagnostic image that leaves
   the corresponding GPIO as input. Record test source, contacts, rail
   states and measured thresholds with scope captures in #109.

[Presence circuit and placement](dev-v1-control-sections.md#dev-v1-plug-insertion-sensing) ·
[SEL.CV circuit and leakage checks](protected-cv-prototypes.md#bench-verification)

## First power and USB isolation

1. With the Seed out, JP80 and JP1 open, and JP83 on 1–2, connect a verified
   keyed, current-limited bipolar bench fixture to 16-pin J5. Pins 1–2 carry
   −12 V, pins 3–8 are DGND, and pins 9–10 carry +12 V. Leave JP82 open
   and leave rack +5 V and the bus lines unused in the first-power harness.
   Verify polarity at the cable and board.
   Ramp from zero with the reviewed current limits. Measure the protected analog
   rails at TP481 and TP482, local `CTRL_5V` at TP80 and the return at TP81.
   Record voltage, current, ripple and inrush. The protected analog and control
   rails can be live with both VIN links open.
2. With power disconnected, verify JP80 independently. `CTRL_5V` feeds D83
   and JP80 1–2. J6 can feed Seed VIN separately through optional D84 and
   JP80 2–3. Use a current-limited supply for that check and leave the
   control-rail selectors open. Verify J6 pin 1 positive and pin 2 return. Apply
   one supply at a time. Measure `CORE_VIN` at TP1 relative to TP3/DGND.
   With JP1 open, TP2 verifies the isolated `SEED_VIN` side. With power removed,
   fit JP1 for the selected branch and repeat the voltage and load-step check
   at TP2/H39 using the reviewed Seed load. The existing provisional check is
   4.25–5.25 V steady at H39 and above 4.0 V during load steps. Record actual
   drop and headroom using the received Seed3 revision's limits.
3. Remove all supplies and fit the verified Seed orientation. Start with USB
   only and JP1 open. Use a known data-capable lead on the onboard Seed3 USB-C
   port. Confirm enumeration and record H39/TP2, H21/3V3A, H38/3V3D and the
   supposedly inactive local rails. If a measurement shows unexpected rail rise,
   limiting, wrong polarity, or unexplained current, stop at that state and
   resolve it before powering another domain.
4. Exercise the following states in order. Power down before changing links.
   Confirm isolation of the unused inputs and VBUS, probe return potentials,
   and measure overshoot while attaching/removing USB and the chosen supply
   in both orders. Prove allowable VBUS direction with a suitable USB test
   fixture before attaching a host in combinations that could backfeed it.
   Check the provisional inactive protected-source limit of 100 mV across
   1 kΩ after five seconds, including enumeration. Record any pulse above
   steady-state limits separately. Repeat the cases with the intended stock
   stuffing and shunts before the audio run.

| Supply under test                  | JP82 external source | JP83 control rail | JP80 / JP1   | Evidence to capture                                                                                         |
| ---------------------------------- | -------------------- | ----------------- | ------------ | ----------------------------------------------------------------------------------------------------------- |
| All off                            | Open                 | Open              | Both open    | Verify stored charge has decayed and check rail residual.                                                   |
| USB only                           | Open                 | Open              | Both open    | Verify Seed startup and USB enumeration with the carrier unpowered.                                         |
| J5 ±12 V, local regulation         | Open                 | 1–2 LOCAL         | 1–2 / closed | Check protected analog rails, control rail, VIN and load steps.                                             |
| J5 with optional rack +5 V         | 1–2 RACK             | 2–3 EXT           | 1–2 / closed | Check drop and load steps, current at J5.11–12, no drive into U80's output or J6.                           |
| J6, full control rail              | 2–3 BENCH            | 2–3 EXT           | 1–2 / closed | Use J6 for +5 V, add isolated ±12 V at J5 as needed. Check no drive into the rack +5 V pin or U80's output. |
| J6, Seed-only service (D84 fitted) | Open                 | Open              | 2–3 / closed | Keep J5 off. Verify Seed VIN and inactive carrier rails.                                                    |
| J5 and USB, separated Seed VIN     | Open                 | 1–2 LOCAL         | Both open    | Verify local carrier power, USB-powered Seed, isolation and current.                                        |
| Selected control rail plus USB     | Per selected source  | Per selected mode | 1–2 / closed | After individual tests pass, check sharing and VBUS in both attachment orders.                              |
| J6 Seed-only service plus USB      | Open                 | Open              | 2–3 / closed | Repeat the sequence for the optional service branch, with J5 off.                                           |

See the [standalone power design and targets](dev-v1-board-interface.md#dev-v1-bench-power-draft-14).
The left analog stages need qualified bipolar rails at J5 for the audio test.
Meter the total ±12 V rails at the separate common leads of the J5 harness,
upstream of both pins on each rail. With the power off, replace the selected
JP83 shunt with a DMM for total control-rail draw, or replace JP1 for the
Seed VIN branch. Observe TP80 and TP2 under load to check meter burden.

## Set known ADC inputs before enabling audio

The [stock pin map](../../t3k_pedal.h) and [control loop](../../t3k_pedal.cpp)
consume the normalized raw ADC values. Approximately half measured full scale
is a bench starting point where the table calls for 0.5. Treat 1.65 V as an
illustration for a 3.3 V converter full-scale reference, then verify actual
voltages and, where available, reported samples on the received hardware.

| Panel control | Stock ADC / Seed header | Selector  | Stock smoke starting value                                                                                  |
| ------------- | ----------------------- | --------- | ----------------------------------------------------------------------------------------------------------- |
| GAIN          | A0 / H22                | JP900     | 0.5 full scale gives unity input gain because stock applies twice the ADC value.                            |
| VOL           | A1 / H23                | JP960     | 0.5 full scale initially. The ADC value scales both dry and processed audio. Raise with headroom if needed. |
| LOW           | A2 / H24                | JP972     | 0.5 full scale gives nominally flat bass EQ.                                                                |
| MID           | A3 / H25                | JP1002    | 0.5 full scale gives nominally flat mid EQ.                                                                 |
| HIGH          | A4 / H26                | JP1032    | 0.5 full scale gives nominally flat treble EQ.                                                              |
| THRSH         | A5 / H27                | JP930     | 0 V to AGND disables the gate. Stock uses a gate-off threshold of at most 0.02 full scale.                  |

Fit one shunt on 2–3 to park an ADC at ground through 47 kΩ. Start the
stock audio smoke with a deliberate bounded stimulus on GAIN, VOL and the
three EQ channels. Keep unused ADCs parked. Use an isolated, verified zero
reference on A5 or check that its parked reading is in the stock gate-off
zone before enabling audio.

Prefer a qualified, measured conditioner for pot testing. For the first
fixed-level run, use a reviewed passive divider harness derived from the
qualified Seed analog rail and referenced to AGND, or an isolated tracking
test source with equivalent behavior. Verify that every temporary source
follows the analog rail through startup and shutdown, remains within the ADC
voltage range, and can settle with ADC sampling. Budget divider and
probe loading on the Seed analog rail at TP4/H21. With all power off, use continuity to
identify the Seed-side pin 2 of the corresponding ADC header before
connecting the harness. Keep its shunt open so only the temporary source
can drive the ADC. Tie A5 to AGND only at this isolated test node. Leave every
raw jack signal disconnected from the source and ADC.

Fit the 1–2 receiver shunt for a pot sweep only after removing the
temporary source and checking the conditioner in powered, unpowered and
partial-power states. In this position the bench pull-down has no
connection to the Seed ADC. Record fixed-input smoke and pot sweeps separately.
The [section drawing and refs](dev-v1-control-sections.md#standalone-parameter-input-draft)
identify the raw-signal and conditioned-return probe posts.

## Product circuit checks on Dev v1

Run these checks with the Eurorack test firmware after passing the stock pedal
smoke test. Record which package and stuffing option was fitted.

1. Use the shared PCA9531D driver at I²C address `0x60`. Walk A–G on both digits
   and alternate 11, 22 and 61 to check digit order, blanking and ghosting.
   Confirm that the row-select polarity and timing work with the Dev v2, Mono
   and Stereo configuration. The decimal points are unused.
2. Set each of the six parameter selectors to 2–3 and confirm the receiver is
   isolated and the ADC has a defined ground bias through 47 kΩ. Power down,
   move each selector to 1–2 and verify the product transfer for pot and CV.
   Check that the third pin is isolated from the ADC in this position.
3. With JP1101 and JP1102 open, probe A6 and D26 on the receiver sides while
   sequencing the rack and Seed rails in both orders. Verify that D26 asserts
   only with the product panel flag and core qualification. After validating
   safe levels, close both links and verify that D26 distinguishes unplugged
   from patched 0 V. Sweep all 61 centers with a 1 kΩ source and check the
   4.0 µA input-current limit, step stability and unplug behavior.

Record the results in [#109](https://github.com/tahoma/t3k-diy-euro/issues/109).

## Stock mono audio and four-slot bank

1. Inspect the [left audio path](left-audio-path.md#first-bench-pass). After
   qualifying the stages, fit JP3, JP4 and JP201 while
   unpowered. Drive J106 with a low-level, zero-DC mono test tone. Observe the
   conditioned input at TP201/H16, the Seed output at TP203/H18, driver input
   at TP202, and J7/TP106 with the reviewed load and AGND return. Check for
   clipping, unexpected offset and oscillation before increasing signal.
2. Verify a recoverable, compatible pedal image. Connect the onboard USB-C
   port and use the stock [firmware procedure](../../README-pedal.md#flashing)
   only when an install is needed and approved for this module. Record the
   enumerated runtime port and bootloader/DFU state. Leave stock D1–D4/H2–H5
   unasserted to boot display preset 1 (internal index 0). With JP6 open,
   D23/H30 idles high. To exercise stock bypass use a reviewed
   momentary-to-DGND control on D23, fitted with power off. The stock
   firmware toggles on the debounced release. Record dry and active audio
   using the same left input. Use a known working model in slot 1 to
   distinguish true processing from the stock model-failure dry fallback.
3. Use the existing companion app to upload a known four-slot V2 bank using
   the [stock app procedure](../../README-pedal.md#loading-presets). Keep the
   software DFU trigger available, verify USB returns to runtime after the
   write, read the bank back with **Sync from pedal**, and confirm preset 1
   reloads after a cold restart. Record bank identity, slot structures,
   observed active slot and audio. Repeat an upload with a known changed
   slot or bank identifier to verify persistence, using authorized test
   data. Changing the bank and installing firmware are separate operations.
4. A temporary passive stock selector can assert exactly one D1–D4/H2–H5
   input to DGND after its pin directions and isolation are verified. Test
   all four positions with a known bank if this harness is available.
   Record slot 1 only when that is the tested selection. Leave JP31–JP33
   open during any stock selector test. Record in [#3](https://github.com/tahoma/t3k-diy-euro/issues/3)
   and [#109](https://github.com/tahoma/t3k-diy-euro/issues/109) the supply
   and shunt state, actual pot/ADC values, scope amplitudes and the USB
   transitions. Attach the bank and firmware identifiers to the result.

The stock callback copies left input to both channels and applies VOL even
in its dry branch. Treat the result as a stock audio/transport milestone.
Stereo independence, parameter-independent Eurorack dry routing, and
mounted product USB are separate checks. Use the measured board clock, sample
rate and block size if collecting supplemental timing in #3. See the
[compatibility notes](hardware-compatibility.md#firmware-and-bootloader-compatibility).

## Handoff after the stock smoke

The [encoder milestone](https://github.com/tahoma/t3k-diy-euro/issues/95)
uses the same bank and app with the Mono test firmware. Retire the
temporary rotary harness before fitting JP31–JP33. Confirm that firmware
has stopped driving the four stock preset LED outputs, including during
DFU entry, before connecting the affected Eurorack paths. Keep SEL.CV
JP1101/JP1102 isolated until its analog and insertion checks are complete.
Then stage right audio, the six pot/CV cells, SEL.CV including a patched
0 V source, bypass, FX and display individually. Qualify [physical plug
insertion](#plug-insertion-checks) before enabling the MIDI/Select Bus input
arbitration tests. Report power/audio and
control evidence to [#105](https://github.com/tahoma/t3k-diy-euro/issues/105)
and [#106](https://github.com/tahoma/t3k-diy-euro/issues/106).

Record each case as pass, fail or pending with relevant scope captures,
meter loading, bank identity, and any substitutions. Open fit, current,
backfeed, or hardware measurements remain visible under #109 and the
corresponding subsystem issue.
