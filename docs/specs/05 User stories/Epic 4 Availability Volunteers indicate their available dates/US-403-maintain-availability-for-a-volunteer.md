# US-403 — Maintain availability for a Volunteer

## User story

As a Coordinator, I want to record or withdraw dates for a Volunteer so that they can participate in planning even if they never sign in.

## Description

1. Select a Volunteer in Vrijwilligers and check the name in the assistance message.
2. Open Beschikbaarheid and reuse the same Epic 2 calendar widget as in US-401. Dates already registered for the selected Volunteer are visibly selected.
3. Select or deselect dates today or later, save for the selected Volunteer and check the confirmation.
4. Choose Stoppen to return to Vrijwilligers.

## Preconditions

- The signed-in Coordinator has selected a current Volunteer with a non-anonymised account under US-110.

## Acceptance criteria

### AC-01 — Register a date on behalf of someone else

- **Given** I am a Coordinator without the Volunteer role and the selected Volunteer never signs in
- **When** I register a valid date
- **Then** US-401 applies to the selected list only. I remain signed in as myself and the assistance message identifies the Volunteer.

### AC-02 — Withdraw a date without changing my own list

- **Given** I also hold the Volunteer role and we both registered the same date
- **When** I withdraw it for the selected Volunteer
- **Then** only their list changes. The date restrictions, assignment and validation rules in US-402 apply.

### AC-03 — Confirm the saved change

- **Given** I save a valid change
- **When** the save succeeds
- **Then** the on-screen confirmation identifies the change, Volunteer and affected date(s). No automatic notification or separate assistance history is created.

### AC-04 — Keep unsaved edits separate

- **Given** I have unsaved edits
- **When** I choose another Volunteer
- **Then** I am asked to confirm discarding the edits. They never transfer to the other Volunteer.

### AC-05 — Handle a failed save

- **Given** a network failure interrupts a save
- **When** I choose Probeer opnieuw
- **Then** current data is checked before retrying and edits stay associated only with the selected Volunteer.

### AC-06 — Recheck access

- **Given** the selected Volunteer loses the role or is anonymised before I save
- **When** I try to save
- **Then** the application blocks the save, clears the selection and removes restricted content.

### AC-07 — Enforce Coordinator access

- **Given** I hold only the Administrator or Volunteer role
- **When** I directly request an assisted availability change
- **Then** access is denied and the dates remain unchanged.

### AC-08 — End assistance

- **Given** I have unsaved changes
- **When** I choose Stoppen
- **Then** I return to Vrijwilligers without saving and the selection is cleared.

### AC-09 — Apply the same permitted-date rules during assistance

- **Given** I am assisting a Volunteer
- **When** I register or withdraw a date today or later in Europe/Brussels
- **Then** the change is permitted whether or not activities are scheduled on that date; attempts to register or withdraw a past date are rejected without changing the selected Volunteer’s availability.

### AC-10 — Reuse the calendar for assisted availability

- **Given** I select a Volunteer with registered dates
- **When** I open their availability or navigate between calendar months
- **Then** the same calendar widget displays that Volunteer's registered dates as selected. I can select or deselect today and future dates subject to US-401 and US-402; past dates are not editable. Saving updates only the selected Volunteer's availability and does not require duplicate-entry feedback.

## Related specifications

- **Related stories** — [US-401](US-401-register-available-dates.md) · [US-402](US-402-withdraw-available-dates.md) · [US-110](https://drive.google.com/open?id=1bxP3SXnCcmym4h2PKWaiB57U0XvF1kHJ) · [US-202](https://drive.google.com/open?id=1ObXkmkRKhMI8xjl1lswy3YnY99gMW8TN)
- **Business rules** — [BR-006, BR-007, BR-008, BR-009, BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-110 — Beschikbaarheid](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [users and roles](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG) · [localization](https://drive.google.com/open?id=1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY)
