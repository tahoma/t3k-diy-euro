# Eurorack prototype fabrication waves

Build the standalone Dev v1 first, then the processor-mated Dev v2 and shared Processor v1, then 8 HP euT3K Mono, and finally 10 HP euT3Ks Stereo. Use findings from the bench and each assembled wave to revise every affected design before committing its next build. Build only the board revisions needed for each wave.

Keep schematics, layout, mechanical checks, and fabrication-package preparation moving in parallel. Complete design tasks when their drawings, analyses, checks, and test plans are reviewable. Keep powered and assembled-hardware checks in their own issues. The sequence applies to fabrication and assembly decisions. Each purchase requires separate authorization. [Roadmap](roadmap.md) · [Architecture](architecture.md)

## Before the first fabrication wave

Before fabricating Dev v1, verify that Processing, Mono and Stereo can be
assembled in prototype quantities. Reconcile all fitted references and loose
hardware to exact order codes and small-quantity sources. Give the display,
PROG assembly, Seed socket, board mates, controls and fasteners a documented
mechanical fit and assembly sequence. Review the selected product circuit and
part mapping into Dev v1 and regenerate its fabrication and purchasing files
from that version. This is a design and procurement check ahead of the first
build. The later waves still use Dev v1 measurements to refine the product.
[Sourcing audit](retail-sourcing-audit.md) · [Dev v1 design #108](https://github.com/tahoma/t3k-diy-euro/issues/108)

Review changes against the [native product floorplan](board-mockups.md#native-product-placement)
and [bottom-PROG stack](usb-c-adapter.md#shared-mechanical-placement-and-seating).
Recheck placement and clearances in #35 and update [routing in #36](https://github.com/tahoma/t3k-diy-euro/issues/36)
when a part or mounting change affects the stack.

## 1. Standalone Dev v1

Hold Dev v1 fabrication until the product-matched display and SEL.CV changes, selectable ADC pull-downs, and a fresh fabrication package pass review in [#108](https://github.com/tahoma/t3k-diy-euro/issues/108). Review the matching BOM, DRC/ERC dispositions and first-power plan with that package. In [#109](https://github.com/tahoma/t3k-diy-euro/issues/109), check current-limited rails, VIN isolation and USB backfeed, then demonstrate stock left audio and onboard USB with the existing four-slot bank and updater. Hand that baseline to [#95](https://github.com/tahoma/t3k-diy-euro/issues/95) for the first encoder firmware iteration. Exercise CV, bypass, and right audio in isolated stages, and carry the measurements and any resulting circuit changes into Dev v2, Processor v1, Mono v1, and Stereo v1. [First-power plan](dev-v1-bringup.md)

## 2. Dev v2 and shared Processor v1

Before ordering the pair, incorporate Dev v1 findings that affect the build and review the common mapping, orientation, spacing, and assembly plan for the three mates. The Dev v2 project still carries the two-connector bench layout. Carry the product pin map, mirrored mechanical datums and fastened support into the fixture in [#112](https://github.com/tahoma/t3k-diy-euro/issues/112). The passive mating coupon can proceed independently of Dev v1. Bring its continuity, engagement, and clearance evidence into the mated-stack review. Use the powered pair to qualify connector drop, reference shift, crosstalk, ADC behavior, and power/USB coexistence for the later product builds. [Coupon design #110](https://github.com/tahoma/t3k-diy-euro/issues/110) · [Coupon measurements #111](https://github.com/tahoma/t3k-diy-euro/issues/111) · [Physical build #128](https://github.com/tahoma/t3k-diy-euro/issues/128) · [Dev v2 fixture](dev-v2-mated-fixture.md)

Mate Dev v2 to the shared Processing v1 design under
[ADR 0011](decisions/0011-single-product-v1-layouts.md). The product layout targets one
SMT assembly face per PCB with through-hole mating hardware. Record the actual audio
and bypass order codes, solder access and rework on each assembled pair. Repeat the
audio headroom, noise and loaded stability checks and the bypass thresholds,
1 ms gate capture and transition timing. When protected CV is populated,
repeat ADC acquisition, leakage and power-off checks with the mated PCB and
rails. These measurements qualify the package and layout used for the
product. Use the shared product part and circuit on Dev v1 where the package
fits, with justified package exceptions recorded before fabrication.
[Two-board placement and service clearances](two-board-cv-feasibility.md)

## 3. euT3K Mono v1

Apply the mated bench findings before ordering the 8 HP stack and faceplate. Build a revised Dev or Processor board with this wave if those findings require it. On the assembled Mono, verify left audio, rack power and USB, front-panel fit and access, and four-slot encoder operation with the existing bank and updater. Mono is the hardware MVP. Use the product workflow to review the exact fabrication package, identify the assembled lot, and record measured bring-up separately. [Package review #37](https://github.com/tahoma/t3k-diy-euro/issues/37) · [Assembly #38](https://github.com/tahoma/t3k-diy-euro/issues/38) · [Powered Mono smoke #129](https://github.com/tahoma/t3k-diy-euro/issues/129)

## 4. euT3Ks Stereo v1

Apply Mono and bench findings before ordering the 10 HP stack. Include further Dev or Processor re-spins where the evidence warrants them. Use the measured stereo profiles to settle any design implications before the build. On assembled Stereo hardware, verify both audio paths, per-channel bypass, and the shared controls against the [electrical interface](interfaces.md). [Stereo DSP qualification #4](https://github.com/tahoma/t3k-diy-euro/issues/4) · [Stereo fabrication #130](https://github.com/tahoma/t3k-diy-euro/issues/130) · [Bring-up #39](https://github.com/tahoma/t3k-diy-euro/issues/39)

Before ordering each wave, identify the reviewed source and fabrication package, BOM and stuffing options, and evidence from preceding builds that affects the proposed hardware. Record the decision to proceed or hold. If a measurement is missing or a failure could change that build, record the affected board, the required evidence, and the issue that owns it. Continue independent design work while it is resolved.

For the product fabrication package, regenerate the [FR-4 faceplate plots](../../hardware/eurorack/front-panels/README.md)
and [single-face stencil Gerbers](../../hardware/eurorack/stencils/README.md)
from the reviewed sources. Confirm the stock hardware cutouts and mask coverage on the faceplates
and through-hole aperture exclusion on the stencils before ordering.

## Circuit-board assembly legends

Use top silkscreen on Dev v1 for component references, pin 1 and polarity
where they guide assembly, and readable names by probes, shunts and
external connectors used at the bench. Put the board name and a light,
uninterrupted field for a fine-tip permanent-marker serial on an area
accessible with Seed3, controls and shunts installed. Check the assembled
view and a 1:1 print for readability. Keep the entire printed reference
outside the assembly-face courtyards, including its own footprint and
either stuffing option. Account for installed bodies that extend beyond
the courtyard, such as the Seed3 over its socket rows. Review the
solder-mask-subtracted silkscreen export for clipped characters and
confirm the writable ink finish on the first bare board.

For Processor v1, euT3K Mono v1 and euT3Ks Stereo v1, start with a
single legend side. Keep the design free to use both sides when a
back-side mark materially helps hand assembly, polarity checks, mating
or service after stacking. Compare quotes for one or two legend sides
before selecting the fabrication options. The legend sides and SMT
assembly sides are independent choices.
