# S16 · Rol toevoegen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Administrator

**Route or context** — `/users/{id}/add/{role}/`

## Layout

The account summary precedes Nieuwe rol, contextual information, access gained and the submit and cancel controls.

## Behaviour

Review the role and added access. The first role enables login. A new Volunteer starts without a monthly limit or eligible tasks. Reassignment reuses the saved profile. Cancel returns to the account.

**Story references** — [UX-104](UX-104-assign-a-role.md) · [UX-109](UX-109-apply-permissions-across-roles.md)

**Implementation** — [manage.html](../../../../src/templates/manage.html) · [management_views.py](../../../../src/accounts/management_views.py)

## Desktop

![Rol toevoegen — desktop](../Wireframes/S16-add-role-desktop.svg)

## Mobile

![Rol toevoegen — mobile](../Wireframes/S16-add-role-mobile.svg)
