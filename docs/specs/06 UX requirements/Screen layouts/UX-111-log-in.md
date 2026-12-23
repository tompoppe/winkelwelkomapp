# UX-111 — Inloggen

**User role** — a registered user  
**Related story** — [US-111](https://docs.google.com/document/d/1Aep9tAZ2XVcOJIpQS46Cd9B3XagWOxw9/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-009, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-101 — Account aanmaken](https://drive.google.com/open?id=10tUKji-mprqmxHc4-I2RjhVn56RwfoNF) · [UX-109 — Welkom, Noor](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy)

## User goal

Log in and see the functions and tabs available to me so that I can carry out my duties from one place.

## Entry and exit

Enter login email and password on the public page. Allow autofill and paste. Registration links to UX-101. Successful authentication with at least one role opens Overzicht (UX-109).

## Layout and wireframes

Show Toegang context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

| View | Wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/10plyvth28rZFQO_lt5R9DK1lPj7PHGdL/view?usp=drivesdk) | Je hebt nog geen profiel. Neem contact op met de beheerder. |
| Mobile | [Mobile](https://drive.google.com/file/d/1z2R-oiUl_Wl9X7ayesIyfWtXYjZ57Qi2/view?usp=drivesdk) | Same selection and feedback |

### Shared landing page after login

[UX-109 screen layout](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [Desktop JPG](https://drive.google.com/open?id=1ZP5zgK6drAHmnbbByMnWCDDZbjR0dWZA) · [Mobile JPG](https://drive.google.com/open?id=18RHwEz5A_raRDLOguNZG5lsrd_eke8AK)

Open Overzicht and follow the task tabs defined in UX-109. Every signed-in user can open Gebruikers zoeken to find other non-anonymised users and view their profiles read-only (US-107). Only Coordinators can assist current Volunteers with non-anonymised accounts (US-110). Hide empty tabs and show each permitted function once. A Volunteer who also holds the Coordinator role can open personal availability and assign Volunteers from the same page. Account administration requires the Administrator role.

## Interactions

| Control | Action | Response |
| --- | --- | --- |
| E-mailadres | Enter | Update this field and validate before submission |
| Wachtwoord | Enter | Update this field and validate before submission |
| Inloggen | Activate | Check credentials and role eligibility before opening Overzicht |
| Wachtwoord vergeten? | Activate below the password field | Open the email request form without validating the login form. Follow [US-112 — Reset my forgotten password](https://drive.google.com/open?id=1dXrt64GxfXfXOb9z_24rgah8vCA387jA). |
| Account aanmaken | Activate | Leave without submitting |

## Screen states

For an unknown email address or an incorrect password, show “E-mailadres of wachtwoord is onjuist.” and clear the password. Show “Je hebt nog geen profiel. Neem contact op met de beheerder.” only after valid credentials with zero roles. Both cases keep the user on Inloggen.

Recheck current permissions on every action, including direct requests and submissions from pages opened before a role change. Update navigation immediately when roles change. Remove inaccessible content and return to Overzicht if the current page is no longer available. If no roles remain, end the session immediately, clear protected content and return to Inloggen.

Announce loading and prevent repeat submission while pending. For a network failure show Probeer opnieuw and verify current data before retrying. On denied access clear restricted content and offer a safe return.

## Accessibility

Use semantic headings and persistent labels. Follow visual order by keyboard with visible focus and 44 px targets. Associate errors with fields and focus the first invalid field. Announce blocking feedback as an alert and success as a status. Support reflow at 320 CSS px.

## Acceptance checks from US-111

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
