# UX-504 — Planning controleren

**User role** — Coordinator  
**Related story** — [US-504](https://docs.google.com/document/d/1yVyYR9N0-lHncJlMru0cc8pwXfKjzaxc/edit) · [BR-003–BR-004, BR-006–BR-008, BR-010–BR-012, BR-014](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit)  
**Existing UX** — [UX-109](https://docs.google.com/document/d/1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy/edit) · [UX-201](https://docs.google.com/document/d/1nrnBh8SaY4924JftG4IkDbtt6dch5Q4m/edit) · [UX-202](https://docs.google.com/document/d/1OIePWW8Vq4adPHhWnA9Lc9be-XD3h5pv/edit) · [UX-203](https://docs.google.com/document/d/17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2/edit) · [UX-304](https://docs.google.com/document/d/1Yr7KpYwvRYh9DdTUwgHZAKjp2lmBoPK5/edit) · [UX-306](https://docs.google.com/document/d/1ELm2zQSk6mrd8WLlFLHvZRy2pJP7EJJj/edit) · [UX-308](https://docs.google.com/document/d/1tVc4VwMSPUaLfp0LPQcCAk3ynqRP1kxw/edit) · [UX-401](https://docs.google.com/document/d/1UL6ibV9Q5_EuEWrUxs1QVObceyW_nnPc/edit) · [UX-402](https://docs.google.com/document/d/1Sf7TFg_3a96AU-MucLjIT_ElMI3j0QX_/edit) · [UX-403](https://docs.google.com/document/d/11bbab8hFSx-_2SWFHu8aTPiR_QtdbWmz/edit)  
**Related stories** — [US-503](https://docs.google.com/document/d/1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_/edit) · [US-505](https://docs.google.com/document/d/1yGzkd8q97IA_0K5qieoqwk2_tykdTRb9/edit) · [US-601](https://docs.google.com/document/d/1OKhLUpqDuZh8YizxTOG_tATS7oGEheFC/edit)  
**Shared conventions** — [Design system](https://docs.google.com/document/d/1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9/edit) · [Localization](https://docs.google.com/document/d/1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY/edit) · [Permissions](https://docs.google.com/document/d/1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct/edit)

## User goal

See when the schedule was checked, identify exceptions and inspect the underlying assignments without changing them.

## Layout and wireframes

| Illustrated state | Desktop | Mobile |
| --- | --- | --- |
| Full month · one overlap, two affected assignments | [Desktop](https://drive.google.com/file/d/1HAYN4ZDohlyl4Z3FFo4eOnYhCgZTEtzq/view) | [Mobile](https://drive.google.com/file/d/1UIFghlHH4RlyoSudNJ8qPjg67LUbrvzp/view) |

Q504-1 and Q504-2 are confirmed. The wireframes illustrate the January example below. The overview is filtered to **Onderhoud**. The validation summary still includes the whole month.

## Entry and exit

Use the result summary in the UX-503 overview. Loading or refreshing the overview and changing scope run the checks automatically. **Controleer planning** repeats the same checks against current saved data at any time. UX-601 reuses this summary for its own report period.

## Q504-1 — Count each distinct violation once

Count violations within each category. A warning can affect multiple assignments. Use the same rule for automatic checks, **Controleer planning**, activity badges and pre-generation checks. Identify people and scheduled activities or tasks by their identities, even when their names match. Calendar dates and months use Europe/Brussels.

| Dutch category | Count one warning for each | Detail to show |
| --- | --- | --- |
| Niet-beschikbare vrijwilligers | Volunteer and unavailable local start date | All of that person’s assignments starting on the unavailable date, including when their availability calendar is empty. |
| Maandmaximum overschreden | Volunteer and calendar month/year over the limit | Distinct start dates, current maximum, excess and affected assignments across activity types. |
| Meerdere taken per activiteit | Volunteer and scheduled activity with more than one distinct task | All the person’s tasks in that occurrence. |
| Meerdere opdrachten per dag | Volunteer and local start date with two or more distinct logical assignments | All distinct assignments starting that day, across activity types. |
| Overlappende activiteiten | Volunteer and unordered pair of distinct overlapping scheduled activities | Both activities, dates, time intervals and tasks. A–B and B–A are one pair. |
| Dubbele toewijzingen binnen een taak | Volunteer and scheduled task with repeated references | One logical assignment, even if three or more references exist. Count the person once for staffing. |

Under [UX-505](https://docs.google.com/document/d/1tlN6n96e8bG0j1lZr2wG1pYcehbq05Sz/edit) Q505-1, first detect repeated references to each Volunteer on each scheduled task. Record one duplicate warning per repeated combination. Use one logical assignment per combination for staffing and every other check. Three references to Onthaal alone therefore contribute one duplicate warning and zero same-day warnings. Adding Kassa in the same occurrence also triggers the multiple-task and same-day categories. The occurrence cannot overlap itself.

Count different categories independently. A duplicate does not suppress a genuine conflict, an unavailable date or an exceeded monthly maximum. Validation leaves the stored assignments untouched.

For monthly comparisons use UX-203. At the maximum there is no warning. With zero allowed, the first working day exceeds the limit. An absent limit cannot be exceeded. A shift starting on 31 January and ending on 1 February belongs to January for this comparison. An excess of two days still produces one monthly warning for that person and month.

### From individual activities to totals

1. Attach each warning to every assignment it affects. Within an activity, count that warning once even if multiple tasks are involved. A fully staffed activity can still carry warnings.
2. For a set of activities, collect warnings affecting at least one of them. Count each distinct violation once across that set. Never add the activity badges to calculate the warning total.
3. **Totaal unieke waarschuwingen** is the sum of the six distinct category counts for the same set. Keep staffing shortages separate. Every category, including zero, stays visible in the validation summary.

### Worked example — 15 January 2027

Jan Peeters is unavailable on 15 January. His January maximum is zero. These are his only assignments that month. He works one distinct day. The first two activities overlap from 11:00 to 12:00.

| Activiteit | Tijd | Taak | Open plaatsen | Waarschuwingen |
| --- | --- | --- | ---: | ---: |
| Winkelopening | 09:00–12:00 | Onthaal | 1 | 4 |
| Goederentransport | 11:00–14:00 | Chauffeur | 0 | 4 |
| Onderhoud | 15:00–17:00 | Schoonmaak | 2 | 3 |
| **Totaal** | | | **3** | **4 unieke waarschuwingen** |

All three activities share one unavailable-date warning, one monthly warning and one same-day warning. The first two also share one overlap. The activity badges read **4, 4, 3**. The summary counts **1, 1, 0, 1, 1, 0** in the category order above. Selecting the one overlap reveals two affected assignments. Only **Onderhoud** is visible under that type filter, so its filtered total is three warnings. The full summary remains four.

## Q504-2 — Separate the review scope from the filtered list

The review scope is the selected calendar month, inclusive custom period or single scheduled activity. Changing scope runs validation again. The type, vacancy and warning filters only change which activities appear in [UX-503](https://docs.google.com/document/d/1AiYw7SCU2DMNc8porg3EkaqVdhHYJgD-/edit).

| Surface | Which activities contribute |
| --- | --- |
| Validation summary and category detail | Entire selected scope, including activities hidden by filters. Show all affected assignments for the selected warnings. |
| Activity badge | Distinct warnings affecting this occurrence. |
| Overview staffing totals | Displayed occurrences, including collapsed ones. Sum required, filled and open positions. |
| Overview warning total | Distinct violations affecting at least one displayed occurrence. |
| [UX-601](https://docs.google.com/document/d/1OkGd5xyw_33BiUe-5mAUUSmllgXzVvL-/edit) report check | All activities starting within the final report dates, independent of overview filters. |

Validate against all relevant saved assignments, even outside the review period. For example, an overnight activity starting in December can explain a January overlap. Count the pair once if either activity is in the reviewed set. Show the outside assignment as context without adding its activity, staffing or unrelated warnings to the selected scope. If neither activity is in scope, the pair contributes nothing.

### Visible scope and navigation

- Label the summary **Controleresultaten — januari 2027** using the actual selected month, date range or occurrence. For a period show “De controle omvat alle activiteiten binnen de geselecteerde periode, ongeacht de actieve filters.” For a single activity identify that specific occurrence and its interval.
- Show **Laatst gecontroleerd op 27/12/2026 om 09:45** using the last completed run in Belgian time. Display **Activiteiten**, **Openstaande plaatsen**, the six categories and the unique total. Count entirely unstaffed activities and all their open positions.
- A nonzero category opens the distinct violations in the full scope and all their affected assignments. Label filtered-out items **Buiten huidige filters** and identify external context as **Buiten de geselecteerde periode** where applicable. These labels are illustrative. Selecting an assignment opens UX-505 with every applicable warning.
- **Terug** restores the originating summary or activity. Returning to the overview restores its scope, filters and list position. Reviewing a hidden assignment never clears a filter. After an edit, refresh the counts against saved data.
- If filters match nothing, the overview has zero results. Keep the full summary available. A failed check must never appear as an empty result.

### Example of a larger review

| View | Activiteiten | Openstaande plaatsen | Unieke waarschuwingen |
| --- | ---: | ---: | ---: |
| Controleresultaten — januari 2027 | 18 | 7 | 12 |
| Planning — januari 2027 · Winkelopening | 8 | 3 | 4 |

The filtered list reads “8 van 18 activiteiten weergegeven · 3 open plaatsen · 4 waarschuwingen”. Opening a category can reveal assignments outside those eight activities. Clearing the filters restores all 18 rows and the total of 12 distinct warnings.

## When results change

| Automatic trigger | Recheck |
| --- | --- |
| Open, reload or change scope | Current scope and relevant assignments outside it under UX-503 |
| Add, remove or replace | Activity and affected people, including both sides of a swap |
| Change date or time | Old and new dates, intervals, months, affected people and connected activities |
| Adjust staffing | Coverage of the affected occurrence |
| Delete an activity | Surviving assignments and monthly counts, excluding deleted work |
| Register or withdraw dates, including assistance | Assignments starting on those dates. A withdrawal keeps assignments and day counts. |
| Change a monthly limit | That person’s affected comparisons and warnings |
| Request a report | Validate the entire final report period for review, even after a manual check. |
| Select **Rapport aanmaken** | Recheck current saved data on every attempt. Follow UX-601 Q601-1. If report content or validation details changed, refresh the review without creating a PDF. Otherwise generate from the data just checked. |

Changes by another user appear on the next load, refresh or manual check. No live refresh is required. An eligibility change alone creates no retrospective warning. Revalidate eligibility on a new or changed assignment. Remove resolved warnings only. Never change assignments as a side effect of a check.

## Screen states and accessibility

While checking, announce **Planning controleren…** and prevent duplicate requests. On failure, identify the unsuccessful check and offer **Opnieuw proberen**. Never advance the completed timestamp or display a failed result as zero. For a changed scope do not present previous counts as its results. Stack labelled counts on mobile. Give links both category and count, provide keyboard return and announce completion without reading every row.

## Shared safeguards

Follow UX-109 for the signed-in header, role-based navigation and mobile **Menu**. Recheck permissions on every request. Clear restricted data on access loss. Use Dutch (Belgium), local dates in dd/MM/yyyy and times in HH:mm (Europe/Brussels). Support keyboard operation, visible focus, labelled controls, status announcements and reflow at 320 CSS px and 200% zoom. Aim for 44 px controls. Prevent repeated submissions while busy.

## Acceptance checks from US-504

- [ ] **AC-01 — Missing availability** — Check an omitted date and an empty calendar. Retain the assignment.
- [ ] **AC-02 — Use the start date** — Use 31 January availability for a shift ending in February.
- [ ] **AC-03 — Count distinct days across activity types** — Count two tasks on one date once. At two of two show no warning, at three report one day over.
- [ ] **AC-04 — Distinguish zero from no limit** — Compare one day against zero and against no limit.
- [ ] **AC-05 — Revalidate current information** — Withdraw availability and lower a limit. Undo each independently and verify that only its warning clears.
- [ ] **AC-06 — Keep eligibility checks separate** — Change eligibility and review the unchanged task without an eligibility warning.
- [ ] **AC-07 — Refresh automatically** — Exercise every trigger in the table without requiring the manual button.
- [ ] **AC-08 — Include changes made by others** — Change a limit in another session. Check new values on reload or manual review.
- [ ] **AC-09 — Run the same checks on demand** — Compare automatic and manual results across a scope boundary. Verify unchanged assignments.
- [ ] **AC-10 — Inspect the results** — Check all eight counts, timestamp and navigation from every nonzero category.
- [ ] **AC-11 — Revalidate before report generation** — Withdraw availability after the report review. Verify the first attempt shows the new warning without generating a file. Try again with unchanged results and generate despite the warning.

## Verification of the confirmed decisions

- [ ] **Q504-1** — Reproduce the 4, 4 and 3 activity badges and the total of 4. With only one member of the overlap pair in scope, count the overlap once and show both assignments.
- [ ] **Q504-1** — Test three mutually overlapping occurrences for one person. Expect three unordered pairs. Several tasks in the same pair add no extra overlap. Verify the multiple-task and same-day counts independently.
- [ ] **Q504-1** — Check one person exceeding the maximum in two months, two people unavailable on one date and several duplicate references on one task. Expect two monthly, two availability and one duplicate warning respectively.
- [ ] **Q504-2** — Apply type and vacancy filters, including a combination with no results. Verify the summary stays unchanged. Inspect a filtered-out assignment, return and check the original filters and scroll position.
- [ ] **Q504-2** — Compare the report review with an unfiltered check of the same final dates. Validate a single activity separately from a report covering its entire start day.

- [ ] **Q505-1** — Compare two and three references to one task. In each case count one duplicate and no daily conflict if there is no other assignment that day. Add a second task in the occurrence and check the unique total rises to three when availability and the monthly limit are satisfied.

## Open questions

None for UX-504.
