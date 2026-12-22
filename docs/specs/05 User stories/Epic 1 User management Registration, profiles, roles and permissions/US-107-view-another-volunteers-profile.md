# US-107 — View another Volunteer’s profile

## User story

As a Volunteer or Coordinator, I want to consult another Volunteer’s profile so that I can check their task eligibility and monthly limit.

## Description

1. Open Vrijwilligers and browse the alphabetical list or filter it by all or part of a name.
2. Select a Volunteer to view their name, eligible task types and monthly maximum in a read-only profile.
3. Choose Alle vrijwilligers to return to the same results.

## Preconditions

- A Volunteer profile exists for the person of interest.

## Acceptance criteria

### AC-01 — View another Volunteer’s profile

- **Given** the viewer holds either Volunteer or Coordinator  
- **When** they consult another Volunteer’s profile  
- **Then** they see the name, eligible task types and maximum working days per month without the person’s email.

### AC-02 — Administrator alone

- **Given** the viewer holds only Administrator  
- **When** they request another Volunteer’s profile  
- **Then** the application denies access to that profile.

### AC-03 — Find a Volunteer by name

- **Given** a Volunteer or Coordinator opens Vrijwilligers
- **When** they browse the list or filter by all or part of a name
- **Then** the application lists Volunteers alphabetically by displayed name and keeps matching names in that order. The directory uses names only and never exposes login emails.

### AC-04 — Clear a filter with no matches

- **Given** a name filter matches no Volunteers
- **When** the application shows “Geen vrijwilligers gevonden” and the viewer clears the filter
- **Then** the full alphabetical list reappears.

### AC-05 — Return to the directory

- **Given** the viewer selects a Volunteer from the filtered list
- **When** they return from the read-only profile using “Alle vrijwilligers”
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
