# US-305 — Define required tasks

## User story

As a Coordinator, I want to use the tasks defined for an activity type so that each occurrence includes all required work.

## Description

1. Select the configured activity type when creating an activity.
2. Save the occurrence.
3. Review the tasks and their initial staffing requirements.

## Preconditions

- The signed-in user holds the Coordinator role.
- An Administrator has associated the activity type with one or more existing task definitions.

## Acceptance criteria

### AC-01 — Include every configured task once

- **Given** the type has two associated task definitions
- **When** I create an activity
- **Then** it contains two separately identified tasks. Each retains its original definition identity and copies its name, definition and shared staffing default.

### AC-02 — Enforce the complete set

- **Given** an operation would omit, remove, duplicate or add an unrelated task
- **When** the operation is submitted
- **Then** the invalid task set is rejected and no incomplete occurrence is saved.

### AC-03 — Keep existing tasks intact

- **Given** an Administrator changes the associations for future occurrences
- **When** I compare an existing occurrence with a new one
- **Then** the earlier task set is intact and the new occurrence follows the current configuration.

### AC-04 — Enforce Coordinator permissions

- **Given** a signed-in user holds only the Volunteer or Administrator role
- **When** they attempt to create an occurrence with its tasks through a direct request
- **Then** the operation is denied and current planning remains unchanged.

## Open questions

1. Should the Coordinator see a preview of the mandatory tasks before saving?
2. How should an invalid configuration be reported to the Coordinator and Administrator?

## Related specifications

- **Related stories** — [US-301 — Create an activity](US-301-create-an-activity.md) · [US-306 — Define staffing requirements](US-306-define-staffing-requirements.md) · [US-201 — Maintain task eligibility](https://drive.google.com/open?id=1P7QxKVV_ZFeasP_2pAquHUNcq86vHOKg)
- **Business rules** — [BR-001, BR-002, BR-003, BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No screen reference identified.
- **Sources** — [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA), [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Outside the scope of this story

- Editing task associations in the application. Administrators configure these directly in the database for the first release. Volunteer eligibility is covered by US-201.
