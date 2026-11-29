# Reserve an internal UART input for future MIDI

- Status: Accepted reservation; MIDI operation is deferred
- Owning issue: [#52](https://github.com/tahoma/t3k-diy-euro/issues/52)
- Date: 2026-11-28
- Decision owner: Tahoma
- Related records: [0001](0001-stereo-ux-contract.md), [0002](0002-electrical-interface-contract.md), [0003](0003-front-usb-updates-and-service-recovery.md)

## Problem and constraints

MIDI could provide exact preset addressing, sequencer/DAW parameter automation and independent
channel bypass commands. It also consumes scarce panel/resource space or requires USB-stack
changes, and introduces another control owner. The user selected **future expansion only; MIDI
need not ship in v1**, then explicitly selected **an internal UART expansion reservation** rather
than deferral with no hardware reservation.

At the original UART decision, the accepted stereo/CV interface remained in force and the mono
sketches were comparisons. Subsequent common-firmware/front-end provisions are recorded in ADR 0005. Normal front-USB updates remain on the existing
T3K/Daisy path in ADR 0003.

## Decision and rationale

Reserve an **input-only internal logic connection** on the first carrier PCB. Defer the external
MIDI receiver and all MIDI control firmware. This provides a defined expansion route without a
front TRS jack, second USB connector, MIDI OUT, or a promise that MIDI is already supported.

| Reservation           | Contract for downstream owners                                                                                                                                                                                                                                                                                                                                                                    |
| ---                   | ---                                                                                                                                                                                                                                                                                                                                                                                               |
| Peripheral and signal | Reserve **USART1 RX, PB7, logical `seed::D14`, physical Seed header position 15**, as `MIDI_RX_EXP` into the MCU. Reserve USART1's configuration for that future receive protocol. PB7 cannot simultaneously serve an I2C/display/control function.                                                                                                                                               |
| TX                    | No UART TX signal/contact or PB6/`D13` TX reservation. ADR 0005 now reserves D13 for noise-gate CV presence. USART1 cannot be shared with an unrelated baud/protocol.                                                                                                                                                                                                                             |
| Connector contacts    | Pin 1 `DGND`; pin 2 `MIDI_RX_EXP`; pin 3 `+3V3_EXP`. Check symbol/footprint/mating-view numbering explicitly; wire colors are not a pinout.                                                                                                                                                                                                                                                       |
| Connector reference   | Keyed 3-pin, 1.00 mm JST SH **BM03B-SRSS-TB**, mating **SHR-03V-S**, is the layout candidate. Use the reviewed footprint and actual mating assembly before freezing parts.                                                                                                                                                                                                                        |
| Population            | Connector **DNP by default for v1**. First-PCB pads, net routing, conditioning provision and keepouts are required. Later fitting requires module removal and assembly work; it is not an externally accessible plug-in feature.                                                                                                                                                                  |
| Space                 | Allocate a **10 × 8 mm carrier PCB zone** for connector and conditioning, containing at least an **8 × 6 mm connector zone**. Target at least **10 mm free outward Z** for the mated connector, extraction and wire route. These are provisional allocation minima; #20 must verify the actual assembly and enlarge/reorient the allocation if needed. No final position or depth fit is claimed. |
| Power                 | Allocate **10 mA at nominal 3.3 V (33 mW)** on `+3V3_EXP`, from the digital supply, not `3V3A`. #14 must choose the source and validate total headroom, sequencing, injection and thermal budgets; spare Seed-regulator capacity is not assumed. No 5 V, rack rail or USB-host power allocation.                                                                                                  |
| Logic and use         | Internal 3.3 V UART, idle HIGH, intended future protocol 31,250 baud / 8 data bits / no parity / 1 stop bit. Connection/disconnection only with power off; no hot-plug or independently powered add-on support. Raw MIDI current-loop, 5 V or rack CV/gate signals must not reach this header.                                                                                                    |
| Idle/protection       | #55 designs the idle pull-up, series/conditioning components and powered/unpowered behavior. A resistor alone is not verified fault protection. The unpopulated connection must not disturb v1 controls or audio.                                                                                                                                                                                 |

The future add-on owns the isolated MIDI current-loop receiver, TRS Type-A connector and external
mispatch protection. Its isolated input side must not acquire a DC ground path through the cable
shield/jack/mounting. The internal header is on the receiver's logic/output side and does **not**
inherit the external rack-jack ±15 V fault specification.

## Evidence and alternatives

The [comparison and evidence report](../midi-evaluation.md) covers TRS input, existing USB device,
second USB device and USB host. Source inspection uses fork commit
`14fe64fd85b2ea644d2a51442739a7dbb7c0a676` and pinned libDaisy
`08087203debc646d3710ec8caa35bac6cf20ab5e`.

The pinned UART MIDI helper defaults to USART1/PB7 RX **and PB6 TX**, and initializes `TX_RX`.
Future input-only firmware must use/adapt an RX-only configuration and leave TX unclaimed;
unchanged default initialization does not satisfy this reservation. Test initialization, teardown
and reinitialization without claiming a TX pin; the pinned pin-initialization and deinitialization
paths do not handle an invalid TX pin symmetrically.

Existing USB MIDI initialization selects MIDI instead of CDC descriptors through a shared global
mode. USB CDC currently carries `D` for routine software-DFU entry and `B` for bank-directory sync.
Neither using the existing port nor adding a second device port demonstrates CDC/MIDI coexistence.
A separate USB host would additionally require protected 5 V power and host servicing. None is
selected. Existing USB remains a possible later investigation, not a guaranteed software upgrade.

The JST catalogue gives a 5.0 × 2.9 mm connector body and 4.25 mm height; the installed KiCad
candidate footprint has a 6.8 × 5.2 mm courtyard. These bound a reservation, not complete mated-wire
clearance or physical acceptance. No Seed, MIDI receiver, USB device/host coexistence or electrical
prototype was tested for this decision. Static inspection and document/resource checks are the
useful evidence for this hardware-reservation outcome; a parser host test would not prove those
physical behaviors.

## Consequences and handoff

- [#55](https://github.com/tahoma/t3k-diy-euro/issues/55) implements/reviews the first-carrier provision
  after #5/#14/#20. It is a native prerequisite of #34, so the reservation cannot disappear at
  schematic integration. #39 owns actual prototype continuity, rail, idle and backfeed checks.
- #5 must account for USART1/PB7 alongside seven analog controls, bypass resources, display and
  optional SD. PB7 is outside the direct ADC and D1–D6 SDMMC sets, but its alternate I2C use still
  constrains allocation. #14/#20/#21/#34 receive the explicit power/space/USB boundary.
- The optional later MIDI decision work is tracked in [#56](https://github.com/tahoma/t3k-diy-euro/issues/56) after v1 acceptance.
  V1 does not acquire MIDI event handling, CC/Program Change mappings, control ownership or extra
  indicators. Existing pot/CV/gate/startup/dry/latest-request behavior remains authoritative.
- Before enabling MIDI later, accept its control arbitration, return-to-panel gesture/indication,
  addressing and resolution, queue/overflow policy and measured timing, then file bounded receiver,
  firmware and acceptance work for that release. Receiving a MIDI message must not silently adopt
  an unreviewed priority or make bank maintenance a live preset-change operation.
- Reconsider this reservation before freeze if #5/#14/#20 cannot meet it. Record an explicit change
  to this decision and its native gates; do not silently drop the header, move RX, borrow TX or
  claim the provision as a shipping MIDI feature.

## Source-sensing reservation addendum — 2026-11-28

During #5 planning, the user also requested reserving seven CV-presence and two bypass-presence
Seed inputs plus dedicated inter-board contacts/processor routes for a possible MIDI-capable Rev 2
front end. [ADR 0005](0005-seed3-resource-allocation.md) and the
[interface contract](../interfaces.md#reserved-source-presence-interface-for-future-midi) own those
allocations and the analog front-end ID. This extends the future hardware provision without
adopting sensing circuits or MIDI operation in v1. Hardware-normalled source selection remains
independent of the flags. #20/#34 retain the contacts/routes; #56 must qualify patched-0 V sensing,
explicit profile/capability enablement and control arbitration before using them.
