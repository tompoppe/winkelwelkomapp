# S07 · Deze link is ongeldig of verlopen.

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Public

**Route or context** — `/reset/`

## Layout

The error is the heading. The recovery link comes before the return link.

## Behaviour

A missing, invalid, used or expired token leads here. The link must be less than 24 hours old. Start another request or return to sign-in.

**Story references** — [UX-112](UX-112-reset-my-password.md)

**Implementation** — [public.html](../../../../src/templates/public.html) · [views.py](../../../../src/accounts/views.py) · [forms.py](../../../../src/accounts/forms.py)

## Desktop

![Deze link is ongeldig of verlopen. — desktop](../Wireframes/S07-expired-desktop.svg)

## Mobile

![Deze link is ongeldig of verlopen. — mobile](../Wireframes/S07-expired-mobile.svg)
