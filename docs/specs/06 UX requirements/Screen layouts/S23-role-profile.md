# S23 · Coordinator and Administrator profiles

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Directory users

**Route or context** — `/volunteers/coordinator/{id}/ or /volunteers/administrator/{id}/`

## Layout

The role appears in the title. A read-only name and Alle gebruikers occupy the card.

## Behaviour

Coordinator and Administrator links use the same name-only layout with the role in the heading. Check current membership on every visit. A missing profile or removed role shows Profiel niet beschikbaar with retry and a return link. The Administrator variant uses Profiel · Beheerder.

**Story references** — [UX-107](UX-107-view-another-volunteers-profile.md) · [UX-105](UX-105-remove-a-role.md)

**Implementation** — [profile.html](../../../../src/templates/profile.html) · [views.py](../../../../src/volunteers/views.py)

## Desktop

![Coordinator and Administrator profiles — desktop](../Wireframes/S23-role-profile-desktop.svg)

## Mobile

![Coordinator and Administrator profiles — mobile](../Wireframes/S23-role-profile-mobile.svg)
