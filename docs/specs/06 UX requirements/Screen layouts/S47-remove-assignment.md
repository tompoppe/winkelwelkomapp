# S47 · Toewijzing verwijderen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/{id}/tasks/{task}/{person}/remove/`

## Layout

The staffing card precedes the named removal question and projected vacancies. Verwijderen and Annuleren follow.

## Behaviour

Review the projected shortfall. If the person is listed multiple times for this task, explain that all their duplicate links will go. Keep other occupants. Return to the original review with refreshed counts.

**Story references** — [UX-502](UX-502-remove-or-replace-a-volunteer.md) · [UX-505](UX-505-review-assignment-conflicts.md) · [UX-503](UX-503-check-task-coverage-and-identify-shortages.md)

**Implementation** — [edit.html](../../../../src/templates/planning/edit.html) · [views.py](../../../../src/planning/views.py)

## Desktop

![Toewijzing verwijderen — desktop](../Wireframes/S47-remove-assignment-desktop.svg)

## Mobile

![Toewijzing verwijderen — mobile](../Wireframes/S47-remove-assignment-mobile.svg)
