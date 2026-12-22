# US-108 — View my account details

## User story

As a registered user, I want to view my account details so that I can verify my name, login email and assigned roles.

## Description

1. Open Mijn account from the header.
2. Review my name, login email and assigned roles.
3. Choose Naar overzicht to return to Overzicht.

In the first release, users cannot change their own login email. Validation of a replacement address is outside the scope of this release.

## Preconditions

- The user is signed in.

## Acceptance criteria

### AC-01 — View my account details

- **Given** I am signed in
- **When** I open Mijn account from the header
- **Then** I see my name, login email and all my assigned roles as read-only fields. I use the same login email across all my roles.

### AC-02 — Restrict account details to the signed-in user

- **Given** I am signed in as a Coordinator, an Administrator or both
- **When** I open Mijn account while managing another person’s account or acting on their behalf
- **Then** I see my own account details. The application keeps the other person’s login email private under BR-013.

### AC-03 — Keep the login email read-only in the first release

- **Given** I am signed in with any combination of roles
- **When** I view my login email in Mijn account
- **Then** I can read the address but cannot change it. The screen offers no action to edit or replace the address.

## Related specifications

BR-013 governs login email privacy across the application, including account administration, delegated actions, profiles, planning, reports and downloads. Only the account owner may see their login email.

- **Business rules** — [BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-108 screen layout](https://drive.google.com/open?id=1lQclfm5bWbXMiGg8tByG0cEyOngyz3ED) · [Desktop JPG](https://drive.google.com/open?id=1IB5sei1rdIBOFxnes0veKzyNlImMRToO) · [Mobile JPG](https://drive.google.com/open?id=11igGHujaF4AVBAg1u-3VIoLQ1WMNOSY9)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
