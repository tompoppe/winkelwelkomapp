# S46 · Vrijwilliger vervangen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/{id}/tasks/{task}/{person}/replace/`

## Layout

The current staffing card precedes the candidate radios. Selecting one inserts the swap summary above Vervanging bevestigen.

## Behaviour

Selecting a candidate reveals the outgoing and incoming names and unchanged vacancy count. Confirm replaces the occupant in one operation. Repeated links for the outgoing person are handled together. Cancel preserves assignments.

**Story references** — [UX-502](UX-502-remove-or-replace-a-volunteer.md) · [UX-505](UX-505-review-assignment-conflicts.md) · [UX-501](UX-501-assign-a-volunteer-to-a-task.md)

**Implementation** — [edit.html](../../../../src/templates/planning/edit.html) · [views.py](../../../../src/planning/views.py)

## Desktop

![Vrijwilliger vervangen — desktop](../Wireframes/S46-replace-desktop.svg)

## Mobile

![Vrijwilliger vervangen — mobile](../Wireframes/S46-replace-mobile.svg)
