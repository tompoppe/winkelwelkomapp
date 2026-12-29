# UX-604 — Mijn planning

**User role** — Volunteer for self, Coordinator assisting a selected Volunteer  
**Related story** — [US-604](https://docs.google.com/document/d/1506mfaTTTLcRZYhpH0SgYzVSDUl6hx8r/edit) · [BR-006, BR-008–BR-011, BR-013–BR-014](https://docs.google.com/document/d/1X-5y4thoqCplbdFrgTnDrF3sFKNus84l/edit)  
**Existing UX** — [UX-109](https://docs.google.com/document/d/1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy/edit) · [UX-110](https://docs.google.com/document/d/1d91etLcItsDaJZZaI7QuoVNFumANF5No/edit) · [UX-203](https://docs.google.com/document/d/17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2/edit) · [UX-307](https://docs.google.com/document/d/1HpBUrgiUmyMS2dRR8KDo35aj-Xix8HwF/edit) · [UX-403](https://docs.google.com/document/d/11bbab8hFSx-_2SWFHu8aTPiR_QtdbWmz/edit)  
**Related stories** — [US-503](https://docs.google.com/document/d/1AXeh1JTftvHCe38DcVPiEdDil1c03VZ_/edit) · [US-603](https://docs.google.com/document/d/1md_0BmzdhIJzg6W5E5M7FzUBjoeLwY4u/edit)  
**Shared conventions** — [Design system](https://docs.google.com/document/d/1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9/edit) · [Localization](https://docs.google.com/document/d/1zenUuCka9wZOd_7YTGQWhg32WoyxKbLY/edit) · [Permissions](https://docs.google.com/document/d/1wgVq3KZna7GKRd6B4_tfWxRuOIQYW4Ct/edit)

## User goal

Read every task I am assigned to, see my monthly total and find the other people working with me.

## Layout and wireframes

| Illustrated state | Desktop | Mobile |
| --- | --- | --- |
| Combined roles · read-only personal tab | [Desktop](https://drive.google.com/file/d/1buwgfufblK5RfwP43RFVczI6iRu8ystI/view) | [Mobile](https://drive.google.com/file/d/1W2qr_J5cQHRBVJoF2piF2-mfsTyT_yGM/view) |
| Assisted planning | [Desktop](https://drive.google.com/file/d/1HqvPE_pBxvwsdsBCx2rce9sAMvLSlAhw/view) | [Mobile](https://drive.google.com/file/d/1WWBBHz1M47WZTv-Nqg3v-WARODurTet4/view) |
| Two tasks in one occurrence · collapsed | [Desktop](https://drive.google.com/file/d/16dWvtNy5H54Ygb6qrN58SXlbjU1763CW/view) | [Mobile](https://drive.google.com/file/d/1VlN9pfG_9cbSaVCO0_mhIRBbOuDISzM5/view) |
| Two tasks in one occurrence · expanded | [Desktop](https://drive.google.com/file/d/1tar-rN9K_8ilEI7Owo3VM9c3u1PbvBGc/view) | [Mobile](https://drive.google.com/file/d/1YY_P3t3UieZHAwuwjjJe5o3jvjSSQbBa/view) |

The wireframes illustrate different examples. Sample data and placement are illustrative. The navigation and grouping rules below apply.

## Entry and exit

For a Volunteer, open **Planning** on **Mijn planning** in the current Belgian month. **Volledige planning** opens UX-603 for the same month and year. Switching back retains both. A Coordinator without the Volunteer role can assist someone else but has no personal Volunteer schedule of their own.

### Q604-1 — Planning shortcuts

Keep **Toewijzingen** as a shortcut to the shared personal tab. There is no separate assignment screen. The destination of **Planning** depends on whether the Coordinator is helping someone.

| Entry point | Destination |
| --- | --- |
| Main **Planning** navigation for a Volunteer, including combined roles | **Mijn planning** for the current Belgian month |
| Main **Planning** navigation for a Coordinator without the Volunteer role | **Volledige planning** in the Coordinator’s own context |
| Own profile → **Toewijzingen** | **Mijn planning** |
| Assistance → **Toewijzingen** | **Planning van [naam vrijwilliger]** |
| Assistance → **Planning** | **Volledige planning** with the assisted Volunteer highlighted |

Carry the selected month and year from the profile or assistance screen. If no month is selected, use the current month in Europe/Brussels. The personal tab stays read-only. Assistance retains the target, banner, **Stoppen** and Coordinator account menu on both read-only tabs. Access to another Volunteer’s profile alone does not grant access to that person’s personal tab.

## Coordinator access and month restoration

Follow [UX-503](https://docs.google.com/document/d/1AiYw7SCU2DMNc8porg3EkaqVdhHYJgD-/edit) Q503-4. Use the existing tabs without a role switch. A Coordinator alone opens **Volledige planning** directly and has no personal tab. Someone with both roles starts in read-only **Mijn planning** and selects **Volledige planning** for activity management, assignments, validation, extended filters and reports. Both tabs remain read-only during assistance.

- **Month view** — Switching either way preserves month and year.
- **Single activity or custom period** — On opening **Mijn planning**, show the last selected calendar month, falling back to the current Belgian month. The activity or range does not replace the remembered month.
- **Return to Volledige planning** — Restore the Coordinator’s previous scope and filters unless the person explicitly selected a different month in **Mijn planning**. In that case open the newly chosen month. Personal assignments remain independent of full-view filters.

## Personal view

1. Use the same previous/next arrows, direct month/year choice and **Vandaag** as UX-603. Allow past and future months. Use the personal positioning rules below.
2. Show the UX-203 distinct working-day count and current maximum for this person and month. Use Belgian-local start dates across all activity types. Two tasks on one date produce two rows and one working day. An overnight activity counts only in its start month.
3. List only this person’s current assignments, in chronological order. Each task has its own row showing **Datum**, **Tijd**, **Activiteit** and **Mijn taak** without expansion. Show actual dates and times at both ends of an overnight interval.
4. Expand the occurrence once to see colleagues and their tasks through the shared UX-603 detail. Keep every personal task visible. There are no personal filters. A full-schedule filter cannot hide a personal assignment.
5. In **Volledige planning** highlight every relevant occurrence even when folded, with a subtle background and textual cue. On expansion mark each personal name, for example **Jan Peeters (ik)**.

### Q604-2 — Multiple tasks in one activity

Group task rows by scheduled activity identity. Keep separate occurrences distinct even when their names, dates or times match. Never group by date alone.

- **Collapsed** — Show a row for every personal task. Place one expansion arrow on the first row of each group. On mobile, stack the task rows under their shared activity name, date and interval.
- **Expanded** — Keep all personal rows visible. Directly below the last row, show a single **Taken en vrijwilligers** section with every task, assigned names or **Geen toewijzingen**, and filled/required positions. Highlight the person on every assigned task. Use **(ik)** only for self-consultation. Do not display Coordinator validation warnings.
- **Independent groups** — Opening another activity leaves existing groups open. Collapsing one hides only its shared details. Expansion never changes the working-day count.

For example, Jan Peeters works **Onthaal** and **Groenten** at the same **Winkelopening** on 08/01/2027, then works as **Chauffeur** for **Goederentransport** on 09/01/2027. Three task rows form two groups. With a maximum of five days, his summary reads **2 dagen ingepland · Maandmaximum 5 dagen**. Opening Winkelopening reveals both personal highlights and the staffing of Kassa and Magazijn once.

### Personal list position under [UX-603](https://docs.google.com/document/d/133BkQRd1Gh6k-9D5h3oa13frNopTRAL-/edit) Q603-2

On opening a month or using **Vandaag**, use the assignments of the Volunteer whose schedule is open. During assistance this is the selected Volunteer. Use Belgian-local start dates and times.

- In the current month, position at the first assignment starting today. If none starts today, use the next assignment this month. If only earlier assignments remain, use the most recent one.
- In any past or future month, position at the first assignment of the selected month.
- Keep earlier rows accessible. Never advance to another month automatically. For a month with no assignments use the personal empty state below.

Under UX-603 Q603-1, a Volunteer-only user retains full-schedule filters while switching tabs and changing months within **Planning**. These filters never affect the personal list, its position or its working-day count.

## Summary and states

| Case | Example Dutch display |
| --- | --- |
| Below limit | 3 dagen ingepland · Maandmaximum 5 dagen |
| At limit | 5 dagen ingepland · Maandmaximum 5 dagen |
| Over limit | 6 dagen ingepland · Maandmaximum 5 dagen |
| Zero limit | 1 dag ingepland · Maandmaximum 0 dagen |
| No limit | 3 dagen ingepland · Geen maandmaximum |
| No assignments | 0 dagen ingepland · Maandmaximum 5 dagen |

This summary is informational throughout. Keep Coordinator warnings out of it. Follow the US-604 wording here and retain the existing UX-203 profile labels. Reuse the calculation. Do not add a second profile comparison or limit editor.

For a successful empty personal month show “Je bent deze maand niet ingepland.” **Bekijk volledige planning** opens the same month in UX-603. On a failed read use the planning retry state, never a zero summary. On reopening, show current tasks and remove replaced or deleted work even when an older PDF still lists it.

## Assisted consultation

| Element | Behaviour when helping Jan Peeters |
| --- | --- |
| Entry | Follow UX-110 via **Vrijwilligers** and **Vrijwilliger helpen** for a current Volunteer with a non-anonymised account. No Volunteer sign-in or report is needed. |
| Identity | Keep **Je werkt voor Jan Peeters.** and **Stoppen** visible on both tabs. The account menu identifies the signed-in Coordinator. |
| Personal tab | **Planning van Jan Peeters**. Load his tasks, monthly figures and highlights. Never substitute the Coordinator’s own data. |
| Full tab | Highlight Jan’s activities and name with a text cue identifying him, without **(ik)**. Retain the selected month and assistance banner. |
| Exit | **Stoppen** clears the target and returns to **Vrijwilligers**. Switching people follows UX-110. Clear stale data if eligibility for assistance or access is lost. |

## Responsive layout and accessibility

Keep both tabs and the summary above the list. On mobile wrap long names, the assistance banner and time intervals. Expose each task with its activity and interval before expansion. Give the group’s single keyboard-operable control an accessible name identifying the activity, date and time. Announce its expanded state, associate it with the shared details and keep focus on the control when toggled. Ensure highlights remain understandable without colour. This consultation offers no acceptance, decline, replacement request, swap, sign-up or assignment editing. Coordinator operational permissions remain available in their own planning context.

## Shared safeguards

Follow UX-109 for the signed-in header, role-based navigation and mobile **Menu**. Recheck permissions on every request. Clear restricted data on access loss. Use Dutch (Belgium), local dates in dd/MM/yyyy and times in HH:mm (Europe/Brussels). Support keyboard operation, visible focus, labelled controls, status announcements and reflow at 320 CSS px and 200% zoom. Aim for 44 px controls. Prevent repeated submissions while busy.

## Acceptance checks from US-604

- [ ] **AC-01 — Identify my work** — Identify each personal task across activity types without a report.
- [ ] **AC-02 — Show all assignments** — Show both same-day tasks and exact overnight start and end.
- [ ] **AC-03 — Reflect changes** — Reopen after replacement and reassignment. Verify the current person’s rows.
- [ ] **AC-04 — Consult on behalf of a Volunteer** — Assist someone who never signs in. Check target and actor on both tabs.
- [ ] **AC-05 — Keep roles distinct** — Test a Coordinator without a personal Volunteer role.
- [ ] **AC-06 — Open the personal tab and retain the month** — Open in the current month and switch both ways without resetting the selected year or month.
- [ ] **AC-07 — Navigate personal assignments** — Navigate past and future months. Verify today positioning and independence from full-view filters.
- [ ] **AC-08 — Read the schedule without expanding activities** — Read one row per task before expansion and inspect colleagues afterwards.
- [ ] **AC-09 — Summarise distinct working days** — Check distinct dates, zero, no limit, at and above maximum, without validation warnings.
- [ ] **AC-10 — Recognise personal assignments in the full schedule** — Check collapsed activity cue and expanded name with (ik) on every assigned task.
- [ ] **AC-11 — Show an empty month** — Check exact empty text and the same-month link.
- [ ] **AC-12 — Identify the assisted Volunteer** — Verify assisted label, persistent banner, correct highlights without (ik) and Stoppen.
- [ ] **AC-13 — Keep the personal view read-only** — Verify read-only personal actions and unchanged Coordinator permissions.
- [ ] **AC-14 — Position the month using personal assignments** — Check the first personal assignment today, next this month and most recent earlier assignment when no later work remains. Check the first assignment in past and future months. Repeat during assistance with different work for the Coordinator.
- [ ] **AC-15 — Open my schedule from my profile** — Select a different year in the profile and follow **Toewijzingen**. Check the same personal tab as the main entry. Verify the current-month fallback and unchanged profile permissions.
- [ ] **AC-16 — Use the planning shortcuts during assistance** — Test each shortcut with a selected month and without a selection. Check both destinations, the target banner, account menu and **Stoppen**. Verify that neither tab offers management actions.
- [ ] **AC-17 — Show one shared detail section per occurrence** — Check Onthaal and Groenten on desktop and mobile. Verify two visible rows, one keyboard-operable control, one detail section and two personal highlights. Repeat during assistance without **(ik)**.
- [ ] **AC-18 — Expand separate occurrences independently** — Expand two occurrences on one date. Check that matching names or times never merge them. Collapse one and verify that the other stays open and the monthly count is unchanged.

## Shared planning checks

- [ ] From January review a range spanning February and March. Open **Mijn planning** and verify January. Return without changing the month and verify the same filtered range. Repeat with a single occurrence.
- [ ] Repeat after choosing April in **Mijn planning**. Confirm that **Volledige planning** opens April. Verify that the personal tab remains read-only in each case.

## Open questions

None.
