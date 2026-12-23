# US-103 — Delete or anonymise a user account

## User story

As an Administrator, I want to end a user’s access and remove their personal details while preserving any assignments linked to their account.

## Description

Select the account by its unique name and review its roles. The application checks the following conditions in order and offers only the applicable action.

| Condition | Outcome |
| --- | --- |
| The account belongs to the last Administrator | Block removal and preserve access, regardless of assignments. |
| At least one past, current or future assignment links to the account | Anonymise the profile. Keep the account, profiles, availability and assignments linked. Replace the name and login email with dummy values. The original values remain reserved. |
| No assignments link to the account | Delete the account and all its associated data. Release the original name and login email for reuse. |

An Administrator may remove their own account if another Administrator remains. Both deletion and anonymisation require explicit confirmation. Recheck permissions, the last Administrator rule and assignment links before applying the confirmed action.

## Preconditions

- The person requesting removal holds the Administrator role.
- The selected account exists.

## Acceptance criteria

### AC-01 — Delete an account without assignments

- **Given** the account has no linked assignments and is eligible for removal
- **When** the Administrator confirms deletion
- **Then** the application deletes the account, its credentials, roles, linked profiles and availability. It retains no data for that account. The former user loses access under every role. Other accounts keep their permissions.

### AC-02 — Deny unauthorised removal

- **Given** a user lacks the Administrator role
- **When** the user requests deletion or anonymisation
- **Then** the application refuses the request and leaves the account and all linked data unchanged.

### AC-03 — Protect the last Administrator

- **Given** the selected account belongs to the last Administrator
- **When** removal is requested
- **Then** the application blocks both deletion and anonymisation, even if the account has linked assignments. The Administrator retains access and all data remains unchanged.

### AC-04 — Anonymise an account with assignments

- **Given** the account is eligible for removal and has at least one past, current or future assignment
- **When** the Administrator confirms anonymisation
- **Then** the application keeps the account and its links, replaces the original name and login email with unique dummy values and ends the former user’s access under all roles. The dummy email must pass format validation. Other accounts keep their permissions.

### AC-05 — Preserve planning links without displaying the original identity

- **Given** the application has anonymised an account
- **When** a user views linked availability or assignments, or generates a new planning report
- **Then** the records remain linked to the same account. The former user never appears in user lists or search results, and nobody can open their profiles, even by direct link. Wherever the person’s name appears, the application uses the dummy name. The login email stays private. Past and future assignments remain in place. Previously downloaded reports remain unchanged.

### AC-06 — Remove one’s own account

- **Given** another Administrator will remain
- **When** an Administrator requests removal of their own account
- **Then** the same assignment and confirmation rules apply. After the confirmed action succeeds, the application ends the Administrator’s session.

### AC-07 — Confirm the specific action

- **Given** the Administrator has selected an eligible account
- **When** the application determines the outcome
- **Then** it identifies the account, explains the consequences and requires explicit confirmation of either deletion or anonymisation. Cancelling leaves all data and access unchanged. If the required action changes before confirmation, the application must obtain fresh confirmation for that action.

### AC-08 — Reuse the original name or login email

- **Given** an Administrator has completed deletion or anonymisation
- **When** someone tries to register with the original name or login email
- **Then** deletion releases both values for reuse, subject to normal registration checks. After anonymisation, both original values remain unavailable for registration. The application must enforce this restriction without exposing the original values on the profile.

## Related specifications

- **Business rules** — [BR-009, BR-010, BR-011, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-103 screen layout](https://drive.google.com/open?id=1Oz6kMFlxXe8BHO_Ua0qbuTeojvfWwJEF) · [Desktop JPG](https://drive.google.com/open?id=18MaFygQgEbTE6MVRvmAtBqIrj4Ix04J9) · [Mobile JPG](https://drive.google.com/open?id=1w48KqCWyh1xxBeus2V4mxkpyD4--jB72)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
- **Related story** — [US-102 — Reapply after rejection](https://drive.google.com/open?id=19qp7_c-BrTxHYXgRGlCPBw3W-JeeowSg)
