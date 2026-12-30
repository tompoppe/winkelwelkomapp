# S15 · Account management

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Administrator

**Route or context** — `/users/{id}/`

## Layout

The name heads the page. Status and Huidige rollen come before role actions, the list return and account removal.

## Behaviour

Show the selected name, status and current roles. Approved accounts have one add or remove link per role. Pending accounts link to registration review. Account removal opens a consequence review.

**Story references** — [UX-102](UX-102-reject-a-registration.md) · [UX-103](UX-103-delete-a-user-account.md) · [UX-104](UX-104-assign-a-role.md) · [UX-105](UX-105-remove-a-role.md) · [UX-109](UX-109-apply-permissions-across-roles.md)

**Implementation** — [manage.html](../../../../src/templates/manage.html) · [management_views.py](../../../../src/accounts/management_views.py)

## Desktop

![Account management — desktop](../Wireframes/S15-manage-desktop.svg)

## Mobile

![Account management — mobile](../Wireframes/S15-manage-mobile.svg)
