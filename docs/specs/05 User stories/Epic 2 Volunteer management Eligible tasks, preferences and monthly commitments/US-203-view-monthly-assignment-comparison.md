# US-203 — View monthly assignment comparison

## User story

As a Volunteer or Coordinator, I want to compare a Volunteer's currently assigned working days with their monthly maximum for a selected calendar month so that I can understand their commitment and support fair planning.

## Description

1. Select a Volunteer (including myself if I hold the Volunteer role).
2. Select the calendar month and year.
3. View the current number of distinct assigned working days and the current monthly maximum.
4. If a maximum exists, view the difference between the maximum and assigned days, distinguishing remaining days, a met limit and an exceeded limit.
5. Change the Volunteer or month/year to view another comparison.

The comparison uses current operational planning, not attendance data or previously generated planning reports. It does not create stored comparison records or enforce a fairness target.

## Preconditions

- The signed-in user holds the Volunteer or Coordinator role.
- The selected Volunteer has a profile accessible to the signed-in user; anonymised accounts must not be accessible under US-107.
- The monthly maximum is obtained from the current MaxPerMonth entry for the selected calendar month and year.
- For non-zero assignment counts, operational assignment data is available (Epic 5).

## Acceptance criteria

### AC-01 — View the monthly comparison

- **Given** the selected Volunteer has a maximum of 4 and assignments on 3 distinct Belgian-local start dates in the selected month/year
- **When** a Volunteer or Coordinator views the comparison
- **Then** the application shows 3 assigned working days, a maximum of 4, and 1 remaining working day.

### AC-02 — Monthly maximum met

- **Given** the selected Volunteer has a maximum of 4 and assignments on 4 distinct start dates in the selected month/year
- **When** the comparison is displayed
- **Then** it shows 4 assigned days, a maximum of 4 and zero remaining days, without an exceeded-maximum warning.

### AC-03 — Monthly maximum exceeded

- **Given** the selected Volunteer has a maximum of 4 and assignments on 5 distinct start dates in the selected month/year
- **When** the comparison is displayed
- **Then** it shows 5 assigned days, a maximum of 4 and that the limit is exceeded by 1 day. This is informational and does not change or remove assignments.

### AC-04 — No monthly maximum

- **Given** no MaxPerMonth entry exists for the selected month/year
- **When** the comparison is displayed
- **Then** the actual assigned working days are shown, the maximum field displays “Geen maandlimiet”, and no numerical difference or exceeded-maximum status is calculated.

### AC-05 — Explicit zero maximum

- **Given** the selected Volunteer has a maximum of zero and one assigned working day
- **When** the comparison is displayed
- **Then** it shows 1 assigned working day, a maximum of 0, and that the limit is exceeded by 1 day. With zero assigned working days, the limit is met.

### AC-06 — Count distinct Belgian-local activity start dates

- **Given** the selected Volunteer has multiple assignments starting on 31 January 2027, including an activity ending on 1 February 2027
- **When** the January and February 2027 comparisons are viewed
- **Then** those assignments count as one working day in January and none in February. Multiple activities or tasks starting on the same local date do not increase that day's count.

### AC-07 — Reflect current operational planning

- **Given** an activity is deleted, an assignment is added, removed or changed, or the Volunteer modifies their maximum
- **When** the comparison is viewed or refreshed
- **Then** the displayed count, maximum and difference reflect the current operational assignments and current MaxPerMonth entry. Previously generated planning snapshots are not used.

### AC-08 — No assignments

- **Given** no assignments exist for the selected Volunteer in the selected month/year
- **When** the comparison is displayed
- **Then** the application shows zero assigned working days; the difference is calculated from the maximum if one exists, otherwise no difference is shown.

### AC-09 — Restrict access and isolate selection

- **Given** a signed-in Volunteer or Coordinator selects a different accessible Volunteer or month/year
- **When** the comparison loads
- **Then** it displays only that selection's current values, without revealing login emails.
- **Given** an account holds only the Administrator role or the selected profile is anonymised
- **When** that account or profile is used to request the comparison
- **Then** access is denied. Administrator-only users retain read-only profile access under US-107 where applicable, but that does not grant the monthly assignment comparison permission.

### AC-10 — Distinguish unavailable data from zero

- **Given** the assignment count or monthly maximum cannot be retrieved
- **When** the comparison is displayed
- **Then** the affected value is shown as unavailable, not as zero or “Geen maandlimiet”, and no difference is calculated using missing data. The user can retry.

## Related specifications

- **Related stories** — [US-106 — View my Volunteer profile](https://drive.google.com/open?id=1guDSgf9PlksI9eJseDkQ210K2x8bu5BD) · [US-107 — Find users and view their profiles](https://drive.google.com/open?id=11qzX4IMJDcRWvC5IEFmMybV2rRs_SLW7) · US-202 — Maintain monthly commitment
- **Business rules** — [BR-006, BR-008, BR-010, BR-013, BR-014](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Domain model** — [Monthly assignment comparison (decision D14)](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)
- **Screens or wireframes** — To be specified in Epic 2; reuse the profile/directory navigation from Epic 1 where appropriate.
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc), [users and roles](https://drive.google.com/open?id=1AYhDolkcfZwQAoqwLT5CZAPZUtoK4GIM), [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG), [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA)

## Dependencies and scope

- Develop the comparison against the domain model in Epic 2. Verify its integration with real assignment creation, changes and deletion in Epic 5.
- No attendance tracking, fairness scoring, mandatory distribution algorithm or new stored comparison entity is introduced.
- Assignment editing and planning validation remain in Epic 5.
