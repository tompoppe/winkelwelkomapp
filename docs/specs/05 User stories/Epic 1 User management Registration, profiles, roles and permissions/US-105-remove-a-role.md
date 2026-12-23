# US-105 — Remove a role

## User story

As an Administrator, I want to remove a role from a user account so that access reflects the duties the person still performs.

## Description

1. Select a non-anonymised account, including your own, and choose one of its current roles.
2. Review the remaining roles and the permissions the person will lose. If the account will have no roles, explain that login will be blocked until a role is added.
3. Confirm the change or cancel. The application must always retain at least one Administrator, regardless of how many other roles the selected account holds.

Removing a role preserves the account, its linked profile and all existing assignments. Removing a role leaves retained profiles visible to other signed-in users under US-107. Anonymisation under US-103 hides the account from user lists and blocks profile access. Adding the role again restores the saved settings. The initial defaults in US-104 apply only when the Volunteer profile is first created.

## Preconditions

- The person making the change holds the Administrator role.
- The selected account holds the role being reviewed.

## Acceptance criteria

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

## Related specifications

- **Related stories** — [US-103 — Delete or anonymise a user account](https://drive.google.com/open?id=160P_1Fn5ZK3r83aQ0aPR0EVx0ap615E3) · [US-104 — Assign a role](https://drive.google.com/open?id=1ZqhGGGsIg_Lzpae3NFtnpcQE_l3-oXtc) · [US-111 — Log in](https://drive.google.com/open?id=1Aep9tAZ2XVcOJIpQS46Cd9B3XagWOxw9)
- **Business rules** — [BR-009, BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-105 screen layout](https://drive.google.com/open?id=1qFobQzV5trrv3UxM7NOvubCy5SiOvN9h) · [Desktop JPG](https://drive.google.com/open?id=1ej4YSe0yQs8sIGVly4x_d4s4utnJ9QRi) · [Mobile JPG](https://drive.google.com/open?id=1zP1adh7yt8HGVgqifMo1JUT1ZhEKR6C0)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
