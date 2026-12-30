# S03 · Wachtwoord vergeten?

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Public

**Route or context** — `/recover/`

## Layout

One E-mailadres field precedes Resetlink versturen and the return link.

## Behaviour

A valid email submission leads to the same mailbox response for known and unknown addresses. Only active approved accounts qualify for delivery.

**Story references** — [UX-112](UX-112-reset-my-password.md) · [UX-111](UX-111-log-in.md)

**Implementation** — [public.html](../../../../src/templates/public.html) · [views.py](../../../../src/accounts/views.py) · [forms.py](../../../../src/accounts/forms.py)

## Desktop

![Wachtwoord vergeten? — desktop](../Wireframes/S03-recover-desktop.svg)

## Mobile

![Wachtwoord vergeten? — mobile](../Wireframes/S03-recover-mobile.svg)
