# US-502 — Remove or replace a Volunteer

## User story

As a Coordinator, I want to remove or replace a Volunteer on a task so that I can adjust the current planning when circumstances change.

## Description

1. Locate the activity, task and assigned Volunteer.
2. Choose one of two actions for that assignment.
   - **Verwijderen** — Confirm removal to leave the position open.
   - **Vervangen** — Select an eligible replacement using the US-501 selection list, review applicable warnings and confirm the replacement.
3. Review staffing coverage, monthly assigned days for each affected Volunteer and any remaining warnings.

## Preconditions

- I am signed in with the Coordinator role.
- The task has an assigned Volunteer.

## Acceptance criteria

### AC-01 — Leave a position open

- **Given** two Volunteers fill a task requiring two  
- **When** I choose **Verwijderen** and confirm removal of one Volunteer  
- **Then** the other stays assigned and the task shows one vacancy. The task, its requirement and the removed Volunteer’s other assignments remain unchanged.

### AC-02 — Change the Volunteer

- **Given** a task with one position is filled  
- **When** I confirm replacement of its occupant with another eligible Volunteer  
- **Then** the system swaps the Volunteers in a single atomic operation. The position stays filled throughout, with no intermediate vacancy or overstaffing.
- **And** staffing coverage, monthly assigned days for both Volunteers and applicable warnings reflect the revised planning.

### AC-03 — Check eligibility again

- **Given** a Volunteer has lost eligibility since being assigned  
- **When** I validate the unchanged assignment  
- **Then** it remains valid. Removing and re-adding the Volunteer requires current eligibility, as does moving them to another task.

### AC-04 — Recount working days

- **Given** a Volunteer has two assignments starting on the same local date  
- **When** I remove the first and then the last  
- **Then** the first removal leaves the monthly count unchanged and the last reduces it by one.

### AC-05 — Adjust previously reported work

- **Given** a report includes an assignment  
- **When** I remove it from current planning  
- **Then** the change is visible in operational planning and the earlier report remains unchanged.

### AC-06 — Protect changes

- **Given** a user has no Coordinator role  
- **When** they try to remove or replace an assigned Volunteer  
- **Then** the planning remains unchanged.

### AC-07 — Confirm removal

- **Given** a Volunteer is assigned to a task  
- **When** I choose **Verwijderen**  
- **Then** the system asks for confirmation before removing the assignment. If I cancel, the planning remains unchanged.

### AC-08 — Select a replacement and review warnings

- **Given** an assigned Volunteer needs a replacement  
- **When** I choose **Vervangen**  
- **Then** the selection list follows US-501, including eligibility, candidate details, warnings and the empty-list message. The original assignment remains in place while I choose.
- **And** I can confirm an eligible replacement after reviewing all applicable warnings, including unavailability, exceeding the monthly maximum and scheduling conflicts.

### AC-09 — Cancel a replacement

- **Given** I have started a replacement  
- **When** I cancel before confirming  
- **Then** the original Volunteer remains assigned and the planning is unchanged.

### AC-10 — Recheck eligibility at confirmation

- **Given** the selected replacement has lost eligibility since I opened the list  
- **When** I confirm the replacement  
- **Then** the system rejects the replacement, explains the eligibility issue and retains the original assignment.

### AC-11 — Preserve the original assignment on failure

- **Given** I have confirmed a replacement  
- **When** a technical failure prevents the replacement from completing  
- **Then** the original Volunteer remains assigned and no part of the attempted change is saved. Staffing, monthly counts and warnings remain consistent with the original assignment.

## Related specifications

- **Business rules** — [BR-004, BR-005, BR-006, BR-007, BR-008, BR-010, BR-011, BR-012](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No Epic 5 screen or wireframe linked yet.
- **Related stories** — [US-501](US-501-assign-a-volunteer-to-a-task.md) · [US-503](US-503-check-task-coverage-and-identify-shortages.md) · [US-504](US-504-check-availability-and-monthly-commitments.md) · [US-505](US-505-review-assignment-conflicts.md) · [US-203](https://drive.google.com/open?id=1LMXq7hXN6UHOR6T_f_2MCINkURxikLTP)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [users and roles](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Open items

None.
