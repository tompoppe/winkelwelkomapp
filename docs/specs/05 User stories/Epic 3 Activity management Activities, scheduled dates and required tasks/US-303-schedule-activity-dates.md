# US-303 — Schedule activity dates

## User story

As a Coordinator, I want to schedule one or more occurrences of an activity type so that volunteers know which dates to consider for availability.

## Description

1. Select the configured activity type.
2. Enter a start and end date and time in Belgian local time.
3. Save the occurrence and check its scheduled interval.
4. For further dates, use the same type with the corresponding intervals.

## Preconditions

- The signed-in user holds the Coordinator role.
- An activity type is available for scheduling under US-301.

## Acceptance criteria

### AC-01 — Schedule across a month boundary

- **Given** an activity starts on 31 January at 22:00 and ends on 1 February at 01:00 Belgian time
- **When** I save this non-duplicate occurrence
- **Then** it spans both dates. Availability and working-day counts use 31 January only.

### AC-02 — Reject an invalid interval

- **Given** the end equals or precedes the start
- **When** I try to save
- **Then** the activity is not created.

### AC-03 — Allow distinct overlapping occurrences

- **Given** a type is scheduled from 09:00 to 12:00
- **When** I schedule the same type from 10:00 to 12:00 on that day
- **Then** both activities exist. A different type may also use the original interval.

### AC-04 — Block an exact duplicate

- **Given** an existing activity has the same original type identity and start and end times
- **When** I try to schedule it again with different staffing
- **Then** creation is blocked without override or partial data. A copied name change does not bypass this check.

### AC-05 — Enforce Coordinator permissions

- **Given** a signed-in user holds only the Volunteer or Administrator role
- **When** they attempt to schedule an occurrence through a direct request
- **Then** the operation is denied and current planning remains unchanged.

## Open questions

1. Should several dates be entered together, through recurrence, or individually? If entered together, what happens when one date fails?
2. How should users enter ambiguous or nonexistent times during Belgian clock changes?
3. What Dutch wording should explain a duplicate on creation and rescheduling (US-304)?

## Related specifications

- **Related stories** — [US-301 — Create an activity](US-301-create-an-activity.md) · [US-304 — Maintain scheduled dates](US-304-maintain-scheduled-dates.md)
- **Business rules** — [BR-002, BR-006, BR-007, BR-008, BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No screen reference identified.
- **Sources** — [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA), [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Outside the scope of this story

- Collecting availability (Epic 4) and assigning Volunteers (Epic 5).
