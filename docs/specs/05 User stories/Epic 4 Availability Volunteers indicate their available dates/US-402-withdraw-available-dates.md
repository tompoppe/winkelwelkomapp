# US-402 — Withdraw available dates

## User story

As a Volunteer, I want to withdraw a date I can no longer work so that planning reflects my current availability.

## Description

1. Open Mijn beschikbaarheid and review the registered dates shown as selected in the reused Epic 2 calendar widget (US-401).
2. Deselect one or more selected dates today or later and save the change. Past dates cannot be changed.
3. Check the updated calendar; the withdrawn dates are no longer selected.

## Preconditions

- The signed-in Volunteer has at least one registered date.

## Acceptance criteria

### AC-01 — Withdraw one date

- **Given** I have registered several dates, including a date today or later
- **When** I deselect that date in the calendar, save and reopen my availability
- **Then** only that date is absent from my stored availability and no longer appears selected. My monthly limits and eligibility remain unchanged. Only current availability is retained.

### AC-02 — Withdraw the last date

- **Given** I have one registered date left and it is today or later
- **When** I withdraw it
- **Then** my list is empty and I am unavailable on every date.

### AC-03 — Keep an existing assignment

- **Given** I am assigned to an activity starting on a registered date today or later
- **When** I withdraw that date
- **Then** the assignment and its working-day count remain. At the next validation the Coordinator sees a non-blocking availability warning for review.

### AC-04 — Check only the Belgian start date

- **Given** an assigned future activity spans midnight in Europe/Brussels (for example 31/01/2027 at 22:00 to 01/02/2027 at 02:00) and both dates are registered
- **When** I withdraw the end date
- **Then** the next validation raises no availability warning for that activity because the activity's start date remains registered.

### AC-05 — Restore availability

- **Given** an assignment has an unavailable start date today or later
- **When** I register that date again under US-401
- **Then** the next validation passes the availability check for that assignment. Other planning checks still apply.

### AC-06 — Withdraw today or a future date independently of scheduled activities

- **Given** I have registered a date today or later in Europe/Brussels, whether or not activities are scheduled on that date
- **When** I withdraw it
- **Then** the date is removed without requiring a scheduled activity.

### AC-07 — Reject withdrawal of past dates

- **Given** I have registered a date earlier than the current Belgian-local calendar date
- **When** I attempt to withdraw it
- **Then** the withdrawal is rejected and my registered dates remain unchanged.

## Related specifications

- **Related stories** — [US-401](US-401-register-available-dates.md) · [US-403](US-403-maintain-availability-for-a-volunteer.md) · [US-110](https://drive.google.com/open?id=1bxP3SXnCcmym4h2PKWaiB57U0XvF1kHJ) · [US-202](https://drive.google.com/open?id=1ObXkmkRKhMI8xjl1lswy3YnY99gMW8TN)
- **Business rules** — [BR-006, BR-007, BR-008, BR-009, BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-109 — Mijn beschikbaarheid entry point](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [users and roles](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG) · [localization](https://drive.google.com/open?id=1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY)
