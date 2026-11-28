# Proposed Seed3 resource allocation

- Status: Proposed; not a firmware/netlist implementation or a frozen hardware design
- Owning issue: [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)
- Date: 2026-11-28
- Prepared for: Tahoma
- Preserves: [ADR 0001](0001-stereo-ux-contract.md), [0002](0002-electrical-interface-contract.md), [0003](0003-front-usb-updates-and-service-recovery.md), [0004](0004-midi-expansion-reservation.md), [0006](0006-defer-sd-expansion.md), [0007](0007-encoder-option-and-spi-pin-preference.md)

## Goals and pedal overlap

Fit the shared-control mono/stereo front-end profiles and accepted internal MIDI RX provision on the standard Seed3 header. One firmware image selects the mono left path or
stereo left/right paths from an analog front-end ID; the seven shared controls remain unchanged. Runtime
DSP viability and supported processing profiles still require separate measurements. Preserve the
pedal's core assignments where useful:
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
| **Seven hardware-normalled replacement paths** | One conditioned, protected source per control ADC; A0–A6, plus the front-end ID on A7, no scanning mux/external ADC. Pot source and CV must have equivalent full-range transfers. A patched cable physically replaces its pot, including a real 0 V command; unplug immediately reconnects the current pot. Firmware smooths the resulting parameter. Preferred for the accepted replacement-only UX. |
| Fourteen independently sampled pot/CV sources | Exceeds twelve exposed direct ADC pads. Two shared-address analog muxes could use two ADCs plus three select GPIOs, or an external ADC could supply channels. Adds circuit, acquisition-settling/crosstalk, scan and ownership work without an accepted need to combine pot and CV. Not selected by this proposal. |
| Two normalled bypass command paths | Each toggle supplies the gate jack's unpatched source, then one protected/qualified effective command reaches its fast GPIO. Debounce the manual toggle before source selection in hardware or local logic, independently of any MCU source-presence detection. Never debounce the combined external gate as a mechanical switch. |

The jack's normal contact performs pot/CV selection; the MCU reads only the resulting command and
needs no source-presence flag for the accepted replacement-only behavior. Pot and CV sources are
not intrinsically incompatible: the analog design must match their voltage transfer and source
impedance. An electronic analog switch could instead select already-conditioned sources, but
neither form of selection requires a dedicated MCU presence input.

#15 must prove a source-matched normaling cell. A bare 0–3.3 V pot into the bipolar reference CV
conditioner neither spans the desired range nor provides a free low-impedance source. For example,
an unbuffered 10 kohm wiper can add up to 2.5 kohm to a 100 kohm input, around 2.44% ratio error.
Buffering/level shifting or an explicitly reviewed equivalent must meet the existing voltage,
accuracy and response contracts. Exact pot resistance, reference rails, conditioner polarity and
parts remain #15/#14 choices. No extra ADC or scan mux may appear silently in implementation.

## Reservations and limits

- **27 GPIO pads held: 14 required and 13 reserved; four functionally spare.** A0–A7 are active ADC
  inputs; A8/A9/A11 are digital, while **A10/D25 remains spare and ADC-capable**. ADR 0007 reserves
  encoder-option A/B/push on D3/D4/D5; the four spare pads are D1/D2/D6/D25, exposed through generic
  internal front-PCB contacts/routes with DGND. Their preferred SPI3 roles do not reserve a peripheral.
  BOOT/RESET are not header GPIO; encoder/part/behavior selection remains with #7/#20.
- Require **FRONTEND_ID_ADC on A7/D22/PA5/header contact 29**, ADC-array index **7**. A ratiometric
  resistor divider uses the fixed sixteen-code map in the
  [front-end identification contract](../frontend-identification.md): code 0 is `dev_v1` for the
  initial development board (channel count/capabilities not yet specified), code 1 is `mono_v1`
  without sensing, code 2 is `stereo_v1` without sensing, and codes 3–F are reserved. The user-directed
  initial planning correction shifted the module assignments before ID firmware implementation;
  all voltage windows remain unchanged. The contract defines
  every center, valid window and invalid guard band now; assigned codes must never be reassigned.
  Accept only a stable known code before audio startup and latch the profile for that boot. Do not
  hot-swap front ends. Invalid rail/guard readings are not a guaranteed diagnosis of an open or
  short circuit and must not start an assumed mono profile. Future assignments require explicit
  profile/capability qualification and firmware support; code assignment does not freeze panel width.
  #20/#34/#24/#14 must implement the fixed windows and review exact resistors, total tolerances,
  source impedance, acquisition behavior and connector details. The numbers are design targets,
  not measured results; the divider and decoder are not implemented.
