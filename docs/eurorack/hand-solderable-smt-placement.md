# 6 HP single-face SMT placement screen

This historical single-face trial records the #143 geometry. The
[full CV placement study](full-cv-placement.md) reuses it to compare
leaded and SMT assembly. The active product plan follows
[ADR 0011](decisions/0011-single-product-v1-layouts.md).

The captured Processor audio amplifier moves from DIP-8 to SOIC-8 in this
trial, recovering about **65 mm²** on the I/O-facing side. The six ordinary CV
conditioners still need a placement or partition study. The closest
historical package estimate consumes almost the entire free area on that
face, and the current trial has no space for even one full-size PhotoMOS
relay courtyard.
[#35 layout](https://github.com/tahoma/t3k-diy-euro/issues/35) ·
[Existing placement and courtyard drawing](mono-processor-placement-trial.md#processor-v1-fit)

## Captured Processor and Mono circuits

Keep the 28 × 113 mm Processor outline, J1/J2, Seed3, rack power and
panel hardware. Treat the I/O-facing side as the one SMT assembly face
for this Processor comparison. The Mono I/O board could use its
Processor-facing side for SMT. Its pots, jacks, maintained toggle and
encoder are mechanically fixed through-hole parts in this comparison.

The screen uses the 55 placed Processor footprints from the c5a6371
main baseline, the 0.5 mm edge
reserve and the same Seed3, J4 and PROG projections as the
[current courtyard drawing](figures/processor-courtyard-screen.svg).
Model courtyard bounding rectangles and reserve 0.15 mm around the
projecting pads of opposite-face through-hole parts. Mark a 0.10 mm
occupancy grid and test rectangle origins every 0.50 mm in both
orientations. The fixed projections are the historical trial values.
Repeat the screen when #20 approves the PROG and Seed3 positions.

| Processor package screen                                                           | I/O-facing free area | Rack-facing free area | Combined free area |
| ---------------------------------------------------------------------------------- | -------------------: | --------------------: | -----------------: |
| Through-hole placement baseline                                                    |          1,459.3 mm² |             805.8 mm² |        2,265.1 mm² |
| Replace U20 with SOIC-8 at the same courtyard center                               |          1,524.7 mm² |             805.8 mm² |        2,330.5 mm² |
| Also shrink the 14 I/O-facing axial resistors and four ceramic disk sites in place |          1,924.9 mm² |             871.8 mm² |        2,796.7 mm² |

![Processor I/O-facing courtyard comparison for the DIP baseline, SOIC, and compact passives](figures/processor-smt-courtyard-screen.png)

[Editable courtyard drawing](figures/processor-smt-courtyard-screen.svg) ·
[Frozen KiCad courtyard census](figures/processor-smt-courtyard/census.json)

U20 used the AD823ANZ audio amplifier in the through-hole baseline. The AD823ARZ-R7 trial
uses the stock 1.27 mm SOIC-8 footprint. Its 7.49 × 5.49 mm courtyard
replaces the 9.82 × 10.75 mm DIP rectangle. The eight removed tails
were already inside the rack-facing Seed3 projection. The Mono swap
from LM2903P to LM2903DR at U3 has the same nominal courtyard change
and removes eight more through-hole tails. That saving belongs to the
Mono I/O board. U3 stays on B.Cu, shifted 2.81 mm to clear the adjacent
through-hole lands. A front-face trial at the new body center overlaps
the R26 and J21 courtyards. Verify room to hand-solder and rework U3
with the through-hole parts fitted.

The third Processor row is a package sensitivity
using 0603 resistor and 0805 capacitor hand-solder lands. It holds
electrolytics, rack power, the audio protection semiconductors and
J1/J2 fixed. Each passive still needs voltage, power, tolerance,
capacitance and sourcing review.
[Package candidates](component-datasheets.md#hand-solderable-smt-study) ·
[AD823 packages](https://www.analog.com/media/en/technical-documentation/data-sheets/ad823.pdf#page=19) ·
[LM2903 SOIC](https://www.ti.com/product/LM2903/part-details/LM2903DR)

The bare-rectangle screen fits four additional non-overlapping SOIC-8
courtyards by first fit on the I/O face after the U20 change and eight
after the optional passive changes. It finds zero **10.7 × 10.7 mm**
dual relay sites in either case. It includes the separate rack-facing
areas to show effects of removed tails. The two faces cannot be added
to budget a one-face build. Footprint windows also need room for
connections, soldering and the mated board. The Processor's current
J4 footprint reserves an unfitted expansion connector on the rack
face. Select the through-hole option and check the service envelope
in [#55](https://github.com/tahoma/t3k-diy-euro/issues/55) before
populating that position.

## Ordinary CV and SEL.CV load

Keep the historical six-channel fixture census as an apples-to-apples
package comparison. The 137 sites include 75 resistors, 31 capacitors,
seven DIP dual amplifiers and shared references and qualifiers.
Remove the bench jumpers, probes and panel controls as in the earlier
study. The KiCad hand-solder courtyard bounding rectangles are
3.39 × 1.55 mm for 0603 resistors, 3.79 × 1.99 mm for 0805 resistors,
4.99 × 2.35 mm for 1206 resistors, and 3.85 × 2.05 mm for 0805
capacitors. Hold the other package dimensions fixed.

| Historical six-cell circuit envelope                        | Courtyard sum | Compared with 1,524.7 mm² I/O face |
| ----------------------------------------------------------- | ------------: | ---------------------------------: |
| Flat axial resistors and captured capacitor and IC packages |   4,255.5 mm² |                   2,730.8 mm² over |
| 1206 resistors only                                         |   2,861.5 mm² |                   1,336.8 mm² over |
| 0603 resistors only                                         |   2,376.1 mm² |                     851.4 mm² over |
| 0805 resistors and capacitors                               |   2,090.9 mm² |                     566.2 mm² over |
| 0603 resistors and 0805 capacitors                          |   1,919.3 mm² |                     394.6 mm² over |
| Also move the seven dual op-amps to SOIC-8                  |   1,468.2 mm² |                     56.5 mm² spare |

The last row retains the historical six 0.65 mm TSSOP sites and
excludes SEL.CV. Its area illustrates the compaction, with circuit
changes still needed for the hand-solderable package shortlist.
[Historical prototype scope](protected-cv-prototypes.md#circuit-drafts)

The [PhotoMOS trial](through-hole-cv-study.md) makes the alternative
more concrete. Each ordinary channel receives one dual relay and one
dual op-amp for the modeled reference-buffer and gain functions.
Count 13 resistors in the signal and shunt path, one relay LED
resistor, one filter capacitor and one SOT-23 ADC shunt per channel.
Include one shared SOT-23 regulator and leave the unsettled rail
qualifier, guard/reference circuitry, decoupling and calibration out
of the sum. The resulting **1,519 mm²** is a lower bound. The six dual
relay envelopes account for about **687 mm²** of it. Panasonic's
surface-mount versions keep the molded DIP body and have wider land
rows. The change removes holes and tails while preserving the broad
XY requirement.

Three additional SOIC-8 duals for the six buffered wipers add
**123 mm²** if placed on the Processor. The known buffered SEL.CV
trial devices alone add about **168 mm²** for two SOIC-8 devices,
one single PhotoMOS and two SOT-23 sites. This subtotal excludes the
high-impedance passives, guard clamps and D26 drive. Ordinary CV,
wiper buffers and SEL.CV therefore start at about **1,810 mm²** in
this example, before interconnects and routing. That exceeds the
1,525 mm² available after the captured SOIC change. The optimistic
1,925 mm² passive case leaves about 115 mm² by area while still
having zero suitable dual-relay pockets at the current placement.
[Trial ordinary-channel model](../../hardware/eurorack/dev-v1-io/cv-input-prototype/parameter/parameter-cell-through-hole.cir) ·
[Panasonic relay dimensions](https://industry.panasonic.com/ap/en/products/control/relay/photomos/ge2a_aqw21_e)

Proceed with placement comparisons using the same qualified circuit on
the bench and product. Partitioning normaling or conditioning onto the
I/O board needs a deliberate J1/J2 signal-domain review. Qualify the
analog returns, partial-power isolation, stable references, shortest CV
route, display and USB installation, and the 2.2 MΩ selector guard.
The complete routed stack and solder access remain with #20 and #35.
Fabricated-board measurements belong to the follow-up qualification issues.

## KiCad design checks

The package changes preserve the schematic net assignments on all four
projects. Processor and Dev v2 retain all 50 mating contacts and the same
net map. Configured ERC reports zero findings on all four schematics.

| KiCad 10.0.8 placement check | Physical errors | Physical warnings | Unrouted entries | Schematic parity findings                  |
| ---------------------------- | --------------: | ----------------: | ---------------: | ------------------------------------------ |
| Processor                    |               0 |                28 |              123 | 0                                          |
| Dev v2                       |               0 |                 0 |              252 | 0                                          |
| Mono                         |             136 |               109 |               69 | 0                                          |
| Stereo, schematic only       |               1 |                 0 |                0 | 76 footprints awaiting initial placement   |

Processor warnings are inherited silkscreen findings. Mono removes six
inherited errors and one warning compared with the through-hole baseline.
The empty Stereo layout reports an invalid outline. Complete placement
and routing before release. The powered and hand-assembly checks are in
[#128](https://github.com/tahoma/t3k-diy-euro/issues/128).

## Reproduce the area comparison

The bundled census preserves the baseline PCB projections and the historical
conditioner footprint counts extracted with KiCad 10.0.8. Run from the repo
root to repeat this comparison and render the review drawing:

```sh
courtyards=docs/eurorack/figures/processor-smt-courtyard
python3 "$courtyards/measure.py" "$courtyards/census.json"
python3 "$courtyards/draw.py" "$courtyards/census.json" /tmp/processor-smt-courtyard-screen.svg
rsvg-convert --zoom 2 -o /tmp/processor-smt-courtyard-screen.png /tmp/processor-smt-courtyard-screen.svg
```
