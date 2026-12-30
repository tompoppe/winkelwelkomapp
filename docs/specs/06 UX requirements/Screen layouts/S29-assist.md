# S29 · Assistance · Beschikbaarheid

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Coordinator assisting a Volunteer

**Route or context** — `/assist/{id}/availability/`

## Layout

The banner and target name precede the profile tabs. The calendar and limit share a single action row above the three footer links.

## Behaviour

Enter from the read-only profile. The banner identifies the target and links to the directory to switch or stop. Apply the same draft rules to this person only. Planning and Toewijzingen lead to read-only schedules for this context.

**Story references** — [UX-110](UX-110-act-on-behalf-of-a-volunteer.md) · [UX-403](UX-403-maintain-availability-for-a-volunteer.md) · [UX-401](UX-401-register-available-dates.md) · [UX-402](UX-402-withdraw-available-dates.md) · [UX-202](UX-202-maintain-monthly-commitment.md) · [UX-203](UX-203-view-monthly-assignment-comparison.md)

**Implementation** — [work.html](../../../../src/templates/work.html) · [views.py](../../../../src/volunteers/views.py) · [profile_tabs.html](../../../../src/templates/profile_tabs.html) · [profile_limit.html](../../../../src/templates/profile_limit.html) · [forms.py](../../../../src/volunteers/forms.py)

## Desktop

![Assistance · Beschikbaarheid — desktop](../Wireframes/S29-assist-desktop.svg)

## Mobile

![Assistance · Beschikbaarheid — mobile](../Wireframes/S29-assist-mobile.svg)

## Implementation screenshots

[Desktop](../Screenshots/S29-assist-desktop.jpg) · [Mobile](../Screenshots/S29-assist-mobile.jpg) (test accounts)
