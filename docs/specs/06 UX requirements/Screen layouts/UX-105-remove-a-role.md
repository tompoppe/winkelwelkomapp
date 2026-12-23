# UX-105 — Rol verwijderen

**User role** — an Administrator  
**Related story** — [US-105](https://docs.google.com/document/d/1iovjLOB6jmi9L58g2DdP0nzi9LCot2yO/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-009, BR-010

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-104 — Rol toevoegen](https://drive.google.com/open?id=1PDf3664iq_FxV0l975jiuTAE3ARjZg4k) · [UX-111 — Inloggen](https://drive.google.com/open?id=1BXKrvDpmr5SaqqdGhdWLaALWmd-fCrJW)

## User goal

Remove a role from a user account so that access reflects the duties the person still performs.

## Entry and exit

Select a non-anonymised account in Gebruikers, including your own. Choose a current role and preview which roles will remain and which permissions will be lost. Require explicit confirmation. Annuleren leaves the account unchanged.

## Layout and wireframes

Show Gebruikers context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

| View | Wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1ej4YSe0yQs8sIGVly4x_d4s4utnJ9QRi/view?usp=drivesdk) | Noor behoudt het account, maar kan pas weer inloggen na toekenning van een rol. |
| Mobile | [Mobile](https://drive.google.com/file/d/1zP1adh7yt8HGVgqifMo1JUT1ZhEKR6C0/view?usp=drivesdk) | Same selection and feedback |

## Interactions

| Control | Action | Response |
| --- | --- | --- |
| Naam | Read | Show the current record value |
| Te verwijderen rol | Choose | Refresh the preview and check whether removal is allowed |
| Resterende rollen | Read | List the roles that will remain, or show Geen rollen |
| Rol verwijderen | Activate | Confirm removal of the selected role after reviewing the consequences |
| Annuleren | Activate | Leave without submitting |

## Screen states

Removing a role leaves retained profiles visible to other signed-in users under US-107. Anonymisation under US-103 hides the account from user lists and blocks profile access.

Hide the removal action for an account with no roles. For a selected role, show the applicable messages below. A blocked removal takes precedence over all confirmation messages.

| Situation | Feedback and action |
| --- | --- |
| Removing Beheerder would leave no Administrator | Disable Rol verwijderen. Show “Er moet minstens één beheerder blijven. Geef eerst iemand anders de rol Beheerder.” |
| Removing a role from your own account | Show “Je verwijdert de rol [rol] van je eigen account. Wil je doorgaan?” If removing Beheerder, explain that administrative access will end. |
| Removing the account’s only role is allowed | Explain that the account will remain and login will be blocked until someone assigns a role. For your own account, show “Je kunt pas weer inloggen als je een rol krijgt.” |
| Removing Vrijwilliger | Show “Het vrijwilligersprofiel en alle bestaande toewijzingen blijven behouden. De instellingen worden hersteld zodra de rol opnieuw wordt toegekend.” |

Replace [rol] with the selected role. Recheck Administrator access, the selected role and the last Administrator safeguard on submission. If the preview is outdated, refresh it before accepting a new confirmation. Keep existing assignments in place without requiring reassignment.

After success, announce “Rol verwijderd”. Show the updated roles if the acting Administrator still has access. After giving up Beheerder, leave the administration screen and show only functions allowed by the remaining roles. If no roles remain on the acting user’s account, return to Inloggen. Keep the account available for role assignment.

Announce loading and prevent repeat submission while pending. For a network failure show Probeer opnieuw and verify current data before retrying. On denied access clear restricted content and offer a safe return.

## Accessibility

Use semantic headings and persistent labels. Follow visual order by keyboard with visible focus and 44 px targets. Associate errors with fields and focus the first invalid field. Announce blocking feedback as an alert and success as a status. Support reflow at 320 CSS px.

## Acceptance checks from US-105

### AC-01 — Remove one role and keep the others

- **Given** a Volunteer also holds the Administrator role and another Administrator will remain
- **When** an Administrator confirms removal of the selected account’s Administrator role
- **Then** the person retains Volunteer access and can no longer assign roles. Permissions granted by any remaining role stay available.

### AC-02 — Remove the account’s last role

- **Given** an account has one role and removing it would leave at least one Administrator in the application
- **When** an Administrator confirms removal of that role
- **Then** the account remains with zero roles and can receive a role again. Until then, the application rejects login with valid credentials and displays “Je hebt nog geen profiel. Neem contact op met de beheerder.”

### AC-03 — Retain and restore the role profile

- **Given** a role has a linked profile
- **When** the role is removed
- **Then** the application keeps the profile linked to the account without granting access through that role. If the role is added again, the application restores the existing profile and settings. For a Volunteer, this includes eligible tasks, availability and monthly limits.

### AC-04 — Keep scheduled duties

- **Given** a Volunteer has past, current or future assignments
- **When** an Administrator confirms removal of the Volunteer role
- **Then** the assignments do not block removal. All existing assignments stay linked to the same Volunteer profile and remain unchanged, even if the account now has zero roles.

### AC-05 — Protect the last Administrator

- **Given** removing the Administrator role would leave the application without an Administrator
- **When** anyone attempts to remove that role
- **Then** the application blocks the change and leaves all roles and permissions intact, even if the account also holds other roles. This check applies at the moment the change is saved.

### AC-06 — Remove a role from one’s own account

- **Given** an Administrator selects one of their own roles and at least one Administrator will remain
- **When** the Administrator reviews the consequences and explicitly confirms removal
- **Then** the application removes the selected role. If the person gives up the Administrator role, they lose access to administration. If they keep the Administrator role, they retain administrative access.

### AC-07 — Cancel removal

- **Given** an Administrator is reviewing a proposed removal on their own or another account
- **When** the Administrator cancels
- **Then** roles, permissions, profile settings and assignments remain unchanged.

### AC-08 — Keep retained profiles visible after role removal

- **Given** an Administrator removes a role, even the account’s last role, without anonymising the account
- **When** another signed-in user searches for the person
- **Then** the account remains listed and each retained profile remains readable under US-107. If the account is later anonymised, it disappears from user lists and its profiles can no longer be opened.
