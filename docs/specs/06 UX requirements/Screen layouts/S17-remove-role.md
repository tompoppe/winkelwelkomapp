# S17 · Rol verwijderen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Administrator

**Route or context** — `/users/{id}/remove/{role}/`

## Layout

The account summary precedes Te verwijderen rol, remaining roles, consequences and the final actions.

## Behaviour

Review remaining roles, self-removal and loss of login when applicable. Block removal of the last Administrator. Removing Volunteer preserves profile and assignments while hiding the role link. Losing account management access can redirect to overview or login.

**Story references** — [UX-105](UX-105-remove-a-role.md) · [UX-109](UX-109-apply-permissions-across-roles.md) · [UX-107](UX-107-view-another-volunteers-profile.md)

**Implementation** — [manage.html](../../../../src/templates/manage.html) · [management_views.py](../../../../src/accounts/management_views.py)

## Desktop

![Rol verwijderen — desktop](../Wireframes/S17-remove-role-desktop.svg)

## Mobile

![Rol verwijderen — mobile](../Wireframes/S17-remove-role-mobile.svg)
