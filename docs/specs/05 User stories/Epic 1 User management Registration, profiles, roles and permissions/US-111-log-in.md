# US-111 — Log in to the shared landing page

## User story

As a registered user, I want to log in and see the functions and tabs available to me so that I can carry out my duties from one place.

## Description

1. Enter my login email and password and select Inloggen.
2. If login succeeds, choose an available function or tab on the shared landing page.

## Preconditions

- The user has an account.

## Shared landing page

Group navigation by task in the order below. Show only permitted functions and hide tabs with no permitted content. Keep Mijn account in the account menu for every signed-in user.

| Tab | Functions according to BR-010 |
| --- | --- |
| Overzicht | Shared starting page with a summary of the user’s available tasks |
| Mijn gegevens | The Volunteer’s own profile, availability, task eligibility and monthly limits |
| Planning | View the schedule and assignments. Coordinators can also manage activities, staffing and assignments and generate reports. |
| Vrijwilligers | Every signed-in user can open Gebruikers zoeken to find other non-anonymised users and view their profiles read-only (US-107). Only Coordinators can assist current Volunteers with non-anonymised accounts (US-110). |
| Beheer | Manage registrations, accounts, roles, activity and task definitions and staffing defaults |

## Acceptance criteria

### AC-01 — One assigned role

- **Given** the user holds only the Volunteer, Coordinator or Administrator role
- **When** login succeeds
- **Then** the application opens the same landing page for all three roles. Only the functions and tabs permitted by the assigned role are available.

### AC-02 — Multiple assigned roles

- **Given** the user has two or more roles
- **When** login succeeds
- **Then** the same landing page offers the functions and tabs authorised by any assigned role, subject to mandatory access restrictions (BR-010 and BR-013).

### AC-03 — No assigned role

- **Given** the account has no roles after registration or removal of the last role
- **When** the user attempts to log in with valid credentials
- **Then** the application rejects login, does not open the landing page and displays “Je hebt nog geen profiel. Neem contact op met de beheerder.”

### AC-04 — Invalid credentials

- **Given** a person enters an unknown email address or an incorrect password
- **When** they select Inloggen
- **Then** the application displays “E-mailadres of wachtwoord is onjuist.” in either case, clears the password and keeps the landing page closed. It reveals neither account existence nor role status.

### AC-05 — Navigate by task

- **Given** the user signs in with their login email and password and has at least one authorised role
- **When** Overzicht opens
- **Then** the navigation follows the order Overzicht, Mijn gegevens, Planning, Vrijwilligers and Beheer. It omits empty tabs and lists each permitted function once, even when multiple roles grant it. Mijn account remains in the account menu.

### AC-06 — Apply permission changes immediately

- **Given** a signed-in user gains or loses a role and retains at least one role
- **When** the role change is saved
- **Then** the application immediately updates permissions and navigation without requiring a new login. It removes content the user can no longer access and preserves permissions granted by any remaining role.

### AC-07 — Recheck every action

- **Given** a user opened a page before losing permission to perform an action
- **When** they submit the action from that page or request it directly
- **Then** the application checks current permissions before acting. If no current role permits the action, it refuses the request without changing data and shows “Geen toegang” to a user who remains signed in.

### AC-08 — Sign out after removal of the last role

- **Given** a signed-in user loses their last role
- **When** the role removal is saved
- **Then** the application immediately ends the user’s active sessions, clears protected content and returns the user to Inloggen. A subsequent login with valid credentials follows AC-03.

### AC-09 — Give every signed-in user directory access

- **Given** a user signs in with any role or combination of roles, including Administrator alone
- **When** they open Vrijwilligers and choose Gebruikers zoeken
- **Then** they can find every other non-anonymised account and open each existing profile read-only under US-107. Anonymised users never appear, and direct links to their profiles reveal no details.

## Related specifications

- **Wachtwoord vergeten?** — [US-112 — Reset my forgotten password](https://drive.google.com/open?id=1dXrt64GxfXfXOb9z_24rgah8vCA387jA)

- **Business rules** — [BR-009, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
- **Screens or wireframes** — [UX-111 screen layout](https://drive.google.com/open?id=1BXKrvDpmr5SaqqdGhdWLaALWmd-fCrJW) · [Desktop JPG](https://drive.google.com/open?id=10plyvth28rZFQO_lt5R9DK1lPj7PHGdL) · [Mobile JPG](https://drive.google.com/open?id=1z2R-oiUl_Wl9X7ayesIyfWtXYjZ57Qi2)  
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
- **Shared landing page** — [UX-109 screen layout](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [Desktop JPG](https://drive.google.com/open?id=1ZP5zgK6drAHmnbbByMnWCDDZbjR0dWZA) · [Mobile JPG](https://drive.google.com/open?id=18RHwEz5A_raRDLOguNZG5lsrd_eke8AK)
- **Related stories** — US-101, US-104 and US-105.
- **Test coverage** — [Authorisation tests for BR-010 and US-111](https://drive.google.com/open?id=1uMd31i-MRlt4gy04_On5RC5JnVIy4YgC)
