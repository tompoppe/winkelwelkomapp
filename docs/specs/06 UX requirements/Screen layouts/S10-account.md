# S10 · Mijn account

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Signed-in account

**Route or context** — `/account/`

## Layout

A definition list pairs Naam, E-mailadres and Rollen with their values. Naar overzicht follows the list.

## Behaviour

Open the name disclosure in the header. Read the current user’s name, login email and role labels. Even during assistance these details belong to the signed-in user. The only content action returns to Overzicht.

**Story references** — [UX-108](UX-108-view-my-account-details.md) · [UX-109](UX-109-apply-permissions-across-roles.md)

**Implementation** — [account.html](../../../../src/templates/account.html) · [views.py](../../../../src/accounts/views.py)

## Desktop

![Mijn account — desktop](../Wireframes/S10-account-desktop.svg)

## Mobile

![Mijn account — mobile](../Wireframes/S10-account-mobile.svg)
