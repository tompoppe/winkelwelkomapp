# US-601 — Generate a planning report

## User story

As a Coordinator, I want to publish the schedule for a selected period so that I can capture the planning as it stands at that moment.

## Description

1. Open **Planningsrapport** from the planning overview (US-503). Review the preselected period and use the existing calendar widget to adjust either date if needed.
2. Request the planning report (Planningsrapport) and review the latest validation results.
3. Select **Rapport aanmaken**. If the planning or validation results for the period have changed, review the updated summary and select **Rapport aanmaken** again or **Terug naar planning**.
4. When the final check matches the latest review, the system generates the PDF from the checked data.

## Preconditions

- I am signed in with the Coordinator role.
- Current operational planning is available.

## Acceptance criteria

### AC-01 — Report the selected period

- **Given** a scheduled activity falls wholly inside the selected period and another wholly outside it  
- **When** I generate the report  
- **Then** the report represents the current schedule for that period, including the first activity and excluding the second.

### AC-02 — Revalidate immediately before generation

- **Given** a Volunteer has withdrawn availability since my last check  
- **When** I request a report covering the assignment  
- **Then** the system automatically revalidates the report period against current data as defined in US-504. I can review the new warning before generation.

### AC-03 — Publish with unresolved issues

- **Given** a task has no assigned Volunteers and another assignment has an overlap warning  
- **When** I generate the report  
- **Then** both activities remain in scope. Neither the shortage nor the warning blocks generation or requires acknowledgement. No assignment changes.

### AC-04 — Keep planning open

- **Given** I have generated a report  
- **When** I return to operational planning  
- **Then** I can still edit the schedule. Generation creates no published or unpublished status and requires no approval or automatic notification.

### AC-05 — Restrict publication

- **Given** a user has only the Volunteer or Administrator role  
- **When** they attempt to generate a report  
- **Then** the request is denied. A Coordinator can generate it without also holding the Volunteer role.

### AC-06 — Preselect the displayed period

- **Given** I am viewing a calendar month or custom date range in US-503  
- **When** I open **Planningsrapport**  
- **Then** the report dates default to the first and last dates of the displayed period. I can change either date using the existing calendar widget. Validation and generation use my final selection.

### AC-07 — Include both boundary dates

- **Given** I select 1 to 31 January 2027  
- **When** the system determines which activities to include  
- **Then** it includes every activity whose start date in Europe/Brussels falls between 1 and 31 January inclusive. An activity starting on 31 December and ending on 1 January is excluded. One starting on 31 January and ending on 1 February is included.

### AC-08 — Allow single-day and longer periods

- **Given** both report dates are present  
- **When** I choose the same date twice or an end date later than the start date  
- **Then** the period is valid. Equal dates cover one day. Past dates, future dates and periods spanning multiple months are allowed.

### AC-09 — Validate dates before generation

- **Given** a required date is missing or the end date precedes the start date  
- **When** I request the report  
- **Then** generation is blocked until I correct the dates. The application displays the applicable messages below.

| Condition | Message |
| --- | --- |
| Missing start date | Selecteer een begindatum. |
| Missing end date | Selecteer een einddatum. |
| End date before start date | De einddatum mag niet vóór de begindatum liggen. |

### AC-10 — Handle an empty period

- **Given** no activity starts within the selected period  
- **When** I request the report  
- **Then** no file is generated. I can adjust the dates and see “Er zijn geen activiteiten gepland voor de geselecteerde periode. Kies een andere periode.”

### AC-11 — Include entirely unstaffed activities

- **Given** the only activity starting within the selected period has no assigned Volunteers  
- **When** I generate the report  
- **Then** the report includes that activity. The empty-period message does not appear.

### AC-12 — Default to the day of a single activity

- **Given** I am viewing a single activity in US-503 without a selected date range  
- **When** I open **Planningsrapport**  
- **Then** both report dates default to the activity’s start date in Europe/Brussels, even if it ends the next day. With these defaults, the report includes all activities starting that day.
- **And** I can change either date using the existing calendar widget before generation.

### AC-13 — Refresh a changed review

- **Given** I have reviewed the selected period and a staffing requirement, activity, assignment or validation result changes  
- **When** I select **Rapport aanmaken**  
- **Then** the system checks current saved data, creates no file and shows the previous and updated results, check times and affected activities or assignments. I can generate again or return to planning.

### AC-14 — Detect changes with equal totals

- **Given** another Coordinator replaces an assigned Volunteer without changing any counts  
- **When** I select **Rapport aanmaken**  
- **Then** I see the replacement, including the previous and current names, before a PDF can be created.

### AC-15 — Check the impact on the selected period

- **Given** a change occurs outside the period after my review  
- **When** I select **Rapport aanmaken**  
- **Then** a changed warning affecting the period triggers a refreshed review. If the report content and validation details are unchanged, the report is generated immediately.

### AC-16 — Recheck every generation attempt

- **Given** I am viewing refreshed results with open positions or warnings  
- **When** I select **Rapport aanmaken** again  
- **Then** the system compares current data with the latest results shown. Another relevant change refreshes the review again. Otherwise it generates the report without requiring me to open details, acknowledge warnings or correct shortages.

### AC-17 — Handle an empty period or failed final check

- **Given** I have reviewed the period  
- **When** the final check finds no remaining activities or cannot complete  
- **Then** no file is generated and my dates are retained. An empty period follows AC-10. A failed check offers a retry and preserves the last successful check time.

### AC-18 — Generate from the validated snapshot

- **Given** the final check matches the latest review  
- **When** planning changes after the system captures the checked data, even while the PDF is being prepared  
- **Then** the PDF uses exactly the data captured by that successful check. Preview and download show the same file. Later changes appear only in current planning and subsequent reports.

## Related specifications

- **Business rules** — [BR-004, BR-006, BR-007, BR-008, BR-010, BR-011, BR-012](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)
- **Screens or wireframes** — [UX-601 — Planningsrapport](https://docs.google.com/document/d/1OkGd5xyw_33BiUe-5mAUUSmllgXzVvL-/edit) · [UX-602 — Planningsrapport downloaden](https://docs.google.com/document/d/158FlehlQrKCS1qADu5bGk7vzjXw4KM58/edit)
- **Related stories** — [US-503](https://drive.google.com/open?id=1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_) · [US-504](https://drive.google.com/open?id=1yVyYR9N0-lHncJlMru0cc8pwXfKjzaxc) · [US-505](https://drive.google.com/open?id=1yGzkd8q97IA_0K5qieoqwk2_tykdTRb9) · [US-602](US-602-download-a-planning-report.md) · [US-603](US-603-consult-the-full-current-planning.md)
- **Sources** — [Product vision §5](https://drive.google.com/open?id=1iudomxRReLSZLtpXfWHCkjFAVoqL8mtc) · [Users and roles §4](https://drive.google.com/open?id=1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct) · [Domain model, ontology and taxonomy](https://drive.google.com/open?id=1xerlKEMflMVAqNiulyb8cEqv1jI7uTVA) · [Domain glossary](https://drive.google.com/open?id=1eIGlbm-njfB3X4qRGJbL0quoU4zoSORG)

## Open items

None.
