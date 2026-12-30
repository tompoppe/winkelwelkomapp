# S11 · Geen toegang

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Access failure

**Route or context** — `Protected routes`

## Layout

The heading and a single return link replace the requested content.

## Behaviour

Denied requests can show a return link to Overzicht or, for a directory return, Terug naar Gebruikers. Missing profile targets can use this same layout.

**Story references** — [UX-109](UX-109-apply-permissions-across-roles.md) · [UX-107](UX-107-view-another-volunteers-profile.md) · [UX-110](UX-110-act-on-behalf-of-a-volunteer.md) · [UX-111](UX-111-log-in.md)

**Implementation** — [denied.html](../../../../src/templates/denied.html) · [access.py](../../../../src/accounts/access.py)

## Desktop

![Geen toegang — desktop](../Wireframes/S11-denied-desktop.svg)

## Mobile

![Geen toegang — mobile](../Wireframes/S11-denied-mobile.svg)
