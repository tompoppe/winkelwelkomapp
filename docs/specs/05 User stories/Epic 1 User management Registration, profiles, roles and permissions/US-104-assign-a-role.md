# US-104 — Assign a role

## User story

As an Administrator, I want to assign a role to an existing account so that the person can carry out their duties using the same login.

## Description

1. Select a non-anonymised account by name. Administrators may select their own account to add Volunteer or Coordinator.
2. Choose a role the account does not yet have and apply it. The available roles are Volunteer, Coordinator and Administrator.
3. When the application creates a Volunteer profile for the first time, it uses the account’s name and requires no additional input. The profile starts with no eligible tasks and no monthly limit.

## Preconditions

- The person has a non-anonymised UserAccount and lacks the selected role.

## Acceptance criteria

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

## Related specifications

- **Related stories** — [US-105 — Remove a role](https://drive.google.com/open?id=1iovjLOB6jmi9L58g2DdP0nzi9LCot2yO) · [US-106 — View my Volunteer profile](https://drive.google.com/open?id=1guDSgf9PlksI9eJseDkQ210K2x8bu5BD)

- **Business rules** — [BR-005, BR-008, BR-009, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-104 screen layout](https://drive.google.com/open?id=1PDf3664iq_FxV0l975jiuTAE3ARjZg4k) · [Desktop JPG](https://drive.google.com/open?id=1_ix3-rJbW-F010PyX8HIljs_Aa2tEq-p) · [Mobile JPG](https://drive.google.com/open?id=1lwJJ_bcigniKQWHcIyFVDSPMOi_JrTi2)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
