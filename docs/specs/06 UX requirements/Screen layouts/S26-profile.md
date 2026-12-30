# S26 · Mijn profiel · Beschikbaarheid

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Volunteer

**Route or context** — `/profile/ or /personal/availability/`

## Layout

The tabs lead into a short instruction, calendar and adjacent monthly limit. Draft feedback and shared actions precede the profile footer.

## Behaviour

Mijn gegevens opens Beschikbaarheid. The calendar and monthly limit share one draft across months. Show saved maximum, distinct scheduled days and remaining, reached or exceeded status when a maximum exists. Toewijzingen opens the selected month. The calendar starts in the current Belgian month unless the link supplies another month. Changing months hides the previous figures while loading. A failed count or limit has its own retry. Clearing a saved maximum does not remove it. Use Maandlimiet verwijderen and save the draft.

**Story references** — [UX-106](UX-106-view-my-volunteer-profile.md) · [UX-201](UX-201-maintain-task-eligibility.md) · [UX-202](UX-202-maintain-monthly-commitment.md) · [UX-203](UX-203-view-monthly-assignment-comparison.md) · [UX-401](UX-401-register-available-dates.md) · [UX-402](UX-402-withdraw-available-dates.md) · [UX-604](UX-604-consult-my-current-assignments.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [profile_tabs.html](../../../../src/templates/profile_tabs.html) · [profile_limit.html](../../../../src/templates/profile_limit.html) · [forms.py](../../../../src/volunteers/forms.py)

## Desktop

![Mijn profiel · Beschikbaarheid — desktop](../Wireframes/S26-profile-desktop.svg)

## Mobile

![Mijn profiel · Beschikbaarheid — mobile](../Wireframes/S26-profile-mobile.svg)

## Implementation screenshots

[Desktop](../Screenshots/S26-profile-desktop.jpg) · [Mobile](../Screenshots/S26-profile-mobile.jpg) (test accounts)
