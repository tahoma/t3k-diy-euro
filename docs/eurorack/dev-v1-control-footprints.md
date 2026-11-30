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
phase order and push behavior on the exact longer-bushing variant. The
maintained bypass toggle still needs an exact board-mount part and drawing.
[Qingpu drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf) ·
[Encoder datasheet](https://www.sameskydevices.com/product/resource/acz11.pdf)
