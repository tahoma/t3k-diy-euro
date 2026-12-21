# euT3K and euT3Ks software bring-up

This fork owns the firmware, companion app, preset tools and software experiments.
The private hardware project owns the boards, panels, T3K design checks and interface contracts.
It pins a reviewed commit of this fork for firmware and inherited pedal assets.
The [original pedal at `f11d98a`](https://github.com/tone-3000/t3k-diy-pedal/tree/f11d98a394d652addf27da0475e19d5ae410d32e)
remains the baseline for comparison.

Use [fork issues](https://github.com/tahoma/t3k-diy-euro/issues) for software work.
The [original roadmap link](https://github.com/tahoma/t3k-diy-euro/issues/1) redirects
to the private notebook for maintainers with access. Hardware work has its own tracker.
The public [design documents](https://github.com/tahoma/t3k-diy-euro/tree/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack)
and [KiCad projects](https://github.com/tahoma/t3k-diy-euro/tree/3106393123fa042a359615cf1bb4a3c25a9af50b/hardware/eurorack)
preserve the state at the split. The design links below refer to that snapshot.

## Starting point

The [pedal firmware and app](README-pedal.md) currently support four presets. The
[initial build baseline](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/baseline.md) records the software checks and open findings.
See the [original compatibility guide](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/hardware-compatibility.md) for context.
Confirm current compatibility in the hardware checkout before selecting or flashing a board.
Seed3 remains the target.

1. Start with **8 HP euT3K Mono**. Check stock pedal audio and USB with the existing app and bank
   on a [qualified Dev v1 bench setup](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/dev-v1-board-interface.md#first-mono-audio-with-the-pedal-firmware).
2. Exercise the push encoder on those same four slots in
   [#95](https://github.com/tahoma/t3k-diy-euro/issues/95). Keep the
   [61-slot catalog](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/preset-catalog-contract.md), target negotiation and new UI
   as later work.
3. Qualify **10 HP euT3Ks Stereo** processing profiles independently in
   [#4](https://github.com/tahoma/t3k-diy-euro/issues/4) with separate mutable DSP state per side.

## Coordinating changes

For current contracts, consult `requirements.md`, `architecture.md`, `interfaces.md` and
`decisions/` under `docs/eurorack/` in the hardware checkout. Coordinate firmware and design
reviews through the shared roadmap. Keep public issues focused on software. Record both tested revisions in the private review.

[Development procedures](docs/development.md) ·
[Project overview](README.md) · [Agent guidance](AGENTS.md)
