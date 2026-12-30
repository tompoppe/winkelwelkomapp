# S08 · Wachtwoord gewijzigd

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Public

**Route or context** — `/reset/`

## Layout

The confirmation sits above the return to sign-in.

## Behaviour

Saving invalidates all reset links for this account. The success notice points back to login with the new password. There is no automatic login.

**Story references** — [UX-112](UX-112-reset-my-password.md)

**Implementation** — [public.html](../../../../src/templates/public.html) · [views.py](../../../../src/accounts/views.py) · [forms.py](../../../../src/accounts/forms.py)

## Desktop

![Wachtwoord gewijzigd — desktop](../Wireframes/S08-changed-desktop.svg)

## Mobile

![Wachtwoord gewijzigd — mobile](../Wireframes/S08-changed-mobile.svg)
