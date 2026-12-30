# S02 · Account aanmaken

[All screens](README.md) · [Wireframes](../Wireframes/README.md) · [Interactions](../04-interaction-patterns.md)

**Access** — Public or signed-in

**Route or context** — `/register/`

## Layout

Registratie precedes the title. Naam, E-mailadres and one Wachtwoord field lead to Account aanmaken. The return link reflects sign-in status.

## Behaviour

Open from Inloggen or the Coordinator’s overview. Check unique name, email, reserved identities and password. Success announces pending approval and returns to sign-in or the existing user’s overview. Registration never changes the signed-in identity.

**Story references** — [UX-101](UX-101-create-my-account.md) · [UX-110](UX-110-act-on-behalf-of-a-volunteer.md) · [UX-111](UX-111-log-in.md)

**Implementation** — [public.html](../../../../src/templates/public.html) · [views.py](../../../../src/accounts/views.py) · [forms.py](../../../../src/accounts/forms.py)

## Desktop

![Account aanmaken — desktop](../Wireframes/S02-register-desktop.svg)

## Mobile

![Account aanmaken — mobile](../Wireframes/S02-register-mobile.svg)
