# UX-109 — Welkom, Noor

**User role** — any signed-in user with at least one role  
**Related story** — [US-111 — Log in to the shared landing page](https://drive.google.com/open?id=1Aep9tAZ2XVcOJIpQS46Cd9B3XagWOxw9) · BR-009, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-106 — Mijn profiel](https://drive.google.com/open?id=1SzGGNpFgO9rpmA3rm_WFFp9KbnEb6JrP) · [UX-110 — Beschikbaarheid](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No) · [UX-111 — Inloggen](https://drive.google.com/open?id=1BXKrvDpmr5SaqqdGhdWLaALWmd-fCrJW)

## User goal

Find the functions available to me across all my roles from one shared landing page.

## Entry and exit

Open Overzicht after login. Show each function once across the task tabs, even if several roles grant it. On narrow screens retain the same order and permissions in Menu.

## Navigation

Group navigation by task in the order below. Show only permitted functions and hide tabs with no permitted content. Keep Mijn account in the account menu for every signed-in user.

| Tab | Functions according to BR-010 |
| --- | --- |
| Overzicht | Shared starting page with a summary of the user’s available tasks |
| Mijn gegevens | The Volunteer’s own profile, availability, task eligibility and monthly limits |
| Planning | View the schedule and assignments. Coordinators can also manage activities, staffing and assignments and generate reports. |
| Vrijwilligers | Every signed-in user can open Gebruikers zoeken to find other non-anonymised users and view their profiles read-only (US-107). Only Coordinators can assist current Volunteers with non-anonymised accounts (US-110). |
| Beheer | Manage registrations, accounts, roles, activity and task definitions and staffing defaults |

## Layout and wireframes

Show Overzicht context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

| View | Wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1ZP5zgK6drAHmnbbByMnWCDDZbjR0dWZA/view?usp=drivesdk) | Je hebt toegang als vrijwilliger en coördinator. |
| Mobile | [Mobile](https://drive.google.com/file/d/18RHwEz5A_raRDLOguNZG5lsrd_eke8AK/view?usp=drivesdk) | Same selection and feedback |

## Interactions for the illustrated Volunteer and Coordinator

| Control | Action | Response |
| --- | --- | --- |
| Mijn beschikbaarheid | Open authorised destination | Open the selected function |
| Vrijwilligers inplannen | Open authorised destination | Open the selected function |
| Mijn profiel | Open authorised destination | Open the selected function |
| Vrijwilligers | Choose Gebruikers zoeken | Open the directory for any signed-in user (UX-107) |
| Mijn account | Activate | Open the signed-in owner’s account details |

## Screen states

Withhold protected links while permissions load. Show “Geen toegang” when a signed-in user requests an action without permission. Leave the data unchanged.

Recheck current permissions on every action, including direct requests and submissions from pages opened before a role change. Update navigation immediately when roles change. Remove inaccessible content and return to Overzicht if the current page is no longer available. If no roles remain, end the session immediately, clear protected content and return to Inloggen.

Announce loading and prevent repeat submission while pending. For a network failure show Probeer opnieuw and verify current data before retrying. On denied access clear restricted content and offer a safe return.

## Accessibility

Use semantic headings and persistent labels. Follow visual order by keyboard with visible focus and 44 px targets. Associate errors with fields and focus the first invalid field. Announce blocking feedback as an alert and success as a status. Support reflow at 320 CSS px.

## Acceptance checks from US-111

### AC-02 — Multiple assigned roles

- **Given** the user has two or more roles
- **When** login succeeds
- **Then** the same landing page offers the functions and tabs authorised by any assigned role, subject to mandatory access restrictions (BR-010 and BR-013).

For the illustrated Volunteer and Coordinator account, show Overzicht, Mijn gegevens, Planning and Vrijwilligers. Place Mijn beschikbaarheid under Mijn gegevens and Vrijwilligers inplannen under Planning. Hide Beheer.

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

[Authorisation tests for BR-010 and US-111](https://drive.google.com/open?id=1uMd31i-MRlt4gy04_On5RC5JnVIy4YgC)
