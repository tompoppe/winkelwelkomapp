# S40 · Activiteit beheren

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/{id}/`

## Layout

The name, description and interval precede the date action and task table. Terug naar planning and Activiteit verwijderen close the card.

## Behaviour

Beheren opens one dated occurrence. Show its description and interval above the task table. Include task descriptions, names of occupants, assigned versus required counts, shortfall and a staffing link per task. Assignment changes start in the expanded overview.

**Story references** — [UX-302](UX-302-maintain-an-activity.md) · [UX-304](UX-304-maintain-scheduled-dates.md) · [UX-305](UX-305-define-required-tasks.md) · [UX-306](UX-306-define-staffing-requirements.md) · [UX-307](UX-307-view-activity-overview.md) · [UX-308](UX-308-delete-an-activity.md) · [UX-301](UX-301-create-an-activity.md)

**Implementation** — [detail.html](../../../../src/templates/activities/detail.html) · [views.py](../../../../src/activities/views.py) · [tasks.html](../../../../src/templates/activities/tasks.html)

## Desktop

![Activiteit beheren — desktop](../Wireframes/S40-activity-desktop.svg)

## Mobile

![Activiteit beheren — mobile](../Wireframes/S40-activity-mobile.svg)
