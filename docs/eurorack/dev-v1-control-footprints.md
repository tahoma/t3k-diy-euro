# Dev v1 through-hole control fit trial

Use these trial lands on the standalone bench PCB. Their origins are the
jack opening and encoder shaft. The drill coordinates and slot dimensions
match the existing [10 mm panel fit coupon](../../hardware/eurorack/fit-coupon/README.md).
This is a PCB fit check of stock parts at the bench, with the product panel
stack still tracked in #20.
[Footprint comparison](figures/dev-v1-control-footprints.png)

| Part and trial land           | Dev v1 use                                                             | Contact assignment                                                                  |
| ----------------------------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| Qingpu WQP518MA normalled     | Six parameter CV jacks, SEL.CV and both bypass gates.                  | T = tip, TN = tip normal, S = sleeve.                                               |
| Qingpu WQP518MA two-contact   | Four audio jacks for the independent stereo paths.                     | T = tip, S = sleeve. The normal lug has an electrically unnumbered plated slot.     |
| Same Sky ACZ11BR2E encoder    | Through-hole SEL push encoder. Full variant ACZ11BR2E-20FD1-20CZ-0546. | A, B and C for the encoder. D/E map to S1/S2 on the push switch.                    |

Qingpu case boundaries use the earlier CAD envelope. Confirm the actual
body, contact order, plug reach around the 3.6 mm relief, slot tolerances
and solder access on received parts. Verify the encoder tabs, clockwise
phase order and push behavior on the exact longer-bushing variant.
[Qingpu drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf) ·
[Encoder datasheet](https://www.sameskydevices.com/product/resource/acz11.pdf)

## Remaining bench controls and connectors

| Reference | Board-mount candidate                                      | Contact assignment                                                              |
| --------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------- |
| SW1, SW2  | E-Switch `100SP1T1B1M2REH`, maintained ON–ON, through-hole | Terminal 2 is common. Terminals 1 and 3 are BYPASS and PROCESS, respectively.   |
| J1701     | Same Sky `SJ3-350103A`, vertical TRS, through-hole, DNP    | S/R/T are the manufacturer's 1/2/3. Confirm Type A loop polarity at this jack.  |
| J4        | JST `B3B-PH-K-S`, keyed 2.00 mm pitch, through-hole, DNP   | Pin 1 DGND, 2 conditioned 3.3 V MIDI RX, 3 expansion 3.3 V. Mates with `PHR-3`. |

Verify the toggles' actuator direction and lug clearance on the bench.
Check the optional TRS jack with a Type A lead and keep J4 unpopulated
while using the onboard receiver. Dev v1 J4 uses a PH mate. The shared
processor's J4 remains the existing SH connector.
[Courtyard check and drill preview](figures/dev-v1-tht-fit.png) ·
[Editable diagram](figures/dev-v1-tht-fit.svg)
[E-Switch drawing](https://configured-product-images.s3.amazonaws.com/Datasheets/100.pdf) ·
[Same Sky drawing](https://www.sameskydevices.com/product/resource/sj3-350103a.pdf) ·
[JST PH series drawing](https://www.jst-mfg.com/product/pdf/eng/ePH.pdf)
