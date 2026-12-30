# S27 · Mijn profiel · Taken

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Volunteer

**Route or context** — `/personal/tasks/`

## Layout

The tab strip precedes the Inzetbaar voor checkbox group. Opslaan sits above Naar overzicht and Toewijzingen.

## Behaviour

Select any subset of active task definitions in name order. Save independently of calendar edits. An empty selection is allowed. No available definitions removes the save form. A changed list requires reload. Retired references and existing assignments survive.

**Story references** — [UX-106](UX-106-view-my-volunteer-profile.md) · [UX-201](UX-201-maintain-task-eligibility.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [profile_tabs.html](../../../../src/templates/profile_tabs.html) · [profile_limit.html](../../../../src/templates/profile_limit.html) · [forms.py](../../../../src/volunteers/forms.py)

## Desktop

![Mijn profiel · Taken — desktop](../Wireframes/S27-tasks-desktop.svg)

## Mobile

![Mijn profiel · Taken — mobile](../Wireframes/S27-tasks-mobile.svg)

## Implementation screenshots

[Desktop](../Screenshots/S27-tasks-desktop.jpg) · [Mobile](../Screenshots/S27-tasks-mobile.jpg) (test accounts)
