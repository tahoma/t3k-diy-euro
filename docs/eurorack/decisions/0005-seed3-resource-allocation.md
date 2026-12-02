# Seed3 resource allocation

- Status: Frozen for v1 schematic and firmware design. Hardware verification pending in #80 and #81.
- Owning issue: [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)
- Date: 2026-11-28
- Prepared for: Tahoma
- Processor identity provision: [ADR 0009](0009-processor-id-on-spi-select.md) uses A10 at startup and preserves the eight continuous ADC channels and runtime D25 expansion.
- Preserves: [ADR 0001](0001-stereo-ux-contract.md), [0002](0002-electrical-interface-contract.md), [0003](0003-front-usb-updates-and-service-recovery.md), [0004](0004-midi-expansion-reservation.md), [0006](0006-defer-sd-expansion.md), [0007](0007-encoder-option-and-spi-pin-preference.md), [0008](0008-61-preset-push-encoder.md)

## Goals and pedal overlap

Fit the shared-control mono/stereo front-end profiles and accepted internal MIDI RX provision on the standard Seed3 header. One firmware image selects the mono left path or
stereo left/right paths from an analog front-end ID; the six shared parameter controls and shared PRESET encoder/CV selector follow ADR 0008. Runtime
DSP viability and supported processing profiles still require separate measurements. Preserve the
pedal's core assignments where useful:
all six pot ADC pins **and array order**, left bypass on former footswitch **D23**, and left FX on
former status LED **D28**. Right FX reuses retired preset LED4 **D27**. The four-position digital selector
is replaced by the required push encoder; its separate PRESET CV input is **A6/D21**, ADC-array index **6**, not A11 or an assumed
last ADC channel. The separate right audio circuits are new work: pedal contacts 17/19 were NC.

