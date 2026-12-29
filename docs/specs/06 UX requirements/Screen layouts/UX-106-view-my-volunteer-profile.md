# UX-106 — Mijn profiel

**User role** — a Volunteer  
**Related story** — [US-106](https://docs.google.com/document/d/1guDSgf9PlksI9eJseDkQ210K2x8bu5BD/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-005, BR-008, BR-009, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-107 — Vrijwilligersprofiel](https://drive.google.com/open?id=1MFa3dPGZOxImYSwLLw0mj2QkB8wEFXYf) · [UX-108 — Mijn account](https://drive.google.com/open?id=1lQclfm5bWbXMiGg8tByG0cEyOngyz3ED)

## Implemented profile layout

[Current design and interactions](../../../ux/profile/README.md) · [Desktop](../../../ux/profile/availability-desktop.jpg) · [Mobile](../../../ux/profile/availability-mobile.jpg)

The two tabs are **Beschikbaarheid** and **Taken**. Both offer **Naar overzicht**. The calendar arrows select the month for available dates, the editable maximum and the comparison with the saved maximum. One **Opslaan** or **Annuleren** covers all draft dates and limits across months. Assistance retains **Planning** outside the tabs. These screens supersede earlier profile wireframes.

## Entry and exit

Open **Mijn gegevens** to edit the signed-in Volunteer's own record, including when that person also coordinates. The account menu identifies the signed-in person. **Naar overzicht** returns to Overzicht.

## Tabs

| Tab | Contents |
| --- | --- |
| Beschikbaarheid | Default tab. Select dates on the calendar and edit Maximum per maand for the same month. View scheduled working days and the comparison against the saved maximum. |
| Taken | Edit the Inzetbaar voor checklist. The empty selection shows “Nog geen taken ingesteld”. |

## Screen states

| Monthly maximum | Display under Maximum per maand |
| --- | --- |
| No entry for the displayed month and year | Geen maandlimiet |
| Explicit zero | 0 werkdagen |
| One working day | 1 werkdag |
| More than one working day | The recorded number followed by “werkdagen” |

If the profile cannot load, show “Profiel niet beschikbaar” with “Probeer opnieuw”. Wait for a successful response before showing either field.

Announce loading and prevent repeat submission while pending. For a network failure show Probeer opnieuw and verify current data before retrying. On denied access clear restricted content and offer a safe return.

## Accessibility

Use semantic headings and persistent labels. Follow visual order by keyboard with visible focus and 44 px targets. Associate errors with fields and focus the first invalid field. Announce blocking feedback as an alert and success as a status. Support reflow at 320 CSS px.

## Acceptance checks from US-106

### AC-01 — View my Volunteer profile

- **Given** a Volunteer also holds the Coordinator role  
- **When** they view their own Volunteer profile  
- **Then** the displayed name, eligible task types and monthly maximum match their Volunteer record.

### AC-02 — Coordinator without a Volunteer role

- **Given** a Coordinator has no Volunteer role  
- **When** they request personal Volunteer self-service  
- **Then** no personal Volunteer profile is made available through the Coordinator role.

### AC-03 — No eligible tasks

- **Given** the Volunteer’s profile has loaded and the eligible task list is empty
- **When** the Volunteer opens Taken in Mijn profiel
- **Then** Inzetbaar voor shows “Nog geen taken ingesteld”.

### AC-04 — No monthly maximum set

- **Given** the Volunteer has no maximum set for the displayed month and year
- **When** the Volunteer views Mijn profiel
- **Then** Maximum per maand shows “Geen maandlimiet”.

### AC-05 — Monthly maximum set to zero

- **Given** the Volunteer’s maximum for the displayed month and year is explicitly set to zero
- **When** the Volunteer views Mijn profiel
- **Then** Maximum per maand shows “0 werkdagen”.

### AC-06 — Profile unavailable

- **Given** the Volunteer has access to their profile
- **When** the application cannot load the profile
- **Then** it shows “Profiel niet beschikbaar” and offers “Probeer opnieuw”. It leaves the task list and monthly maximum undisplayed until the profile loads.
