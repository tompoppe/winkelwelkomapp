# US-504 — Check availability and monthly commitments

## User story

As a Coordinator, I want to check assigned dates against availability and monthly limits so that I can discuss exceptions with the affected Volunteers.

## Description

1. Open the planning overview for a single activity, a calendar month or a custom date range (US-503). The system validates the selected scope automatically.
2. Select **Controleer planning** at any time to check the latest data. Review the summary and the time of the last completed check.
3. Select a warning category to inspect the affected assignments. Compare Belgian-local start dates with current availability and distinct assigned days with each Volunteer’s monthly maximum.
4. Keep or adjust assignments and review the updated results.

### Automatic validation

| Trigger | What the system checks |
| --- | --- |
| Open or refresh the overview, or change the review scope | Current data for the selected scope |
| Assign, remove or replace a Volunteer | The activity and all affected Volunteers, including both people in a replacement |
| Change an activity’s date or time | Affected Volunteers and activities, including conflicts and monthly counts related to both the old and new times |
| Change required staffing | Coverage of the affected activity |
| Delete an activity | Remaining assignments and monthly counts of affected Volunteers, excluding the deleted activity |
| Change availability | Assignments on the affected start dates |
| Change a monthly maximum | The Volunteer’s affected monthly comparisons and warnings |
| Generate a planning report | The selected report period immediately before generation (Epic 6) |

### Example — Validation summary

*Laatst gecontroleerd op 26/12/2026 om 21:45*

| Controle | Resultaat |
| --- | ---: |
| Activiteiten | 18 |
| Openstaande plaatsen | 5 |
| Niet-beschikbare vrijwilligers | 3 |
| Maandmaximum overschreden | 2 |
| Meerdere taken per activiteit | 1 |
| Meerdere opdrachten per dag | 2 |
| Overlappende activiteiten | 0 |
| Dubbele toewijzingen binnen een taak | 0 |

## Preconditions

- I am signed in with the Coordinator role.
- The review can include entirely unstaffed tasks. Checks on individual Volunteers apply where assignments exist. Availability may be empty and a monthly maximum may be absent.

## Acceptance criteria

### AC-01 — Missing availability

- **Given** an assigned Volunteer has no registered dates or has omitted the activity’s start date  
- **When** I validate the planning  
- **Then** an availability warning identifies the Volunteer and affected activity. The assignment remains in place.

### AC-02 — Use the start date

- **Given** an activity starts on 31 January and ends on 1 February in Europe/Brussels  
- **When** I validate a Volunteer available only on 31 January  
- **Then** no availability warning applies and the assignment counts towards January alone.

### AC-03 — Count distinct days across activity types

- **Given** a Volunteer has a maximum of two and works in the shop and on transport on the same day plus one other date this month  
- **When** I validate the month  
- **Then** two days count and no monthly warning applies. A third distinct date produces a warning for exceeding the maximum by one.

### AC-04 — Distinguish zero from no limit

- **Given** two Volunteers each work one day and one has a maximum of zero while the other has no maximum  
- **When** I validate their assignments  
- **Then** only the Volunteer with a zero maximum receives a monthly warning.

### AC-05 — Revalidate current information

- **Given** a Volunteer withdraws an assigned future date and lowers their maximum below the assigned count  
- **When** I validate again  
- **Then** both warnings appear without removing assignments. Restoring availability clears only the availability warning, and raising the maximum to the assigned count clears the monthly warning.

### AC-06 — Keep eligibility checks separate

- **Given** the Volunteer’s eligible tasks change after assignment  
- **When** I review the unchanged planning  
- **Then** the change alone creates no retrospective eligibility violation. A new or changed assignment must pass the eligibility check in US-501.

### AC-07 — Refresh automatically

- **Given** a trigger in the automatic validation table occurs  
- **When** I load the selected scope or complete the change  
- **Then** the system checks the data identified in that row without requiring me to select **Controleer planning**. Resolved warnings disappear and newly applicable warnings appear.

### AC-08 — Include changes made by others

- **Given** another user changes availability or a monthly maximum while my overview is open  
- **When** I next load or refresh the overview or select **Controleer planning**  
- **Then** the results reflect the latest saved data. The first release does not require live updates to an open screen.

### AC-09 — Run the same checks on demand

- **Given** I have selected a review scope  
- **When** I select **Controleer planning**  
- **Then** the system revalidates the selected scope using the latest data and the same rules as automatic validation. Both modes consider relevant assignments outside the view as defined in US-503, AC-10.
- **And** neither mode adds, removes or changes assignments. All applicable warnings appear independently of one another and of staffing shortages.

### AC-10 — Inspect the results

- **Given** a validation run has completed  
- **When** I review the results  
- **Then** I see the last completed check’s date and time in Europe/Brussels and the counts for activities, open positions and each of the six warning categories shown above, including zero counts.
- **And** selecting a warning category with results takes me to the affected assignments.

### AC-11 — Revalidate before report generation

- **Given** I have selected a report period in Epic 6  
- **When** I request the planning report  
- **Then** the system automatically revalidates that period against current data immediately before generating the report, even if I previously ran a manual check.
- **And** I can review current warnings and shortages. Neither prevents report generation or changes any assignment.

## Related specifications

- **Business rules** — [BR-003, BR-004, BR-005, BR-006, BR-007, BR-008, BR-010, BR-011, BR-012, BR-014](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No Epic 5 screen or wireframe linked yet.
- **Related stories** — [US-201](https://drive.google.com/open?id=1P7QxKVV_ZFeasP_2pAquHUNcq86vHOKg) · [US-202](https://drive.google.com/open?id=1ObXkmkRKhMI8xjl1lswy3YnY99gMW8TN) · [US-203](https://drive.google.com/open?id=1LMXq7hXN6UHOR6T_f_2MCINkURxikLTP) · [US-403](https://drive.google.com/open?id=18oNqa6LJwEHieR3Vdajm7WWw_o9LuLGV) · [US-501](US-501-assign-a-volunteer-to-a-task.md) · [US-502](US-502-remove-or-replace-a-volunteer.md) · [US-503](US-503-check-task-coverage-and-identify-shortages.md) · [US-505](US-505-review-assignment-conflicts.md)
- **Report generation** — [Epic 6 — Publication](https://drive.google.com/drive/folders/1b3g5TY_yYJ1OsEtmyv8c0hy1R4Lfx-QO)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [users and roles](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Open items

None.
