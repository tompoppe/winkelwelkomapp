# UX-202 — Maximum per maand

**User role** — Volunteer; Coordinator acting on behalf of a current Volunteer  
**Related story** — [US-202](https://drive.google.com/open?id=1ObXkmkRKhMI8xjl1lswy3YnY99gMW8TN) · BR-008, BR-009, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-106 — Mijn profiel](https://drive.google.com/open?id=1SzGGNpFgO9rpmA3rm_WFFp9KbnEb6JrP) · [UX-107 — Gebruikers zoeken](https://drive.google.com/open?id=1MFa3dPGZOxImYSwLLw0mj2QkB8wEFXYf) · [UX-110 — Assistance](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No)

**Implementation baseline** — [GitHub main at cb5e765](https://github.com/tompoppe/winkelwelkomapp/commit/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1), inspected 23 December 2026. Status below means source code exists, not that every acceptance check has passed in a running application.

## User goal

Set, modify or remove the maximum number of working days I am willing to undertake in a selected calendar month/year. A Coordinator may do the same for any current Volunteer.

## Reuse and remaining work

| Area | Existing implementation | Epic 2 delta |
| --- | --- | --- |
| Entry | Mijn profiel → Maandlimiet; assistance section Maandlimiet | Reuse; no new page or menu item. |
| Input and storage | Existing month/year input, non-negative integer field, optional blank, update/create/delete and stored limits list | Keep data model and core form. Ensure period changes load that period's saved value before editing (currently GET defaults to current month and POST redirects to same path). |
| Zero/no limit | Field accepts 0, blank deletes; profile distinguishes 0 werkdagen / Geen maandlimiet | Add explicit remove action and distinguish no saved limit from blank unsaved input or unavailable data. |
| Confirmation | Existing saved message identifies name and month | Keep; stay on selected month/year after change, confirm deletion separately and refresh current values. |
| Planning integration | Read-only assignments exist; no monthly validation UI | Do not add scheduling in this story; preserve assignments and test revalidation with Epic 5. |

Evidence: [LimitForm](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/volunteers/forms.py) · [work/update](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/volunteers/views.py) · [work template](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/templates/work.html) · [MonthLimit](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/volunteers/models.py) · [volunteer tests](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/tests/test_volunteers.py).

## Entry and exit

Open the existing Maandlimiet section from Mijn profiel or the Coordinator's active assistance context. Use current Belgian-local calendar month/year on first entry unless returning to a chosen period. If assisted, retain the banner “Je werkt voor [naam vrijwilliger].” and switch/stop links. The account menu shows the signed-in account. On save or removal, remain on the selected month/year and update the recorded limits list. Return to the profile or switch sections through existing navigation.

## Layout and wireframes

| View | Proposed wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/1596SglF_rc4h7wwR6EX9YlFHpL2gGbrj/view?usp=drivesdk) | Coordinator assisting Milan, January 2027 limit 4 |
| Mobile | [Mobile](https://drive.google.com/file/d/1-VEXCrbcFn_ggAE258QJoCSMeBglqdDf/view?usp=drivesdk) | Same form; actions stacked |

| Order | Dutch UI | Component / behaviour |
| --- | --- | --- |
| 1 | Maximum per maand | Existing heading |
| 2 | Existing section navigation | Maandlimiet active |
| 3 | Maand en jaar | Existing period input, initially selected period. Changing selection loads that month's current MaxPerMonth. Accessible month/year control or existing native month input with usable fallback. |
| 4 | Maximum per maand | Whole non-negative integer input; show value for selected period when saved. Label and help “Vul het maximale aantal werkdagen in. 0 betekent geen werkdagen.” |
| 5 | Geen maandlimiet | If the loaded period has no entry, show this explicit state beside/above the empty input; never use a placeholder 0. |
| 6 | Opslaan / Opslaan voor [naam vrijwilliger] | Existing primary button; saves entered integer, not blank as implicit removal. |
| 7 | Maandlimiet verwijderen | Secondary action shown/enabled only for a saved limit, including zero; explicitly remove the selected period's limit. |
| 8 | Maandlimieten | Reuse existing stored limits list; show month/year and days, including 0. Empty list: “Geen maandlimiet”. |

## Interactions

| Control | Action | Result |
| --- | --- | --- |
| Maand en jaar | Change | If draft changed, confirm discard before switching. Load saved value of selected month/year; show loading until resolved and disable save during loading. |
| Maximum per maand | Enter | Validate whole non-negative number. No artificial maximum or target added by this spec. |
| Opslaan | Activate | Save only the entered number for selected Volunteer and period; invalid input, including a blank used as a numeric save, has no side effect. Keep current period selected and confirm name/period. |
| Maandlimiet verwijderen | Activate | Explicitly remove the stored entry for the selected period only (proposed confirmation: “Maandlimiet voor januari 2027 verwijderen?”; remove/cancel, identifying Volunteer in assistance mode). No change to other months or assignments. |
| Recorded month row | Select if already supported | May use the same period selector to load that entry; no separate editing surface needed. |
| Andere vrijwilliger kiezen / Stoppen | Navigate | Preserve existing assistance context and unsaved-edit handling. Never carry a month limit draft to another Volunteer. |

## Screen states

| State | Required presentation |
| --- | --- |
| Positive maximum | Number input populated; read-only profile uses “1 werkdag” or “[n] werkdagen”. |
| Explicit zero | Input 0; profile shows “0 werkdagen”. Remove action available. |
| No entry | “Geen maandlimiet”; empty numeric input; save requires a number. Remove action hidden/disabled. |
| Invalid month/year or number | Field error: “Kies een geldige maand en jaar.” or “Vul een geheel getal van 0 of meer in.” Keep saved value intact. |
| Save of a number | “Maandlimiet opgeslagen voor [naam] voor [maand en jaar].” |
| Successful removal | “Maandlimiet verwijderd voor [naam] voor [maand en jaar].” Show no-limit state; preserve other saved periods. |
| Data unavailable / failed write | “Maandlimiet niet beschikbaar” or actionable save error and “Probeer opnieuw”; do not turn missing data into a no-limit state. |
| Maximum reduced below assigned days | Saving is permitted. Preserve assignments; the comparison in UX-203 and planning validation show the exceeded limit once assignment data is available. |
| Permission/target withdrawn | Refuse save/remove, clear inaccessible content, return safely. |

## Accessibility and reuse

Reuse the current application shell, official logo, sidebar/mobile Menu, form controls, messages, loading indicators and permission checks. Apply the existing design system (navy, warm cream, peach; Nunito Sans). Use semantic headings, persistent labels, a visible focus treatment, keyboard navigation, 44 px preferred touch targets, and reflow at 320 CSS px. Do not rely on colour alone. Announce loading, success and errors using existing status/alert patterns; prevent duplicate submission. Confirm before discarding unsaved edits; no data from a previous Volunteer or period may be applied to a newly selected one. If the role is lost, clear unauthorised content and return safely under US-111; if the assisted Volunteer ceases to be eligible for assistance, end assistance and prohibit further writes. Keep email private.

## Acceptance checks from US-202

| AC | UX check | Scope |
| --- | --- | --- |
| 01 | Choose January 2027, enter 4, save, confirm correct period and value. | Reuse; **extend period persistence** |
| 02 | Open January and February in turn and see saved 4 and 2; change January only to 3. | **Extend period-specific loading** |
| 03 | Enter 0; show zero, not no limit. | Reuse |
| 04 | Use explicit removal on positive/zero entry; see “Geen maandlimiet”. | **Extend removal interaction** (underlying delete exists) |
| 05 | Coordinator sees target while saving/removing; confirmation names Volunteer and period. | Reuse; extend removal confirmation |
| 06 | Reject negative, fractional, non-numeric or invalid period. No accidental delete via blank. | Reuse validation; **extend blank handling** |
| 07 | Reduce to 2 with 3 assigned working days; accept edit, keep assignments; warning in comparison/planning. | Dependency on UX-203 / Epic 5 |
| 08 | Unauthorised or invalid assistance requests cannot write; safe error. | Reuse and verify |
| 09 | Reopen selected month and profile; show only latest value. | Reuse; verify period consistency |

No new commitment type, calendar availability editor or automatic redistribution is introduced.
