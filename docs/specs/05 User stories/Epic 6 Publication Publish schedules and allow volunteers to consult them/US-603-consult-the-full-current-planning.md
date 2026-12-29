# US-603 — Consult the full current planning

## User story

As a Volunteer, I want to see the complete current schedule so that I know which activities are planned and who is assigned to each task.

## Description

1. Open **Planning** and select **Volledige planning** in the shared US-503 overview. The default Volunteer tab is **Mijn planning** (US-604).
2. Navigate to another month or select **Vandaag** to return to the current month.
3. Filter by activity type or show only activities with open positions.
4. Expand an activity to see its tasks, assigned Volunteers and staffing levels. US-604 covers personal assignments.

### Example — Planning · Januari 2027

| Datum | Activiteit | Tijd | Bezetting |
| --- | --- | --- | --- |
| Vr 08/01 | Winkelopening | 09:00–12:00 | 🟢 Volledig |
| Za 09/01 | Goederentransport | 14:00–16:00 | 🟠 1 open plaats |
| Di 12/01 | Winkelopening | 09:00–12:00 | 🟠 3 open plaatsen |
| Wo 13/01 | Onderhoud | 14:00–16:00 | 🔴 3 open plaatsen |

#### Winkelopening — Dinsdag 12 januari

| Taak | Vrijwilligers | Bezetting |
| --- | --- | --- |
| Onthaal | Jan Peeters, Marie Janssens | 🟢 2/2 |
| Groenten | Luc Willems | 🟠 1/2 |
| Kassa | Anne Maes, Paul Jacobs | 🟢 2/2 |
| Magazijn | — | 🔴 0/2 |

## Preconditions

- I am signed in with the Volunteer role.
- Current planning is available. No report or personal assignment is required.

## Acceptance criteria

### AC-01 — See the full schedule

- **Given** I have no assignments and no report has been generated  
- **When** I consult **Volledige planning**  
- **Then** I can see the scheduled activities across all activity types, their dates and times, tasks and assignments, including other Volunteers’ assignments and tasks with no assignee.

### AC-02 — See changes after publication

- **Given** a Coordinator has changed staffing, replaced a Volunteer and deleted an activity since the last report  
- **When** I open the planning again  
- **Then** I see the current staffing and replacement. The deleted activity is absent even if the earlier report still includes it.

### AC-03 — Keep Volunteer access read-only

- **Given** I hold only the Volunteer role  
- **When** I consult the schedule or try to change it  
- **Then** I can read the full planning. I cannot edit activities or assignments, review Coordinator validation results or generate reports.

### AC-04 — Apply cumulative permissions

- **Given** a Coordinator and an Administrator without any additional role each request the schedule  
- **When** the application checks their roles  
- **Then** the Coordinator can consult the full schedule and retains planning permissions. The Administrator alone has no planning access.

### AC-05 — Protect contact information

- **Given** other Volunteers appear on the schedule  
- **When** I consult their assignments  
- **Then** I can identify who is assigned without seeing anyone else’s email address.

### AC-06 — Open the full schedule for the selected month

- **Given** I open **Planning** with the current Belgian calendar month selected by default  
- **When** I select **Volledige planning**  
- **Then** the overview retains the month and year selected in **Mijn planning**. Switching back also preserves that selection. Activities are ordered by local start date and time, with the activity name, date, start and end times and staffing status.
- **And** the initial position follows AC-14 using the visible activities for the selected month.

### AC-07 — Navigate between months

- **Given** I am viewing the monthly schedule  
- **When** I use the previous or next arrow or select a month and year directly  
- **Then** I can view past and future months. **Vandaag** returns me to the current month at the position described in AC-14. Volunteers do not need a custom date range.

### AC-08 — Find activities with vacancies

- **Given** I first open **Volledige planning**  
- **When** I inspect the filters  
- **Then** **Activiteitstype** defaults to **Alle activiteiten** and **Alleen activiteiten met open plaatsen** is off.
- **And** I can filter by activity type, show only activities with at least one open position, or combine both filters. Completely unstaffed activities qualify as having open positions.

### AC-09 — Inspect staffing by activity and task

- **Given** an activity has three open positions across its tasks  
- **When** I expand it  
- **Then** I see each task, assigned Volunteer names, filled and required positions and the shortfall for each task through the filled/required count. The activity shows three open positions in total. Staffing counts follow US-503.
- **And** both levels use green for full staffing, orange for partial staffing and red for no staffing. Text or numbers always accompany colour, including for tasks with no assignee.

### AC-10 — Explain empty results

- **Given** I am viewing a selected month  
- **When** no activities are scheduled that month  
- **Then** I see “Er zijn geen activiteiten gepland voor deze maand.”
- **And** if the month contains activities but none match the filters, I see “Er zijn geen activiteiten die voldoen aan de geselecteerde filters.”

### AC-11 — Enforce role permissions in the shared overview

- **Given** I hold only the Volunteer role  
- **When** I use the shared US-503 overview or request its data directly  
- **Then** the interface hides assignment management actions, warning counts, validation filters and results. The server withholds assignment conflicts, availability violations and monthly commitment violations and rejects unauthorised changes, validation requests and report generation.
- **And** users who also hold the Coordinator role retain the permissions in AC-04.

Personal assignments in collapsed and expanded activities follow US-604, AC-10 and AC-12.

### AC-12 — Keep full-schedule filters within Planning

- **Given** I have only the Volunteer role and have selected **Winkelopening** and **Alleen activiteiten met open plaatsen** in **Volledige planning**  
- **When** I switch tabs, change the month or year on either tab, or select **Vandaag**  
- **Then** both filters remain selected in **Volledige planning** for the selected month, even after a month with no matches. **Mijn planning** continues to show all my assignments for its month, including other activity types and fully staffed activities.

### AC-13 — Reset filters on a new visit

- **Given** I have only the Volunteer role and have set full-schedule filters  
- **When** I leave **Planning** and return, or sign out and sign in again  
- **Then** the next time I open **Volledige planning**, **Activiteitstype** is **Alle activiteiten** and **Alleen activiteiten met open plaatsen** is off. Switching between the two Planning tabs does not end the visit.

### AC-14 — Position the monthly list using visible activities

- **Given** the selected month has activities that match the active filters  
- **When** I open the monthly schedule, navigate to a month or select **Vandaag**  
- **Then** in the current Belgian month the list scrolls to the first matching activity starting today, otherwise the next matching activity this month. If all matches started before today, the list scrolls to the most recent one. In a past or future month it starts at the first matching activity. Earlier rows remain reachable.
- **And** the selected month never advances automatically. If there are no results, AC-10 applies.

## Related specifications

- **Business rules** — [BR-003, BR-004, BR-009, BR-010, BR-011, BR-013, BR-014](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-603 — Volledige planning](https://docs.google.com/document/d/133BkQRd1Gh6k-9D5h3oa13frNopTRAL-/edit).
- **Related stories** — [US-307](https://drive.google.com/open?id=1VzBxdBm2NQGcFYx_RGvJzZoGlhRXWn8M) · [US-503](https://drive.google.com/open?id=1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_) · [US-601](US-601-generate-a-planning-report.md) · [US-604](US-604-consult-my-current-assignments.md)
- **Sources** — [Product vision §5](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [Users and roles §4](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [Domain model, ontology and taxonomy](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [Domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Open items

None.
