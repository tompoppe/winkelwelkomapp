# S49 · Waarschuwingen bij activiteit

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `Full planning with check and focus_activity`

## Layout

The occurrence and interval replace the general scope summary. Counts and a link to all results precede the warning groups.

## Behaviour

Follow a nonzero activity count. Show only warnings involving that occurrence, with categories expanded. Link back to all results for the scope. A changed schedule can replace earlier counts with a status message.

**Story references** — [UX-505](UX-505-review-assignment-conflicts.md) · [UX-504](UX-504-check-availability-and-monthly-commitments.md) · [UX-503](UX-503-check-task-coverage-and-identify-shortages.md)

**Implementation** — [results.html](../../../../src/templates/planning/results.html) · [views.py](../../../../src/volunteers/views.py) · [overview.py](../../../../src/planning/overview.py) · [categories.html](../../../../src/templates/planning/categories.html)

## Desktop

![Waarschuwingen bij activiteit — desktop](../Wireframes/S49-activity-warnings-desktop.svg)

## Mobile

![Waarschuwingen bij activiteit — mobile](../Wireframes/S49-activity-warnings-mobile.svg)
