# S45 · Vrijwilliger toewijzen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/{id}/tasks/{task}/assign/`

## Layout

A return link precedes the heading. Task, open count, interval and current occupants sit above the candidate list and actions.

## Behaviour

Open an unfilled task. List eligible current Volunteers by name, excluding occupants. Show availability, monthly days now and after selection, maximum and warnings per candidate. Choose one radio option. Full staffing, no eligible candidates and everyone already assigned have distinct messages.

**Story references** — [UX-501](UX-501-assign-a-volunteer-to-a-task.md) · [UX-503](UX-503-check-task-coverage-and-identify-shortages.md) · [UX-504](UX-504-check-availability-and-monthly-commitments.md) · [UX-505](UX-505-review-assignment-conflicts.md)

**Implementation** — [edit.html](../../../../src/templates/planning/edit.html) · [views.py](../../../../src/planning/views.py)

## Desktop

![Vrijwilliger toewijzen — desktop](../Wireframes/S45-assign-desktop.svg)

## Mobile

![Vrijwilliger toewijzen — mobile](../Wireframes/S45-assign-mobile.svg)
