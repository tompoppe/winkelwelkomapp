# UX-603 — Volledige planning

**User role** — Volunteer, assisted Volunteer consultation, or Coordinator with cumulative planning rights  
**Related story** — [US-603](https://docs.google.com/document/d/1md_0BmzdhIJzg6W5E5M7FzUBjoeLwY4u/edit) · [BR-003–BR-004, BR-009–BR-011, BR-013–BR-014](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit)  
**Existing UX** — [UX-109](https://docs.google.com/document/d/1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy/edit) · [UX-103](https://docs.google.com/document/d/1Oz6kMFlxXe8BHO_Ua0qbuTeojvfWwJEF/edit) · [UX-110](https://docs.google.com/document/d/1d91etLcItsDaJZZaI7QuoVNFumANF5No/edit) · [UX-307](https://docs.google.com/document/d/1HpBUrgiUmyMS2dRR8KDo35aj-Xix8HwF/edit)  
**Related stories** — [US-503](https://docs.google.com/document/d/1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_/edit) · [US-505](https://docs.google.com/document/d/1yGzkd8q97IA_0K5qieoqwk2_tykdTRb9/edit) · [US-601](https://docs.google.com/document/d/1OKhLUpqDuZh8YizxTOG_tATS7oGEheFC/edit) · [US-604](https://docs.google.com/document/d/1506mfaTTTLcRZYhpH0SgYzVSDUl6hx8r/edit)  
**Shared conventions** — [Design system](https://docs.google.com/document/d/1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9/edit) · [Localization](https://docs.google.com/document/d/1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY/edit) · [Permissions](https://docs.google.com/document/d/1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct/edit)

## User goal

See everyone’s current assignments and open positions, including activities where I have no task.

## Layout and wireframes

| Illustrated state | Desktop | Mobile |
| --- | --- | --- |
| Volunteer-only view · personal highlight | [Desktop](https://drive.google.com/file/d/13WbUgaSRQPEYsvfpXN6WLjM5QxYdKo_N/view) | [Mobile](https://drive.google.com/file/d/1QPEYuocmRLqgF1eGU2KrTvLekq17LbiV/view) |

The wireframes illustrate a proposed layout. Sample data, placement and new wording are proposals. Story-defined controls, messages and behaviours apply.

## Entry and exit

Open **Planning** as a Volunteer. It starts on **Mijn planning** for the current month in Europe/Brussels. Select **Volledige planning**. Retain the selected month and year in both directions. Reuse UX-307 and UX-503 activity and task rows. Consult current operational data even if no report exists and even if the viewer has no assignments.

## Coordinator access and month restoration

Follow [UX-503](https://docs.google.com/document/d/1AiYw7SCU2DMNc8porg3EkaqVdhHYJgD-/edit) Q503-4. Use the existing tabs without a role switch. A Coordinator alone opens **Volledige planning** directly and has no personal tab. Someone with both roles starts in read-only **Mijn planning** and selects **Volledige planning** for activity management, assignments, validation, extended filters and reports. Both tabs remain read-only during assistance.

- **Month view** — Switching either way preserves month and year.
- **Single activity or custom period** — On opening **Mijn planning**, show the last selected calendar month, falling back to the current Belgian month. The activity or range does not replace the remembered month.
- **Return to Volledige planning** — Restore the Coordinator’s previous scope and filters unless the person explicitly selected a different month in **Mijn planning**. In that case open the newly chosen month. Personal assignments remain independent of full-view filters.

## Volunteer monthly schedule

| Region | Behaviour |
| --- | --- |
| Month navigation | Previous and next arrows, direct month/year selection and **Vandaag**. Allow past and future months. No custom range needed for Volunteers. |
| List position | Follow Q603-2 for the selected month. **Vandaag** returns to the current Belgian month with the active filters. |
| Activiteitstype | Initially **Alle activiteiten**. Restrict results by activity type. |
| Alleen activiteiten met open plaatsen | Initially off. Combine with type. Include activities with at least one open position, even when completely unstaffed. |
| Activity | Chronological by Belgian-local start date and time. Even when folded, show the arrow, name, date, both times, overnight end date where relevant, filled/required positions and open count. Use one compact desktop line and allow mobile wrapping. Hide task details until expanded. |
| Expanded tasks | Show every task, assigned names or **Geen toewijzingen**, and filled/required counts. Follow the occurrence-specific requirement and distinct count from UX-503. |
| Personal identification | Highlight the activity even when folded. Use a subtle background plus a text cue such as **Je bent ingepland**. On expansion highlight the viewer’s name with **(ik)** on every assigned task. Follow UX-604 for assistance. |

For Coordinator review, apply UX-503 Q503-1 to Q503-3. Include the separate warning count and combine the activity type with the vacancy and warning checkboxes using AND. **Filters wissen** keeps the period. Show per-activity management actions only on expansion. Do not expose these additions in Volunteer-only or assisted views.

Preserve UX-307 individual and bulk disclosure. Start expanded and allow **Alles inklappen** and **Alles uitklappen**. Keep the full name on expansion. At activity and task levels, use green for full, orange for partial and red for no staffing. Pair every colour with text or numbers. For example, 1/2 for Onthaal and 1/1 for Kassa yield one open position for the activity.

## Q603-1 — Volunteer filters during a Planning visit

For Volunteer-only access, keep both full-schedule filters for the current visit to **Planning**. Apply the type and vacancy conditions together. Coordinator scope and filter restoration continue to follow UX-503 Q503-4.

| Action | Result |
| --- | --- |
| First open of **Volledige planning** during a visit | **Activiteitstype** is **Alle activiteiten**. **Alleen activiteiten met open plaatsen** is off. |
| Switch to **Mijn planning** | Remember both selections. Show all personal assignments for the selected month, regardless of type or staffing. |
| Return to **Volledige planning** | Restore both filters for the month and year now selected. |
| Use the month arrows, select a month or year, or choose **Vandaag** | Keep both filters, including when there are no matches. |
| Leave **Planning** and return, or sign out and sign in again | Start with the defaults on the next visit. |

For example, a Volunteer can look for **Winkelopening** activities with vacancies across January, February and March. Their March maintenance assignment still appears in **Mijn planning**. Returning to **Volledige planning** shows March shop openings with vacancies.

## Q603-2 — Initial position in a monthly list

Apply the following rules when opening a month, navigating between months or selecting **Vandaag**. Use Belgian-local start dates and times in Europe/Brussels. In the full schedule, consider only activities matching all active filters. In [UX-604](https://docs.google.com/document/d/1RkTTdu4qFX7tSFL9IHfYNLe_GYiT7nfY/edit), use only the selected Volunteer’s assignments, independently of those filters.

| Selected month and visible results | Initial position |
| --- | --- |
| Current month with entries starting today | First entry starting today |
| Current month with no entry today and later entries this month | Next entry this month |
| Current month with only earlier entries | Most recent visible entry, by start date and time |
| Past or future month with entries | First visible entry of that month |
| No entries | Keep the month selected and show the applicable empty state. Distinguish an empty month from a filter with no matches. |

Keep all earlier rows accessible. Never move automatically to another month. Returning from an activity or assignment edit still restores the originating scroll position under UX-307 and UX-503.

For example, on 27/01/2027, if the only matches are on 5, 12 and 26 January, scroll to 26 January even if the filters hide an activity on 29 January. If that activity also matches, scroll to 29 January.

## Access and updates

- **Volunteer alone** — Read-only. Withhold assignment actions, management, validation filters, counts and results, and report actions. Exclude conflicts, availability violations and monthly-limit violations from returned data. Reject direct change, validation and generation attempts.
- **Coordinator** — Preserve full consultation and operational permissions in the Coordinator’s own context. A combined account retains both sets of permissions. Keep the assisted Volunteer context read-only as in UX-307. Administrator alone has no planning access.
- **Privacy** — Show authorised display names, including UX-103 replacements for anonymised people. Never expose others’ email addresses. Reopening shows current replacements, staffing changes and deletions regardless of any earlier PDF.

## Screen states and accessibility

| State | Visible text and recovery |
| --- | --- |
| No activities this month | Er zijn geen activiteiten gepland voor deze maand. Keep month navigation. |
| Month populated but filters match nothing | Er zijn geen activiteiten die voldoen aan de geselecteerde filters. Keep both controls available. |
| Loading or failure | Reuse **Planning laden…** and **Planning laden lukt niet.** with **Opnieuw proberen**. Do not substitute either empty message. |

Use keyboard-operable tabs and a labelled month selector. Announce the selected month, expanded state, personal cue and staffing figures. Retain focus on the disclosure control. Use labelled task rows on mobile and retain text cues when colour is unavailable.

## Shared safeguards

Follow UX-109 for the signed-in header, role-based navigation and mobile **Menu**. Recheck permissions on every request. Clear restricted data on access loss. Use Dutch (Belgium), local dates in dd/MM/yyyy and times in HH:mm (Europe/Brussels). Support keyboard operation, visible focus, labelled controls, status announcements and reflow at 320 CSS px and 200% zoom. Aim for 44 px controls. Prevent repeated submissions while busy.

## Acceptance checks from US-603

- [ ] **AC-01 — See the full schedule** — Open as an unassigned Volunteer before any report. Include other people and empty tasks.
- [ ] **AC-02 — See changes after publication** — Reopen after a replacement, staffing change and deletion. Check the latest data.
- [ ] **AC-03 — Keep Volunteer access read-only** — Try to edit, validate and generate from Volunteer-only access. Deny each.
- [ ] **AC-04 — Apply cumulative permissions** — Compare Coordinator, combined and Administrator-only access.
- [ ] **AC-05 — Protect contact information** — Inspect expanded rows and returned data for other people’s email addresses.
- [ ] **AC-06 — Open the full schedule for the selected month** — Switch tabs across months. Check order, intervals and today or next positioning.
- [ ] **AC-07 — Navigate between months** — Navigate across years and back with Vandaag. Earlier rows remain reachable.
- [ ] **AC-08 — Find activities with vacancies** — Check filter defaults, each filter and their combination with unstaffed activities.
- [ ] **AC-09 — Inspect staffing by activity and task** — Compare activity totals and task ratios with UX-503 in all three staffing states.
- [ ] **AC-10 — Explain empty results** — Distinguish a month with no activities from a filter with no results.
- [ ] **AC-11 — Enforce role permissions in the shared overview** — Inspect direct responses for restricted data and test unauthorised actions after a role change.
- [ ] **AC-12 — Keep full-schedule filters within Planning** — Filter to Winkelopening with open positions. Visit a month with no matches, change months on the personal tab and return. Check both filters after **Vandaag** and verify personal work remains unfiltered.
- [ ] **AC-13 — Reset filters on a new visit** — Leave Planning for another screen and return. Repeat after signing out and in. Verify both defaults each time.
- [ ] **AC-14 — Position the monthly list using visible activities** — Use 27 January as today. Match two activities today, then only a later date, then only earlier dates. Verify the first today, next this month and most recent earlier match in turn. Check the first match in a past and a future month.

## Shared planning checks

- [ ] Compare the same folded occurrence in Coordinator, Volunteer and assisted views. Check wrapped mobile intervals, staffing and personal cues. Only operational planning includes warnings.
- [ ] Switch between tabs as a combined user. Confirm that only **Volledige planning** offers management, without an extra role switch.

## Open questions

None.
