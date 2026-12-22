# US-106 — View my Volunteer profile

## User story

As a Volunteer, I want to see my Volunteer profile so that I can check which tasks I am eligible for and my monthly limit.

## Description

1. Access my own Volunteer profile.
2. Review my name, eligible task types and maximum working days per month.

## Preconditions

- The account has the Volunteer role and a linked profile.

## Acceptance criteria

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

## Related specifications

- **Related story** — [US-104 — Assign a role](https://drive.google.com/open?id=1ZqhGGGsIg_Lzpae3NFtnpcQE_l3-oXtc) defines the initial Volunteer profile settings.
- **Business rules** — [BR-005, BR-008, BR-009, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-106 screen layout](https://drive.google.com/open?id=1SzGGNpFgO9rpmA3rm_WFFp9KbnEb6JrP) · [Desktop JPG](https://drive.google.com/open?id=1P6fPuDhF4cuOQUR27wzUDMLwj5Bvv7TB) · [Mobile JPG](https://drive.google.com/open?id=1VlWm_GY5pmgJ9ZuOU-jrJVFd_gK-PlPE)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
