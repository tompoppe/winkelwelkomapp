# US-101 — Create my account

## User story

As a new user, I want to create an account with my name and login email so that I can use the planner under my own identity.

## Description

1. Enter a unique plain-text name and a valid, unique login email.  
2. Choose a password.  
3. Submit the registration.

For volunteers who never use the application, the Coordinator follows these same steps on their behalf.

## Preconditions

- In the first release, anyone may create an account without prior approval or email verification. An Administrator reviews the registration after account creation ([US-102](https://drive.google.com/open?id=19qp7_c-BrTxHYXgRGlCPBw3W-JeeowSg)).

## Acceptance criteria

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

## Related specifications

Under BR-010, login is blocked while the account has no assigned role. See US-104, US-105 and US-111.

- **Business rules** — [BR-009, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
- **Screens or wireframes** — [UX-101 screen layout](https://drive.google.com/open?id=10tUKji-mprqmxHc4-I2RjhVn56RwfoNF) · [Desktop JPG](https://drive.google.com/open?id=1v2Ea5FDBGMril7ZObIEisQ5Wk3gxXOeM) · [Mobile JPG](https://drive.google.com/open?id=1jzoGpAc-kJvgcZml0YH-GwPfzzvwKdG_)  
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)  
- **Scope** — The Epic 1 brief requests this action. The existing specifications defer account lifecycle details.

## Outside the first release

- Recognising an existing person who supplies different details.
- Defining privacy-specific feedback for email conflicts. The application still rejects an email address already in use.
