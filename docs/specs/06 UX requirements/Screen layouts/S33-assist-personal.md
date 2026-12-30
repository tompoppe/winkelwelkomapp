# S33 · Assistance · personal planning

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator assisting a Volunteer

**Route or context** — `/assist/{id}/assignments/`

## Layout

The assistance banner and named title precede the four section links. The month selector, days and maximum precede the task groups.

## Behaviour

Toewijzingen shows the selected person’s monthly assignments and maximum. The heading and empty state name the Volunteer. Expand a group to consult the team. The task column reads Taak. Both schedules stay read-only.

**Story references** — [UX-604](UX-604-consult-my-current-assignments.md) · [UX-110](UX-110-act-on-behalf-of-a-volunteer.md) · [UX-403](UX-403-maintain-availability-for-a-volunteer.md) · [UX-203](UX-203-view-monthly-assignment-comparison.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [overview.py](../../../../src/planning/overview.py) · [personal.html](../../../../src/templates/planning/personal.html) · [controls.html](../../../../src/templates/activities/controls.html)

## Desktop

![Assistance · personal planning — desktop](../Wireframes/S33-assist-personal-desktop.svg)

## Mobile

![Assistance · personal planning — mobile](../Wireframes/S33-assist-personal-mobile.svg)
