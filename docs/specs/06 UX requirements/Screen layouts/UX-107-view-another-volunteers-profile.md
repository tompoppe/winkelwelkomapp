# UX-107 — Vrijwilligersprofiel

**User role** — a Volunteer or Coordinator  
**Related story** — [US-107](https://docs.google.com/document/d/11qzX4IMJDcRWvC5IEFmMybV2rRs_SLW7/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-005, BR-008, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-106 — Mijn profiel](https://drive.google.com/open?id=1SzGGNpFgO9rpmA3rm_WFFp9KbnEb6JrP) · [UX-110 — Beschikbaarheid](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No)

## User goal

Consult another Volunteer’s profile so that I can check their task eligibility and monthly limit.

## Entry and exit

Open Vrijwilligers to browse all Volunteers alphabetically by displayed name. Filter by all or part of a name, then select a name to open the read-only profile. Keep login emails private in the directory, search and profile. Return to the results with the filter and keyboard focus preserved.

## Layout and wireframes

Show Vrijwilligers context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

| View | Wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1zBrUbAN0MIUBTJ8PbNajXlcEBRug8NCF/view?usp=drivesdk) | Je bekijkt het profiel van Milan Jacobs. |
| Mobile | [Mobile](https://drive.google.com/file/d/1oQv_ZQ-ljrNj4FHXelIeg964q-NFuMbe/view?usp=drivesdk) | Same selection and feedback |

## Interactions

| Control | Action | Response |
| --- | --- | --- |
| Zoeken op naam | Enter or clear text | Filter the alphabetical list by full or partial name. Clearing the filter restores the full list. |
| Vrijwilligers | Select a name | Open the selected profile and clear the previous person’s details immediately. |
| Naam | Read | Show the selected Volunteer’s name |
| Inzetbaar voor | Read | List the eligible task types |
| Maximum per maand | Read | Show the maximum working days for the displayed month and year |
| Alle vrijwilligers | Activate | Restore the directory search and selection |

## Screen states

When a filter matches no names, show “Geen vrijwilligers gevonden” and keep the filter available so the viewer can clear it.

After the profile loads, display each field independently.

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
