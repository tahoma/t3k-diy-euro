# Eurorack component datasheets

## Finalized parts

| Part | Datasheet or drawing | Decision |
| --- | --- | --- |
| Electrosmith Daisy Seed3 | [Datasheet v2.1.0](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf), [official pinout](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Seed3-Pinout.pdf) | Shared processing platform for Mono, Stereo and Dev v1. [ADR 0005](decisions/0005-seed3-resource-allocation.md) |

## Candidates

### Front-panel controls and jacks

The [front-panel study](front-panel-sketch.md) records fixed control positions. The
[stack-up worksheet](front-panel-z-stackup.md) covers seating depth, sourcing and fit trials
for [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).

| Part | Datasheet or drawing | Use or fit evidence |
| --- | --- | --- |
| Same Sky `ACZ11BR1E-15FD1-20C` | [ACZ11, pp. 2 and 4](https://www.sameskydevices.com/product/resource/acz11.pdf) | Provisional 15 mm D-shaft, 20-detent push encoder for both panels. [DigiKey](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/ACZ11BR1E-15FD1-20C/1923362) |
| Same Sky `ACZ11BR2E-20FD1-20CZ-0546` | [ACZ11 drawing](https://www.sameskydevices.com/product/resource/acz11.pdf), [exact variant dimensions](https://www.sameskydevices.com/product/motion-and-control/rotary-encoders/incremental/panel/mechanical/acz11br2e-20fd1-20cz-0546) | 7 mm bushing, 20 mm D-shaft, 20 detents. First alternate for the 9 and 10 mm stack trials. [DigiKey](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/ACZ11BR2E-20FD1-20CZ-0546/2158491) |
| Same Sky `ACZ11BR1E-20FD1-20C`, `ACZ11BR1E-15FD1-12C` | [ACZ11 drawing](https://www.sameskydevices.com/product/resource/acz11.pdf) | Same 5 mm bushing. Longer shaft or fewer detents, respectively. |
| Same Sky `ACZ09BR2E-15FD1-20C`, `ACZ09BR2E-20FD1-30C15P` | [ACZ09 drawing](https://www.sameskydevices.com/product/resource/acz09.pdf#page=2), [revision notice](https://www.sameskydevices.com/product/product-resources/pcn-0740976r-01.pdf) | Compact 7 mm-bushing comparison. Small-lot availability remains unconfirmed. |
| Bourns `PEC11H-4125F-S0020` | [PEC11H drawing](https://www.bourns.com/docs/product-datasheets/pec11h.pdf) | 7 mm bushing with 3 mm lead extension. Trial retention pad extends beyond the projected right edge. |
| Alpha `RE111F-41B3-15F-20P`, CTS `11CEH20F122B` | [Alpha outline, p. 4](https://www.taydaelectronics.com/datasheets/files/A-6328.pdf#page=4), [CTS datasheet](https://www.ctscorp.com/Files/DataSheets/Encoders/encoders-11CE-datasheet.pdf) | Push encoders whose mount tabs reach the projected right edge. |
| Elma `E33-VT610-M01T` | [E33 datasheet](https://s3-us-west-2.amazonaws.com/catsy.655/e33_datasheet_e.pdf) | Compact alternate with a keyed opening. Small-lot availability remains unconfirmed. |
| Bourns `EM14R0D-R20-L032S` | [EM14 datasheet](https://www.bourns.com/docs/product-datasheets/em14.pdf) | ~10 mm optical encoder body for depth comparison. Body crowds the fixed center and stocked variant has no detents. |
| Same Sky `SPK-023A` | [Knob drawing](https://www.sameskydevices.com/product/resource/spk-023a.pdf) | D-shaft knob for PRESET travel trials. [DigiKey](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/SPK-023A/26004449) |
| Alpha `RD901F-40-15F-B10K` | [RD901F family drawing, p. 5](https://www.taydaelectronics.com/datasheets/files/A-4728-1.pdf#page=5), [related T18 model drawing, p. 2](https://www.thonk.co.uk/wp-content/uploads/2017/12/Alpha-9mm-Vertical-T18-RD901F-40-15K-B50K-0057.pdf#page=2) | 10 kΩ linear D-shaft pot for the nominal 10 mm trial. [Tayda](https://www.taydaelectronics.com/10k-ohm-linear-taper-potentiometer-d-shaft-pcb-9mm.html) |
| Alps Alpine `RK09L1140A5L` | [Part dimensions](https://tech.alpsalpine.com/e/products/detail/RK09L1140A5L/) | 10 kΩ linear pot with a nominal 10 mm seat and M9 bushing. The 14 mm washer intrudes into the Mono label space. [DigiKey](https://www.digikey.com/en/products/detail/alps-alpine/RK09L1140A5L/21721672) |
| CTS `09VR1H25F1C103B1` | [09VR drawing, p. 6](https://www.ctscorp.com/Files/DataSheets/Potentiometers/Potentiometer-09VR-datasheet.pdf#page=6) | 8.5 mm nominal seating, 10 kΩ linear, center detent and M9 bushing. [DigiKey](https://www.digikey.com/en/products/detail/cts-electrocomponents/09VR1H25F1C103B1/10270975) |
| Bourns `3310Y-001-103L` | [3310 drawing, p. 3](https://www.bourns.com/docs/Product-Datasheets/3310.pdf#page=3) | 10 kΩ linear with long straight leads for a 6.5 mm stack. Plastic bushing and 3.18 mm shaft. [DigiKey](https://www.digikey.com/en/products/detail/bourns-inc/3310Y-001-103L/1088215) |
| APEM `MPKG40B18` | [Knob drawing](https://media.digikey.com/pdf/Data%20Sheets/APEM%20Components%20PDFs/Control_Knobs%2CMolded_Phenolic.pdf) | Ø11.18 mm set-screw knob for the Bourns shallow pot. [DigiKey](https://www.digikey.com/en/products/detail/apem-inc/MPKG40B18/1795778) |
| Qingpu `WQP-WQP518MA` | [Exact jack drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf) | Switched TS jack for both stack trials. [Tayda](https://www.taydaelectronics.com/wqp-wqp518ma-3-5mm-mono-phone-jack-without-nut.html) |
| `PJ398SM` and `PJ301M-12` Thonkiconn references | [PJ398SM drawing](https://www.thonk.co.uk/wp-content/uploads/2018/07/Thonkiconn_Jack_Datasheet-new.jpg), [PJ301M-12 drawing and PCB relief](https://www.thonk.co.uk/wp-content/uploads/2014/02/Thonkiconn_Jack_Datasheet.pdf) | Switched jack comparisons. Check the footprint and plug-tip relief for the exact ordered variant. |

### Indicators, switches, and connectors

| Part | Datasheet or drawing | Use or fit evidence |
| --- | --- | --- |
| Kingbright `ACDC02-41SYKWA-F01` | [Display datasheet](https://www.kingbrightusa.com/images/catalog/SPEC/ACDC02-41SYKWA-F01.pdf) | Compact two-digit display example for [#8](https://github.com/tahoma/t3k-diy-euro/issues/8) and [#19](https://github.com/tahoma/t3k-diy-euro/issues/19). |
| Kingbright `WP710A10SGC` | [LED datasheet](https://www.kingbrightusa.com/images/catalog/spec/wp710a10sgc.pdf) | 3 mm through-hole FX indicator sizing reference for [#18](https://github.com/tahoma/t3k-diy-euro/issues/18). |
| E-Switch 100 Series | [Toggle family drawings](https://www.e-switch.com/wp-content/uploads/2024/05/100-1.pdf) | Maintained toggle sizing reference for #18. Exact termination and height remain open. |
| Adafruit `6069` | [Panel inlet specifications](https://www.adafruit.com/product/6069) | Round USB-C extension comparison for [#21](https://github.com/tahoma/t3k-diy-euro/issues/21). Its mounting hole is larger than the sketched slot. |
| Samtec SHF / FFSD | [SHF header](https://suddendocs.samtec.com/catalog_english/shf.pdf), [SHF through-hole drawing](https://suddendocs.samtec.com/prints/shf-1xx-01-x-d-xx-xx-xx-mkt.pdf), [FFSD cable](https://suddendocs.samtec.com/catalog_english/ffsd.pdf) | Bench harness for the [Dev v1 interface](dev-v1-board-interface.md#numbering-and-mating). Product J1/J2 mating hardware remains open. |
