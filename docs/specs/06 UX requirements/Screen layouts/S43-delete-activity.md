# S43 · Activiteit verwijderen?

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/{id}/delete/`

## Layout

The question heads the page. Name, interval and consequences precede Annuleren and Activiteit verwijderen.

## Behaviour

Review the named occurrence and interval. Cancel has initial focus and returns to detail. Confirm removes that occurrence, its tasks and assignments together and returns to Planning. Other starts from the same batch survive.

**Story references** — [UX-308](UX-308-delete-an-activity.md) · [UX-302](UX-302-maintain-an-activity.md)

**Implementation** — [delete.html](../../../../src/templates/activities/delete.html) · [views.py](../../../../src/activities/views.py)

## Desktop

![Activiteit verwijderen? — desktop](../Wireframes/S43-delete-activity-desktop.svg)

## Mobile

![Activiteit verwijderen? — mobile](../Wireframes/S43-delete-activity-mobile.svg)
