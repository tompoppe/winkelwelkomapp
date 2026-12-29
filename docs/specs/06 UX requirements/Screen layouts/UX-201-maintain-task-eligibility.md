# UX-201 — Inzetbaar voor

**User role** — Volunteer; Coordinator acting on behalf of a current Volunteer  
**Related story** — [US-201](https://drive.google.com/open?id=1P7QxKVV_ZFeasP_2pAquHUNcq86vHOKg) · BR-001, BR-005, BR-009, BR-010, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-106 — Mijn profiel](https://drive.google.com/open?id=1SzGGNpFgO9rpmA3rm_WFFp9KbnEb6JrP) · [UX-107 — Gebruikers zoeken](https://drive.google.com/open?id=1MFa3dPGZOxImYSwLLw0mj2QkB8wEFXYf) · [UX-110 — Assistance](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No)

**Implementation baseline** — [GitHub main at cb5e765](https://github.com/tompoppe/winkelwelkomapp/commit/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1), inspected 23 December 2026. Status below means source code exists, not that every acceptance check has passed in a running application.

## Implemented profile layout

[Current design and interactions](../../../ux/profile/README.md) · [Desktop](../../../ux/profile/tasks-desktop.jpg) · [Mobile](../../../ux/profile/tasks-mobile.jpg)

The two tabs are **Beschikbaarheid** and **Taken**. Both offer **Naar overzicht**. The calendar arrows select the month for available dates, the editable maximum and the comparison with the saved maximum. One **Opslaan** or **Annuleren** covers all draft dates and limits across months. Assistance retains **Planning** outside the tabs. These screens supersede earlier profile wireframes.

## User goal

Select the task types I am willing and able to perform. A Coordinator can make the same changes for a selected Volunteer.

## Reuse and remaining work

| Area | Existing implementation | Epic 2 delta |
| --- | --- | --- |
| Entry | Mijn gegevens → Mijn profiel → Taken; Vrijwilliger helpen → Taken | Reuse both routes and section navigation; no separate module or additional main menu item. |
| Editing | Checkbox list, preselected eligible task types, empty selection, Opslaan / Opslaan voor [naam], save confirmation | Preserve the existing interaction; verify self-service and delegated editing against US-201. |
| Retired/removed task identities | Current form choices are queried from configured definitions; update uses a multiple-choice set | Keep unavailable task definitions hidden. Update only the eligibility references for currently available task definitions; preserve existing unavailable references in storage on every save. |
| Permission and target isolation | Existing protected personal and assisted routes, banner, switch/stop and unsaved-edit warning | Keep these mechanisms. Recheck permissions and target at save; verify safe feedback if an assisted target changes or disappears. |
| Existing assignments | Assignment model checks eligibility on new/changed assignment; tests include clearing eligibility while an assignment remains | No assignment changes in this screen. Regression-test preservation. |

Evidence: [TasksForm](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/volunteers/forms.py) · [work and update](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/volunteers/views.py) · [work template](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/templates/work.html) · [sections](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/src/templates/sections.html) · [volunteer tests](https://github.com/tompoppe/winkelwelkomapp/blob/cb5e7651ea593acbbfbfccdea7dfeb69ef53ade1/tests/test_volunteers.py).

## Entry and exit

- Personal: Mijn gegevens → Mijn profiel → Taken, or use the existing Taken section link. Checklist label: Inzetbaar voor.
- Assisted: Gebruikers zoeken → current Volunteer profile → Vrijwilliger helpen → Taken. Keep “Je werkt voor [naam vrijwilliger].”, Andere vrijwilliger kiezen and Stoppen. The account menu remains the signed-in Coordinator's name.
- Save on the same screen and update the displayed current selections. Choose Beschikbaarheid or Naar overzicht; stop assistance returns to the directory.
- Other users can view currently available eligible task types via US-107; do not display retired, removed or unresolved task definitions in Volunteer profiles. Do not expose editing controls outside personal or valid assistance context.

## Layout and wireframes

Keep the existing single-column form. Keep the existing checkbox group inside Taken.

| View | Proposed wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/14n01wrv1cu0gfxSTNiT0XU_AXc3F8MuG/view?usp=drivesdk) | Personal editing, displaying only currently available tasks |
| Mobile | [Mobile](https://drive.google.com/file/d/1-e5eJO6BQZpxWK3ue_0ljHojYK3fXBPg/view?usp=drivesdk) | Same fields and actions, reflowed |

| Order | Dutch UI | Component / behaviour |
| --- | --- | --- |
| 1 | Mijn profiel | In assistance, show the selected name |
| 2 | Beschikbaarheid · Taken | Taken active |
| 3 | Selecteer de taken die je wil en kan uitvoeren. | Optional concise field instruction |
| 4 | Configured task names | Existing checkbox group; display only currently available task definitions, once each in alphabetical order; checked means eligible. Do not display retired, removed or unresolved definitions, even if an eligibility reference is retained for them. |
| 5 | Opslaan / Opslaan voor [naam vrijwilliger] | Existing primary save action. |
| 6 | Naar overzicht | Return to Overzicht. Assistance also offers Stoppen. |

## Interactions

| Control | Action | Result |
| --- | --- | --- |
| Checkbox | Check/uncheck | Updates the draft of currently available task types only; no automatic save. An empty visible selection is allowed. |
| Opslaan | Activate | Revalidate configuration, selection and permission; update only the active Volunteer’s eligibility for currently available task definitions, preserving all existing unavailable references in storage. Show “Taken opgeslagen voor [naam].” (existing message). |
| Other section / volunteer / Stoppen | Navigate | Preserve existing unsaved-edit confirmation. Never transfer draft changes to another Volunteer. |
| Probeer opnieuw | Retry | Reload current configuration and saved values before a retry; retain unsaved edits only when still valid and associated with the same target. |

## Screen states

| Condition | Display and response |
| --- | --- |
| No current eligibility selected | All available checkboxes unchecked; profile shows “Nog geen taken ingesteld” after save. Existing unavailable references are retained in storage and remain invisible. |
| No currently available task types | “Geen taken beschikbaar”; no historical tasks or identifiers are displayed. Existing unavailable eligibility references remain stored. |
| A definition becomes unavailable | Hide it on reload and preserve its existing eligibility reference. If a submitted selection is stale or includes a newly selected unavailable task, reject the invalid save and offer to reload current choices without altering eligibility. A renamed available definition uses its current name and unchanged identity. |
| Data unavailable | “Taken niet beschikbaar” with “Probeer opnieuw”; do not display misleading unchecked values or allow overwriting missing data. |
| Permission or target withdrawn | “Geen toegang” and safe return; no changes. |
| Successful update | Refresh the visible selection of currently available tasks in the form and subsequent profile views (US-106/107); no automatic notifications or change-history interface. Historical eligibility references remain unchanged and continue to be used for identity-based assignment checks under BR-005. |

## Accessibility and reuse

Reuse the current application shell, official logo, sidebar/mobile Menu, form controls, messages, loading indicators and permission checks. Apply the existing design system (navy, warm cream, peach; Nunito Sans). Use semantic headings, persistent labels, a visible focus treatment, keyboard navigation, 44 px preferred touch targets, and reflow at 320 CSS px. Do not rely on colour alone. Announce loading, success and errors using existing status/alert patterns; prevent duplicate submission. Confirm before discarding unsaved edits; no data from a previous Volunteer or period may be applied to a newly selected one. If the role is lost, clear unauthorised content and return safely under US-111; if the assisted Volunteer ceases to be eligible for assistance, end assistance and prohibit further writes. Keep email private.

## Acceptance checks from US-201

| AC | UX check | Scope |
| --- | --- | --- |
| 01 | Select/deselect available configured tasks; save; see the same visible set in own and authorised other profile views, while retained unavailable references are unchanged. | Reuse and regression-test |
| 02 | Deselect all displayed tasks, save; empty profile label; any unavailable references remain stored; BR-005 still applies. | Reuse and verify |
| 03 | Coordinator saves in the same form with selected name visible; only selected record changes. | Reuse |
| 04 | Other viewer / Administrator-only cannot edit; direct requests denied. | Reuse and verify |
| 05 | Save after removing a task type; existing assignments remain. | Regression-test |
| 06 | Retired, removed or unresolved task identities never appear in the form or profile; saving any visible selection (including none) preserves their existing references. Renamed available tasks keep their identity and show their current name. | **Extend persistence and regression-test** |
| 07 | Invalid, stale or unauthorised save gives feedback without altering data. | **Verify/extend** |

No ranked preferences, task-definition management or new assignment editor is introduced.
