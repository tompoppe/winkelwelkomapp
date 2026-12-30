# S24 · Volunteer profile · read-only calendar

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Directory users

**Route or context** — `/volunteers/{id}/`

## Layout

The name precedes the tab strip. Month navigation, date grid, legend and selection count sit beside the limit panel. Assistance and return links follow.

## Behaviour

Browse months with the arrows. Dates are disabled and the count follows the legend. All viewers can see saved selections and the read-only maximum. Only viewers with Planning access see the comparison. Only Coordinators see Vrijwilliger helpen. An invalid month offers Huidige maand.

**Story references** — [UX-107](UX-107-view-another-volunteers-profile.md) · [UX-110](UX-110-act-on-behalf-of-a-volunteer.md) · [UX-203](UX-203-view-monthly-assignment-comparison.md) · [UX-403](UX-403-maintain-availability-for-a-volunteer.md)

**Implementation** — [profile.html](../../../../src/templates/profile.html) · [views.py](../../../../src/volunteers/views.py) · [profile_calendar.html](../../../../src/templates/profile_calendar.html) · [profile_tabs.html](../../../../src/templates/profile_tabs.html)

## Desktop

![Volunteer profile · read-only calendar — desktop](../Wireframes/S24-readonly-desktop.svg)

## Mobile

![Volunteer profile · read-only calendar — mobile](../Wireframes/S24-readonly-mobile.svg)

## Implementation screenshots

[Desktop](../Screenshots/S24-readonly-desktop.jpg) · [Mobile](../Screenshots/S24-readonly-mobile.jpg) (test accounts)
