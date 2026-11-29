# Defer SD expansion beyond v1

- Status: Accepted v1 deferral; SD pins/routes released
- Owning issue: [#9](https://github.com/tahoma/t3k-diy-euro/issues/9)
- Date: 2026-11-28
- Decision owner: Tahoma
- Related records: [0003](0003-front-usb-updates-and-service-recovery.md), [0005](0005-seed3-resource-allocation.md)

## Problem and evidence

A front SD socket would add panel and board space, card insertion/removal clearance, media power
and protection, storage/backend work and failure handling. The compact mono/stereo front ends
already need careful control, display, USB and connector packaging. The user concluded that the
available internal storage makes SD expansion unnecessary for the first module version.

The [preset selection and capacity study](../preset-capacity-and-selection.md) checks the actual
inherited 1.75 MiB bank window and bundled A2-Lite container. Sixty-four example NAM plus 4,096-tap
IR presets use 1,563,456 bytes, leaving 271,552 bytes (about 265 KiB). The calculated maximum for
that example is 75 such presets, with almost no remaining space. These are capacity estimates,
not accepted catalog counts or measured loading/processing guarantees. Container sizes, future
metadata and payload choices can change the result.

The current app and pedal selector still expose four presets; expanded catalogs remain work in
#7 and its implementation issues. Practical manual/CV selection and qualified loading rate are
more relevant limits for v1 than archive capacity. The remaining motivation the user identified
for SD is convenient offline bank exchange; the required front USB path already supports preset
maintenance in v1. SD would provide a larger archive, but does not increase DSP capacity, establish
CV/manual selection accuracy or guarantee faster preset activation.

## Decision

**Defer SD expansion to a later version.** V1 uses the required front USB connection and internal
QSPI preset storage. It must remain fully usable without a card.

V1 has no SD card socket, card-access panel opening, card-holder/extraction keepout, SD media
power/protection circuit, filesystem or SD asset-loading/streaming backend in its product scope.
The Seed3 provides an SD interface, not an on-module card slot to extend. Reference development
hardware may still use its existing card interface for experiments; that does not add SD to v1.

### Release the SD pin and inter-board reservations

**Release all seven former SD reservations: D1–D6 and D25.** They are spare GPIOs in the v1
resource map, without dedicated SD inter-board contacts or processor-board routes. No SD-specific
connector/return, routing or keepout provision is required in the first processing board.

At this deferral decision, the proposed allocation had **14 required GPIOs, 10 reserved GPIOs and
7 spare GPIOs**. The later [ADR 0007](0007-encoder-option-and-spi-pin-preference.md) reserves three
of those pads for the encoder option and exposes the remaining four as generic internal GPIOs;
that subsequent plan restores no SD-specific reservation.
**A10/D25 is one spare ADC-capable pad**; A8, A9 and A11 remain assigned digitally. No replacement
function is assigned to the released pads by this decision. A new use still needs an explicit
resource-map and interface update.

V1 does not reserve an SD socket footprint/population pads, panel cutout, card-access volume,
media supply allowance or storage backend. A later SD version may require a processing-board and
inter-board connector revision, followed by a fresh pin/resource, power and signal-integrity review.
No future plug-in compatibility is promised. SD data wires are not assigned for v1; the historical
source audit remains useful reference evidence, with its disputed module-routing limits preserved.

The alternatives are:

| Option                                     | Consequence                                                                                                               |
| ---                                        | ---                                                                                                                       |
| Populate SD in v1                          | Rejected for v1: adds hardware, panel and firmware work without a demonstrated need for its larger archive.               |
| **Omit SD and release its reservations**   | **Selected.** Frees v1 GPIO, connector and routing resources; later SD may require a processing-board/connector revision. |
| Omit SD but retain pins/inter-board routes | Not selected: holds resources without a demonstrated v1 need for an SD archive or offline bank exchange.                  |

## Consequences and handoff

- #9 records the v1 exclusion and this reservation/compatibility policy. Completion of that decision
  does not complete #5, #7 or hardware validation.
- #5 releases D1–D6 and D25 in the proposed machine-readable resource map and checker, without
  assigning SD data wires in v1. Preserve the historical source evidence and its unverified SD
  routing/clock limitations as reference for any later design.
- #20 excludes SD access, card insertion/extraction space and SD-specific inter-board contacts/routes
  from active v1 packaging; #14 and #34 exclude a v1 SD supply allowance, card-power/protection
  circuit and socket footprint/population pads. Historical optional-SD studies
  remain reference material and do not establish a v1 population requirement.
- [#22](https://github.com/tahoma/t3k-diy-euro/issues/22) and
  [#33](https://github.com/tahoma/t3k-diy-euro/issues/33) remain later-version SD hardware/backend
  work. The conditional #22 → #34 and #33 → #40 blocking relationships are absent for v1;
  SD implementation and card-removal tests do not become first-release acceptance gates.
- #7 and the USB/QSPI tools still need a supported catalog contract, bounds/capability handling,
  usable selector count and measured loading behavior. Deferring SD does not adopt the example
  64-slot target or resolve the pot-versus-encoder decision.

## Conditions for a later SD version

A later proposal must state whether SD imports banks into QSPI or stages assets for playback,
then review actual pin availability and inter-board routing, socket/card access, digital power,
protection, clock/signal integrity, filesystem/format limits, media removal/error behavior and
bounded loading/publication. It needs an explicit front-end identity/capability assignment and
physical timing/electrical acceptance where applicable. Existing processing-board or connector
compatibility is not a constraint promised by this deferral; a later design must establish its own
allocation and upgrade requirements.

This decision changes product scope, not the underlying Seed3 pinout evidence or measured
hardware capabilities. No SD circuit or backend has been implemented or physically qualified.
