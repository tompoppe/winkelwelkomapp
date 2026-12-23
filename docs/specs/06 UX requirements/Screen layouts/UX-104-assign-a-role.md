# UX-104 — Rol toevoegen

**User role** — an Administrator  
**Related story** — [US-104](https://docs.google.com/document/d/1ZqhGGGsIg_Lzpae3NFtnpcQE_l3-oXtc/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-005, BR-008, BR-009, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-105 — Rol verwijderen](https://drive.google.com/open?id=1qFobQzV5trrv3UxM7NOvubCy5SiOvN9h) · [UX-109 — Welkom, Noor](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-111 — Inloggen](https://drive.google.com/open?id=1BXKrvDpmr5SaqqdGhdWLaALWmd-fCrJW)

## User goal

Assign a role to an existing account so that the person can carry out their duties using the same login.

## Entry and exit

Choose an account by name, including your own. Never list or allow selection of anonymised accounts. If the selected account has since been anonymised, clear its details and block role assignment. Administrators can add Vrijwilliger or Coördinator to their own account. Offer only missing roles from Vrijwilliger, Coördinator and Beheerder. Update the preview with the selection. Cancel discards it.

## Layout and wireframes

Show Gebruikers context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

| View | Wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1_ix3-rJbW-F010PyX8HIljs_Aa2tEq-p/view?usp=drivesdk) | Noor behoudt de rol Vrijwilliger en krijgt ook de rechten van een coördinator. |
| Mobile | [Mobile](https://drive.google.com/file/d/1lwJJ_bcigniKQWHcIyFVDSPMOi_JrTi2/view?usp=drivesdk) | Same selection and feedback |

## Interactions

| Control | Action | Response |
| --- | --- | --- |
| Naam | Read | Show the current record value |
| Huidige rol | Read | Show the current record value |
| Nieuwe rol | Choose | Show how the selected role changes permissions. For a first Volunteer profile, also show the initial settings. |
| Rol toevoegen | Activate | Add only the selected role and refresh the role list |
| Annuleren | Activate | Leave without submitting |

## Screen states

When Vrijwilliger will create a new profile, reuse the account’s name and show the following preview without requesting additional input.

> Het nieuwe profiel heeft geen maandlimiet. De vrijwilliger kan pas worden ingepland voor een taak als die taak aan het profiel is toegevoegd.

Keep the monthly maximum unset. A value of zero means zero working days. Use the same flow when Administrators add a role to their own account.

Show Geen rollen for a new account and explain first access. Disable adding when all roles are held. Refresh after conflicts. On success show Rol toegevoegd and the complete updated role list.

Announce loading and prevent repeat submission while pending. For a network failure show Probeer opnieuw and verify current data before retrying. On denied access clear restricted content and offer a safe return.

## Accessibility

Use semantic headings and persistent labels. Follow visual order by keyboard with visible focus and 44 px targets. Associate errors with fields and focus the first invalid field. Announce blocking feedback as an alert and success as a status. Support reflow at 320 CSS px.

## Acceptance checks from US-104

### AC-01 — Assign a role

- **Given** a Volunteer needs Coordinator duties  
- **When** the Administrator adds Coordinator  
- **Then** the same account represents both profiles and grants both sets of permissions, with one shared name and owner-only email.

### AC-02 — Independent roles

- **Given** a Coordinator has no Volunteer role  
- **When** the Administrator grants Administrator access  
- **Then** the account gains administrative permissions without gaining Volunteer self-service.

### AC-03 — Assign the first role

- **Given** an account has no role, either after registration or after removal of its last role  
- **When** an Administrator assigns Volunteer, Coordinator or Administrator  
- **Then** the existing account gains the selected role, its corresponding profile and its permissions. On successful login, the user sees the shared landing page with the functions and tabs authorised by the assigned role (US-111).

### AC-04 — Add a role to my own account

- **Given** an Administrator wants to add a missing role (Volunteer or Coordinator) to their own account
- **When** the Administrator selects their own account and adds that role
- **Then** the application grants the selected role and its permissions on the same account. The Administrator keeps all existing roles and permissions. No second Administrator is required.

### AC-05 — Create a Volunteer profile without additional input

- **Given** the selected account has never had a Volunteer profile
- **When** an Administrator adds the Volunteer role
- **Then** the application creates a linked profile using the account’s existing name without requesting additional information. The eligible task list is empty and no monthly maximum is set.

### AC-06 — Apply the initial planning rules

- **Given** a new Volunteer profile has no eligible tasks and no monthly maximum
- **When** a Coordinator tries to assign the Volunteer to a task
- **Then** the application blocks the assignment until the Volunteer is eligible for that task (BR-005). An unset monthly maximum imposes no limit on working days (BR-008).

### AC-07 — Exclude anonymised accounts from role assignment

- **Given** an account has been anonymised under US-103
- **When** an Administrator searches for it or tries to assign a role through an earlier selection
- **Then** the account is absent from the list under both its original and dummy names. The application refuses the assignment and leaves the account unchanged.
