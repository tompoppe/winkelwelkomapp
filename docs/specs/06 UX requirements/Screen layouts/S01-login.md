# S01 · Inloggen

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Public

**Route or context** — `/`

## Layout

Toegang sits above the heading. The card stacks E-mailadres and Wachtwoord above Inloggen. Recovery and registration links follow.

## Behaviour

Enter email and password. Invalid credentials produce one form alert. Valid credentials without access give a separate profile message. Successful sign-in and signed-in visits to this URL go to Overzicht.

**Story references** — [UX-111](UX-111-log-in.md)

**Implementation** — [public.html](../../../../src/templates/public.html) · [views.py](../../../../src/accounts/views.py) · [forms.py](../../../../src/accounts/forms.py)

## Desktop

![Inloggen — desktop](../Wireframes/S01-login-desktop.svg)

## Mobile

![Inloggen — mobile](../Wireframes/S01-login-mobile.svg)
