# Eurorack mechanical component models

The STEP files are dimensioned mechanical previews. The drawings define the
body, mounting axis and terminal layout where specified. The CadQuery sources
record the assumptions used for undimensioned geometry. For the panel fit
trials, apply the documented spacer, faceplate, nut and washer stack separately.
[10 mm fit coupon](../fit-coupon/README.md) ·
[Panel stack #20](../../../docs/eurorack/front-panel-z-stackup.md)

| Component                            | STEP                                                                                                                          | Editable source                                       | Mechanical drawing                                                                                                     |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| E-Switch `100SP1T1B1M2REH`           | [Toggle](E-Switch_100SP1T1B1M2REH.step)                                                                                       | [Switch and encoder source](switch_encoder_models.py) | [E-Switch 100 series](https://configured-product-images.s3.amazonaws.com/Datasheets/100.pdf)                           |
| Same Sky `ACZ11BR2E-20FD1-20CZ-0546` | [Encoder](Same-Sky_ACZ11BR2E-20FD1-20CZ-0546.step)                                                                            | [Switch and encoder source](switch_encoder_models.py) | [ACZ11 family](https://www.sameskydevices.com/product/resource/acz11.pdf)                                              |
| Alpha `RD901F-40-15F-B10K`           | [Potentiometer](Alpha_RD901F-40-15F-B10K.step)                                                                                | [Potentiometer source](potentiometer_model.py)        | [Alpha family drawing, pp. 5 and 7](https://www.taydaelectronics.com/datasheets/files/A-4728-1.pdf#page=5)             |
| Houkem `2521` common anode           | [Display](Houkem_2521_CA.step)                                                                                                | [Display source](houkem_2521_model.py)                | [Houkem drawing](https://img.waimaoniu.net/538/538-202108192048050973.jpg)                                             |
| Qingpu `WQP518MA`                    | [TS jack](Qingpu_WQP518MA.step)                                                                                               | [Jack source](jack_models.py)                         | [Qingpu drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf)                            |
| Same Sky `SJ3-350103A`               | [TRS jack](Same-Sky_SJ3-350103A.step)                                                                                         | [Jack source](jack_models.py)                         | [Same Sky drawing](https://www.sameskydevices.com/product/resource/sj3-350103a.pdf)                                    |
| Same Sky `SJ3-35053D`                | [Top-entry TRS jack](Same-Sky_SJ3-35053D.step)                                                                                | [Jack source](jack_models.py)                         | [Same Sky drawing](https://www.sameskydevices.com/product/resource/sj3-3505x.pdf)                                      |
| Same Sky `SJ3-35063BG`               | [Side-entry MIDI jack](Same-Sky_SJ3-35063BG.step)                                                                             | [Jack source](jack_models.py)                         | [Same Sky drawing](https://www.sameskydevices.com/product/resource/sj3-3506x.pdf#page=2)                               |
| J1/J2 trial mating pair              | [J1 male](Trial_J1_DWM.step) · [J2 male](Trial_J2_DWM.step) · [J1 socket](Trial_J1_SLM.step) · [J2 socket](Trial_J2_SLM.step) | [Connector source](interboard_models.py)              | [DWM](https://suddendocs.samtec.com/catalog_english/dwm.pdf) and [SLM](https://suddendocs.samtec.com/prints/slm-d.pdf) |
| Samtec 22-contact product J1         | [DWM](Product_2x11_DWM.step) · [SLM](Product_2x11_SLM.step)                                                                   | [Connector source](interboard_models.py)              | [DWM](https://suddendocs.samtec.com/prints/dwm-th.pdf) · [SLM](https://suddendocs.samtec.com/prints/slm-d.pdf)         |
| Samtec 14-contact product J2/J3      | [DWM](Product_2x07_DWM.step) · [SLM](Product_2x07_SLM.step)                                                                   | [Connector source](interboard_models.py)              | [DWM](https://suddendocs.samtec.com/prints/dwm-th.pdf) · [SLM](https://suddendocs.samtec.com/prints/slm-d.pdf)         |

Model X follows footprint X. Model Y is the negative of KiCad footprint Y.
Model Z is zero at the PCB seating plane and increases toward the part
body. With a zero-offset model assignment, KiCad handles footprint
rotation and the back-side placement of the Dev v2 sockets.

The Qingpu TS and normalled footprints use the same mechanical jack,
including the normal lug and the separate coupon hex nut. The modeled
housing reaches 0.75 mm past the provisional fabrication outline
toward the tip terminal, inside the footprint courtyard at nominal
dimensions. The two jack models include simplified terminal sections.
The optional Same Sky TRS jack uses a molded nose and locating boss.

The potentiometer uses the same hole, slot and shaft centers as the KiCad
Alpha land. The nominal PCB-to-shoulder distance is 10 mm, with a 5 mm
bushing and a 15 mm shaft above the shoulder. The D-flat length and
retention tab projection need sample measurements.

The display model has a 12 × 7 × 6.5 mm body and all nine lead centers on
the documented pitch. The 2.2 mm lead projection is a trial value. Measure
actual samples before deciding whether product panel mounting needs a socket.

The encoder model shows the released shaft. The toggle shows one detent,
with a simplified actuator pivot. Use a sweep over both toggle positions
when checking close panel clearance. The J1/J2 models are family-based envelopes
drawn for the current pad patterns. Final connector order codes, mechanical
keying, standoffs and measured seating still belong to the
[mating coupon](https://github.com/tahoma/t3k-diy-euro/issues/111).

The four-lead AQY212EHAX and eight-lead AQW212EHAX PhotoMOS models use the
Panasonic molded-body and gull-wing terminal dimensions. The model includes
a pin-1 recess for visual orientation. The board silkscreen dot is visible
beside pin 1 after placement.
[Four-lead dimension drawing](https://mediap.industry.panasonic.eu/assets/download-files/import/semi_eng_ge1a_aqy21_e_dip4.pdf#page=6) ·
[Eight-lead dimension drawing](https://industry.panasonic.com/ac/cdn/e/control/relay/photomos/catalog/semi_eng_ge2a_aqw21_e.pdf#page=5)

The STEP files can be re-imported for dimensional and seating checks. To
rebuild them without replacing the checked files,
run these commands from the repository root with CadQuery installed.

```sh
step_dir=$(mktemp -d)
python hardware/eurorack/3d-models/switch_encoder_models.py --output-dir "$step_dir"
python hardware/eurorack/3d-models/jack_models.py --output-dir "$step_dir"
python hardware/eurorack/3d-models/potentiometer_model.py --output-dir "$step_dir"
python hardware/eurorack/3d-models/houkem_2521_model.py --output-dir "$step_dir"
python hardware/eurorack/3d-models/interboard_models.py --output-dir "$step_dir"
python hardware/eurorack/3d-models/photomos_models.py --output-dir "$step_dir"
```
