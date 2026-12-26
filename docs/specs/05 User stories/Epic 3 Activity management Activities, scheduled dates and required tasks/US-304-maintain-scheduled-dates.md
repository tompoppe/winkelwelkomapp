# US-304 — Maintain scheduled dates

## User story

As a Coordinator, I want to reschedule a scheduled occurrence so that current planning reflects changes.

## Description

1. Select the occurrence and check its start and end.
2. Enter the revised start and end in Belgian local time.
3. Save and review the updated schedule.

## Preconditions

- The signed-in user holds the Coordinator role.
- A scheduled activity exists.

## Acceptance criteria

### AC-01 — Reschedule an occurrence

- **Given** the proposed Belgian-local end is later than the start and the interval is unique for this type
- **When** I save the revised interval
- **Then** the same occurrence has the new times. Its new start date determines daily and monthly attribution. Earlier reports remain unchanged.

### AC-02 — Exclude the current activity

- **Given** no other activity has the same original type and interval
- **When** I save the existing times unchanged
- **Then** the activity does not conflict with itself.

### AC-03 — Reject a conflicting change

- **Given** another occurrence of the same original type already uses the proposed interval, or the end is no later than the start
- **When** I submit the change
- **Then** the original data remains intact. A duplicate cannot be overridden, even during concurrent edits or when the source definition is gone.

### AC-04 — Enforce Coordinator permissions

- **Given** a signed-in user holds only the Volunteer or Administrator role
- **When** they attempt to reschedule an occurrence through a direct request
- **Then** the operation is denied and current planning remains unchanged.

## Open questions

1. When dates change, what happens to existing assignments and how should affected Volunteers learn of the change?
2. What Dutch duplicate message should be shared with US-303?

## Related specifications

- **Related stories** — [US-302 — Maintain an activity](US-302-maintain-an-activity.md) · [US-303 — Schedule activity dates](US-303-schedule-activity-dates.md) · [US-308 — Delete an activity](US-308-delete-an-activity.md)
- **Business rules** — [BR-002, BR-006, BR-007, BR-008, BR-010, BR-011, BR-014](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No screen reference identified.
- **Sources** — [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA), [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Outside the scope of this story

- Deleting an activity (US-308).
