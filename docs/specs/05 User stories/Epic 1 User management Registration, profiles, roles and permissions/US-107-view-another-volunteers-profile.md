# US-107 — Find users and view their profiles

## User story

As a signed-in user, I want to find other users by name and view their profiles so I can check task eligibility and monthly limits where applicable.

## Description

1. Open Gebruikers zoeken and browse the alphabetical list or filter it by all or part of a name.
2. Select any listed profile to view it read-only. Accounts without a profile appear by name only.
3. Choose Alle gebruikers to return to the same results.

## Preconditions

- The viewer is signed in.
- Anonymised former users are excluded from all user lists and profile access. Removing a role alone does not anonymise an account.

## Acceptance criteria

### AC-01 — View any existing profile

- **Given** a signed-in user, including an Administrator with no other role
- **When** they open any profile of another non-anonymised user, regardless of that person’s roles
- **Then** they see the user’s name in a read-only view. Volunteer profiles also show eligible task types and maximum working days per month. Login emails remain private.

### AC-02 — Exclude anonymised former users

- **Given** an account has been anonymised under US-103
- **When** any user browses a user list, searches by original or dummy name, or requests the profile through a saved link or an earlier result
- **Then** the former user never appears in the list or results. The application denies profile access and clears any previously displayed details.

### AC-03 — Find other users by name

- **Given** any signed-in user opens Gebruikers zoeken
- **When** they browse or filter by all or part of a name
- **Then** show each matching non-anonymised account except the viewer once, alphabetically by displayed name. Include users who lost the Volunteer role and accounts without roles or profiles. Show names only and link to each existing profile.

### AC-04 — Clear a filter with no matches

- **Given** a name filter matches no other users
- **When** the application shows “Geen gebruikers gevonden” and the viewer clears the filter
- **Then** the full alphabetical list reappears.

### AC-05 — Return to the directory

- **Given** a signed-in user selects a profile from the filtered list
- **When** they return from the read-only profile using “Alle gebruikers”
- **Then** the directory restores the filter and returns keyboard focus to the selected user.

### AC-06 — Distinguish an empty list from unavailable information

- **Given** the selected Volunteer profile has loaded
- **When** the application displays the profile fields
- **Then** a confirmed empty list under “Inzetbaar voor” shows “Nog geen taken ingesteld”. If the application cannot retrieve the task list or monthly maximum, only the affected field shows “Niet beschikbaar”. Other available values remain visible.

### AC-07 — Show the monthly maximum

- **Given** the monthly information for the displayed month and year is available
- **When** the viewer reads “Maximum per maand”
- **Then** the field shows “Geen maandlimiet” if no limit is set, “0 werkdagen” for an explicit zero, or the recorded number of working days for a positive limit.

### AC-08 — Handle an unavailable profile

- **Given** the viewer selects an existing profile
- **When** the application cannot load the selected profile
- **Then** it shows “Profiel niet beschikbaar” and offers “Probeer opnieuw”. No details from the previous profile remain visible.

## Related specifications

- **Related story** — [US-106 — View my Volunteer profile](https://drive.google.com/open?id=1guDSgf9PlksI9eJseDkQ210K2x8bu5BD) uses the same labels for an empty task list and monthly limits.
- **Business rules** — [BR-005, BR-008, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-107 screen layout](https://drive.google.com/open?id=1MFa3dPGZOxImYSwLLw0mj2QkB8wEFXYf) · [Desktop JPG](https://drive.google.com/open?id=1zBrUbAN0MIUBTJ8PbNajXlcEBRug8NCF) · [Mobile JPG](https://drive.google.com/open?id=1oQv_ZQ-ljrNj4FHXelIeg964q-NFuMbe)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
