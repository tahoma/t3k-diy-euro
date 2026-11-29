# MIDI transport evaluation

Decision owner: [#52](https://github.com/tahoma/t3k-diy-euro/issues/52).
Accepted result: [ADR 0004 — internal UART reservation](decisions/0004-midi-expansion-reservation.md).

The user's intended use is future expansion; MIDI need not ship in v1. The selected outcome is to
reserve a small internal RX-only UART connection, with the external receiver and control firmware
deferred. This report compares alternatives without treating an example or a compile as physical
compatibility evidence.

## Transport comparison

| Option                     | Musical use and host dependence                                                                                           | Pins/peripherals                                                                                                    | Circuit, power and physical cost                                                                                                                                                                                                                                       | Software/updater cost and evidence                                                                                                                                                                                                                                |
| ---                        | ---                                                                                                                       | ---                                                                                                                 | ---                                                                                                                                                                                                                                                                    | ---                                                                                                                                                                                                                                                               |
| TRS Type-A MIDI IN         | Standalone control from a DIN/TRS MIDI sequencer/controller or a computer's MIDI interface; source must provide MIDI OUT. | One UART RX and its peripheral configuration. Default pinned helper also configures TX unless deliberately adapted. | External TRS jack plus isolated current-loop receiver, input/reverse/mispatch protection, bias/decoupling and PCB space. A mono TS audio-jack footprint is not a TRS substitute. Future add-on uses the reserved internal logic connection; no v1 front jack/receiver. | Keeps present USB CDC updater separate. Requires receiver qualification, RX-only transport and explicit control ownership. UART support is source-verified; the receiver and end-to-end MIDI behavior are untested. **Selected as the reserved expansion path.**  |
| Existing USB-C MIDI device | DAW/computer or another USB host; two USB-device ports do not directly connect. No extra module panel port.               | Existing on-Seed USB device port; no new header GPIO.                                                               | Existing front extender remains required. Reuses its data/power/protection path, which #21 still must validate. No new port BOM, but no additional device-power promise.                                                                                               | Pinned initializer switches the shared descriptor mode from CDC to MIDI and replaces receive setup. Composite classes or explicit mode switching plus reliable updater entry would need design and physical tests. **Deferred, not a drop-in upgrade.**           |
| Additional USB device port | DAW/host connection on another cable; does not host a USB-only controller.                                                | Second USB peripheral, PB14/PB15 (`D29`/`D30`, physical 36/37), routing and mode resources.                         | Another connector, ESD/data routing and VBUS/rack-power isolation decisions; extra panel/board/depth space. No host 5 V source is implied.                                                                                                                             | Separate FS/HS handles exist, but device descriptors still share the global CDC/MIDI selector. A second connector does not prove independent classes or updater coexistence. **No v1 reservation.**                                                               |
| Additional USB host        | Potential direct connection to compatible USB-only controllers; the module supplies the host role.                        | Second peripheral/host path, host servicing and a qualified controller/device-class set.                            | Extra connector and protected/current-limited 5 V peripheral supply, switch/overcurrent/VBUS design and cable clearance. Extra regulator/current/inrush budget; rack +5 V remains unavailable by contract.                                                             | Host callback path does not select device MIDI mode, making onboard CDC plus separate host a plausible investigation. Requires continuous host servicing, stack/controller and power tests; VBUS control hooks remain TODO in pinned code. **No v1 reservation.** |

No BOM prices or general controller-compatibility promise are inferred. The internal provision has
one connector footprint and small conditioning components; the optocoupler, raw MIDI jack and
external fault protection belong to a later add-on.

## Candidate envelopes and resource reconciliation

The [JST SH catalogue](https://www.jst.fr/core/file.get?path=doc/jst/family/pdf/esh0125.pdf), pp. 1–3,
gives the BM03B-SRSS-TB 3-pin top-entry body as **5.0 × 2.9 mm**, height **4.25 mm**, with SHR-03V-S
mating housing. The installed KiCad footprint
`Connector_JST:JST_SH_BM03B-SRSS-TB_1x03-1MP_P1.00mm_Vertical` has courtyard bounds of **6.8 × 5.2 mm**.
ADR 0004 reserves a total **10 × 8 mm** connector/conditioning zone and provisional **10 mm free Z**.
A selected harness, wire bend and extraction path must be modeled in #20; those catalog figures are
not full-assembly clearance.

The [Seed3 datasheet](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf)
pinout and pinned `seed::D14` definition identify **PB7 / USART1 RX / physical header 15**.
It avoids the direct ADC pool (`D15`–`D25`, `D28`) and SDMMC (`D1`–`D6`), but PB7's I2C alternate
function cannot also be assigned to a display/control bus. USART1 is reserved for future receive;
PB6/`D13` is not reserved for TX; #5 now reserves it as noise-gate CV presence. #5 reconciles the
remaining display/SD/control choices; it must not count a pin twice or silently use the MIDI
helper's TX default. Six parameter pot/CV pairs, a PRESET push encoder/CV selector, stereo I/O and both bypass interfaces remain mandatory.

An unselected external TRS cost reference is the Same Sky **SJ1-3523N** ([manufacturer datasheet](https://www.sameskydevices.com/product/resource/sj1-352xn.pdf),
[manufacturer-authored mirror](https://www.mouser.com/datasheet/2/1628/sj1_352xn-3510807.pdf)). The installed
`Connector_Audio:Jack_3.5mm_CUI_SJ1-3523N_Horizontal` footprint has a **12 × 11 mm body**, **12 × 14 mm
overall projection including the nose**, and **12.5 × 14.5 mm courtyard**. Its horizontal mounting,
plug/cable space and insulating retention differ from the vertical TS jacks in the panel studies.
This is not a selected, optimized or rack-mispatch-qualified module part. The metal bushing has no
explicit sleeve-isolation guarantee; leaving the sleeve pad unconnected alone does not prove MIDI
input isolation from the panel/receiver ground. Check manufacturer contacts 1/2/3 against footprint
pads S/T/R explicitly. No such jack or footprint is reserved on the v1 panel/carrier.

The **10 mA / 3.3 V / 33 mW** allowance is a project allocation, not measured spare Seed current.
#14 supplies a digital rail with adequate headroom; `3V3A`, raw rack rails and USB-host power are
excluded. The connection is internal 3.3 V logic and power-off mating only. #55 derives conditioning,
unplugged bias and unpowered injection/backfeed behavior; #39 checks them on the actual carrier.

For later external-receiver scale, the Seed3 datasheet's UART MIDI example and the
[MIDI electrical specification](https://midi.org/wp-content/uploads/wpforo/default_attachments/1709416667-ca33-MIDI-10-Electrical-Specification-Update.pdf)
are circuit references. A [Toshiba TLP2361](https://toshiba.semicon-storage.com/eu/semiconductor/product/optoelectronics/detail.TLP2361.html)
is one size/power example (3.7 × 7.0 × 2.1 mm package, 2.7–5.5 V supply, up to 1 mA supply current),
not a selected or qualified MIDI receiver. Input-loop current, reverse/mispatch protection, output
levels, isolation/shield treatment and powered/unpowered behavior require a complete circuit review.

## Functional value and boundaries for later work

A useful input-only feature could address presets with Program Change, automate the six shared
parameters with CCs, and command independent L/R bypass. A preset number alone does not capture
physical knob values or the rack patch. Reproducible scenes would also need parameter snapshots
and stable catalog addressing. No channel, CC number, scene format or MIDI mode is assigned now.

The [MIDI message summary](https://midi.org/summary-of-midi-1-0-messages) defines a 7-bit Program
Change number and 7-bit CC values. Program Change alone addresses 128 values; user-facing numbering
and stable slot identity must be defined with #7. The [CC table](https://midi.org/midi-1-0-control-change-messages)
provides Bank Select and paired MSB/LSB controls. Use bank selection only if the supported catalog
requires it; justify 14-bit CC pairs/NRPN if ordinary 128-level control is insufficient. Smoothing
reduces steps but cannot create resolution or faster NAM/IR loading. There is no audio-rate claim.

At nominal 31,250 baud with 8N1, a byte takes ten serial bits: a two-byte Program Change occupies
0.64 ms and a three-byte CC 0.96 ms, before queueing/processing. These are calculated wire times,
not audio-latency measurements; MIDI bypass does not automatically inherit the rack gate's timing
specification. Running status/USB transport may change traffic, not preset activation costs.

| Ownership question               | V1 behavior and constraint on a future accepted MIDI contract                                                                                                                                                                                                                                                                                                                                                                        |
| ---                              | ---                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Parameter/preset owner           | V1 parameters follow current pots or patched CV; PRESET uses ADR 0008's encoder/CV contract. Future MIDI needs explicit ownership/latching, otherwise continuously sampled pots overwrite every message. Patched CV must retain priority unless separately changed.                                                                                                                                                                  |
| CV removal                       | Parameters resume the current pot with smoothing/no pickup. PRESET CV removal retains the committed active preset under ADR 0008; later MIDI must not invent a return latch.                                                                                                                                                                                                                                                         |
| Bypass owner                     | Patched gate HIGH requests dry and LOW requests processing, independently per channel. MIDI must not silently displace either valid level. Unplug retains the accepted current-toggle return.                                                                                                                                                                                                                                        |
| Startup/disconnect/manual return | Startup parameters/gate/toggles remain live; patched PRESET CV is live, while unpatched PRESET restores the last successful manual selection (default 1 only without a valid saved identity). Ordinary UART/TRS disconnection is not reliably detectable, and the 3-pin header has no presence signal. Define an explicit return-to-panel gesture/source indication; do not promise an unplug reset or arbitrary inactivity timeout. |
| Preset publication               | All requests use the same latest-stable selection, coherent stereo transaction, dry fallback and last-working recovery rules. MIDI cannot bypass asset validation or make bank upload a live operation.                                                                                                                                                                                                                              |
| Work bounds                      | Parse/dispatch outside the audio callback; explicitly bound service work, queue occupancy, overflow reporting and parameter/preset coalescing. Preserve required bypass transitions rather than indiscriminately coalescing events. Qualify CPU/RAM/control timing under sustained traffic.                                                                                                                                          |

### Required PRESET presence and future source-presence reservation

[ADR 0008](decisions/0008-61-preset-push-encoder.md) adopts 61 stable presets and a push encoder.
PRESET CV retains A6/D21/index6; D26 presence is required in v1 for automatic CV priority including
patched 0 V, even without MIDI. #15/#16/#24 qualify and implement it. The other six parameter and
two bypass-presence inputs remain reserved/ignored in v1 for a possible MIDI-capable front end.
All nine contacts/routes remain in the first processing-board design; #20/#34 review the full
connector, bias, return and power-state behavior. Internal flags are active-HIGH 3.3 V/default LOW;
raw rack voltage must not reach them, and an unequipped LOW cannot prove no cable is patched.

Known mono/stereo ID profiles require PRESET-only detection without yet claiming qualification;
ID codes/windows remain fixed. #56 owns later receiver/MIDI control and additional sensing enablement,
not the required v1 PRESET detector. Required encoder D3/D4/D5 plus PRESET D26 bring the budget to
18 required/9 reserved/4 spare; eight ADC paths remain. D1/D2/D6/D25 retain generic internal exposure
and preferred SPI3 roles without a peripheral/device/driver or power allocation. No expander,
bus CV/Gate or Select Bus support is adopted by this selector decision.

MIDI OUT/THRU, notes/clock sync, SysEx bank transfer, USB audio and MIDI 2.0 are outside this
reservation. Later behavior and receiver requirements have a separate optional decision issue after
v1 qualification; implementation and release acceptance must follow that decision.


## Reproducible evidence and limits

Inspected fork **14fe64fd85b2ea644d2a51442739a7dbb7c0a676**, libDaisy
**08087203debc646d3710ec8caa35bac6cf20ab5e** (pins unchanged):

| Trace            | Source evidence                                                                                                                                                                                                                                                                                                                                                                                          |
| ---              | ---                                                                                                                                                                                                                                                                                                                                                                                                      |
| CDC update/sync  | `t3k_pedal.cpp` lines 163–174 recognizes D/B, 932–934 starts CDC and callback, 1066–1086 dispatches commands; `app/src/lib/serial.ts` lines 17–25 and 95–102 sends D/B.                                                                                                                                                                                                                                  |
| USB device class | `libDaisy/src/hid/usb_midi.cpp` lines 116–126 sets `usbd_mode`; `hid/usb.cpp` lines 27–104 defines the global and device handles; `libDaisy/Middlewares/Patched/ST/STM32_USB_Device_Library/Class/CDC/Src/usbd_cdc.c` lines 839–907 selects descriptors.                                                                                                                                                 |
| Host             | `hid/usb_midi.cpp` lines 109–112 registers the host callback; `hid/usb_host.cpp` lines 81–120 initializes/services HS host; `usbh/usbh_conf.c` lines 83–93 maps pins and 468–490 contains VBUS TODO hooks.                                                                                                                                                                                               |
| UART and queue   | `hid/midi.cpp` lines 10–16 selects USART1/PB7/PB6; `hid/midi.h` lines 63–85 configures 31,250/8N1/TX_RX; `per/uart.h` and `per/uart.cpp` support RX mode, but pin initialization and teardown still need an RX-only lifecycle review. `MidiHandler` has a 256-event queue and ignores PushBack failure; `util/fifo.h` returns false on full. No coalescing/overflow contract is supplied by that helper. |

Paths in the last three rows are relative to `libDaisy/src/` unless a longer path is given.
Recheck with `git -C libDaisy rev-parse HEAD`, `nl -ba` on the named files, and
`rg -n 'usbd_mode|Mode::TX_RX|31250|PushBack' libDaisy/src/hid libDaisy/src/util/fifo.h`.

Checks for #52 are static trace, pin/envelope/source reconciliation, documentation links and native
issue/dependency consistency. No firmware/USB class was changed, no MIDI parser was enabled, and
no on-device enumeration, updater coexistence, receiver electrical, timing or 3D fit test passed.
Those results are not prerequisites for choosing a reservation; they are explicit downstream work.
