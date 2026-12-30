# S35 · Volledige planning · Coordinator

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator outside assistance

**Route or context** — `/planning/ or /personal/planning/`

## Layout

Activiteit toevoegen sits beside the heading. Scope and check controls precede filters, check status and the report link. The list adds warnings to the staffing columns. Expanded rows contain Beheren and a task table.

## Behaviour

Coordinators without the Volunteer role start here. Dual-role users reach this view through the full tab. Choose Maand, Activiteit or Periode. Activiteit replaces the month controls with a selector. Periode shows inclusive dates, a calendar and Tonen. Results refresh on load. The example expands one occurrence. Distinguish an empty period, no filter matches and an incomplete check. Management links depend on vacancies and occupants.

**Story references** — [UX-301](UX-301-create-an-activity.md) · [UX-302](UX-302-maintain-an-activity.md) · [UX-307](UX-307-view-activity-overview.md) · [UX-308](UX-308-delete-an-activity.md) · [UX-501](UX-501-assign-a-volunteer-to-a-task.md) · [UX-502](UX-502-remove-or-replace-a-volunteer.md) · [UX-503](UX-503-check-task-coverage-and-identify-shortages.md) · [UX-504](UX-504-check-availability-and-monthly-commitments.md) · [UX-505](UX-505-review-assignment-conflicts.md) · [UX-601](UX-601-generate-a-planning-report.md) · [UX-603](UX-603-consult-the-full-current-planning.md) · [UX-109](UX-109-apply-permissions-across-roles.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [overview.py](../../../../src/planning/overview.py) · [controls.html](../../../../src/templates/activities/controls.html) · [list.html](../../../../src/templates/activities/list.html) · [tasks.html](../../../../src/templates/activities/tasks.html)

## Desktop

![Volledige planning · Coordinator — desktop](../Wireframes/S35-planning-desktop.svg)

## Mobile

![Volledige planning · Coordinator — mobile](../Wireframes/S35-planning-mobile.svg)
