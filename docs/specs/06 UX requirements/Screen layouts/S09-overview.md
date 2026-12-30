# S09 · Overzicht

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — All signed-in users

**Route or context** — `/overview/`

## Layout

The greeting precedes the card grid. Mijn gegevens, Planning, Gebruikers and Beheer retain this reading order when stacked.

## Behaviour

Use the signed-in name in the heading. Cards follow the user’s combined grants. The directory card is shared. Only Coordinators get the registration shortcut there. The illustration combines all three roles.

**Story references** — [UX-109](UX-109-apply-permissions-across-roles.md) · [UX-111](UX-111-log-in.md) · [UX-101](UX-101-create-my-account.md) · [UX-106](UX-106-view-my-volunteer-profile.md) · [UX-107](UX-107-view-another-volunteers-profile.md) · [UX-604](UX-604-consult-my-current-assignments.md)

**Implementation** — [overview.html](../../../../src/templates/overview.html) · [views.py](../../../../src/accounts/views.py)

## Desktop

![Overzicht — desktop](../Wireframes/S09-overview-desktop.svg)

## Mobile

![Overzicht — mobile](../Wireframes/S09-overview-mobile.svg)
