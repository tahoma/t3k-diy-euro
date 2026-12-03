# Through-hole CV protection trials

[#15](https://github.com/tahoma/t3k-diy-euro/issues/15) is evaluating
leaded replacements for the earlier protection and SEL.CV coupons.
This study preserves the Dev v1 shunts and probe boundaries. The [active standalone schematic](dev-v1-control-sections.md#protected-conditioning-at-the-bench)
captures the candidate rails, interlock and leaded channels. Controlled supply
transition tests remain before fitting the Seed links or replicating the circuits.
[Existing prototype circuits and qualification limits](protected-cv-prototypes.md)

## Six normalled parameter inputs

Keep a buffered pot on the jack normal and the 86.6 kΩ/20 kΩ attenuation
and reference network. An AQW212EH gives two normally-open contacts per
channel. The first breaks the connection between the attenuator and
the amplifier when the supplies are invalid. The second disconnects the
conditioned output from the ADC. The front amplifier candidate is an
MCP6022-I/P on a dedicated 2.8 V MCP1700-2802E/TO rail. The contacts stay
closed during modulation. Their turn-on delay applies after power and
the reference are qualified.
[PhotoMOS specifications](https://na.industrial.panasonic.com/products/relays-contactors/semiconductor-relays/lineup/photomos-relays/series/12512) ·
[MCP6022](https://ww1.microchip.com/downloads/en/DeviceDoc/20001685E.pdf) ·
[MCP1700](https://ww1.microchip.com/downloads/en/DeviceDoc/20001826F.pdf)

```mermaid
flowchart LR
    P["Buffered pot"] --> J["Normalled jack"]
    J --> A["86.6 kΩ / 20 kΩ attenuator"]
    A --> I["Normally-open input contact"]
    I --> D["2.8 V gain and offset stage"]
    D --> F["470 Ω / 100 nF filter"]
    F --> O["Normally-open output contact"]
    O --> R["1.50 kΩ limiter"]
    R --> S["ADC node with 47 kΩ to ground"]
    S --- C["Default-on J111 shunt"]
```

The proposed J111 shunt grounds the ADC when either supply is invalid,
with a separate 1.50 kΩ limiter downstream of the filter capacitor.
While all rails are valid, a negative gate bias holds the shunt off.
A nominal 30 Ω shunt limits the ADC node to about 57 mV in a static
2.884 V worst-rail case with the relay still closed. The shunt resistance
and turn-on under a fault need measurement. The shunt gate must return
to ground promptly if the negative rail, local regulation or Seed rail
fails. An unpowered control must not hold the shunt off. The captured prototype uses a shared comparator, independent startup
supervisor and a default-open JP2900. Check trip tolerances, hysteresis needs
and assert and release timing on an isolated ADC surrogate.
Keep the two relay LEDs in series from the protected 5 V supply if their
enable conditions match. A 300 Ω trial resistor reaches 5 mA at 4.75 V
with 1.5 V across each LED and 0.2 V at the driver. Check the full
current budget with all six installed.
[J111 specifications](https://www.onsemi.com/download/data-sheet/pdf/j111-d.pdf) ·
[STM32H750 pin limits](https://www.st.com/resource/en/datasheet/stm32h750vb.pdf)

Run the [behavioral SPICE circuit](../../hardware/eurorack/dev-v1-io/cv-input-prototype/parameter/parameter-cell-through-hole.cir)
with `ngspice -b parameter-cell-through-hole.cir` from the parameter
fixture folder. With a 1 kΩ CV source, the unipolar stage reaches
0.186–2.485 V and the EQ stage gives 0.210/1.373/2.536 V at −5/0/+5 V.
The modeled input resistance is 99.68 kΩ. The 0–5 V analog
step reaches 95% in about 0.14 ms. ADC
acquisition with the new source impedance and end-to-end 10/20 ms
settling still need verification.

The model holds the PhotoMOS closed while the independent core rail
collapses, illustrating why the relay's 1 ms maximum turn-off cannot
guard the ADC by itself. It models an externally imposed shunt transition
5 µs after the rail starts falling. The model peaks 42 mV above the
rail for a 50 µs fall and about 2.485 V above it for a 0.5 µs fall. Validate the actual rail slew and clamp
timing with a substitute ADC load first. Verify both powered and
unpowered sustained ±15 V cases and both ramp orders. Also check
unpowered injection through the normalled jack during insertion, relay
off leakage, filter charge and the ADC sampling transients. The deck
uses ideal switches and an amplifier with output limits.

## Buffered SEL.CV and D26

Keep the 2.2 MΩ input and the two-stage positive transfer. The leaded
MCP6022-I/P specifies up to 150 pA input bias over its industrial
temperature range. That contributes 0.33 mV input-referred and leaves
1.85 nA for the rest of the provisional 2 nA summing-node leakage
allocation. Trial a 3.0 V local supply and low-leakage axial 1N3595
clamps returned to the guard reference. Measure diode and board
leakage at temperature and confirm where the sustained ±15 V fault
current returns when the local rail is off. The reference must stay
defined without powering an otherwise inactive amplifier through its
input. Use two-point calibration and budget resistance-ratio
temperature drift separately.
[MCP6022](https://ww1.microchip.com/downloads/en/DeviceDoc/20001685E.pdf) ·
[1N3595](https://www.onsemi.com/pdf/datasheet/1n3595-d.pdf)

Trial the AQY212EH on the **buffered output**, with 1.50 kΩ of series
limiting and 10 kΩ ADC pulldown. Its specified 1 µA maximum off leakage
develops 10 mV nominal across the pulldown. The same power-loss timing
problem applies. Keep the ADC link open until the shunt, rail
qualification and actual ADC input limits are verified.
[AQY212EH](https://na.industrial.panasonic.com/products/relays-contactors/semiconductor-relays/lineup/photomos-relays/series/12428/model/12441)

For cable presence, trial a 1.8 MΩ pull-up at the jack normal, 1 MΩ
input fault resistance and an MCP6542-I/P comparing against roughly
82% of the local 5 V rail. The empty contact sees the 2.2 MΩ path to
1.8 V. Inserting a plug opens that contact, even when the tip is at
0 V. Source the final active-HIGH D26 level from Seed digital 3.3 V
through a transistor stage with a default pulldown. Qualify the
comparator clamp, the actual jack's contact order and insulation,
and false presence during either rail's startup or removal.
[MCP6542](https://ww1.microchip.com/downloads/aemDocuments/documents/MSLD/ProductDocuments/DataSheets/MCP6541-Output-Sub-Microamp-Comparators-DS20001696.pdf)

The [selector calculation](../../hardware/eurorack/dev-v1-io/cv-input-prototype/selector/verify_through_hole_candidate.py)
reuses the original calibration target and sweeps 1,098 ideal cases
over all 61 slots, including 1 kΩ source resistance. With the assumed
ADC loading and noise allocations, the full 4.0 µA jack loading
allowance leaves 8.74 mV to the modeled boundary. The resistor path
draws up to 1.472 µA in the settled cases. The detector corner
estimates at least 288 nA source current when patched and 204 nA sink
current when empty, before device, jack and PCB leakage. Momentary
contact overlap gives up to 3.818 µA of modeled resistor current.
Measure the populated jack against the 4.0 µA settled limit. Verify
all 61 centers in both directions from a characterized 1 kΩ source,
including a patched 0 V, and record the D26 state independently.
[SEL.CV error budget](preset-capacity-and-selection.md#proposed-preset-cv-qualification-budget)

## Sourcing and handoff

The PhotoMOS, amplifier, comparator and axial clamp candidates are
catalog through-hole parts. Check stock when ordering and verify the
exact package pins against the drawings. Budget the relay count and
peak current before choosing a layout for Mono. Try one isolated
parameter cell in each stuffing option and one SEL.CV cell before
replicating circuits in #16. Report the assembled measurements under
[#106](https://github.com/tahoma/t3k-diy-euro/issues/106) and use the same
candidate parts and circuit for Dev v1 and product comparisons.
[Component index](component-datasheets.md#protected-cv-prototypes) ·
[Ordinary CV relay listing](https://www.newark.com/panasonic/aqw212eh/s-s-mosfet-rly-dpst-no-60v-0-5a-dp/11N2723) ·
[Selector relay listing](https://www.digikey.com/en/products/detail/panasonic-industry/AQY212EH/512405) ·
[Axial clamp listing](https://www.digikey.com/en/products/detail/onsemi/1N3595/975877)
