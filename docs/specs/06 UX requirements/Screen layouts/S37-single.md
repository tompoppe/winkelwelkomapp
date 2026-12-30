# S37 · Volledige planning · one activity

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `Full planning with scope=activity`

## Layout

The occurrence selector replaces month navigation. The check button and filters remain above the results.

## Behaviour

Switching to Activiteit focuses the occurrence selector. Options show the name and interval. Selecting one submits immediately. An invalid selection asks for an existing activity. The check covers that occurrence and relevant related assignments.

**Story references** — [UX-503](UX-503-check-task-coverage-and-identify-shortages.md) · [UX-504](UX-504-check-availability-and-monthly-commitments.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [overview.py](../../../../src/planning/overview.py) · [controls.html](../../../../src/templates/activities/controls.html) · [list.html](../../../../src/templates/activities/list.html)

## Desktop

![Volledige planning · one activity — desktop](../Wireframes/S37-single-desktop.svg)

## Mobile

![Volledige planning · one activity — mobile](../Wireframes/S37-single-mobile.svg)
