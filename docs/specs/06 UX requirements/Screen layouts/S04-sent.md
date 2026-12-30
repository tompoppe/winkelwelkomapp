# S04 · Controleer je mailbox

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Public

**Route or context** — `/recover/`

## Layout

A status panel occupies the former form area. Inloggen follows it for anonymous visitors.

## Behaviour

Show the generic notice even when sending fails. A new request is needed to retry delivery. The email link opens the reset flow.

**Story references** — [UX-112](UX-112-reset-my-password.md)

**Implementation** — [public.html](../../../../src/templates/public.html) · [views.py](../../../../src/accounts/views.py) · [forms.py](../../../../src/accounts/forms.py)

## Desktop

![Controleer je mailbox — desktop](../Wireframes/S04-sent-desktop.svg)

## Mobile

![Controleer je mailbox — mobile](../Wireframes/S04-sent-mobile.svg)
