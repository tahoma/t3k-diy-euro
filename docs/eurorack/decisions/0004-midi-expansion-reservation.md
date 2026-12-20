# Reserve dedicated J1 signals for future MIDI

- Status: Accepted J1 reservation. MIDI operation remains deferred.
- Update: 2026-12-03, dedicated plug detect and existing J1 adopted under [#55](https://github.com/tahoma/t3k-diy-euro/issues/55).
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

Use the [logical J1 signal group](../dev-v1-board-interface.md#draft-numbered-pinout)
in this record. In KiCad, RX is physical J3.11, plug detect is J3.13 and switched
power is J1.21. This gives future front
ends conditioned MIDI receive and plug detection while retaining dedicated CV and bypass sensing
for control arbitration. The shared board can support later MIDI-capable panels with the common
board-to-board mate. No SPI target is identified for that interface. Use the existing panel I²C
bus for platform expansion and keep J1.28/D2 and J1.30/D25 as generic GPIO.

| Reservation | Contract for downstream owners                                                                        |
| ----------- | ----------------------------------------------------------------------------------------------------- |
| RX          | J1.27 `MIDI_RX_EXP` to USART1 RX / PB7 / D14 / Seed H15. Internal 3.3 V, idle HIGH, 31,250 baud, 8N1. |
| Plug detect | J1.29 `MIDI_PLUG_PRESENT` to PC12 / D6 / Seed H7. Internal 3.3 V, active HIGH, core default LOW.      |
| Power       | Use existing switched `CTRL_5V` at J1.5 and `DGND`. #14 qualifies future load and sequencing.         |
| Population  | V1 routes both contacts. Receiver, front jack and MIDI firmware come with a future front end.         |

Processing R4 is 1 kΩ in series on RX, R5 is its 100 kΩ idle pull-up to digital 3.3 V, and
R6 is a 100 kΩ pull-down on MIDI plug detect. This keeps the same D6 detect assignment used by
standalone Dev v1. The future I/O board owns the isolated MIDI current-loop receiver, TRS Type A
jack, and external protection. Keep the isolated input side free of a DC path to panel logic
ground through the cable shield, jack or mounting. Mate the boards with power off. Qualify
both connected and undriven states, logic levels, load, and injection with the actual receiver.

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

The adopted J1 assignment reuses the two previously proposed SPI positions. It avoids a
separate internal connector and cable. The Processing routes and safe defaults require
continuity, routing and power-state verification. The pin assignment does not reserve an
additional Seed rail or rely on spare Seed regulator capacity.

## Consequences and handoff

- [#55](https://github.com/tahoma/t3k-diy-euro/issues/55) implements/reviews the first-carrier provision
  after #5/#14/#20 and blocks #34. #39 owns prototype continuity, rail, idle and backfeed checks.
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
- Preserve the existing CV and bypass detector contacts and CPU assignments. Firmware must know
  the front end supports and has qualified those detectors before interpreting their states.

## Source-sensing reservation addendum — 2026-11-28

During #5 planning, the user also requested reserving seven CV-presence and two bypass-presence
Seed inputs plus dedicated inter-board contacts/processor routes for a possible MIDI-capable Rev 2
front end. [ADR 0005](0005-seed3-resource-allocation.md) and the
[interface contract](../interfaces.md#reserved-source-presence-interface-for-future-midi) own those
allocations and the analog front-end ID. This extends the future hardware provision without
adopting sensing circuits or MIDI operation in v1. Hardware-normalled source selection remains
independent of the flags. #20/#34 retain the contacts/routes; #56 must qualify patched-0 V sensing,
explicit profile/capability enablement and control arbitration before using them.
