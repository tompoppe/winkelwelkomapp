# US-306 — Define staffing requirements

## User story

As a Coordinator, I want to adjust the number of volunteers required for each task on a scheduled date so that staffing reflects that occurrence’s needs.

## Description

1. Open a task in the scheduled activity.
2. Review its required and actual staffing.
3. Enter the revised requirement and save.
4. Check the updated number of unfilled positions.

## Preconditions

- The signed-in user holds the Coordinator role.
- The scheduled activity contains the task.

## Acceptance criteria

### AC-01 — Adjust a single requirement

- **Given** two occurrences use the same task type with a default of two
- **When** I raise one requirement to three after report generation
- **Then** only the selected task requires three. The shared default, other occurrence and earlier report remain unchanged.

### AC-02 — Reject invalid counts

- **Given** a task has no assignments
- **When** I submit zero, a negative number or a fraction
- **Then** the requirement remains unchanged because only positive integers are valid.

### AC-03 — Prevent overstaffing

- **Given** three distinct Volunteers are assigned
- **When** I try to reduce the requirement to two
- **Then** the reduction is rejected. A requirement of three is allowed.

### AC-04 — Count actual coverage

- **Given** a task requires three Volunteers and has two references to the same Volunteer
- **When** I review the staffing
- **Then** one position is filled and two are unfilled. The duplicate is flagged separately.

### AC-05 — Enforce Coordinator permissions

- **Given** a signed-in user holds only the Volunteer or Administrator role
- **When** they attempt to change an activity-specific requirement through a direct request
- **Then** the operation is denied and current planning remains unchanged.

## Open questions

1. Should Coordinators be able to adjust staffing during creation as well as afterwards?
2. If several tasks are edited together, should one invalid change prevent all changes from being saved?

## Related specifications

- **Related stories** — [US-302 — Maintain an activity](US-302-maintain-an-activity.md) · [US-305 — Define required tasks](US-305-define-required-tasks.md) · [US-307 — View activity overview](US-307-view-activity-overview.md)
- **Business rules** — [BR-003, BR-004, BR-006, BR-010, BR-011](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No screen reference identified.
- **Sources** — [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA), [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Outside the scope of this story

- Changing the shared default or assigning Volunteers.
