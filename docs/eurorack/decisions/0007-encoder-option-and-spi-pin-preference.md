# Reserve encoder-option pins and prefer SPI for future expansion

- Status: Accepted SPI preference/internal exposure; conditional selector reservation superseded by [ADR 0008](0008-61-preset-push-encoder.md)
- Current selector: ADR 0008 requires D3/D4/D5 and D26, selects 61 slots and a push encoder. The original conditional selector discussion below is historical; SPI exposure remains in force.
- Processor identity: [ADR 0009](0009-processor-id-on-spi-select.md) adds a startup-only A10 provision on the runtime D25 CS path.
- Owning issue: [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)
- Date: 2026-11-28
- Decision owner: Tahoma
- Related records: [0001](0001-stereo-ux-contract.md), [0005](0005-seed3-resource-allocation.md), [0006](0006-defer-sd-expansion.md)

## Problem and constraints

After SD was deferred and its seven GPIOs released, the user asked for a pin arrangement that
would leave useful later expansion options while accommodating an encoder with a push switch.
The user considers a general SPI peripheral more likely than an SD card, because practical preset
selection is likely to limit library size before storage becomes the main constraint.

The pin choice must preserve the existing control ADCs, front-end ID, audio/bypass paths, display
bus and accepted MIDI/source-presence provision. An encoder needs two phase inputs plus one for
an optional push; PRESET CV still needs its ADC. The pot-versus-encoder decision and complete
encoder UX remain with #7. This record reserves pins for that option without replacing the
accepted pot/CV behavior or adding firmware initialization.

## Decision and pin plan

**Reserve D3/D4/D5 for the encoder option.** These three digital inputs are held for the option;
their reservation does not select an encoder part, require its population or adopt new preset UX.
The full allocation remains the proposed map under #5 rather than an implemented or frozen netlist.

| Encoder-option signal | Logical Daisy GPIO | MCU pad | Physical Seed header | Allocation             |
| ---                   | ---                | ---     | ---                  | ---                    |
| `PRESET_ENCODER_A`    | D3                 | PC9     | 4                    | Reserved digital input |
| `PRESET_ENCODER_B`    | D4                 | PC8     | 5                    | Reserved digital input |
| `PRESET_ENCODER_PUSH` | D5                 | PD2     | 6                    | Reserved digital input |

The remaining four pads stay **functionally spare**, with generic internal exposure nets and the
following preferred future roles. SPI is an alternate-function possibility rather than a selected
peripheral; exposing a GPIO does not claim its SPI function.

| Preferred future SPI3 role      | Internal exposure net | Logical Daisy GPIO | MCU pad | Physical Seed header | Current functional allocation |
| ---                             | ---                   | ---                | ---     | ---                  | ---                           |
| Clock / SCLK                    | `EXP_GPIO_D2`         | D2                 | PC10    | 3                    | Spare                         |
| Controller input / MISO         | `EXP_GPIO_D1`         | D1                 | PC11    | 2                    | Spare                         |
| Controller output / MOSI        | `EXP_GPIO_D6`         | D6                 | PC12    | 7                    | Spare                         |
| Software-controlled chip select | `EXP_GPIO_D25`        | D25                | PA0     | 32                   | Spare; also ADC-capable A10   |

The original budget was **14 required + 13 reserved = 27 held GPIOs, with four spare**. ADR 0008 promotes the three encoder inputs and PRESET presence, yielding **18 required + 9 reserved**, still 27 held and four spare. A10/D25
remains the sole spare ADC-capable pad. Eight active ADC scan channels, all control indices and
the Dev/mono/stereo ID voltage bands stay unchanged. The nine future source-presence GPIOs and
USART1 RX provision also stay unchanged; D26 remains a future PRESET-presence input.

### Internal inter-board exposure

**Carry all four `EXP_GPIO_*` nets through dedicated contacts and processor-board routes on the
internal processor-to-front-PCB connection, with nearby DGND return.** This exposure is required in
the first board design. #20/#34 select the connector, numeric contacts, return-contact arrangement,
orientation and routing details. It is an internal board interface, without a user-accessible
front-panel connector or new panel opening.

The interface is **3.3 V logic**, with power-off mating only. It does not support rack voltages,
5 V signaling, hot plugging or an independently powered add-on without a new interface review.
No SPI peripheral, target device, power allowance, mux or firmware initialization is reserved.
The future interface owner must review pin states, powered/unpowered injection and leakage,
contention, loading and return paths before attaching or enabling an add-on. A10/D25 retains its
ADC capability, but use as an analog input would require a corresponding interface/loading review.

Optional local R&D access may use test pads or a **2 x 3 default-DNP header** carrying the four
signals and two DGND contacts, **with no power pin**. This is a candidate only: #20 must establish
fit/access, and #34 must review footprint, routing and any trace stubs. No header part, pitch,
reference designator, numeric pinout or mandatory extra keepout is selected. Future peripheral
power needs a separate qualified budget and connection; the optional header supplies none.

