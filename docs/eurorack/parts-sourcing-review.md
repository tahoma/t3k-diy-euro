# Connector and jack purchasing review

[Issue #184](https://github.com/tahoma/t3k-diy-euro/issues/184) ·
[Skill and replay cases](agent-skills.md#parts-sourcing-and-bom-review)

The December 19–20, 2026 [retail audit](retail-sourcing-audit.md) showed
enough inter-board connectors for at most **77 stacks**. Matching jack nuts
ran out much sooner. One Mono and one Stereo used 23 of the 25 listed nuts.
These are ceilings for individual families. Neither proves a complete module
can ship.

This exercise uses the [native references](retail-sourcing-native-scope.csv)
and [purchasing rows](retail-sourcing-inventory.csv) as recorded at
[`7a7ca22`](https://github.com/tahoma/t3k-diy-euro/tree/7a7ca22eb2b70d40d6bed3fed2a455fa543d20cb).
The native snapshot covers Dev v1 at `3aaff1c` and the other four boards at
`d5839c6`. For a new purchase, reconcile the current boards and check live
offers against [UX-27/28](requirements.md), including retail delivery to the
builder's region. No quotes were refreshed or parts selected here.

## J1, J2 and J3

Each Mono, Stereo or Dev v2 I/O board takes its own Processing board in
these scenarios. Matching physical J numbers identify complementary halves.
There are **six pieces per stack**, with four order lines after pooling.
The 12 fitted mate references across the four board designs match the
purchasing rows in both directions. Standalone Dev v1 has no such mates.
Its J3 and Processing J30 each take two Seed socket strips at one footprint.
Keep them outside this subtotal.

The [Samtec direct snapshot](retail-sourcing-audit.md#j1j2j3-mating-set)
uses the MPN as the order code. Use the US scenario, USD merchandise only,
MOQ one, zero on hand and no spares. Assume singles with an increment of one
and extend the single-unit prices for comparison. Higher tiers, increments,
replenishment, fees, freight, tax and delivery at volume need verification.

| Board and refs   | Samtec order code | Per stack | Stock | USD each | Short at 100 | Short at 1,000 |
| ---------------- | ----------------- | --------: | ----: | -------: | -----------: | -------------: |
| Processing J1    | DWM-11-01-G-D-210 |         1 |   123 |    3.797 |            0 |            877 |
| Processing J2/J3 | DWM-07-01-G-D-210 |         2 |   155 |    3.147 |           45 |          1,845 |
| I/O J1           | SLM-111-01-G-D    |         1 |   246 |    4.424 |            0 |            754 |
| I/O J2/J3        | SLM-107-01-G-D    |         2 |   253 |    3.651 |            0 |          1,747 |

One set costs $10.091 in headers plus $11.726 in sockets, or **$21.817**.
One Mono plus one Stereo requires two sets ($43.634). Five sets cost
$109.085 before invoice rounding. A 100-set extension of $2,181.70 cannot
be filled from this stock. The 77th set uses header 154 of 155. Set 78
needs 156. The same `SLM-107-01-G-D` appears at Newark as `97P7440`.
Treat it as another source with unverified additional supply. Do not add
stock or introduce an alternate MPN.

### Fit and replacement decision

Use the [component drawings](component-datasheets.md#product-mating-candidates), [physical pin map](dev-v1-board-interface.md#draft-numbered-pinout)
and [alternates register](bom-alternates.md#open-small-quantity-sourcing-checks).

- **Samtec remains a candidate.** In the [fit review](panel-fit-review.md#connector-seating-and-support)
  the modeled 10 mm gap clears the housings by 0.096 mm. At the assumed
  9.80 mm minimum, clearance is −0.104 mm and 3.15 mm insertion exceeds
  the maximum by 0.10 mm. At 10.20 mm, insertion is 2.75 mm. Obtain actual
  tolerances and test seating, retention and contact continuity.
- **The $7.92 Sullins set requires redesign.** The [comparison](retail-sourcing-audit.md#100-mil-connector-cost-and-fit)
  pairs `PBC11DAAN` / `PBC07DAAN` with `PPPC112LFBN-RC` / `PPPC072LFBN-RC`.
  Counts match, but along-row pitch changes from 1.27 to 2.54 mm. The
  28.44 mm socket overhangs Processing at J1 by 6.32 mm. Its family also
  gives an approximately 11.05 mm gap, beyond the trial 10 ± 0.20 mm range.
  Exclude it from the current order. Before considering a new layout,
  verify contact current and resistance for the supplies and returns,
  signal assignments, mating orientation and pin numbering on both boards.

## A loose part can limit the order

The [Tayda rows](retail-sourcing-inventory.csv) list Qingpu `WQP-WQP518MA`
bodies (`A-7896`, 9,613 at $0.39) separately from `W-QP-NUT-H` nuts
(`A-7899`, 25 at $0.04). Both show MOQ one. Use the same flat-price and
single-piece assumptions above. Check regional availability and breaks
before purchase. A forecast receipt adds no immediately usable stock.

- A Mono needs 10 of each and a Stereo 13. The mixed pair costs **$9.89**
  for these lines and leaves two nuts at the seller. Five Stereo modules
  need 65 of each, leaving a **40-nut shortage** despite sufficient bodies.
- The [Dev v1 worksheet](dev-v1-purchasing-bom.csv) lists 13 Qingpu nuts
  for a full board and two for first power. Its five Qingpu bodies are
  J7, J24, J25, J106 and J1101. Eight other jacks are Same Sky
  `SJ3-35053D`. The inventory treats five Qingpu nuts as optional on the
  bare fixture. Reconcile the 13 with the assembly owner before quoting
  that line in [#108](https://github.com/tahoma/t3k-diy-euro/issues/108).
  Do not infer cross-brand fit or add the first-power quantity again.
- The [Dev v1 socket list](dev-v1-purchasing-bom.md#dip-ic-sockets) shows
  the reverse problem. Order 27 sockets for a fully prepared fixture even
  though only 25 DIP ICs are fitted. U1701 and U1720 retain empty sockets.
  Count each selected dual-land passive once under the chosen population.
