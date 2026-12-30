# S42 · Bezetting wijzigen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/{id}/tasks/{task}/`

## Layout

The current interval and assigned count precede the numeric requirement. Nog nodig updates above the action row.

## Behaviour

Show filled positions, any repeated Volunteer and a live remaining count. Require a positive integer at least equal to the number already staffed. Save changes only this task on this occurrence. Return to its row.

**Story references** — [UX-302](UX-302-maintain-an-activity.md) · [UX-306](UX-306-define-staffing-requirements.md) · [UX-503](UX-503-check-task-coverage-and-identify-shortages.md)

**Implementation** — [edit.html](../../../../src/templates/activities/edit.html) · [views.py](../../../../src/activities/views.py)

## Desktop

![Bezetting wijzigen — desktop](../Wireframes/S42-staff-desktop.svg)

## Mobile

![Bezetting wijzigen — mobile](../Wireframes/S42-staff-mobile.svg)
