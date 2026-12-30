# S34 · Assistance · full planning

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator assisting a Volunteer

**Route or context** — `/assist/{id}/planning/`

## Layout

The banner and four section links precede the monthly filters. Highlighted occurrence rows expand to show the selected person among the occupants.

## Behaviour

Open Planning in assistance. Keep the banner and highlight Bo’s assignments in this example. The person’s name replaces the personal cue. Filters and disclosures remain available. Checking, changes and reports are absent.

**Story references** — [UX-603](UX-603-consult-the-full-current-planning.md) · [UX-604](UX-604-consult-my-current-assignments.md) · [UX-110](UX-110-act-on-behalf-of-a-volunteer.md) · [UX-403](UX-403-maintain-availability-for-a-volunteer.md) · [UX-307](UX-307-view-activity-overview.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [overview.py](../../../../src/planning/overview.py) · [controls.html](../../../../src/templates/activities/controls.html) · [list.html](../../../../src/templates/activities/list.html)

## Desktop

![Assistance · full planning — desktop](../Wireframes/S34-assist-full-desktop.svg)

## Mobile

![Assistance · full planning — mobile](../Wireframes/S34-assist-full-mobile.svg)
