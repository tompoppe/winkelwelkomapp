# S18 · Last Administrator · role

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Administrator

**Route or context** — `/users/{id}/remove/Administrator/`

## Layout

The last-Administrator alert replaces the normal access summary. A disabled button precedes Annuleren.

## Behaviour

Show the reason and disable removal until another Administrator exists. Cancel returns to the selected account.

**Story references** — [UX-105](UX-105-remove-a-role.md)

**Implementation** — [manage.html](../../../../src/templates/manage.html) · [management_views.py](../../../../src/accounts/management_views.py)

## Desktop

![Last Administrator · role — desktop](../Wireframes/S18-blocked-role-desktop.svg)

## Mobile

![Last Administrator · role — mobile](../Wireframes/S18-blocked-role-mobile.svg)
