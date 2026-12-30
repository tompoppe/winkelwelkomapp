# S06 · Nieuw wachtwoord kiezen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Public

**Route or context** — `/reset/`

## Layout

Two password fields precede Wachtwoord opslaan and the return link.

## Behaviour

Validate the new password and matching repeat field. Check the link again on submission. Invalid fields stay on this form. A successful save leads to Wachtwoord gewijzigd.

**Story references** — [UX-112](UX-112-reset-my-password.md)

**Implementation** — [public.html](../../../../src/templates/public.html) · [views.py](../../../../src/accounts/views.py) · [forms.py](../../../../src/accounts/forms.py)

## Desktop

![Nieuw wachtwoord kiezen — desktop](../Wireframes/S06-reset-desktop.svg)

## Mobile

![Nieuw wachtwoord kiezen — mobile](../Wireframes/S06-reset-mobile.svg)
