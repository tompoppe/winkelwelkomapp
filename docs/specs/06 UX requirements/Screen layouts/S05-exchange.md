# S05 · Wachtwoord opnieuw instellen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Public

**Route or context** — `/reset/`

## Layout

The card contains the link-check action. The token field is hidden.

## Behaviour

The reset link carries a fragment. JavaScript removes it from the visible URL and submits it automatically. The form shows Link controleren during this transition.

**Story references** — [UX-112](UX-112-reset-my-password.md)

**Implementation** — [public.html](../../../../src/templates/public.html) · [views.py](../../../../src/accounts/views.py) · [forms.py](../../../../src/accounts/forms.py)

## Desktop

![Wachtwoord opnieuw instellen — desktop](../Wireframes/S05-exchange-desktop.svg)

## Mobile

![Wachtwoord opnieuw instellen — mobile](../Wireframes/S05-exchange-mobile.svg)
