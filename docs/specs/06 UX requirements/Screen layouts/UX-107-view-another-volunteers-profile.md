# UX-107 — Gebruikers zoeken en profielen bekijken

**User role** — any signed-in user  
**Related story** — [US-107](https://docs.google.com/document/d/11qzX4IMJDcRWvC5IEFmMybV2rRs_SLW7/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-005, BR-008, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-106 — Mijn profiel](https://drive.google.com/open?id=1SzGGNpFgO9rpmA3rm_WFFp9KbnEb6JrP) · [UX-110 — Beschikbaarheid](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No)

## User goal

Find any other user by name. View their profiles and check task eligibility and monthly limits where applicable.

## Entry and exit

Open Gebruikers zoeken to browse all other users alphabetically by displayed name. Filter by all or part of a name. Every signed-in user can find every other non-anonymised account by full or partial displayed name and view all existing profiles read-only, regardless of either person’s roles. Include accounts without roles or profiles. Show names only in results and keep login emails private. Never list anonymised former users or allow anyone to open their profiles, even by direct link. Viewing a profile grants no account management or assistance permissions. Keep login emails private in the directory, search and profile. Return to the results with the filter and keyboard focus preserved.

## Layout and wireframes

Show Gebruikers zoeken, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

| View | Wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1zBrUbAN0MIUBTJ8PbNajXlcEBRug8NCF/view?usp=drivesdk) | Je bekijkt het profiel van Milan Jacobs. |
| Mobile | [Mobile](https://drive.google.com/file/d/1oQv_ZQ-ljrNj4FHXelIeg964q-NFuMbe/view?usp=drivesdk) | Same selection and feedback |

## Interactions

| Control | Action | Response |
| --- | --- | --- |
| Zoeken op naam | Enter or clear text | Filter the alphabetical list by full or partial name. Clearing the filter restores the full list. |
| Gebruikers zoeken | Browse results | Open any listed profile read-only. Show accounts without profiles as names only. Clear previous details on selection. If the account has since been anonymised, remove it from results and show no profile details. |
| Naam | Read | Show the selected user’s name |
| Inzetbaar voor | Read | List the eligible task types |
| Maximum per maand | Read | Show the maximum working days for the displayed month and year |
| Alle gebruikers | Activate | Restore the directory search and selection |

## Screen states

When a filter matches no names, show “Geen gebruikers gevonden” and keep the filter available so the viewer can clear it.

Show the name on each profile. Display the following fields independently on Volunteer profiles.

| Field | Condition | Display |
| --- | --- | --- |
| Inzetbaar voor | Confirmed empty list | Nog geen taken ingesteld |
| Maximum per maand | No limit set for this month and year | Geen maandlimiet |
| Maximum per maand | Recorded zero | 0 werkdagen |
| Maximum per maand | Positive limit | 1 werkdag or the number followed by “werkdagen” |
| Either field | Its value could not be retrieved | Niet beschikbaar |

If the entire profile fails to load, show “Profiel niet beschikbaar” and offer “Probeer opnieuw”. Keep all previous profile details hidden.

Announce loading and prevent repeat submission while pending. For a network failure show Probeer opnieuw and verify current data before retrying. On denied access clear restricted content and offer a safe return.

## Accessibility

Use semantic headings and persistent labels. Follow visual order by keyboard with visible focus and 44 px targets. Associate errors with fields and focus the first invalid field. Announce blocking feedback as an alert and success as a status. Support reflow at 320 CSS px.

## Acceptance checks from US-107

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
