# UX-403 — Beschikbaarheid voor een vrijwilliger beheren

**User role** — Coordinator, whether or not they also hold the Volunteer role  
**Related story** — [US-403](https://drive.google.com/open?id=18oNqa6LJwEHieR3Vdajm7WWw_o9LuLGV) · [BR-006–BR-010, BR-013](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-110](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No) · UX-401 and UX-402 (shared calendar)  
**Implementation baseline** — [existing assistance routes and update](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/volunteers/views.py) · [work template and assistance banner](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/templates/work.html) · [section links](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/templates/sections.html) · [form safeguards and access refresh](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/static/app.js) · [calendar](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/static/calendar.js) · [volunteer tests](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/tests/test_volunteers.py). Source inspection only.

## Implemented profile layout

[Current design and interactions](../../../ux/profile/README.md) · [Desktop](../../../ux/profile/assisted-desktop.jpg) · [Mobile](../../../ux/profile/assisted-mobile.jpg)

The two tabs are **Beschikbaarheid** and **Taken**. Both offer **Naar overzicht**. The calendar arrows select the month for available dates, the editable maximum and the comparison with the saved maximum. One **Opslaan** or **Annuleren** covers all draft dates and limits across months. Assistance retains **Planning** outside the tabs. These screens supersede earlier profile wireframes.

## User goal

Maintain another Volunteer's available dates, even if they never log in, while being able to see exactly whose availability is being edited.

## Reuse and remaining work

| Area | Existing implementation | Epic 4 change |
| --- | --- | --- |
| Role and target | Coordinator assistance uses their own account, with a specific current Volunteer target in the route and existing access checks | Keep this; do not impersonate or require the Coordinator to have a Volunteer role. |
| Assistance context | Banner, selected name, switch and Stoppen, role refresh and section links | Retain. Replace the old single-date form with the exact UX-401/402 editor for that target. |
| Saved confirmation | Existing on-screen confirmation identifies selected Volunteer and one date | Support all affected dates after a multi-date save; no automatic notification or separate assisted-action history. |
| Save and failure | Existing transaction and busy/offline/dirty-edit patterns | Adapt to calendar draft and recheck role/target and allowed dates on every save. Keep edits associated only with the selected Volunteer. |

## Entry and exit

- In Vrijwilligers, find a person by name, open their Volunteer profile and choose Vrijwilliger helpen (existing UX-110 entry). Assistance is available only for current Volunteers with non-anonymised accounts.
- Open the Beschikbaarheid section of the selected Volunteer. Do not use the Coordinator’s personal availability context.
- Save in the calendar using Opslaan voor [naam vrijwilliger]. Remain in the current assistance context and month, with a confirmed change.
- Andere vrijwilliger kiezen returns to the directory. Ask before discarding unsaved edits; if cancelled, remain with the current target and draft.
- Stoppen returns to Vrijwilligers and clears the target without saving unsaved changes as specified by US-403. Do not transfer or apply those changes to that Coordinator or a different Volunteer.

## Layout and wireframes

[Desktop](https://drive.google.com/file/d/1qtDyvamRsAb5QDRR2rb14HfZ8R0jZHu4/view?usp=drivesdk) · [Mobile](https://drive.google.com/file/d/1DWmkXsvt4jsHyuY5A-ZKaQciwGxza05z/view?usp=drivesdk)

The examples show Coordinator Noor Peeters assisting Milan Jacobs on 26/12/2026. Historic selections (10 and 17 December) remain visible but not editable, and 28 and 30 December are pending selections. The example Coordinator also has a Volunteer role; the Mijn gegevens navigation is only present when granted. A Coordinator-only account can use this screen without that navigation.

```text
Account: Noor Peeters
Je werkt voor Milan Jacobs.
Andere vrijwilliger kiezen | Stoppen

Milan Jacobs
Beschikbaarheid | Taken
Beschikbare datums
Selecteer of deselecteer datums voor Milan.

[‹]                 december 2026                 [›]
 ma   di   wo   do   vr   za   zo
       1    2    3    4    5    6    (past, read-only)
  7    8    9  [10]  11   12   13    (past, read-only)
 14   15   16  [17]  18   19   20    (past, read-only)
 21   22   23   24   25  <26>  27    (26 = today)
[28]  29  [30]  31

Beschikbaar | Niet beschikbaar | Verleden
Maandlimiet · Maximum per maand [   ]
Ingeplande werkdagen · Opgeslagen maximum
2 datums toegevoegd · nog niet opgeslagen
[Opslaan voor Milan Jacobs]  Annuleren
Naar overzicht | Planning | Toewijzingen
```

- Use the same calendar, styles, legend and interaction as UX-401/402.
- Keep the selected Volunteer’s name prominent in the assistance banner on desktop/mobile and in the Save label; the account control always identifies the signed-in Coordinator. Assistance context stays visible when changing months or sections; never confuse actor and target.
- On small screens stack the banner/action links and wrap section navigation. Primary Save spans the working area.
- UX-403 supersedes the old date/availability fields shown in legacy UX-110 wireframes; Planning and Toewijzingen appear below the editor.

## Interactions

| Control | Action | Result |
| --- | --- | --- |
| Vrijwilliger helpen | Activate | Load only the selected current Volunteer's stored selections and show their name. |
| Month navigation / day selection | Navigate or toggle | Apply UX-401/402 to target only. Keep draft across months; today/future dates editable, historical dates read-only, no scheduled-activity prerequisite. |
| Opslaan voor [naam] | Activate | Recheck Coordinator rights and target status, then persist exactly the selected target's intended changes. |
| Annuleren | Activate | Restore saved selections for this target without saving. |
| Andere vrijwilliger kiezen | Activate | If dirty, ask to discard; no automatic save. Never transfer draft to the new target. |
| Toewijzingen | Activate during assistance | Open **Planning van [naam vrijwilliger]** for the selected Volunteer in the shared Planning screen. |
| Planning | Activate during assistance | Open **Volledige planning** with the assisted Volunteer’s assignments highlighted. |
| Stoppen | Activate | Exit and clear target without saving. |

Under [UX-604](https://docs.google.com/document/d/1RkTTdu4qFX7tSFL9IHfYNLe_GYiT7nfY/edit) Q604-1, both shortcuts carry the selected month and year into Planning. If no period is selected, use the current month in Europe/Brussels. Both tabs remain read-only during assistance. Keep the assistance banner, **Stoppen** and the signed-in Coordinator’s account menu visible. Highlight the selected Volunteer without **(ik)**.

- A successful save confirms the selected Volunteer and affected date(s). If multiple dates are changed, use a short status with an accessible list of affected dates and whether they were added/withdrawn.
- Preserve the Coordinator’s personal dates even when they are also a Volunteer and share the same date with the selected target.
- Recheck permissions before save and on direct requests. If the selected person loses Volunteer role or is anonymised, block save, clear selection and restricted content, and provide safe return to the directory. Administrator-only and Volunteer-only users cannot use assistance.
- After network failure, retain the draft only for that selected Volunteer. On retry, confirm current data first and apply intended additions/removals once. If switching Volunteers, do not show stale data from the old Volunteer during loading.
- Existing assignments and working-day counts remain unchanged. Withdrawal on an assigned start date yields the BR-007 warning at subsequent validation. No automatic notices or history.

## Screen states

| State | Visible text or content (proposed Dutch copy) | Response |
| --- | --- | --- |
| Active assistance | Je werkt voor Milan Jacobs. | Account menu remains Noor Peeters; calendar only shows Milan’s dates. |
| Loading or unavailable | Gegevens niet beschikbaar. Probeer opnieuw. | Never substitute the actor’s dates or an apparently empty saved calendar; block edits. |
| Unsaved | Maandlimiet · Maximum per maand [   ]
Ingeplande werkdagen · Opgeslagen maximum
2 datums toegevoegd · nog niet opgeslagen | Changes stay in selected target’s draft across months. |
| Confirm switch | Niet-opgeslagen wijzigingen verwerpen? | Continue to directory only after confirmation; otherwise retain current target/draft. |
| Save confirmed | Beschikbaarheid opgeslagen voor Milan Jacobs. Toegevoegd: 28/12/2026, 30/12/2026. | Actual name and affected dates; use singular/plural and withdrawals as appropriate. |
| Save failure | Opslaan niet gelukt. Probeer opnieuw. | Retain draft safely for this target; verify current state before retrying. |
| Target no longer eligible / denied | Existing access-denied or unavailable-person state | Clear restricted content, block save, offer safe return; no changes. |
| Stoppen | Vrijwilligers directory | Clear assistance target; never save pending edits. |

## Accessibility and reuse

- Same calendar and keyboard controls as UX-401/402, including accessible names, month change announcements, visible focus, selected and historical read-only states.
- Assistance message and Save label identify the target in text, not colour alone. Ensure the switch confirmation is keyboard accessible and cancel restores focus.
- Reuse app shell, validation, busy and failure feedback; screen-reader status identifies who was saved. No restricted target data remains visible following access loss.

## Acceptance checks from US-403

- [ ] **AC-01 — Register dates on behalf:** Coordinator-only account selects a current Volunteer who never logs in, saves calendar selection; only the Volunteer changes.
- [ ] **AC-02 — Withdraw without changing own list:** Coordinator also holds Volunteer role and both have the same registered date. Withdraw for the selected Volunteer; actor’s own dates remain, with assignment/validation rules maintained.
- [ ] **AC-03 — Confirm saved change:** Confirmation identifies Volunteer, change and actual affected dates. No automatic notification or separate assistance history.
- [ ] **AC-04 — Keep unsaved edits separate:** Change date, choose another Volunteer, decline or confirm the discard. Draft never transfers; no auto-save.
- [ ] **AC-05 — Failed save:** Simulate interrupted save; retry after verifying stored state, with changes only for the selected Volunteer and no duplicate records.
- [ ] **AC-06 — Recheck access:** Target loses Volunteer role or becomes anonymised between load and save; save denied and target/restricted content cleared.
- [ ] **AC-07 — Enforce Coordinator access:** Administrator-only or Volunteer-only actor cannot save against another Volunteer by direct request.
- [ ] **AC-08 — End assistance:** Stoppen with unsaved edits returns to directory, clears target and saves nothing.
- [ ] **AC-09 — Same permitted dates:** Select/deselect today or later regardless of activity existence; reject past dates by UI and server.
- [ ] **AC-10 — Shared calendar:** Target’s saved dates visibly selected across months; changes saved only for target; no duplicate-entry message. Test desktop/mobile and Coordinator-only role.

## Dependencies and out of scope

UX-401/402 define the shared editor, UX-110 the assistance shell, and BR-007 the validation consequence. No changes to role assignment, other sections, planning editing, history, automatic messages or visibility of login emails.

## Decisions

No open Epic 4 business questions. UI wording and display of multiple changed dates are proposed presentation details. No new permission or business rule is introduced.
