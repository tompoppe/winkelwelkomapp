# UX-307 — Planning

**User role** — Coordinator  
**Related story** — [US-307](https://drive.google.com/open?id=1VzBxdBm2NQGcFYx_RGvJzZoGlhRXWn8M) · [BR-002, BR-004, BR-010, BR-014](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-109](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-203](https://drive.google.com/open?id=17s4TVSXKV6LqLks5a77Pv-oPEESuTPT2)  
**Implementation baseline** — [Planning template](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/templates/work.html) · [Activity models](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/src/activities/models.py) · [Decisions including Q-010](https://github.com/tompoppe/winkelwelkomapp/blob/d07617cef9d4fbefa2b0087556fe924db5283050/docs/questions.md) · source review only.

## User goal

Scan open places across activities, then expand an occurrence to see which tasks need volunteers.

## Reuse and remaining work

Extend /planning/ and the planning branch of work.html. Preserve the existing assignment names, Geen toewijzingen and empty list. The assisted Volunteer view uses the same template. Keep that view read-only.

## Entry and exit

Existing Planning navigation → Beheren (UX-302) or Activiteit toevoegen (UX-301). After an activity or assignment change, restore the selected month and originating scroll position.

## Layout and wireframes

[Desktop](https://drive.google.com/file/d/1ls4Q3611tXu6pRshg_Ylzh_Tl0jK34lQ/view) · [Mobile](https://drive.google.com/file/d/1-H37qy10j61zSIlJAGoiLKSO2st-XkXg/view)

The example shows the Coordinator’s **Volledige planning** after two activities have been folded. The first visit starts expanded. The data illustrates scheduled work, without prescribing configuration defaults.

| Activiteit | Datum | Tijd | Bezetting | Tekort | Waarschuwingen |
| --- | --- | --- | ---: | ---: | ---: |
| ▸ Winkelopening | 14/05/2027 | 09:00–12:00 | 3/7 | 4 open | 0 |
| ▸ Vervoer | 14/05/2027 | 13:00–14:00 | 2/2 | 0 open | 0 |
| ▾ Winkelopening | 14/05/2027 | 15:00–18:00 | 3/7 | 4 open | 0 |

**Folded** — Use one compact desktop line. Allow wrapping on narrow screens and at high zoom. Show the disclosure arrow, name, local date, both times, filled/required positions and total open places. Include both dates for overnight activities. Show a separate warning count only in Coordinator operational planning. Keep personal cues in Volunteer consultation. Shorten long names with an ellipsis where necessary and reveal the full name on expansion. Keep task details and per-activity management actions hidden when folded.

**Expanded** — Keep the full existing view. Group tasks by occurrence. Keep assignment names beneath each task. On mobile, show a card per occurrence and a labelled count row per task, e.g. “1 van 3 ingepland · Nog 2 nodig”. Show both dates for overnight activities.

## Interactions

- Start expanded. Activate the activity heading to fold or unfold only that occurrence. Other activities keep their state, even when they share the same name.
- Place **Alles inklappen** and **Alles uitklappen** above the list. Each applies to every listed occurrence, including those outside the viewport. Hide both when the list is empty. Folding is available in read-only views and never changes planning data.
- For each task, subtract distinct assigned volunteers from the required number, with a minimum of zero. Sum these shortages across tasks. For the afternoon shop opening, Kassa 1/3, Onthaal 0/2 and Vervoer 2/2 give **3/7** with **4 open** (2 + 2 + 0). Show **0 open** when covered. Refresh the total when assignments or requirements change.

1. Order by Belgian-local start date and time. Follow [UX-603](https://docs.google.com/document/d/133BkQRd1Gh6k-9D5h3oa13frNopTRAL-/edit) Q603-2 for the initial position after filtering. In the current month, show the first visible activity starting today, otherwise the next one this month. If all visible activities started before today, position at the most recent one. For a past or future month, start at the first visible activity. **Vandaag** returns to the current month using the same rules. Keep earlier rows accessible. With no matches, show the applicable empty state. Never change months automatically. Identify each occurrence by copied name and Belgian-local interval. Use its identity for actions.
2. Count distinct assigned Volunteers per task. Show an unfilled task, a partial shortage and a fully covered task distinctly. Do not hide a task with no assignments.
3. After a change refresh the relevant row. Exclude deleted activities. Keep occurrences whose definitions have disappeared. Limit management actions to the Coordinator’s own planning context. Follow the role and tab rules below.

## Screen states

| State | Visible text or content | Behaviour |
| --- | --- | --- |
| Loading | Planning laden… | Mark the list busy. |
| Empty | Geen activiteiten gepland | Keep creation available to Coordinators. |
| No filter matches | Er zijn geen activiteiten die voldoen aan de geselecteerde filters. | Keep the period and offer **Filters wissen** in the Coordinator view. |
| Read failed | Planning laden lukt niet. | Offer Opnieuw proberen instead of an empty result. |
| Covered | Volledig bezet | Show zero remaining alongside the status. |

## Accessibility and reuse

Make the heading toggle keyboard accessible with Enter and Space. Announce the full name, interval, staffing, open count, expanded state and any authorised warning count. Keep focus on the activated control and remove folded content from keyboard navigation. Keep Beheren separate from the toggle. Use a heading per occurrence and scoped table headers. Include the name and interval in each Beheren accessible name. Express shortages numerically as well as visually. Follow the shared focus and error patterns. Check keyboard navigation and 200% zoom. Keep assistance read-only. Enforce Coordinator permissions on every write, including direct submissions.

## Acceptance checks from US-307

- [ ] **AC-01 — Distinguish occurrences** — Given two activities share a copied name and start on the same day at different times. When I consult the overview. Then I can distinguish their intervals in Belgian local time and see the tasks for each occurrence.
- [ ] **AC-02 — Identify shortages** — Given one task requires three Volunteers and has one assigned, another requires two and has none, and a third is fully staffed. When I review their coverage. Then the first two each show two unfilled positions and the third shows no shortage.
- [ ] **AC-03 — Show current planning** — Given one activity has lost its source definition and another has been deleted. When I review current activities. Then the first remains readable using its copied data and the deleted activity is absent.
- [ ] **AC-04 — Enforce Coordinator permissions** — Given a signed-in user holds only the Volunteer or Administrator role. When they attempt to change staffing from the overview through a direct request. Then the operation is denied and current planning remains unchanged.

## Folding checks

- [ ] Fold one of two same-name occurrences. Only that occurrence changes. Verify a single desktop line and mobile wrapping with a long name and an overnight interval. Check that the end time, staffing and open count remain readable.
- [ ] From a mixed list, choose **Alles inklappen**. Verify the totals, including **0 open**, then expand a single row and check the original interval, assignments, task counts and permitted actions.
- [ ] Choose **Alles uitklappen**. Every occurrence shows its original details. Repeat with the keyboard and check the assisted view remains read-only.

## Dependency and out of scope

Assignment editing and publication remain in Epics 5 and 6.

## Decisions from the shared planning overview

- [UX-503](https://docs.google.com/document/d/1AiYw7SCU2DMNc8porg3EkaqVdhHYJgD-/edit) Q503-1 to Q503-3 define the row, previous/next month arrows, direct month/year choice, **Vandaag**, single activity and inclusive calendar ranges. Filter by Belgian-local start date. An earlier start that overlaps the period affects conflict checks only.
- Coordinators combine type, vacancy and warning filters with AND. **Filters wissen** retains the scope. Staffing totals include only visible results. Report selection is independent of these filters.
- Under Q503-4, Coordinators manage work in **Volledige planning**. Volunteer-only access is read-only. Users with both roles start on **Mijn planning** and switch to **Volledige planning** for management. A Coordinator alone has no personal tab. An Administrator alone has no access to planning. See [UX-603](https://docs.google.com/document/d/133BkQRd1Gh6k-9D5h3oa13frNopTRAL-/edit) and [UX-604](https://docs.google.com/document/d/1RkTTdu4qFX7tSFL9IHfYNLe_GYiT7nfY/edit) for monthly consultation, assistance and tab transitions.

## Open questions

None for this overview.
