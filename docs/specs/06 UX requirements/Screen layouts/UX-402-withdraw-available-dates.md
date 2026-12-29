# UX-402 — Beschikbaarheid intrekken

**User role** — Volunteer (also Coordinator in UX-403)  
**Related story** — [US-402](https://drive.google.com/open?id=15Qb1C85sXgnq63jivsQYC7cZ4Sl2HjpS) · [BR-006–BR-010](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l)  
**UX references** — [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · UX-401 (shared calendar) · [UX-110](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No)  
**Implementation baseline** — [calendar.js](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/static/calendar.js) · [work template](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/templates/work.html) · [availability update](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/volunteers/views.py) · [availability model](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/volunteers/models.py). Source inspection only.

## Implemented profile layout

[Current design and interactions](../../../ux/profile/README.md) · [Desktop](../../../ux/profile/availability-desktop.jpg) · [Mobile](../../../ux/profile/availability-mobile.jpg)

The two tabs are **Beschikbaarheid** and **Taken**. Both offer **Naar overzicht**. The calendar arrows select the month for available dates, the editable maximum and the comparison with the saved maximum. One **Opslaan** or **Annuleren** covers all draft dates and limits across months. Assistance retains **Planning** outside the tabs. These screens supersede earlier profile wireframes.

## User goal

Withdraw dates I can no longer work, without changing commitments, eligibility or already assigned work automatically.

## Reuse and remaining work

Reuse UX-401 on the same Beschikbaarheid screen; no separate withdrawal page or secondary calendar. The current code supports deleting an individual AvailableDate; wire that behaviour to deselecting one or more eligible dates and the shared Save action. Preserve persisted state until save succeeds. Past-date enforcement and assignment-warning integration must follow BR-007.

## Entry and exit

Enter via Mijn gegevens → Beschikbaarheid. Review selected dates. Deselect days no longer available and save once. Give the same month/draft preservation, Cancel and leave-page safeguards as UX-401.

## Layout and wireframes

[Desktop](https://drive.google.com/file/d/1tAHFF0XTIjbD8vVS08_h7LB2Cs4tHmTh/view?usp=drivesdk) · [Mobile](https://drive.google.com/file/d/10hHj44kNcUE3V6ob0qji0Z-VW6XoHTpP/view?usp=drivesdk)

The example shows 8 January deselected, with 4, 12 and 22 January still selected. The pending notice is a proposal and refers to a draft removal, not a removed assignment.

```text
Beschikbare datums
Bestaande toewijzingen blijven behouden.

[‹]                  januari 2027                  [›]
 ma  di  wo  do  vr  za  zo
                  1   2   3
 [4] 5   6   7    8   9  10
 11 [12] 13  14   15  16  17
 18  19  20  21  [22] 23  24
 25  26  27  28   29  30  31

Beschikbaar | Niet beschikbaar | Verleden
1 datum verwijderd · nog niet opgeslagen
[Opslaan]  Annuleren
```

Use the shared UX-401 day styles, month navigation, access and responsive layout. Deselecting has no separate destructive action or dialog; saving is already an explicit step. The general assignment note can be placed near the calendar; it is not an assignment-specific warning or indication that a date actually has an assignment.

## Interactions

1. Select an already registered date today or later to toggle it off. A second press restores the draft selection. Past dates cannot be deselected.
2. Multiple removals and additions may be part of the same draft across months. The original stored dates stay unchanged until Save.
3. On Save remove exactly the dates withdrawn, preserving every other date. A saved empty list means no registered availability; no auto-fill. Repeated removal of the same date must not affect other dates.
4. Retain all existing assignments, including assignments whose start date becomes unavailable, and their assigned working-day counts. Neither tasks nor monthly maximums change.
5. The next planning validation identifies a non-blocking availability warning for an assigned activity with an unavailable Belgian-local start date. The Coordinator can review it under the planning requirements; do not automatically unassign, send a notification or block withdrawal.
6. For overnight activities, only the local start date matters. Removing an end or intervening date does not cause a warning when the start date is still registered. Registering the previously unavailable start date again today or later removes that warning on the next validation, subject to all other rules.
7. The server rejects a past-date withdrawal even when it is submitted directly.

## Screen states

| State | Visible text or content (proposed Dutch copy) | Response |
| --- | --- | --- |
| Selected date | Navy/underlined (historical selected: read-only) | Indicates availability, not an assignment. |
| Pending deselection | Date becomes unselected; 1 datum verwijderd · nog niet opgeslagen | Draft only. Reselect or Annuleren to undo before saving. |
| Last date withdrawn | Geen beschikbare datums geselecteerd. | On save, retain empty availability; a month with no visible selections is not necessarily an empty full list. |
| Saved | Beschikbaarheid opgeslagen. | Show persisted selections. Existing assignments remain. |
| Invalid/past date | Kies vandaag of een toekomstige datum. | Reject invalid change. |
| Failure, loading, denied | Shared UX-401 states | Keep draft on recoverable failure, never interpret failure as unavailability, enforce access and read-only past states. |

## Accessibility and reuse

Exactly the same keyboard, assistive-technology, month-navigation and mobile requirements as UX-401. A withdrawn date is announced as not selected. Use ordinary feedback styling, not an error/destructive red state. Keep Save and Cancel reachable without horizontal scrolling.

## Acceptance checks from US-402

- [ ] **AC-01 — Withdraw one date:** Deselect one current/future registration and save. Only that date is absent and no longer selected; eligibility and monthly limits remain.
- [ ] **AC-02 — Withdraw the last date:** Given only one registered date remains and it is today or later, save it as unselected. The list is empty and every date is unavailable.
- [ ] **AC-03 — Keep an assignment:** Deselect an assigned start date; save. Assignment and count remain, and next validation shows a non-blocking availability warning.
- [ ] **AC-04 — Check only local start:** Withdraw the end date of a future overnight assignment while keeping its start date. No availability warning arises for that assignment.
- [ ] **AC-05 — Restore availability:** Reselect an unavailable start date today or later, save and revalidate. Availability check passes; other checks still apply.
- [ ] **AC-06 — Withdraw independently of activities:** Today/future dates can be removed whether or not an activity is scheduled.
- [ ] **AC-07 — Reject past dates:** Attempt withdrawal of a registered past date in the UI and by direct request; no data changes.

## Dependencies and out of scope

UX-401 supplies the shared editor and save. Planning validation uses BR-007 and belongs to the planning workflow; its visual warnings are not defined here. No new assignment-cancellation flow, confirmation step, history or automatic notification.

## Decisions

No open Epic 4 business questions. Proposed copy and pending-change count illustrate the existing explicit-save approach.
