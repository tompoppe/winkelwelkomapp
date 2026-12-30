# S19 · Account verwijderen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Administrator

**Route or context** — `/users/{id}/delete/`

## Layout

The target and roles precede the permanent deletion warning. Annuleren comes before the destructive action.

## Behaviour

Without assignments, deletion releases the name and email. Cancel has initial focus. Self-deletion signs the user out. For the last Administrator the page shows an alert and Terug only.

**Story references** — [UX-103](UX-103-delete-a-user-account.md)

**Implementation** — [remove.html](../../../../src/templates/remove.html) · [management_views.py](../../../../src/accounts/management_views.py)

## Desktop

![Account verwijderen — desktop](../Wireframes/S19-delete-account-desktop.svg)

## Mobile

![Account verwijderen — mobile](../Wireframes/S19-delete-account-mobile.svg)