The generic inter-board exposure
leaves the GPIO functions spare and does not restore an SD socket, card interface or SD-specific
routing reservation. A different justified future GPIO use may reconsider the SPI preference
through an explicit resource-map/interface review. One basic SPI device fits the four-signal
budget; additional chip selects, reset, interrupt or power-enable lines may need more GPIOs.
Header/connector stubs and loads must be included in a future clock/edge-rate review; no high-speed
SPI or arbitrary peripheral compatibility is established by routing these nets.

## Alternatives and tradeoffs

| Arrangement                                                               | Consequence                                                                                                                                                                                        |
| ---                                                                       | ---                                                                                                                                                                                                |
| Encoder on D1/D2/D3, native 1-bit SDMMC on D4/D5/D6                       | Preserves the existing Daisy SDMMC path and optional D25 card detection, but consumes SPI3's available clock and MISO pads.                                                                        |
| **Encoder on D3/D4/D5, preferred SPI3 on D2/D1/D6 plus software CS D25**  | **Selected pin preference.** Leaves ordinary separate-MOSI/MISO SPI possible while preserving current assigned functions. Native SDMMC is not retained alongside that encoder placement.           |
| Native SDMMC plus one-wire half-duplex SPI alternatives                   | Could fit with another encoder arrangement, but restricts future peripherals to a narrower three-wire/half-duplex interface. It is not ordinary full-duplex SPI or SD-over-SPI.                    |
| Preserve native SDMMC and ordinary SPI as alternatives, plus encoder push | Needs at least eight free pads: three encoder inputs plus the five-pad bus union D1/D2/D4/D5/D6, even before card detection. The current seven-pad pool cannot do this without another compromise. |

An SD card could later use SPI mode on the preferred SPI bus, but the current native SDMMC/FatFS
path is not an SD-over-SPI backend. That would require separate driver/storage, electrical and
loading qualification. [ADR 0006](0006-defer-sd-expansion.md) remains in force: no v1 SD socket,
panel opening, routing, media-power allowance or backend is restored, and a later version may
need processor-board or connector revisions.

## Evidence and limits

Static inspection uses pinned libDaisy `08087203debc646d3710ec8caa35bac6cf20ab5e`:

- [SPI alternate-function tables](../../../libDaisy/src/per/spi.cpp) identify PC10/PC11/PC12 as
  SPI3 SCLK/MISO/MOSI. SPI3 hardware NSS is PA4/D23, already held for left bypass; a future SPI
  device must use software NSS and its own GPIO chip select instead of claiming that bypass pad.
- [SPI GPIO initialization and teardown](../../../libDaisy/src/per/spi.cpp) need lifecycle review.
  Teardown currently deinitializes all configured signal pins regardless of direction/software
  NSS; unused/sentinel or unowned pins must not be reset as a side effect.
- [SD teardown](../../../libDaisy/src/per/sdmmc.cpp) currently clears PC8 through PC12 even in
  1-bit operation. A later reuse must correct ownership before it can reset encoder or other pins.
- SPI DMA uses DMA2 streams 2/3, with no immediate stream collision against the current DMA1
  audio/control/UART/I2C ledger. Shared SPI arbitration, interrupt priorities and bounded service
  still require measurement before a future peripheral is adopted.

The encoder option can use the pinned GPIO-sampled helper; this plan does not promise hardware
timer encoder mode or measured fast-turn capture. No candidate encoder, board stack, trace timing,
SPI speed, power budget, ISR deadline or physical fit has been qualified by this pin preference.
The required inter-board routes and optional R&D taps still need their full loading/stub and
powered/unpowered review; the exposure requirement does not imply those checks have passed.

## Selector and implementation handoff

- #7 must explicitly adopt or decline the encoder and settle its startup, manual-state persistence,
  browse/confirm, CV priority and unplug-return behavior. The discussed turn-to-browse/press-to-load
  behavior remains a proposal, not a replacement for ADR 0001 in this pin-planning decision.
- If the encoder is adopted, #15/#24/#28 must qualify PRESET cable detection including a patched
  0 V command. Existing D26 reservation alone does not supply detection hardware. PRESET CV keeps
  A6/D21 at ADC index 6; six parameter pot/CV paths remain unchanged.
- #20 checks the actual encoder body, pads/tabs, mounting hardware, knob/push access, depth and
  board support in the 6 HP mono and 8 HP stereo concepts. It also validates the mandatory four-signal
  inter-board exposure and nearby DGND return, plus any optional R&D test pads/header. Reserving
  pins or contacts does not prove assembly fit.
- #34 assigns actual inter-board contacts and routes `EXP_GPIO_D1/D2/D6/D25` with the reviewed
  digital return and powered/unpowered behavior. An optional local header remains default-DNP,
  without power or a preselected part/pinout. Do not add a front-panel user port under this record.
- #5 updates the proposed machine map and checker; #24/#28 implement only the eventually accepted
  adapter/selector contract. The four exposed GPIOs remain functionally spare, with no SPI driver
  initialized and no SD-specific hardware or backend restored.

Reconsider the conditional encoder reservation if #7 retains the pot. Reconsider the SPI preference
only through an explicit resource review when a concrete peripheral's requirements are known.
