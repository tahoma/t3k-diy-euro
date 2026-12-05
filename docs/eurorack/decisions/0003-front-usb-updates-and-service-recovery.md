# Front USB updates and service recovery

- Status: Accepted
- Owning issue: [#21](https://github.com/tahoma/t3k-diy-euro/issues/21)
- Date: 2026-11-28
- Decision owner: Tahoma
- Selector update: [ADR 0008](0008-61-preset-push-encoder.md) requires a PRESET push encoder, without assigning a recovery gesture.
- Supersedes: The earlier UX-05 requirement that forced recovery also work without module removal.

## Problem and constraints

The panel must expose USB-C so normal preset updates do not require removing the module. Earlier
planning also required front access for recovery from unresponsive application firmware, leading
to a REC reservation and a PRESET push-switch proposal. The user accepts removing the module for
forced recovery. Those extra front controls therefore need not consume space or pin resources.

## Decision and rationale

- Prefer the existing T3K application/Daisy bootloader update workflow. The user is brainstorming
  convenient physical interactions, not requesting a custom bootloader, new transport or protocol.
- Routine preset-bank uploads and software-triggered application updates must work through front
  USB while the application and Daisy bootloader respond, without physical BOOT/RESET access.
- Forced recovery may require withdrawing the module to reach the Seed's own BOOT/RESET controls.
  Document and test that service path on the actual Seed3/carrier assembly.
- The internal extender may be plugged into the loose Seed3 on the bench. The
  [working assembly order](../usb-c-adapter.md#shared-mechanical-placement-and-seating)
  mates and retains the circuit boards first, seats the Seed3 with the PROG flange free, and
  fastens the flange after fitting the faceplate. #20/#21 verify assembly access and rack fit.
  Disconnecting the internal plug may require opening the stack. Routine use and host-cable
  removal happen at the front receptacle.
- A dedicated front REC control, PRESET push recovery gesture or independent hardware recovery sequencer is
  optional; the selector push hardware itself is required by ADR 0008. Do not require additional GPIO, Seed modifications or panel holes solely for recovery.
- Preset-bank upload is a maintenance operation that resets/re-enumerates the device and interrupts
  audio. Live encoder/CV selection among already installed presets remains governed by ADRs 0001/0002;
  their live control and bounded handoff contracts do not imply DSP runs during USB DFU maintenance.

## Evidence: current implemented update paths

Static code tracing at fork revision `aad7c89765521620bdc161ea2da8789efebc9da3` found:

| Operation                                                    | Entry and updater                                                 | Written region                                     |
| ---                                                          | ---                                                               | ---                                                |
| Preset-bank upload                                           | Running application receives USB serial D and resets to Daisy DFU | Bank at `0x90600000`                               |
| Application firmware update                                  | Same software-triggered Daisy DFU bootloader                      | Application at `0x90040000`                        |
| Initial bootloader installation / forced bootloader recovery | Physical BOOT/RESET enters STM32 ROM DFU                          | Daisy bootloader in internal flash at `0x08000000` |

Source entry points: [serial.ts](../../../app/src/lib/serial.ts),
[t3k_pedal.cpp](../../../t3k_pedal.cpp), [FlashDialog.tsx](../../../app/src/components/FlashDialog.tsx),
[flash.ts](../../../app/src/lib/flash.ts), [bank.ts](../../../app/src/lib/bank.ts),
[firmware.ts](../../../app/src/lib/firmware.ts) and [pack_models.py](../../../pack_models.py).
The firmware uses `DAISY_INFINITE_TIMEOUT`; the host flasher chooses the data/image and destination.
Sharing DFU transport does not make preset upload a forced-recovery operation.

The application protocol and Daisy bootloader are modifiable software; the Seed3 does not fix the
project to this workflow. [Daisy documents bootloader customization](https://docs.daisy.audio/tutorials/_a7_Getting-Started-Daisy-Bootloader/#bootloader-customization).
The processor's ROM recovery mechanism is fixed, and external hardware access to BOOT/RESET is
a separate board constraint. This decision retains the implemented routine-update path without
requiring a new protocol; a later software change may deliberately replace it.

The preset dialog's current suggestion to hold BOOT and tap RESET enters ROM DFU, which cannot
write the QSPI bank. #32 must distinguish that service procedure from normal preset upload and
guide users to the correct Daisy bootloader. No physical USB, power or recovery tests were performed
for this decision; the memory addresses are inherited implementation facts, not a new layout approval.

## Alternatives and consequences

Requiring full front-only forced recovery adds component, pin/access and mechanical constraints.
An independent momentary PRESET push remains a possible convenience, but a software gesture is
unavailable when its application cannot respond. The accepted alternative keeps normal updates
convenient and permits exceptional service access after removal.

Another optional front interface is a maintained RUN/BOOT toggle beside a momentary RESET button,
instead of or in addition to PRESET push. Its proposed sequence selects BOOT, presses/releases
RESET, then returns the selector to RUN for the next normal restart. #21 must verify access to the
actual Seed boot/reset circuitry, electrical coexistence and restart behavior; a generic GPIO is
not sufficient. #20 must budget the extra toggle/button, clear labels and accidental-operation risk.
These service controls do not replace or alter either channel's audio-bypass toggle.

The [working panel layouts](../front-panel-sketch.md#working-bottom-prog-layout) omit the
earlier REC placeholder. The SEL encoder's push retains its preset-selection function under ADR 0008.

## Acceptance and follow-up

#21/#39/#40 must demonstrate routine front-USB updates while mounted and document/test forced
recovery after removal. #5 budgets a push input only if deliberately selected; #20 revisits its
mechanical envelope; #32 owns accurate updater prompts. Requirements, interfaces, architecture,
agent guidance, issue acceptance criteria and the roadmap title are updated with this decision.
Existing dependency edges and the accepted audio/CV behavior remain unchanged.
