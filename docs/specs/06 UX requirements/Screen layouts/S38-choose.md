# S38 · Activiteit toevoegen · choose type

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/add/`

## Layout

The type selector and Taken bekijken appear before Annuleren. A configuration alert appears above the selector when needed.

## Behaviour

Choose a type by name and description. Taken bekijken opens its configured tasks. If none exist, show Geen activiteitstypes beschikbaar. Configuration problems appear above the selection. Cancel restores the overview.

**Story references** — [UX-301](UX-301-create-an-activity.md) · [UX-303](UX-303-schedule-activity-dates.md) · [UX-305](UX-305-define-required-tasks.md)

**Implementation** — [create.html](../../../../src/templates/activities/create.html) · [views.py](../../../../src/activities/views.py)

## Desktop

![Activiteit toevoegen · choose type — desktop](../Wireframes/S38-choose-desktop.svg)

## Mobile

![Activiteit toevoegen · choose type — mobile](../Wireframes/S38-choose-mobile.svg)
