# Design decision records

Accepted user requirements live in [requirements](../requirements.md), including seven shared
pot/CV pairs, true left/right stereo, and two bypass paths. They do not require an invented
architecture decision record to become valid product requirements.

No technical architecture decision records have been accepted yet. Numeric CV/audio limits,
override truth tables, processing profiles, preset count, display technology, SD inclusion and the
final pin/power/panel design remain work in the [roadmap](../roadmap.md).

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
