# Front-panel fit coupon, 10 mm, revision A

Use these unpowered coupons to measure seating, thread engagement and lead reach before
selecting the final assembly for [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).
The rear face of the 1.6 mm FR-4 faceplate is the Z datum. The panel-facing surface of
the 1.6 mm I/O coupon is 10.0 mm behind it. Each setup has one of each control.

![Nominal sections through the encoder, pot and jack](../../../docs/eurorack/figures/front-panel-fit-coupon-section.png)

## Board and drill files

The [1:1 Letter drill sheet](fit-coupon-drill-sheet.pdf) gives a hand-marking template
for both plates. Use actual size and measure the 50 mm calibration line. The [editable
sheet](fit-coupon-drill-sheet.svg), [preview](fit-coupon-drill-sheet.png) and KiCad boards
use the front view. On the I/O
coupon, the KiCad component side faces forward toward the faceplate.

| Coupon                | Faceplate                                                                                            | I/O coupon                                                                             |
| ---                   | ---                                                                                                  | ---                                                                                    |
| Stereo, 40.34 × 48 mm | [KiCad](stereo-faceplate.kicad_pcb) · [Gerber and drill ZIP](fabrication/stereo-faceplate-rev-a.zip) | [KiCad](stereo-io.kicad_pcb) · [Gerber and drill ZIP](fabrication/stereo-io-rev-a.zip) |
| Mono, 30.18 × 120 mm  | [KiCad](mono-faceplate.kicad_pcb) · [Gerber and drill ZIP](fabrication/mono-faceplate-rev-a.zip)     | [KiCad](mono-io.kicad_pcb) · [Gerber and drill ZIP](fabrication/mono-io-rev-a.zip)     |

The Stereo set is the shorter first build. The rev-A Stereo layout reproduces the earlier
adjacent preset CV jack. The rev-A Mono layout reproduces the earlier closer LOW pot
and lower preset CV jack. Both sets put the right edge 7.0 mm from the encoder center.
Use the Z dimensions from either build with the
[stack-up worksheet](../../../docs/eurorack/front-panel-z-stackup.md).

| Control        |            Stereo X, Y |           Mono X, Y |
| ---            |                   ---: |                ---: |
| PRESET encoder |           33.34, 25.00 |        23.18, 25.90 |
| Alpha pot      | OUTPUT at 33.34, 43.00 | LOW at 23.18, 40.20 |
| PRESET CV jack |           20.17, 25.90 |       15.09, 117.10 |

Coordinates are in mm from the rev-A panel's upper left. The
[current panel sketch](../../../docs/eurorack/front-panel-sketch.md) uses centered
`SEL` controls and the `SEL.CV` jack legend. The coupon tops start at rev-A
panel y = 7.0 mm. The encoder's D/E row faces up on Stereo and down on Mono. The
standoff holes serve the coupon only. Dashed J1 and J2 projections in `User.Drawings`
locate future connector clearance checks. The coupons contain isolated component pads
and omit the processor board, production connectors, and other front-panel components.

