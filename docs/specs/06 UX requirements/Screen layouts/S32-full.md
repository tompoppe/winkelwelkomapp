# S32 · Volledige planning · Volunteer

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Volunteer

**Route or context** — `/personal/planning/`

## Layout

Month navigation and filters precede the fold controls. Each occurrence gives name, date, time, occupancy and vacancies. Totals follow the final disclosure.

## Behaviour

Volunteer view. Filter by activity type and open positions. Emphasise the user’s occurrences and mark their name with (ik). Expand to read task coverage and colleagues. No management or check controls. Return to the profile with the selected month.

**Story references** — [UX-603](UX-603-consult-the-full-current-planning.md) · [UX-604](UX-604-consult-my-current-assignments.md) · [UX-307](UX-307-view-activity-overview.md) · [UX-503](UX-503-check-task-coverage-and-identify-shortages.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [overview.py](../../../../src/planning/overview.py) · [controls.html](../../../../src/templates/activities/controls.html) · [list.html](../../../../src/templates/activities/list.html) · [tasks.html](../../../../src/templates/activities/tasks.html)

## Desktop

![Volledige planning · Volunteer — desktop](../Wireframes/S32-full-desktop.svg)

## Mobile

![Volledige planning · Volunteer — mobile](../Wireframes/S32-full-mobile.svg)
