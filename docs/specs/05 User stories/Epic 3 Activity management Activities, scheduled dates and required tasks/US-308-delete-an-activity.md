# US-308 — Delete an activity

## User story

As a Coordinator, I want to delete a scheduled activity so that its tasks and assignments no longer count towards current planning.

## Description

1. Identify the scheduled occurrence by its name and start and end times.
2. Delete the selected occurrence.
3. Review current planning and the affected Volunteers’ monthly assignment counts.

## Preconditions

- The signed-in user holds the Coordinator role.
- The scheduled activity exists.

## Acceptance criteria

### AC-01 — Delete any scheduled occurrence

- **Given** a past, current or future activity, including one with assigned Volunteers or an earlier planning report
- **When** I delete it
- **Then** the activity disappears from current planning and validation without prior unassignment or report withdrawal.

### AC-02 — Delete dependent records together

- **Given** the activity has tasks and assignments
- **When** I delete it
- **Then** the activity, all its tasks and all their assignments are removed in one operation. If the operation fails, all remain intact.

### AC-03 — Preserve unrelated data

- **Given** another occurrence uses the same configuration or Volunteers
- **When** I delete the selected activity
- **Then** the other occurrence and its assignments, source configuration, Volunteer records, availability, eligibility and monthly commitments remain unchanged.

### AC-04 — Recalculate monthly working days

- **Given** two Volunteers are assigned to the activity and only one has another assignment on the same Belgian-local start date
- **When** I delete the activity
- **Then** that date still counts once for the Volunteer with another assignment. The other Volunteer’s count drops by one in the start month.

### AC-05 — Preserve earlier reports

- **Given** a generated report includes the activity
- **When** I delete it and generate a report for the same period
- **Then** the earlier report remains unchanged and the new report excludes the deleted activity and its assignments.

### AC-06 — Release the interval

- **Given** I deleted an activity and its type is still available
- **When** I schedule an otherwise valid occurrence of that type with the same start and end
- **Then** the deleted occurrence does not trigger a duplicate rejection.

### AC-07 — Enforce Coordinator permissions

- **Given** a user lacks the Coordinator role, including an Administrator or Volunteer without that role
- **When** they attempt deletion, including through a direct request
- **Then** the application denies the request and preserves the activity, tasks and assignments.

## Open questions

1. What confirmation and impact information should appear before deletion?
2. Should affected Volunteers be notified of deletion? If so, how and when?
3. Does cancellation mean deletion under BR-014, or is a separate cancellation status required?

## Related specifications

- **Related stories** — [US-302 — Maintain an activity](US-302-maintain-an-activity.md) · [US-304 — Maintain scheduled dates](US-304-maintain-scheduled-dates.md) · [US-307 — View activity overview](US-307-view-activity-overview.md)
- **Business rules** — [BR-014, BR-002, BR-008, BR-010, BR-011](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No screen reference identified.
- **Sources** — [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA), [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Outside the scope of this story

- Rescheduling an occurrence (US-304), changing the source configuration and choosing how deleted data is stored.
