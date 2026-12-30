# S36 · Volledige planning · period

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `Full planning with scope=range`

## Layout

The two dates and calendar sit below Weergave. The check button, filters and Tonen precede the submitted results.

## Behaviour

Changing either boundary hides previous results until submitted. The calendar follows the active boundary. Tonen applies the period to the list. Controleer planning opens the complete check for the chosen period.

**Story references** — [UX-503](UX-503-check-task-coverage-and-identify-shortages.md) · [UX-504](UX-504-check-availability-and-monthly-commitments.md) · [UX-603](UX-603-consult-the-full-current-planning.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [overview.py](../../../../src/planning/overview.py) · [controls.html](../../../../src/templates/activities/controls.html) · [list.html](../../../../src/templates/activities/list.html)

## Desktop

![Volledige planning · period — desktop](../Wireframes/S36-range-desktop.svg)

## Mobile

![Volledige planning · period — mobile](../Wireframes/S36-range-mobile.svg)
