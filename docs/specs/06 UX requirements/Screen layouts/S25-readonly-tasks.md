# S25 · Volunteer profile · read-only tasks

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Directory users

**Route or context** — `/volunteers/{id}/?tab=tasks`

## Layout

The name and tab strip precede the disabled Inzetbaar voor group. Assistance and return links remain below the choices.

## Behaviour

Display current task choices as disabled checkboxes. Keep the month across tabs. Distinguish an empty selection, no available tasks and a failed load. Assistance opens the same tab for a current Volunteer.

**Story references** — [UX-107](UX-107-view-another-volunteers-profile.md) · [UX-110](UX-110-act-on-behalf-of-a-volunteer.md) · [UX-201](UX-201-maintain-task-eligibility.md)

**Implementation** — [profile.html](../../../../src/templates/profile.html) · [views.py](../../../../src/volunteers/views.py) · [profile_calendar.html](../../../../src/templates/profile_calendar.html) · [profile_tabs.html](../../../../src/templates/profile_tabs.html)

## Desktop

![Volunteer profile · read-only tasks — desktop](../Wireframes/S25-readonly-tasks-desktop.svg)

## Mobile

![Volunteer profile · read-only tasks — mobile](../Wireframes/S25-readonly-tasks-mobile.svg)

## Implementation screenshots

[Desktop](../Screenshots/S25-readonly-tasks-desktop.jpg) · [Mobile](../Screenshots/S25-readonly-tasks-mobile.jpg) (test accounts)