- Reserve I2C1 SCL/SDA on **D11/PB8 and D12/PB9**, with a 3.3 V display-driver bus envelope. #8/#19
  choose digits, driver, address/current/reset behavior. The initial envelope uses two wires and
  no extra interrupt, chip-select or reset GPIO. A SPI/parallel/direct-scan alternative needs an
  explicit allocation revision; it must explicitly reconcile any new use with the current resource map.
- [ADR 0006](0006-defer-sd-expansion.md) defers SD beyond v1 and releases **D1–D6** plus **D25/PA0**,
  including all SD inter-board contacts/routes. Omit the socket/pads, panel opening, card keepouts,
  media supply allowance and driver/filesystem/backend. Later #22/#33 follow #40 and may require
  processor-board/connector revisions; no stock SD clock, power budget or upgrade compatibility is promised.
- Preserve the accepted **USART1 RX/PB7/D14** provision. D13/PB6 is reserved for noise-gate CV
  presence, not UART TX.
  UART RX's default TX_RX initializer must not claim that GPIO later.
- Reserve seven CV presence pads: **INPUT D0, OUTPUT D7, BASS D8, MID D9, TREBLE D10,
  noise-gate threshold D13 and PRESET D26**. Reserve **D29/PB14 and D30/PB15** for left/right
  bypass-gate presence. Hold all nine Seed GPIOs, inter-PCB connector contacts and processor-board
  routes for future front ends; v1 source replacement does not use or require these flags.
- Keep onboard USB FS on its own PA11/PA12 path. Header D29/PB14 and D30/PB15 have secondary USB
  capability but are reserved for presence; no additional USB port or peripheral is reserved.
- FX uses the existing **PROCESS_LED_L/R** electrical names, with **FX L/R** front-panel legends.
  LED resistors/driver polarity/current remain #18/#14; GPIO assignment is not a current-drive rating.

## Encoder option and SPI-capable internal spares

[ADR 0007](0007-encoder-option-and-spi-pin-preference.md) records the conditional encoder A/B/push
reservation and internal exposure of the remaining four spares. Prefer SPI3 SCLK D2/PC10, MISO
D1/PC11, MOSI D6/PC12 and software CS D25/PA0; hardware NSS PA4/D23 remains bypass. #20/#34 must
include four dedicated signal contacts/routes and nearby DGND in the internal inter-board design.
Optional local test pads or a 4-signal/2-ground/no-power DNP header are space-permitting, not a
selected part or mandatory additional header zone. No SPI device, driver, peripheral or power
budget is selected; raw GPIO roles remain unassigned on the four exposure nets.

The current pot/CV contract, eight ADC paths, fixed ID bands and D26 sensing status are unchanged.
A later encoder decision must establish its CV ownership/detection/startup behavior. Native SDMMC
is not retained alongside D4/D5 encoder inputs; later SD could use SPI with a new backend. Neither
pin-count feasibility nor DMA2-stream availability proves bus speed, software lifecycle or physical fit.

## Future MIDI and source-presence provision

The user retained these nine presence resources so a future front-board revision can add source
sensing for MIDI/CV ownership or indication without replacing the processor board merely to gain
GPIOs or inter-PCB connections. The reservation is a v1 processor-board routing/contact requirement,
not a commitment to ship MIDI, sensing circuits or a particular future front-board revision.
Hardware-normalled pot/CV and toggle/gate selection remains independent of source knowledge.

The proposed inter-board sense contract is **active HIGH, digital 3.3 V logic, with a core-side
default LOW**. #20/#34 own exact bias resistors, connector contacts and routing. Bias unpopulated
inputs inactive and ignore all presence flags in v1 firmware. Future sensing circuitry and its
front-board population remain #56 work: a TS normal contact is not automatically an independent
insertion detector, and a valid patched 0 V must be detected rather than inferred from signal level.

