# UX-601 — Planningsrapport

**User role** — Coordinator  
**Related story** — [US-601](https://docs.google.com/document/d/1OKhLUpqDuZh8YizxTOG_tATS7oGEheFC/edit) · [BR-004, BR-006–BR-008, BR-010–BR-012](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit)  
**Existing UX** — [UX-109](https://docs.google.com/document/d/1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy/edit) · [UX-303](https://docs.google.com/document/d/18oMiZU-Ln516JoAdeGhRnUS9IKSu3R4q/edit) · [UX-307](https://docs.google.com/document/d/1HpBUrgiUmyMS2dRR8KDo35aj-Xix8HwF/edit) · [UX-401](https://docs.google.com/document/d/1UL6ibV9Q5_EuEWrUxs1QVObceyW_nnPc/edit)  
**Related stories** — [US-503](https://docs.google.com/document/d/1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_/edit) · [US-504](https://docs.google.com/document/d/1yVyYR9N0-lHncJlMru0cc8pwXfKjzaxc/edit) · [US-505](https://docs.google.com/document/d/1yGzkd8q97IA_0K5qieoqwk2_tykdTRb9/edit) · [US-602](https://docs.google.com/document/d/1HAYyDlaQUQz16Li9Aom7Ay59_p8_KadJ/edit) · [US-603](https://docs.google.com/document/d/1md_0BmzdhIJzg6W5E5M7FzUBjoeLwY4u/edit)  
**Shared conventions** — [Design system](https://docs.google.com/document/d/1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9/edit) · [Localization](https://docs.google.com/document/d/1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY/edit) · [Permissions](https://docs.google.com/document/d/1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct/edit)

## User goal

Review current staffing for a period and generate a snapshot without closing operational planning.

## Layout and wireframes

| Illustrated state | Desktop | Mobile |
| --- | --- | --- |
| Full report period · unique warning counts | [Desktop](https://drive.google.com/file/d/11v0cSYsUu-8D5L5xJ6VupQm5pCCh28nl/view) | [Mobile](https://drive.google.com/file/d/16FTgXsX4OvonxHjMidX-oJu3_6I7KVxg/view) |
| Changes detected before generation | [Desktop](https://drive.google.com/file/d/12hp6y6Df2LLxV-NIwHSzSIG1w_H-zq8z/view) | [Mobile](https://drive.google.com/file/d/1lOw5V3RYnGhxMOPNS1sCtK-jjjXL2VyL/view) |

The wireframes illustrate two independent examples. Sample data and placement are illustrative. The controls, messages and interaction rules below apply.

## Entry and exit

Open **Planningsrapport** in the Coordinator’s UX-503 overview. Keep the selected period visible through review and generation. **Terug naar planning** restores the originating scope, filters and list position. A successful generation opens the ready state in UX-602. Volunteer-only and Administrator-only users have no generation control or direct access.

### Return from an unavailable PDF

When an authorised Coordinator selects **Nieuw rapport aanmaken** in [UX-602](https://docs.google.com/document/d/158FlehlQrKCS1qADu5bGk7vzjXw4KM58/edit) Q602-1, reopen the period selection. Preselect the previous dates when available. Otherwise use the existing period defaults where the originating view is known, or let the Coordinator choose the dates. Allow either date to be changed.

Run a fresh check for the selected period and show the results for review. Do not reuse the previous validation or generate a PDF on entry. **Rapport aanmaken** follows Q601-1, including a further check for changes. **Terug naar planning** returns to the overview without creating a file.

## Report period

| Starting view | Begindatum | Einddatum |
| --- | --- | --- |
| Calendar month | First day of the displayed month | Last day of that month |
| Custom range | Displayed first date | Displayed last date |
| Single occurrence without a range | Belgian-local start date | The same start date, even for overnight work |

Use the existing UX-303 / UX-401 calendar for each labelled endpoint. Show its selected date, Monday-first navigation and visible focus. Each endpoint selects one date. Allow past and future dates. Availability restrictions, saved availability markings and activity-creation conflicts do not apply. Both endpoints may be the same and may cross months or years.

Include **every** activity starting between the final dates inclusive in Europe/Brussels. An activity beginning before the period and ending inside it is excluded. One beginning inside and ending afterwards is included. Selecting one occurrence preselects a day, so other activities starting that day also appear. Overview filters do not restrict the report.

## Validation before generation

Follow [UX-504](https://docs.google.com/document/d/1RhhpQnT_JAYYIpDLIhlgfMGt7DnISpXO/edit) Q504-1 and Q504-2 for the final inclusive report dates. Always check every activity starting in this period, even when the Coordinator entered from a filtered list or from one occurrence. Recheck relevant overlaps, availability and monthly commitments against current data across boundaries.

Show **Controleresultaten** with the final dates, the last completed check time, activities, open positions, all six categories including zeroes and **Totaal unieke waarschuwingen**. A shared violation counts once across the period. Selecting a category shows all affected assignments, including any hidden in the original list. Related assignments outside the period provide context without contributing their staffing to the report.

For example, if filtering to Winkelopening shows four unique warnings but the final month contains twelve, the pre-generation summary shows twelve. These warnings stay in the application. Neither shortages nor warnings prevent generation. The PDF contains open positions and excludes all validation warnings.

## Interaction and screen states

1. **Request** — Check dates before requesting a fresh UX-504 validation. Where a date is invalid, associate the exact message below with its field and focus the first error. Keep any valid endpoint.
2. **Review** — Show the final period, completed check time, activities, open positions and six categories with access to affected assignments. Invalidate the previous review on date changes. A prior manual check cannot substitute for pre-generation validation.
3. **Generate** — On every **Rapport aanmaken**, revalidate current saved data for the final period. Follow Q601-1 below. Warnings and open positions never require acknowledgement.
4. **Ready** — Present the generated PDF under UX-602. Keep operational planning editable. Do not introduce a publication status, approval, lock, automatic notification or distribution.

| Condition | Exact Dutch message |
| --- | --- |
| Start missing | Selecteer een begindatum. |
| End missing | Selecteer een einddatum. |
| End earlier than start | De einddatum mag niet vóór de begindatum liggen. |
| No activity starts in the period | Er zijn geen activiteiten gepland voor de geselecteerde periode. Kies een andere periode. |

An empty period produces no file. An entirely unstaffed activity is a valid result with all positions open. For a failed check or generation, explain which step failed, retain the dates and offer a retry. Never present an earlier file as a new result.

## Confirmed decision Q601-1 — Changes after review

Compare the report content and validation details from the final check with the latest results shown for the same dates. Compare activity, task and Volunteer identities as well as displayed values, staffing and the assignments involved in each warning. Equal totals can hide a replacement or a resolved warning offset by a new one.

| Final check | Result of this attempt |
| --- | --- |
| Same content and validation details | Generate immediately from the same data captured by the successful check. Later edits cannot affect this PDF. |
| Relevant change | Stay on **Planningsrapport** with the dates intact. Create no file. Show the refreshed review below. |
| Last activity removed or moved outside the period | Show the existing empty-period message and allow date adjustment. An activity with no assignments still qualifies. |
| Check failed | Create no file. Retain the dates and last successful check time. Explain the failure and offer **Opnieuw proberen**. Run the check again on retry. |

Refresh when activities are added, removed, rescheduled or moved into or out of scope, when staffing requirements or assignments change, or when warnings appear, change or disappear. An edit outside the dates matters if it changes validation inside the period. Ignore a new check time alone, unrelated edits and availability changes with no effect on the report or validation.

### Refreshed review

Announce the following message above **Controleresultaten**.

> **De planning is gewijzigd sinds de laatste controle.**  
> De controleresultaten zijn bijgewerkt. Je kunt de wijzigingen bekijken of het rapport aanmaken.

Show **Vorige controle** and **Nieuwe controle** with both local check times. Label changed values with signed differences as well as visual emphasis. Under **Wat is er gewijzigd?**, identify each affected activity, date, interval, task and Volunteer where applicable. Explain the change and its effect, even when counts are identical. Keep current warning details accessible through UX-504.

**Rapport aanmaken** repeats the final check against the latest results shown. If another relevant change occurs, refresh again using that review as the previous column. **Terug naar planning** restores the original context. No checkbox, approval, inspection of details or correction is required. Changing either report date starts a fresh review without comparing different periods. Keep the comparison within this review flow and out of the PDF. Do not retain a change history.

### Example for 01/01/2027–31/01/2027

Both checks took place on 27/12/2026. Open positions are counted separately from unique warnings.

| Controle | Vorige controle · 09:45 | Nieuwe controle · 09:48 |
| --- | ---: | ---: |
| Activiteiten | 18 | 18 |
| Openstaande plaatsen | 5 | **6 (+1)** |
| Niet-beschikbare vrijwilligers | 3 | **4 (+1)** |
| Maandmaximum overschreden | 2 | 2 |
| Meerdere taken per activiteit | 1 | 1 |
| Meerdere opdrachten per dag | 2 | 2 |
| Overlappende activiteiten | 0 | 0 |
| Dubbele toewijzingen binnen een taak | 0 | 0 |
| Totaal unieke waarschuwingen | 8 | **9 (+1)** |

- **Toewijzing verwijderd** — Marie Janssens · Kassa · Winkelopening · 08/01/2027 · 09:00–12:00 · 1 extra open plaats.
- **Beschikbaarheid ingetrokken** — Jan Peeters · Onthaal · Winkelopening · 15/01/2027 · 09:00–12:00 · 1 nieuwe waarschuwing · nog ingepland.

## Responsive layout and accessibility

On desktop align both checks by row. On mobile keep each previous and new value together under its category, with both check times above the list. Announce the changed review and make changes identifiable without colour.

Order the two fields, validation summary and generation control consistently. On mobile keep both endpoints labelled and the calendar grid within the work area. Provide full Dutch date labels, keyboard selection and a visible selected state. Announce loading, completion and failures. Restore focus to the originating field after calendar selection.

## Shared safeguards

Follow UX-109 for the signed-in header, role-based navigation and mobile **Menu**. Recheck permissions on every request. Clear restricted data on access loss. Use Dutch (Belgium), local dates in dd/MM/yyyy and times in HH:mm (Europe/Brussels). Support keyboard operation, visible focus, labelled controls, status announcements and reflow at 320 CSS px and 200% zoom. Aim for 44 px controls. Prevent repeated submissions while busy.

## Acceptance checks from US-601

- [ ] **AC-01 — Report the selected period** — Check inclusion inside the period and exclusion outside it.
- [ ] **AC-02 — Revalidate immediately before generation** — Withdraw availability after a manual check and inspect the new warning before generation.
- [ ] **AC-03 — Publish with unresolved issues** — Generate with an unstaffed task and an overlap. Preserve both activities and assignments.
- [ ] **AC-04 — Keep planning open** — Edit the schedule after generation without a status transition or notification.
- [ ] **AC-05 — Restrict publication** — Test Coordinator-only success and Volunteer-only and Administrator-only denial.
- [ ] **AC-06 — Preselect the displayed period** — Check month and range defaults, change either endpoint and verify the final selection.
- [ ] **AC-07 — Include both boundary dates** — Test 31 December to 1 January and 31 January to 1 February against a January report.
- [ ] **AC-08 — Allow single-day and longer periods** — Generate for one day, a past period, a future period and multiple months.
- [ ] **AC-09 — Validate dates before generation** — Submit missing and reversed dates. Compare exact messages and verify no file.
- [ ] **AC-10 — Handle an empty period** — Choose a period with no starts. Check the message, adjust and retry.
- [ ] **AC-11 — Include entirely unstaffed activities** — Include a wholly unstaffed occurrence as the only activity.
- [ ] **AC-12 — Default to the day of a single activity** — From an overnight occurrence generate for all starts on its first day.
- [ ] **AC-13 — Refresh a changed review** — Remove an assignment and withdraw availability for a different assigned person. Check the notice, previous and current values, both changes and the absence of a PDF.
- [ ] **AC-14 — Detect changes with equal totals** — Replace a Volunteer while keeping all counts identical. Check both names, task, activity and interval in the refreshed review.
- [ ] **AC-15 — Check the impact on the selected period** — Create an overnight conflict across the boundary. Verify the review refreshes. Repeat with an unrelated change and verify immediate generation.
- [ ] **AC-16 — Recheck every generation attempt** — Make another relevant edit before retrying. Compare with the last review shown. Retry without further edits and generate with unresolved issues.
- [ ] **AC-17 — Handle an empty period or failed final check** — Remove the last activity and verify the empty message. Separately simulate a failed check, retain dates and time, and recheck on retry.
- [ ] **AC-18 — Generate from the validated snapshot** — Edit an assignment after capture but before the PDF is ready. Verify the preview and download both retain the checked assignment.

## Shared warning checks

- [ ] Enter from a filtered overview and compare the report check with an unfiltered validation of the same dates. Check one shared overlap is counted once, both assignments are accessible and neither warning details nor counts appear in the generated PDF.

## Open questions

None.
