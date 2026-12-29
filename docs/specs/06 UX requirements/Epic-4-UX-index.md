# Epic 4 · Winkel Welkom — UX index

[Implemented two-tab profile with desktop and mobile examples](../../ux/profile/README.md)

**Scope** — Availability, US-401 through US-403. One shared calendar editor for registration, withdrawal and Coordinator-assisted editing. Specifications in English; application UI in Dutch (Belgium).

**Status** — All Epic 4 business questions resolved. Detailed UI wording and layouts are implementation proposals.

**Baseline** — [Repository main at cdcceee](https://github.com/tompoppe/winkelwelkomapp/commit/cdcceeef611226a5c940f6eceee6030fcbe189d2) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [UX-110](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No) · [BR-007](https://drive.google.com/open?id=1X-5y4thoqCplbdFrgTnDrF3sFKNus84l). Source inspection only; no application code changed.

## Screen layouts and wireframes

| Layout | Story | Dutch heading | Where it appears | Desktop | Mobile |
| --- | --- | --- | --- | --- | --- |
| [UX-401](https://docs.google.com/document/d/1UL6ibV9Q5_EuEWrUxs1QVObceyW_nnPc/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) | [US-401](https://drive.google.com/file/d/1uxqY2moJCRobEV6eFzO345xiZCU65Mi9/view) | Beschikbaarheid | Self-service, register dates | [Desktop](https://drive.google.com/file/d/1RElwPzTFqntOV__dziFWKeUpOyxqoWW_/view?usp=drivesdk) | [Mobile](https://drive.google.com/file/d/1_P0TO29tikyLylW6_MSfRcDzhmviXgvc/view?usp=drivesdk) |
| [UX-402](https://docs.google.com/document/d/1Sf7TFg_3a96AU-MucLjIT_ElMI3j0QX_/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) | [US-402](https://drive.google.com/file/d/15Qb1C85sXgnq63jivsQYC7cZ4Sl2HjpS/view) | Beschikbaarheid | Same calendar, withdraw dates | [Desktop](https://drive.google.com/file/d/1tAHFF0XTIjbD8vVS08_h7LB2Cs4tHmTh/view?usp=drivesdk) | [Mobile](https://drive.google.com/file/d/10hHj44kNcUE3V6ob0qji0Z-VW6XoHTpP/view?usp=drivesdk) |
| [UX-403](https://docs.google.com/document/d/11bbab8hFSx-_2SWFHu8aTPiR_QtdbWmz/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) | [US-403](https://drive.google.com/file/d/18oNqa6LJwEHieR3Vdajm7WWw_o9LuLGV/view) | Beschikbaarheid | Coordinator assistance, selected Volunteer | [Desktop](https://drive.google.com/file/d/1qtDyvamRsAb5QDRR2rb14HfZ8R0jZHu4/view?usp=drivesdk) | [Mobile](https://drive.google.com/file/d/1DWmkXsvt4jsHyuY5A-ZKaQciwGxza05z/view?usp=drivesdk) |

The wireframes illustrate the shared editor in three states. They are illustrative, not screenshots of a running Epic 4 implementation. Use the existing app shell and actual logo rather than redrawing the entire application.

## Confirmed decisions

- Reuse the already implemented calendar widget: month navigation is available and selected dates are visibly marked. The calendar module in the inspected repository is used by multi-date activity creation (US-303 / Q-012); reuse it rather than introducing a second calendar.
- Register by selecting a date; withdraw by deselecting a selected date; save explicitly. Selection remains independent of scheduled activities and eligibility.
- Only today and future dates in Europe/Brussels are editable. Previously registered past dates remain unchanged and visible within their months as read-only.
- No separate duplicate-entry message is needed. Stored availability remains unique per Volunteer and date.
- Withdrawals preserve assignments and assigned working-day counts. On subsequent planning validation an unavailable Activity start date causes a non-blocking warning.
- The Coordinator can use the same editor for a current Volunteer with a non-anonymised account, even without the Volunteer role. The actor remains signed in as themselves.
- No automatic notifications, separate assistance history, per-task availability, availability quota or auto-assignment.

## Implementation handover

| Component | Reuse | Remaining Epic 4 work |
| --- | --- | --- |
| [calendar.js](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/static/calendar.js) and [calendar styles](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/static/landing.css) | Month navigation, multiple selections, date set, Monday-first, Belgian-local today, existing selected styling | Generalise for availability: prepopulate saved dates, past read-only, no activity-conflict state; retain date selection across months and return to the saved month. |
| [work template](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/templates/work.html) and [AvailabilityForm](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/volunteers/forms.py) | Current availability route, profile sections and existing save controls | Replace separate date / yes-no input and redundant current-date list with the shared calendar and accurate state feedback. |
| [Availability update](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/volunteers/views.py) and [AvailableDate](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/volunteers/models.py) | Current target resolution, date uniqueness, individual get-or-create/delete and transaction | Save intended additions/removals together, enforce local date and access checks, preserve unrelated dates and assignments. Make retries idempotent. |
| [app.js](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/src/static/app.js) and [UX-110](https://drive.google.com/open?id=1d91etLcItsDaJZZaI7QuoVNFumANF5No) | Assistance banner, role refresh, busy/offline and dirty-edit handling | Use same calendar for selected Volunteer; retain draft across month changes and isolate target, identify affected dates on save, clear on access loss. |
| [volunteer tests](https://github.com/tompoppe/winkelwelkomapp/blob/cdcceeef611226a5c940f6eceee6030fcbe189d2/tests/test_volunteers.py) | Existing personal/assisted access, unique-date and role checks | Update tests that use hardcoded past dates to respect the new permitted-date rule. Add current/future/past, cross-month selection, retry, target switch and assignment-warning cases. |

### Suggested implementation order

1. Implement UX-401 shared calendar editor over existing availability data, including current-day handling, selected dates and persistent save.
2. Implement UX-402 in the same editor; test withdrawal, empty state and assignment preservation.
3. Reuse this editor under the existing assistance route for UX-403; test scope, confirmation, switching, stopping and access changes.
4. Exercise each story's acceptance checklist on desktop/mobile and with keyboard. Validate the existing planning assignment warning integration against BR-007; its own planning UI belongs to Epic 5.

### Presentation proposals

Default to the current Belgian-local month on first entry, retain the displayed month after save, show a pending-change summary, and provide Cancel to restore stored selections. Apply date changes as a single save without replacing untouched dates. Exact wording is proposed and may be refined using the design system. These are interaction proposals, not new business constraints.

## Files

[Screen layouts](https://drive.google.com/drive/folders/1-ZAIPnYOvc9TYn71yuJmHZWIwLPpLA28) · [Wireframes](https://drive.google.com/drive/folders/1nTZr4_OAVReB4mE9Gqgfm3zzGphgiRmt) · [Epic 4 user stories](https://drive.google.com/drive/folders/1UWJ9iDf2wtAv_GNecuixXovZJggP46P-) · [Epic 3 UX index](https://drive.google.com/open?id=1cj0pmOMy3L5BCcJGrDSB3DdTagOTpeta)
