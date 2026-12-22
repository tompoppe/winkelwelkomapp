# UX-106 — Mijn profiel

**User role** — a Volunteer  
**Related story** — [US-106](https://docs.google.com/document/d/1guDSgf9PlksI9eJseDkQ210K2x8bu5BD/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-005, BR-008, BR-009, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-107 — Vrijwilligersprofiel](https://drive.google.com/open?id=1MFa3dPGZOxImYSwLLw0mj2QkB8wEFXYf) · [UX-108 — Mijn account](https://drive.google.com/open?id=1lQclfm5bWbXMiGg8tByG0cEyOngyz3ED)

## User goal

See my Volunteer profile so that I can check which tasks I am eligible for and my monthly limit.

## Entry and exit

Open Mijn profiel from personal navigation. Read the signed-in Volunteer record even when the owner also coordinates. Return to Overzicht.

## Layout and wireframes

Show Mijn profiel context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

| View | Wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1P6fPuDhF4cuOQUR27wzUDMLwj5Bvv7TB/view?usp=drivesdk) | Dit zijn de taken waarvoor je ingepland kan worden. |
| Mobile | [Mobile](https://drive.google.com/file/d/1VlWm_GY5pmgJ9ZuOU-jrJVFd_gK-PlPE/view?usp=drivesdk) | Same selection and feedback |

## Interactions

| Control | Action | Response |
| --- | --- | --- |
| Naam | Read | Show the current record value |
| Inzetbaar voor | Read | List eligible task types or show “Nog geen taken ingesteld” when the list is empty |
| Maximum per maand | Read | Show the maximum number of working days for the displayed month and year |
| Naar overzicht | Activate | Return to Overzicht |

## Screen states

Once the profile loads, display the two fields independently. A new Volunteer with no eligible tasks and no monthly maximum sees both “Nog geen taken ingesteld” and “Geen maandlimiet”.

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
- **When** the Volunteer views Mijn profiel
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
