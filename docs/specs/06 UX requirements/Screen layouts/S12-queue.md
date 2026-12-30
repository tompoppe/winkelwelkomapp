# S12 · Registraties

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Administrator

**Route or context** — `/registrations/`

## Layout

Beheer appears above Registraties. Alle gebruikers precedes the pending list or its empty message.

## Behaviour

List pending accounts by name and status. Select a name to review or switch to all users. An empty queue reads Geen openstaande registraties.

**Story references** — [UX-102](UX-102-reject-a-registration.md) · [UX-101](UX-101-create-my-account.md)

**Implementation** — [users.html](../../../../src/templates/users.html) · [management_views.py](../../../../src/accounts/management_views.py)

## Desktop

![Registraties — desktop](../Wireframes/S12-queue-desktop.svg)

## Mobile

![Registraties — mobile](../Wireframes/S12-queue-mobile.svg)
