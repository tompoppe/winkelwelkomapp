# US-307 — View activity overview

## User story

As a Coordinator, I want to review activities, dates and task staffing together so that I can identify where volunteers are still needed.

## Description

1. Open the activity overview.
2. Identify the occurrence by its activity name and scheduled interval.
3. Review required staffing, actual staffing and unfilled positions by task.

## Preconditions

- The signed-in user holds the Coordinator role.
- Current planning is available to the Coordinator.

## Acceptance criteria

### AC-01 — Distinguish occurrences

- **Given** two activities share a copied name and start on the same day at different times
- **When** I consult the overview
- **Then** I can distinguish their intervals in Belgian local time and see the tasks for each occurrence.

### AC-02 — Identify shortages

- **Given** one task requires three Volunteers and has one assigned, another requires two and has none, and a third is fully staffed
- **When** I review their coverage
- **Then** the first two each show two unfilled positions and the third shows no shortage.

### AC-03 — Show current planning

- **Given** one activity has lost its source definition and another has been deleted
- **When** I review current activities
- **Then** the first remains readable using its copied data and the deleted activity is absent.

### AC-04 — Enforce Coordinator permissions

- **Given** a signed-in user holds only the Volunteer or Administrator role
- **When** they attempt to change staffing from the overview through a direct request
- **Then** the operation is denied and current planning remains unchanged.

## Open questions

1. Which date range and ordering should appear initially? Should a date filter include activities that started earlier but overlap the range?
2. Which filters or views are needed, and what should appear when there are no results?
3. Which other roles, if any, may consult this overview?

## Related specifications

- **Related stories** — [US-303 — Schedule activity dates](US-303-schedule-activity-dates.md) · [US-305 — Define required tasks](US-305-define-required-tasks.md) · [US-306 — Define staffing requirements](US-306-define-staffing-requirements.md)
- **Business rules** — [BR-002, BR-004, BR-010, BR-014](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No screen reference identified.
- **Sources** — [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA), [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Outside the scope of this story

- Assignment editing (Epic 5) and planning reports (Epic 6).
