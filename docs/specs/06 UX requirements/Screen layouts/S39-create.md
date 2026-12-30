# S39 · Activiteit toevoegen · dates and tasks

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/add/?type={id}`

## Layout

The change-type link, source details and required tasks precede Datum en tijd. The calendar sits above start dates, paired time fields, overnight choice and actions.

## Behaviour

Review the type, description and configured task names, definitions and staffing. Select one or more starts across months or type comma-separated dates. All share local times and the overnight flag. Conflict or invalid input blocks the batch. Review configuration changes again. One saved occurrence opens management, multiple return to Planning.

**Story references** — [UX-301](UX-301-create-an-activity.md) · [UX-303](UX-303-schedule-activity-dates.md) · [UX-305](UX-305-define-required-tasks.md) · [UX-306](UX-306-define-staffing-requirements.md)

**Implementation** — [create.html](../../../../src/templates/activities/create.html) · [views.py](../../../../src/activities/views.py)

## Desktop

![Activiteit toevoegen · dates and tasks — desktop](../Wireframes/S39-create-desktop.svg)

## Mobile

![Activiteit toevoegen · dates and tasks — mobile](../Wireframes/S39-create-mobile.svg)
