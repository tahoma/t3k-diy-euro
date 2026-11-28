# Proposed Seed3 resource allocation

- Status: Proposed; not a firmware/netlist implementation or a frozen hardware design
- Owning issue: [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)
- Date: 2026-11-28
- Prepared for: Tahoma
- Preserves: [ADR 0001](0001-stereo-ux-contract.md), [0002](0002-electrical-interface-contract.md), [0003](0003-front-usb-updates-and-service-recovery.md), [0004](0004-midi-expansion-reservation.md)

## Goals and pedal overlap

Fit the complete shared-control stereo interface, optional SD reservation and accepted internal
MIDI RX provision on the standard Seed3 header. Preserve the pedal's core assignments where useful:
all six pot ADC pins **and array order**, left bypass on former footswitch **D23**, and left FX on
former status LED **D28**. Right FX reuses retired preset LED4 **D27**. The digital preset selector
is retired; the new analog preset input is **A6/D21**, ADC-array index **6**, not A11 or an assumed
last ADC channel. The separate right audio circuits are new work: pedal contacts 17/19 were NC.

The complete before/after table is in [interfaces](../interfaces.md#proposed-seed3-resource-allocation),
backed by [resource-allocation.json](../resource-allocation.json). The
[source audit](../pinout-evidence.md) records the actual pedal header/native schematic and vendor
pin-mux reference. Pin-role reuse does not make the pedal's carrier electronics or firmware a safe
unchanged Eurorack implementation. In particular, D24 changes from LED output to right bypass input.

## Proposed architecture

| Option | Resource and behavior consequences |
| --- | --- |
| **Seven hardware-normalled replacement paths** | One conditioned, protected source per ADC; A0–A6, no scanning mux/external ADC. Pot source and CV must have equivalent full-range transfers. A patched cable physically replaces its pot, including a real 0 V command; unplug immediately reconnects the current pot. Firmware smooths the resulting parameter. Preferred for the accepted replacement-only UX. |
| Fourteen independently sampled pot/CV sources | Exceeds twelve exposed direct ADC pads. Two shared-address analog muxes could use two ADCs plus three select GPIOs, or an external ADC could supply channels. Adds circuit, acquisition-settling/crosstalk, scan and ownership work without an accepted need to combine pot and CV. Not selected by this proposal. |
| Two normalled bypass command paths | Each toggle supplies the gate jack's unpatched source, then one protected/qualified effective command reaches its fast GPIO. Manual-toggle debounce must occur before normaling in hardware, or use a separately qualified presence signal to select a software-only manual debounce path. Never debounce the combined external gate as a mechanical switch. |

#15 must prove a source-matched normaling cell. A bare 0–3.3 V pot into the bipolar reference CV
conditioner neither spans the desired range nor provides a free low-impedance source. For example,
an unbuffered 10 kohm wiper can add up to 2.5 kohm to a 100 kohm input, around 2.44% ratio error.
Buffering/level shifting or an explicitly reviewed equivalent must meet the existing voltage,
accuracy and response contracts. Exact pot resistance, reference rails, conditioner polarity and
parts remain #15/#14 choices. No extra ADC or scan mux may appear silently in implementation.

## Reservations and limits

- **30 of 31 GPIO pads assigned/reserved, D26/PD11 spare.** Five unused ADC capabilities are on
  pads assigned as digital I/O; there are no five spare analog input pads. The remaining spare
  is not ADC-capable. BOOT/RESET are not header GPIO and no optional front push switch is selected.
- Reserve I2C1 SCL/SDA on **D11/PB8 and D12/PB9**, with a 3.3 V display-driver bus envelope. #8/#19
  choose digits, driver, address/current/reset behavior. The initial envelope uses two wires and
  no extra interrupt, chip-select or reset GPIO. A SPI/parallel/direct-scan alternative needs an
  explicit allocation revision; it cannot appropriate the presence, MIDI or SD pins silently.
- Hold **D1–D6** for optional four-bit SDMMC1 and **D25/PA0** for card detection. Reservation does
  not select SD for v1 or prove a socket/clock. #9 can include/reserve/defer it; release pins only
  through an explicit recorded allocation change. #22 must qualify card power, wiring and timing;
  do not inherit the pinned helper's 50 MHz default as a qualified bus rate.
- Preserve the accepted **USART1 RX/PB7/D14** provision. D13/PB6 is a proposed noise-gate CV presence
  input, not UART TX. UART RX's default TX_RX initializer must not claim that GPIO later.
- Reserve **seven CV presence inputs and two bypass-gate presence inputs**, separately from each
  effective analog/digital signal. Their circuits/population are not established by the pin table.
  A TS normal contact is not automatically an independent insertion detector. #15/#18 must prove
  detection of a patched 0 V cable, or mark the capability unavailable and bias/ignore unpopulated
  inputs. V1 hardware source replacement must work independently of these optional flags. Future
  MIDI priority/indication cannot be promised until actual presence sensing is populated/qualified;
  a later carrier change may be necessary. #56 must account for that limit.
- Keep onboard USB FS on its own PA11/PA12 path. Header D29/PB14 and D30/PB15 are proposed gate
  presence inputs; initializing the external/second USB peripheral would conflict with them.
- FX uses the existing **PROCESS_LED_L/R** electrical names, with **FX L/R** front-panel legends.
  LED resistors/driver polarity/current remain #18/#14; GPIO assignment is not a current-drive rating.

## Acquisition, bandwidth and execution budget

These are design/R&D allocations and ideal calculations, not measured timing results.

| Resource | Initial budget and qualification |
| --- | --- |
| ADC1 | Seven 16-bit channels, continuous circular DMA, no scan mux. Target freshest-value age <=1 ms; control service/publication at 1 kHz with <=1 ms service delay. #15/#24 must meet the complete 10/20 ms response bounds, including analog/filter effects, not add independent 95%-settling numbers as if they prove the cascade. |
| Nominal ADC timing | If the pinned 16 MHz HSE/PLL3 configuration takes effect, ADC clock = 16 MHz / 6 × 295 / 32 / 2 = 12.2917 MHz. With 16-bit conversion cost 8.5 cycles, scan time = 7 × (sample cycles + 8.5) × oversampling / ADC clock. 8.5/×32: 0.310 ms; 32.5/×32: 0.747 ms; 64.5/×32: 1.330 ms; 64.5/×16: 0.665 ms. The last-but-one misses the age target. Choose sample time/oversampling only after source-impedance, noise and actual-clock checks; 16 output bits do not prove 16-bit effective accuracy. |
| Gate capture | Left PA4/EXTI4 and right PA1/EXTI1 are distinct fast routes. Reserve both transitions with bounded timestamp/state capture, outside blocking control/storage/display work. PB4's presence input is polled; it must not claim the already-used EXTI4 line. Pinned GPIO provides no interrupt API, so #29 must implement and test the HAL/EXTI or equivalent capture path explicitly. |
| I2C display | Initial 400 kHz envelope, ordinary transactions <=0.5 ms and <=10% average bus occupancy. A 16-byte write plus address/register is 162 clocks, about 405 us; at 100 updates/s that is 4.05%. Chunking, bounded errors/timeouts and actual bus edges/capacitance are #19/#30 work. A DMA-named API may still block on busy state/queue. |
| SD / preset / USB | Outside the callback and fast route-command path. SD waits and USB/flash maintenance cannot be treated as bounded live preset service. Reserve the bus without claiming supported SD speed or relaxing current bypass/loader contracts. |

The timing sources are pinned [ADC configuration](../../../libDaisy/src/per/adc.cpp),
[ADC API defaults](../../../libDaisy/src/per/adc.h),
[system clock setup](../../../libDaisy/src/sys/system.cpp), and
[ST AN5354](https://www.st.com/resource/en/application_note/an5354-getting-started-with-16bit-adc-on-stm32h7-mcus-stmicroelectronics.pdf)
for the converter/acquisition model.

The pinned ADC default is 8.5-cycle sampling with ×32 oversampling. Its mux path changes address
and immediately restarts DMA; the comment about a trash buffer does not implement a settling dwell
or explicit discarded conversion. A later mux design needs an explicit new acquisition contract.
The nominal clock calculation is conditional: legacy bootloader paths may skip clock setup.

### DMA and interrupt accounting

| Owner | Pinned resource / limit |
| --- | --- |
| SAI1 codec audio | DMA1 streams 0 and 1, DMA priority HIGH; internal PE2/3/4/5/6 and codec-reset PB11, not exposed GPIO. |
| ADC1 | DMA1 stream 2, DMA priority LOW; seven halfword scan results are 14 bytes. |
| Future USART1 RX | DMA1 stream 5, DMA priority VERY_HIGH in pinned driver; reserved/deferred. No TX/DMA2-stream-4 allocation. |
| Display I2C1 | DMA1 stream 6, DMA priority LOW, shared by pinned I2C1/2/3 transfer machinery. |
| SDMMC1 | Internal SDMMC IDMA and SDMMC1 IRQ, not an extra DMA1/2 stream. |
| Onboard USB FS | OTG FS IRQs; no exposed-pin claim. |

There is no selected DMA-stream collision, but this is not a deadline proof. Pinned DMA, I2C,
SDMMC, UART and USB initialization uses interrupt priority zero in several places. #4/#23/#24/#27/#29
must establish bounded ISR work, preemption and callback/control measurements. Source review found
I2C DMA-start and SD disk-I/O wait loops: neither an API name nor an average bus occupancy makes
foreground work safely nonblocking. Do not use display/SD service as the only fast-gate dispatcher.

For power scale only, seven hypothetical 10 kohm ±20% pots, three across ±5 V and four across
0–5 V, draw +5 V/5 mA and −5 V/3 mA nominal; minimum resistance gives +6.25/−3.75 mA. This excludes
all references, buffers/conditioners, LED/display, SD and regulator losses, and is not a selected
pot/rail circuit. I2C pull-up low-state current is V/R per line. #14 must derive the actual whole
budget, including ADR 0004's separately accepted 3.3 V/10 mA expansion allowance.

## Source verification and remaining acceptance

The [pinout audit](../pinout-evidence.md) resolves the published SD header ordering and documents
three source errors, including reversed per-DAT routing rows and an analog/digital 3.3 V label.
Published module pinout, pinned library and native Dev Kit carrier connectivity agree on the
header contract. The **bare Seed3 module schematic/layout was not available**, and its exact
internal trace/via associations were not verified. The carrier uses a generic legacy-named Seed
symbol; it is not the missing module-native source. No owned board was examined.

#5 asks for an “exact board schematic” cross-check. This audit supplies the exact Rev3 carrier
schematic, not a bare-module schematic. Keep that checklist item open for review of the evidence
basis; do not imply that a missing module source or a particular owned Seed3 revision was inspected.
The checked proposal can be reviewed and committed separately from that remaining acceptance. #22/#39 also retain the SD wiring/timing
and physical qualification work; none of those pending measurements is a passing result.

A later acceptance can freeze the allocation while explicitly deciding the adequate published
header evidence and keeping physical routing/timing qualification downstream. That is a recorded
scope/evidence decision, not permission to imply that the unavailable schematic was inspected.

## Reproduce and hand off

```sh
python3 tools/check_eurorack_resources.py --self-test
python3 tools/check_eurorack_resources.py --check
```

The checker validates the machine table against pinned aliases/ADC/I2C/SD/UART sources, original
pedal role/net/order, fixed power/audio contacts, unique pads/indexes and distinct EXTI lines. Its
negative cases check real allocation mistakes, not on-device timing or electrical behavior.
#8/#9/#14/#15/#18/#19/#20/#21/#22/#23/#24/#29/#30/#39/#55/#56 consume the proposal with its status
and limitations visible; no native dependency is removed merely because this document exists.
