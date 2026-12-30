# S21 · Last Administrator · account

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Administrator

**Route or context** — `/users/{id}/delete/`

## Layout

The target and roles remain above the blocking alert. Terug is the only content action.

## Behaviour

The last Administrator cannot be removed or anonymised. Return to management without a destructive action.

**Story references** — [UX-103](UX-103-delete-a-user-account.md)

**Implementation** — [remove.html](../../../../src/templates/remove.html) · [management_views.py](../../../../src/accounts/management_views.py)

## Desktop

![Last Administrator · account — desktop](../Wireframes/S21-blocked-desktop.svg)

## Mobile

![Last Administrator · account — mobile](../Wireframes/S21-blocked-mobile.svg)
