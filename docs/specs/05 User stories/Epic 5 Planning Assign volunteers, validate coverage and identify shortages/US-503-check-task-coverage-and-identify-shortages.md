# US-503 — Check task coverage and identify shortages

## User story

As a Coordinator, I want to compare required and actual staffing for each task so that I can see exactly where more Volunteers are needed.

## Description

1. Start with a calendar month, select a single scheduled activity or choose a custom date range.
2. Review staffing totals and warnings in the activity overview.
3. Filter the overview to find shortages, warnings or a particular activity type.
4. Expand an activity to locate the tasks with vacancies. Recheck coverage after adjusting assignments.

### Example — January coverage overview

| Datum | Activiteit | Vereist | Ingepland | Tekort | Waarschuwingen |
| --- | --- | ---: | ---: | ---: | ---: |
| 08/01 | Winkelopening | 12 | 12 | 🟢 0 | 1 |
| 09/01 | Goederentransport | 4 | 3 | 🟠 1 | 0 |
| 12/01 | Winkelopening | 12 | 9 | 🟠 3 | 2 |
| 13/01 | Onderhoud | 3 | 0 | 🔴 3 | 0 |
| **Totaal** | | **31** | **24** | **7** | **3** |

## Preconditions

- I am signed in with the Coordinator role.
- At least one scheduled activity exists. Its tasks may be entirely unassigned.

## Acceptance criteria

### AC-01 — Find every vacancy

- **Given** three tasks require two, three and one Volunteers respectively  
- **When** I check coverage with zero, two and one distinct Volunteers assigned respectively  
- **Then** the first task shows two missing, the second one missing and the third full. The activity still needs three positions filled.

### AC-02 — Use the scheduled requirement

- **Given** the default is two but the Coordinator set the scheduled task’s requirement to four  
- **When** I check coverage with two distinct Volunteers assigned  
- **Then** the task shows two missing, even if the default subsequently changes.

### AC-03 — Count people once per task

- **Given** a task requires three and one of its two Volunteers is referenced twice  
- **When** I validate coverage  
- **Then** actual staffing is two, the shortage is one and a duplicate warning is visible.

### AC-04 — Separate shortages from warnings

- **Given** a task requires one and its sole assigned Volunteer has an availability warning  
- **When** I validate the planning  
- **Then** the task is filled and the warning remains visible. A vacancy in another task remains a separate shortage.

### AC-05 — Recheck current planning

- **Given** one position is missing  
- **When** I fill it and check coverage again  
- **Then** the shortage disappears. A deleted activity contributes no tasks or shortages.

### AC-06 — Choose the review scope

- **Given** I open the coverage overview  
- **When** I start a review  
- **Then** the default scope is a calendar month. I can select a month and year, a single scheduled activity or a custom date range, including a range spanning multiple months.
- **And** date-based views use the activity’s Belgian-local start date.

### AC-07 — Review activity totals and expand tasks

- **Given** the review includes scheduled activities  
- **When** I view the overview  
- **Then** each activity shows its date, scheduled time, activity name, required positions, filled positions, missing positions and warning count. The total row summarises the displayed activities.
- **And** expanding an activity shows each task’s name and required, filled and missing positions. Activity staffing totals sum the task counts, counting each Volunteer once per task.

### AC-08 — Filter the overview

- **Given** the selected scope contains activities with different staffing levels and warnings  
- **When** I filter the overview  
- **Then** I can show all activities, only activities with shortages, only activities with validation warnings or activities of a selected type.
- **And** a fully staffed activity with a warning appears in the warnings view and is excluded from the shortages view.

### AC-09 — Distinguish staffing levels from warnings

- **Given** I am reviewing an activity or an expanded task  
- **When** I compare filled and required positions  
- **Then** the shortage indicator is green when all positions are filled, orange when some but not all are filled and red when none are filled.
- **And** a separate ⚠️ indicator identifies validation warnings without changing the staffing status. A fully staffed activity can be green and still show a warning.

### AC-10 — Validate beyond the displayed scope

- **Given** I review only one activity on 15 January  
- **When** the system checks an assigned Volunteer  
- **Then** it considers all distinct assigned start dates in January for the monthly maximum, other assignments starting on 15 January for the daily limit and any overlapping activities, including one starting on 14 January.
- **And** the same checks apply across activity types, filters and date-range boundaries. Relevant warnings remain visible even when the other activity is hidden. Hidden activities do not add positions to the displayed staffing totals.

## Related specifications

- **Business rules** — [BR-003, BR-004, BR-006, BR-007, BR-008, BR-010, BR-012, BR-014](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — No Epic 5 screen or wireframe linked yet.
- **Related stories** — [US-306](https://drive.google.com/open?id=1DtvyjEoaZVIPV3few3EafVqx02rvkVZS) · [US-501](US-501-assign-a-volunteer-to-a-task.md) · [US-502](US-502-remove-or-replace-a-volunteer.md) · [US-504](US-504-check-availability-and-monthly-commitments.md) · [US-505](US-505-review-assignment-conflicts.md)
- **Sources** — [product vision](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [users and roles](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [domain model](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Open items

None.
