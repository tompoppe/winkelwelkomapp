# S31 · Mijn planning

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Volunteer

**Route or context** — `/planning/ or /personal/assignments/`

## Layout

Month navigation follows the tabs. The days and maximum summary precedes rows for date, time, activity and personal task. Team details open below each group.

## Behaviour

Default for Volunteers including those who coordinate. Group tasks by occurrence. The summary retains each personal task when collapsed. Expand to see everyone’s staffing. The monthly total counts distinct Belgian start dates and distinguishes zero from no maximum. A month without work shows a personal empty message.

**Story references** — [UX-604](UX-604-consult-my-current-assignments.md) · [UX-603](UX-603-consult-the-full-current-planning.md) · [UX-203](UX-203-view-monthly-assignment-comparison.md) · [UX-106](UX-106-view-my-volunteer-profile.md) · [UX-111](UX-111-log-in.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [overview.py](../../../../src/planning/overview.py) · [personal.html](../../../../src/templates/planning/personal.html) · [controls.html](../../../../src/templates/activities/controls.html)

## Desktop

![Mijn planning — desktop](../Wireframes/S31-personal-desktop.svg)

## Mobile

![Mijn planning — mobile](../Wireframes/S31-personal-mobile.svg)
