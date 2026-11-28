# Design decision records

Accepted user requirements live in [requirements](../requirements.md), including seven shared
pot/CV pairs, true left/right stereo, and two bypass paths. They do not require an invented
architecture decision record to become valid product requirements.

## Current records

| Record | Status | Binding scope |
| --- | --- | --- |
| [0001 — Stereo control and audio behavior contract](0001-stereo-ux-contract.md) | Accepted | Per-channel held-gate priority; LEFT/MONO input normaling; separate EQ/NAM/convolver histories with a linked noise gate across processing channels; parameter-independent dry bypass; all seven CV replacement/current-pot returns; live-source startup, dry initial fallback, last-working-preset retention and coherent publication of the latest stable request; LEDs lit while processing and bounded temporary dry preparation/handoff with recovery. |

ADR 0001 records the user's accepted UX choices summarized above.
Numeric CV/audio and gate electrical limits, settling and handoff bounds, safe publication, processing
profiles, preset count, display technology, SD inclusion and final pin/power/panel design remain
work in the [roadmap](../roadmap.md).

## Record a decision

Use [the template](template.md) for a decision that changes an implementation contract. Create a
short `NNNN-descriptive-name.md` file, link its owning GitHub issue, and clearly mark it proposed,
accepted, superseded, or rejected. A proposal does not assign a pin or change product scope.

A useful record states the problem and constraints, alternatives, evidence/revisions and known
uncertainties, the decision and rationale, consequences/tradeoffs, and the acceptance/documents it
changes. Include measurable evidence for electrical or performance choices. Preserve superseded
records and link their replacements so later sessions can understand why the contract changed.

When a decision is accepted, update the affected requirements/interfaces/architecture and issue
acceptance criteria together. Keep moving execution order in the roadmap and native GitHub blocker
relationships, rather than encoding a schedule into every decision or work item.
