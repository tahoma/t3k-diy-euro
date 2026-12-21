# Power architecture review of Mono and Stereo

[#193](https://github.com/tahoma/t3k-diy-euro/issues/193) exercises
[the power skill](../../.agents/skills/eurorack-power/SKILL.md) against one Processing board
with **either** 8 HP Mono **or** 10 HP Stereo. This is a design review. No boards were
changed or powered. Three checks matter before carrying the design forward.

1. **Reconcile the negative rail budgets.** The ideal CV supervisor boundary is −11.00 V.
   The proposed audio swing calculation allows ±10.95 V at the amplifier. At the same
   voltage on the negative sense input the audio calculation can pass while CV stays
   inhibited. Compare the two physical locations including return offsets.
2. **Check the shared relay enable and the USB-only logic state.** The SEL branch has
   less LED drive than the six parameter branches at the same low supply. The shared
   sink also drives a logic input while its own supply can be absent.
3. **Restore or verify an unmistakable rack polarity cue.** The rear plot lost two
   sides of the J5 pin-1 triangle. Verify the actual ribbon and populated view.

## Evidence boundary

The working design came from a checked copy of `tahoma/21-prog-stock-fit` at
`448892d784ce1ce36081330cbd2b87b18e1a33a4` **plus uncommitted changes** on 2026-12-20.
The commit alone cannot reproduce the capture. The sorted manifest of SHA-256 hashes
and relative paths for 308 hardware files, excluding lock, preference, bytecode and
Finder files, hashed to `39720e6ce9f9e3dcc646a319acf206fa1bb03278c51fe68b55458448971de79d`.
These checks describe that copy. Re-export before applying them to later routing.

| Board      | PCB SHA-256                                                        | Unconnected | Schematic parity issues |
| ---------- | ------------------------------------------------------------------ | ----------: | ----------------------: |
| Processing | `b67c53274c383dc9133d94cc3c3a6d2fbdb0466b0120ed7f80dc597d67640e77` |         458 |                       0 |
| Mono       | `e618500a19fa531bb8b0808e4c2b61bf437e6ebe6dd0cdba6739863c6e90238f` |          25 |                       0 |
| Stereo     | `d91cb7841e6fa5ed4007198b3fb137dd083f5bafae74a3c96055a5e5d8ab17f2` |         225 |                       0 |

Run from the root of a disposable copy with KiCad 10.0.9 and its symbol and footprint
libraries configured. Compare the XML `comp` values and `net/node` pin pairs below.
Refilled DRC also reported 2, 21 and 32 other violations respectively, including
library warnings. Processing has opens from D82 to U80 and D83 to J30.39.
The following paths describe schematic intent. Parity cannot certify routed power.

```sh
dest=$(mktemp -d)
for b in processor mono-v1-io stereo-v1-io
do
  f="hardware/eurorack/$b/t3k-euro-$b"
  kicad-cli sch export netlist --format kicadxml -o "$dest/$b.xml" "$f.kicad_sch"
  kicad-cli pcb drc --refill-zones --schematic-parity -o "$dest/$b.rpt" "$f.kicad_pcb"
  shasum -a 256 "$f.kicad_pcb"
done
kicad-cli pcb export gerbers --layers B.Silkscreen -o "$dest/" \
  hardware/eurorack/processor/t3k-euro-processor.kicad_pcb
```

[UX-09](requirements.md) and [ADR 0002](decisions/0002-electrical-interface-contract.md)
require ±12 V and ground, local digital power and no rack +5 V requirement. Retain the
20 Vpp target into 10 kΩ, sustained ±15 V input faults and no unintended back-power
even when partially powered. The ±5% rack window is a proposal. Use
[#14](https://github.com/tahoma/t3k-diy-euro/issues/14) for design limits and
[#105](https://github.com/tahoma/t3k-diy-euro/issues/105) for powered evidence.

## Follow the physical contacts

| Source or node              | Route and load                                               | Return or observation                                      |
| --------------------------- | ------------------------------------------------------------ | ---------------------------------------------------------- |
| J5.9/.10 rack positive      | D80 to AUDIO_+12V, C80 and J2.2                              | Analog loads return through AGND                           |
| Same J5 pins, separate fork | D82 to REG_IN_PROT, C82 and U80.1                            | U80.2 to DGND                                              |
| J5.1/.2 rack negative       | D81 cathode toward rack, anode to AUDIO_-12V, C81.2 and J2.4 | C81.1 to AGND                                              |
| U80.3 CTRL_5V               | C83, TP80, CV circuits, J1.21 to I/O and D83 to CORE_VIN     | TP81 DGND, check local AGND loads too                      |
| CORE_VIN                    | C1, Processing TP2 and Seed3 H39                             | Processing TP3 DGND. I/O TP2 is AUDIO_-12V                 |
| USB at Seed                 | Onboard power path, digital and analog 3.3 V domains         | Host return, cable shield and patch sleeves need review    |
| J5.3–8                      | DGND bonded to AGND at NT1                                   | Trace actual return copper through the stack after routing |

Use the [physical PCB column](dev-v1-board-interface.md#draft-numbered-pinout).
DGND crosses J1.22, J2.1/.3/.11 and J3.10. AGND crosses J1.1/.4/.5/.8/.11/.15/.18/.20.
Mono J1.3 terminates the unused right input. Do not count it as another supply return.
The [Dev v1 supply selectors](dev-v1-board-interface.md#product-rack-power-checkout)
and isolation shunts are absent on product. USB can operate the Seed while the panel is
dark. The [Seed3 data, pp. 7 and 10–12](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf)
give H39 a 4–17 V input range and describe simultaneous protected USB and VIN inputs.
Check the entire carrier separately. With 4.70 V at the D83 input the budget for its
drop, traces and ground shift to the 4 V boundary is 0.70 V before extra guard band.

All four series parts are PMEG4010ER,115. Inspect negative polarity and both positive
forks on a disconnected ribbon. The
[Nexperia data](https://assets.nexperia.com/documents/data-sheet/PMEG4010ER.pdf)
specify 490 mV maximum at **1 A and 25 °C**. Use actual current and temperature corners
for this design. Even with correct diode orientation, review leakage and any alternate
paths during reversal, off-by-one mating and a broken return. At J5 the ten pads and
drills match the mirrored installed IDC footprint. Its two diagonal pin-1 strokes are
on B.Fab in this copy. In the B.Silkscreen Gerber under `%TO.C,J5*%` the remaining
mark runs at X101.55 from Y−74.08 to −73.08 mm. Check which end a builder can identify
after fitting J5 and reconcile key, stripe, pin 1 and the −12 V pair.

## Margins that interact

Processing U2902 and R2901/R2902 set an ideal 1.25 V comparison from 2.5 V.
For U2901, ignore offsets and clamp current for this first pass.

| Qualified node | Divider or balance                        | Ideal boundary |
| -------------- | ----------------------------------------- | -------------: |
| Seed analog    | R2903/R2904, 1.25 × (1 + 14.7/10)         |       3.0875 V |
| Receiver       | R2905/R2906, 1.25 × (1 + 11/10)           |        2.625 V |
| Positive audio | R2907/R2908, 1.25 × (1 + 68/10)           |        9.750 V |
| Negative audio | R2909/R2910, 1.25 − (2.5 − 1.25) × 196/20 |      −11.000 V |

At −11.40 V at J5 only **400 mV** remains for D81 and all losses to the sense node
before tolerance, ripple and guard band. If the rack window is specified upstream,
also subtract the ribbon loss. Sweep R2901–10, reference error, bias, D2900 leakage,
comparator offset and local ground differences. A −10.95 V **sense** example misses
by 50 mV. It is possible for the sense point to be more negative than the remote IC.
Measure both. The [output study](product-io-draft.md) gives about 0.61 V nominal
swing margin at ±10.95 V. The working Stereo normal buffer U22 needs 10.47 V peak
at 20 Vpp input. With a 250 mV swing allocation it has just 0.23 V nominal margin.
Check the open right jack with left driven and both outputs loaded. U22 remains
powered with right patched. This branch was present in the capture and may be absent
in an older checkout.

Processing U2903 monitors CTRL_5V. Its
[MCP120-460 trip range](https://ww1.microchip.com/downloads/en/DeviceDoc/11184d.pdf#page=2)
is 4.35–4.60 V. A 4.70 V example is only 100 mV above the upper trip before ripple
and startup considerations. The delay starts on this rail. Do not assume a new
delay when the last analog comparator releases. Trace CV_RAILS_OK through Q2900
and the Q2901/Q2902 shunt driver. Capture relay release and shunt takeover against
the receiver supply on the [ADC surrogate](interboard-cv-review.md).

## Count the loads before publishing a current rating

| Domain      | Both variants                                                                                      | Stereo increment or remaining work                                                                                                   |
| ----------- | -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| ± audio     | Processing U20, four dual AD823s U700–702 and U704 on each I/O, pot reference, CV and SEL branches | Add U21 and U22, their networks and a second loaded output. Measure actual per-rail current in both polarities                       |
| CTRL_5V     | H39 via D83, receiver regulation and qualification, PhotoMOS, display, gate and FX circuits        | Add U5, switched pulls, Q702 path and second FX. R1212 alone limits its ideal 5 V contribution to 3.33 mA at nominal 1.5 kΩ          |
| Seed rails  | Identify internal consumption, panel ID, presence and digital loads at H39 or USB                  | Carry the 10 mA digital 3.3 V expansion allowance through the Seed conversion once. Break out future MIDI separately. SD is deferred |
| Panel local | Display regulator U1221, U1230 and segment/digit drivers, SEL_QUAL_5V and SEL_ANALOG_3V            | Check full brightness, multiplex peaks, startup defaults, encoder activity and both FX states with the actual display                |

Pot tracks stay energized under CV override. At the nominal ±5.1105 V from U704,
three 10 kΩ tracks to ground and three across the pair require 4.599 mA sourced
and 3.066 mA sunk at the reference outputs. Include feedback, buffer supply current
and R3724's separate `(Vpost+ − 5 V) / 3.30 kΩ` shunt branch. These are local
loads. Do not add them again to an inclusive measurement at the rack.

### Common enable load step

Use the [trial drops](through-hole-cv-study.md) of 1.5 V per LED and 0.2 V at the
sink at 4.75 V supply to screen the actual resistor values. These are assumptions
for sensitivity analysis. Solve the fitted LED and driver curves at temperature
before accepting any branch.

- R2800/2812/2824/2836/2848/2860 each drive two series LEDs through 300 Ω.
  The six branches together draw `6 × (4.75 − 3.0 − 0.2) / 300 = 31.0 mA`.
  At 4.70 V, 5.00 mA each falls to 4.95 mA for an illustrative +1% resistance.
- Processing R1111 and U1103 share that sink. One LED through 680 Ω draws
  `(4.75 − 1.5 − 0.2) / 680 = 4.49 mA`. Under those drops 5 mA needs 5.10 V.
  The combined illustrative step is **35.49 mA**. I/O R1119 and U1105 are
  a separate branch behind D1100 and two transistor stages. Check it separately.
- Panasonic lists 5 mA as the lower recommended drive and 3 mA as the maximum
  operate-current specification for [AQW212EHAX](https://industry.panasonic.com/ap/en/products/control/relay/photomos/number/aqw212ehax)
  and [AQY212EHAX](https://industry.panasonic.com/global/en/products/control/relay/photomos/number/aqy212ehax).
  Operating once does not establish timing or recommended drive margin. Capture
  CTRL_5V, each string current, relay state and any enable chatter together.

### Converter, heat and startup

[RECOM R-78E5.0-0.5, pp. 1–2](https://recom-power.com/pdf/Innoline/R-78E-0.5.pdf)
lists 7–28 V input, 500 mA output, 220 µF maximum capacitive load, a 100 °C maximum
case temperature and ambient derating. A 500 mA rating is shared across the whole
5 V domain. Check the light-load ripple recommendation above 2% (10 mA), especially
with USB taking the Seed load. At 11.40 V at J5, D82 and other losses have 4.40 V
to the 7 V input boundary. The negative analog constraint is much tighter.

As a **sensitivity example**, compare the same hypothetical 5 V, 300 mA load
at 11 V after D82. A linear stage neglecting ground current would dissipate 1.80 W.
A switcher at an assumed 85% would take 160.4 mA and lose 265 mW. The efficiency is
illustrative, not a guaranteed minimum. At a hypothetical 50 °C local ambient the
case-rise allowance to the published ceiling is 50 °C before guard band. Check the
derating curve and actual case temperature in the rack. Verify noise at quiet audio
outputs during switching, display scans, relay steps and maximum processing.

Reproduce the example with [rail_budget.py](../../.agents/skills/eurorack-power/scripts/rail_budget.py).
Replace `"efficiency": 0.85` with `"iq_ma": 0` for the idealized linear comparison.
Replace the trial load with a list of measured or bounded contributors for each panel.
The missing positive analog branch deliberately prevents a complete rack result.

```json
{
  "rack+": {"v": 11.4, "loads_ma": {"analog": null}},
  "protected": {"v": 11, "parent": "rack+", "iq_ma": 0, "loads_ma": {}},
  "control": {"v": 5, "parent": "protected", "efficiency": 0.85,
              "loads_ma": {"trial": 300}, "limit_ma": 500},
  "rack-": {"v": -11.4, "loads_ma": {"analog": null}}
}
```

For nominal direct capacitors from each named rail to ground, sum Processing
C80/81, C201/202, C83 and C2900/2902 with the fitted I/O C700–706, C708/709,
C22 and C1220. Stereo adds C211/212, C221/222 and C52.

| Rail                | Mono stack | Stereo stack | Illustrative charge from zero, Mono / Stereo |
| ------------------- | ---------: | -----------: | -------------------------------------------: |
| AUDIO_+12V at 12 V  |    11.5 µF |      11.7 µF |                               138 / 140.4 µC |
| AUDIO_-12V at −12 V |    10.5 µF |      10.7 µF |                     126 / 128.4 µC magnitude |
| CTRL_5V at 5 V      |    12.5 µF |      12.6 µF |                                 62.5 / 63 µC |

For a hypothetical 1 ms ramp the last row alone averages 62.5 or 63 mA locally.
This excludes C82 at REG_IN_PROT, C1 and Seed behind D83, display and SEL subrails,
the receiver and concurrent operating loads. Check effective capacitance, isolation,
converter startup into downstream loads and peaks with a real source. Neither a peak
inrush limit nor a complete rack rating follows from these subtotals.

## Partial power and verification handoff

One USB-only counterexample is worth probing. On Processing, H38 can feed R1132
(47 kΩ), D1130 and CV_RX_RELAY_N at U1106.3. R2913 and R2914 lead back toward
CTRL_5V through 4.7 kΩ and 47 kΩ. With Q2900 off, an ideal diode, other branches
open and CTRL_5V held at zero, the reduced path gives
`3.30 × 51.7 / (47 + 51.7) = 1.73 V` and about 33 µA. The actual off rail can float.
Include Q2901, leakage and diode drops. At a **3.0 V** supply the same ideal calculation
gives 1.57 V, inside the 1.50–1.87 V rising threshold spread in
[TI SN74LVC1G98 section 5.5](https://www.ti.com/lit/ds/symlink/sn74lvc1g98.pdf#page=5).
Do not extrapolate that table row into a guaranteed 3.3 V threshold. Check both ramp
directions and the actual truth table. The pull on pin 6 is a different input.
Observe D26 together with A6 before inferring a false selection. Panel U1106 is a
different part, the SEL analog supervisor.

| Condition                                    | What to establish                                                        | Evidence to collect                                                                                                                                    |
| -------------------------------------------- | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Off, patch present                           | No signal-fed operation or excess injection, including through outputs   | Bound clamps, pins, rails and returns under the agreed input faults. Start with surrogates                                                             |
| Rack only                                    | Both analog rails, local 5 V and H39 work under the same load            | At J5, TP80/81, Processing TP2/3 and I/O endpoints log ripple, minimum voltage, current and heat                                                       |
| USB only                                     | Seed alive with rack domains absent                                      | Probe D83 both sides, U1106.3, D26, H18 through R205 and Stereo H19 through R215 into dark analog stages                                               |
| Rack and USB, either order                   | Confirm which source carries each load and no unintended reverse current | Measure signed currents at VBUS, VIN and rack during connect, enumeration and each removal                                                             |
| One rail late or missing, reset or brownout  | No false CV validity, injection, chatter or persistent lockup            | Capture the last comparator, shunt, ADC, USB and display I²C in both directions. R1221/22 pull to independent DISPLAY_3V3, about 0.70 mA each when low |
| Reversal, displacement, return loss or short | Establish protective paths and component limits before any trial         | Inspect continuity, cable and plots unpowered. Keep destructive cases analytical pending an approved limited fixture                                   |

[#14](https://github.com/tahoma/t3k-diy-euro/issues/14) should set actual load,
voltage, injection, current-limit, thermal and stop criteria before first power.
Use the [bench plan](dev-v1-bringup.md) where the isolation hardware exists.
Verify disconnected continuity first, then current-limited rails without the Seed,
then the fitted assembly with power removed between changes. Bring in USB only
after checking source isolation. Capture bandwidth, reference points, load, temperature,
firmware and uncertainty. Distinguish [Dev evidence](https://github.com/tahoma/t3k-diy-euro/issues/109)
from the [assembled product tests](https://github.com/tahoma/t3k-diy-euro/issues/105).
Record unresolved limits as open. The [contrasting review](agent-skills.md#power-architecture-and-protection)
uses separate assumptions.
