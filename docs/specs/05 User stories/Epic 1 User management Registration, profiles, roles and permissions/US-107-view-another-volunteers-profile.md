# US-107 — Search for other users and view permitted Volunteer profiles

## User story

As a signed-in user, I want to find any other user by name, regardless of either person’s roles or profile.

As a Volunteer or Coordinator, I want to consult another Volunteer’s profile so that I can check their task eligibility and monthly limit.

## Description

1. Open Gebruikers zoeken and browse the alphabetical list or filter it by all or part of a name.
2. If you hold the Volunteer or Coordinator role, select a current Volunteer to view their name, eligible task types and monthly maximum in a read-only profile.
3. Choose Alle gebruikers to return to the same results.

## Preconditions

- Search requires sign-in. The person being searched for needs only a user account.
- Viewing a Volunteer profile requires a viewer with the Volunteer or Coordinator role and a current Volunteer as the selected user.

## Acceptance criteria

### AC-01 — View another Volunteer’s profile

- **Given** the viewer holds either Volunteer or Coordinator  
- **When** they consult another Volunteer’s profile  
- **Then** they see the name, eligible task types and maximum working days per month without the person’s email.

### AC-02 — Administrator alone

- **Given** the viewer holds only Administrator and can find a Volunteer by name  
- **When** they request another Volunteer’s profile  
- **Then** the application denies access to that profile.

### AC-03 — Find any other user by name

- **Given** any signed-in user, including an Administrator without other roles, opens Gebruikers zoeken
- **When** they browse the list or filter by all or part of a name
- **Then** the directory lists every matching user except the viewer, alphabetically by displayed name. Include each account once, regardless of roles or profile, including former Volunteers and accounts with no role. Show names only and never expose login emails.

### AC-04 — Clear a filter with no matches

- **Given** a name filter matches no other users
- **When** the application shows “Geen gebruikers gevonden” and the viewer clears the filter
- **Then** the full alphabetical list reappears.

### AC-05 — Return to the directory

- **Given** a Volunteer or Coordinator selects a current Volunteer from the filtered list
- **When** they return from the read-only profile using “Alle gebruikers”
- **Then** the directory restores the filter and returns keyboard focus to the selected Volunteer.

### AC-06 — Distinguish an empty list from unavailable information

- **Given** the selected profile has loaded
- **When** the application displays the profile fields
- **Then** a confirmed empty list under “Inzetbaar voor” shows “Nog geen taken ingesteld”. If the application cannot retrieve the task list or monthly maximum, only the affected field shows “Niet beschikbaar”. Other available values remain visible.

### AC-07 — Show the monthly maximum

- **Given** the monthly information for the displayed month and year is available
- **When** the viewer reads “Maximum per maand”
- **Then** the field shows “Geen maandlimiet” if no limit is set, “0 werkdagen” for an explicit zero, or the recorded number of working days for a positive limit.

### AC-08 — Handle an unavailable profile

- **Given** the viewer selects another Volunteer
- **When** the application cannot load the selected profile
- **Then** it shows “Profiel niet beschikbaar” and offers “Probeer opnieuw”. No details from the previous profile remain visible.

## Related specifications

- **Related story** — [US-106 — View my Volunteer profile](https://drive.google.com/open?id=1guDSgf9PlksI9eJseDkQ210K2x8bu5BD) uses the same labels for an empty task list and monthly limits.
- **Business rules** — [BR-005, BR-008, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-107 screen layout](https://drive.google.com/open?id=1MFa3dPGZOxImYSwLLw0mj2QkB8wEFXYf) · [Desktop JPG](https://drive.google.com/open?id=1zBrUbAN0MIUBTJ8PbNajXlcEBRug8NCF) · [Mobile JPG](https://drive.google.com/open?id=1oQv_ZQ-ljrNj4FHXelIeg964q-NFuMbe)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
