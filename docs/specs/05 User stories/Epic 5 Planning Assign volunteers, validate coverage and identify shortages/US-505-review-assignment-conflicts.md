# US-505 — Review assignment conflicts

## User story

As a Coordinator, I want to identify conflicting assignments for each Volunteer so that I can decide which assignments to adjust or retain.

## Description

1. Check warning counts by activity in the planning overview (US-503) or by category in **Controleer planning** (US-504).
2. Open an affected assignment and review each warning alongside the Volunteer’s tasks, dates and times across activity types.
3. Leave the assignment unchanged without further action, or choose **Vervangen** or **Verwijderen** and follow the confirmation steps in US-502.
4. Review the remaining warnings and any staffing shortages after revalidation.

### Example — Assignment warnings

**⚠️ Jan Peeters — 15 januari 2027 — Winkelopening — Onthaal (13:00–16:00)**

- Niet beschikbaar op deze datum.
- Reeds ingepland voor Goederentransport (08:00–10:00) op dezelfde dag.
- Maandmaximum overschreden (5 van 4 dagen).

## Preconditions

- I am signed in with the Coordinator role.
- The current planning contains assignments for review.

## Acceptance criteria

### AC-01 — Two tasks in one activity

- **Given** one Volunteer performs two different tasks in one activity  
- **When** I validate the planning  
- **Then** both the multiple-task and same-day warnings appear. One activity alone does not trigger an overlap between distinct activities.

### AC-02 — Same day without overlap

- **Given** one Volunteer works a morning shop opening and an afternoon maintenance activity on the same Belgian-local date  
- **When** I validate the planning  
- **Then** a daily assignment warning appears without an overlap warning.

### AC-03 — Overlap across months

- **Given** one assignment runs from 31 January at 22:00 to 1 February at 02:00 and another starts on 1 February at 01:00 for the same Volunteer  
- **When** I validate the two assignments  
- **Then** an overlap warning appears even though their local start dates differ. This pair alone produces no same-day warning.

### AC-04 — Duplicate reference

- **Given** a Volunteer is referenced twice within one task  
- **When** I validate the planning  
- **Then** a duplicate warning appears and the Volunteer fills only one position on that task.

### AC-05 — Show simultaneous warnings

- **Given** two distinct activities overlap, start on the same unavailable date and take the Volunteer above their monthly maximum  
- **When** I review the assignments  
- **Then** the same-day, overlap, availability and monthly warnings are all visible. I can retain the assignments and any shortages remain visible.

### AC-06 — Review after correction

- **Given** the same Volunteer is assigned to two overlapping activities on the same date and has no other assignments  
- **When** I remove one assignment and revalidate  
- **Then** the overlap and daily warnings disappear. Any resulting shortage remains visible.

### AC-07 — Restrict validation

- **Given** a user has the Volunteer role alone  
- **When** they consult the current planning  
- **Then** they can view assignments but cannot perform the Coordinator’s violation review or change assignments.

### AC-08 — Explain each warning on the assignment

- **Given** a warning appears in the activity count or validation summary  
- **When** I inspect the affected assignment  
- **Then** I see the Volunteer, activity, task, date and time together with a Dutch explanation of each applicable warning. Scheduling conflicts identify the other assignments involved. Monthly warnings show assigned days and the maximum.

### AC-09 — Review without acknowledgement

- **Given** I have reviewed an assignment with warnings  
- **When** I leave it unchanged  
- **Then** no acknowledgement, justification or additional confirmation is required. The system keeps no warning acknowledgement history.
- **And** I may still choose **Vervangen** or **Verwijderen** using the existing US-502 actions.

### AC-10 — Keep unresolved warnings visible to all Coordinators

- **Given** one Coordinator has reviewed a warning and the underlying violation persists  
- **When** that Coordinator or another Coordinator reviews the same planning  
- **Then** the warning remains visible in the assignment details and included in the applicable activity and category counts. No Coordinator can permanently dismiss it.
- **And** when revalidation finds that the violation has been resolved, the warning disappears automatically and the counts update. Other unresolved warnings remain visible.

### AC-11 — Keep warnings non-blocking

- **Given** the proposed assignment meets eligibility and staffing constraints but triggers warnings  
- **When** I assign or replace a Volunteer  
- **Then** the warnings are available for review and do not prevent the assignment. Eligibility and overstaffing checks remain mandatory.
- **And** outstanding warnings and shortages do not prevent report generation after the pre-publication check in US-504.

## Related specifications

- **Business rules** — [BR-004, BR-005, BR-006, BR-007, BR-008, BR-010, BR-011, BR-012](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No Epic 5 screen or wireframe linked yet.
- **Related stories** — [US-501](US-501-assign-a-volunteer-to-a-task.md) · [US-502](US-502-remove-or-replace-a-volunteer.md) · [US-503](US-503-check-task-coverage-and-identify-shortages.md) · [US-504](US-504-check-availability-and-monthly-commitments.md)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [users and roles](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Open items

None.