#56 must also define capability enablement from the known, qualified front-end profile table,
distinguishing front ends with validated sensing from legacy/v1 front ends without it. An ID code
alone does not validate a capability, and default LOW on a legacy board cannot be interpreted as
proof of an unpatched jack. Future MIDI operation must remain disabled until its separate transport
and ownership contracts are accepted and validated.

## Acquisition, bandwidth and execution budget

These are design/R&D allocations and ideal calculations, not measured timing results.

| Resource | Initial budget and qualification |
| --- | --- |
| ADC1 | Eight 16-bit channels: seven controls plus front-end ID, continuous circular DMA, no scan mux. Target freshest-value age <=1 ms; control service/publication at 1 kHz with <=1 ms service delay. #15/#24 must meet the complete 10/20 ms response bounds, including analog/filter effects, not add independent 95%-settling numbers as if they prove the cascade. |
| Nominal ADC timing | If the pinned 16 MHz HSE/PLL3 configuration takes effect, ADC clock = 16 MHz / 6 × 295 / 32 / 2 = 12.2917 MHz. With 16-bit conversion cost 8.5 cycles, scan time = 8 × (sample cycles + 8.5) × oversampling / ADC clock. 8.5/×32: 0.354 ms; 32.5/×32: 0.854 ms; 64.5/×32: 1.520 ms; 64.5/×16: 0.760 ms. The last-but-one misses the age target. Choose sample time/oversampling only after source-impedance, noise and actual-clock checks; 16 output bits do not prove 16-bit effective accuracy. |
| Gate capture | Left PA4/EXTI4 and right PA1/EXTI1 are distinct fast routes. Reserve both transitions with bounded timestamp/state capture, outside blocking control/storage/display work. PB4's reserved presence input is polled if later enabled; it must not claim the already-used EXTI4 line. Pinned GPIO provides no interrupt API, so #29 must implement and test the HAL/EXTI or equivalent capture path explicitly. |
| I2C display | Initial 400 kHz envelope, ordinary transactions <=0.5 ms and <=10% average bus occupancy. A 16-byte write plus address/register is 162 clocks, about 405 us; at 100 updates/s that is 4.05%. Chunking, bounded errors/timeouts and actual bus edges/capacitance are #19/#30 work. A DMA-named API may still block on busy state/queue. |
| Preset / USB | Outside the callback and fast route-command path. USB/flash maintenance is not bounded live preset service. V1 initializes no SD driver and reserves no SD bus. Future card work must preserve the same bypass/loader contracts. |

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
| ADC1 | DMA1 stream 2, DMA priority LOW; eight halfword scan results are 16 bytes. |
| Future USART1 RX | DMA1 stream 5, DMA priority VERY_HIGH in pinned driver; reserved/deferred. No TX/DMA2-stream-4 allocation. |
| Display I2C1 | DMA1 stream 6, DMA priority LOW, shared by pinned I2C1/2/3 transfer machinery. |
| Historical SDMMC1 reference | Internal SDMMC IDMA and SDMMC1 IRQ if a later revision adopts SD; neither is initialized/reserved in v1. |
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

The earlier #5 SD “exact board schematic” cross-check remains unavailable: this audit supplies the
Rev3 carrier schematic, not a bare-module schematic. With no SD data wires assigned in v1, ADR 0006
moves SD-specific source/routing acceptance to later #22 work; it is not a passing cross-check or
an assertion that missing sources were inspected. General resource/source review and physical
qualification remain open with their owners. The historical SD audit stays available for future work.

A later acceptance can freeze the allocation while explicitly deciding the adequate published
header evidence and keeping physical routing/timing qualification downstream. That is a recorded
scope/evidence decision, not permission to imply that the unavailable schematic was inspected.

## Reproduce and hand off

```sh
python3 tools/check_eurorack_resources.py --self-test
python3 tools/check_eurorack_resources.py --check
```

The checker validates the machine table against pinned aliases/ADC/I2C/UART sources (with SD retained as historical SDK evidence), original
pedal role/net/order, fixed power/audio contacts, unique pads/indexes and distinct EXTI lines. Its
negative cases check real allocation mistakes, not on-device timing or electrical behavior.
#8/#9/#14/#15/#18/#19/#20/#21/#22/#23/#24/#29/#30/#39/#55/#56 consume the proposal with its status
and limitations visible; no native dependency is removed merely because this document exists.
