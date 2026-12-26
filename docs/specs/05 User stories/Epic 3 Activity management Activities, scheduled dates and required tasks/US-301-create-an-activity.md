# US-301 — Create an activity

## User story

As a Coordinator, I want to create an activity from a configured type so that I can organise volunteer work for a specific occasion.

## Description

1. Select an activity type.
2. Enter the start and end under US-303.
3. Save and review the activity and its required tasks.

## Preconditions

- The signed-in user holds the Coordinator role.
- A valid activity type with at least one associated task definition exists.

## Acceptance criteria

### AC-01 — Create one occurrence

- **Given** I have selected a valid type and a valid, non-duplicate interval
- **When** I save the activity
- **Then** the activity has its own identity, retains the original type identity and contains the copied name, description and complete task set under US-305.

### AC-02 — Reject incomplete configuration

- **Given** the selected type has no tasks or references a missing task definition
- **When** I try to create the activity
- **Then** no activity or partial task set is created.

### AC-03 — Prevent simultaneous duplicates

- **Given** two Coordinators submit the same type and interval
- **When** both requests are processed
- **Then** only one occurrence is created. The rejected request leaves no extra tasks.

### AC-04 — Enforce Coordinator permissions

- **Given** a signed-in user holds only the Volunteer or Administrator role
- **When** they attempt to create an activity through a direct request
- **Then** the operation is denied and current planning remains unchanged.

## Open questions

1. Which details should I see when choosing between activity types?
2. If the configuration changes while I am entering dates, should I review the updated details before saving?

## Related specifications

- **Related stories** — [US-303 — Schedule activity dates](US-303-schedule-activity-dates.md) · [US-305 — Define required tasks](US-305-define-required-tasks.md)
- **Business rules** — [BR-001, BR-002, BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No screen reference identified.
- **Sources** — [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA), [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Outside the scope of this story

- Creating or editing activity types in the application. Administrators maintain configuration directly in the database.
