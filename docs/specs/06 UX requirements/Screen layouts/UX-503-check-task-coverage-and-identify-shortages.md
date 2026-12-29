# UX-503 — Planning

**User role** — Coordinator in operational planning  
**Related story** — [US-503](https://docs.google.com/document/d/1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_/edit) · [BR-003–BR-004, BR-006–BR-008, BR-010, BR-012, BR-014](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit)  
**Existing UX** — [UX-109](https://docs.google.com/document/d/1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy/edit) · [UX-203](https://docs.google.com/document/d/17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2/edit) · [UX-302](https://docs.google.com/document/d/1DZvxY2WnXZxhWufff8ZBNzjIaQC9qELL/edit) · [UX-304](https://docs.google.com/document/d/1Yr7KpYwvRYh9DdTUwgHZAKjp2lmBoPK5/edit) · [UX-306](https://docs.google.com/document/d/1ELm2zQSk6mrd8WLlFLHvZRy2pJP7EJJj/edit) · [UX-307](https://docs.google.com/document/d/1HpBUrgiUmyMS2dRR8KDo35aj-Xix8HwF/edit) · [UX-308](https://docs.google.com/document/d/1tVc4VwMSPUaLfp0LPQcCAk3ynqRP1kxw/edit)  
**Related stories** — [US-501](https://docs.google.com/document/d/1ffu-b-3BE_J4-tNq-YgK86p9lIdSUDj1/edit) · [US-502](https://docs.google.com/document/d/1T4om_vN438FuC55mRaGgct5lCmqoMG19/edit) · [US-504](https://docs.google.com/document/d/1yVyYR9N0-lHncJlMru0cc8pwXfKjzaxc/edit) · [US-505](https://docs.google.com/document/d/1yGzkd8q97IA_0K5qieoqwk2_tykdTRb9/edit) · [US-601](https://docs.google.com/document/d/1OKhLUpqDuZh8YizxTOG_tATS7oGEheFC/edit) · [US-603](https://docs.google.com/document/d/1md_0BmzdhIJzg6W5E5M7FzUBjoeLwY4u/edit) · [US-604](https://docs.google.com/document/d/1506mfaTTTLcRZYhpH0SgYzVSDUl6hx8r/edit)  
**Shared conventions** — [Design system](https://docs.google.com/document/d/1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9/edit) · [Localization](https://docs.google.com/document/d/1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY/edit) · [Permissions](https://docs.google.com/document/d/1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct/edit)

## User goal

Find vacancies and warnings across scheduled activities, then work on the affected task without losing the review context.

## Layout and wireframes

| Illustrated state | Desktop | Mobile |
| --- | --- | --- |
| Combined roles · filtered to Onderhoud | [Desktop](https://drive.google.com/file/d/1NzS1d8amaE_Ex4FY6WxrO2tgKmF7OoK7/view) | [Mobile](https://drive.google.com/file/d/1Jrce-Pu4tHXYcsmHqlDyrVFUaD0NJFvW/view) |

The example shows a Volunteer who also coordinates planning. Only Onderhoud is displayed. The summary still covers January. Q503-1 through Q503-4 and the warning rules in UX-504 are confirmed.

## Q503-1 — Activity rows

Extend the chronological list in [UX-307](https://drive.google.com/open?id=1HpBUrgiUmyMS2dRR8KDo35aj-Xix8HwF). Share the same summaries and task details with [UX-603](https://docs.google.com/document/d/133BkQRd1Gh6k-9D5h3oa13frNopTRAL-/edit). Start with all activities expanded. **Alles inklappen** and **Alles uitklappen** apply to every listed occurrence. Hide those controls when the list is empty. Toggling one occurrence by identity leaves the others unchanged.

| Always visible in a folded row | Display |
| --- | --- |
| Activiteit | Disclosure arrow and copied name. Retain the personal cue for a Volunteer assigned to this activity. |
| Datum and Tijd | Belgian-local start date and both times. Include the end date when different. |
| Bezetting | Filled / required positions, for example **9/12**. Label the order for assistive technology. |
| Tekort | Show the number open, including **0 open**. Green means full, orange partial and red entirely unstaffed. |
| Waarschuwingen | In the Coordinator’s operational view, show a separate ⚠ count, including zero. A warning never changes staffing. Omit warning data from Volunteer-only and assisted consultation. |

Keep the desktop summary on one compact line. On narrow screens and at high zoom allow wrapping, with the activity, interval and labelled counts together. Keep the date, times, staffing and open count legible. If the name is shortened, announce the full name and show it on expansion. Keep task details and per-activity management actions inside the expanded area.

### Expanded detail

- Show every task’s copied name, assigned names or **Geen toewijzingen**, scheduled requirement, filled count and shortage. Count each person once per task. Sum task counts for activity totals. Use the same staffing colours with numbers at both levels.
- In the Coordinator’s own operational context keep **Activiteit toevoegen** above the list and **Beheren** on the expanded occurrence. Offer UX-501 for a vacancy and UX-502 per assignment. A warning count opens the UX-505 review.
- Use the occurrence requirement after any UX-306 adjustment. Recalculate after changes. UX-304 can move an activity across scopes and UX-308 removes it and its contributions. The **Totaal** row sums staffing for displayed activities, including folded ones. Count unique warnings across those activities as described below.

## Q503-2 — Initial month and return position

Open the month view on the current calendar month in Europe/Brussels. Order activities by local start date and time. Follow [UX-603](https://docs.google.com/document/d/133BkQRd1Gh6k-9D5h3oa13frNopTRAL-/edit) Q603-2 for the initial position after filtering. In the current month, show the first visible activity starting today, otherwise the next one this month. If all visible activities started before today, position at the most recent one. For a past or future month, start at the first visible activity. Keep earlier rows accessible. With no matches, show the applicable empty state. Never change months automatically.

Use **Vorige maand** and **Volgende maand** arrows, direct month/year selection and **Vandaag**. **Vandaag** returns to the current month and the same positioning rule. Returning from an assignment or activity change restores the selected month and scroll position. Refresh the figures without treating the return as a first visit.

## Q503-3 — Review scope and combined filters

| Scope | Selection |
| --- | --- |
| Maand | Use the month controls above. |
| Activiteit | Choose one scheduled occurrence by name and interval. Use its identity for actions. |
| Periode | Use the existing calendar widget for **Begindatum** and **Einddatum**. Both dates are inclusive. Equal dates cover one day. Ranges may cross months and years. |

For a month or period, include activities whose Belgian-local **start date** falls within the selection. For 31/01/2027 alone, exclude a shift starting on 30/01 and ending on 31/01. Include a shift starting on 31/01 and ending on 01/02.

| Filter | Initial value | Effect |
| --- | --- | --- |
| Activiteitstype | Alle activiteiten | Match the selected activity type. Preserve scheduled data when a source definition disappears. |
| Alleen activiteiten met open plaatsen | Off | Require at least one vacancy, including wholly unstaffed activities. |
| Alleen activiteiten met waarschuwingen | Off | Require at least one validation warning, including on fully staffed activities. |

Apply all active filters together (**AND**). **Filters wissen** resets the type and both checkboxes while preserving the review scope and dates. Recalculate the displayed staffing totals whenever the results change.

| Open places only | Warnings only | With Winkelopening selected |
| --- | --- | --- |
| Off | Off | All shop openings |
| On | Off | Shop openings with vacancies |
| Off | On | Shop openings with warnings |
| On | On | Shop openings with both vacancies and warnings |

**Controleer planning** runs UX-504 against current data. Include relevant assignments outside the view when validating. **Planningsrapport** follows UX-601. Prefill the displayed month or range, or the start day of a single activity. Use all activities starting within the final report period regardless of the overview filters.

## Q503-4 — Roles and tab navigation

Use only the existing **Mijn planning** and **Volledige planning** tabs. No role switch or separate management tab is needed.

| Signed-in roles in own context | First tab | Mijn planning | Volledige planning |
| --- | --- | --- | --- |
| Volunteer only | Mijn planning | Read-only | Read-only |
| Coordinator only | Volledige planning | Hidden | Management |
| Volunteer and Coordinator | Mijn planning | Read-only | Management |
| Administrator only | No planning access | Hidden | Hidden |

Management includes activity management, assignments, validation, extended filters and report generation. For both roles, opening **Volledige planning** exposes these actions directly. Keep the personal view read-only and unfiltered. Assisted consultation stays read-only on both tabs, with UX-110 identity controls and the target’s name as in [UX-604](https://docs.google.com/document/d/1RkTTdu4qFX7tSFL9IHfYNLe_GYiT7nfY/edit).

| Transition | Result |
| --- | --- |
| Switch tabs in month view | Keep the selected month and year in both directions. |
| From a single activity or custom range to Mijn planning | Restore the last selected calendar month and year. If none was selected, use the current Belgian month. |
| Back to Volledige planning without changing the personal month | Restore the previous Coordinator scope and filters, including the selected occurrence or dates. |
| Back after explicitly choosing another month in Mijn planning | Open the newly chosen month and year instead of restoring the previous review. |

These restoration rules concern Coordinator review. For Volunteer-only access, [UX-603](https://docs.google.com/document/d/133BkQRd1Gh6k-9D5h3oa13frNopTRAL-/edit) Q603-1 retains type and vacancy filters across tabs, month changes and **Vandaag** within Planning. Leaving Planning or signing out resets them. Personal assignments remain unfiltered.

## Worked staffing check

| Taak | Vereist | Ingepland | Tekort | Bezetting |
| --- | ---: | ---: | ---: | --- |
| Onthaal | 2 | 0 | 2 | Geen bezetting |
| Groenten | 3 | 2 | 1 | Gedeeltelijk |
| Kassa | 1 | 1 | 0 | Volledig |
| **Totaal** | **6** | **3** | **3** | **Gedeeltelijk** |

## Screen states and accessibility

- While loading, show **Planning laden…**. On failure show “Planning laden lukt niet.” with **Opnieuw proberen**. Keep **Geen activiteiten gepland** distinct from “Er zijn geen activiteiten die voldoen aan de geselecteerde filters.” Keep scope controls available and hide both bulk disclosure actions for an empty list.
- On desktop use scoped column headers. On mobile keep each label and value together. Maintain numeric and text equivalents to colour and give each warning count an activity-specific accessible name.
- Use Enter or Space on the heading toggle. Announce expanded state and keep folded content out of the tab order. Keep **Beheren** separate. Opening details or returning must not change staffing.

## Filtered totals and full validation

Apply [UX-504](https://docs.google.com/document/d/1RhhpQnT_JAYYIpDLIhlgfMGt7DnISpXO/edit) Q504-1 and Q504-2. The **Planning** list and **Controleresultaten** summary have different scopes. Label both with the selected period or occurrence.

- Show the number of displayed activities out of the selected scope, their open positions and their unique warnings. For example, “8 van 18 activiteiten weergegeven · 3 open plaatsen · 4 waarschuwingen”.
- Each activity shows every distinct violation affecting it once. **Totaal unieke waarschuwingen** counts a shared violation once across all displayed rows, even if it appears on several badges. Never sum those badges. If only one of two overlapping activities is visible, its overlap still counts once.
- Keep the full summary and category detail independent of filters. In the illustrated January case, the **Onderhoud** filter leaves one of three activities, two vacancies and three warnings. The summary still covers three activities, three vacancies and four unique warnings. Even with zero matches, keep the full summary available.
- Selecting a category can reveal assignments outside the filters. Returning restores the scope, filters and list position. The report uses its own final period.

## Validation boundary

Restrict staffing totals to the displayed activities. For each affected person check all assignments relevant to the month, start date or overlapping interval, even across types and outside the filter. An overnight activity starting yesterday can explain a warning today without adding to today’s staffing.

## Shared safeguards

Follow UX-109 for the signed-in header, role-based navigation and mobile **Menu**. Recheck permissions on every request. Clear restricted data on access loss. Use Dutch (Belgium), local dates in dd/MM/yyyy and times in HH:mm (Europe/Brussels). Support keyboard operation, visible focus, labelled controls, status announcements and reflow at 320 CSS px and 200% zoom. Aim for 44 px controls. Prevent repeated submissions while busy.

## Acceptance checks from US-503

- [ ] **AC-01 — Find every vacancy** — Reproduce the 2, 1 and 0 shortages above and the total of 3.
- [ ] **AC-02 — Use the scheduled requirement** — Change the scheduled requirement to four, fill two and change the default. Two remain open.
- [ ] **AC-03 — Count people once per task** — Count two people referenced three times as two and show a duplicate warning.
- [ ] **AC-04 — Separate shortages from warnings** — Verify green coverage with a warning and an independent shortage elsewhere.
- [ ] **AC-05 — Recheck current planning** — Fill a vacancy and delete another occurrence. Recheck all totals.
- [ ] **AC-06 — Choose the review scope** — Review one month, one occurrence and a range across months using local starts.
- [ ] **AC-07 — Review activity totals and expand tasks** — Compare displayed totals to expanded task counts, including wholly unstaffed activities.
- [ ] **AC-08 — Filter the overview** — Test type and both checkboxes against the four combinations above. A fully staffed warned activity passes the warning filter and fails the vacancy filter.
- [ ] **AC-09 — Distinguish staffing levels from warnings** — Test all three colours, text equivalents and independent warning indicators at both levels.
- [ ] **AC-10 — Validate beyond the displayed scope** — Filter out a related activity crossing midnight. Keep its conflict and exclude its positions.

## Verification of the confirmed decisions

- [ ] **Q503-1** — Fold an overnight activity on desktop and mobile. Verify both dates and times, staffing and vacancies. Check the warning count only in operational review. Expand again to reveal management actions where permitted.
- [ ] **Q503-2** — Check today, the next visible activity and the last match when all visible activities are before today. Browse across a year boundary, verify the first visible activity of the chosen month, edit an assignment and an activity, verify month and scroll restoration, then choose **Vandaag**.
- [ ] **Q503-3** — Test one day and a cross-year range. Apply all three filters and clear them. Compare displayed totals, an off-screen conflict and the unfiltered report for the period.
- [ ] **Q503-4** — As a combined user, select January, review a February–March range with filters, then switch to personal planning. Verify January. Switch back without changing month and recover the filtered range. Repeat with an explicit April selection and verify April opens. Test the same transitions from a single activity.
- [ ] Check each role combination and both assisted tabs. Verify that Coordinator actions cannot be invoked from read-only consultation.

- [ ] **Q504-1 and Q504-2** — Verify activity counts of 4, 4 and 3 give a unique total of 4. Filter to Onderhoud and verify 3 in the list and 4 in the full summary. Open a hidden conflict and return with the filter intact.

## Open questions

None for UX-503. Warning aggregation and validation scope follow UX-504.
