# US-401 — Register available dates

## User story

As a Volunteer, I want to record the dates I can work so that the Coordinator can consider me for activities starting on those days.

## Description

1. Open Mijn beschikbaarheid. Reuse the calendar widget already implemented in Epic 2; dates currently registered as available are visibly selected.
2. Select one or more unselected dates today or later on which I am willing to work. A selected date can be deselected to withdraw availability under US-402.
3. Save the changes and review the updated calendar. Past dates cannot be changed.

## Preconditions

- The signed-in user holds the Volunteer role.

## Acceptance criteria

### AC-01 — Start with no dates

- **Given** my Volunteer profile has just been created
- **When** I open my availability
- **Then** the calendar shows no selected dates. Every unlisted date means unavailable.

### AC-02 — Register a day across activity types

- **Given** a valid date today or later (Europe/Brussels) is absent from my list
- **When** I select it in the calendar, save and reopen my availability
- **Then** the date is visibly selected, appears once in stored availability, and my other dates remain. It indicates willingness to accept at most one assignment across all activities starting that day.

### AC-03 — Prevent duplicates per Volunteer

- **Given** I already registered a date
- **When** I open the calendar
- **Then** the date is already visibly selected and cannot be registered a second time through the widget. Selecting or deselecting a date changes its selection state; no duplicate-entry message is needed.
- If a repeated registration request reaches the application, the stored date remains unique and existing availability is unchanged. Another Volunteer can register the same date independently.

### AC-04 — Reject invalid dates

- **Given** an invalid calendar date (for example 31/02/2027) cannot be selected in the widget
- **When** a separate or manipulated request attempts to save such a date
- **Then** my registered dates remain unchanged.

### AC-05 — Keep availability separate from planning

- **Given** I have a monthly maximum and eligible tasks
- **When** I add an available date
- **Then** my maximum, eligible tasks, assignments and assigned working-day count remain unchanged.

### AC-06 — Protect personal availability

- **Given** I hold only the Volunteer role
- **When** I submit a date for another Volunteer
- **Then** the request is denied and neither list changes.

### AC-07 — Register today or a future date independently of scheduled activities

- **Given** today or a future date in Europe/Brussels is absent from my list, whether or not activities are scheduled on that date
- **When** I register the date
- **Then** the date is saved without requiring a scheduled activity.

### AC-08 — Reject registration of past dates

- **Given** a date is earlier than the current Belgian-local calendar date
- **When** I attempt to register it
- **Then** the registration is rejected and my availability remains unchanged.

### AC-09 — Reuse the calendar widget and show registered dates

- **Given** I have previously registered dates
- **When** I open Mijn beschikbaarheid or navigate to another calendar month
- **Then** the existing Epic 2 calendar widget displays registered dates as selected, allows selection and deselection of today and future dates, and does not allow changes to past dates. Saving changes and reopening the calendar shows the persisted selections.

## Related specifications

- **Related stories** — [US-402](US-402-withdraw-available-dates.md) · [US-403](US-403-maintain-availability-for-a-volunteer.md) · [US-110](https://drive.google.com/open?id=1bxP3SXnCcmym4h2PKWaiB57U0XvF1kHJ) · [US-202](https://drive.google.com/open?id=1ObXkmkRKhMI8xjl1lswy3YnY99gMW8TN)
- **Business rules** — [BR-006, BR-007, BR-008, BR-009, BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-109 — Mijn beschikbaarheid entry point](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [users and roles](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG) · [localization](https://drive.google.com/open?id=1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY)
