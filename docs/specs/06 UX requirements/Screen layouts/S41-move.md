# S41 · Datum en tijd wijzigen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/{id}/dates/`

## Layout

Huidig shows the existing interval. Start and Einde each group a date and time above Opslaan and Annuleren.

## Behaviour

Review the current interval. Edit separate local start and end dates and times for this occurrence. Errors keep the form open. Saving preserves its tasks and assignments. Cancel returns to the date link.

**Story references** — [UX-302](UX-302-maintain-an-activity.md) · [UX-304](UX-304-maintain-scheduled-dates.md)

**Implementation** — [edit.html](../../../../src/templates/activities/edit.html) · [views.py](../../../../src/activities/views.py)

## Desktop

![Datum en tijd wijzigen — desktop](../Wireframes/S41-move-desktop.svg)

## Mobile

![Datum en tijd wijzigen — mobile](../Wireframes/S41-move-mobile.svg)