Inspect the plated slots in the fabricator's preview. Both I/O coupons have seven
plated slots and eight plated round holes. The centered Ø3.6 mm nonplated opening
under the jack provides plug-tip relief for the trial. The PRESET faceplate cutout is
round. The rev-A drill sheet preserves the earlier custom spacer template for reference.
Use the stock-spacer trial below. Inspect the delivered encoder for a locating tab
and the Alpha pot for a locating feature before deciding on any faceplate relief.
[ACZ11 family drawing](https://www.sameskydevices.com/product/resource/acz11.pdf#page=4)
· [Legacy ACZ11 key drawing](https://static.chipdip.ru/lib/500/DOC011500070.pdf#page=3)
· [Alpha family drawing](https://www.taydaelectronics.com/datasheets/files/A-4728-1.pdf#page=5)
· [Qingpu jack drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf)

## Parts per coupon

|          Quantity | Part                                                                                                                                                                                                                                                                                                                                                       |
| ----------------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|                 1 | Same Sky `ACZ11BR2E-20FD1-20CZ-0546`, M7 nut and washer, and a 6 mm D-shaft knob. The Same Sky `SPK-023A` is the PRESET sample. [Encoder](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/ACZ11BR2E-20FD1-20CZ-0546/2158491) · [Knob](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/SPK-023A/26004449) |
|                 1 | Alpha `RD901F-40-15F-B10K`, its nut and washer, and a representative 6 mm D-shaft knob. [Pot](https://www.taydaelectronics.com/10k-ohm-linear-taper-potentiometer-d-shaft-pcb-9mm.html)                                                                                                                                                                    |
|                 1 | Qingpu `WQP-WQP518MA` switched TS jack and separate `W-QP-NUT-H` hex nut. [Jack](https://www.taydaelectronics.com/wqp-wqp518ma-3-5mm-mono-phone-jack-without-nut.html) · [Nut](https://www.taydaelectronics.com/hex-nut-for-3-5mm-phone-jack.html)                                                                                                         |
|                 1 | Rear SEL spacer candidate for the coupon, stock `AS50-16-6` plain aluminum ring, 8.1 mm ID × 12.7 mm OD × 2.38 mm thick. Trial only. [Manufacturer dimensions and price](https://www.aluminumspacers.com/as50-16-6)                                                                                                                                        |
| 4 Stereo / 5 Mono | M3 female–female standoffs, nominal 10 mm face-to-face, and two M3 screws per standoff. The coupon's Ø3.2 mm holes suit short M3 screws. Verify head diameter and usable thread depth with the hardware.                                                                                                                                                   |

With the 2.38 mm stock spacer, the encoder has a nominal 1.12 mm body gap and
1.28 mm signal-lead projection past the rear of the I/O PCB. The jack's corresponding
dimensions are 1.0 mm and 0.9 mm. The Alpha pot seats close to the board at nominal
dimensions. The encoder has 0.52 mm nominal bushing beyond an assumed 0.5 mm front
washer and 2.0 mm nut with the 1.6 mm FR-4 faceplate, or 0.62 mm with the 1.5 mm
anodized target. Before soldering, measure the actual threads and lead length.
Verify the spacer seats flat, clears any locating tab and nearby hardware, and
handles normal knob turns and pushes without rotation. The rev-A coupon leaves
0.65 mm nominal to the side edge with the ring centered. Center the ring for the
test and check actual clearance. Stop the fit trial if the spacer binds against
a tab or shifts under hand load.

A second M7 × 0.75 panel nut behind the faceplate is a narrower stock option.
The 10 mm-across-flats, 2 mm-thick `670-0010` would give 0.90 mm nominal lead
projection and 0.90 mm nominal bushing margin. Verify usable rear thread and
locating-tab clearance on the sample. [Listed nut dimensions](https://www.litepanels-parts.com/products/2072-nut-hex-m7-x-075-x-10-mm-w-x-2-mm-h-steel-zinc-plated-comes-with-potentiometer/)

## Bench fit check

Use calipers or a depth gauge, feeler gauges, a multimeter, representative 3.5 mm TS
patch leads, and the intended knobs and fasteners. The fit test needs no Seed3.

1. **Measure.** Record plate thicknesses, standoff length and spacer thickness. With each
   part untrimmed, measure along the shaft from its seating shoulder to the shortest
   signal lead and measure the retention tabs separately. Add any rear spacer, then
   subtract the measured faceplate-to-I/O spacing and I/O board thickness to predict
   the available lead past the PCB. Record usable bushing thread and the actual nut
   and washer dimensions.
2. **Dry fit.** Mount the three controls to the faceplate and locate the I/O on its
   standoffs. The PCB should drop over the leads and sit flat. Measure the pot seat,
   body gaps, and the lead projection at the rear. Check that the retention tabs enter
   their slots as intended. Stop the fit check and record any preload, bent lead, or
   signal pin that finishes flush or below the rear surface.
3. **Operate.** Tighten the hardware and check thread engagement, spacer rotation,
   and board flex. Exercise the full pot and encoder travel with knobs fitted. Check
   PRESET push and return at several angles, fully insert and remove representative
   plugs, and test clearance with the jack patched. Refit the assembly and repeat.
4. **Tack and meter.** Once the dry fit passes, tack one lead per part and recheck for a
   relaxed seat before soldering the remaining signal pins. Meter A/B to C while turning
   PRESET and D/E when pressed and released. Check both pot ends and the wiper. On the
   jack, check that TIP and NC have continuity with no plug, then open with a seated
   plug. Check the plug tip and sleeve each reach the right pad and stay isolated.

Record the shortest lead, thread engagement, body gap, travel and plug fit for each
variant. Save front, side and rear photos of the build, including any marginal fits,
with the #20 evidence. Carry forward the measured stack to the populated panel and
actual mated connector check.

## Regenerate and verify

`python3 generate.py` writes all four KiCad boards and the SVG sheet. Use
`rsvg-convert --format pdf --output fit-coupon-drill-sheet.pdf fit-coupon-drill-sheet.svg`
to regenerate the 1:1 PDF. Rev A exports were checked with KiCad 10.0.8 DRC and had zero
violations. Gerbers include `F.Cu,B.Cu,F.Mask,B.Mask,Edge.Cuts`. Export metric Excellon
with separate plated and nonplated files and routed oval slots. See the [component datasheets](../../../docs/eurorack/component-datasheets.md)
for orderable variants and the [section drawing source](../../../docs/eurorack/figures/front-panel-fit-coupon-section.svg)
for the illustrated Z dimensions.