The complete before/after table is in [interfaces](../interfaces.md#seed3-resource-allocation),
backed by [resource-allocation.json](../resource-allocation.json). The
[source audit](../pinout-evidence.md) records the actual pedal header/native schematic and vendor
pin-mux reference. Pin-role reuse does not make the pedal's carrier electronics or firmware a safe
unchanged Eurorack implementation. In particular, D24 changes from LED output to right bypass input.

## Selected architecture

| Option                                                            | Resource and behavior consequences                                                                                                                                                                                                                                                                                                                                             |
| ---                                                               | ---                                                                                                                                                                                                                                                                                                                                                                            |
| **Six hardware-normalled parameter paths plus PRESET encoder/CV** | Parameters use A0–A5 with matched pot/CV travel and current-pot return. PRESET CV uses A6 independently of required encoder A/B/push D3/D4/D5, with required D26 presence for patched-0 V priority. A7 is ID. Eight ADC paths, no scan mux/external ADC; no ADC is freed by removing the PRESET pot.                                                                           |
| Thirteen independently sampled pot/CV sources plus front-end ID   | Fourteen channels exceed the twelve exposed direct ADC pads. Two shared-address analog muxes could use two ADCs plus three select GPIOs, or an external ADC could supply channels. Adds circuit, acquisition-settling/crosstalk, scan and ownership work without an accepted need to combine pot and CV. The selected hardware normaling keeps acquisition to eight ADC paths. |
| Two normalled bypass command paths                                | Each toggle supplies the gate jack's unpatched source, then one protected/qualified effective command reaches its fast GPIO. Debounce the manual toggle before source selection in hardware or local logic, independently of any MCU source-presence detection. Never debounce the combined external gate as a mechanical switch.                                              |

For the six parameter pairs, the jack's normal contact performs pot/CV selection; the MCU reads only the resulting command and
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

- **27 GPIO pads held: 18 required and 9 reserved; four functionally spare.** A0–A7 are active ADC
  inputs; A8/A9/A11 are digital, while **A10/D25 remains spare and ADC-capable**. ADR 0008 requires
  encoder A/B/push D3/D4/D5 and PRESET presence D26. The four spare pads D1/D2/D6/D25 retain generic
  internal front-PCB contacts/routes with DGND; their preferred SPI3 roles do not reserve a peripheral.
  BOOT/RESET are not header GPIO. The encoder is adopted; actual part/fit and behavior implementation/qualification
  still need #20/#7/#28 work.
- Require **FRONTEND_ID_ADC on A7/D22/PA5/header contact 29**, ADC-array index **7**. A ratiometric
  resistor divider uses the fixed sixteen-code map in the
  [front-end identification contract](../frontend-identification.md): code 0 is `dev_v1` for the
  initial development board (channel count/capabilities still open). Codes 1 and 2 are `mono_v1`
  and `stereo_v1`. Codes 3 and 4 are `mono_v2` and `stereo_v2` using the existing 2.7 kΩ and
  3.9 kΩ bands. Codes 5–F remain reserved. Both module revisions require PRESET sensing. Hardware
  validation and firmware support for the v2 identities remain open. The original planning correction
  shifted the v1 module assignments before ID firmware implementation. The later single-E24 design
  recentered the then-reserved windows before fabrication. The v2 assignments keep every resistor,
  acceptance window and invalid rail from that design. The contract defines every valid window and
  invalid guard band. Assigned codes must never be reassigned.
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
- Require **PRESET CV presence D26** for v1 encoder/CV ownership. Reserve parameter presence
  **INPUT D0, OUTPUT D7, BASS D8, MID D9, TREBLE D10, noise-gate threshold D13** and bypass presence
  **D29/PB14, D30/PB15** for future MIDI. Keep all nine contacts/routes (one required/eight reserved).
  Six parameter and two bypass hardware normals remain independent of these flags.
- Keep onboard USB FS on its own PA11/PA12 path. Header D29/PB14 and D30/PB15 have secondary USB
  capability but are reserved for presence; no additional USB port or peripheral is reserved.
- FX uses the existing **PROCESS_LED_L/R** electrical names, with **FX L/R** front-panel legends.
  LED resistors/driver polarity/current remain #18/#14; GPIO assignment is not a current-drive rating.

## Required encoder and SPI-capable internal spares

[ADR 0008](0008-61-preset-push-encoder.md) adopts the encoder A/B/push and 61 stable note-centered
preset slots over 0–5 V; it promotes the three encoder pads and PRESET presence to required.
[ADR 0007](0007-encoder-option-and-spi-pin-preference.md) retains the internal exposure of four spares. Prefer SPI3 SCLK D2/PC10, MISO
D1/PC11, MOSI D6/PC12 and software CS D25/PA0; hardware NSS PA4/D23 remains bypass. #20/#34 must
include four dedicated signal contacts/routes and nearby DGND in the internal inter-board design.
Optional local test pads or a 4-signal/2-ground/no-power DNP header are space-permitting, not a
selected part or mandatory additional header zone. No SPI device, driver, peripheral or power
budget is selected; raw GPIO roles remain unassigned on the four exposure nets.

The six parameter pot/CV paths, PRESET CV ADC and eight-channel scan/ID bands stay unchanged.
D26 is now required; its detector is not qualified yet. Patched CV has priority and ignores encoder
turns/pushes. Manual turn browses/short push loads; unpatched startup restores the last successful
manual slot (default 1 only without a valid saved identity); CV unplug retains committed active.
CV unplug seeds browsing from committed active, or remains dry with manual/1 candidate and waits
for a fresh push if none is active. Scroll one slot/detent, clamp/no acceleration; same-active push
confirms/remembers without reload. Each push acts at most once, with no extra long/double/hold-repeat
v1 action. #69/#70 still select/implement persistence; #71/#72 are post-v1 gesture investigations. Native SDMMC is not retained
alongside D4/D5 encoder inputs; later SD could use SPI with a new backend. Neither
pin-count feasibility nor DMA2-stream availability proves bus speed, software lifecycle or physical fit.

## PRESET detection and future MIDI source-presence provision

ADR 0008 requires a qualified PRESET insertion detector on D26 in the mono/stereo product front ends,
including patched 0 V. #15/#16 design and test the detector; #24 implements the qualified profile/
ownership interface, and #39 measures it on the carrier. This is v1 work, not blocked by later #56.
A core-default LOW alone does not establish that a jack is unpatched.

Retain the other eight GPIOs, contacts and routes for future MIDI sensing without populating or
using those detectors in v1. The shared internal sense interface is active-HIGH digital 3.3 V with
core-default LOW. #20/#34 review bias, contacts, routing/returns and safe powered/unpowered behavior.
Hardware-normalled parameter pot/CV and toggle/gate selection remains independent of those flags.

The fixed mono/stereo profile definitions now require PRESET-only detection before implementation,
without changing code identities/windows or claiming measurement. Dev v1 capabilities remain open.
#56 owns future MIDI enablement and additional qualified sensing capability; an assigned code alone
never validates a detector, and an unequipped LOW is unknown. Future MIDI remains disabled until
its separate receiver/ownership contracts and target validation are complete.


## Acquisition, bandwidth and execution budget

These are design/R&D allocations and ideal calculations, not measured timing results.

| Resource           | Initial budget and qualification                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ---                | ---                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ADC1               | Eight 16-bit channels: six parameters plus PRESET CV and front-end ID, continuous circular DMA, no scan mux. Target freshest-value age <=1 ms; control service/publication at 1 kHz with <=1 ms service delay. #15/#24 must meet the complete 10/20 ms response bounds, including analog/filter effects, not add independent 95%-settling numbers as if they prove the cascade.                                                                                                                    |
| Nominal ADC timing | If the pinned 16 MHz HSE/PLL3 configuration takes effect, ADC clock = 16 MHz / 6 × 295 / 32 / 2 = 12.2917 MHz. With 16-bit conversion cost 8.5 cycles, scan time = 8 × (sample cycles + 8.5) × oversampling / ADC clock. 8.5/×32: 0.354 ms; 32.5/×32: 0.854 ms; 64.5/×32: 1.520 ms; 64.5/×16: 0.760 ms. The last-but-one misses the age target. Choose sample time/oversampling only after source-impedance, noise and actual-clock checks; 16 output bits do not prove 16-bit effective accuracy. |
| Gate capture       | Left PA4/EXTI4 and right PA1/EXTI1 are distinct fast routes. Reserve both transitions with bounded timestamp/state capture, outside blocking control/storage/display work. PB4's reserved presence input is polled if later enabled; it must not claim the already-used EXTI4 line. Pinned GPIO provides no interrupt API, so #29 must implement and test the HAL/EXTI or equivalent capture path explicitly.                                                                                      |
| I2C display        | Initial 400 kHz envelope, ordinary transactions <=0.5 ms and <=10% average bus occupancy. A 16-byte write plus address/register is 162 clocks, about 405 us; at 100 updates/s that is 4.05%. Chunking, bounded errors/timeouts and actual bus edges/capacitance are #19/#30 work. A DMA-named API may still block on busy state/queue.                                                                                                                                                             |
| Preset / USB       | Outside the callback and fast route-command path. USB/flash maintenance is not bounded live preset service. V1 initializes no SD driver and reserves no SD bus. Future card work must preserve the same bypass/loader contracts.                                                                                                                                                                                                                                                                   |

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

| Owner                       | Pinned resource / limit                                                                                    |
| ---                         | ---                                                                                                        |
| SAI1 codec audio            | DMA1 streams 0 and 1, DMA priority HIGH; internal PE2/3/4/5/6 and codec-reset PB11, not exposed GPIO.      |
| ADC1                        | DMA1 stream 2, DMA priority LOW; eight halfword scan results are 16 bytes.                                 |
| Future USART1 RX            | DMA1 stream 5, DMA priority VERY_HIGH in pinned driver; reserved/deferred. No TX/DMA2-stream-4 allocation. |
| Display I2C1                | DMA1 stream 6, DMA priority LOW, shared by pinned I2C1/2/3 transfer machinery.                             |
| Historical SDMMC1 reference | Internal SDMMC IDMA and SDMMC1 IRQ if a later revision adopts SD; neither is initialized/reserved in v1.   |
| Onboard USB FS              | OTG FS IRQs; no exposed-pin claim.                                                                         |

There is no selected DMA-stream collision, but this is not a deadline proof. Pinned DMA, I2C,
SDMMC, UART and USB initialization uses interrupt priority zero in several places. #4/#23/#24/#27/#29
must establish bounded ISR work, preemption and callback/control measurements. Source review found
I2C DMA-start and SD disk-I/O wait loops: neither an API name nor an average bus occupancy makes
foreground work safely nonblocking. Do not use display/SD service as the only fast-gate dispatcher.

For power scale only, six hypothetical 10 kohm ±20% pots, three across ±5 V and three across
0–5 V, draw +5 V/4.5 mA and −5 V/3 mA nominal; minimum resistance gives +5.625/−3.75 mA.
Encoder pull-ups/push and PRESET detection add their own unqualified budget. This excludes
all references, buffers/conditioners, LED/display, SD and regulator losses, and is not a selected
pot/rail circuit. I2C pull-up low-state current is V/R per line. #14 must derive the actual whole
budget, including ADR 0004's separately accepted 3.3 V/10 mA expansion allowance.

## Evidence for the design freeze

The [source audit](../pinout-evidence.md) records the official Seed3 datasheet v2.1.0, pinout PDF and
CSV, pinned libDaisy v9.0.0 (`08087203`), and the native Eurorack Dev Kit Rev3 carrier project
(`b4479f99`). The current vendor downloads match the recorded asset hashes. All 31 published
GPIO contact/alias/MCU-pad entries and the eight active A-aliases agree with the checked map. The
Rev3 carrier netlist was re-exported and its 125 nets matched the earlier native export. The fixed
audio, power and ground contacts agree with the published diagram. The Seed3 codec uses internal
SAI1 and reset PB11 in the pinned BSP, leaving the selected I2C1 display pins available.

These sources are sufficient to freeze the standard Seed3 header mapping, active directions,
ADC scan order, peripheral ownership and reservations for v1 design. The map has 18 required,
nine reserved and four spare GPIOs, with no selected pad or DMA-stream conflict. This review
found the same published errata. Contact 40 is DGND. Contact 21 is analog 3.3 V and contact 38 is
digital 3.3 V. The page-33 per-DAT trace/via table remains ambiguous and belongs to the later
SD work in #22. The bare Seed3 schematic/layout remains unavailable. The public carrier files
verify external connectivity and the module's internal routing provenance remains open.

## Hardware verification and release gates

- [#80](https://github.com/tahoma/t3k-diy-euro/issues/80) verifies an actual received Seed3
  revision against the frozen header map. It covers orientation, fixed rails and audio channel
  order, eight ADC inputs, digital GPIO roles, I2C1 and USB on a reviewed bench fixture. Seed3
  modules are on backorder for a few weeks per the project owner. Schematic, placement and routing
  work may proceed. Fabrication-package approval in #37 waits for the received-module results
  and disposition of any mapping deviation.
- [#81](https://github.com/tahoma/t3k-diy-euro/issues/81) verifies the assembled carrier and the
  mono/stereo front ends against the #34 connector table. It covers wiring, defaults and
  power-state behavior, ADC acquisition/ID, encoder and patched-0 V sensing, bypass/FX,
  display I2C, and the reserved/spare routes. It measures ADC freshness, I2C behavior, bypass
  edge capture/latency and audio deadlines during concurrent load. #39 consumes this evidence
  alongside its calibration and fault checks.

A physical finding that contradicts the map triggers a coordinated review of the resource file,
schematic and firmware before the affected release gate. Numeric internal connector contacts,
parts, thresholds, display choice and measured acquisition and callback budgets stay with their
downstream owners.

## Reproduce and hand off

```sh
python3 tools/check_eurorack_resources.py --self-test
python3 tools/check_eurorack_resources.py --check
```

The checker validates the machine table against pinned aliases/ADC/I2C/UART sources (with SD retained as historical SDK evidence), original
pedal role/net/order, fixed power/audio contacts, unique pads/indexes and distinct EXTI lines. Its
negative cases check real allocation mistakes, not on-device timing or electrical behavior.
#8/#9/#14/#15/#18/#19/#20/#21/#22/#23/#24/#29/#30/#39/#55/#56 consume the frozen map and the applicable verification evidence.
