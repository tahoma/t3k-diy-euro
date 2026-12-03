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

| Reference | Board-mount candidate                                      | Contact assignment                                                            |
| --------- | ---------------------------------------------------------- | ----------------------------------------------------------------------------- |
| SW1, SW2  | E-Switch `100SP1T1B1M2REH`, maintained ON–ON, through-hole | Terminal 2 is common. Terminals 1 and 3 are BYPASS and PROCESS, respectively. |
| J1701     | Same Sky `SJ3-35063BG`, right-angle TRS, through-hole, DNP | R/T are pins 2/3 for Type A. Pins 5/6 are the isolated plug-insertion switch. |

Verify the toggles' actuator direction and lug clearance on the bench.
Check the optional onboard TRS receiver with a Type A lead. Use the probe posts for internal logic access.
[Courtyard check and drill preview](figures/dev-v1-tht-fit.png) ·
[Editable diagram](figures/dev-v1-tht-fit.svg)
[E-Switch drawing](https://configured-product-images.s3.amazonaws.com/Datasheets/100.pdf) ·
[Same Sky drawing](https://www.mouser.com/datasheet/2/1628/sj3_3506x-3510811.pdf#page=2) ·
[MIDI plug presence](dev-v1-midi-select-bus.md#trs-midi-plug-presence)
