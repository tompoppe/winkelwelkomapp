# S22 · Gebruikers zoeken

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Directory users

**Route or context** — `/volunteers/`

## Layout

The search label and field precede Zoeken and Filter wissen. The result list pairs each name with its applicable role links.

## Behaviour

Search other active accounts by part of a name. Show current role links beside each name. A person without roles is still listed. No matches gives Geen gebruikers gevonden. Returning from a profile restores the query and link focus.

**Story references** — [UX-107](UX-107-view-another-volunteers-profile.md) · [UX-110](UX-110-act-on-behalf-of-a-volunteer.md) · [UX-403](UX-403-maintain-availability-for-a-volunteer.md) · [UX-105](UX-105-remove-a-role.md)

**Implementation** — [directory.html](../../../../src/templates/directory.html) · [views.py](../../../../src/volunteers/views.py)

## Desktop

![Gebruikers zoeken — desktop](../Wireframes/S22-directory-desktop.svg)

## Mobile

![Gebruikers zoeken — mobile](../Wireframes/S22-directory-mobile.svg)
