# UX-101 — Account aanmaken

**User role** — a new user or a Coordinator registering a volunteer  
**Related story** — [US-101](https://docs.google.com/document/d/1vCVEhhyssp3OJBdoDUa8ed_VDK_iEwT0/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-010, BR-009, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-111 — Inloggen](https://drive.google.com/open?id=1BXKrvDpmr5SaqqdGhdWLaALWmd-fCrJW) · [UX-104 — Rol toevoegen](https://drive.google.com/open?id=1PDf3664iq_FxV0l975jiuTAE3ARjZg4k)

## User goal

Create an account with my name and login email so that I can use the planner under my own identity.

## Entry and exit

In the first release, anyone can create an account from Inloggen without prior approval or email verification. An Administrator reviews the registration after account creation ([US-102](https://drive.google.com/open?id=19qp7_c-BrTxHYXgRGlCPBw3W-JeeowSg)). The Coordinator uses the same form on behalf of volunteers who never use the application.

Require a unique plain-text name, valid unique login email and a password. Allow paste and password managers.

## Layout and wireframes

Show Registratie context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

| View | Wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1v2Ea5FDBGMril7ZObIEisQ5Wk3gxXOeM/view?usp=drivesdk) | Na je registratie beoordeelt een beheerder je aanvraag. Je kunt inloggen zodra je aanvraag is goedgekeurd en je een rol hebt. |
| Mobile | [Mobile](https://drive.google.com/file/d/1jzoGpAc-kJvgcZml0YH-GwPfzzvwKdG_/view?usp=drivesdk) | Same selection and feedback |
| After registration | [Desktop](https://drive.google.com/file/d/1PO4jssvq3DEcRdKMpPg5xTMaG3w8yboj/view?usp=drivesdk) · [Mobile](https://drive.google.com/file/d/1eABC1otwFQOgnYXRG_oZBH4XaXjxTTlO/view?usp=drivesdk) | Account aangemaakt. Je registratie wacht op goedkeuring. |

## Interactions

| Control | Action | Response |
| --- | --- | --- |
| Naam | Enter | Update this field and validate before submission |
| E-mailadres | Enter | Update this field and validate before submission |
| Wachtwoord | Enter | Update this field and validate before submission |
| Account aanmaken | Activate | Create a roleless account and return to login |
| Inloggen | Activate | Leave without submitting |

## Screen states

Mark missing or malformed fields inline. Flag a taken name and block registration if the login email is already in use. Keep valid non-secret fields. On success show “Account aangemaakt. Je registratie wacht op goedkeuring.” and return to login without signing in.

Announce loading and prevent repeat submission while pending. For a network failure show Probeer opnieuw and verify current data before retrying. On denied access clear restricted content and offer a safe return.

## Accessibility

Use semantic headings and persistent labels. Follow visual order by keyboard with visible focus and 44 px targets. Associate errors with fields and focus the first invalid field. Announce blocking feedback as an alert and success as a status. Support reflow at 320 CSS px.

## Acceptance checks from US-101

### AC-01 — Create my account

- **Given** a new user enters a unique name, a valid unique login email and a password
- **When** the user submits the registration
- **Then** the application creates one UserAccount with the submitted name and login email. The account starts in “Pending approval” with no assigned roles.

### AC-02 — Invalid or duplicate details

- **Given** the email is missing, malformed or already used, or the name is taken  
- **When** the applicant submits the details  
- **Then** registration cannot complete with those values and no duplicate account is created.

### AC-03 — Login before role assignment

- **Given** a newly registered account has no assigned role
- **When** the user attempts to log in with valid credentials
- **Then** the application rejects login and displays “Je hebt nog geen profiel. Neem contact op met de beheerder.”

### AC-04 — Register a volunteer who never uses the application

- **Given** a volunteer needs an account but will never use the application
- **When** the Coordinator submits the volunteer’s unique name, a valid unique login email and a password through the standard registration form
- **Then** the application creates one UserAccount for the volunteer with no assigned roles. The same registration rules apply as for self-registration.

## Outside the first release

- Recognising an existing person who supplies different details.
- Defining privacy-specific feedback for email conflicts. The application still rejects an email address already in use.
