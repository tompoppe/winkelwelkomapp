# S20 · Profiel anonimiseren

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Administrator

**Route or context** — `/users/{id}/delete/`

## Layout

The target and roles precede the assignment and identity consequences. Annuleren comes before Profiel anonimiseren.

## Behaviour

Existing assignments change the confirmation to anonymisation. Replace identifying details, reserve originals and retain assignments. Affected temporary reports become unavailable. The last Administrator is protected.

**Story references** — [UX-103](UX-103-delete-a-user-account.md) · [UX-602](UX-602-download-a-planning-report.md)

**Implementation** — [remove.html](../../../../src/templates/remove.html) · [management_views.py](../../../../src/accounts/management_views.py)

## Desktop

![Profiel anonimiseren — desktop](../Wireframes/S20-anonymise-desktop.svg)

## Mobile

![Profiel anonimiseren — mobile](../Wireframes/S20-anonymise-mobile.svg)
