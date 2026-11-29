# Fixed Mono and Stereo I/O drafts

T3K Mono is the first hardware build. ST3K Stereo shares the processor and
adds a second audio and bypass path. The KiCad hierarchy uses the same
section names for equivalent circuits across the products and the Dev v1
bench fixture. See the [inter-board interface](dev-v1-board-interface.md).

| Sheet                 | 6 HP T3K Mono                           | 8 HP ST3K Stereo      |
| --------------------- | --------------------------------------- | --------------------- |
| Root                  | Rack power and J1/J2 interface          | Same power and pinout |
| Left audio            | IN and OUT                              | IN.L and OUT.L        |
| Left bypass controls  | One maintained toggle and gate input    | BYP.L toggle and gate |
| Right audio           | Quiet H17 termination, H19 left open    | IN.R and OUT.R        |
| Panel ID              | J2.19 to AGND through 1.02 kΩ, code 0x1 | 1.87 kΩ, code 0x2     |
| Right bypass controls | Unused                                  | BYP.R toggle and gate |

- **Mono** [KiCad project](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-io.kicad_pro) · [Rack power and interface preview](figures/mono-v1-io-draft.png) · [Left audio preview](figures/product-mono-left-audio-draft.png)
- **Stereo** [KiCad project](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pro) · [Rack power and interface preview](figures/stereo-v1-io-draft.png) · [Left audio preview](figures/product-stereo-left-audio-draft.png) · [Right audio preview](figures/product-stereo-right-audio-draft.png)

The signal paths use fixed connections to the codec and the two Seed3
bypass commands. Exposed pads give access to CORE_VIN, DGND, ID sense and
the conditioned bypass commands. The removable shunts, Berg posts and
analog bypass adapter are part of the Dev v1 fixture.
[Dev v1 audio and ID](dev-v1-audio-and-id.md) · [Dev v1 bypass](dev-v1-bypass-controls.md)

The root drafts use a polarized 10-pin Eurorack inlet, series Schottky
reverse-polarity protection on both analog rails and the RECOM 5 V stage
carried forward from the bench design. Net names AUDIO_±12V indicate the
rail domain. Actual voltages are reduced by protection diode drop. Measure
rail headroom at the target 20 Vpp with load, check dissipation and inrush,
and repeat the partial-power and USB backfeed checks at the processor.
The regulator, rack connector, rail filtering and footprints are still
subject to #14, #17 and #34. [Rack connector orientation](https://doepfer.de/a100_man/A100_bus_orientation.pdf) · [RECOM converter](https://recom-power.com/pdf/Innoline/R-78E-0.5.pdf)

The drafts still need Stereo LEFT/MONO normaling, the individual CV cells
and protected SEL.CV/presence, the encoder and the FX/display electronics.
Connector footprints, board placement and routing remain open. ERC and
netlist checks cover these draft connections. They leave electrical
qualification and physical DRC to the assembled boards and routed layouts.
[Bench control sections](dev-v1-control-sections.md)
