# US-501 — Assign a Volunteer to a task

## User story

As a Coordinator, I want to choose a Volunteer for a scheduled task so that I can fill a position with someone willing and able to do the work.

## Description

1. Select a scheduled activity and one of its tasks.
2. Check the required staffing and existing assignments.
3. Compare eligible Volunteers by name, availability, assigned working days versus monthly maximum and applicable warnings.
4. Choose a Volunteer manually, review applicable warnings and check the resulting assignment.

## Preconditions

- I am signed in with the Coordinator role.
- A scheduled activity has a task and a Volunteer exists.

## Acceptance criteria

### AC-01 — Manual choice

- **Given** two Volunteers are eligible and one position remains  
- **When** I assign one of them  
- **Then** the chosen Volunteer appears on that task and the other remains unassigned to it. No ranking or automatic selection is required.

### AC-02 — Eligibility is mandatory

- **Given** a task is short of staff and its original task definition is absent from the Volunteer’s eligible tasks  
- **When** I try to assign that Volunteer, even if available  
- **Then** the system rejects the assignment and identifies the eligibility issue. An empty eligibility list qualifies for no task.

### AC-03 — Match the original definition

- **Given** a task definition has been renamed or removed  
- **When** I assign a Volunteer to an existing task with room  
- **Then** the retained definition identity determines eligibility. A matching retained reference qualifies and an identical name with a different identity does not.

### AC-04 — Prevent overstaffing

- **Given** two distinct Volunteers fill a task requiring two  
- **When** I try to add a third distinct Volunteer  
- **Then** the system rejects the change, explains that the task is full and keeps the original assignments.

### AC-05 — Warnings allow a decision

- **Given** an eligible Volunteer is unavailable and assigning them would exceed their monthly maximum  
- **When** I assign them to an open position  
- **Then** both warnings are visible for review and I can keep the assignment. The Volunteer counts towards coverage.

### AC-06 — Apply role permissions

- **Given** a user has only the Volunteer or Administrator role  
- **When** they attempt to assign a Volunteer  
- **Then** the system denies the change. A Coordinator can assign without holding the Volunteer role and must meet the same eligibility rules if assigning themselves as a Volunteer.

### AC-07 — Show only eligible Volunteers

- **Given** a task has an open position  
- **When** I open the selection list  
- **Then** I see only Volunteers whose current eligibility includes the task’s original definition. Ineligible Volunteers are omitted even if available.

### AC-08 — Show candidate details and warnings before selection

- **Given** an eligible Volunteer is a candidate for an open position  
- **When** I review the selection list  
- **Then** I see their name, availability on the Belgian-local start date, distinct assigned working days for that month and year, monthly maximum or indication of no limit, and all warnings that would apply if assigned.
- **And** the Volunteer remains visible and selectable even if unavailable, already assigned that day, assigned to an overlapping activity or above the monthly maximum after assignment.

### AC-09 — No eligible Volunteers

- **Given** no Volunteer is eligible for the selected task  
- **When** I open the selection list  
- **Then** the list is empty and displays “Er zijn geen vrijwilligers die voor deze taak in aanmerking komen.”

## Related specifications

- **Business rules** — [BR-004, BR-005, BR-006, BR-007, BR-008, BR-010, BR-012](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No Epic 5 screen or wireframe linked yet.
- **Related stories** — [US-201](https://drive.google.com/open?id=1P7QxKVV_ZFeasP_2pAquHUNcq86vHOKg) · [US-203](https://drive.google.com/open?id=1LMXq7hXN6UHOR6T_f_2MCINkURxikLTP) · [US-503](US-503-check-task-coverage-and-identify-shortages.md) · [US-504](US-504-check-availability-and-monthly-commitments.md) · [US-505](US-505-review-assignment-conflicts.md)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [users and roles](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Open items

None.
