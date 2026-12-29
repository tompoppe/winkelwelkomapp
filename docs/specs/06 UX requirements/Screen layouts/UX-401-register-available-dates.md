# UX-401 — Beschikbaarheid registreren

**User role** — Volunteer (shared editor for Coordinator assistance under UX-403)  
**Related story** — [US-401](https://drive.google.com/open?id=1uxqY2moJCRobEV6eFzO345xiZCU65Mi9) · [BR-006–BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-109](https://drive.google.com/open?id=1-8-G5ZfShMSNXtAPzmZkPSeMl0aDqEoy) · [UX-110](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No)  
**Implementation baseline** — [Repository main at cdcceee](https://github.com/tompoppe/winkelwelkomapp/commit/cdcceeef611226a5c940f6eceee6030fcbe189d2) · [calendar.js](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/static/calendar.js) · [calendar styles](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/static/landing.css) · [activity creation template](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/templates/activities/create.html) · [availability template](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/templates/work.html) · [AvailabilityForm](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/volunteers/forms.py) · [volunteer views](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/volunteers/views.py) · [AvailableDate model](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/volunteers/models.py). Source inspection only.

## Implemented profile layout

[Current design and interactions](../../../ux/profile/README.md) · [Desktop](../../../ux/profile/availability-desktop.jpg) · [Mobile](../../../ux/profile/availability-mobile.jpg)

The two tabs are **Beschikbaarheid** and **Taken**. Both offer **Naar overzicht**. The calendar arrows select the month for available dates, the editable maximum and the comparison with the saved maximum. One **Opslaan** or **Annuleren** covers all draft dates and limits across months. Assistance retains **Planning** outside the tabs. These screens supersede earlier profile wireframes.

## User goal

Register the dates on which I am available to work, using a familiar calendar rather than entering dates individually.

## Reuse and remaining work

| Area | Existing implementation | Epic 4 change |
| --- | --- | --- |
| Calendar | Shared month grid, Monday-first week, previous/next buttons, selection as a set, aria-pressed, Belgian-local today and selections retained across months | Reuse the widget, populate it with the current Volunteer's stored dates, and make historical dates read-only. Availability mode does not use activity-creation conflict indicators. |
| Availability | Personal/assisted work views, single-date form, existing list and idempotent get_or_create/delete; unique date per availability list | Replace single-date entry and yes/no choice with multiple calendar selections; validate and save the intended additions/removals, keeping unrelated dates intact. |
| Shell and navigation | Existing profile sections, responsive shell, account menu and edit safeguards | Keep these. The current Beschikbaarheid screen is extended, not duplicated. |
| Persistence | AvailableDate rows and uniqueness constraint | Retain model and uniqueness; no new entity, history, task-specific availability or scheduled-activity prerequisite. |

## Entry and exit

- Enter via Mijn gegevens / Mijn profiel → Beschikbaarheid. The existing navigation and permission checks apply.
- The screen title is **Mijn profiel** with **Beschikbaarheid** active. On a first visit show the current Belgian-local month; when returning to a chosen month, retain that month where possible.
- Save explicitly using Opslaan. Stay in the editor on the displayed month with persisted selections and confirmation.
- Annuleren discards pending selections and restores the last saved calendar. Existing profile navigation remains available. Reuse the unsaved-edit safeguard when leaving the editor.

## Layout and wireframes

[Desktop](https://drive.google.com/file/d/1RElwPzTFqntOV__dziFWKeUpOyxqoWW_/view?usp=drivesdk) · [Mobile](https://drive.google.com/file/d/1_P0TO29tikyLylW6_MSfRcDzhmviXgvc/view?usp=drivesdk)

Illustrative data: 4, 8, 12 and 22 January 2027 selected, including an unsaved addition of two dates. The example is not an activity schedule or a monthly maximum.

```text
Mijn profiel
Beschikbaarheid | Taken
Beschikbare datums
Selecteer de datums waarop je beschikbaar bent.

[‹]                  januari 2027                  [›]
 ma     di     wo     do     vr     za     zo
                              1      2      3
 [4]     5      6      7    [8]      9     10
  11   [12]    13     14     15     16     17
  18    19     20     21    [22]    23     24
  25    26     27     28     29     30     31

Beschikbaar (selected) | Niet beschikbaar | Verleden
Maandlimiet · Maximum per maand [   ]
Ingeplande werkdagen · Opgeslagen maximum
2 datums toegevoegd · nog niet opgeslagen
[Opslaan]  Annuleren
Naar overzicht | Toewijzingen
```

- Desktop: preserve the existing profile shell and tabs; calendar is the primary control inside a white working surface.
- Mobile: retain the Menu, wrap the profile section links, calendar stays seven columns, with Save full width below it. Use existing theme and keyboard semantics; no separate mobile flow.
- Proposed visual details: navy + underline for selected, cream for unselected, neutral grey for read-only historical dates; historical registered dates retain the underline and selected state. Use an outline for today. Distinguish all states without relying on colour alone. The illustration uses a wordmark in place of the existing shell's logo; keep the actual logo unchanged.

## Interactions

| Control | Action | Result |
| --- | --- | --- |
| Vorige maand / Volgende maand | Navigate | Show that month, including persisted selections and pending edits. Do not lose edits when crossing a month or year boundary. |
| Unselected day, today or later | Select | Mark available in the draft. It is not stored before Save. |
| Selected day, today or later | Deselect | Mark unavailable in the draft; see UX-402. |
| Past date | Review only | Keep the stored selected/unselected state; changes are not allowed. |
| Opslaan | Activate | Revalidate access and dates, persist selected additions and withdrawals, restore confirmed state. |
| Annuleren | Activate | Discard pending edits; reload saved selections without changing availability. |

- A date is independent of scheduled activities, times, task types, eligibility and maximum working days. No filtering to activity dates and no count-limit restriction on how many available dates can be selected.
- Use Europe/Brussels to decide today and allowed dates. Use local calendar dates for selection and storage, not UTC timestamps that could shift the day.
- Recheck allowed dates server-side when saving (including a session left open across midnight). A past-date modification or invalid date is rejected. Do not change stored availability in response to invalid submissions.
- Repeated registration requests cannot create duplicate rows; the calendar toggles one selected state, so no duplicate-entry message is needed.
- Proposed save approach: keep one draft across navigated months and save additions/removals together, applying intended changes rather than replacing all stored dates. Avoid deleting dates outside the edited set. Reject an invalid batch as a whole; retain the valid draft for correction. After uncertain save status, reload current data before retrying and never invert a saved state accidentally.

## Screen states

| State | Visible text or content (proposed Dutch copy) | Response |
| --- | --- | --- |
| Loading | Even geduld… | Do not show an empty calendar as saved data or accept a save before loading finishes. |
| Empty month / new Volunteer | Geen beschikbare datums geselecteerd. | No selected days for the month; other months may contain selections. |
| Previously registered | Navy underlined date; today outline; past dates read-only | Show actual persisted availability. |
| Dirty | Maandlimiet · Maximum per maand [   ]
Ingeplande werkdagen · Opgeslagen maximum
2 datums toegevoegd · nog niet opgeslagen (example) | Reflect net additions and withdrawals across the draft; no automatic save. |
| No change | No pending-change notice | No unnecessary write; Save may be disabled. |
| Saved | Beschikbaarheid opgeslagen. | Announce success only after persistence. Keep month and saved selections visible. |
| Invalid date / past-date attempt | Kies vandaag of een toekomstige datum. | No data changes; identify the date when possible. Invalid calendar dates are not selectable. |
| Load unavailable | Beschikbaarheid niet beschikbaar. Probeer opnieuw. | Distinguish load failure from a genuinely empty month. Disable edits until data loads. |
| Save failure | Opslaan niet gelukt. Probeer opnieuw. | Keep draft associated with this Volunteer; verify server data before retrying. |
| Access denied | Existing access-denied state | No other Volunteer's data; clear restricted data on loss of access. |

## Accessibility and reuse

- Use the existing widget's native date buttons; keyboard users can navigate months and select/deselect by keyboard without a pointer. Focus is visible, the month heading is announced, and each date has a full Dutch date label and pressed/read-only state.
- Ensure seven-column mobile reflow at small widths and 200% zoom; prefer 44 px tap areas where space permits, with adequate spacing and no clipped day labels or page-level horizontal overflow. Keep text readable and do not rely on hover.
- Include current-day indication, selected state and disabled historical state for assistive technology. Do not require typing dates into the old single-date field.
- Reuse the existing busy, offline, role-check and feedback patterns; confirm visually and with status announcements.

## Acceptance checks from US-401

- [ ] **AC-01 — Start with no dates:** A new Volunteer sees no selected dates; unlisted dates are unavailable.
- [ ] **AC-02 — Register across activity types:** Select and save a date today or later. It is stored exactly once, stays selected on reopening, and other registrations remain.
- [ ] **AC-03 — Prevent duplicates:** An already saved date is shown selected. A repeated registration request leaves one stored row and no duplicate-specific message; another Volunteer may register it independently.
- [ ] **AC-04 — Reject invalid dates:** No invalid day can be selected. A manipulated request with 31/02/2027 is rejected.
- [ ] **AC-05 — Separate planning:** Registering a date changes neither task eligibility, monthly maximum, existing assignments nor assigned working-day count.
- [ ] **AC-06 — Protect personal availability:** A Volunteer-only account cannot edit another Volunteer by direct request.
- [ ] **AC-07 — Today and future:** Dates today or later are selectable even if no activity is scheduled.
- [ ] **AC-08 — Past dates:** Reject past-date changes in the widget and on the server. Historical registrations remain unchanged.
- [ ] **AC-09 — Existing calendar:** Show saved dates; retain a draft across month/year navigation; save; reopen and verify selections. Confirm same editor on desktop and mobile.

## Dependencies and out of scope

UX-402 covers deselection and UX-403 assisted use of this same editor. Keep availability distinct from the Epic 3 activity-creation calendar use and Epic 5 assignment validation. No recurrence, automatic assignment, per-task availability, availability quotas or automatic notifications.

## Decisions

All Epic 4 business questions for this story are resolved. New UI wording, default visible month, change count, Cancel behaviour and atomic-save interaction are proposed implementation details; they do not add domain constraints.
