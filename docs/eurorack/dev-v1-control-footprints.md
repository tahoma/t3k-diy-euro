# Dev v1 through-hole controls

Use the native PCB for jack and encoder centers, drill dimensions and clearances.
The standalone board includes its own plug-detection circuits. Product panel
fit remains tracked in #20. [Current board and clearances](dev-v1-placement.md) ·
[Top-entry jack circuit and mechanical screen](dev-v1-control-sections.md#dev-v1-plug-insertion-sensing)

| Part                        | Dev v1 use                                                             | Contact assignment                                                              |
| --------------------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Same Sky SJ3-35053D         | Six parameter CV jacks and two bypass jacks.                           | Pins 2/4 are tip/normal. Pins 3/5 are ring/normal for plug detection.           |
| Qingpu WQP518MA normalled   | SEL.CV.                                                                | T = tip, TN = tip normal for plug detection, S = sleeve.                        |
| Qingpu WQP518MA two-contact | Four audio jacks.                                                      | T = tip, S = sleeve. The normal lug has an electrically unnumbered plated slot. |
| Same Sky ACZ11BR2E encoder  | Through-hole SEL push encoder. Full variant ACZ11BR2E-20FD1-20CZ-0546. | A, B and C for the encoder. D/E map to S1/S2 on the push switch.                |

Qingpu case boundaries use the earlier CAD envelope. Confirm the actual
body, contact order, plug reach around the 3.6 mm relief, slot tolerances
and solder access on received parts. Verify the encoder tabs, clockwise
phase order and push behavior on the exact longer-bushing variant.
[Same Sky jack drawing](https://www.sameskydevices.com/product/resource/sj3-3505x.pdf#page=2) ·
[Qingpu drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf) ·
[Encoder datasheet](https://www.sameskydevices.com/product/resource/acz11.pdf)

## Remaining bench controls and connectors

| Reference | Board-mount candidate                                      | Contact assignment                                                            |
| --------- | ---------------------------------------------------------- | ----------------------------------------------------------------------------- |
| SW1, SW2  | E-Switch `100SP1T1B1M2REH`, maintained ON–ON, through-hole | Terminal 2 is common. Terminals 1 and 3 are BYPASS and PROCESS, respectively. |
| J1701     | Same Sky `SJ3-35063BG`, right-angle TRS, through-hole, DNP | R/T are pins 2/3 for Type A. Pins 5/6 are the isolated plug-insertion switch. |

Verify the toggles' actuator direction and lug clearance on the bench.
Check the optional onboard TRS receiver with a Type A lead. Use the probe posts for internal logic access.
[Routed board and drill review](dev-v1-placement.md#bare-board-quote-and-release-review) ·
[E-Switch drawing](https://configured-product-images.s3.amazonaws.com/Datasheets/100.pdf) ·
[Same Sky drawing](https://www.mouser.com/datasheet/2/1628/sj3_3506x-3510811.pdf#page=2) ·
[MIDI plug presence](dev-v1-midi-select-bus.md#trs-midi-plug-presence)
