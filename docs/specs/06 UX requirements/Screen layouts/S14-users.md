# S14 · Gebruikers

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Administrator

**Route or context** — `/users/`

## Layout

The registration queue link precedes the name and status list.

## Behaviour

Beheer opens the list of active accounts in name order. Each name opens account management. The queue link switches to pending registrations.

**Story references** — [UX-102](UX-102-reject-a-registration.md) · [UX-103](UX-103-delete-a-user-account.md) · [UX-104](UX-104-assign-a-role.md) · [UX-105](UX-105-remove-a-role.md)

**Implementation** — [users.html](../../../../src/templates/users.html) · [management_views.py](../../../../src/accounts/management_views.py)

## Desktop

![Gebruikers — desktop](../Wireframes/S14-users-desktop.svg)

## Mobile

![Gebruikers — mobile](../Wireframes/S14-users-mobile.svg)
