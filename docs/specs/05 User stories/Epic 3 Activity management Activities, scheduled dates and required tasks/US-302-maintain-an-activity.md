# US-302 — Maintain an activity

## User story

As a Coordinator, I want to update an existing activity so that the planning reflects changes to that occurrence.

## Description

1. Open the scheduled activity.
2. Review its copied details, dates and task requirements.
3. Change the dates under US-304 or staffing under US-306 and save.
4. Reopen the activity to check the change.

## Preconditions

- The signed-in user holds the Coordinator role.
- The scheduled activity exists.

## Acceptance criteria

### AC-01 — Keep the same occurrence

- **Given** several activities share a source type
- **When** I save a valid change to one occurrence
- **Then** the selected activity retains its identity and the other occurrences and shared configuration remain unchanged.

### AC-02 — Maintain an activity after configuration changes

- **Given** the original type or a task definition has been renamed or removed
- **When** I open the activity and adjust a valid staffing requirement
- **Then** the change succeeds using the stored data. The copied names, descriptions, task set and original references remain intact.

### AC-03 — Maintain planning after reporting

- **Given** a report already includes this activity
- **When** I save a permitted change
- **Then** current planning reflects the change and the earlier report remains unchanged.

### AC-04 — Enforce Coordinator permissions

- **Given** a signed-in user holds only the Volunteer or Administrator role
- **When** they attempt to edit an occurrence through a direct request
- **Then** the operation is denied and current planning remains unchanged.

## Open questions

1. May a Coordinator edit the copied activity name or description for one occurrence? If so, which fields are mandatory?
2. Can the source type ever be replaced, or must the Coordinator create another occurrence?

## Related specifications

- **Related stories** — [US-301 — Create an activity](US-301-create-an-activity.md) · [US-304 — Maintain scheduled dates](US-304-maintain-scheduled-dates.md) · [US-306 — Define staffing requirements](US-306-define-staffing-requirements.md)
- **Business rules** — [BR-001, BR-002, BR-003, BR-010, BR-011](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No screen reference identified.
- **Sources** — [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA), [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Outside the scope of this story

- Changing shared configuration or replacing the task set of an existing activity.
